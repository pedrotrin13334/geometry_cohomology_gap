#!/usr/bin/env python3
"""Smart structured search over larger Mealy state counts / alphabets.

Instead of uniform random sampling in huge (S,A) universes:
  * start from the type-poor anchors and the best new extrapolation seeds;
  * generate structured state-insertion and alphabet-extension variants;
  * apply a hierarchical beam: cheap C-core level screen on a broad pool,
    ball census only on selected diverse survivors, then mutate the best
    ball-evaluated tables for a few generations;
  * score with the refined sieve (stage 1 growth, stage 2 type-poor ball,
    stage 3 class budget) and type-poor proximity;
  * exact stage-4 and GAP axis-4 on finalists.

Desktop safety: 6 workers, nice 19, affinity reserves two cores.

Usage: python3 scripts/smart_large_sa_search.py [--seconds 300] [--workers 6]
"""
import argparse
import csv
import itertools
import json
import math
import os
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c
import long_candidate_run as lcr
from post_run_filter import seed_to_table0
from counterexample_extrapolation import exact_stage4, gap_axis4_batch

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")


def worker_init():
    try:
        os.nice(19)
    except Exception:
        pass
    try:
        cpus = sorted(os.sched_getaffinity(0))
        if len(cpus) > 2:
            cpus = cpus[:-2]
        if cpus:
            os.sched_setaffinity(0, set(cpus))
    except Exception:
        pass


def ball_params(S, A):
    if A == 2:
        return 8, 8, 5000
    if A == 3:
        return (4 if S <= 3 else 3), 8, 5000
    if A == 4:
        return 3, 8, 5000
    if A == 5:
        return 2, 8, 5000
    return 2, 8, 4000


def flags_from(feat, ball):
    beta = ball.get("beta", 0.0)
    ratio = ball.get("ball_last_ratio") or 0.0
    ht = ball.get("h_type", 9.0)
    margin = ball.get("margin", 9.0)
    s1 = ((not feat.get("finite")) and beta > 0.6 and ratio > 1.5
          and not ball.get("ball_capped"))
    s2 = ht <= 0.35 and margin <= 0.05
    ac = feat.get("alpha_class")
    s3 = ((ac is not None and ac <= 0.4) or
          (feat.get("alpha_trend") is not None and feat["alpha_trend"] <= -0.2) or
          (feat.get("class_rate") is not None and feat["class_rate"] <= 0.8))
    prox = max(0.0, ht - 0.35) + max(0.0, margin - 0.05)
    score = (0.0 if s1 else 2.0) + 1.5 * prox + 2.0 * max(0.0, margin) \
            + 3.0 * max(0.0, ht - 0.25) - (1.5 if s2 else 0.0) - (0.7 if s3 else 0.0)
    if feat.get("alpha_class") is not None:
        score += 0.4 * max(0.0, feat["alpha_class"] - 0.35)
    return {"stage1_exponential_word_growth": bool(s1),
            "stage2_type_poor_ball": bool(s2),
            "stage3_class_budget": bool(s3),
            "stage2_proximity": prox, "neighborhood_score": score}


def load_parents():
    reps = lcr.load_atlas_reps()
    parents = []
    names = ["a2t_ef03468c01", "a2t_79bbe62a34", "a3t_cc348c382f",
             "a3t_d50e0cd179", "a3_af24d37a59", "a4b_3d21cab95a",
             "a4b_d9452dd887"]
    for nm in names:
        if nm in reps:
            r = reps[nm]
            parents.append({"name": nm, "S": r["S"], "A": r["A"],
                            "trans": r["trans"], "out": r["out"]})
    p = os.path.join(DATA, "counterexample_seed_batch.json")
    if os.path.exists(p):
        for s in json.load(open(p)).get("seeds", []):
            tr, ou, A = seed_to_table0(s)
            parents.append({"name": s["name"], "S": len(tr), "A": A,
                            "trans": tr, "out": ou})
    # dedupe by hash
    out = []
    seen = set()
    for p in parents:
        h = lcr.table_hash(p["trans"], p["out"])
        if h not in seen:
            seen.add(h); p["hash"] = h; out.append(p)
    return out


