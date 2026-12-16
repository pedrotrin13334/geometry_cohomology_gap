#!/usr/bin/env python3
"""Higher-state synthetic search forcing near-miss 3-cycle characteristics.

All root outputs are identity or 3-cycles (3-power permutations), so every
finite level quotient is a 3-group.  State 0 is the fixed trivial state;
active states S-1 >= 3 each carry a 3-cycle output and transitions over
all S states.  Candidates come from random tables at S=4,5,6 (A=3,4) and
structured state-lift operators applied to the 2-active-state near-miss
tables and top A=3 synthetic tables.

Screening: Myhill-Nerode minimization (keep k1_v2 >= 3 genuine higher
minimal state count), C-core levels 1..3 (order cap 12000), heuristic
selection, then ball census at m=4 (A=3) or m=3 (A=4), R=8, cap 8000.
Top near-boundary hits are rechecked with cap 50000 and exact stage-4.

Usage: python3 scripts/higher_state_synthetic_search.py [--seconds 300]
"""
import argparse, itertools, json, math, os, random, sys, time
from collections import Counter, defaultdict
from datetime import datetime, timezone

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c
import long_candidate_run as lcr
from post_run_filter import minimize_mealy, seed_to_table0
from smart_large_sa_search import table_valid, worker_init, atomic_json, cheap_rank
from counterexample_extrapolation import exact_stage4

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")


def three_cycles(A):
    perms = []
    for triple in itertools.combinations(range(A), 3):
        for orient in [triple, (triple[0], triple[2], triple[1])]:
            p = list(range(A))
            p[triple[0]], p[triple[1]], p[triple[2]] = orient
            perms.append(tuple(p))
    return sorted(set(perms))


def make_outputs(S, A, rng, fixed=True):
    idp = list(range(A))
    cyc = [(i + 1) % 3 if i < 3 else i for i in range(A)]
    if A >= 3:
        cyc[0], cyc[1], cyc[2] = 1, 2, 0
    out = [idp]
    choices = [cyc] if fixed else [list(p) for p in three_cycles(A)]
    for _ in range(S - 1):
        out.append(list(choices[int(rng.integers(0, len(choices)))]))
    return out


def random_table(S, A, rng, fixed=True):
    trans = [[0] * A]
    for _ in range(S - 1):
        trans.append([int(rng.integers(0, S)) for _ in range(A)])
    return {"S": S, "A": A, "trans": trans, "out": make_outputs(S, A, rng, fixed)}


def lift_table(parent, extra, rng, A_override=None):
    trans = [row[:] for row in parent["trans"]]
    out = [row[:] for row in parent["out"]]
    S0 = len(trans)
    A = len(trans[0]) if A_override is None else A_override
    if A_override is not None and A != len(trans[0]):
        return None
    S = S0 + extra
    # ensure active outputs are 3-cycles (parent already from family)
    for d in range(extra):
        # new active state
        mode = int(rng.integers(0, 3))
        if mode == 0:
            row = [int(rng.integers(0, S)) for _ in range(A)]
        elif mode == 1:
            src = int(rng.integers(1, S0))
            row = [int(x) for x in trans[src][:]]
        else:
            k = int(rng.integers(1, S0))
            row = [(int(x) + k) % S0 for x in trans[k]]
        trans.append(row)
        out.append([row2 for row2 in out[int(rng.integers(1, S0))]])
    # integrate new states by redirecting some transitions of existing active states
    for s in range(1, S0):
        for x in range(A):
            if rng.random() < 0.25:
                trans[s][x] = int(rng.integers(S0, S))
    return {"S": S, "A": A, "trans": trans, "out": out}


def screen_chunk(tables):
    out = []
    by = defaultdict(list)
    for t in tables:
        if table_valid({"S": t["S"], "A": t["A"], "trans": t["trans"], "out": t["out"]}):
            by[(t["S"], t["A"])].append(t)
    for (S, A), items in by.items():
        tabs = [(x["trans"], x["out"]) for x in items]
        per = [[] for _ in items]
        for n in range(1, 4):
            res = automata_c.evaluate_level_batch(A, S, tabs, n, 12000, 50000, threads=1)
            for j, (order, classes, status) in enumerate(res):
                per[j].append({"n": n, "order": order, "classes": classes, "status": status})
        for j, t in enumerate(items):
            rt, ro, ms = minimize_mealy(t["trans"], t["out"], A)
            rows = sorted(per[j], key=lambda x: x["n"])
            f = lcr.features(rows)
            f = dict(f); f["k1_v2"] = ms["nontrivial_states"]
            rec = {"hash": lcr.table_hash(t["trans"], t["out"]), "S": S, "A": A,
                   "trans": t["trans"], "out": t["out"], "minimization": ms,
                   "features": f, "rows": rows, "family": t.get("family"),
                   "parent": t.get("parent")}
            out.append(rec)
    return out


