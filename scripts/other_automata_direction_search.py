#!/usr/bin/env python3
"""Other automata direction: targeted A=5 structured census.

Two families:
  A) exhaustive 2-state A=5 automata with outputs in C5 (powers of a 5-cycle)
     and arbitrary binary transition rows (25,600 raw tables).  Level-2
     quotients are 5-groups of order <= 5^6=15625, so exact level-2 class
     data are cheap; level-3 is evaluated with a 20k cap.
  B) structured A=5 two-state simple-root outputs (A5/S5 generator pairs)
     with exhaustive binary transition rows (1024 per output pair).
     Root groups include nonabelian simple A5 (order 60, classes 5).

Outputs JSON+CSV. No atlas writes.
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
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import long_candidate_run as lcr
from smart_large_sa_search import worker_init, atomic_json

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")


def perm_comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def perm_group_order(gens, cap=200):
    n = len(gens[0])
    ident = tuple(range(n))
    seen = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h = perm_comp(s, g)
                if h not in seen:
                    seen.add(h)
                    if len(seen) > cap:
                        return len(seen)
                    nxt.append(h)
        frontier = nxt
    return len(seen)


def eval_chunk(args):
    """Evaluate a chunk of (trans, out, tag, meta) with C-core levels 1..3."""
    items, level3_cap = args
    A = 5
    S = 2
    results = []
    # group by? all same A,S
    tabs = [(it[0], it[1]) for it in items]
    rows_all = [[] for _ in items]
    # level 1,2,3
    for n in (1, 2, 3):
        cap = 20000 if n == 2 else level3_cap
        res = lcr.automata_c.evaluate_level_batch(A, S, tabs, n, cap, cap, threads=1)
        for j, (order, classes, status) in enumerate(res):
            rows_all[j].append({"n": n, "order": int(order), "classes": int(classes),
                                "status": int(status)})
    for j, it in enumerate(items):
        trans, out, tag, meta = it
        rows = rows_all[j]
        f = lcr.features(rows)
        rec = {
            "tag": tag,
            "meta": meta,
            "trans": trans,
            "out": out,
            "S": S, "A": A,
            "rows": rows,
            "features": f,
            "hash": lcr.table_hash(trans, out),
        }
        results.append(rec)
    return results


def build_tables():
    tables = []
    # --- Family A: C5 root ---
    c = [1, 2, 3, 4, 0]
    powers = [list(range(5))]
    cur = list(range(5))
    for k in range(1, 5):
        cur = [c[x] for x in cur]
        powers.append(cur[:])
    # include output pairs in C5^2 except both identity
    for i, o0 in enumerate(powers):
        for j, o1 in enumerate(powers):
            if i == 0 and j == 0:
                continue
            for bits in range(1024):
                trans = [[(bits >> (s * 5 + a)) & 1 for a in range(5)] for s in range(2)]
                tables.append((trans, [o0, o1], "C5_2state",
                               {"root_group": "C5", "out_powers": [i, j], "bits": bits}))
    # --- Family B: simple-root A5 / S5 output pairs ---
    def from_cycle(cycles):
        p = list(range(5))
        for cyc in cycles:
            for a, b in zip(cyc, cyc[1:] + cyc[:1]):
                p[a] = b
        return p
    idp = [0, 1, 2, 3, 4]
    c5 = from_cycle([(0, 1, 2, 3, 4)])
    c5inv = from_cycle([(0, 4, 3, 2, 1)])
    t3 = from_cycle([(0, 1, 2)])
    t3i = from_cycle([(0, 2, 1)])
    t3b = from_cycle([(0, 1, 3)])
    d1 = from_cycle([(0, 1), (2, 3)])
    d2 = from_cycle([(0, 1), (2, 4)])
    s = from_cycle([(0, 1)])
    f4 = from_cycle([(0, 1, 2, 3)])
    pairs = [
        ("A5", c5, t3), ("A5", c5, t3i), ("A5", c5, d1), ("A5", c5, d2),
        ("A5", t3, d1), ("A5", t3i, d1), ("A5", t3, t3b), ("A5", d1, d2),
        ("S5", s, c5), ("S5", s, t3), ("S5", f4, s), ("S5", f4, c5),
    ]
    for lab, o0, o1 in pairs:
        og = perm_group_order([tuple(o0), tuple(o1)], cap=200)
        for bits in range(1024):
            trans = [[(bits >> (s0 * 5 + a)) & 1 for a in range(5)] for s0 in range(2)]
            tables.append((trans, [list(o0), list(o1)], "simple_%s" % lab,
                           {"root_group": "A5" if og == 60 else ("S5" if og == 120 else str(og)),
                            "pair": lab, "bits": bits,
                            "root_order": og}))
    return tables


def top_by_key(recs, key, n=60, filt=None):
    xs = [r for r in recs if (filt is None or filt(r))]
    xs.sort(key=lambda r: (key(r), r["hash"]))
    return xs[:n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--chunk", type=int, default=200)
    ap.add_argument("--level3-cap", type=int, default=20000)
    args = ap.parse_args()
    t0 = time.time()
    tables = build_tables()
    # dedupe raw by hash
    uniq = {}
    for trans, out, tag, meta in tables:
        h = lcr.table_hash(trans, out)
        if h not in uniq:
            uniq[h] = (trans, out, tag, meta)
    items = [(tr, ou, tag, meta) for tr, ou, tag, meta in uniq.values()]
    print("tables raw=%d unique=%d elapsed=%.1fs" % (
        len(tables), len(items), time.time() - t0), flush=True)
    chunks = [items[i:i + args.chunk] for i in range(0, len(items), args.chunk)]
    ctx = mp.get_context("spawn")
    recs = []
    with ctx.Pool(args.workers, initializer=worker_init) as pool:
        for i, sub in enumerate(pool.imap_unordered(
                eval_chunk, [(ch, args.level3_cap) for ch in chunks])):
            recs.extend(sub)
            if (i + 1) % 20 == 0:
                print("  chunks %d/%d recs=%d elapsed=%.1fs" % (
                    i + 1, len(chunks), len(recs), time.time() - t0), flush=True)
    print("evaluated", len(recs), "elapsed", round(time.time() - t0, 1), flush=True)
    # summaries
    by_tag = Counter(r["tag"] for r in recs)
    l2_finite = [r for r in recs if r["rows"][1]["status"] == 0]
    l3_finite = [r for r in recs if r["rows"][2]["status"] == 0]
    print("by_tag", dict(by_tag), flush=True)
    print("level2 completed", len(l2_finite), "level3 completed", len(l3_finite), flush=True)
    # distributions of level2 order/classes for both families
    dist = Counter((r["tag"], r["rows"][1]["order"], r["rows"][1]["classes"],
                    r["rows"][2]["order"], r["rows"][2]["classes"])
                   for r in recs if r["rows"][1]["status"] == 0)
    print("top completed outcome signatures:")
    for k, v in dist.most_common(20):
        print(" ", v, k, flush=True)
    # rank by alpha_class where n_ok>=2 / nonfinite and exact class rate
    def feat_score(r):
        f = r["features"]
        ac = f.get("alpha_class")
        cr = f.get("class_rate")
        at = f.get("alpha_trend")
        n_ok = f.get("n_ok", 0)
        return (0 if n_ok >= 2 and not f.get("finite") else 1,
                ac if ac is not None else 9.0,
                cr if cr is not None else 9.0,
                at if at is not None else 9.0)
    ranked = sorted(recs, key=lambda r: (feat_score(r), r["hash"]))
    # exact level2 class ball for top 30 C5-family completed / simple completed? skip heavy; use rows
    summary = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "script": "scripts/other_automata_direction_search.py",
        "elapsed_seconds": round(time.time() - t0, 2),
        "tables_raw": len(tables),
        "tables_unique": len(items),
        "by_tag": dict(by_tag),
        "level2_completed": len(l2_finite),
        "level3_completed": len(l3_finite),
        "outcome_signatures_top": [
            {"count": v, "tag": k[0], "l2_order": k[1], "l2_classes": k[2],
             "l3_order": k[3], "l3_classes": k[4]}
            for k, v in dist.most_common(40)],
        "top_ranked": [
            {k: v for k, v in r.items() if k not in ("trans", "out")}
            for r in ranked[:100]],
        "top_ranked_full": ranked[:30],
    }
    p = os.path.join(OUT, "other_automata_direction_results.json")
    atomic_json(p, summary)
    atomic_json(os.path.join(DATA, "other_automata_direction_results.json"), summary)
    # CSV
    fields = ["tag", "hash", "S", "A", "l1_order", "l1_classes", "l2_order",
              "l2_classes", "l2_status", "l3_order", "l3_classes", "l3_status",
              "class_rate", "order_rate", "alpha_class", "alpha_trend",
              "comp_rate", "finite", "n_ok"]
    pcsv = os.path.join(OUT, "other_automata_direction_results.csv")
    with open(pcsv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in ranked[:2000]:
            rows = r["rows"]; fg = r["features"]
            w.writerow({
                "tag": r["tag"], "hash": r["hash"], "S": r["S"], "A": r["A"],
                "l1_order": rows[0]["order"], "l1_classes": rows[0]["classes"],
                "l2_order": rows[1]["order"], "l2_classes": rows[1]["classes"],
                "l2_status": rows[1]["status"],
                "l3_order": rows[2]["order"], "l3_classes": rows[2]["classes"],
                "l3_status": rows[2]["status"],
                "class_rate": fg.get("class_rate"), "order_rate": fg.get("order_rate"),
                "alpha_class": fg.get("alpha_class"), "alpha_trend": fg.get("alpha_trend"),
                "comp_rate": fg.get("comp_rate"), "finite": fg.get("finite"),
                "n_ok": fg.get("n_ok"),
            })
    print("wrote", p, pcsv, flush=True)
    for r in ranked[:20]:
        f = r["features"]; rows = r["rows"]
        print("TOP", r["tag"], r["hash"][:10],
              "rows", [(x["n"], x["order"], x["classes"], x["status"]) for x in rows],
              "alpha", f.get("alpha_class"), "class_rate", f.get("class_rate"),
              "n_ok", f.get("n_ok"), "finite", f.get("finite"), flush=True)


if __name__ == "__main__":
    main()
