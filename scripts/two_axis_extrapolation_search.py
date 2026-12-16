#!/usr/bin/env python3
"""Extrapolation search seeded by the two-axis + stage-2 numeric ranking.

Parents: top unique canonical cores from output/two_axis_rank_results.json
(exact-aware score, non-plateau, stage-1 proxy). Target: improve beyond the
top-ranked anchor in the 2-axis + stage-2 coordinates
(comp_rate, alpha_class, h_type, margin).

Scoring mirrors scripts/two_axis_rank.py:
  score_proxy = 4*I(stage1) + 1.5*axis1_score + 2.5*axis2_score + 2*stage2_score
  rank_score  = score_proxy - 0.25*target_distance - 1.5*saturation_excess
No atlas writes; desktop safety: 6 workers, nice 19, last two cores reserved.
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
import long_candidate_run as lcr
import independent_revalidate_round3 as ir
from smart_large_sa_search import (screen_chunk, table_valid, structured_variants,
                                   worker_init, atomic_json)
from osin_extrapolation_search import ball_chunk_large, mutate_parent, ball_levels
from counterexample_extrapolation import exact_stage4

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
WEIGHTS = {"s1": 4.0, "axis1": 1.5, "axis2": 2.5, "stage2": 2.0}


def clip01(x):
    return max(0.0, min(1.0, x))


def load_ranked_parents(max_parents=12):
    p = os.path.join(OUT, "two_axis_rank_results.json")
    d = json.load(open(p))
    all_r = d.get("all_ranked", [])
    def ok(r):
        return (isinstance(r.get("core_trans"), list) and isinstance(r.get("core_out"), list)
                and r.get("proxy_stage1")
                and not r.get("known_plateau")
                and not r.get("profile_matches_round3_plateau")
                and r.get("exact_l3_status") == "OK"
                and r.get("exact_l3_saturation") is not None
                and r["exact_l3_saturation"] < 0.5
                and r.get("comp_rate") is not None and r.get("alpha_class") is not None
                and r.get("h_type") is not None and r.get("margin") is not None)
    pool = [r for r in all_r if ok(r)]
    pool.sort(key=lambda r: -r.get("score_exact_aware", -99))
    chosen = []
    seen = set()
    def add(r):
        if r["core_id"] in seen or len(chosen) >= max_parents:
            return
        seen.add(r["core_id"])
        chosen.append(r)
    # top exact-aware stage-1 non-plateau
    for r in pool[:8]:
        add(r)
    # add lowest alpha-class, lowest comp-rate, lowest exact h_exact among remaining
    for key in ("alpha_class", "comp_rate", "exact_l3_h"):
        cand = [r for r in pool if r.get(key) is not None]
        cand.sort(key=lambda r: r[key])
        for r in cand[:3]:
            add(r)
    parents = []
    for r in chosen:
        tr = r["core_trans"]; ou = r["core_out"]
        S = len(tr); A = int(r["A"])
        if not table_valid({"S": S, "A": A, "trans": tr, "out": ou}):
            continue
        parents.append({
            "name": "rank_" + r["core_id"], "core_id": r["core_id"],
            "hash": lcr.table_hash(tr, ou), "S": S, "A": A,
            "trans": tr, "out": ou, "src_type": "parent",
            "rank_meta": {k: r.get(k) for k in (
                "score_exact_aware", "score_proxy", "comp_rate", "alpha_class",
                "alpha_trend", "h_type", "margin", "beta", "exact_l3_h",
                "exact_l3_order", "exact_class_poor", "pools", "names")}
        })
    return parents, d.get("weights", WEIGHTS)


def make_target(parents):
    p2 = parents[0]
    p2c = {"comp_rate": p2["rank_meta"]["comp_rate"],
           "alpha_class": p2["rank_meta"]["alpha_class"],
           "h_type": p2["rank_meta"]["h_type"],
           "margin": p2["rank_meta"]["margin"]}
    # median-ish anchor from next top parents
    p1s = parents[1:min(6, len(parents))] or [p2]
    p1c = {}
    for k in p2c:
        vals = [q["rank_meta"][k] for q in p1s if q["rank_meta"].get(k) is not None]
        p1c[k] = sum(vals) / len(vals) if vals else p2c[k]
    # Extrapolate in the improving direction, with modest explicit step floors.
    target = {
        "comp_rate": max(0.0, min(p2c["comp_rate"] - 0.20,
                                  2 * p2c["comp_rate"] - p1c["comp_rate"])),
        "alpha_class": max(0.0, min(p2c["alpha_class"] - 0.10,
                                     2 * p2c["alpha_class"] - p1c["alpha_class"])),
        "h_type": max(0.05, min(p2c["h_type"] - 0.08,
                                 2 * p2c["h_type"] - p1c["h_type"])),
        "margin": min(p2c["margin"] - 0.10,
                      2 * p2c["margin"] - p1c["margin"]),
    }
    return target, p1c, p2c


def score_record(feat, ball, target):
    b = ball or {}
    ok = b.get("status") == "OK"
    beta = b.get("beta", 0.0) if ok else 0.0
    ratio = b.get("ball_last_ratio") or 0.0
    h = b.get("h_type", 9.0) if ok else None
    margin = b.get("margin", 9.0) if ok else None
    capped = bool(b.get("ball_capped"))
    comp = feat.get("comp_rate")
    alpha = feat.get("alpha_class")
    s1 = bool((not feat.get("finite")) and ok and beta > 0.6 and ratio > 1.5
              and not capped)
    s2 = bool(ok and not capped and h is not None and margin is not None
              and h <= 0.35 and margin <= 0.05)
    ac = feat.get("alpha_class")
    s3 = bool((ac is not None and ac <= 0.4) or
              (feat.get("alpha_trend") is not None and feat["alpha_trend"] <= -0.2) or
              (feat.get("class_rate") is not None and feat["class_rate"] <= 0.8))
    if ok and h is not None and margin is not None:
        h_term = clip01((0.60 - h) / 0.60)
        m_term = clip01((0.25 - margin) / 0.25)
        stage2_score = 0.5 * h_term + 0.5 * m_term + (0.5 if s2 else 0.0)
        if capped:
            stage2_score *= 0.5
    else:
        stage2_score = 0.0
    axis1_score = clip01((2.0 - comp) / 2.0) if comp is not None else 0.0
    axis2_score = clip01((0.60 - alpha) / 0.60) if alpha is not None else 0.0
    # saturation estimate when level matches
    sat = None
    order = None
    if ok and b.get("ball_level") and b.get("ball"):
        for r in feat.get("rows") or []:
            pass
    score_proxy = (WEIGHTS["s1"] * (1.0 if s1 else 0.0)
                   + WEIGHTS["axis1"] * axis1_score
                   + WEIGHTS["axis2"] * axis2_score
                   + WEIGHTS["stage2"] * stage2_score)
    if ok and comp is not None and alpha is not None and h is not None and margin is not None:
        target_dist = math.sqrt(
            ((comp - target["comp_rate"]) / 0.50) ** 2 +
            ((alpha - target["alpha_class"]) / 0.20) ** 2 +
            ((h - target["h_type"]) / 0.15) ** 2 +
            ((margin - target["margin"]) / 0.10) ** 2)
    else:
        target_dist = 99.0
    sat_penalty = 0.0
    if capped:
        sat_penalty = 1.5
    rank_score = score_proxy - 0.25 * target_dist - sat_penalty
    return {
        "stage1_exponential_word_growth": s1,
        "stage2_type_poor_ball": s2,
        "stage3_class_budget": s3,
        "axis1_score": axis1_score, "axis2_score": axis2_score,
        "stage2_score": stage2_score, "score_proxy": score_proxy,
        "target_distance": target_dist, "rank_score": rank_score,
    }


def is_plateau_profile(r):
    """Detect the round-3 profile plateau (same level orders/classes/coords)."""
    feat = r.get("features") or {}
    rows = feat.get("rows") or r.get("rows") or []
    rows = sorted([x for x in rows if isinstance(x, dict)], key=lambda x: x.get("n", 0))
    orders = [x.get("order") for x in rows]
    classes = [x.get("classes") for x in rows]
    if len(orders) >= 3 and orders[:3] == [3, 81, 19683] and classes[:3] == [3, 17, 99]:
        return True
    comp = feat.get("comp_rate")
    alpha = feat.get("alpha_class")
    if comp is not None and alpha is not None:
        if abs(comp - 1.584962500721156) < 1e-6 and abs(alpha - 0.39783229233051726) < 1e-6:
            return True
    return False


def exact_l3_core(trans, out, A, R=8, order_cap=20000, ball_cap=15000, states_cap=8):
    S = len(trans)
    if S > states_cap:
        return {"status": "SKIPPED_STATES", "states": S}
    if A ** 3 > 200:
        return {"status": "SKIPPED_DEGREE", "degree": A ** 3}
    perms = [ir.level_perm(trans, out, s, 3, A) for s in range(S)]
    ident = tuple(range(A ** 3))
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


def exact_l3_task(args):
    h, trans, out, A = args
    t0 = time.time()
    res = exact_l3_core(trans, out, A, R=8, order_cap=30000, ball_cap=15000)
    res["elapsed_sec"] = round(time.time() - t0, 3)
    return h, res


def save_live(gen_logs, archive, path, target, p1, p2):
    recs = sorted(archive.values(), key=lambda r: (
        not (r["score_flags"].get("exact_gate_pass") is True),
        not r["score_flags"]["stage2_type_poor_ball"],
        not r["score_flags"]["stage1_exponential_word_growth"],
        -r["score_flags"].get("rank_score_exact", r["score_flags"]["rank_score"])))
    summary = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "target": target, "p1": p1, "p2": p2,
        "generations": gen_logs,
        "n_ball": len(recs),
        "n_stage1": sum(1 for r in recs if r["score_flags"]["stage1_exponential_word_growth"]),
        "n_stage2": sum(1 for r in recs if r["score_flags"]["stage2_type_poor_ball"]),
        "n_stage1_2": sum(1 for r in recs if r["score_flags"]["stage1_exponential_word_growth"]
                          and r["score_flags"]["stage2_type_poor_ball"]),
        "n_exact_gate_pass": sum(1 for r in recs if r["score_flags"].get("exact_gate_pass") is True),
        "records": recs[:200],
    }
    atomic_json(path, summary)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--seconds", type=int, default=180)
    ap.add_argument("--seed", type=int, default=20261216)
    ap.add_argument("--tag", default="twoaxis")
    args = ap.parse_args()
    t0 = time.time()
    deadline = t0 + args.seconds
    parents, _w = load_ranked_parents(max_parents=12)
    if not parents:
        raise SystemExit("no ranked parents with tables")
    target, p1c, p2c = make_target(parents)
    print("two-axis parents=%d: %s" % (len(parents), [p["name"] for p in parents]), flush=True)
    for p in parents[:5]:
        m = p["rank_meta"]
        print("  parent", p["name"], "A", p["A"], "S", p["S"],
              "comp", m["comp_rate"], "alpha", m["alpha_class"],
              "h", m["h_type"], "margin", m["margin"], "score_exact", m["score_exact_aware"],
              flush=True)
    print("target:", target, "p1:", p1c, "p2:", p2c, flush=True)
    rng = np.random.default_rng(args.seed)
    pool = {}
    for p in parents:
        h = p["hash"]
        pool[h] = {"hash": h, "op": "parent", "parent": p["name"],
                   "src_type": "parent", "S": p["S"], "A": p["A"],
                   "trans": p["trans"], "out": p["out"]}
        for _ in range(30):
            nt, no, nS, nA = mutate_parent(p, rng)
            if not table_valid({"S": nS, "A": nA, "trans": nt, "out": no}):
                continue
            hh = lcr.table_hash(nt, no)
            if hh not in pool:
                pool[hh] = {"hash": hh, "op": "init_mutate", "parent": p["name"],
                            "S": nS, "A": nA, "trans": nt, "out": no}
    print("twoaxis initial pool=%d" % len(pool), flush=True)
    import multiprocessing as mp
    ctx = mp.get_context("spawn")
    archive = {}
    gen_logs = []
    live_path = os.path.join(DATA, "twoaxis_extrapolation_%s_live.json" % args.tag)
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
        n_plateau_screen = sum(1 for r in screened if is_plateau_profile(r))
        ok = [r for r in screened if (r.get("features") or {}).get("n_ok", 0) >= 2
              and not (r.get("features") or {}).get("finite")
              and not is_plateau_profile(r)]
        if not ok:
            break
        def prekey(r):
            f = r.get("features") or {}
            comp = f.get("comp_rate")
            alpha = f.get("alpha_class")
            trend = f.get("alpha_trend")
            sc = 0.0
            if comp is not None:
                sc += 1.5 * clip01((2.0 - comp) / 2.0)
            if alpha is not None:
                sc += 2.5 * clip01((0.60 - alpha) / 0.60)
            if trend is not None and trend < 0:
                sc += 0.3 * min(1.0, -trend)
            return (-sc, r["hash"])
        ok.sort(key=prekey)
        subset = []
        seen_sub = set()
        parent_counts = defaultdict(int)
        for r in ok:
            if len(subset) >= 60:
                break
            p_name = r.get("parent", "")
            if parent_counts[p_name] < 5 and r["hash"] not in seen_sub:
                seen_sub.add(r["hash"]); subset.append(r); parent_counts[p_name] += 1
        for r in ok:
            if len(subset) >= 60:
                break
            if r["hash"] not in seen_sub:
                seen_sub.add(r["hash"]); subset.append(r)
        sel_chunks = [subset[i::args.workers] for i in range(args.workers)]
        with ctx.Pool(args.workers, initializer=worker_init) as px:
            bgroups = px.map(ball_chunk_large, sel_chunks)
        ball_recs = [r for sub in bgroups for r in sub if table_valid(
            {"S": r["S"], "A": r["A"], "trans": r["trans"], "out": r["out"]})]
        nonplat = []
        n_plateau_ball = 0
        for r in ball_recs:
            r["parent"] = r.get("parent") or r.get("op")
            if is_plateau_profile(r):
                r["plateau_profile_filtered"] = True
                n_plateau_ball += 1
                continue
            sf = score_record(r.get("features") or {}, r.get("ball") or {}, target)
            r["score_flags"] = sf
            nonplat.append(r)
        # exact level-3 check on top 8 per generation, gate on exact unsaturated class-poor
        top_check = sorted(nonplat, key=lambda r: (
            not r["score_flags"]["stage1_exponential_word_growth"],
            not r["score_flags"]["stage2_type_poor_ball"],
            -r["score_flags"]["rank_score"]))[:8]
        check_tasks = [(r["hash"], r["trans"], r["out"], r["A"]) for r in top_check]
        exact_map = {}
        if check_tasks:
            with ctx.Pool(args.workers, initializer=worker_init) as px:
                for hh, res in px.imap_unordered(exact_l3_task, check_tasks, chunksize=1):
                    exact_map[hh] = res
        for r in nonplat:
            sf = r["score_flags"]
            res = exact_map.get(r["hash"])
            if res is not None:
                r["exact_l3"] = res
                sf["exact_l3_status"] = res.get("status")
                if res.get("status") == "OK":
                    he = res.get("h_exact_final")
                    sat = res.get("saturation_ball_over_order")
                    sf["exact_l3_h"] = he
                    sf["exact_l3_sat"] = sat
                    sf["exact_penalty"] = max(0.0, (he if he is not None else 9.0) - 0.35)
                    sf["exact_gate_pass"] = bool(
                        sf["stage1_exponential_word_growth"] and res.get("exact_unsaturated_class_poor"))
                else:
                    sf["exact_penalty"] = 0.0
                    sf["exact_gate_pass"] = False
                sf["rank_score_exact"] = sf["rank_score"] - 3.0 * sf["exact_penalty"]
            else:
                sf["exact_l3_status"] = "NOT_CHECKED"
                sf["exact_penalty"] = 0.0
                sf["exact_gate_pass"] = None
                sf["rank_score_exact"] = sf["rank_score"]
            old = archive.get(r["hash"])
            if old is None or sf["rank_score_exact"] > old["score_flags"].get(
                    "rank_score_exact", old["score_flags"]["rank_score"]):
                archive[r["hash"]] = r
        n1 = sum(1 for r in nonplat if r["score_flags"]["stage1_exponential_word_growth"])
        n2 = sum(1 for r in nonplat if r["score_flags"]["stage2_type_poor_ball"])
        n12 = sum(1 for r in nonplat if r["score_flags"]["stage1_exponential_word_growth"]
                  and r["score_flags"]["stage2_type_poor_ball"])
        ngate = sum(1 for r in nonplat if r["score_flags"].get("exact_gate_pass") is True)
        best = max(nonplat, key=lambda r: r["score_flags"]["rank_score"]) if nonplat else None
        gl = {"gen": gen, "pool": len(pool_list), "screened": len(screened),
              "ball": len(nonplat), "s1": n1, "s2": n2, "s1_2": n12,
              "plateau_screen_filtered": n_plateau_screen,
              "plateau_ball_filtered": n_plateau_ball,
              "exact_checked": len(exact_map), "exact_gate_pass": ngate,
              "best_hash": best["hash"] if best else None,
              "best_rank_score": best["score_flags"]["rank_score"] if best else None,
              "best_proxy": best["score_flags"]["score_proxy"] if best else None,
              "best_comp": (best.get("features") or {}).get("comp_rate") if best else None,
              "best_alpha": (best.get("features") or {}).get("alpha_class") if best else None,
              "best_h": (best.get("ball") or {}).get("h_type") if best else None,
              "best_margin": (best.get("ball") or {}).get("margin") if best else None}
        gen_logs.append(gl)
        print("GEN %d pool=%d screened=%d ball=%d plat_filt=%d/%d s1=%d s2=%d s1&2=%d exact=%d gate=%d best=%s rank=%.3f proxy=%.3f comp=%s alpha=%s h=%s m=%s elapsed=%.1fs" % (
            gen, gl["pool"], gl["screened"], gl["ball"], n_plateau_ball, n_plateau_screen,
            n1, n2, n12, len(exact_map), ngate,
            (best["hash"][:10] if best else "-"),
            gl["best_rank_score"] or 0.0, gl["best_proxy"] or 0.0,
            gl["best_comp"], gl["best_alpha"], gl["best_h"], gl["best_margin"],
            time.time() - t0), flush=True)
        save_live(gen_logs, archive, live_path, target, p1c, p2c)
        if time.time() >= deadline - 1:
            break
        ar_sorted = sorted(archive.values(), key=lambda r: (
            not (r["score_flags"].get("exact_gate_pass") is True),
            not r["score_flags"]["stage2_type_poor_ball"],
            not r["score_flags"]["stage1_exponential_word_growth"],
            -r["score_flags"].get("rank_score_exact", r["score_flags"]["rank_score"])))
        seeds = []
        seen_s = set()
        for r in ar_sorted[:12] + parents:
            key = r.get("hash") or r.get("name")
            if key not in seen_s:
                seen_s.add(key); seeds.append(r)
        new_pool = {}
        for s in seeds[:18]:
            nmut = 22 if s.get("src_type") == "parent" else 20
            for _ in range(nmut):
                nt, no, nS, nA = mutate_parent(s, rng)
                if not table_valid({"S": nS, "A": nA, "trans": nt, "out": no}):
                    continue
                hh = lcr.table_hash(nt, no)
                if hh in archive or hh in new_pool:
                    continue
                new_pool[hh] = {"hash": hh, "op": "twoaxis_mutate",
                                "parent": s.get("name", s.get("parent", s["hash"][:8])),
                                "S": nS, "A": nA, "trans": nt, "out": no}
        pool_list = list(new_pool.values())
        if len(archive) > 1200:
            ranked_arch = sorted(archive.values(), key=lambda r: (
                not (r["score_flags"].get("exact_gate_pass") is True),
                not r["score_flags"]["stage1_exponential_word_growth"],
                -r["score_flags"].get("rank_score_exact", r["score_flags"]["rank_score"])))
            archive = {r["hash"]: r for r in ranked_arch[:1200]}
        gen += 1
        print("GEN_DONE %d archive=%d pool_next=%d elapsed=%.1fs" % (
            gen, len(archive), len(pool_list), time.time() - t0), flush=True)
    recs = sorted(archive.values(), key=lambda r: (
        not (r["score_flags"].get("exact_gate_pass") is True),
        not r["score_flags"]["stage2_type_poor_ball"],
        not r["score_flags"]["stage1_exponential_word_growth"],
        -r["score_flags"].get("rank_score_exact", r["score_flags"]["rank_score"])))
    top = recs[:30]
    # final exact verification on top 30 via independent level-3 routine
    top_tasks = [(r["hash"], r["trans"], r["out"], r["A"]) for r in top]
    exact_final = {}
    if top_tasks:
        with ctx.Pool(args.workers, initializer=worker_init) as px:
            for hh, res in px.imap_unordered(exact_l3_task, top_tasks, chunksize=1):
                exact_final[hh] = res
    for r in top:
        res = exact_final.get(r["hash"])
        if res is not None:
            r["stage4_exact_level3"] = res
            sf = r["score_flags"]
            sf["exact_l3_status"] = res.get("status")
            if res.get("status") == "OK":
                he = res.get("h_exact_final")
                sf["exact_l3_h"] = he
                sf["exact_l3_sat"] = res.get("saturation_ball_over_order")
                sf["exact_penalty"] = max(0.0, (he if he is not None else 9.0) - 0.35)
                sf["exact_gate_pass"] = bool(
                    sf["stage1_exponential_word_growth"] and res.get("exact_unsaturated_class_poor"))
                sf["rank_score_exact"] = sf["rank_score"] - 3.0 * sf["exact_penalty"]
    recs = sorted(archive.values(), key=lambda r: (
        not (r["score_flags"].get("exact_gate_pass") is True),
        not r["score_flags"]["stage2_type_poor_ball"],
        not r["score_flags"]["stage1_exponential_word_growth"],
        -r["score_flags"].get("rank_score_exact", r["score_flags"]["rank_score"])))
    top = recs[:30]
    n_exact_gate = sum(1 for r in recs if r["score_flags"].get("exact_gate_pass") is True)
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "script": "scripts/two_axis_extrapolation_search.py",
        "elapsed_seconds": time.time() - t0,
        "target": target, "p1": p1c, "p2": p2c,
        "parents": [{"name": p["name"], "core_id": p["core_id"], "rank_meta": p["rank_meta"]}
                    for p in parents],
        "weights": WEIGHTS,
        "generations": gen_logs,
        "n_ball_archive": len(archive),
        "n_stage1": sum(1 for r in recs if r["score_flags"]["stage1_exponential_word_growth"]),
        "n_stage2": sum(1 for r in recs if r["score_flags"]["stage2_type_poor_ball"]),
        "n_stage1_2": sum(1 for r in recs if r["score_flags"]["stage1_exponential_word_growth"]
                          and r["score_flags"]["stage2_type_poor_ball"]),
        "n_exact_gate_pass": n_exact_gate,
        "exact_gate_pass_hashes": [r["hash"] for r in recs
                                   if r["score_flags"].get("exact_gate_pass") is True],
        "records": [{k: v for k, v in r.items() if k not in ("trans", "out")}
                    for r in recs[:300]],
        "top_records_full": top,
    }
    pjson = os.path.join(OUT, "twoaxis_extrapolation_%s_results.json" % args.tag)
    atomic_json(pjson, summary)
    atomic_json(os.path.join(DATA, "twoaxis_extrapolation_%s_results.json" % args.tag), summary)
    # CSV
    fields = ["hash", "op", "parent", "S", "A", "stage1", "stage2", "rank_score",
              "rank_score_exact", "exact_gate_pass", "exact_l3_status",
              "score_proxy", "comp_rate", "alpha_class", "alpha_trend", "h_type",
              "margin", "beta", "ball", "exact_h3", "exact_order3", "exact_classes3"]
    pcsv = os.path.join(OUT, "twoaxis_extrapolation_%s_results.csv" % args.tag)
    with open(pcsv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in recs:
            sf = r["score_flags"]; feat = r.get("features") or {}; b = r.get("ball") or {}
            ex = r.get("stage4_exact_level3") or {}
            final = ex.get("final") or {}
            w.writerow({
                "hash": r["hash"], "op": r.get("op"), "parent": r.get("parent"),
                "S": r["S"], "A": r["A"],
                "stage1": sf["stage1_exponential_word_growth"],
                "stage2": sf["stage2_type_poor_ball"],
                "rank_score": round(sf["rank_score"], 5),
                "rank_score_exact": round(sf.get("rank_score_exact", sf["rank_score"]), 5),
                "exact_gate_pass": sf.get("exact_gate_pass"),
                "exact_l3_status": sf.get("exact_l3_status"),
                "score_proxy": round(sf["score_proxy"], 5),
                "comp_rate": feat.get("comp_rate"), "alpha_class": feat.get("alpha_class"),
                "alpha_trend": feat.get("alpha_trend"),
                "h_type": b.get("h_type"), "margin": b.get("margin"),
                "beta": b.get("beta"), "ball": b.get("ball"),
                "exact_h3": final.get("h_exact"), "exact_order3": ex.get("order"),
                "exact_classes3": final.get("exact_classes"),
            })
    print("twoaxis done archive=%d s1=%d s2=%d s1&2=%d exact_gate=%d elapsed=%.1fs" % (
        len(archive), summary["n_stage1"], summary["n_stage2"],
        summary["n_stage1_2"], n_exact_gate, time.time() - t0), flush=True)
    for r in recs[:12]:
        sf = r["score_flags"]; feat = r.get("features") or {}; b = r.get("ball") or {}
        print("TOP", r["hash"][:10], "parent", r.get("parent"), "S", r["S"], "A", r["A"],
              "s1", sf["stage1_exponential_word_growth"],
              "s2", sf["stage2_type_poor_ball"],
              "rank", round(sf["rank_score"], 3), "proxy", round(sf["score_proxy"], 3),
              "comp", feat.get("comp_rate"), "alpha", feat.get("alpha_class"),
              "h", b.get("h_type"), "margin", b.get("margin"), flush=True)


if __name__ == "__main__":
    main()
