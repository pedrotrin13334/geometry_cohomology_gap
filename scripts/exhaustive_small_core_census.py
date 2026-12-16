#!/usr/bin/env python3
"""Exhaustive small-core automaton census with exact-class gate.

Enumerates ALL Mealy tables for:
  (A=2, S=2): 64 raw -> 12 canonical cores
  (A=2, S=3): 5832 raw -> 276 canonical cores
  (A=3, S=2): 2304 raw -> 183 canonical cores
(total 8200 raw, 471 canonical cores), evaluates C-core levels 1..3,
standard proxy ball census, and independent exact level-3 classes met by
the R=8 ball.  Produces a bounded computational no-survivor statement.
No atlas writes.
"""
import argparse
import csv
import itertools
import json
import math
import multiprocessing as mp
import os
import sys
import time
from collections import Counter

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import long_candidate_run as lcr
import post_run_filter as prf
import independent_revalidate_round3 as ir
from smart_large_sa_search import worker_init, atomic_json

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")


def exact_l3(trans, out, A, R=8, order_cap=50000, ball_cap=25000, states_cap=4):
    S = len(trans)
    if S > states_cap:
        return {"status": "SKIPPED_STATES", "states": S}
    if A ** 3 > 200:
        return {"status": "SKIPPED_DEGREE", "degree": A ** 3}
    perms = [ir.level_perm(trans, out, s, 3, A) for s in range(S)]
    n = A ** 3
    ident = tuple(range(n))
    seen = {ident}; elems = [ident]; frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for s in perms:
                h = ir.compose(s, g)
                if h not in seen:
                    seen.add(h); elems.append(h); nxt.append(h)
                    if len(elems) > order_cap:
                        return {"status": "ORDER_BOUND", "order_cap": order_cap,
                                "elements_found": len(elems)}
        frontier = nxt
    order = len(elems)
    idx = {g: i for i, g in enumerate(elems)}
    gens_all = perms + [ir.inv_perm(p) for p in perms]
    parent = list(range(order))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra
    for gi, g in enumerate(elems):
        for s in gens_all:
            conj = ir.compose(ir.compose(s, g), ir.inv_perm(s))
            union(gi, idx[conj])
    cid = [find(i) for i in range(order)]
    classes_total = len(set(cid))
    ball = {ident}; frontier = [ident]; seen_cls = {cid[idx[ident]]}; rows = []
    capped = False
    for r in range(1, R + 1):
        nxt = []
        for x in frontier:
            for g in gens_all:
                y = ir.compose(g, x)
                if y not in ball:
                    ball.add(y); nxt.append(y); seen_cls.add(cid[idx[y]])
                    if len(ball) >= ball_cap:
                        capped = True; break
            if capped:
                break
        rows.append({"R": r, "ball": len(ball), "exact_classes": len(seen_cls),
                     "h_exact": math.log(len(seen_cls)) / r if seen_cls else 0.0})
        frontier = nxt
        if capped or not nxt:
            break
    final = rows[-1] if rows else {"R": 0, "ball": 1, "exact_classes": 1, "h_exact": 0.0}
    sat = final["ball"] / order if order else None
    h_ex = final["h_exact"]
    return {"status": "OK", "order": order, "classes_total": classes_total,
            "ball_capped": capped, "rows": rows, "final": final,
            "h_exact_final": h_ex, "saturation_ball_over_order": sat,
            "exact_class_poor": h_ex <= 0.35,
            "exact_unsaturated_class_poor": bool(h_ex <= 0.35 and sat is not None and sat < 0.5)}


