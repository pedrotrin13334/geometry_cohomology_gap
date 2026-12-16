#!/usr/bin/env python3
"""Extrapolate four-axis targets toward the Guba-Sapir counterexample region
and search for explicit Mealy automata, then apply the refined sieve.

Meaningful direction: axis 2 (alpha_class = class_rate/order_rate,
class-poorness).  For each of two same-state-count anchor pairs
    p1 = prior type-poor / combined candidate,
    p2 = low-alpha_class four-axis seed,
we extrapolate one step along axis 2 only:
    target alpha_class = p2.alpha_class + (p2.alpha_class - p1.alpha_class),
freezing axis 1/3/4 at p2 (so the move is purely class-poorness while
preserving observed state/composition/generator coordinates).

Search:
  * 8 parallel single-thread workers (one per core, nice 10) mutate the
    anchor / low-alpha tables and sample nearby Mealy universes;
  * C-core level screen gives order/class sequences -> alpha_class,
    comp_rate (Omega composition length, A<=4 levels), k1_v2;
  * numpy ball census gives beta/gamma_max/margin/h_type;
  * candidates are scored by proximity to the extrapolated four-axis target
    plus refined-sieve stages 1-3;
  * top survivors get a Python exact-class stage-4 computation in a small
    level quotient when the group order is small enough (and GAP axis4
    generator rank for finalists);
  * outputs are written incrementally; smoke mode uses --tag.

Usage:
  python3 scripts/counterexample_extrapolation.py [--seconds 45]
      [--workers 8] [--tag smoke] [--seed 20261215]
"""
import argparse
import csv
import itertools
import json
import math
import os
import signal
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
from post_run_filter import seed_to_table0, canonical_mealy

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
os.makedirs(OUT, exist_ok=True)
os.makedirs(DATA, exist_ok=True)

TARGETS_PATH = os.path.join(OUT, "counterexample_extrapolation_targets.json")
TARGETS_CSV = os.path.join(OUT, "counterexample_extrapolation_targets.csv")

# anchors: name -> kind
ANCHOR_NAMES = ["a2t_ef03468c01", "a3t_cc348c382f", "a3t_d50e0cd179",
                "a3t_d50e0cd179", "a2t_79bbe62a34", "a3_cf9be944d3",
                "a3_af24d37a59", "longrun_01_9555f936", "longrun_02_126734cb",
                "longrun_03_d7a1e5a3", "longrun_04_14d9a2ab"]

# Extrapolation anchors in four axes.  Axis values for p1/p2 are computed in
# build_targets() from atlas/seed data; here we store names and the known
# coordinates for documentation.
PAIRS = [
    {"pair_id": "TARGET_K1_2", "p1": "a2t_ef03468c01", "p2": "longrun_01_9555f936",
     "chart": "same reduced state count k1_v2=2; axis2 linear extrapolation",
     "p1_alpha_class": 0.5406867622277892, "p2_alpha_class": 0.3493172123815641,
     "p2_comp_rate": 1.0, "p2_k1": 2, "p2_axis4": 2},
    {"pair_id": "TARGET_K1_3", "p1": "a3t_cc348c382f", "p2": "longrun_03_d7a1e5a3",
     "chart": "same reduced state count k1_v2=3; axis2 linear extrapolation",
     "p1_alpha_class": 0.44490583982426424, "p2_alpha_class": 0.2841648634135747,
     "p2_comp_rate": 1.8073549220576042, "p2_k1": 3, "p2_axis4": 2},
]