def structured_variants(parent):
    trans, out, S, A = parent["trans"], parent["out"], parent["S"], parent["A"]
    variants = []
    perms_A = list(itertools.permutations(range(A)))
    ident = tuple(range(A))
    cyc_out = tuple((i + 1) % A for i in range(A))

    def add(op, t, o, S2=None, A2=None):
        variants.append({"op": op, "trans": t, "out": o,
                         "S": S2 or len(t), "A": A2 or len(o[0])})

    # ---- state insertion (S -> S+1) ----
    if S < 6:
        out_patterns = []
        for i in range(S):
            out_patterns.append(("copy_out%d" % i, list(out[i])))
        out_patterns.append(("id_out", list(ident)))
        if A >= 2:
            out_patterns.append(("cyc_out", list(cyc_out)))
        trans_patterns = []
        for i in range(S):
            trans_patterns.append(("copy_tr%d" % i, [trans[i][:] for _ in range(1)]))
        # actually patterns as per new state
        new_options = []
        for i in range(S):
            new_options.append(("copy%d" % i, out[i][:], trans[i][:]))
        new_options.append(("id_to0", ident, [0] * A))
        new_options.append(("id_self", ident, [S] * A))
        if A >= 2:
            new_options.append(("cyc_to0", list(cyc_out), [0] * A))
        for nm, no, nt in new_options:
            # pure append
            add("insert_pure_" + nm, [r[:] for r in trans] + [list(nt)], [list(r) for r in out] + [list(no)])
            # rewire one existing transition entry to new state (only first letter per state)
            for s in range(S):
                t2 = [r[:] for r in trans] + [list(nt)]
                o2 = [list(r) for r in out] + [list(no)]
                t2[s][0] = S
                add("insert_rewire_s%d_x0_%s" % (s, nm), t2, o2)

    # ---- alphabet extension (A -> A+1) ----
    if A < 6:
        A2 = A + 1
        def extend_out(p, mode):
            q = list(p) + [A]
            if mode == "fix":
                return q
            # insert new symbol into cycle containing 0
            q = [None] * A2
            q[A] = 0
            for x in range(A):
                if p[x] == 0:
                    q[x] = A
                else:
                    q[x] = p[x]
            return q
        out_modes = ["fix", "cycle"]
        # transition patterns for new column: list length S
        patterns = []
        patterns.append(("all0", [0] * S))
        patterns.append(("self", list(range(S))))
        patterns.append(("shift", [(s + 1) % S for s in range(S)]))
        for x in range(min(A, 2)):
            patterns.append(("clone_col%d" % x, [trans[s][x] for s in range(S)]))
        # sampled assignments (small S) / random deterministic for larger
        rng = np.random.default_rng(12345 + S * 100 + A)
        n_assign = 18 if S <= 3 else 10
        seen_pat = set(tuple(p) for _, p in patterns)
        tries = 0
        while len(patterns) < 4 + n_assign and tries < 200:
            tries += 1
            col = [int(rng.integers(0, S)) for _ in range(S)]
            if tuple(col) not in seen_pat:
                seen_pat.add(tuple(col)); patterns.append(("rand%d" % tries, col))
        for om in out_modes:
            for pnm, col in patterns:
                t2 = [trans[s][:] + [int(col[s])] for s in range(S)]
                o2 = [extend_out(out[s], om) for s in range(S)]
                add("alph_ext_%s_%s" % (om, pnm), t2, o2, S2=S, A2=A2)
    return variants