def analyze_task(args):
    cid, A, S, trans, out = args
    t0 = time.time()
    # C-core levels 1..3
    rows = []
    for n in (1, 2, 3):
        order, classes, status = lcr.automata_c.evaluate_level_batch(
            A, S, [(trans, out)], n, 100000, 100000, threads=1)[0]
        rows.append({"n": n, "order": int(order), "classes": int(classes),
                     "status": int(status)})
    feat = lcr.features(rows)
    # standard proxy ball params (as in osin/extrapolation machinery)
    if A == 2:
        m_ball = 6
    elif A == 3:
        m_ball = 4 if S <= 3 else 3
    else:
        m_ball = 3
    ball = lcr.ball_census_np(trans, out, A, m_ball, 8, cap=25000)
    b = ball or {}
    ok = b.get("status") == "OK"
    beta = b.get("beta", 0.0) if ok else 0.0
    ratio = b.get("ball_last_ratio") or 0.0
    h = b.get("h_type", 9.0) if ok else None
    margin = b.get("margin", 9.0) if ok else None
    capped = bool(b.get("ball_capped"))
    s1 = bool((not feat.get("finite")) and ok and beta > 0.6 and ratio > 1.5 and not capped)
    s2 = bool(ok and not capped and h is not None and margin is not None
              and h <= 0.35 and margin <= 0.05)
    ac = feat.get("alpha_class")
    s3 = bool((ac is not None and ac <= 0.4) or
              (feat.get("alpha_trend") is not None and feat["alpha_trend"] <= -0.2) or
              (feat.get("class_rate") is not None and feat["class_rate"] <= 0.8))
    ex = exact_l3(trans, out, A, R=8, order_cap=50000, ball_cap=25000, states_cap=4)
    exact_gate = bool(s1 and ex.get("status") == "OK" and ex.get("exact_unsaturated_class_poor"))
    full_sieve = bool(s1 and s2 and s3 and exact_gate)
    return {
        "cid": cid, "A": A, "S": S,
        "trans": trans, "out": out,
        "rows": rows,
        "features": feat,
        "proxy_ball": {k: b.get(k) for k in (
            "status", "ball_level", "ball_R", "ball", "types", "max_fiber",
            "mean_fiber", "beta", "gamma_max", "margin", "h_type",
            "ball_last_ratio", "ball_capped", "ball_reached")},
        "stage1": s1, "stage2": s2, "stage3": s3,
        "exact_l3": ex,
        "exact_gate_pass": exact_gate,
        "full_sieve_pass": full_sieve,
        "elapsed_sec": round(time.time() - t0, 3),
    }