def ball_chunk(records, cap):
    out = []
    for r in records:
        A = r["A"]; S = r["S"]
        m = 4 if A == 3 else 3
        try:
            ball = lcr.ball_census_np(r["trans"], r["out"], A, m, 8, cap)
        except Exception as exc:
            ball = {"status": "ERROR", "note": str(exc)}
        b = ball or {}
        ok = b.get("status") == "OK"
        ht = b.get("h_type", 9.0); margin = b.get("margin", 9.0)
        beta = b.get("beta", 0.0); ratio = b.get("ball_last_ratio") or 0.0
        s1 = ok and beta > 0.6 and ratio > 1.5 and not b.get("ball_capped")
        s2 = ok and not b.get("ball_capped") and ht <= 0.35 and margin <= 0.05
        r2 = dict(r); r2["ball"] = ball
        r2["flags"] = {"stage1": bool(s1), "stage2": bool(s2),
                       "capped": bool(b.get("ball_capped")),
                       "margin": margin, "h_type": ht}
        out.append(r2)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--seconds", type=int, default=300)
    ap.add_argument("--seed", type=int, default=20261216)
    ap.add_argument("--random-per", type=int, default=280)
    ap.add_argument("--ball-subset", type=int, default=350)
    args = ap.parse_args()
    t0 = time.time()
    rng = np.random.default_rng(args.seed)
    raw = []
    # 1) random higher-active-state tables
    for S in (4, 5, 6):
        for A in (3, 4):
            for i in range(args.random_per):
                t = random_table(S, A, rng, fixed=True)
                t["family"] = "random_S%d_A%d" % (S, A); t["parent"] = ""
                raw.append(t)
    # 2) structured lifts from osin near-miss seed tables and synthetic A3 top family
    parents = []
    seed_batch = json.load(open(os.path.join(DATA, "osin_seed_batch.json")))["seeds"]
    for s in seed_batch:
        tr, ou, A = seed_to_table0(s)
        parents.append({"S": len(tr), "A": A, "trans": tr, "out": ou, "name": s["name"]})
    # include the canonical A=3 two-active synthetic family examples
    for tr, ou in [
        ([[0, 0, 0], [0, 0, 0], [1, 2, 2]], [[0, 1, 2], [1, 2, 0], [1, 2, 0]]),
        ([[0, 0, 0], [1, 2, 2], [0, 0, 0]], [[0, 1, 2], [1, 2, 0], [1, 2, 0]]),
        ([[0, 0, 0], [1, 1, 2], [0, 0, 0]], [[0, 1, 2], [1, 2, 0], [1, 2, 0]]),
        ([[0, 0, 0], [2, 1, 1], [0, 0, 0]], [[0, 1, 2], [1, 2, 0], [1, 2, 0]]),
    ]:
        parents.append({"S": 3, "A": 3, "trans": tr, "out": ou, "name": "synthA3"})
    for p in parents:
        for extra in (1, 2, 3):
            if len(p["trans"]) + extra > 7:
                continue
            for _ in range(60):
                t = lift_table(p, extra, rng)
                if t is None:
                    continue
                t["family"] = "lift_%s_%d" % (p["name"], extra)
                t["parent"] = p["name"]
                raw.append(t)
    # dedupe by hash
    pool = {}
    for t in raw:
        h = lcr.table_hash(t["trans"], t["out"])
        if h not in pool:
            pool[h] = t
    raw = list(pool.values())
    print("higher_state raw unique=%d (from raw %d)" % (len(raw), len(pool)), flush=True)
    # chunks
    chunk_size = 40
    chunks = [raw[i:i + chunk_size] for i in range(0, len(raw), chunk_size)]
    import multiprocessing as mp
    ctx = mp.get_context("spawn")
    screened = []
    with ctx.Pool(args.workers, initializer=worker_init) as poolx:
        for idx, rs in enumerate(poolx.imap_unordered(screen_chunk, chunks)):
            screened.extend(rs)
            if (idx + 1) % 30 == 0:
                print("screen chunks %d/%d recs=%d elapsed=%.1fs" % (
                    idx + 1, len(chunks), len(screened), time.time() - t0), flush=True)
            if time.time() - t0 > args.seconds * 0.6:
                break
    print("screen done recs=%d elapsed=%.1fs" % (len(screened), time.time() - t0), flush=True)
    higher = [r for r in screened if r["features"].get("k1_v2", 0) >= 3
              and r["features"].get("n_ok", 0) >= 2 and not r["features"].get("finite")]
    print("higher k1>=3 valid=%d of %d" % (len(higher), len(screened)), flush=True)
    # heuristic subset for ball census
    def hrank(r):
        f = r["features"]
        ac = f.get("alpha_class")
        cr = f.get("class_rate")
        at = f.get("alpha_trend")
        sc = (ac if ac is not None else 0.8) + 0.4 * max(0.0, (cr or 0) - 0.8)
        if at is not None and at < 0:
            sc += 0.4 * at
        return sc
    higher.sort(key=lambda r: (hrank(r), r["hash"]))
    subset = higher[:args.ball_subset]
    print("ball subset=%d" % len(subset), flush=True)
    bchunks = [subset[i::args.workers] for i in range(args.workers)]
    ball_recs = []
    with ctx.Pool(args.workers, initializer=worker_init) as poolx:
        results = poolx.starmap(ball_chunk, [(ch, 8000) for ch in bchunks])
    for sub in results:
        ball_recs.extend(sub)
    def key(r):
        fl = r["flags"]; b = r.get("ball") or {}
        return (not (fl.get("stage1") and fl.get("stage2")),
                not fl.get("stage1"), not fl.get("stage2"),
                b.get("margin", 99), b.get("h_type", 99))
    ball_recs.sort(key=key)
    # verify top with cap 50000 and exact stage4 level3
    verified = []
    for r in ball_recs[:16]:
        A = r["A"]; m = 4 if A == 3 else 3
        b2 = lcr.ball_census_np(r["trans"], r["out"], A, m, 8, 50000)
        s1 = b2.get("status") == "OK" and b2.get("beta", 0) > 0.6 and (b2.get("ball_last_ratio") or 0) > 1.5 and not b2.get("ball_capped")
        s2 = b2.get("status") == "OK" and not b2.get("ball_capped") and b2.get("h_type", 9) <= 0.35 and b2.get("margin", 9) <= 0.05
        ex = exact_stage4((r["trans"], r["out"]), A, level=3, Rmax=8, order_cap=10000, ball_cap=15000)
        verified.append({"hash": r["hash"], "S": r["S"], "A": A, "family": r.get("family"),
                         "parent": r.get("parent"),
                         "first_ball": r["ball"], "verified_ball": b2,
                         "verified_flags": {"stage1": bool(s1), "stage2": bool(s2)},
                         "features": r["features"], "rows": r["rows"],
                         "stage4_level3": ex, "trans": r["trans"], "out": r["out"]})
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": time.time() - t0,
        "raw_unique": len(raw), "screened": len(screened),
        "higher_k1_ge3": len(higher), "ball_evaluated": len(ball_recs),
        "n_stage1_proxy": sum(1 for r in ball_recs if r["flags"].get("stage1")),
        "n_stage2_proxy": sum(1 for r in ball_recs if r["flags"].get("stage2")),
        "n_stage1_2_proxy": sum(1 for r in ball_recs if r["flags"].get("stage1") and r["flags"].get("stage2")),
        "top_records": [{k: v for k, v in r.items() if k not in ("trans", "out")} for r in ball_recs[:300]],
        "verified_top": verified,
    }
    atomic_json(os.path.join(OUT, "higher_state_synthetic_results.json"), summary)
    atomic_json(os.path.join(DATA, "higher_state_synthetic_results.json"), summary)
    print("higher_state done raw=%d screened=%d higher=%d ball=%d s1=%d s2=%d s1&2=%d elapsed=%.1fs" % (
        len(raw), len(screened), len(higher), len(ball_recs),
        summary["n_stage1_proxy"], summary["n_stage2_proxy"],
        summary["n_stage1_2_proxy"], summary["elapsed_seconds"]))
    for r in ball_recs[:15]:
        b = r.get("ball") or {}; fl = r["flags"]; f = r["features"]
        print("TOP", r["hash"][:10], r.get("family"), "S", r["S"], "A", r["A"],
              "k1", f.get("k1_v2"), "alpha", round(f.get("alpha_class") or 0, 3),
              "h", round(b.get("h_type") or 0, 4), "margin", round(b.get("margin") or 0, 4),
              "beta", round(b.get("beta") or 0, 3), "ratio", round(b.get("ball_last_ratio") or 0, 2),
              "capped", b.get("ball_capped"), "s1", fl.get("stage1"), "s2", fl.get("stage2"))
    for v in verified[:10]:
        b = v["verified_ball"]; ex = v["stage4_level3"]
        print("VERIFY", v["hash"][:10], "S", v["S"], "A", v["A"], "h", b.get("h_type"),
              "margin", b.get("margin"), "ratio", b.get("ball_last_ratio"),
              "capped", b.get("ball_capped"), "flags", v["verified_flags"],
              "exact3", ex.get("status"), ex.get("final"),
              "reject", ex.get("stage4_reject_class_rich"))


if __name__ == "__main__":
    main()