def table_valid(t):
    try:
        S, A = int(t["S"]), int(t["A"])
        tr, ou = t["trans"], t["out"]
        if len(tr) != S or len(ou) != S:
            return False
        for row in tr:
            if len(row) != A or any((not isinstance(x, int)) or x < 0 or x >= S for x in row):
                return False
        for row in ou:
            if len(row) != A or sorted(row) != list(range(A)):
                return False
        return True
    except Exception:
        return False


def screen_chunk(tables):
    """C-core screen + features for a chunk of table dicts; no ball."""
    out = []
    bad = 0
    by_sa = defaultdict(list)
    for t in tables:
        if not table_valid(t):
            bad += 1
            continue
        by_sa[(t["S"], t["A"])].append(t)
    if bad:
        print("screen_chunk skipped invalid tables:", bad, flush=True)
    for (S, A), items in by_sa.items():
        per = [[] for _ in items]
        tabs = [(x["trans"], x["out"]) for x in items]
        base_levels = 3 if A <= 4 else 2
        for n in range(1, base_levels + 1):
            res = automata_c.evaluate_level_batch(A, S, tabs, n, 120000, 200000, threads=1)
            for j, (order, classes, status) in enumerate(res):
                per[j].append({"n": n, "order": order, "classes": classes, "status": status})
        for j, it in enumerate(items):
            rows = sorted(per[j], key=lambda r: r["n"])
            f = lcr.features(rows)
            rec = dict(it)
            rec["rows"] = rows
            rec["features"] = dict(f)
            rec["hash"] = lcr.table_hash(it["trans"], it["out"])
            out.append(rec)
    return out


def cheap_rank(r):
    f = r.get("features") or {}
    if f.get("n_ok", 0) < 2 or f.get("finite"):
        return 99.0
    ac = f.get("alpha_class")
    cr = f.get("class_rate")
    at = f.get("alpha_trend")
    comp = f.get("comp_rate")
    sc = (ac if ac is not None else 0.8)
    sc += 0.4 * max(0.0, (cr or 0.0) - 0.8)
    sc += 0.25 * (comp if comp is not None else 1.0)
    if at is not None and at < 0:
        sc += 0.3 * at
    # slightly prefer target-sized states/alphabets
    sc += 0.02 * max(0, r["S"] - 4) + 0.02 * max(0, r["A"] - 4)
    return sc


def ball_chunk(records):
    out = []
    for r in records:
        S, A = r["S"], r["A"]
        m, R, cap = ball_params(S, A)
        try:
            k1 = lcr.table_k1_v2(r["trans"], r["out"], A)
            ball = lcr.ball_census_np(r["trans"], r["out"], A, m, R, cap)
        except Exception as exc:
            ball = {"status": "ERROR", "note": str(exc)}
            k1 = None
        f = dict(r.get("features") or {})
        f["k1_v2"] = k1
        r2 = dict(r)
        r2["features"] = f
        r2["ball"] = ball
        r2["flags"] = flags_from(f, ball) if ball.get("status") == "OK" else {
            "stage1_exponential_word_growth": False,
            "stage2_type_poor_ball": False,
            "stage3_class_budget": False,
            "stage2_proximity": 99.0, "neighborhood_score": 99.0}
        out.append(r2)
    return out


def select_ball_subset(screened, n_target=36):
    ok = [r for r in screened if (r.get("features") or {}).get("n_ok", 0) >= 2
          and not (r.get("features") or {}).get("finite")]
    ok.sort(key=lambda r: (cheap_rank(r), r.get("op", ""), r["hash"]))
    chosen = []
    seen = set()
    # diversity: up to 4 per (S,A) first
    per_sa = defaultdict(int)
    for r in ok:
        if len(chosen) >= n_target:
            break
        key = (r["S"], r["A"])
        if per_sa[key] < 5 and r["hash"] not in seen:
            seen.add(r["hash"]); chosen.append(r); per_sa[key] += 1
    for r in ok:
        if len(chosen) >= n_target:
            break
        if r["hash"] not in seen:
            seen.add(r["hash"]); chosen.append(r)
    return chosen


