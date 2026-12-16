#!/usr/bin/env python3
"""Force-engineer the best stage-2 near-miss automaton (osin_01_4e11231e)
by systematic local engineering around its explicit Mealy table.

Keeps root outputs in the 3-power family {identity, 3-cycles} so level
quotients remain 3-groups.  Enumerates 1/2 transition-entry changes on all
states, output-permutation changes among 3-cycles, combined changes, and
single-state insertion variants.  Screens with C-core, Myhill-Nerode
minimization, ball census at m=3 (A=4, degree64), R=8, cap=30000; top
hits are rechecked with cap=50000 and exact stage-4 at level 3.

Single-core script, pinned to the last free core at nice 19 when run while
other search workers are active.

Usage: python3 scripts/engineer_nearmiss.py
"""
import itertools, json, math, os, sys, time
from datetime import datetime, timezone

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c
import long_candidate_run as lcr
from post_run_filter import seed_to_table0, minimize_mealy
from counterexample_extrapolation import exact_stage4
from smart_large_sa_search import atomic_json

try:
    os.nice(19)
    cpus = sorted(os.sched_getaffinity(0))
    if len(cpus) > 1:
        os.sched_setaffinity(0, {cpus[-1]})
except Exception:
    pass

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")


def three_cycles(A):
    out = []
    for a, b, c in itertools.combinations(range(A), 3):
        p1 = list(range(A)); p1[a], p1[b], p1[c] = b, c, a
        p2 = list(range(A)); p2[a], p2[c], p2[b] = b, a, c
        out.append(tuple(p1)); out.append(tuple(p2))
    return sorted(set(out))


def build_variants(trans, out, A):
    S = len(trans)
    cycs = three_cycles(A)
    variants = {}
    def add(label, t, o):
        if len(t) != len(o):
            return
        h = lcr.table_hash(t, o)
        if h not in variants:
            variants[h] = {"hash": h, "label": label, "S": len(t), "A": A,
                           "trans": [r[:] for r in t], "out": [list(r) for r in o]}
    # elementary transition changes: all (s,x,newval)
    elem = []
    for s in range(S):
        for x in range(A):
            cur = trans[s][x]
            for v in range(S):
                if v != cur:
                    elem.append(("t", s, x, v))
    # output changes to any other 3-cycle for active states (all states maybe)
    out_changes = []
    for s in range(S):
        cur = tuple(out[s])
        for p in cycs:
            if p != cur:
                out_changes.append(("o", s, p))
    def apply(changes):
        t = [row[:] for row in trans]; o = [row[:] for row in out]
        for ch in changes:
            if ch[0] == "t":
                _, s, x, v = ch; t[s][x] = v
            else:
                _, s, p = ch; o[s] = list(p)
        return t, o
    add("parent", trans, out)
    for e in elem:
        t, o = apply([e]); add("one_t", t, o)
    for e1, e2 in itertools.combinations(elem, 2):
        t, o = apply([e1, e2]); add("two_t", t, o)
    for ch in out_changes:
        t, o = apply([ch]); add("one_o", t, o)
    for c1, c2 in itertools.combinations(out_changes, 2):
        t, o = apply([c1, c2]); add("two_o", t, o)
    # sample/all combined one trans + one output only for active states outputs (limit)
    active_out = [c for c in out_changes if c[1] != 0]
    for e in elem:
        for ch in active_out:
            t, o = apply([e, ch]); add("t_plus_o", t, o)
    # single-state insertion variants
    new_states = []
    for p in cycs:
        new_states.append(list(p))
    rng = np.random.default_rng(20261216)
    for trial in range(120):
        t = [row[:] for row in trans]
        o = [list(row) for row in out]
        new_row = [int(rng.integers(0, S + 1)) for _ in range(A)]
        t.append(new_row)
        o.append(list(new_states[int(rng.integers(0, len(new_states)))]))
        # wire some existing transitions into the new state
        for _ in range(int(rng.integers(1, 3))):
            s = int(rng.integers(0, S)); x = int(rng.integers(0, A))
            t[s][x] = S
        add("insert_state", t, o)
    return list(variants.values())


