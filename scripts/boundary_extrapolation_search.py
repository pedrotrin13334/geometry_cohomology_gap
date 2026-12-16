#!/usr/bin/env python3
"""Focused boundary extrapolation with the new extrapolation seeds.

Target boundary (extrapolated from the near-miss frontier in actual sieve
ball coordinates, not from raw profile coordinates alone):

    p1 = a3t_cc348c382f  (h_type=0.3385, margin=0.1115)
    p2 = a2t_ef03468c01  (h_type=0.2079, margin=0.0408)
    p3 = p2 + (p2 - p1)  -> h_type=0.0774, margin=-0.0299

Parents include the 19 ingested counterexample seeds, the strongest
near-miss anchors, and top stage-1 smart-large records.

Search: parallel mutation/structured beam with C-core screening, ball
census, boundary-proximity scoring, live checkpoints, exact stage-4 checks
and GAP axis-4 on finalists.  Desktop safety: 6 spawn workers, nice 19,
last two cores reserved.

Usage: python3 scripts/boundary_extrapolation_search.py [--seconds 240]
"""
import argparse
import csv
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
import long_candidate_run as lcr
from post_run_filter import seed_to_table0
from smart_large_sa_search import (screen_chunk, ball_chunk, table_valid,
                                   structured_variants, worker_init, cheap_rank,
                                   atomic_json)
from counterexample_extrapolation import exact_stage4, gap_axis4_batch

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")

P1 = {"name": "a3t_cc348c382f", "h_type": 0.33850627513777626,
      "margin": 0.1115, "alpha": 0.44490583982426424, "beta": 1.1046}
P2 = {"name": "a2t_ef03468c01", "h_type": 0.20794415416798356,
      "margin": 0.0408, "alpha": 0.5406867622277892, "beta": 0.9846}
TARGET = {"h_type": 2 * P2["h_type"] - P1["h_type"],
          "margin": 2 * P2["margin"] - P1["margin"]}


def load_parents():
    out = []
    seen = set()

    def add(name, source, S, A, trans, out_, extra=None):
        if not table_valid({"S": S, "A": A, "trans": trans, "out": out_}):
            return
        h = lcr.table_hash(trans, out_)
        if h in seen:
            return
        seen.add(h)
        rec = {"name": name, "source": source, "S": S, "A": A,
               "trans": trans, "out": out_, "hash": h}
        if extra:
            rec.update(extra)
        out.append(rec)

    # 1) the 19 new ingested counterexample seeds
    p = os.path.join(DATA, "counterexample_seed_batch.json")
    if os.path.exists(p):
        for s in json.load(open(p)).get("seeds", []):
            tr, ou, A = seed_to_table0(s)
            add(s["name"], "counterexample_seed", len(tr), A, tr, ou)
    # 2) near-miss anchors and key atlas candidates
    reps = lcr.load_atlas_reps()
    for nm in ["a2t_ef03468c01", "a3t_cc348c382f", "a3t_d50e0cd179",
               "a2t_79bbe62a34", "a2t_78170470ab", "a3t_f8b0e37818",
               "a3_cf9be944d3", "a3_af24d37a59"]:
        if nm in reps:
            r = reps[nm]
            add(nm, "anchor", r["S"], r["A"], r["trans"], r["out"])
    # 3) top stage-1 smart-large records
    p = os.path.join(OUT, "smart_large_sa_results.json")
    if os.path.exists(p):
        recs = json.load(open(p)).get("records", [])
        recs = [r for r in recs if r.get("trans") and r.get("out")
                and (r.get("flags") or {}).get("stage1_exponential_word_growth")]
        recs.sort(key=lambda r: (r.get("flags") or {}).get("neighborhood_score", 99))
        for r in recs[:8]:
            add("smart_" + r["hash"][:8], "smart_large", r["S"], r["A"],
                r["trans"], r["out"])
    return out


def ball_params(S, A):
    if A == 2:
        return 6, 8, 5000
    if A == 3:
        return (4 if S <= 3 else 3), 8, 5000
    if A == 4:
        return 3, 8, 5000
    return 2, 8, 5000


