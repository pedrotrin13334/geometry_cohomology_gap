#!/usr/bin/env python3
"""Exact-class recalibration / canonical-core dedup of existing candidate pools.

Collects explicit Mealy tables from previous search outputs, reconstructs
tables for pools that stored only metadata, minimizes to canonical cores,
collapses duplicate cores, computes exact level-2 conjugacy data for all
cores with small reduced state count, and exact level-3 ball/class data for
a ranked shortlist.  Writes JSON + CSV summaries (no atlas writes).
"""
import argparse
import collections
import csv
import hashlib
import itertools
import json
import math
import multiprocessing as mp
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import numpy as np
import long_candidate_run as lcr
import independent_revalidate_round3 as ir
import synthetic_nearmiss_search as syn
import q_distortion_candidates as qdc
import higher_state_synthetic_search as hs

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")


def atomic_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1)
    os.replace(tmp, path)


def norm_flags(meta):
    fl = {}
    for k in ("target_flags", "boundary_flags", "flags"):
        v = meta.get(k)
        if isinstance(v, dict):
            fl.update(v)
    if isinstance(meta.get("stage1"), bool):
        fl["stage1"] = meta.get("stage1")
    if isinstance(meta.get("stage2"), bool):
        fl["stage2"] = meta.get("stage2")
    if isinstance(meta.get("stage3"), bool):
        fl["stage3"] = meta.get("stage3")
    s1 = fl.get("stage1_exponential_word_growth", fl.get("stage1"))
    s2 = fl.get("stage2_type_poor_ball", fl.get("stage2"))
    s3 = fl.get("stage3_class_budget", fl.get("stage3"))
    return {"stage1": bool(s1) if s1 is not None else False,
            "stage2": bool(s2) if s2 is not None else False,
            "stage3": bool(s3) if s3 is not None else False,
            "raw": fl}


def get_rows(meta):
    for key in ("rows", "c_core_rows"):
        v = meta.get(key)
        if isinstance(v, list) and v:
            return v
    return None