def enumerate_canonical():
    cores = {}
    raw_counts = Counter()
    for A, S in ((2, 2), (2, 3), (3, 2)):
        outs = list(itertools.permutations(range(A)))
        trans_rows = list(itertools.product(range(S), repeat=A))
        raw_counts[(A, S)] = 0
        for out_rows in itertools.product(outs, repeat=S):
            ou = [list(r) for r in out_rows]
            for tr_rows in itertools.product(trans_rows, repeat=S):
                tr = [list(r) for r in tr_rows]
                raw_counts[(A, S)] += 1
                key, rs, nk = prf.canonical_mealy(tr, ou, A)
                if key not in cores:
                    cores[key] = {"A": A, "S": len(tr), "trans": tr, "out": ou,
                                  "raw_count": 0}
                cores[key]["raw_count"] += 1
    # stable core ids
    out = []
    for i, (key, rec) in enumerate(sorted(cores.items(), key=lambda kv: str(kv[0]))):
        rec["cid"] = "%s_%04d" % ("A%dS%d" % (rec["A"], rec["S"]), i)
        out.append(rec)
    return out, raw_counts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    t0 = time.time()
    cores, raw_counts = enumerate_canonical()
    print("raw counts", dict(raw_counts), "canonical cores", len(cores),
          "elapsed", round(time.time() - t0, 2), flush=True)
    tasks = [(c["cid"], c["A"], c["S"], c["trans"], c["out"]) for c in cores]
    ctx = mp.get_context("spawn")
    recs = []
    with ctx.Pool(args.workers, initializer=worker_init) as pool:
        for i, res in enumerate(pool.imap_unordered(analyze_task, tasks, chunksize=1)):
            recs.append(res)
            if (i + 1) % 100 == 0:
                print("  analyzed", i + 1, "/", len(tasks), "elapsed",
                      round(time.time() - t0, 1), flush=True)
    recs.sort(key=lambda r: (r["A"], r["S"], r["cid"]))
    summary = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "script": "scripts/exhaustive_small_core_census.py",
        "elapsed_seconds": round(time.time() - t0, 2),
        "classes_enumerated": [
            {"A": A, "S": S, "raw_tables": raw_counts[(A, S)],
             "canonical_cores": sum(1 for c in cores if c["A"] == A and c["S"] == S)}
            for A, S in ((2, 2), (2, 3), (3, 2))],
        "canonical_cores_total": len(cores),
        "counts": {
            "stage1_pass": sum(1 for r in recs if r["stage1"]),
            "stage2_pass": sum(1 for r in recs if r["stage2"]),
            "stage1_2_pass": sum(1 for r in recs if r["stage1"] and r["stage2"]),
            "stage3_pass": sum(1 for r in recs if r["stage3"]),
            "exact_l3_OK": sum(1 for r in recs if r["exact_l3"].get("status") == "OK"),
            "exact_l3_ORDER_BOUND": sum(1 for r in recs if r["exact_l3"].get("status") == "ORDER_BOUND"),
            "exact_l3_class_poor": sum(1 for r in recs if r["exact_l3"].get("exact_class_poor")),
            "exact_l3_unsaturated_class_poor": sum(
                1 for r in recs if r["exact_l3"].get("exact_unsaturated_class_poor")),
            "exact_gate_pass": sum(1 for r in recs if r["exact_gate_pass"]),
            "full_sieve_pass": sum(1 for r in recs if r["full_sieve_pass"]),
        },
        "by_class_counts": {
            "A%dS%d" % (A, S): {
                "stage1_pass": sum(1 for r in recs if r["A"] == A and r["S"] == S and r["stage1"]),
                "stage2_pass": sum(1 for r in recs if r["A"] == A and r["S"] == S and r["stage2"]),
                "stage1_2_pass": sum(1 for r in recs if r["A"] == A and r["S"] == S and r["stage1"] and r["stage2"]),
                "exact_l3_OK": sum(1 for r in recs if r["A"] == A and r["S"] == S and r["exact_l3"].get("status") == "OK"),
                "exact_l3_ORDER_BOUND": sum(1 for r in recs if r["A"] == A and r["S"] == S and r["exact_l3"].get("status") == "ORDER_BOUND"),
                "exact_gate_pass": sum(1 for r in recs if r["A"] == A and r["S"] == S and r["exact_gate_pass"]),
                "full_sieve_pass": sum(1 for r in recs if r["A"] == A and r["S"] == S and r["full_sieve_pass"]),
            } for A, S in ((2, 2), (2, 3), (3, 2))
        },
        "exact_gate_pass_cores": [r["cid"] for r in recs if r["exact_gate_pass"]],
        "full_sieve_pass_cores": [r["cid"] for r in recs if r["full_sieve_pass"]],
        "records": [{k: v for k, v in r.items() if k not in ("trans", "out")}
                    for r in recs],
        "records_full": recs[:5],
    }
    p = os.path.join(OUT, "exhaustive_small_core_census.json")
    atomic_json(p, summary)
    atomic_json(os.path.join(DATA, "exhaustive_small_core_census.json"), summary)
    fields = ["cid", "A", "S", "stage1", "stage2", "stage3", "exact_gate_pass",
              "full_sieve_pass", "l1_order", "l1_classes", "l2_order", "l2_classes",
              "l3_order", "l3_classes", "alpha_class", "comp_rate", "finite",
              "ball", "ball_types", "max_fiber", "beta", "margin", "h_type",
              "exact_status", "exact_order", "exact_classes_total",
              "exact_h", "exact_sat", "exact_class_poor"]
    pcsv = os.path.join(OUT, "exhaustive_small_core_census.csv")
    with open(pcsv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in recs:
            rows = r["rows"]; fg = r["features"]; b = r["proxy_ball"]; ex = r["exact_l3"]
            w.writerow({
                "cid": r["cid"], "A": r["A"], "S": r["S"],
                "stage1": r["stage1"], "stage2": r["stage2"], "stage3": r["stage3"],
                "exact_gate_pass": r["exact_gate_pass"],
                "full_sieve_pass": r["full_sieve_pass"],
                "l1_order": rows[0]["order"], "l1_classes": rows[0]["classes"],
                "l2_order": rows[1]["order"], "l2_classes": rows[1]["classes"],
                "l3_order": rows[2]["order"], "l3_classes": rows[2]["classes"],
                "alpha_class": fg.get("alpha_class"), "comp_rate": fg.get("comp_rate"),
                "finite": fg.get("finite"),
                "ball": b.get("ball"), "ball_types": b.get("types"),
                "max_fiber": b.get("max_fiber"), "beta": b.get("beta"),
                "margin": b.get("margin"), "h_type": b.get("h_type"),
                "exact_status": ex.get("status"), "exact_order": ex.get("order"),
                "exact_classes_total": ex.get("classes_total"),
                "exact_h": ex.get("h_exact_final"),
                "exact_sat": ex.get("saturation_ball_over_order"),
                "exact_class_poor": ex.get("exact_class_poor"),
            })
    print("wrote", p, pcsv, flush=True)
    print("counts", summary["counts"], flush=True)
    print("by_class", summary["by_class_counts"], flush=True)
    # print interesting stage1 / stage1&2 / exact-poor cores
    for r in recs:
        if r["stage1"] or r["exact_l3"].get("exact_class_poor") or r["exact_l3"].get("status") == "ORDER_BOUND":
            ex = r["exact_l3"]; b = r["proxy_ball"]; fg = r["features"]
            print("INT", r["cid"], "s1", r["stage1"], "s2", r["stage2"],
                  "s3", r["stage3"], "finite", fg.get("finite"),
                  "rows", [(x["n"], x["order"], x["classes"], x["status"]) for x in r["rows"]],
                  "ball", b.get("ball"), "beta", round(b.get("beta") or 0, 3),
                  "ratio", round(b.get("ball_last_ratio") or 0, 2),
                  "h", round(b.get("h_type") or 9, 4),
                  "margin", round(b.get("margin") or 9, 4),
                  "ex", ex.get("status"), "exh", ex.get("h_exact_final"),
                  "exsat", ex.get("saturation_ball_over_order"), flush=True)


if __name__ == "__main__":
    main()
