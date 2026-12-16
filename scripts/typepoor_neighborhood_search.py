#!/usr/bin/env python3
"""Pareto near-miss analysis + systematic 1/2-elementary-mutation
neighborhood search around the prior type-poor exponential anchors.

Anchors (explicit Mealy representatives):
  a2t_ef03468c01, a2t_79bbe62a34 (S=2,A=3)
  a3t_cc348c382f, a3t_d50e0cd179 (S=3,A=3)
  a3_af24d37a59 (S=3,A=2)

Neighborhoods: all single elementary changes (one transition entry or one
state output permutation) and all unordered pairs of such elementary
changes.  Every resulting table is deduplicated by hash, screened with the
C core, and ball-censused at the family-matched level/radius:
  (2,3): m=6,R=8; (3,3): m=4,R=8; (3,2): m=8,R=8.
Scoring uses the refined sieve flags (stage 1 exponential growth, stage 2
type-poor ball, stage 3 class budget) and stage-2 proximity.  Top survivors
get exact stage-4 class checks and GAP axis-4 generator ranks.

Desktop safety: 6 workers, nice 19, affinity reserves two cores.

Usage: python3 scripts/typepoor_neighborhood_search.py [--workers 6]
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
from counterexample_extrapolation import exact_stage4, gap_axis4_batch

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
ANCHORS = ["a2t_ef03468c01", "a2t_79bbe62a34",
           "a3t_cc348c382f", "a3t_d50e0cd179", "a3_af24d37a59"]
BALL_PARAMS = {(2, 3): (6, 8, 8000), (3, 3): (4, 8, 8000), (3, 2): (8, 8, 8000)}
HORIZON = 4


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
    proximity = max(0.0, ht - 0.35) + max(0.0, margin - 0.05)
    score = (0.0 if s1 else 2.0) + 1.5 * proximity + 2.0 * max(0.0, margin) \
            + 3.0 * max(0.0, ht - 0.25) - (1.5 if s2 else 0.0) - (0.7 if s3 else 0.0)
    if feat.get("alpha_class") is not None:
        score += 0.4 * max(0.0, feat["alpha_class"] - 0.35)
    return {
        "stage1_exponential_word_growth": bool(s1),
        "stage2_type_poor_ball": bool(s2),
        "stage3_class_budget": bool(s3),
        "stage2_proximity": proximity,
        "neighborhood_score": score,
    }


def elementary_changes(trans, out, S, A):
    changes = []
    for s in range(S):
        for x in range(A):
            cur = trans[s][x]
            for v in range(S):
                if v != cur:
                    changes.append(("t", s, x, v))
    perms = list(itertools.permutations(range(A)))
    for s in range(S):
        cur = tuple(out[s])
        for p in perms:
            if p != cur:
                changes.append(("o", s, p))
    return changes


def apply_changes(trans, out, changes):
    t = [row[:] for row in trans]
    o = [row[:] for row in out]
    for ch in changes:
        if ch[0] == "t":
            _, s, x, v = ch
            t[s][x] = v
        else:
            _, s, p = ch
            o[s] = list(p)
    return t, o


def build_neighborhood():
    reps = lcr.load_atlas_reps()
    tables = {}
    job_list = []
    for nm in ANCHORS:
        if nm not in reps:
            print("warning anchor missing", nm)
            continue
        r = reps[nm]
        S, A = r["S"], r["A"]
        trans, out = r["trans"], r["out"]
        elems = elementary_changes(trans, out, S, A)
        variants = [("anchor", (), trans, out)]
        for e in elems:
            t, o = apply_changes(trans, out, [e])
            variants.append(("one", (e,), t, o))
        for e1, e2 in itertools.combinations(elems, 2):
            t, o = apply_changes(trans, out, [e1, e2])
            variants.append(("two", (e1, e2), t, o))
        for kind, chg, t, o in variants:
            h = lcr.table_hash(t, o)
            if h in tables:
                tables[h]["anchors"].append(nm)
                continue
            rec = {"hash": h, "anchor": nm, "anchors": [nm], "S": S, "A": A,
                   "kind": kind, "changes": len(chg),
                   "table": {"trans": t, "out": o}}
            tables[h] = rec
            job_list.append((h, S, A, t, o))
        print("anchor %s (S=%d,A=%d): elem=%d variants=%d total_unique=%d" % (
            nm, S, A, len(elems), len(variants), len(tables)), flush=True)
    return tables, job_list


def eval_jobs(jobs, deadline=None):
    """Evaluate a list of (hash,S,A,trans,out) jobs; return records."""
    out_records = []
    by_sa = defaultdict(list)
    for h, S, A, t, o in jobs:
        by_sa[(S, A)].append((h, t, o))
    for (S, A), items in by_sa.items():
        hashes = [x[0] for x in items]
        tabs = [(x[1], x[2]) for x in items]
        per = [[] for _ in items]
        # levels 1..3 all; level 4 for promising subset
        base_levels = min(3, HORIZON)
        order_cap = 200000
        for n in range(1, base_levels + 1):
            res = automata_c.evaluate_level_batch(A, S, tabs, n, order_cap, 200000, threads=1)
            for j, (order, classes, status) in enumerate(res):
                per[j].append({"n": n, "order": order, "classes": classes, "status": status})
        # level 4 only for nonfinite promising
        if HORIZON >= 4:
            subset = []
            for j in range(len(items)):
                rows = sorted(per[j], key=lambda x: x["n"])
                f = lcr.features(rows)
                if f.get("n_ok", 0) < 2 or f.get("finite"):
                    continue
                ac = f.get("alpha_class"); cr = f.get("class_rate"); at = f.get("alpha_trend")
                if ((ac is not None and ac <= 0.75) or (cr is not None and cr <= 1.6)
                        or (at is not None and at <= -0.05)):
                    subset.append(j)
            if subset and time.time() < (deadline or 1e18):
                res = automata_c.evaluate_level_batch(
                    A, S, [tabs[j] for j in subset], 4, order_cap, 200000, threads=1)
                for k, (order, classes, status) in enumerate(res):
                    per[subset[k]].append({"n": 4, "order": order, "classes": classes, "status": status})
        m, R, cap = BALL_PARAMS.get((S, A), (4, 8, 8000))
        for j, (t, o) in enumerate(tabs):
            h = hashes[j]
            rows = sorted(per[j], key=lambda x: x["n"])
            f = lcr.features(rows)
            rec = {"hash": h, "S": S, "A": A, "rows": rows, "features": dict(f)}
            if f.get("n_ok", 0) < 2 or f.get("finite"):
                rec["ball"] = None
                rec["flags"] = {"stage1_exponential_word_growth": False,
                                "stage2_type_poor_ball": False,
                                "stage3_class_budget": False,
                                "stage2_proximity": 99.0,
                                "neighborhood_score": 99.0}
                out_records.append(rec)
                continue
            k1 = lcr.table_k1_v2(t, o, A)
            f["k1_v2"] = k1
            rec["features"] = dict(f)
            if time.time() >= (deadline or 1e18):
                ball = {"status": "TIME_LIMIT"}
            else:
                try:
                    ball = lcr.ball_census_np(t, o, A, m, R, cap)
                except Exception as exc:
                    ball = {"status": "ERROR", "note": str(exc)}
            rec["ball"] = ball
            rec["flags"] = flags_from(f, ball) if ball.get("status") == "OK" else {
                "stage1_exponential_word_growth": False,
                "stage2_type_poor_ball": False,
                "stage3_class_budget": False,
                "stage2_proximity": 99.0,
                "neighborhood_score": 99.0}
            rec["table"] = {"trans": t, "out": o}
            out_records.append(rec)
    return out_records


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


def pareto_analysis():
    """Rank near-misses to the type-poor stage-2 boundary."""
    rows = []
    # targeted extrapolation records
    p = os.path.join(DATA, "counterexample_search_targeted10m.json")
    if os.path.exists(p):
        for r in json.load(open(p)).get("records", []):
            b = r.get("ball") or {}
            if b.get("status") != "OK":
                continue
            f = r.get("features", {})
            fl = r.get("flags", {})
            rows.append({
                "cohort": "extrap10m", "name": r["hash"][:12], "family": r.get("config"),
                "S": r["S"], "A": r["A"], "k1_v2": f.get("k1_v2"),
                "comp_rate": f.get("comp_rate"), "alpha_class": f.get("alpha_class"),
                "class_rate": f.get("class_rate"), "order_rate": f.get("order_rate"),
                "alpha_trend": f.get("alpha_trend"), "beta": b.get("beta"),
                "gamma_max": b.get("gamma_max"), "margin": b.get("margin"),
                "h_type": b.get("h_type"), "last_ratio": b.get("ball_last_ratio"),
                "stage1": fl.get("stage1_exponential_word_growth", False),
                "stage2": fl.get("stage2_type_poor_ball", False),
                "stage3": fl.get("stage3_class_budget", False),
            })
    # atlas cross study
    p = os.path.join(OUT, "cross_study_profiles_metrics.json")
    if os.path.exists(p):
        for r in json.load(open(p)).get("records", []):
            if r.get("h_type") is None or r.get("beta") is None:
                continue
            al = r.get("class_rate"); orr = r.get("order_rate")
            ac = al / orr if (al is not None and orr and abs(orr) > 1e-12) else r.get("alpha_g")
            s1 = ((not r.get("finite")) and r.get("beta", 0) > 0.6
                  and (r.get("last_ratio") or 0) > 1.5 and not r.get("capped"))
            s2 = r.get("h_type", 9) <= 0.35 and r.get("margin", 9) <= 0.05
            s3 = ((ac is not None and ac <= 0.4) or
                  (r.get("alpha_trend") is not None and r["alpha_trend"] <= -0.2) or
                  (r.get("class_rate") is not None and r["class_rate"] <= 0.8))
            rows.append({
                "cohort": r.get("cohort", "atlas"), "name": r.get("name"),
                "family": r.get("family"), "S": None, "A": None,
                "k1_v2": r.get("k1_v2"), "comp_rate": None, "alpha_class": ac,
                "class_rate": r.get("class_rate"), "order_rate": orr,
                "alpha_trend": r.get("alpha_trend"), "beta": r.get("beta"),
                "gamma_max": r.get("gamma_max"), "margin": r.get("margin"),
                "h_type": r.get("h_type"), "last_ratio": r.get("last_ratio"),
                "stage1": bool(s1), "stage2": bool(s2), "stage3": bool(s3),
            })
    for r in rows:
        r["stage2_proximity"] = max(0.0, (r.get("h_type") or 9) - 0.35) + max(
            0.0, (r.get("margin") or 9) - 0.05)
    rows_s1 = sorted([r for r in rows if r["stage1"]],
                     key=lambda r: (r["stage2_proximity"], r.get("margin") or 9,
                                    r.get("h_type") or 9, r.get("alpha_class") or 9))
    all_sorted = sorted(rows, key=lambda r: (not r["stage1"], r["stage2_proximity"],
                                             r.get("margin") or 9))
    with open(os.path.join(OUT, "counterexample_nearmiss_pareto.json"), "w") as fh:
        json.dump({"generated_at": datetime.now(timezone.utc).isoformat(),
                   "n_rows": len(rows), "n_stage1": len(rows_s1),
                   "n_stage2": sum(1 for r in rows if r["stage2"]),
                   "stage1_near_misses": rows_s1[:100],
                   "all_near_misses": all_sorted[:100]}, fh, indent=1, default=str)
    cols = ["cohort", "name", "family", "S", "A", "k1_v2", "comp_rate", "alpha_class",
            "class_rate", "order_rate", "alpha_trend", "beta", "gamma_max", "margin",
            "h_type", "last_ratio", "stage1", "stage2", "stage3", "stage2_proximity"]
    with open(os.path.join(OUT, "counterexample_nearmiss_pareto.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in all_sorted:
            w.writerow({k: r.get(k) for k in cols})
    print("near-miss Pareto: total=%d stage1=%d stage2=%d" % (
        len(rows), len(rows_s1), sum(1 for r in rows if r["stage2"])))
    for r in rows_s1[:12]:
        print("NEAR", r["cohort"], r["name"], r.get("family"),
              "h=%s margin=%s beta=%s ratio=%s alpha_c=%s cr=%s trend=%s prox=%.3f" % (
                  None if r["h_type"] is None else round(r["h_type"], 4),
                  None if r["margin"] is None else round(r["margin"], 4),
                  round(r["beta"], 3), round(r["last_ratio"] or 0, 2),
                  None if r["alpha_class"] is None else round(r["alpha_class"], 3),
                  None if r["class_rate"] is None else round(r["class_rate"], 3),
                  None if r["alpha_trend"] is None else round(r["alpha_trend"], 3),
                  r["stage2_proximity"]))
    return rows_s1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--seconds", type=int, default=600)
    args = ap.parse_args()
    pareto_analysis()
    t0 = time.time()
    tables, job_list = build_neighborhood()
    print("neighborhood unique tables=%d (elapsed %.1fs)" % (len(tables), time.time() - t0), flush=True)
    # split jobs by hash deterministic round-robin across workers
    chunks = [[] for _ in range(args.workers)]
    # weight job sizes: just round robin
    for idx, job in enumerate(job_list):
        chunks[idx % args.workers].append(job)
    deadline = time.time() + args.seconds
    import multiprocessing as mp
    ctx = mp.get_context("fork")
    with ctx.Pool(args.workers, initializer=worker_init) as pool:
        results = pool.starmap(eval_jobs, [(ch, deadline) for ch in chunks])
    recs = [r for sub in results for r in sub]
    # attach anchors from table metadata
    meta = {h: tables[h] for h in tables}
    for r in recs:
        m = meta.get(r["hash"], {})
        r["anchor"] = m.get("anchor")
        r["anchors"] = m.get("anchors")
        r["kind"] = m.get("kind")
        r["changes"] = m.get("changes")
        if r.get("table") is None and m.get("table"):
            r["table"] = m["table"]
    def key(r):
        fl = r.get("flags") or {}
        return (not fl.get("stage1_exponential_word_growth", False),
                not fl.get("stage2_type_poor_ball", False),
                fl.get("neighborhood_score", 99.0))
    recs.sort(key=key)
    # exact stage4 + GAP axis4 for top stage1/2 survivors
    top = recs[:24]
    gap_axis4_batch(top, max_records=min(12, len(top)), horizon=3, timeout=120)
    for r in top:
        fl = r.get("flags") or {}
        if fl.get("stage1_exponential_word_growth") or fl.get("stage2_type_poor_ball"):
            try:
                r["stage4_exact"] = exact_stage4(
                    (r["table"]["trans"], r["table"]["out"]), r["A"], level=2, Rmax=8, order_cap=3000)
            except Exception as exc:
                r["stage4_exact"] = {"status": "ERROR", "note": str(exc)}
        else:
            r["stage4_exact"] = {"status": "NOT_RUN"}
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": time.time() - t0,
        "workers": args.workers,
        "anchors": ANCHORS,
        "n_unique_tables": len(tables),
        "n_evaluated": len(recs),
        "n_stage1": sum(1 for r in recs if (r.get("flags") or {}).get("stage1_exponential_word_growth")),
        "n_stage2": sum(1 for r in recs if (r.get("flags") or {}).get("stage2_type_poor_ball")),
        "n_stage3": sum(1 for r in recs if (r.get("flags") or {}).get("stage3_class_budget")),
        "n_stage1_2": sum(1 for r in recs if (r.get("flags") or {}).get("stage1_exponential_word_growth")
                          and (r.get("flags") or {}).get("stage2_type_poor_ball")),
        "records": recs,
    }
    out_json = os.path.join(OUT, "typepoor_neighborhood_results.json")
    with open(out_json, "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    with open(os.path.join(DATA, "typepoor_neighborhood_results.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    cols = ["hash", "anchor", "kind", "changes", "S", "A", "k1_v2", "comp_rate",
            "alpha_class", "alpha_g", "alpha_trend", "class_rate", "order_rate",
            "stage1_exponential_word_growth", "stage2_type_poor_ball", "stage3_class_budget",
            "stage2_proximity", "neighborhood_score", "beta", "gamma_max", "margin",
            "h_type", "ball_last_ratio", "ball_status", "axis4_ball_generator_rank",
            "stage4_status", "stage4_h_exact", "stage4_classes", "stage4_order"]
    with open(os.path.join(OUT, "typepoor_neighborhood_results.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in recs:
            f = r.get("features") or {}; b = r.get("ball") or {}; fl = r.get("flags") or {}
            s4 = r.get("stage4_exact") or {}; fin = s4.get("final") or {}
            w.writerow({
                "hash": r["hash"], "anchor": r.get("anchor"), "kind": r.get("kind"),
                "changes": r.get("changes"), "S": r["S"], "A": r["A"],
                "k1_v2": f.get("k1_v2"), "comp_rate": f.get("comp_rate"),
                "alpha_class": f.get("alpha_class"), "alpha_g": f.get("alpha_g"),
                "alpha_trend": f.get("alpha_trend"), "class_rate": f.get("class_rate"),
                "order_rate": f.get("order_rate"),
                "stage1_exponential_word_growth": fl.get("stage1_exponential_word_growth"),
                "stage2_type_poor_ball": fl.get("stage2_type_poor_ball"),
                "stage3_class_budget": fl.get("stage3_class_budget"),
                "stage2_proximity": fl.get("stage2_proximity"),
                "neighborhood_score": fl.get("neighborhood_score"),
                "beta": b.get("beta"), "gamma_max": b.get("gamma_max"),
                "margin": b.get("margin"), "h_type": b.get("h_type"),
                "ball_last_ratio": b.get("ball_last_ratio"), "ball_status": b.get("status"),
                "axis4_ball_generator_rank": r.get("axis4_ball_generator_rank"),
                "stage4_status": s4.get("status"), "stage4_h_exact": fin.get("h_exact"),
                "stage4_classes": fin.get("exact_classes"), "stage4_order": s4.get("order"),
            })
    print("neighborhood: evaluated=%d stage1=%d stage2=%d stage1&2=%d stage3=%d elapsed=%.1fs" % (
        len(recs), summary["n_stage1"], summary["n_stage2"], summary["n_stage1_2"],
        summary["n_stage3"], summary["elapsed_seconds"]))
    for r in recs[:10]:
        f = r.get("features") or {}; b = r.get("ball") or {}; fl = r.get("flags") or {}
        print("TOP", r["hash"][:10], r.get("anchor"), r.get("kind"), "S", r["S"], "A", r["A"],
              "k1", f.get("k1_v2"), "comp", f.get("comp_rate"), "alpha", f.get("alpha_class"),
              "h", b.get("h_type"), "margin", b.get("margin"), "beta", b.get("beta"),
              "ratio", b.get("ball_last_ratio"), "flags", fl)


if __name__ == "__main__":
    main()