def load_pools():
    raw_entries = {}
    def add(pool, name, S, A, trans, out, meta=None):
        try:
            S = int(S); A = int(A)
            if not trans or not out or len(trans) != S or len(out) != S:
                return
            if any(len(r) != A for r in trans) or any(len(r) != A for r in out):
                return
            if any(not (0 <= x < S) for r in trans for x in r):
                return
            if any(sorted(r) != list(range(A)) for r in out):
                return
            tr = [[int(x) for x in r] for r in trans]
            ou = [[int(x) for x in r] for r in out]
            h = lcr.table_hash(tr, ou)
        except Exception:
            return
        if h not in raw_entries:
            raw_entries[h] = {"hash": h, "S": S, "A": A, "trans": tr, "out": ou,
                              "sources": [], "members": []}
        raw_entries[h]["sources"].append(pool)
        if meta is not None:
            raw_entries[h]["members"].append({"pool": pool, "name": name, "meta": meta})
        else:
            raw_entries[h]["members"].append({"pool": pool, "name": name, "meta": {}})

    explicit = [
        ("smart_large", "smart_large_sa_results.json", "records"),
        ("boundary", "boundary_extrapolation_results.json", "records"),
        ("state_ladder", "state_ladder_results.json", "records"),
        ("state_ladder_more", "state_ladder_more_results.json", "records"),
        ("osin_round1", "osin_extrapolation_results.json", "records"),
        ("osin_round2", "osin_extrapolation_round2_results.json", "records"),
        ("osin_round3", "osin_extrapolation_round3_results.json", "records"),
        ("typepoor_neigh", "typepoor_neighborhood_results.json", "records"),
        ("counterex_sieve", "counterexample_sieve_candidates_targeted10m.json", "records"),
    ]
    for pool, fn, key in explicit:
        p = os.path.join(OUT, fn)
        if not os.path.exists(p):
            continue
        d = json.load(open(p))
        recs = d.get(key, []) if isinstance(d, dict) else []
        for r in recs:
            tr = r.get("trans"); ou = r.get("out")
            if tr is None and isinstance(r.get("table"), dict):
                tr = r["table"].get("trans"); ou = r["table"].get("out")
            if tr is None or ou is None:
                continue
            meta = {k: v for k, v in r.items() if k not in ("trans", "out", "table")}
            add(pool, r.get("hash") or r.get("name"), r.get("S", len(tr)),
                r.get("A", len(ou[0]) if ou else 0), tr, ou, meta)
    # engineered verified_top (only those keep tables)
    p = os.path.join(OUT, "engineered_nearmiss_results.json")
    if os.path.exists(p):
        d = json.load(open(p))
        for r in d.get("verified_top", []):
            if r.get("trans") is not None and r.get("out") is not None:
                meta = {k: v for k, v in r.items() if k not in ("trans", "out")}
                add("engineered_verified", r.get("hash"), r.get("S"), r.get("A"),
                    r["trans"], r["out"], meta)
    # q-distortion / osin-layer tables via collect_candidates
    qdcs = qdc.collect_candidates()
    qmap = {c["name"]: c for c in qdcs}
    qd_out = {}
    p = os.path.join(OUT, "q_distortion_candidates.json")
    if os.path.exists(p):
        for r in json.load(open(p)).get("records", []):
            qd_out[r.get("name")] = r
    if os.path.exists(p):
        for r in json.load(open(p)).get("records", []):
            c = qmap.get(r.get("name"))
            if c:
                meta = dict(r)
                meta["c_core_rows"] = r.get("c_core_rows") or r.get("rows")
                add("q_distortion", r.get("name"), c["S"], c["A"],
                    c["trans"], c["out"], meta)
    p = os.path.join(OUT, "osin_layer_candidates.json")
    if os.path.exists(p):
        for r in json.load(open(p)).get("records", []):
            c = qmap.get(r.get("name"))
            if c:
                meta = dict(r)
                qr = qd_out.get(r.get("name"), {})
                meta["c_core_rows"] = qr.get("c_core_rows") or qr.get("rows") or r.get("rows")
                add("osin_layer", r.get("name"), c["S"], c["A"],
                    c["trans"], c["out"], meta)
    # synthetic A3 top_records reconstruction
    p = os.path.join(OUT, "synthetic_nearmiss_A3_results.json")
    if os.path.exists(p):
        syn_map = {}
        for t in syn.gen_tables(3):
            h = lcr.table_hash(t["trans"], t["out"])
            syn_map[h] = t
        for r in json.load(open(p)).get("top_records", []):
            t = syn_map.get(r.get("hash"))
            if t:
                add("synthetic_A3", r.get("hash"), t["S"], t["A"],
                    t["trans"], t["out"], r)
    # higher-state top_records deterministic regeneration
    p = os.path.join(OUT, "higher_state_synthetic_results.json")
    if os.path.exists(p):
        rng = np.random.default_rng(20261216)
        raw = []
        for S in (4, 5, 6):
            for A in (3, 4):
                for _ in range(280):
                    raw.append(hs.random_table(S, A, rng, fixed=True))
        parents = []
        sb = os.path.join(DATA, "osin_seed_batch.json")
        if os.path.exists(sb):
            for s in json.load(open(sb)).get("seeds", []):
                tr, ou, A = hs.seed_to_table0(s)
                parents.append({"S": len(tr), "A": A, "trans": tr, "out": ou,
                                "name": s["name"]})
        for tr, ou in [
            ([[0, 0, 0], [0, 0, 0], [1, 2, 2]], [[0, 1, 2], [1, 2, 0], [1, 2, 0]]),
            ([[0, 0, 0], [1, 2, 2], [0, 0, 0]], [[0, 1, 2], [1, 2, 0], [1, 2, 0]]),
            ([[0, 0, 0], [1, 1, 2], [0, 0, 0]], [[0, 1, 2], [1, 2, 0], [1, 2, 0]]),
            ([[0, 0, 0], [2, 1, 1], [0, 0, 0]], [[0, 1, 2], [1, 2, 0], [1, 2, 0]]),
        ]:
            parents.append({"S": 3, "A": 3, "trans": tr, "out": ou, "name": "synthA3"})
        for pnt in parents:
            for extra in (1, 2, 3):
                if len(pnt["trans"]) + extra > 7:
                    continue
                for _ in range(60):
                    t = hs.lift_table(pnt, extra, rng)
                    if t is not None:
                        raw.append(t)
        hmap = {}
        for t in raw:
            h = lcr.table_hash(t["trans"], t["out"])
            if h not in hmap:
                hmap[h] = t
        for r in json.load(open(p)).get("top_records", []):
            t = hmap.get(r.get("hash"))
            if t:
                add("higher_state", r.get("hash"), t["S"], t["A"],
                    t["trans"], t["out"], r)
    return raw_entries