def build_targets():
    targets = []
    for p in PAIRS:
        d_alpha = p["p2_alpha_class"] - p["p1_alpha_class"]
        target_alpha = p["p2_alpha_class"] + d_alpha
        targets.append({
            "pair_id": p["pair_id"], "chart": p["chart"],
            "p1_name": p["p1"], "p2_name": p["p2"],
            "axis1_comp_rate": p["p2_comp_rate"],
            "axis2_alpha_class": target_alpha,
            "axis3_states": p["p2_k1"],
            "axis4_ball_generator_rank": p["p2_axis4"],
            "direction_axis2": d_alpha,
            "p1_alpha_class": p["p1_alpha_class"],
            "p2_alpha_class": p["p2_alpha_class"],
            "rule": "axis2-only extrapolation: target=p2+(p2-p1) on axis2; axes 1,3,4 frozen at p2",
            "interpretation": "Move from observed anchor p2 further in the decreasing alpha_class (class-poorness) direction along the only direct class-poorness axis; axis 3 state count and axis 1 composition-length rate are kept at the observed low-alpha endpoint.",
        })
    os.makedirs(OUT, exist_ok=True)
    with open(TARGETS_PATH, "w") as fh:
        json.dump({"generated_at": datetime.now(timezone.utc).isoformat(),
                   "axes": {
                       "axis1": "composition-length rate comp_rate",
                       "axis2": "alpha_class = class_rate/order_rate (class-poorness)",
                       "axis3": "k1_v2 minimal reduced Mealy states",
                       "axis4": "d(G_n) level quotient minimal generator rank (GAP)"},
                   "targets": targets}, fh, indent=1)
    cols = ["pair_id", "chart", "p1_name", "p2_name", "p1_alpha_class", "p2_alpha_class",
            "direction_axis2", "axis1_comp_rate", "axis2_alpha_class", "axis3_states",
            "axis4_ball_generator_rank", "rule", "interpretation"]
    with open(TARGETS_CSV, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for t in targets:
            w.writerow({k: t.get(k) for k in cols})
    return targets


def load_anchor_tables():
    reps = lcr.load_atlas_reps()
    anchors = []
    for nm in ANCHOR_NAMES:
        if nm in reps:
            r = reps[nm]
            anchors.append({"name": nm, "S": r["S"], "A": r["A"],
                            "trans": r["trans"], "out": r["out"]})
    # new seeds from last filtered batch
    batch_path = os.path.join(DATA, "seed_batch_longrun.json")
    if os.path.exists(batch_path):
        try:
            for s in json.load(open(batch_path)).get("seeds", []):
                tr, ou, A = seed_to_table0(s)
                anchors.append({"name": s["name"], "S": len(tr), "A": A,
                                "trans": tr, "out": ou})
        except Exception:
            pass
    # dedupe by name
    seen = set(); out = []
    for a in anchors:
        if a["name"] not in seen:
            seen.add(a["name"]); out.append(a)
    return out


def target_distance(feat, target):
    ac = feat.get("alpha_class")
    comp = feat.get("comp_rate")
    k1 = feat.get("k1_v2")
    da = abs((ac if ac is not None else 0.8) - target["axis2_alpha_class"])
    d1 = abs((comp if comp is not None else 2.0) - target["axis1_comp_rate"])
    d3 = abs((k1 if k1 is not None else 4) - target["axis3_states"])
    return da / 0.20 + 0.25 * d1 + 0.20 * d3


def score_candidate(feat, ball, target):
    """Multi-objective sieve score: target proximity + stage 1/2/3 pressure.

    Type-poorness (small h_type and small/negative margin) is weighted more
    heavily than raw profile proximity, because low alpha_class alone does not
    imply a type-poor ball; stage 1 exponential growth is mandatory.
    """
    dist = target_distance(feat, target)
    score = 0.40 * dist
    if ball and ball.get("status") == "OK":
        beta = ball.get("beta", 0.0)
        ratio = ball.get("ball_last_ratio") or 0.0
        ht = ball.get("h_type", 9.0)
        margin = ball.get("margin", 9.0)
        s1 = (not feat.get("finite")) and beta > 0.6 and ratio > 1.5 and not ball.get("ball_capped")
        s2 = ht <= 0.35 and margin <= 0.05
        ac = feat.get("alpha_class")
        s3 = ((ac is not None and ac <= 0.4) or
              (feat.get("alpha_trend") is not None and feat["alpha_trend"] <= -0.2) or
              (feat.get("class_rate") is not None and feat["class_rate"] <= 0.8))
        score += (0.0 if s1 else 2.0)
        score += 5.0 * max(0.0, ht - 0.25) + 6.0 * max(0.0, margin)
        score += 0.3 * max(0.0, (feat.get("class_rate") or 0.0) - 0.8)
        if s2:
            score -= 1.5
        if s3:
            score -= 0.7
        flags = {"stage1_exponential_word_growth": bool(s1),
                 "stage2_type_poor_ball": bool(s2),
                 "stage3_class_budget": bool(s3)}
    else:
        flags = {"stage1_exponential_word_growth": False,
                 "stage2_type_poor_ball": False,
                 "stage3_class_budget": False}
        score += 3.0
    return score, flags


def exact_stage4(table, A, level=2, Rmax=8, order_cap=3000, ball_cap=12000):
    """Exact conjugacy classes met by the ball in the level-m quotient."""
    trans, out = table
    S = len(trans)
    try:
        perms_np = lcr.level_perms_np(out, trans, level, S, A)
    except Exception as exc:
        return {"status": "ERROR", "note": str(exc)}
    n = A ** level
    perms = [tuple(int(x) for x in p) for p in perms_np]
    ident = tuple(range(n))

    def compose(a, b):
        return tuple(a[b[i]] for i in range(n))

    def invp(p):
        q = [0] * n
        for i, j in enumerate(p):
            q[j] = i
        return tuple(q)

    # enumerate group
    group = {ident: 0}
    elems = [ident]
    frontier = [ident]
    while frontier and len(elems) <= order_cap:
        nxt = []
        for g in frontier:
            for s in perms:
                h = compose(g, s)
                if h not in group:
                    group[h] = len(elems)
                    elems.append(h)
                    nxt.append(h)
                    if len(elems) > order_cap:
                        break
            if len(elems) > order_cap:
                break
        frontier = nxt
    if len(elems) > order_cap:
        return {"status": "ORDER_BOUND", "level": level, "order": len(elems),
                "order_cap": order_cap, "note": "group order exceeded cap"}
    order = len(elems)
    # conjugacy classes by union-find over conjugation by generators and inverses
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

    gens_all = perms + [invp(p) for p in perms]
    for g in elems:
        gi = group[g]
        for s in gens_all:
            conj = compose(compose(s, g), invp(s))
            union(gi, group[conj])
    classes_total = len({find(i) for i in range(order)})
    # ball BFS
    ball = {ident}
    frontier = [ident]
    seen_classes = {find(group[ident])}
    rows = []
    for R in range(1, Rmax + 1):
        nxt = []
        for x in frontier:
            for s in gens_all:
                y = compose(x, s)
                if y not in ball:
                    ball.add(y)
                    nxt.append(y)
                    seen_classes.add(find(group[y]))
                    if len(ball) >= ball_cap:
                        break
            if len(ball) >= ball_cap:
                break
        he = math.log(len(seen_classes)) / R if len(seen_classes) > 1 else 0.0
        rows.append({"R": R, "ball": len(ball), "exact_classes": len(seen_classes),
                     "h_exact": he})
        frontier = nxt
        if len(ball) >= ball_cap or not nxt:
            break
    final = rows[-1] if rows else {"R": 0, "ball": 1, "exact_classes": 1, "h_exact": 0.0}
    # simple stage-4 verdict: high exact entropy in the small quotient is class-rich
    stage4_reject = final["h_exact"] > 0.35
    return {"status": "OK", "level": level, "order": order,
            "classes_total": classes_total, "ball_cap": ball_cap,
            "rows": rows, "final": final,
            "stage4_exact_class_poor": not stage4_reject,
            "stage4_reject_class_rich": stage4_reject}


def worker_main(shard, deadline, base_seed, tag, q):
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
              "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ.setdefault(k, "1")
    try:
        os.nice(19)  # lowest priority: keep desktop/interactive processes responsive
    except Exception:
        pass
    try:
        cpus = sorted(os.sched_getaffinity(0))
        if len(cpus) > 2:
            cpus = cpus[:-2]  # reserve two cores for desktop/interactive use
        if cpus:
            os.sched_setaffinity(0, {cpus[shard % len(cpus)]})
    except Exception:
        pass
    anchors = load_anchor_tables()
    by_sa = defaultdict(list)
    for a in anchors:
        by_sa[(a["S"], a["A"])].append(a)
    targets_data = json.load(open(TARGETS_PATH))["targets"] if os.path.exists(TARGETS_PATH) else build_targets()
    rng = np.random.default_rng(base_seed + 1009 * shard)
    perms_cache = {A: list(itertools.permutations(range(A))) for A in (2, 3, 4)}
    state = {"shard": shard, "batches": 0, "screened": 0, "ball_censuses": 0,
             "sent": 0, "candidates_stage1": 0, "candidates_stage2": 0}
    configs = [
        {"name": "mut_a2t", "S": 2, "A": 3, "batch": 300, "screen": 2, "horizon": 4,
         "ball_m": 6, "ball_R": 8, "ball_cap": 8000, "mut_frac": 0.85},
        {"name": "mut_a3t", "S": 3, "A": 3, "batch": 250, "screen": 2, "horizon": 4,
         "ball_m": 4, "ball_R": 8, "ball_cap": 8000, "mut_frac": 0.85},
        {"name": "mut_a3t2", "S": 3, "A": 3, "batch": 250, "screen": 2, "horizon": 4,
         "ball_m": 4, "ball_R": 8, "ball_cap": 8000, "mut_frac": 0.9},
        {"name": "mut_s3a4", "S": 3, "A": 4, "batch": 180, "screen": 2, "horizon": 4,
         "ball_m": 3, "ball_R": 8, "ball_cap": 4000, "mut_frac": 0.9},
        {"name": "mut_s4a3", "S": 4, "A": 3, "batch": 180, "screen": 2, "horizon": 4,
         "ball_m": 3, "ball_R": 8, "ball_cap": 4000, "mut_frac": 0.9},
        {"name": "rand_a3", "S": 3, "A": 3, "batch": 250, "screen": 2, "horizon": 4,
         "ball_m": 4, "ball_R": 8, "ball_cap": 8000, "mut_frac": 0.35},
        {"name": "rand_s2a3", "S": 2, "A": 3, "batch": 300, "screen": 2, "horizon": 4,
         "ball_m": 6, "ball_R": 8, "ball_cap": 8000, "mut_frac": 0.25},
        {"name": "rand_s3a2", "S": 3, "A": 2, "batch": 300, "screen": 2, "horizon": 4,
         "ball_m": 8, "ball_R": 8, "ball_cap": 8000, "mut_frac": 0.25},
    ]
    cfg = configs[shard % len(configs)]
    iteration = 0
    while time.time() < deadline:
        t0 = time.time()
        S, A = cfg["S"], cfg["A"]
        anchors_sa = by_sa.get((S, A), [])
        tables = []
        for _ in range(cfg["batch"]):
            if anchors_sa and rng.random() < cfg["mut_frac"]:
                a = anchors_sa[int(rng.integers(0, len(anchors_sa)))]
                tables.append(lcr.mutate((a["trans"], a["out"]), S, A, rng))
            else:
                TOTAL = (math.factorial(A) * (S ** A)) ** S
                idx = int(rng.integers(0, TOTAL))
                tables.append(lcr.decode_universe(idx, S, A, perms_cache[A]))
        if not tables:
            break
        screen_n = min(cfg["screen"], cfg["horizon"])
        order_cap = min(200000, automata_c.max_order_for(A ** screen_n, threads=1,
                                                         total_budget=1 << 25,
                                                         order_cap=200000))
        per_auto = [[] for _ in tables]
        for n in range(1, screen_n + 1):
            res = automata_c.evaluate_level_batch(A, S, tables, n, order_cap, 200000, threads=1)
            for j, (order, classes, status) in enumerate(res):
                per_auto[j].append({"n": n, "order": order, "classes": classes, "status": status})
        pre = []
        for j in range(len(tables)):
            rows = sorted(per_auto[j], key=lambda r: r["n"])
            f = lcr.features(rows)
            if f.get("n_ok", 0) < 2 or f.get("finite"):
                continue
            ac = f.get("alpha_class")
            cr = f.get("class_rate")
            at = f.get("alpha_trend")
            if ((ac is not None and ac <= 0.62) or (cr is not None and cr <= 1.3)
                    or (at is not None and at <= -0.15)):
                pre.append((min(target_distance(f, t) for t in targets_data), j, rows))
        pre.sort(key=lambda x: x[0])
        pre = pre[:18]
        extra_levels = list(range(screen_n + 1, cfg["horizon"] + 1))
        if pre and extra_levels and time.time() < deadline:
            for n in extra_levels:
                if time.time() >= deadline:
                    break
                sub = [tables[j] for _, j, _ in pre]
                res = automata_c.evaluate_level_batch(A, S, sub, n, order_cap, 200000, threads=1)
                for k, (order, classes, status) in enumerate(res):
                    per_auto[pre[k][1]].append({"n": n, "order": order, "classes": classes, "status": status})
        finalists = []
        for d0, j, _ in pre:
            rows = sorted(per_auto[j], key=lambda r: r["n"])
            f = lcr.features(rows)
            if f.get("n_ok", 0) < 2 or f.get("finite") or f.get("alpha_class") is None:
                continue
            k1 = lcr.table_k1_v2(tables[j][0], tables[j][1], A)
            f = dict(f); f["k1_v2"] = k1; f["axis3_states"] = k1
            t = min(targets_data, key=lambda z: target_distance(f, z))
            finalists.append((target_distance(f, t), j, rows, f, t, k1))
        finalists.sort(key=lambda x: x[0])
        # ball census on top few finalists (time permitting)
        # diverse finalists: best by target distance, plus best by class budget/type-poor proxy
        sel_idx = []
        for ix in range(min(len(finalists), 5)):
            sel_idx.append(ix)
        if len(finalists) > 5:
            alt = sorted(range(len(finalists)), key=lambda z: (
                (finalists[z][3].get("alpha_trend") if finalists[z][3].get("alpha_trend") is not None else 9.0),
                (finalists[z][3].get("class_rate") if finalists[z][3].get("class_rate") is not None else 9.0)))
            for z in alt[:2]:
                if z not in sel_idx:
                    sel_idx.append(z)
        for rank, ix in enumerate(sel_idx):
            d0, j, rows, f, t, k1 = finalists[ix]
            if time.time() >= deadline:
                break
            ball = None
            try:
                ball = lcr.ball_census_np(tables[j][0], tables[j][1], A,
                                          cfg["ball_m"], cfg["ball_R"], cfg["ball_cap"])
                state["ball_censuses"] += 1
            except Exception as exc:
                ball = {"status": "ERROR", "note": str(exc)}
            score, flags = score_candidate(f, ball, t)
            h = lcr.table_hash(tables[j][0], tables[j][1])
            rec = {
                "hash": h, "shard": shard, "config": cfg["name"], "S": S, "A": A,
                "rows": rows, "features": f, "ball": ball, "flags": flags,
                "target_id": t["pair_id"], "target_distance": d0, "sieve_score": score,
                "four_axis_estimate": {
                    "axis1_comp_rate": f.get("comp_rate"),
                    "axis2_alpha_class": f.get("alpha_class"),
                    "axis3_states": k1,
                    "axis4_ball_generator_rank": None,
                    "axis4_note": "GAP d(G_n) computed for finalists at report time",
                },
                "found_at": datetime.now(timezone.utc).isoformat(),
                "table": {"trans": tables[j][0], "out": tables[j][1]},
            }
            if flags.get("stage1_exponential_word_growth"):
                state["candidates_stage1"] += 1
            if flags.get("stage2_type_poor_ball"):
                state["candidates_stage2"] += 1
            q.put({"kind": "record", "record": rec})
            state["sent"] += 1
        state["batches"] += 1
        state["screened"] += len(tables)
        iteration += 1
        if time.time() - t0 < 0.05:
            pass
        if iteration % 10 == 0:
            q.put({"kind": "state", "state": state, "time": time.time()})
    q.put({"kind": "done", "state": state, "time": time.time()})



def gap_axis4_batch(records, max_records=6, horizon=3, timeout=90):
    """Compute GAP MinimalGeneratingSet ranks for top records (axis 4)."""
    recs = records[:max_records]
    if not recs:
        return {}
    try:
        import subprocess, tempfile
        raw = tempfile.mktemp(prefix="ax4_", suffix=".tsv")
        gpath = tempfile.mktemp(prefix="ax4_", suffix=".g")
        lines = ['LoadPackage("fr");;', 'out := OutputTextFile("%s", false);;' % raw]
        for ridx, r in enumerate(recs):
            tr = r["table"]["trans"]
            out = r["table"]["out"]
            # convert 0-based out perms and 1-based trans to mealy strings
            outs = lcr.images_to_cycle_strings(out, r["A"])
            tr1 = [[int(x) + 1 for x in row] for row in tr]
            dtxt = "[" + ",".join("[" + ",".join(str(x) for x in row) + "]" for row in tr1) + "]"
            otxt = "[" + ",".join(outs) + "]"
            name = r["hash"][:12]
            lines.append('tr := %s;; ou := %s;;' % (dtxt, otxt))
            lines.append('for n in [1..%d] do' % horizon)
            lines.append('  if %d^n <= 200 then' % r["A"])
            lines.append('    gens := List([1..%d], s -> ActivityPerm(MealyElement(tr, ou, s), n));;' % len(tr1))
            lines.append('    G := Group(gens);;')
            lines.append('    if Size(G) <= 5000 then ming := Length(MinimalGeneratingSet(G)); else ming := -1; fi;')
            lines.append(r'    WriteAll(out, Concatenation("AX4\t", "%s", "\t", String(n), "\t", String(Size(G)), "\t", String(ming), "\n"));' % name)
            lines.append('  fi;')
            lines.append('od;')
        lines.append('CloseStream(out);')
        lines.append('QUIT;')
        with open(gpath, "w") as fh:
            fh.write("\n".join(lines))
        subprocess.run(["gap", "-q", "-b", gpath], capture_output=True, text=True, timeout=timeout)
        outmap = defaultdict(list)
        if os.path.exists(raw):
            for line in open(raw):
                p = line.rstrip("\n").split("\t")
                if len(p) == 5 and p[0] == "AX4":
                    outmap[p[1]].append({"n": int(p[2]), "order": int(p[3]), "mingens": int(p[4])})
        for r in recs:
            rows = outmap.get(r["hash"][:12], [])
            good = [(x["n"], x["mingens"]) for x in rows if x["mingens"] > 0]
            if good:
                r["axis4_ball_generator_rank"] = good[-1][1]
                r["axis4_ball_generator_rank_level"] = good[-1][0]
                r["four_axis_estimate"]["axis4_ball_generator_rank"] = good[-1][1]
            else:
                r["axis4_ball_generator_rank"] = None
                r["axis4_ball_generator_rank_level"] = None
            r["axis4_gap_rows"] = rows
        for pth in (raw, gpath):
            try: os.remove(pth)
            except Exception: pass
    except Exception as exc:
        for r in recs:
            r.setdefault("axis4_ball_generator_rank", None)
            r.setdefault("axis4_ball_generator_rank_level", None)
            r["axis4_error"] = str(exc)
    return {r["hash"]: r.get("axis4_ball_generator_rank") for r in recs}

def merge_and_write(records, shard_states, args, elapsed, targets):
    # dedupe by hash
    by_h = {}
    for r in records:
        h = r["hash"]
        if h not in by_h or r["sieve_score"] < by_h[h]["sieve_score"]:
            by_h[h] = r
    recs = sorted(by_h.values(), key=lambda r: (
        not r["flags"].get("stage1_exponential_word_growth", False),
        r["sieve_score"]))
    # exact stage4 + GAP axis4 on top survivors (time-capped)
    top = recs[:30]
    gap_axis4_batch(top, max_records=min(12, len(top)), horizon=3, timeout=120)
    for r in top:
        if r["flags"].get("stage1_exponential_word_growth") or r["flags"].get("stage2_type_poor_ball"):
            r["stage4_exact"] = exact_stage4((r["table"]["trans"], r["table"]["out"]),
                                             r["A"], level=2, Rmax=8, order_cap=3000)
        else:
            r["stage4_exact"] = {"status": "NOT_RUN", "note": "not top sieve survivor"}
    # CSV summary
    tag = args.tag
    out_data = os.path.join(DATA, "counterexample_search_%s.json" % tag)
    out_json = os.path.join(OUT, "counterexample_sieve_candidates_%s.json" % tag)
    out_csv = os.path.join(OUT, "counterexample_sieve_candidates_%s.csv" % tag)
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "tag": tag, "smoke": bool(args.smoke),
        "seconds_requested": args.seconds, "elapsed_seconds": elapsed,
        "workers": args.workers, "seed": args.seed,
        "shards": shard_states,
        "targets": targets,
        "n_records": len(recs),
        "n_stage1": sum(1 for r in recs if r["flags"].get("stage1_exponential_word_growth")),
        "n_stage2": sum(1 for r in recs if r["flags"].get("stage2_type_poor_ball")),
        "n_stage3": sum(1 for r in recs if r["flags"].get("stage3_class_budget")),
        "n_stage1_2": sum(1 for r in recs if r["flags"].get("stage1_exponential_word_growth")
                          and r["flags"].get("stage2_type_poor_ball")),
        "n_stage1_3": sum(1 for r in recs if r["flags"].get("stage1_exponential_word_growth")
                          and r["flags"].get("stage3_class_budget")),
        "records": recs,
    }
    with open(out_data, "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    with open(out_json, "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    cols = ["hash", "shard", "config", "S", "A", "target_id", "target_distance",
            "sieve_score", "k1_v2", "comp_rate", "alpha_class", "alpha_g", "alpha_trend",
            "class_rate", "order_rate", "class_regime", "stage1_exponential_word_growth",
            "stage2_type_poor_ball", "stage3_class_budget",
            "ball_status", "beta", "gamma_max", "margin", "h_type", "ball_last_ratio",
            "axis4_ball_generator_rank", "axis4_level",
            "stage4_status", "stage4_h_exact", "stage4_classes", "stage4_order"]
    with open(out_csv, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in recs:
            f = r.get("features", {}); b = r.get("ball") or {}; fl = r.get("flags", {})
            s4 = r.get("stage4_exact") or {}
            fin = s4.get("final") or {}
            w.writerow({
                "hash": r["hash"], "shard": r["shard"], "config": r["config"],
                "S": r["S"], "A": r["A"], "target_id": r["target_id"],
                "target_distance": round(r["target_distance"], 4),
                "sieve_score": round(r["sieve_score"], 4),
                "k1_v2": f.get("k1_v2"), "comp_rate": f.get("comp_rate"),
                "alpha_class": f.get("alpha_class"), "alpha_g": f.get("alpha_g"),
                "alpha_trend": f.get("alpha_trend"), "class_rate": f.get("class_rate"),
                "order_rate": f.get("order_rate"), "class_regime": f.get("class_regime"),
                "stage1_exponential_word_growth": fl.get("stage1_exponential_word_growth"),
                "stage2_type_poor_ball": fl.get("stage2_type_poor_ball"),
                "stage3_class_budget": fl.get("stage3_class_budget"),
                "ball_status": b.get("status"), "beta": b.get("beta"),
                "gamma_max": b.get("gamma_max"), "margin": b.get("margin"),
                "h_type": b.get("h_type"), "ball_last_ratio": b.get("ball_last_ratio"),
                "axis4_ball_generator_rank": r.get("axis4_ball_generator_rank"),
                "axis4_level": r.get("axis4_ball_generator_rank_level"),
                "stage4_status": s4.get("status"),
                "stage4_h_exact": fin.get("h_exact"),
                "stage4_classes": fin.get("exact_classes"),
                "stage4_order": s4.get("order"),
            })
    return summary, out_data, out_json, out_csv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=int, default=45)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--tag", default="smoke")
    ap.add_argument("--seed", type=int, default=20261215)
    ap.add_argument("--smoke", action="store_true", default=False)
    args = ap.parse_args()
    targets = build_targets()
    import multiprocessing as mp
    ctx = mp.get_context("fork")
    q = ctx.Queue()
    deadline = time.time() + args.seconds
    procs = []
    for i in range(args.workers):
        p = ctx.Process(target=worker_main, args=(i, deadline, args.seed, args.tag, q))
        p.daemon = True
        p.start()
        procs.append(p)
    records = []
    shard_states = {}
    t_start = time.time()
    done = 0
    live_path = os.path.join(DATA, "counterexample_search_%s_live.json" % args.tag)
    last_write = 0
    while done < len(procs):
        try:
            msg = q.get(timeout=0.5)
        except Exception:
            if all(not p.is_alive() for p in procs):
                break
            continue
        kind = msg.get("kind")
        if kind == "record":
            records.append(msg["record"])
        elif kind == "state":
            shard_states[str(msg["state"]["shard"])] = msg["state"]
        elif kind == "done":
            shard_states[str(msg["state"]["shard"])] = msg["state"]
            done += 1
        now = time.time()
        if now - last_write > 2.0:
            try:
                with open(live_path, "w") as fh:
                    json.dump({"elapsed": now - t_start, "records": len(records),
                               "shards": shard_states}, fh, default=str)
            except Exception:
                pass
            last_write = now
    for p in procs:
        p.join(timeout=2)
        if p.is_alive():
            p.terminate()
    elapsed = time.time() - t_start
    summary, out_data, out_json, out_csv = merge_and_write(records, shard_states, args, elapsed, targets)
    print("counterexample_search tag=%s elapsed=%.1fs workers=%d records=%d stage1=%d stage2=%d stage1&2=%d stage1&3=%d" % (
        args.tag, elapsed, args.workers, summary["n_records"], summary["n_stage1"],
        summary["n_stage2"], summary["n_stage1_2"], summary["n_stage1_3"]))
    print("targets:", [(t["pair_id"], round(t["axis2_alpha_class"], 4)) for t in targets])
    print("wrote", out_data, out_json, out_csv)
    for r in summary["records"][:5]:
        f = r["features"]; b = r["ball"] or {}
        print("TOP", r["hash"][:10], r["config"], "S", r["S"], "A", r["A"],
              "k1", f.get("k1_v2"), "comp", f.get("comp_rate"), "alpha", f.get("alpha_class"),
              "ball", b.get("status"), "h", b.get("h_type"), "margin", b.get("margin"),
              "flags", r["flags"], "score", round(r["sieve_score"], 3))


if __name__ == "__main__":
    main()
