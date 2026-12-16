#!/usr/bin/env python3
"""Synthetic search of 2-active-state 3-cycle automata (near-miss family)
to try pushing the dominant cycle-type fiber past the stage-2 boundary.

States: 0 = trivial identity state (out id, trans fixed), 1 = a, 2 = b.
Both active states have output permutation the 3-cycle (0 1 2), fixing
extra letters for A>3.  All transition entries of states 1 and 2 range over
{0,1,2}.  Exhaustive for A=3 (729 tables) and A=4 (6561 tables).

Screening: Myhill-Nerode minimal states (keep k1_v2=2), C-core levels
1..3, ball census at level m=4 (A=3, degree81) or m=3 (A=4, degree64),
R=8, capped; then top candidates are re-verified with larger cap and exact
stage-4 at level 3.

Usage: python3 scripts/synthetic_nearmiss_search.py --A 3 [--cap 5000]
"""
import argparse, collections, itertools, json, math, os, sys, time
from datetime import datetime, timezone

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c
import long_candidate_run as lcr
from post_run_filter import minimize_mealy
from smart_large_sa_search import table_valid, worker_init, atomic_json
from counterexample_extrapolation import exact_stage4

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
A3_M = 4
A4_M = 3


def gen_tables(A):
    out_id = list(range(A))
    cyc = [(i + 1) % 3 if i < 3 else i for i in range(A)]
    if A >= 3:
        cyc[0], cyc[1], cyc[2] = 1, 2, 0
    out_rows = [out_id, cyc, cyc]
    tables = []
    # transitions for state1, state2 each A entries in {0,1,2}
    for t1 in itertools.product(range(3), repeat=A):
        for t2 in itertools.product(range(3), repeat=A):
            trans = [[0] * A, list(t1), list(t2)]
            tables.append({"trans": trans, "out": [r[:] for r in out_rows], "S": 3, "A": A})
    return tables