def canonical_reduced(t2, o2, A):
    """Canonical key up to state and alphabet relabeling for small cores."""
    n = len(t2)
    key0 = (A, n, tuple(map(tuple, t2)), tuple(map(tuple, o2)))
    fact = math.factorial(n) * math.factorial(A)
    if n <= 7 and fact <= 60000:
        best = None
        for phi in itertools.permutations(range(A)):
            inv = [0] * A
            for i, old in enumerate(phi):
                inv[old] = i
            tphi = [[t2[s][phi[i]] for i in range(A)] for s in range(n)]
            ophi = [[inv[o2[s][phi[i]]] for i in range(A)] for s in range(n)]
            for perm in itertools.permutations(range(n)):
                new_of_old = [0] * n
                for new, old in enumerate(perm):
                    new_of_old[old] = new
                tt = []
                oo = []
                for new in range(n):
                    old = perm[new]
                    tt.append(tuple(new_of_old[tphi[old][a]] for a in range(A)))
                    oo.append(tuple(ophi[old]))
                cand = (tuple(tt), tuple(oo))
                if best is None or cand < best:
                    best = cand
        return {"canonical": True, "key": [A, n, best[0], best[1]]}
    # fallback: state-only canonical if n <= 7, else raw reduced table token
    if n <= 7:
        best = None
        for perm in itertools.permutations(range(n)):
            new_of_old = [0] * n
            for new, old in enumerate(perm):
                new_of_old[old] = new
            tt = tuple(tuple(new_of_old[t2[perm[new]][a]] for a in range(A))
                       for new in range(n))
            oo = tuple(tuple(o2[perm[new]][a] for a in range(A))
                       for new in range(n))
            cand = (tt, oo)
            if best is None or cand < best:
                best = cand
        return {"canonical": False, "mode": "state_only",
                "key": [A, n, best[0], best[1]]}
    raw = [A, n, [tuple(r) for r in t2], [tuple(r) for r in o2]]
    return {"canonical": False, "mode": "raw_reduced",
            "key": [A, n, hashlib.sha1(json.dumps(raw).encode()).hexdigest()]}


def core_id_from_key(key):
    s = json.dumps(key, default=str, sort_keys=True)
    return hashlib.sha1(s.encode()).hexdigest()[:12]