def boundary_flags(feat, ball):
    b = ball or {}
    ok = b.get("status") == "OK"
    ht = b.get("h_type", 9.0)
    margin = b.get("margin", 9.0)
    beta = b.get("beta", 0.0)
    ratio = b.get("ball_last_ratio") or 0.0
    s1 = ((not feat.get("finite")) and ok and beta > 0.6 and ratio > 1.5
          and not b.get("ball_capped"))
    s2 = bool(ok and ht <= 0.35 and margin <= 0.05)
    ac = feat.get("alpha_class")
    s3 = ((ac is not None and ac <= 0.4) or
          (feat.get("alpha_trend") is not None and feat["alpha_trend"] <= -0.2) or
          (feat.get("class_rate") is not None and feat["class_rate"] <= 0.8))
    if ok:
        dist = math.sqrt(((ht - TARGET["h_type"]) / 0.15) ** 2 +
                         ((margin - TARGET["margin"]) / 0.08) ** 2)
        score = (0.0 if s1 else 3.0) + dist
        score += 1.5 * max(0.0, margin - 0.05) + 0.5 * max(0.0, ht - 0.35)
        if ac is not None:
            score += 0.3 * max(0.0, ac - 0.4)
        if s2:
            score -= 1.5
        if s3:
            score -= 0.5
    else:
        dist = 99.0
        score = 99.0
    return {"stage1_exponential_word_growth": bool(s1),
            "stage2_type_poor_ball": bool(s2),
            "stage3_class_budget": bool(s3),
            "boundary_distance": dist, "boundary_score": score}


def choose_ball_subset(screened, n_target=60):
    ok = [r for r in screened if (r.get("features") or {}).get("n_ok", 0) >= 2
          and not (r.get("features") or {}).get("finite")]
    if not ok:
        return []

    def hrank(r):
        f = r.get("features") or {}
        ac = f.get("alpha_class")
        cr = f.get("class_rate")
        at = f.get("alpha_trend")
        sc = cheap_rank(r)
        if at is not None and at < 0:
            sc += 0.5 * at
        # include source/diversity not in rank
        return (ac if ac is not None else 0.8) + 0.4 * max(0.0, (cr or 0) - 0.8) \
            + (0.3 * at if at is not None and at < 0 else 0.0) \
            + 0.02 * max(0, r["S"] - 4) + 0.02 * max(0, r["A"] - 4)

    ok.sort(key=lambda r: (hrank(r), r["hash"]))
    chosen = []
    seen = set()
    parent_counts = defaultdict(int)
    for r in ok:
        if len(chosen) >= n_target:
            break
        p = r.get("parent", r.get("source", ""))
        if parent_counts[p] < 4 and r["hash"] not in seen:
            seen.add(r["hash"]); chosen.append(r); parent_counts[p] += 1
    for r in ok:
        if len(chosen) >= n_target:
            break
        if r["hash"] not in seen:
            seen.add(r["hash"]); chosen.append(r)
    return chosen


def mutate_parent(parent, rng):
    S, A = parent["S"], parent["A"]
    if rng.random() < 0.12 and S < 6:
        vs = structured_variants(parent)
        if vs:
            v = vs[int(rng.integers(0, len(vs)))]
            return v["trans"], v["out"], v["S"], v["A"]
    t, o = lcr.mutate((parent["trans"], parent["out"]), S, A, rng)
    return t, o, S, A