def eval_chunk(args):
    tables, cap = args
    results = []
    by = {}
    # group by (S,A) but all same S/A; batch C screen levels1..3
    A = tables[0]["A"]; S = tables[0]["S"]
    tabs = [(t["trans"], t["out"]) for t in tables]
    per = [[] for _ in tables]
    for n in range(1, 4):
        res = automata_c.evaluate_level_batch(A, S, tabs, n, 120000, 200000, threads=1)
        for j, (order, classes, status) in enumerate(res):
            per[j].append({"n": n, "order": order, "classes": classes, "status": status})
    for j, t in enumerate(tables):
        red_t, red_o, mstats = minimize_mealy(t["trans"], t["out"], A)
        rows = sorted(per[j], key=lambda x: x["n"])
        f = lcr.features(rows)
        f = dict(f)
        f["k1_v2"] = mstats["nontrivial_states"]
        rec = {"hash": lcr.table_hash(t["trans"], t["out"]),
               "S": S, "A": A, "trans": t["trans"], "out": t["out"],
               "minimization": mstats, "features": f, "rows": rows}
        # keep only genuine 2-active-state candidates
        if mstats["nontrivial_states"] != 2 or f.get("n_ok", 0) < 2 or f.get("finite"):
            results.append(rec)
            continue
        m = A3_M if A == 3 else A4_M
        try:
            ball = lcr.ball_census_np(t["trans"], t["out"], A, m, 8, cap)
        except Exception as exc:
            ball = {"status": "ERROR", "note": str(exc)}
        rec["ball"] = ball
        b = ball or {}
        ok = b.get("status") == "OK"
        ht = b.get("h_type", 9.0); margin = b.get("margin", 9.0)
        beta = b.get("beta", 0.0); ratio = b.get("ball_last_ratio") or 0.0
        s1 = ok and beta > 0.6 and ratio > 1.5 and not b.get("ball_capped")
        s2 = ok and not b.get("ball_capped") and ht <= 0.35 and margin <= 0.05
        rec["flags"] = {"stage1": bool(s1), "stage2": bool(s2),
                        "capped": bool(b.get("ball_capped")),
                        "margin": margin, "h_type": ht}
        results.append(rec)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--A", type=int, default=3)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--cap", type=int, default=5000)
    ap.add_argument("--tag", default="")
    args = ap.parse_args()
    t0 = time.time()
    tables = gen_tables(args.A)
    print("synthetic near-miss search A=%d tables=%d cap=%d" % (args.A, len(tables), args.cap), flush=True)
    # chunks of 30 tables per task
    jobs = []
    for i in range(0, len(tables), 30):
        jobs.append((tables[i:i + 30], args.cap))
    import multiprocessing as mp
    ctx = mp.get_context("spawn")
    all_recs = []
    with ctx.Pool(args.workers, initializer=worker_init) as pool:
        for idx, rs in enumerate(pool.imap_unordered(eval_chunk, jobs)):
            all_recs.extend(rs)
            if (idx + 1) % 20 == 0:
                print("progress chunks %d/%d recs=%d elapsed=%.1fs" % (
                    idx + 1, len(jobs), len(all_recs), time.time() - t0), flush=True)
    # analyze
    valid = [r for r in all_recs if r.get("ball") is not None]
    nonfinite = [r for r in valid if r["features"].get("k1_v2") == 2 and r["features"].get("n_ok", 0) >= 2
                 and not r["features"].get("finite")]
    def key(r):
        b = r.get("ball") or {}; fl = r.get("flags") or {}
        return (not fl.get("stage1"), not fl.get("stage2"), b.get("margin", 99), b.get("h_type", 99))
    ranked = sorted(nonfinite, key=key)
    top = ranked[:30]
    # verify top with larger cap (50000) and exact stage4 level3
    verified = []
    for r in top[:12]:
        A = r["A"]; m = A3_M if A == 3 else A4_M
        b2 = lcr.ball_census_np(r["trans"], r["out"], A, m, 8, 50000)
        s1 = b2.get("status") == "OK" and b2.get("beta", 0) > 0.6 and (b2.get("ball_last_ratio") or 0) > 1.5 and not b2.get("ball_capped")
        s2 = b2.get("status") == "OK" and not b2.get("ball_capped") and b2.get("h_type", 9) <= 0.35 and b2.get("margin", 9) <= 0.05
        ex = exact_stage4((r["trans"], r["out"]), A, level=3, Rmax=8, order_cap=10000, ball_cap=15000)
        verified.append({"hash": r["hash"], "first_ball": r["ball"], "verified_ball": b2,
                         "flags_verified": {"stage1": bool(s1), "stage2": bool(s2)},
                         "features": r["features"], "rows": r["rows"],
                         "stage4_level3": ex, "trans": r["trans"], "out": r["out"]})
    tag = ("_" + args.tag) if args.tag else ""
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "A": args.A, "n_tables": len(tables), "cap": args.cap,
        "elapsed_seconds": time.time() - t0,
        "n_nontrivial1": sum(1 for r in all_recs if r["features"].get("k1_v2") == 1),
        "n_k1_2_valid": len(nonfinite),
        "n_stage1_proxy": sum(1 for r in nonfinite if (r.get("flags") or {}).get("stage1")),
        "n_stage2_proxy": sum(1 for r in nonfinite if (r.get("flags") or {}).get("stage2")),
        "top_records": [{k: v for k, v in r.items() if k != "trans" and k != "out"} for r in ranked[:200]],
        "verified_top": verified,
    }
    atomic_json(os.path.join(OUT, "synthetic_nearmiss_A%d%s_results.json" % (args.A, tag)), summary)
    atomic_json(os.path.join(DATA, "synthetic_nearmiss_A%d%s_results.json" % (args.A, tag)), summary)
    print("synthetic A=%d done tables=%d k1_2_valid=%d stage1_proxy=%d stage2_proxy=%d elapsed=%.1fs" % (
        args.A, len(tables), len(nonfinite),
        summary["n_stage1_proxy"], summary["n_stage2_proxy"], summary["elapsed_seconds"]))
    for r in ranked[:15]:
        b = r.get("ball") or {}; fl = r.get("flags") or {}; f = r["features"]
        print("TOP", r["hash"][:10], "alpha", round(f.get("alpha_class") or 0, 3),
              "h", round(b.get("h_type") or 0, 4), "margin", round(b.get("margin") or 0, 4),
              "beta", round(b.get("beta") or 0, 3), "ratio", round(b.get("ball_last_ratio") or 0, 2),
              "capped", b.get("ball_capped"), "s1", fl.get("stage1"), "s2", fl.get("stage2"),
              "trans", r["trans"], "out", r["out"])
    for v in verified[:8]:
        b = v["verified_ball"]; ex = v["stage4_level3"]
        print("VERIFY", v["hash"][:10], "h", b.get("h_type"), "margin", b.get("margin"),
              "ball", b.get("ball"), "ratio", b.get("ball_last_ratio"), "capped", b.get("ball_capped"),
              "flags", v["flags_verified"], "exact3", ex.get("status"), ex.get("final"),
              "reject", ex.get("stage4_reject_class_rich"))


if __name__ == "__main__":
    main()