def make_core_summary(raw_entries):
    # known plateau cores
    known = {
        "round3_rev_core": ([[0, 1, 0], [1, 0, 0]], [[0, 1, 2], [2, 0, 1]]),
        "round3_fwd_core": ([[0, 1, 0], [1, 0, 0]], [[0, 1, 2], [1, 2, 0]]),
        "round3_parent_core": ([[0, 1, 0], [0, 0, 0]], [[0, 1, 2], [1, 2, 0]]),
    }
    known_ids = {}
    for lab, (t, o) in known.items():
        t2, o2, n = ir.minimized_core(t, o, 3)
        ck = canonical_reduced(t2, o2, 3)
        known_ids[core_id_from_key(ck["key"])] = lab
    cores = {}
    canon_cache = {}
    n_min = 0
    for h, e in raw_entries.items():
        t2, o2, n = ir.minimized_core(e["trans"], e["out"], e["A"])
        n_min += 1
        ck_tuple = (e["A"], tuple(map(tuple, t2)), tuple(map(tuple, o2)))
        if ck_tuple in canon_cache:
            ck = canon_cache[ck_tuple]
        else:
            ck = canonical_reduced(t2, o2, e["A"])
            canon_cache[ck_tuple] = ck
        cid = core_id_from_key(ck["key"])
        if cid not in cores:
            # trivial fixed identity states in reduced core
            ident = list(range(e["A"]))
            trivial = []
            for s in range(n):
                if o2[s] == ident and all(t2[s][a] == s for a in range(e["A"])):
                    trivial.append(s)
            k1_nontriv = n - len(trivial)
            cores[cid] = {
                "core_id": cid,
                "canonical": ck["canonical"],
                "canonical_mode": ck.get("mode", "full"),
                "key": ck["key"],
                "A": e["A"],
                "reduced_states": n,
                "k1_nontrivial": k1_nontriv,
                "trivial_states": len(trivial),
                "core_trans": t2,
                "core_out": o2,
                "raw_tables": 0,
                "member_records": 0,
                "sources": collections.Counter(),
                "pools": collections.Counter(),
                "names": [],
                "hashes": [],
                "rows": None,
                "rows_source": None,
                "proxy_flags": {"stage1": False, "stage2": False, "stage3": False},
                "proxy_best_ball": None,
                "proxy_alpha_class": None,
                "proxy_alpha_trend": None,
                "proxy_class_rate": None,
                "proxy_json": None,
                "q_meta": None,
                "first_meta": None,
            }
        c = cores[cid]
        c["raw_tables"] += 1
        c["hashes"].append(h)
        c["sources"].update(e["sources"])
        for m in e["members"]:
            c["member_records"] += 1
            c["pools"][m["pool"]] += 1
            if m["name"] and len(c["names"]) < 8:
                c["names"].append(m["name"])
            meta = m["meta"] or {}
            if c["first_meta"] is None:
                c["first_meta"] = {"hash": h, "S": e["S"], "A": e["A"],
                                   "pool": m["pool"], "name": m["name"]}
            rows = get_rows(meta)
            if rows and c["rows"] is None:
                c["rows"] = rows
                c["rows_source"] = m["pool"]
            fl = norm_flags(meta)
            for k in ("stage1", "stage2", "stage3"):
                if fl[k]:
                    c["proxy_flags"][k] = True
            feat = meta.get("features") if isinstance(meta.get("features"), dict) else {}
            b = meta.get("ball") if isinstance(meta.get("ball"), dict) else None
            if feat.get("alpha_class") is not None:
                if c["proxy_alpha_class"] is None or feat["alpha_class"] < c["proxy_alpha_class"]:
                    c["proxy_alpha_class"] = feat["alpha_class"]
            if feat.get("alpha_trend") is not None:
                if c["proxy_alpha_trend"] is None or feat["alpha_trend"] < c["proxy_alpha_trend"]:
                    c["proxy_alpha_trend"] = feat["alpha_trend"]
            if feat.get("class_rate") is not None:
                if c["proxy_class_rate"] is None or feat["class_rate"] < c["proxy_class_rate"]:
                    c["proxy_class_rate"] = feat["class_rate"]
            if b and b.get("status") == "OK":
                if c["proxy_best_ball"] is None or (b.get("margin", 9), b.get("h_type", 9)) < \
                        (c["proxy_best_ball"].get("margin", 9), c["proxy_best_ball"].get("h_type", 9)):
                    c["proxy_best_ball"] = {k: b.get(k) for k in (
                        "ball", "types", "max_fiber", "mean_fiber", "beta", "gamma_max",
                        "margin", "h_type", "ball_last_ratio", "ball_capped")}
            if meta.get("delta") is not None or meta.get("q") is not None:
                c["q_meta"] = {k: meta.get(k) for k in (
                    "name", "source", "alpha", "iota", "q", "g", "gap", "delta",
                    "delta_g", "delta", "delta_g", "q_le_g", "osin_eligible_base",
                    "gauge_caution_iota1_shallow", "stage1", "stage2", "stage3",
                    "ball_h_type", "ball_margin", "ball_beta", "ball_ratio") if k in meta}
        if cid in known_ids and not c.get("known_plateau"):
            c["known_plateau"] = known_ids[cid]
    # exact row profile via lcr.features (rows class counts are exact per level)
    for c in cores.values():
        if c["rows"]:
            try:
                f = lcr.features(c["rows"])
                c["rows_features_exact"] = {
                    "orders": [r.get("order") for r in sorted(c["rows"], key=lambda r: r.get("n", 0))],
                    "classes": [r.get("classes") for r in sorted(c["rows"], key=lambda r: r.get("n", 0))],
                    "alpha_class": f.get("alpha_class"), "class_rate": f.get("class_rate"),
                    "order_rate": f.get("order_rate"), "alpha_trend": f.get("alpha_trend"),
                    "comp_rate": f.get("comp_rate"), "finite": f.get("finite"),
                    "n_ok": f.get("n_ok"),
                }
            except Exception as exc:
                c["rows_features_exact"] = {"error": str(exc)}
        else:
            c["rows_features_exact"] = None
        c["profile_matches_round3_plateau"] = (
            c.get("rows_features_exact") and
            [r.get("order") for r in sorted(c["rows"], key=lambda r: r.get("n", 0))][:3] == [3, 81, 19683] and
            [r.get("classes") for r in sorted(c["rows"], key=lambda r: r.get("n", 0))][:3] == [3, 17, 99]
        )
        if c.get("known_plateau") is None:
            c["known_plateau"] = None
    return cores


