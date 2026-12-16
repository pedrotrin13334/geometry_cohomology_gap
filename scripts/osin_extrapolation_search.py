#!/usr/bin/env python3
"""Extrapolation from the Osin-eligible q-distortion layer.

Extrapolates in the joint q-distortion/ball boundary coordinates from two
Osin-eligible bases:
    p1 = 5307b4a81992 (delta=0.320, h_type=0.3385, margin=0.1869)
    p2 = 0a5720270f67 (delta=0.511, h_type=0.3299, margin=0.1072)
target p3 = p2 + (p2-p1):
    delta=0.702, h_type=0.3213, margin=0.0275  (inside stage-2 band)

Parents: top Osin-eligible base candidates from
output/osin_layer_candidates.json with explicit tables, plus mutations.
Search: parallel bounded beam with C-core screen, ball census, target
proximity + refined-sieve scoring, live checkpoints, exact stage-4/GAP
axis-4 on finalists.

Desktop safety: 6 spawn workers, nice 19, last two cores reserved.
Usage: python3 scripts/osin_extrapolation_search.py [--seconds 240]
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
from smart_large_sa_search import (screen_chunk, table_valid,
                                   structured_variants, worker_init, cheap_rank,
                                   atomic_json)
from counterexample_extrapolation import exact_stage4, gap_axis4_batch
from post_run_filter import canonical_mealy

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")

P1 = {"name": "5307b4a81992", "delta": 0.320, "h_type": 0.33850627513777626,
      "margin": 0.18693670663561024}
P2 = {"name": "0a5720270f67", "delta": 0.511, "h_type": 0.3298821662019073,
      "margin": 0.10723014528382324}
TARGET = {"delta": 2 * P2["delta"] - P1["delta"],
          "h_type": 2 * P2["h_type"] - P1["h_type"],
          "margin": 2 * P2["margin"] - P1["margin"]}


def load_table_lookup():
    lookup = {}

    def put(h, S, A, trans, out):
        lookup[h] = (S, A, trans, out)

    # typepoor neighborhood: nested table
    p = os.path.join(OUT, "typepoor_neighborhood_results.json")
    if os.path.exists(p):
        for r in json.load(open(p)).get("records", []):
            t = r.get("table")
            if t and t.get("trans") and t.get("out"):
                put(r["hash"], r["S"], r["A"], t["trans"], t["out"])
    # boundary / smart_large / targeted10m: direct trans/out
    for fn, tblkey in [
        ("boundary_extrapolation_results.json", None),
        ("smart_large_sa_results.json", None),
    ]:
        p = os.path.join(OUT, fn)
        if os.path.exists(p):
            for r in json.load(open(p)).get("records", []):
                if r.get("trans") and r.get("out"):
                    put(r["hash"], r["S"], r["A"], r["trans"], r["out"])
    p = os.path.join(DATA, "counterexample_search_targeted10m.json")
    if os.path.exists(p):
        for r in json.load(open(p)).get("records", []):
            if r.get("table"):
                put(r["hash"], r["S"], r["A"], r["table"]["trans"], r["table"]["out"])
    # atlas reps
    reps = lcr.load_atlas_reps()
    for nm, r in reps.items():
        h = lcr.table_hash(r["trans"], r["out"])
        put(h, r["S"], r["A"], r["trans"], r["out"])
    return lookup


def load_osin_parents(include_osin_seeds=False, include_synthetic_seeds=False):
    from post_run_filter import seed_to_table0
    lookup = load_table_lookup()
    parents = []
    seen = set()
    seed_batches = []
    if include_osin_seeds:
        seed_batches.append(("osin_seed", os.path.join(DATA, "osin_seed_batch.json")))
    if include_synthetic_seeds:
        seed_batches.append(("synthetic_seed", os.path.join(DATA, "synthetic_best_seed_batch.json")))
    for src_label, bp in seed_batches:
        if os.path.exists(bp):
            for s in json.load(open(bp)).get("seeds", []):
                tr, ou, A = seed_to_table0(s)
                hh = lcr.table_hash(tr, ou)
                if hh in seen:
                    continue
                seen.add(hh)
                parents.append({"name": s["name"], "source": src_label,
                                "hash": hh, "S": len(tr), "A": A,
                                "trans": tr, "out": ou})
    p = os.path.join(OUT, "osin_layer_candidates.json")
    recs = json.load(open(p)).get("records", [])
    limit = 12 if (include_osin_seeds or include_synthetic_seeds) else 1000
    for r in recs:
        if not r.get("osin_eligible_base"):
            continue
        nm = r["name"]
        cand = None
        # try prefix matching against hash keys in lookup
        if nm.startswith("sml_"):
            suffix = nm[4:]
        elif nm.startswith("bnd_"):
            suffix = nm[4:]
        else:
            suffix = nm
        for h, (S, A, tr, ou) in lookup.items():
            if h.startswith(suffix):
                cand = (h, S, A, tr, ou); break
        if cand is None:
            continue
        h, S, A, tr, ou = cand
        if h in seen:
            continue
        seen.add(h)
        parents.append({"name": r["name"], "source": "osin_eligible",
                        "hash": h, "S": S, "A": A, "trans": tr, "out": ou,
                        "osin_meta": r})
        if len([x for x in parents if x.get("source") == "osin_eligible"]) >= limit:
            break
    return parents


def target_flags(feat, ball):
    b = ball or {}
    ok = b.get("status") == "OK"
    ht = b.get("h_type", 9.0)
    margin = b.get("margin", 9.0)
    beta = b.get("beta", 0.0)
    ratio = b.get("ball_last_ratio") or 0.0
    s1 = ((not feat.get("finite")) and ok and beta > 0.6 and ratio > 1.5
          and not b.get("ball_capped"))
    uncapped = ok and not b.get("ball_capped")
    s2 = bool(uncapped and ht <= 0.35 and margin <= 0.05)
    ac = feat.get("alpha_class")
    s3 = ((ac is not None and ac <= 0.4) or
          (feat.get("alpha_trend") is not None and feat["alpha_trend"] <= -0.2) or
          (feat.get("class_rate") is not None and feat["class_rate"] <= 0.8))
    if ok:
        dist = math.sqrt(((ht - TARGET["h_type"]) / 0.10) ** 2 +
                         ((margin - TARGET["margin"]) / 0.05) ** 2)
        score = (0.0 if s1 else 3.0) + dist
        score += 1.5 * max(0.0, margin - 0.05) + 0.5 * max(0.0, ht - 0.35)
        if b.get("ball_capped"):
            score += 1.0
        if ac is not None:
            score += 0.2 * max(0.0, ac - 0.4)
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
            "target_distance": dist, "osin_search_score": score}


def ball_subset(screened, n_target=60):
    ok = [r for r in screened if (r.get("features") or {}).get("n_ok", 0) >= 2
          and not (r.get("features") or {}).get("finite")]
    if not ok:
        return []

    def rank(r):
        f = r.get("features") or {}
        ac = f.get("alpha_class")
        cr = f.get("class_rate")
        at = f.get("alpha_trend")
        sc = (ac if ac is not None else 0.8) + 0.4 * max(0.0, (cr or 0) - 0.8)
        if at is not None and at < 0:
            sc += 0.4 * at
        return (sc, r["hash"])

    ok.sort(key=rank)
    chosen = []
    seen = set()
    pc = defaultdict(int)
    for r in ok:
        if len(chosen) >= n_target:
            break
        p = r.get("parent", "")
        if pc[p] < 8 and r["hash"] not in seen:
            seen.add(r["hash"]); chosen.append(r); pc[p] += 1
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



def ball_levels(S, A):
    if A == 2:
        return 6, 8
    if A == 3:
        return (4 if S <= 3 else 3), 8
    if A == 4:
        return 3, 8
    return 2, 8


def ball_chunk_large(records, cap=25000):
    out = []
    for r in records:
        S, A = r["S"], r["A"]
        m, R = ball_levels(S, A)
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
        r2["flags"] = {}
        out.append(r2)
    return out

def save_live(gen_logs, archive, path):
    recs = sorted(archive.values(), key=lambda r: (
        not r["target_flags"]["stage2_type_poor_ball"],
        not r["target_flags"]["stage1_exponential_word_growth"],
        r["target_flags"]["osin_search_score"]))
    summary = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "target": TARGET, "p1": P1, "p2": P2,
        "generations": gen_logs,
        "n_ball": len(recs),
        "n_stage1": sum(1 for r in recs if r["target_flags"]["stage1_exponential_word_growth"]),
        "n_stage2": sum(1 for r in recs if r["target_flags"]["stage2_type_poor_ball"]),
        "n_stage1_2": sum(1 for r in recs if r["target_flags"]["stage1_exponential_word_growth"]
                          and r["target_flags"]["stage2_type_poor_ball"]),
        "records": recs[:100],
    }
    atomic_json(path, summary)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--seconds", type=int, default=240)
    ap.add_argument("--seed", type=int, default=20261216)
    ap.add_argument("--tag", default="")
    ap.add_argument("--include-osin-seeds", action="store_true")
    ap.add_argument("--include-synthetic-seeds", action="store_true")
    args = ap.parse_args()
    tag_suffix = ("_" + args.tag) if args.tag else ""
    t0 = time.time()
    deadline = t0 + args.seconds
    parents = load_osin_parents(include_osin_seeds=args.include_osin_seeds,
                                include_synthetic_seeds=args.include_synthetic_seeds)
    print("osin_extrap parents=%d: %s" % (len(parents), [p["name"] for p in parents]), flush=True)
    print("osin_extrap target: h_type=%.6f margin=%.6f delta=%.3f" % (
        TARGET["h_type"], TARGET["margin"], TARGET["delta"]), flush=True)
    rng = np.random.default_rng(args.seed)
    pool = {}
    for p in parents:
        h = p["hash"]
        pool[h] = {"hash": h, "op": "parent", "parent": p["name"],
                   "S": p["S"], "A": p["A"], "trans": p["trans"], "out": p["out"]}
        for _ in range(30):
            nt, no, nS, nA = mutate_parent(p, rng)
            if not table_valid({"S": nS, "A": nA, "trans": nt, "out": no}):
                continue
            hh = lcr.table_hash(nt, no)
            if hh not in pool:
                pool[hh] = {"hash": hh, "op": "init_mutate", "parent": p["name"],
                            "S": nS, "A": nA, "trans": nt, "out": no}
    print("osin_extrap initial pool=%d" % len(pool), flush=True)
    import multiprocessing as mp
    ctx = mp.get_context("spawn")
    archive = {}
    gen_logs = []
    live_path = os.path.join(DATA, "osin_extrapolation%s_live.json" % tag_suffix)
    pool_list = list(pool.values())
    gen = 0
    while pool_list and time.time() < deadline:
        chunks = [pool_list[i::args.workers] for i in range(args.workers)]
        with ctx.Pool(args.workers, initializer=worker_init) as px:
            groups = px.map(screen_chunk, chunks)
        screened = {}
        for sub in groups:
            for r in sub:
                screened.setdefault(r["hash"], r)
        screened = list(screened.values())
        subset = ball_subset(screened, n_target=60)
        if not subset:
            break
        sel_chunks = [subset[i::args.workers] for i in range(args.workers)]
        with ctx.Pool(args.workers, initializer=worker_init) as px:
            bgroups = px.map(ball_chunk_large, sel_chunks)
        ball_recs = [r for sub in bgroups for r in sub if table_valid(
            {"S": r["S"], "A": r["A"], "trans": r["trans"], "out": r["out"]})]
        for r in ball_recs:
            tf = target_flags(r.get("features") or {}, r.get("ball") or {})
            r["target_flags"] = tf
            r["parent"] = r.get("parent") or r.get("source") or r.get("op")
            old = archive.get(r["hash"])
            if old is None or tf["osin_search_score"] < old["target_flags"]["osin_search_score"]:
                archive[r["hash"]] = r
        n1 = sum(1 for r in ball_recs if r["target_flags"]["stage1_exponential_word_growth"])
        n2 = sum(1 for r in ball_recs if r["target_flags"]["stage2_type_poor_ball"])
        n12 = sum(1 for r in ball_recs if r["target_flags"]["stage1_exponential_word_growth"]
                  and r["target_flags"]["stage2_type_poor_ball"])
        best = min(ball_recs, key=lambda r: r["target_flags"]["osin_search_score"])
        gl = {"gen": gen, "pool": len(pool_list), "screened": len(screened),
              "ball": len(ball_recs), "s1": n1, "s2": n2, "s1_2": n12,
              "best_hash": best["hash"], "best_score": best["target_flags"]["osin_search_score"],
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
        def prof_key(r):
            return (r["S"], r["A"], tuple((x["n"], x["order"], x["classes"])
                                          for x in r.get("rows", []) if x.get("status") == 0))
        by_prof = {}
        for r in archive.values():
            k = prof_key(r)
            if k not in by_prof or r["target_flags"]["osin_search_score"] < by_prof[k]["target_flags"]["osin_search_score"]:
                by_prof[k] = r
        diverse = sorted(by_prof.values(), key=lambda r: (
            not r["target_flags"]["stage1_exponential_word_growth"],
            not r["target_flags"]["stage2_type_poor_ball"],
            r["target_flags"]["osin_search_score"]))
        ar_sorted = sorted(archive.values(), key=lambda r: (
            not r["target_flags"]["stage1_exponential_word_growth"],
            not r["target_flags"]["stage2_type_poor_ball"],
            r["target_flags"]["osin_search_score"]))
        seeds = []
        seen_s = set()
        for r in ar_sorted[:12] + diverse[:8] + parents:
            key = r.get("hash") or r.get("name")
            if key not in seen_s:
                seen_s.add(key); seeds.append(r)
        new_pool = {}
        for s in seeds[:20]:
            nmut = 24 if s.get("src_type") == "parent" or "trans" not in s else 22
            for _ in range(nmut):
                nt, no, nS, nA = mutate_parent(s, rng)
                if not table_valid({"S": nS, "A": nA, "trans": nt, "out": no}):
                    continue
                hh = lcr.table_hash(nt, no)
                if hh in archive or hh in new_pool:
                    continue
                new_pool[hh] = {"hash": hh, "op": "osin_mutate",
                                "parent": s.get("name", s.get("parent", s["hash"][:8])),
                                "S": nS, "A": nA, "trans": nt, "out": no}
        pool_list = list(new_pool.values())
        # prune archive to bounded top set, preserving profile diversity
        if len(archive) > 1400:
            def profile_key(r):
                return (r["S"], r["A"], tuple((x["n"], x["order"], x["classes"])
                                              for x in r.get("rows", []) if x.get("status") == 0))
            by_prof = {}
            for r in archive.values():
                k = profile_key(r)
                if k not in by_prof or r["target_flags"]["osin_search_score"] < by_prof[k]["target_flags"]["osin_search_score"]:
                    by_prof[k] = r
            base = sorted(by_prof.values(), key=lambda r: (
                not r["target_flags"]["stage1_exponential_word_growth"],
                r["target_flags"]["osin_search_score"]))[:300]
            rest = sorted(archive.values(), key=lambda r: (
                not r["target_flags"]["stage1_exponential_word_growth"],
                not r["target_flags"]["stage2_type_poor_ball"],
                r["target_flags"]["osin_search_score"]))[:1100]
            keep = {r["hash"]: r for r in base + rest}
            archive = keep
        gen += 1
        print("GEN_DONE %d archive=%d pool_next=%d elapsed=%.1fs" % (
            gen, len(archive), len(pool_list), time.time() - t0), flush=True)
        if gen % 3 == 0:
            save_live(gen_logs, archive, live_path)
    recs = sorted(archive.values(), key=lambda r: (
        not r["target_flags"]["stage2_type_poor_ball"],
        not r["target_flags"]["stage1_exponential_word_growth"],
        r["target_flags"]["osin_search_score"]))
    top = recs[:30]
    gap_axis4_batch(top, max_records=min(12, len(top)), horizon=3, timeout=120)
    for r in top:
        tf = r["target_flags"]
        if tf["stage1_exponential_word_growth"] or tf["stage2_type_poor_ball"]:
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
        "n_stage1": sum(1 for r in recs if r["target_flags"]["stage1_exponential_word_growth"]),
        "n_stage2": sum(1 for r in recs if r["target_flags"]["stage2_type_poor_ball"]),
        "n_stage1_2": sum(1 for r in recs if r["target_flags"]["stage1_exponential_word_growth"]
                          and r["target_flags"]["stage2_type_poor_ball"]),
        "n_stage3": sum(1 for r in recs if r["target_flags"]["stage3_class_budget"]),
        "records": recs[:600],
    }
    atomic_json(os.path.join(OUT, "osin_extrapolation%s_results.json" % tag_suffix), summary)
    atomic_json(os.path.join(DATA, "osin_extrapolation%s_results.json" % tag_suffix), summary)
    cols = ["hash", "op", "parent", "S", "A", "k1_v2", "comp_rate", "alpha_class",
            "alpha_g", "alpha_trend", "class_rate", "order_rate",
            "stage1_exponential_word_growth", "stage2_type_poor_ball",
            "stage3_class_budget", "target_distance", "osin_search_score",
            "beta", "gamma_max", "margin", "h_type", "ball_last_ratio",
            "axis4_ball_generator_rank", "stage4_status", "stage4_h_exact"]
    with open(os.path.join(OUT, "osin_extrapolation%s_results.csv" % tag_suffix), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in recs[:600]:
            f = r.get("features") or {}; b = r.get("ball") or {}; tf = r["target_flags"]
            s4 = r.get("stage4_exact") or {}; fin = s4.get("final") or {}
            w.writerow({
                "hash": r["hash"], "op": r.get("op"), "parent": r.get("parent"),
                "S": r["S"], "A": r["A"], "k1_v2": f.get("k1_v2"),
                "comp_rate": f.get("comp_rate"), "alpha_class": f.get("alpha_class"),
                "alpha_g": f.get("alpha_g"), "alpha_trend": f.get("alpha_trend"),
                "class_rate": f.get("class_rate"), "order_rate": f.get("order_rate"),
                "stage1_exponential_word_growth": tf["stage1_exponential_word_growth"],
                "stage2_type_poor_ball": tf["stage2_type_poor_ball"],
                "stage3_class_budget": tf["stage3_class_budget"],
                "target_distance": tf["target_distance"],
                "osin_search_score": tf["osin_search_score"],
                "beta": b.get("beta"), "gamma_max": b.get("gamma_max"),
                "margin": b.get("margin"), "h_type": b.get("h_type"),
                "ball_last_ratio": b.get("ball_last_ratio"),
                "axis4_ball_generator_rank": r.get("axis4_ball_generator_rank"),
                "stage4_status": s4.get("status"), "stage4_h_exact": fin.get("h_exact"),
            })
    print("osin_extrap: unique_ball=%d stage1=%d stage2=%d stage1&2=%d stage3=%d elapsed=%.1fs" % (
        len(recs), summary["n_stage1"], summary["n_stage2"], summary["n_stage1_2"],
        summary["n_stage3"], summary["elapsed_seconds"]), flush=True)
    for r in recs[:12]:
        f = r.get("features") or {}; b = r.get("ball") or {}; tf = r["target_flags"]
        print("TOP", r["hash"][:10], r.get("parent"), r.get("op"), "S", r["S"], "A", r["A"],
              "k1", f.get("k1_v2"), "alpha", f.get("alpha_class"),
              "h", b.get("h_type"), "margin", b.get("margin"), "beta", b.get("beta"),
              "ratio", b.get("ball_last_ratio"), "s1", tf["stage1_exponential_word_growth"],
              "s2", tf["stage2_type_poor_ball"], "score", round(tf["osin_search_score"], 3),
              "s4", r.get("stage4_exact"))


if __name__ == "__main__":
    main()