def atomic_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(obj, fh, default=str)
    os.replace(tmp, path)


def save_live(gen_logs, all_ball, path):
    rows = sorted(all_ball.values(), key=lambda r: (
        not r["flags"]["stage2_type_poor_ball"],
        not r["flags"]["stage1_exponential_word_growth"],
        r["flags"]["neighborhood_score"]))
    summary = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "generations": gen_logs,
        "n_ball": len(rows),
        "n_stage1": sum(1 for r in rows if r["flags"]["stage1_exponential_word_growth"]),
        "n_stage2": sum(1 for r in rows if r["flags"]["stage2_type_poor_ball"]),
        "n_stage1_2": sum(1 for r in rows if r["flags"]["stage1_exponential_word_growth"]
                          and r["flags"]["stage2_type_poor_ball"]),
        "top": [{
            "hash": r["hash"], "op": r.get("op"), "parent": r.get("parent"),
            "S": r["S"], "A": r["A"], "features": r.get("features"), "ball": r.get("ball"),
            "flags": r.get("flags")} for r in rows[:40]],
        "records": rows,
    }
    atomic_json(path, summary)


def mutate_table(parent, rng):
    S, A = parent["S"], parent["A"]
    if rng.random() < 0.15 and S < 6:
        # structured insertion variant then maybe mutate once
        vs = structured_variants(parent)
        if vs:
            v = vs[int(rng.integers(0, len(vs)))]
            return (v["trans"], v["out"], v["S"], v["A"])
    t, o = lcr.mutate((parent["trans"], parent["out"]), S, A, rng)
    return (t, o, S, A)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--seconds", type=int, default=300)
    ap.add_argument("--seed", type=int, default=20261215)
    args = ap.parse_args()
    t0 = time.time()
    deadline = t0 + args.seconds
    parents = load_parents()
    print("parents=%d" % len(parents), flush=True)
    raw = []
    # include parents themselves
    for p in parents:
        raw.append({"hash": p["hash"], "op": "parent", "parent": p["name"],
                    "S": p["S"], "A": p["A"], "trans": p["trans"], "out": p["out"]})
    for p in parents:
        for v in structured_variants(p):
            raw.append({"hash": lcr.table_hash(v["trans"], v["out"]),
                        "op": v["op"], "parent": p["name"],
                        "S": v["S"], "A": v["A"],
                        "trans": v["trans"], "out": v["out"]})
    # dedupe
    pool = {}
    for r in raw:
        pool.setdefault(r["hash"], r)
    print("initial structured pool unique=%d (raw=%d)" % (len(pool), len(raw)), flush=True)

    import multiprocessing as mp
    ctx = mp.get_context("spawn")
    all_ball = {}
    gen_logs = []
    rng = np.random.default_rng(args.seed)
    pool_list = list(pool.values())
    for gen in range(6):
        if not pool_list or time.time() >= deadline:
            break
        # screen in parallel
        chunks = [pool_list[i::args.workers] for i in range(args.workers)]
        with ctx.Pool(args.workers, initializer=worker_init) as px:
            screened_groups = px.map(screen_chunk, chunks)
        screened = [r for sub in screened_groups for r in sub]
        # dedupe screened by hash
        scr = {}
        for r in screened:
            if r["hash"] not in scr:
                scr[r["hash"]] = r
        screened = list(scr.values())
        subset = select_ball_subset(screened, n_target=42)
        if not subset:
            break
        # ball in parallel
        sel_chunks = [subset[i::args.workers] for i in range(args.workers)]
        with ctx.Pool(args.workers, initializer=worker_init) as px:
            ball_groups = px.map(ball_chunk, sel_chunks)
        ball_recs = [r for sub in ball_groups for r in sub]
        for r in ball_recs:
            if r["hash"] not in all_ball or r["flags"]["neighborhood_score"] < all_ball[r["hash"]]["flags"]["neighborhood_score"]:
                all_ball[r["hash"]] = r
        n1 = sum(1 for r in ball_recs if r["flags"]["stage1_exponential_word_growth"])
        n2 = sum(1 for r in ball_recs if r["flags"]["stage2_type_poor_ball"])
        n12 = sum(1 for r in ball_recs if r["flags"]["stage1_exponential_word_growth"]
                  and r["flags"]["stage2_type_poor_ball"])
        best = min(ball_recs, key=lambda r: r["flags"]["neighborhood_score"])
        gl = {"generation": gen, "pool": len(pool_list), "screened": len(screened),
              "ball_evaluated": len(ball_recs), "stage1": n1, "stage2": n2, "stage1_2": n12,
              "best_hash": best["hash"], "best_score": best["flags"]["neighborhood_score"],
              "best_h": (best.get("ball") or {}).get("h_type"),
              "best_margin": (best.get("ball") or {}).get("margin")}
        gen_logs.append(gl)
        print("GEN %d pool=%d screened=%d ball=%d s1=%d s2=%d s1&2=%d best=%s score=%.3f h=%s margin=%s elapsed=%.1fs" % (
            gen, gl["pool"], gl["screened"], gl["ball_evaluated"], n1, n2, n12,
            best["hash"][:10], gl["best_score"], gl["best_h"], gl["best_margin"],
            time.time() - t0), flush=True)
        try:
            save_live(gen_logs, all_ball, os.path.join(DATA, "smart_large_sa_live.json"))
        except Exception as exc:
            print("live save error", exc, flush=True)
        if time.time() >= deadline - 2:
            break
        # next generation: mutate top ball survivors + some screened top
        ball_sorted = sorted(all_ball.values(), key=lambda r: (
            not r["flags"]["stage1_exponential_word_growth"],
            r["flags"]["neighborhood_score"]))
        seeds = ball_sorted[:10]
        new_pool = {}
        for s in seeds:
            for _ in range(35):
                nt, no, nS, nA = mutate_table(s, rng)
                if not table_valid({"S": nS, "A": nA, "trans": nt, "out": no}):
                    continue
                h = lcr.table_hash(nt, no)
                if h in all_ball or h in new_pool:
                    continue
                new_pool[h] = {"hash": h, "op": "mutate_" + s.get("op", "parent"),
                               "parent": s.get("parent", s["hash"][:8]), "S": nS,
                               "A": nA, "trans": nt, "out": no}
        # add some structured variants from top new S/A parents
        for s in seeds[:4]:
            if s["S"] < 6:
                for v in structured_variants(s)[:20]:
                    h = lcr.table_hash(v["trans"], v["out"])
                    if h not in all_ball and h not in new_pool:
                        new_pool[h] = {"hash": h, "op": "gen_" + v["op"],
                                       "parent": s.get("parent", s["hash"][:8]),
                                       "S": v["S"], "A": v["A"],
                                       "trans": v["trans"], "out": v["out"]}
        pool_list = list(new_pool.values())
    recs = sorted(all_ball.values(), key=lambda r: (
        not r["flags"]["stage2_type_poor_ball"],
        not r["flags"]["stage1_exponential_word_growth"],
        r["flags"]["neighborhood_score"]))
    top = recs[:30]
    gap_axis4_batch(top, max_records=min(12, len(top)), horizon=3, timeout=120)
    for r in top:
        fl = r.get("flags") or {}
        if fl.get("stage1_exponential_word_growth") or fl.get("stage2_type_poor_ball"):
            try:
                r["stage4_exact"] = exact_stage4(
                    (r["trans"], r["out"]), r["A"], level=2, Rmax=8, order_cap=3000)
            except Exception as exc:
                r["stage4_exact"] = {"status": "ERROR", "note": str(exc)}
        else:
            r["stage4_exact"] = {"status": "NOT_RUN"}
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": time.time() - t0,
        "seconds_requested": args.seconds,
        "workers": args.workers,
        "parents": [p["name"] for p in parents],
        "generations": gen_logs,
        "n_unique_ball_evaluated": len(recs),
        "n_stage1": sum(1 for r in recs if r["flags"]["stage1_exponential_word_growth"]),
        "n_stage2": sum(1 for r in recs if r["flags"]["stage2_type_poor_ball"]),
        "n_stage3": sum(1 for r in recs if r["flags"]["stage3_class_budget"]),
        "n_stage1_2": sum(1 for r in recs if r["flags"]["stage1_exponential_word_growth"]
                          and r["flags"]["stage2_type_poor_ball"]),
        "records": recs,
    }
    with open(os.path.join(OUT, "smart_large_sa_results.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    with open(os.path.join(DATA, "smart_large_sa_results.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    cols = ["hash", "op", "parent", "S", "A", "k1_v2", "comp_rate", "alpha_class",
            "alpha_g", "alpha_trend", "class_rate", "order_rate",
            "stage1_exponential_word_growth", "stage2_type_poor_ball",
            "stage3_class_budget", "stage2_proximity", "neighborhood_score",
            "beta", "gamma_max", "margin", "h_type", "ball_last_ratio",
            "axis4_ball_generator_rank", "stage4_status", "stage4_h_exact"]
    with open(os.path.join(OUT, "smart_large_sa_results.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in recs:
            f = r.get("features") or {}; b = r.get("ball") or {}; fl = r.get("flags") or {}
            s4 = r.get("stage4_exact") or {}; fin = s4.get("final") or {}
            w.writerow({
                "hash": r["hash"], "op": r.get("op"), "parent": r.get("parent"),
                "S": r["S"], "A": r["A"], "k1_v2": f.get("k1_v2"),
                "comp_rate": f.get("comp_rate"), "alpha_class": f.get("alpha_class"),
                "alpha_g": f.get("alpha_g"), "alpha_trend": f.get("alpha_trend"),
                "class_rate": f.get("class_rate"), "order_rate": f.get("order_rate"),
                "stage1_exponential_word_growth": fl.get("stage1_exponential_word_growth"),
                "stage2_type_poor_ball": fl.get("stage2_type_poor_ball"),
                "stage3_class_budget": fl.get("stage3_class_budget"),
                "stage2_proximity": fl.get("stage2_proximity"),
                "neighborhood_score": fl.get("neighborhood_score"),
                "beta": b.get("beta"), "gamma_max": b.get("gamma_max"),
                "margin": b.get("margin"), "h_type": b.get("h_type"),
                "ball_last_ratio": b.get("ball_last_ratio"),
                "axis4_ball_generator_rank": r.get("axis4_ball_generator_rank"),
                "stage4_status": s4.get("status"), "stage4_h_exact": fin.get("h_exact"),
            })
    print("smart_large_sa: unique_ball=%d stage1=%d stage2=%d stage3=%d stage1&2=%d elapsed=%.1fs" % (
        len(recs), summary["n_stage1"], summary["n_stage2"], summary["n_stage3"],
        summary["n_stage1_2"], summary["elapsed_seconds"]))
    for r in recs[:12]:
        f = r["features"]; b = r.get("ball") or {}; fl = r["flags"]
        print("TOP", r["hash"][:10], r.get("op"), "S", r["S"], "A", r["A"],
              "k1", f.get("k1_v2"), "comp", f.get("comp_rate"), "alpha", f.get("alpha_class"),
              "h", b.get("h_type"), "margin", b.get("margin"), "beta", b.get("beta"),
              "ratio", b.get("ball_last_ratio"), "s1", fl["stage1_exponential_word_growth"],
              "s2", fl["stage2_type_poor_ball"], "score", round(fl["neighborhood_score"], 3))


if __name__ == "__main__":
    main()