def exact_group_ball(trans, out, A, m, R=8, order_cap=5000, ball_cap=None, states_cap=8):
    S = len(trans)
    if S > states_cap:
        return {"status": "SKIPPED_STATES", "level": m, "states": S, "states_cap": states_cap,
                "degree": A ** m}
    if A ** m > 200:
        return {"status": "SKIPPED_DEGREE", "level": m, "degree": A ** m}
    try:
        perms = [ir.level_perm(trans, out, s, m, A) for s in range(S)]
    except Exception as exc:
        return {"status": "ERROR", "level": m, "note": str(exc)}
    ident = tuple(range(A ** m))
    seen = {ident}
    elems = [ident]
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for s in perms:
                h = ir.compose(s, g)
                if h not in seen:
                    seen.add(h)
                    elems.append(h)
                    nxt.append(h)
                    if len(elems) > order_cap:
                        return {"status": "ORDER_BOUND", "level": m, "degree": A ** m,
                                "order_cap": order_cap, "elements_found": len(elems)}
        frontier = nxt
    order = len(elems)
    idx = {g: i for i, g in enumerate(elems)}
    gens_all = perms + [ir.inv_perm(p) for p in perms]
    parent = list(range(order))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra
    for gi, g in enumerate(elems):
        for s in gens_all:
            conj = ir.compose(ir.compose(s, g), ir.inv_perm(s))
            union(gi, idx[conj])
    class_id = [find(i) for i in range(order)]
    classes_total = len(set(class_id))
    # ball BFS with pipeline-like row convention (Rmax=8, stop at cap or frontier empty)
    ball = {ident}
    frontier = [ident]
    seen_cls = {class_id[idx[ident]]}
    rows = []
    capped = False
    if ball_cap is None:
        ball_cap = max(order + 1, 100)
    for r in range(1, R + 1):
        nxt = []
        for x in frontier:
            for g in gens_all:
                y = ir.compose(g, x)
                if y not in ball:
                    ball.add(y)
                    nxt.append(y)
                    seen_cls.add(class_id[idx[y]])
                    if len(ball) >= ball_cap:
                        capped = True
                        break
            if capped:
                break
        rows.append({"R": r, "ball": len(ball), "exact_classes": len(seen_cls),
                     "h_exact": math.log(len(seen_cls)) / r if len(seen_cls) > 0 else 0.0})
        frontier = nxt
        if capped or not nxt:
            break
    final = rows[-1] if rows else {"R": 0, "ball": 1, "exact_classes": 1, "h_exact": 0.0}
    return {
        "status": "OK", "level": m, "degree": A ** m, "order": order,
        "classes_total": classes_total, "ball_cap": ball_cap,
        "ball_capped": capped, "rows": rows, "final": final,
        "saturation_ball_over_order": final["ball"] / order if order > 0 else None,
        "h_exact_final": final["h_exact"],
        "exact_class_poor": final["h_exact"] <= 0.35,
    }


def worker_init():
    try:
        os.nice(19)
    except Exception:
        pass