def save_live(gen_logs, archive, path):
    recs = sorted(archive.values(), key=lambda r: (
        not r["boundary_flags"]["stage1_exponential_word_growth"],
        not r["boundary_flags"]["stage2_type_poor_ball"],
        r["boundary_flags"]["boundary_score"]))
    summary = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "target": TARGET, "p1": P1, "p2": P2,
        "generations": gen_logs,
        "n_ball": len(recs),
        "n_stage1": sum(1 for r in recs if r["boundary_flags"]["stage1_exponential_word_growth"]),
        "n_stage2": sum(1 for r in recs if r["boundary_flags"]["stage2_type_poor_ball"]),
        "n_stage1_2": sum(1 for r in recs if r["boundary_flags"]["stage1_exponential_word_growth"]
                          and r["boundary_flags"]["stage2_type_poor_ball"]),
        "records": recs,
    }
    atomic_json(path, summary)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--seconds", type=int, default=240)
    ap.add_argument("--seed", type=int, default=20261216)
    args = ap.parse_args()
    t0 = time.time()
    deadline = t0 + args.seconds
    parents = load_parents()
    print("boundary parents=%d: %s" % (len(parents), [p["name"] for p in parents]), flush=True)
    print("boundary extrapolation target: h_type=%.6f margin=%.6f" % (
        TARGET["h_type"], TARGET["margin"]), flush=True)
    rng = np.random.default_rng(args.seed)
    # initial pool = parents + mutations of each parent
    initial = []
    seen = set()
    for p in parents:
        rec = dict(p)
        rec["op"] = "parent"
        rec["parent"] = p["name"]
        if rec["hash"] not in seen:
            seen.add(rec["hash"]); initial.append(rec)
        for _ in range(28):
            nt, no, nS, nA = mutate_parent(p, rng)
            if not table_valid({"S": nS, "A": nA, "trans": nt, "out": no}):
                continue
            h = lcr.table_hash(nt, no)
            if h in seen:
                continue
            seen.add(h)
            initial.append({"hash": h, "op": "init_mutate", "parent": p["name"],
                             "S": nS, "A": nA, "trans": nt, "out": no})
    print("boundary initial pool=%d" % len(initial), flush=True)
    import multiprocessing as mp
    ctx = mp.get_context("spawn")
    archive = {}
    gen_logs = []
    live_path = os.path.join(DATA, "boundary_extrapolation_live.json")
    pool_list = initial
    for gen in range(7):
        if not pool_list or time.time() >= deadline:
            break
        # screen in parallel
        chunks = [pool_list[i::args.workers] for i in range(args.workers)]
        with ctx.Pool(args.workers, initializer=worker_init) as px:
            groups = px.map(screen_chunk, chunks)
        screened = {}
        for sub in groups:
            for r in sub:
                screened.setdefault(r["hash"], r)
        screened = list(screened.values())
        subset = choose_ball_subset(screened, n_target=60)
        if not subset:
            break
        sel_chunks = [subset[i::args.workers] for i in range(args.workers)]
        with ctx.Pool(args.workers, initializer=worker_init) as px:
            bgroups = px.map(ball_chunk, sel_chunks)
        ball_recs = [r for sub in bgroups for r in sub if table_valid(
            {"S": r["S"], "A": r["A"], "trans": r["trans"], "out": r["out"]})]
        for r in ball_recs:
            bf = boundary_flags(r.get("features") or {}, r.get("ball") or {})
            r["boundary_flags"] = bf
            r["parent"] = r.get("parent") or r.get("source") or r.get("op")
            old = archive.get(r["hash"])
            if old is None or bf["boundary_score"] < old["boundary_flags"]["boundary_score"]:
                archive[r["hash"]] = r
        n1 = sum(1 for r in ball_recs if r["boundary_flags"]["stage1_exponential_word_growth"])
        n2 = sum(1 for r in ball_recs if r["boundary_flags"]["stage2_type_poor_ball"])
        n12 = sum(1 for r in ball_recs if r["boundary_flags"]["stage1_exponential_word_growth"]
                  and r["boundary_flags"]["stage2_type_poor_ball"])
        best = min(ball_recs, key=lambda r: r["boundary_flags"]["boundary_score"])
        gl = {"gen": gen, "pool": len(pool_list), "screened": len(screened),
              "ball": len(ball_recs), "s1": n1, "s2": n2, "s1_2": n12,
              "best_hash": best["hash"], "best_score": best["boundary_flags"]["boundary_score"],
              "best_h": (best.get("ball") or {}).get("h_type"),
              "best_margin": (best.get("ball") or {}).get("margin"),
              "best_beta": (best.get("ball") or {}).get("beta")}
        gen_logs.append(gl)
        print("GEN %d pool=%d screened=%d ball=%d s1=%d s2=%d s1&2=%d best=%s score=%.3f h=%s margin=%s elapsed=%.1fs" % (
            gen, gl["pool"], gl["screened"], gl["ball"], n1, n2, n12,
            best["hash"][:10], gl["best_score"], gl["best_h"], gl["best_margin"],
            time.time() - t0), flush=True)
        save_live(gen_logs, archive, live_path)
        if time.time() >= deadline - 1:
            break
        # next generation: mutate top archived boundary survivors + random crossover/mutations
        ar_sorted = sorted(archive.values(), key=lambda r: (
            not r["boundary_flags"]["stage1_exponential_word_growth"],
            not r["boundary_flags"]["stage2_type_poor_ball"],
            r["boundary_flags"]["boundary_score"]))
        seeds = ar_sorted[:14]
        new_pool = {}
        for s in seeds:
            for _ in range(30):
                if rng.random() < 0.04:
                    # cross two parents by recombining state rows at random
                    s2 = seeds[int(rng.integers(0, len(seeds)))]
                    if s2["S"] == s["S"] and s2["A"] == s["A"]:
                        t = [row[:] if rng.random() < 0.5 else s2["trans"][i][:]
                             for i, row in enumerate(s["trans"])]
                        o = [row[:] if rng.random() < 0.5 else s2["out"][i][:]
                             for i, row in enumerate(s["out"])]
                        nt, no, nS, nA = t, o, s["S"], s["A"]
                    else:
                        nt, no, nS, nA = mutate_parent(s, rng)
                else:
                    nt, no, nS, nA = mutate_parent(s, rng)
                if not table_valid({"S": nS, "A": nA, "trans": nt, "out": no}):
                    continue
                h = lcr.table_hash(nt, no)
                if h in archive or h in new_pool:
                    continue
                new_pool[h] = {"hash": h, "op": "boundary_mutate",
                               "parent": s.get("parent", s["hash"][:8]),
                               "S": nS, "A": nA, "trans": nt, "out": no}
        pool_list = list(new_pool.values())
    recs = sorted(archive.values(), key=lambda r: (
        not r["boundary_flags"]["stage2_type_poor_ball"],
        not r["boundary_flags"]["stage1_exponential_word_growth"],
        r["boundary_flags"]["boundary_score"]))
    top = recs[:30]
    gap_axis4_batch(top, max_records=min(12, len(top)), horizon=3, timeout=120)
    for r in top:
        fl = r["boundary_flags"]
        if fl["stage1_exponential_word_growth"] or fl["stage2_type_poor_ball"]:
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
        "parents": [p["name"] for p in parents],
        "target": TARGET, "p1": P1, "p2": P2,
        "generations": gen_logs,
        "n_ball_unique": len(recs),
        "n_stage1": sum(1 for r in recs if r["boundary_flags"]["stage1_exponential_word_growth"]),
        "n_stage2": sum(1 for r in recs if r["boundary_flags"]["stage2_type_poor_ball"]),
        "n_stage1_2": sum(1 for r in recs if r["boundary_flags"]["stage1_exponential_word_growth"]
                          and r["boundary_flags"]["stage2_type_poor_ball"]),
        "n_stage3": sum(1 for r in recs if r["boundary_flags"]["stage3_class_budget"]),
        "records": recs,
    }
    atomic_json(os.path.join(OUT, "boundary_extrapolation_results.json"), summary)
    atomic_json(os.path.join(DATA, "boundary_extrapolation_results.json"), summary)
    cols = ["hash", "op", "parent", "S", "A", "k1_v2", "comp_rate", "alpha_class",
            "alpha_g", "alpha_trend", "class_rate", "order_rate",
            "stage1_exponential_word_growth", "stage2_type_poor_ball",
            "stage3_class_budget", "boundary_distance", "boundary_score",
            "beta", "gamma_max", "margin", "h_type", "ball_last_ratio",
            "axis4_ball_generator_rank", "stage4_status", "stage4_h_exact"]
    with open(os.path.join(OUT, "boundary_extrapolation_results.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in recs:
            f = r.get("features") or {}; b = r.get("ball") or {}; fl = r["boundary_flags"]
            s4 = r.get("stage4_exact") or {}; fin = s4.get("final") or {}
            w.writerow({
                "hash": r["hash"], "op": r.get("op"), "parent": r.get("parent"),
                "S": r["S"], "A": r["A"], "k1_v2": f.get("k1_v2"),
                "comp_rate": f.get("comp_rate"), "alpha_class": f.get("alpha_class"),
                "alpha_g": f.get("alpha_g"), "alpha_trend": f.get("alpha_trend"),
                "class_rate": f.get("class_rate"), "order_rate": f.get("order_rate"),
                "stage1_exponential_word_growth": fl["stage1_exponential_word_growth"],
                "stage2_type_poor_ball": fl["stage2_type_poor_ball"],
                "stage3_class_budget": fl["stage3_class_budget"],
                "boundary_distance": fl["boundary_distance"],
                "boundary_score": fl["boundary_score"],
                "beta": b.get("beta"), "gamma_max": b.get("gamma_max"),
                "margin": b.get("margin"), "h_type": b.get("h_type"),
                "ball_last_ratio": b.get("ball_last_ratio"),
                "axis4_ball_generator_rank": r.get("axis4_ball_generator_rank"),
                "stage4_status": s4.get("status"), "stage4_h_exact": fin.get("h_exact"),
            })
    print("boundary_search: unique_ball=%d stage1=%d stage2=%d stage1&2=%d stage3=%d elapsed=%.1fs" % (
        len(recs), summary["n_stage1"], summary["n_stage2"], summary["n_stage1_2"],
        summary["n_stage3"], summary["elapsed_seconds"]), flush=True)
    for r in recs[:12]:
        f = r.get("features") or {}; b = r.get("ball") or {}; fl = r["boundary_flags"]
        print("TOP", r["hash"][:10], r.get("parent"), r.get("op"), "S", r["S"], "A", r["A"],
              "k1", f.get("k1_v2"), "alpha", f.get("alpha_class"),
              "h", b.get("h_type"), "margin", b.get("margin"), "beta", b.get("beta"),
              "ratio", b.get("ball_last_ratio"), "s1", fl["stage1_exponential_word_growth"],
              "s2", fl["stage2_type_poor_ball"], "score", round(fl["boundary_score"], 3),
              "stage4", r.get("stage4_exact"))


if __name__ == "__main__":
    main()