def main():
    t0 = time.time()
    seeds = json.load(open(os.path.join(DATA, "osin_seed_batch.json")))["seeds"]
    base = [s for s in seeds if s["name"] == "osin_01_4e11231e"][0]
    trans, out, A = seed_to_table0(base)
    variants = build_variants(trans, out, A)
    print("engineer: base S=%d A=%d variants=%d" % (len(trans), A, len(variants)), flush=True)
    # C screen in batches by (S,A)
    from collections import defaultdict
    by_sa = defaultdict(list)
    for v in variants:
        by_sa[(v["S"], v["A"])].append(v)
    records = []
    for (S, A2), items in by_sa.items():
        tabs = [(v["trans"], v["out"]) for v in items]
        per = [[] for _ in items]
        for n in range(1, 4):
            res = automata_c.evaluate_level_batch(A2, S, tabs, n, 20000, 200000, threads=1)
            for j, (order, classes, status) in enumerate(res):
                per[j].append({"n": n, "order": order, "classes": classes, "status": status})
        for j, v in enumerate(items):
            rt, ro, ms = minimize_mealy(v["trans"], v["out"], A2)
            rows = sorted(per[j], key=lambda r: r["n"])
            f = lcr.features(rows)
            f = dict(f); f["k1_v2"] = ms["nontrivial_states"]
            rec = dict(v); rec["minimization"] = ms; rec["features"] = f; rec["rows"] = rows
            records.append(rec)
    print("screened %d elapsed=%.1fs" % (len(records), time.time() - t0), flush=True)
    eligible = [r for r in records if r["features"].get("n_ok", 0) >= 2
                and not r["features"].get("finite")]
    print("eligible nonfinite=%d" % len(eligible), flush=True)
    # ball subset: all if <=260 else heuristic top
    def hrank(r):
        f = r["features"]
        return (f.get("alpha_class") if f.get("alpha_class") is not None else 0.8) + \
               0.4 * max(0.0, (f.get("class_rate") or 0) - 0.8)
    eligible.sort(key=lambda r: (hrank(r), r["hash"]))
    ball_subset = eligible[:260]
    print("ball subset=%d" % len(ball_subset), flush=True)
    for idx, r in enumerate(ball_subset):
        try:
            ball = lcr.ball_census_np(r["trans"], r["out"], r["A"], 3, 8, 30000)
        except Exception as exc:
            ball = {"status": "ERROR", "note": str(exc)}
        b = ball or {}
        ok = b.get("status") == "OK"
        ht = b.get("h_type", 9.0); margin = b.get("margin", 9.0)
        beta = b.get("beta", 0.0); ratio = b.get("ball_last_ratio") or 0.0
        s1 = ok and beta > 0.6 and ratio > 1.5 and not b.get("ball_capped")
        s2 = ok and not b.get("ball_capped") and ht <= 0.35 and margin <= 0.05
        r["ball"] = ball
        r["flags"] = {"stage1": bool(s1), "stage2": bool(s2),
                      "capped": bool(b.get("ball_capped")),
                      "margin": margin, "h_type": ht}
        if (idx + 1) % 50 == 0:
            print("ball %d/%d elapsed=%.1fs" % (idx + 1, len(ball_subset), time.time() - t0), flush=True)
    def key(r):
        b = r.get("ball") or {}; fl = r.get("flags") or {}
        return (not (fl.get("stage1") and fl.get("stage2")),
                not fl.get("stage1"),
                b.get("margin", 99), b.get("h_type", 99))
    ball_subset.sort(key=key)
    verified = []
    for r in ball_subset[:20]:
        b2 = lcr.ball_census_np(r["trans"], r["out"], r["A"], 3, 8, 80000)
        s1 = b2.get("status") == "OK" and b2.get("beta", 0) > 0.6 and (b2.get("ball_last_ratio") or 0) > 1.5 and not b2.get("ball_capped")
        s2 = b2.get("status") == "OK" and not b2.get("ball_capped") and b2.get("h_type", 9) <= 0.35 and b2.get("margin", 9) <= 0.05
        ex = exact_stage4((r["trans"], r["out"]), r["A"], level=3, Rmax=8, order_cap=10000, ball_cap=15000)
        verified.append({"hash": r["hash"], "label": r.get("label"), "S": r["S"], "A": r["A"],
                         "features": r["features"], "rows": r["rows"],
                         "first_ball": r["ball"], "verified_ball": b2,
                         "verified_flags": {"stage1": bool(s1), "stage2": bool(s2)},
                         "stage4_level3": ex, "trans": r["trans"], "out": r["out"]})
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": time.time() - t0,
        "base": base["name"], "n_variants": len(variants),
        "n_screened": len(records), "n_eligible": len(eligible),
        "n_ball": len(ball_subset),
        "n_stage1_proxy": sum(1 for r in ball_subset if r["flags"].get("stage1")),
        "n_stage2_proxy": sum(1 for r in ball_subset if r["flags"].get("stage2")),
        "n_stage1_2_proxy": sum(1 for r in ball_subset if r["flags"].get("stage1") and r["flags"].get("stage2")),
        "records": [{k: v for k, v in r.items() if k not in ("trans", "out")} for r in ball_subset],
        "verified_top": verified,
    }
    atomic_json(os.path.join(OUT, "engineered_nearmiss_results.json"), summary)
    atomic_json(os.path.join(DATA, "engineered_nearmiss_results.json"), summary)
    print("engineer done variants=%d eligible=%d ball=%d s1=%d s2=%d s1&2=%d elapsed=%.1fs" % (
        len(variants), len(eligible), len(ball_subset),
        summary["n_stage1_proxy"], summary["n_stage2_proxy"],
        summary["n_stage1_2_proxy"], summary["elapsed_seconds"]))
    for r in ball_subset[:15]:
        b = r.get("ball") or {}; fl = r.get("flags") or {}; f = r["features"]
        print("TOP", r["hash"][:10], r.get("label"), "S", r["S"], "k1", f.get("k1_v2"),
              "alpha", round(f.get("alpha_class") or 0, 3), "h", round(b.get("h_type") or 0, 4),
              "margin", round(b.get("margin") or 0, 4), "beta", round(b.get("beta") or 0, 3),
              "ratio", round(b.get("ball_last_ratio") or 0, 2), "ball", b.get("ball"),
              "capped", b.get("ball_capped"), "s1", fl.get("stage1"), "s2", fl.get("stage2"))
    for v in verified[:10]:
        b = v["verified_ball"]; ex = v["stage4_level3"]
        print("VERIFY", v["hash"][:10], "h", round(b.get("h_type") or 0, 4),
              "margin", round(b.get("margin") or 0, 4), "ratio", round(b.get("ball_last_ratio") or 0, 2),
              "ball", b.get("ball"), "capped", b.get("ball_capped"),
              "flags", v["verified_flags"], "exact3", ex.get("status"),
              ex.get("final"), "reject", ex.get("stage4_reject_class_rich"))


if __name__ == "__main__":
    main()