def exact_task(args):
    cid, trans, out, A, m, kw = args
    t0 = time.time()
    res = exact_group_ball(trans, out, A, m, **kw)
    res["elapsed_sec"] = round(time.time() - t0, 3)
    return cid, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--level2-order-cap", type=int, default=5000)
    ap.add_argument("--level2-states-cap", type=int, default=8)
    ap.add_argument("--level3-order-cap", type=int, default=50000)
    ap.add_argument("--level3-ball-cap", type=int, default=30000)
    ap.add_argument("--level3-states-cap", type=int, default=8)
    ap.add_argument("--level3-max-cores", type=int, default=120)
    args = ap.parse_args()
    t0 = time.time()
    print("loading pools...", flush=True)
    raw_entries = load_pools()
    print("raw unique tables", len(raw_entries), "elapsed", round(time.time() - t0, 1), flush=True)
    cores = make_core_summary(raw_entries)
    print("unique canonical cores", len(cores), "elapsed", round(time.time() - t0, 1), flush=True)
    # exact level2 for all skipped-or-small cores
    tasks = []
    for cid, c in cores.items():
        if c["reduced_states"] <= args.level2_states_cap and c["A"] ** 2 <= 200:
            tasks.append((cid, c["core_trans"], c["core_out"], c["A"], 2,
                          {"R": 8, "order_cap": args.level2_order_cap,
                           "ball_cap": None, "states_cap": args.level2_states_cap}))
        else:
            c["exact_l2"] = {"status": "SKIPPED_STATES", "states": c["reduced_states"],
                             "states_cap": args.level2_states_cap}
    print("level2 exact tasks", len(tasks), flush=True)
    ctx = mp.get_context("spawn")
    l2res = {}
    if tasks:
        with ctx.Pool(args.workers, initializer=worker_init) as pool:
            for i, (cid, res) in enumerate(pool.imap_unordered(exact_task, tasks, chunksize=4)):
                l2res[cid] = res
                if (i + 1) % 250 == 0:
                    print("  l2", i + 1, "/", len(tasks), "elapsed", round(time.time() - t0, 1), flush=True)
    for cid, c in cores.items():
        if cid in l2res:
            c["exact_l2"] = l2res[cid]
            c["exact_l2"]["classes_total_matches_rows"] = (
                c.get("rows_features_exact") and len(c["rows_features_exact"].get("classes", [])) >= 2 and
                c["rows_features_exact"]["classes"][1] == l2res[cid].get("classes_total")
            )
        elif "exact_l2" not in c:
            c["exact_l2"] = {"status": "NOT_RUN"}
    print("level2 done", round(time.time() - t0, 1), flush=True)

    # choose level3 shortlist
    def rows_order3(c):
        if c.get("rows"):
            for r in c["rows"]:
                if r.get("n") == 3:
                    return r.get("order")
        return None

    def proxy_sat(c):
        o3 = rows_order3(c)
        b = c.get("proxy_best_ball") or {}
        ball = b.get("ball")
        if o3 and ball and 1 < o3 < 100000:
            return ball / o3
        return None

    def l2_poor_key(c):
        e = c.get("exact_l2") or {}
        rows = c.get("rows_features_exact") or {}
        h = e.get("h_exact_final", 9.0) if e.get("status") == "OK" else 9.0
        sat = proxy_sat(c)
        alpha = rows.get("alpha_class")
        trend = rows.get("alpha_trend")
        interesting = (
            (sat is not None and sat <= 0.6) or
            c["proxy_flags"]["stage1"] or c["proxy_flags"]["stage2"] or
            (alpha is not None and alpha <= 0.4)
        )
        return (
            0 if interesting else 1,
            0 if (sat is not None and sat <= 0.6) else 1,
            0 if c["proxy_flags"]["stage1"] else 1,
            0 if c["proxy_flags"]["stage2"] else 1,
            alpha if alpha is not None else 9.0,
            trend if trend is not None else 0.0,
            h,
            -c["raw_tables"],
        )
    eligible = []
    for cid, c in cores.items():
        if c["reduced_states"] > args.level3_states_cap:
            continue
        if c["A"] ** 3 > 200:
            continue
        order3 = rows_order3(c)
        if order3 is not None and (order3 <= 0 or order3 > args.level3_order_cap):
            c["exact_l3"] = {"status": "SKIPPED_BY_ROWS_ORDER", "order3_rows": order3}
            continue
        eligible.append(cid)
    eligible.sort(key=lambda cid: l2_poor_key(cores[cid]))
    short = eligible[:args.level3_max_cores]
    print("level3 eligible", len(eligible), "testing", len(short), flush=True)
    tasks3 = []
    for cid in short:
        c = cores[cid]
        tasks3.append((cid, c["core_trans"], c["core_out"], c["A"], 3,
                       {"R": 8, "order_cap": args.level3_order_cap,
                        "ball_cap": args.level3_ball_cap,
                        "states_cap": args.level3_states_cap}))
    l3res = {}
    if tasks3:
        with ctx.Pool(args.workers, initializer=worker_init) as pool:
            for i, (cid, res) in enumerate(pool.imap_unordered(exact_task, tasks3, chunksize=1)):
                l3res[cid] = res
                if (i + 1) % 5 == 0:
                    print("  l3", i + 1, "/", len(tasks3), "elapsed", round(time.time() - t0, 1), flush=True)
    for cid, c in cores.items():
        if cid in l3res:
            c["exact_l3"] = l3res[cid]
            rows3_cls = None
            if c.get("rows"):
                for r in c["rows"]:
                    if r.get("n") == 3:
                        rows3_cls = r.get("classes")
            c["exact_l3"]["classes_total_matches_rows"] = (
                rows3_cls is not None and rows3_cls == l3res[cid].get("classes_total"))
        elif "exact_l3" not in c:
            c["exact_l3"] = {"status": "NOT_RUN"}
    print("level3 done", round(time.time() - t0, 1), flush=True)

    # ranking / shortlist
    def exact_score(c):
        l3 = c.get("exact_l3") or {}
        l2 = c.get("exact_l2") or {}
        rows = c.get("rows_features_exact") or {}
        alpha = rows.get("alpha_class")
        if alpha is None:
            alpha = 9.0
        if l3.get("status") == "OK":
            h = l3.get("h_exact_final", 9.0)
            sat = l3.get("saturation_ball_over_order", 1.0)
            return (0,
                    0 if l3.get("exact_class_poor") else 1,
                    0 if (sat is not None and sat < 0.5) else 1,
                    0 if (c.get("proxy_flags") or {}).get("stage1") else 1,
                    round(h, 6), round(sat or 0.0, 4), alpha,
                    -c["raw_tables"], c["core_id"])
        if l3.get("status") == "NOT_RUN":
            return (1, 0, 0, 0, 9.0, 9.0, alpha, -c["raw_tables"], c["core_id"])
        h = l2.get("h_exact_final", 9.0) if l2.get("status") == "OK" else 9.0
        sat = l2.get("saturation_ball_over_order", 1.0) if l2.get("status") == "OK" else 1.0
        return (2, 0, 0 if sat < 0.5 else 1, 0 if (c.get("proxy_flags") or {}).get("stage1") else 1,
                round(h, 6), round(sat, 4), alpha, -c["raw_tables"], c["core_id"])

    # CSV rows (all cores, then shortlist)
    def core_row(c):
        l2 = c.get("exact_l2") or {}
        l3 = c.get("exact_l3") or {}
        rows = c.get("rows_features_exact") or {}
        pf = c.get("proxy_flags") or {}
        b = c.get("proxy_best_ball") or {}
        l2f = l2.get("final") or {}
        l3f = l3.get("final") or {}
        return {
            "core_id": c["core_id"],
            "canonical": c["canonical"],
            "A": c["A"],
            "reduced_states": c["reduced_states"],
            "k1_nontrivial": c["k1_nontrivial"],
            "trivial_states": c["trivial_states"],
            "raw_tables": c["raw_tables"],
            "member_records": c["member_records"],
            "pools": ";".join("%s:%d" % (k, v) for k, v in c["pools"].most_common()),
            "known_plateau": c.get("known_plateau") or "",
            "profile_matches_round3_plateau": bool(c.get("profile_matches_round3_plateau")),
            "proxy_stage1": pf.get("stage1", False),
            "proxy_stage2": pf.get("stage2", False),
            "proxy_stage3": pf.get("stage3", False),
            "proxy_alpha_class": c.get("proxy_alpha_class"),
            "rows_alpha_class": rows.get("alpha_class"),
            "rows_alpha_trend": rows.get("alpha_trend"),
            "rows_class_rate": rows.get("class_rate"),
            "rows_order_rate": rows.get("order_rate"),
            "rows_orders": ";".join(str(x) for x in rows.get("orders", [])) if rows else "",
            "rows_classes": ";".join(str(x) for x in rows.get("classes", [])) if rows else "",
            "proxy_ball": b.get("ball"),
            "proxy_ball_types": b.get("types"),
            "proxy_ball_max_fiber": b.get("max_fiber"),
            "proxy_ball_margin": b.get("margin"),
            "proxy_ball_h_type": b.get("h_type"),
            "proxy_ball_beta": b.get("beta"),
            "proxy_ball_capped": b.get("ball_capped"),
            "l2_status": l2.get("status"),
            "l2_order": l2.get("order"),
            "l2_classes_total": l2.get("classes_total"),
            "l2_ball": l2f.get("ball"),
            "l2_R_final": l2f.get("R"),
            "l2_classes_met_ball": l2f.get("exact_classes"),
            "l2_h_exact": l2.get("h_exact_final"),
            "l2_exact_class_poor": l2.get("exact_class_poor"),
            "l2_saturation": l2.get("saturation_ball_over_order"),
            "l2_classes_match_rows": l2.get("classes_total_matches_rows"),
            "l3_status": l3.get("status"),
            "l3_order": l3.get("order"),
            "l3_classes_total": l3.get("classes_total"),
            "l3_ball": l3f.get("ball"),
            "l3_R_final": l3f.get("R"),
            "l3_classes_met_ball": l3f.get("exact_classes"),
            "l3_h_exact": l3.get("h_exact_final"),
            "l3_exact_class_poor": l3.get("exact_class_poor"),
            "l3_saturation": l3.get("saturation_ball_over_order"),
            "l3_classes_match_rows": l3.get("classes_total_matches_rows"),
            "l3_ball_capped": l3.get("ball_capped"),
            "stage4_exact_verdict": (
                "class_poor_exact" if l3.get("exact_class_poor") else
                ("class_rich_exact" if l3.get("status") == "OK" else "")),
            "first_hash": (c.get("first_meta") or {}).get("hash"),
            "names": ";".join(c.get("names", [])[:4]),
        }

    cores_list = list(cores.values())
    cores_list.sort(key=exact_score)
    csv_fields = list(core_row(cores_list[0]).keys()) if cores_list else []
    p_csv = os.path.join(OUT, "exact_class_rerank_results.csv")
    with open(p_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for c in cores_list:
            w.writerow(core_row(c))
    shortlist = []
    for c in cores_list[:60]:
        item = core_row(c)
        item["member_known_plateau_profile"] = c.get("profile_matches_round3_plateau")
        item["core_trans"] = c["core_trans"] if c["reduced_states"] <= 8 else None
        item["core_out"] = c["core_out"] if c["reduced_states"] <= 8 else None
        item["q_meta"] = c.get("q_meta")
        item["exact_l2_full"] = c.get("exact_l2")
        item["exact_l3_full"] = c.get("exact_l3")
        shortlist.append(item)
    def ranked_l3(c, unsat_only=True):
        l3 = c.get("exact_l3") or {}
        if l3.get("status") != "OK":
            return False
        sat = l3.get("saturation_ball_over_order", 1.0)
        if unsat_only and sat is not None and sat >= 0.5:
            return False
        return True
    l3_ranked = sorted(
        [dict(core_row(c), core_trans=(c["core_trans"] if c["reduced_states"] <= 8 else None),
              core_out=(c["core_out"] if c["reduced_states"] <= 8 else None),
              exact_l3_full=c.get("exact_l3"))
         for c in cores_list if ranked_l3(c, unsat_only=True)],
        key=lambda x: (0 if x["l3_exact_class_poor"] else 1,
                       x["l3_h_exact"] if x["l3_h_exact"] is not None else 9.0,
                       x["l3_saturation"] if x["l3_saturation"] is not None else 1.0,
                       x["core_id"]))
    summary = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "script": "scripts/exact_class_rerank.py",
        "elapsed_seconds": round(time.time() - t0, 2),
        "raw_unique_tables": len(raw_entries),
        "unique_cores": len(cores),
        "canonical_cores_full": sum(1 for c in cores.values() if c["canonical"]),
        "level2_exact_ok": sum(1 for c in cores.values()
                               if (c.get("exact_l2") or {}).get("status") == "OK"),
        "level2_order_bound": sum(1 for c in cores.values()
                                  if (c.get("exact_l2") or {}).get("status") == "ORDER_BOUND"),
        "level2_exact_class_poor": sum(1 for c in cores.values()
                                       if (c.get("exact_l2") or {}).get("exact_class_poor")),
        "level3_tested": len(tasks3),
        "level3_exact_ok": sum(1 for c in cores.values()
                               if (c.get("exact_l3") or {}).get("status") == "OK"),
        "level3_order_bound": sum(1 for c in cores.values()
                                  if (c.get("exact_l3") or {}).get("status") == "ORDER_BOUND"),
        "level3_exact_class_poor": sum(1 for c in cores.values()
                                       if (c.get("exact_l3") or {}).get("exact_class_poor")),
        "level3_exact_class_poor_unsaturated": sum(
            1 for c in cores.values()
            if (c.get("exact_l3") or {}).get("status") == "OK"
            and (c.get("exact_l3") or {}).get("exact_class_poor")
            and ((c.get("exact_l3") or {}).get("saturation_ball_over_order") or 1.0) < 0.5),
        "known_plateau_raw_table_counts": {
            lab: sum(c["raw_tables"] for c in cores.values() if c.get("known_plateau") == lab)
            for lab in ("round3_rev_core", "round3_fwd_core", "round3_parent_core")},
        "top_cores": shortlist,
        "ranked_unsaturated_exact_l3": l3_ranked[:120],
        "all_cores_summary": [
            dict(core_row(c),
                 core_trans=(c["core_trans"] if c["reduced_states"] <= 8 else None),
                 core_out=(c["core_out"] if c["reduced_states"] <= 8 else None))
            for c in cores_list],
    }
    atomic_json(os.path.join(OUT, "exact_class_rerank_results.json"), summary)
    atomic_json(os.path.join(DATA, "exact_class_rerank_results.json"), summary)
    print("done raw=%d cores=%d l2ok=%d l3tested=%d l3ok=%d l3poor=%d elapsed=%.1fs" % (
        len(raw_entries), len(cores), summary["level2_exact_ok"], len(tasks3),
        summary["level3_exact_ok"], summary["level3_exact_class_poor"],
        time.time() - t0), flush=True)
    print("known plateau raw counts", summary["known_plateau_raw_table_counts"], flush=True)
    for item in shortlist[:15]:
        print("TOP", item["core_id"], "A", item["A"], "r", item["reduced_states"],
              "raws", item["raw_tables"], "pools", item["pools"][:60],
              "alpha", item["rows_alpha_class"], "l2", item["l2_status"], item["l2_h_exact"],
              "l3", item["l3_status"], item["l3_h_exact"], "s4", item["stage4_exact_verdict"],
              "sat", item["l3_saturation"], flush=True)


if __name__ == "__main__":
    main()
