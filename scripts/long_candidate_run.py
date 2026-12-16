#!/usr/bin/env python3
"""Sharded, resumable 4-hour candidate-aimed Mealy automaton seed search.

Architecture:
  * Parent process spawns one worker per core (default 8 shards, each worker
    uses a single-threaded C-core call; OMP_NUM_THREADS=1) so the whole run
    shards along all cores.
  * Each worker screens random under-sampled universes and mutations around
    the prior atlas candidate neighborhoods with the compiled C core
    (order/class screening), runs numpy ball census (beta/gamma_max/margin/
    h_type) on promising fingerprints, and updates predictions.
  * Every worker writes partial output continuously and atomically:
      shard_<i>_state.json        resumable next_iter + counts + elapsed
      shard_<i>_fingerprints.jsonl appended promising records (without table)
      shard_<i>_alerts.jsonl      appended candidate alerts (with table)
      shard_<i>_top.json          top candidate tables (atomic rewrite)
      shard_<i>.log               per-shard progress
    The parent merges into data/long_run/{state.json,progress.log,
    alerts.jsonl,top_candidates.json} every few seconds.  A killed run can
    be resumed by rerunning the same command with --resume (or automatically
    if data/long_run/run_state.json exists and --fresh is not given).
  * At the end, the parent builds data/seed_batch_longrun.json from the best
    novel candidate seeds (alerts first, then combined score, diverse
    across universes) and with --ingest-at-end runs:
        seed_ingest.py -> candidate_study.py -> writeback_seeds.py ->
        report_seeds.py
    so new seed data is profiled with the same screening filters and added
    to the atlas (additions only).

Usage:
  python3 -u scripts/long_candidate_run.py [seconds] [threads] [seed] \
      [--ingest-at-end] [--resume|--fresh]
  Internal: python3 scripts/long_candidate_run.py --worker --shard I \
      --deadline EPOCH [--fresh]
"""
import ast
import hashlib
import itertools
import json
import math
import os
import re
import subprocess
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEARCH = os.path.join(ROOT, "results", "searches", "cloud_selection")
sys.path.insert(0, SEARCH)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import automata_c
from minimal_states import minimize_table

OUTDIR = os.path.join(ROOT, "data", "long_run")
os.makedirs(OUTDIR, exist_ok=True)
RUN_STATE = os.path.join(OUTDIR, "run_state.json")
GLOBAL_STATE = os.path.join(OUTDIR, "state.json")
PROGRESS_LOG = os.path.join(OUTDIR, "progress.log")
GLOBAL_TOP = os.path.join(OUTDIR, "top_candidates.json")
GLOBAL_ALERTS = os.path.join(OUTDIR, "alerts.jsonl")
GLOBAL_FPS = os.path.join(OUTDIR, "fingerprints.jsonl")
RAW_BATCH = os.path.join(ROOT, "data", "seed_batch_longrun_raw.json")
BATCH = os.path.join(ROOT, "data", "seed_batch_longrun.json")


# ----------------------------- shared utilities -----------------------------

def cycle_string(perm):
    seen = set()
    cycles = []
    for i in range(1, len(perm) + 1):
        if i in seen:
            continue
        cyc = []
        x = i
        while x not in seen:
            seen.add(x)
            cyc.append(x)
            x = perm[x - 1]
        if len(cyc) > 1:
            cycles.append("(" + ",".join(str(v) for v in cyc) + ")")
    return "".join(cycles) if cycles else "()"


def images_to_cycle_strings(out0, A):
    return [cycle_string([v + 1 for v in img]) for img in out0]


def parse_cycle_images(s, A):
    img = list(range(1, A + 1))
    for m in re.finditer(r"\(([^)]*)\)", str(s)):
        inner = m.group(1).strip()
        if not inner:
            continue
        cyc = [int(x) for x in inner.split(",") if x.strip()]
        if len(cyc) > 1:
            for a, b in zip(cyc, cyc[1:] + cyc[:1]):
                img[a - 1] = b
    return [x - 1 for x in img]


def decode_universe(idx, S, A, perms):
    nperm = len(perms)
    codes = nperm * S ** A
    trans, out = [], []
    for _ in range(S):
        code = idx % codes
        idx //= codes
        pi = code % nperm
        rest = code // nperm
        row = []
        for _ in range(A):
            row.append(rest % S)
            rest //= S
        trans.append(row)
        out.append([int(x) for x in perms[pi]])
    return trans, out


def table_hash(trans, out):
    return hashlib.sha1(json.dumps([trans, out], separators=(",", ":")).encode()).hexdigest()


def slope(xs, ys):
    if len(xs) < 2:
        return None
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    den = sum((x - mx) ** 2 for x in xs)
    if not den:
        return None
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den


def omega_int(n):
    """Total prime-factor count Omega(n) (composition length for solvable orders)."""
    if n is None or n <= 1:
        return 0
    x = int(n)
    total = 0
    d = 2
    while d * d <= x and d <= 200000:
        while x % d == 0:
            x //= d
            total += 1
        d = 3 if d == 2 else d + 2
    if x > 1:
        total += 1
    return total


def table_k1_v2(trans, out, A):
    """Minimal reduced Mealy state count (axis3), Python refinement."""
    try:
        outs = images_to_cycle_strings(out, A)
        tr1 = [[int(x) + 1 for x in row] for row in trans]
        return minimize_table(tr1, outs, A)["nontrivial_states"]
    except Exception:
        return None


def features(rows):
    """Level screening features plus four-axis v3 quantities.

    All search shards have tree degree A<=4, so every level quotient is
    solvable (Burnside p^a q^b / 2-group) and Omega(order) equals its
    composition length.  For a general group a non-solvable level would need
    the explicit simple composition factors (seed_ingest.py handles that via
    GAP chains); the long-run fast screen uses Omega as an exact proxy on
    A<=4 shards.
    """
    ok = sorted([r for r in rows if r["status"] == 0 and r["order"] > 0 and r["classes"] > 0],
                key=lambda r: r["n"])
    out = {"label": "insufficient", "class_rate": None, "class_rate_prev": None,
           "order_rate": None, "alpha_g": None, "alpha_class": None,
           "alpha_trend": None, "comp_rate": None, "comp_lengths": None,
           "finite": False, "decaying": False, "n_ok": len(ok)}
    if len(ok) < 2:
        return out
    ns = [r["n"] for r in ok]
    orders = [r["order"] for r in ok]
    ks = [r["classes"] for r in ok]
    lk = [math.log(k) for k in ks]
    lo = [math.log(o) for o in orders]
    w = min(4, len(ok))
    first = len(ok) - w
    class_rate = slope(ns[first:], lk[first:])
    order_rate = slope(ns[first:], lo[first:])
    prev = slope(ns[:first + 1], lk[:first + 1]) if first >= 2 else None
    alpha_g = lk[-1] / lo[-1] if lo[-1] > 0 else None
    alpha_class = None
    if class_rate is not None and order_rate is not None and abs(order_rate) > 1e-12:
        alpha_class = class_rate / order_rate
    elif alpha_g is not None:
        alpha_class = alpha_g
    alpha_trend = None
    if lo[first] > 0 and lk[first] > 0:
        alpha_trend = alpha_g - lk[first] / lo[first]
    # axis1: composition-length (Omega) log rate over levels
    comp_lengths = [{"n": r["n"], "composition_length": omega_int(r["order"])} for r in ok]
    cl_pairs = [(x["n"], x["composition_length"]) for x in comp_lengths if x["composition_length"] > 0]
    comp_rate = None
    if cl_pairs:
        wc = min(4, len(cl_pairs))
        sub = cl_pairs[-wc:]
        if len(sub) >= 2:
            comp_rate = slope([x[0] for x in sub], [math.log2(x[1]) for x in sub])
        else:
            comp_rate = 0.0
    steps = [lk[i] - lk[i - 1] for i in range(1, len(lk))]
    decaying = (len(steps) >= 2 and steps[-1] < steps[-2] - 0.05)
    finite = (orders[-1] == orders[-2] and ks[-1] == ks[-2])
    label = "finite" if finite else (
        "heuristic_rate" if (class_rate is not None and class_rate > 0.02
                             and (prev is None or class_rate >= 0.8 * prev))
        else "candidate")
    class_poor_flag = bool((not finite) and alpha_class is not None and alpha_class <= 0.35)
    out.update({
        "class_rate": class_rate, "class_rate_prev": prev, "order_rate": order_rate,
        "alpha_g": alpha_g, "alpha_class": alpha_class, "alpha_trend": alpha_trend,
        "comp_rate": comp_rate, "comp_lengths": comp_lengths,
        "class_poor_flag": class_poor_flag,
        "finite": finite, "decaying": decaying, "label": label,
        "class_regime": "finite" if finite else
                        ("class_rich" if label == "heuristic_rate" else "class_poor_candidate"),
        "promising_score": (class_rate if class_rate is not None else 9.0) +
                           0.5 * (alpha_class if alpha_class is not None else 1.0) +
                           0.5 * max(0.0, alpha_trend if alpha_trend is not None else 0.0) -
                           (0.25 if decaying else 0.0),
    })
    return out


def level_perms_np(root, trans, m, S, A):
    if m == 0:
        return [np.zeros(1, dtype=np.uint32) for _ in range(S)]
    prev = level_perms_np(root, trans, m - 1, S, A)
    half = A ** (m - 1)
    out = []
    for s in range(S):
        p = np.empty(A * half, dtype=np.uint32)
        for x in range(A):
            img = root[s][x]
            sec = prev[trans[s][x]]
            p[x * half:(x + 1) * half] = img * half + sec
        out.append(p)
    return out


def cycle_type_np(p):
    n = len(p)
    seen = np.zeros(n, dtype=bool)
    lengths = []
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = int(p[j])
                l += 1
            lengths.append(l)
    lengths.sort()
    return tuple(lengths)


def ball_census_np(trans, out, A, m, R, cap=12000):
    S = len(trans)
    if A ** m > 1500:
        return {"status": "POINT_BOUND", "ball_level": m, "ball_R": R, "note": "A^m>1500"}
    root = [[int(x) for x in row] for row in out]
    perms = level_perms_np(root, trans, m, S, A)
    n = A ** m
    gens = list(perms)
    for p in perms:
        inv = np.empty(n, dtype=np.uint32)
        inv[p] = np.arange(n, dtype=np.uint32)
        gens.append(inv)
    ident = np.arange(n, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    hist = {}
    capped = False
    last_ratio = None
    prev_ball = 1
    reached = 0
    for r in range(1, R + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    t = cycle_type_np(y)
                    hist[t] = hist.get(t, 0) + 1
                    if len(ball) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        last_ratio = len(ball) / prev_ball if prev_ball else None
        prev_ball = len(ball)
        reached = r
        if capped or not nxt:
            break
    ball_n = len(ball)
    types = len(hist) + (1 if hist else 0)
    max_f = max(hist.values()) if hist else 1
    mean_f = sum(hist.values()) / len(hist) if hist else 1.0
    beta = math.log(ball_n) / R if ball_n > 1 else 0.0
    gamma_max = math.log(max_f) / R if max_f > 1 else 0.0
    gamma_mean = math.log(mean_f) / R if mean_f > 1 else 0.0
    h_type = math.log(types) / R if types > 1 else 0.0
    return {
        "status": "OK", "ball_level": m, "ball_R": R, "ball": ball_n,
        "types": types, "max_fiber": max_f, "mean_fiber": mean_f,
        "beta": beta, "gamma_max": gamma_max, "gamma_mean": gamma_mean,
        "margin": beta - gamma_max, "h_type": h_type,
        "ball_last_ratio": last_ratio, "ball_capped": capped, "ball_reached": reached,
    }


def load_atlas_reps():
    reps_by = {}
    files = [
        ("a3", "automata3_sweep.json", 3, 2),
        ("a4b", "automata4b_enriched.json", 4, 2),
        ("a3t", "automata_3_3_enriched.json", 3, 3),
        ("a2t", "automata2t_sweep.json", 2, 3),
    ]
    for fam, fn, S, A in files:
        p = os.path.join(ROOT, "results", "atlas", fn)
        if not os.path.exists(p):
            continue
        d = json.load(open(p))
        for name, v in d.get("representatives", {}).items():
            tr = v["trans"]
            ou = v["outs"]
            if isinstance(tr, str):
                tr = json.loads(tr)
            if isinstance(ou, str):
                parsed = ast.literal_eval(ou)
                ou = [o if isinstance(o, str) else "(" + ",".join(map(str, o)) + ")" for o in parsed]
            else:
                ou = [str(o) for o in ou]
            trans0 = [[int(x) - 1 for x in row] for row in tr]
            out0 = [parse_cycle_images(o, A) for o in ou]
            reps_by[name] = {"family": fam, "S": S, "A": A, "trans": trans0, "out": out0}
    return reps_by


def load_candidate_seed_tables(reps_by):
    pool = []
    ranking_path = os.path.join(ROOT, "output", "candidate_aim_ranking.json")
    if os.path.exists(ranking_path):
        try:
            for r in json.load(open(ranking_path))["records"][:30]:
                nm = r["name"]
                if nm in reps_by and all(nm != p[0] for p in pool):
                    pool.append((nm, reps_by[nm]))
        except Exception:
            pass
    for nm in ("a3_af24d37a59", "a2t_ef03468c01", "a3t_cc348c382f",
               "a2t_79bbe62a34", "a3t_f8b0e37818", "a3t_4065336a61",
               "a2t_78170470ab", "a3_cafed8347d", "a4b_3d21cab95a"):
        if nm in reps_by and all(nm != p[0] for p in pool):
            pool.append((nm, reps_by[nm]))
    return pool


def load_known_fingerprints():
    known = set()
    try:
        import sqlite3
        con = sqlite3.connect(os.path.join(ROOT, "results", "atlas", "atlas.sqlite"))
        fams = ("automata3", "automata2t", "automata3t", "automata4b")
        q = "SELECT id FROM presentation WHERE family IN (%s)" % ",".join("?" * len(fams))
        for (pid,) in con.execute(q, fams):
            rows = list(con.execute(
                "SELECT n, order_text, classes, status FROM level WHERE presentation_id=? ORDER BY n", (pid,)))
            seq = []
            for n, ot, cl, st in rows:
                if st == "OK" and cl and int(cl) > 0:
                    seq.append((int(n), int(ot), int(cl)))
                elif st == "ORDERCAP":
                    break
            for L in range(2, len(seq) + 1):
                known.add(tuple(seq[:L]))
        con.close()
    except Exception:
        pass
    return known


def mutate(table, S, A, rng):
    trans = [row[:] for row in table[0]]
    out = [row[:] for row in table[1]]
    nmut = 1 if rng.random() < 0.65 else 2
    perms = list(itertools.permutations(range(A)))
    for _ in range(nmut):
        kind = int(rng.integers(0, 5))
        s = int(rng.integers(0, S))
        x = int(rng.integers(0, A))
        if kind == 0:
            trans[s][x] = int(rng.integers(0, S))
        elif kind == 1:
            out[s] = [int(v) for v in perms[int(rng.integers(0, len(perms)))]]
        elif kind == 2:
            i, j = rng.choice(A, size=2, replace=False)
            out[s] = out[s][:]
            out[s][int(i)], out[s][int(j)] = out[s][int(j)], out[s][int(i)]
        elif kind == 3:
            t = int(rng.integers(0, S))
            trans[s][x], trans[t][x] = trans[t][x], trans[s][x]
        else:
            out[s] = [int(v) for v in perms[int(rng.integers(0, len(perms)))]]
    return (trans, out)


# shard configurations: each shard uses ~1 core; batched configs sized by benchmark.
# Four-axis v3: every shard uses tree degree A<=4 so all level quotients are
# solvable and composition length = Omega(order) exactly (axis1 screen).
SHARD_CONFIGS = [
    [{"name": "a5b_u", "S": 5, "A": 2, "screen": 4, "horizon": 5,
      "ball_m": 8, "ball_R": 8, "ball_cap": 10000, "batch": 800, "extra_cap": 40,
      "mutate": False, "weight": 1.0}],
    [{"name": "a4t3_u", "S": 4, "A": 3, "screen": 2, "horizon": 3,
      "ball_m": 3, "ball_R": 8, "ball_cap": 10000, "batch": 250, "extra_cap": 50,
      "mutate": False, "weight": 1.0}],
    [{"name": "a3t4_u", "S": 3, "A": 4, "screen": 2, "horizon": 3,
      "ball_m": 3, "ball_R": 8, "ball_cap": 10000, "batch": 250, "extra_cap": 40,
      "mutate": False, "weight": 1.0}],
    [{"name": "a6b_u", "S": 6, "A": 2, "screen": 4, "horizon": 5,
      "ball_m": 8, "ball_R": 8, "ball_cap": 10000, "batch": 800, "extra_cap": 40,
      "mutate": False, "weight": 1.0}],
    [{"name": "a3_mut", "S": 3, "A": 2, "screen": 4, "horizon": 6,
      "ball_m": 8, "ball_R": 8, "ball_cap": 10000, "batch": 2000, "extra_cap": 50,
      "mutate": True, "weight": 1.0}],
    [{"name": "a4b_mut", "S": 4, "A": 2, "screen": 4, "horizon": 5,
      "ball_m": 8, "ball_R": 8, "ball_cap": 10000, "batch": 800, "extra_cap": 50,
      "mutate": True, "weight": 1.0}],
    [{"name": "a2t_mut", "S": 2, "A": 3, "screen": 3, "horizon": 5,
      "ball_m": 6, "ball_R": 8, "ball_cap": 10000, "batch": 250, "extra_cap": 40,
      "mutate": True, "weight": 1.0}],
    [{"name": "a3t_mut", "S": 3, "A": 3, "screen": 2, "horizon": 4,
      "ball_m": 4, "ball_R": 8, "ball_cap": 10000, "batch": 250, "extra_cap": 40,
      "mutate": True, "weight": 1.0}],
]
NUM_SHARDS = len(SHARD_CONFIGS)


def shard_paths(i):
    return {
        "state": os.path.join(OUTDIR, "shard_%d_state.json" % i),
        "fps": os.path.join(OUTDIR, "shard_%d_fingerprints.jsonl" % i),
        "alerts": os.path.join(OUTDIR, "shard_%d_alerts.jsonl" % i),
        "top": os.path.join(OUTDIR, "shard_%d_top.json" % i),
        "log": os.path.join(OUTDIR, "shard_%d.log" % i),
    }


def atomic_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(obj, fh, default=str)
    os.replace(tmp, path)


def worker_main(shard, deadline_epoch, base_seed, fresh):
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
              "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ.setdefault(k, "1")
    try:
        os.nice(10)  # keep the notebook/interactive processes responsive under full load
    except Exception:
        pass
    try:
        cpus = sorted(os.sched_getaffinity(0))
        if cpus:
            os.sched_setaffinity(0, {cpus[shard % len(cpus)]})
    except Exception:
        pass
    paths = shard_paths(shard)
    if fresh:
        for k in ("state", "fps", "alerts", "top"):
            if os.path.exists(paths[k]):
                os.remove(paths[k])
    configs = SHARD_CONFIGS[shard]
    weights = np.array([c["weight"] for c in configs], dtype=float)
    weights /= weights.sum()
    reps_by = load_atlas_reps()
    mutation_pool = load_candidate_seed_tables(reps_by)
    known_fps = load_known_fingerprints()
    perms_cache = {A: list(itertools.permutations(range(A))) for A in (2, 3, 4, 5)}

    state = {"shard": shard, "next_iter": 0, "elapsed_total": 0.0,
             "batches": 0, "automata_screened": 0, "promising_records": 0,
             "ball_censuses": 0, "alerts": 0, "novel_alerts": 0, "known_alerts": 0,
             "best_margin": None, "best_h_type": None,
             "best_alpha_class": None, "class_poor_alerts": 0,
             "universe_batches": defaultdict(int), "universe_automata": defaultdict(int)}
    seen_hashes = set()
    top = {}
    if not fresh:
        if os.path.exists(paths["state"]):
            try:
                st = json.load(open(paths["state"]))
                state.update(st)
                state["universe_batches"] = defaultdict(int, st.get("universe_batches", {}))
                state["universe_automata"] = defaultdict(int, st.get("universe_automata", {}))
            except Exception:
                pass
        if os.path.exists(paths["top"]):
            try:
                td = json.load(open(paths["top"]))
                for rec in td.get("top_candidates", []):
                    top[rec["hash"]] = rec
                    seen_hashes.add(rec["hash"])
            except Exception:
                pass
        if os.path.exists(paths["fps"]):
            try:
                for line in open(paths["fps"]):
                    try:
                        seen_hashes.add(json.loads(line)["hash"])
                    except Exception:
                        pass
            except Exception:
                pass
        if os.path.exists(paths["alerts"]):
            try:
                for line in open(paths["alerts"]):
                    try:
                        seen_hashes.add(json.loads(line)["hash"])
                    except Exception:
                        pass
            except Exception:
                pass

    fps_fh = open(paths["fps"], "a", buffering=1)
    alerts_fh = open(paths["alerts"], "a", buffering=1)
    log_fh = open(paths["log"], "a", buffering=1)
    t_loop_start = time.time()

    def log(msg):
        log_fh.write("%s shard=%d %s\n" % (datetime.now(timezone.utc).isoformat(), shard, msg))
        log_fh.flush()

    def save(force_top=False):
        state["elapsed_this_process"] = time.time() - t_loop_start
        st = dict(state)
        st["universe_batches"] = dict(state["universe_batches"])
        st["universe_automata"] = dict(state["universe_automata"])
        st["timestamp"] = datetime.now(timezone.utc).isoformat()
        atomic_json(paths["state"], st)
        if force_top or top:
            serial = []
            for rec in sorted(top.values(), key=lambda r: (not r.get("candidate_alert", False),
                                                           r.get("combined_score", 9.0)))[:160]:
                serial.append(rec)
            atomic_json(paths["top"], {"shard": shard, "top_candidates": serial})

    def record(cfg, table, rows, feat, h, known, do_ball=True):
        sig = tuple((r["n"], r["order"], r["classes"], r["status"]) for r in rows)
        sig_prefix = tuple((r["n"], r["order"], r["classes"]) for r in rows)
        is_known = (sig_prefix in known_fps) or known
        k1_v2 = table_k1_v2(table[0], table[1], cfg["A"])
        feat = dict(feat)
        feat["k1_v2"] = k1_v2
        feat["axis3_states"] = k1_v2
        feat["axis1_comp_rate"] = feat.get("comp_rate")
        feat["axis2_alpha_class"] = feat.get("alpha_class")
        rec = {"hash": h, "universe": cfg["name"], "S": cfg["S"], "A": cfg["A"],
               "rows": rows, "features": feat, "known_atlas_fingerprint": is_known,
               "found_at": datetime.now(timezone.utc).isoformat(), "shard": shard,
               "four_axis_estimate": {
                   "axis1_comp_rate": feat.get("comp_rate"),
                   "axis2_alpha_class": feat.get("alpha_class"),
                   "axis3_states": k1_v2,
                   "axis4_ball_generator_rank": None,
                   "axis4_note": "exact GAP mingens computed at seed ingestion; ball/level rank recorded there",
               }}
        need_ball = (not feat.get("finite") and feat.get("class_rate") is not None
                     and (feat["class_rate"] <= 1.0 or feat.get("decaying")
                          or (feat.get("alpha_g") is not None and feat["alpha_g"] <= 0.75)
                          or (feat.get("alpha_class") is not None and feat["alpha_class"] <= 0.6)))
        if do_ball and need_ball and time.time() < deadline_epoch - 1:
            try:
                ball = ball_census_np(table[0], table[1], cfg["A"], cfg["ball_m"],
                                      cfg["ball_R"], cfg["ball_cap"])
                rec["ball"] = ball
                state["ball_censuses"] += 1
                if ball.get("status") == "OK":
                    margin = ball.get("margin"); ht = ball.get("h_type")
                    if state["best_margin"] is None or margin < state["best_margin"]["margin"]:
                        state["best_margin"] = {"margin": margin, "h_type": ht, "hash": h,
                                                "universe": cfg["name"]}
                    if state["best_h_type"] is None or ht < state["best_h_type"]["h_type"]:
                        state["best_h_type"] = {"h_type": ht, "margin": margin, "hash": h,
                                                "universe": cfg["name"]}
                    stage1_growth = (ball.get("beta", 0.0) > 0.6 and
                                     (ball.get("ball_last_ratio") or 0.0) > 1.5)
                    ball_alert = (ht <= 0.35 and margin <= 0.05 and stage1_growth
                                  and not feat.get("finite"))
                    cp_flag = bool(feat.get("class_poor_flag"))
                    class_poor_alert = (cp_flag and stage1_growth and not feat.get("finite"))
                    alert = ball_alert or class_poor_alert
                    rec["stage1_growth_flag"] = stage1_growth
                    rec["class_poor_flag"] = cp_flag
                    rec["ball_type_poor_alert"] = ball_alert
                    rec["class_poor_alert"] = class_poor_alert
                    rec["candidate_alert"] = alert
                    rec["alert_kind"] = ("both" if (ball_alert and class_poor_alert)
                                         else "ball_type_poor" if ball_alert
                                         else "class_poor" if class_poor_alert else None)
                    ac = feat.get("alpha_class")
                    if ac is not None and (state["best_alpha_class"] is None or
                                           ac < state["best_alpha_class"]["alpha_class"]):
                        state["best_alpha_class"] = {
                            "alpha_class": ac, "hash": h, "universe": cfg["name"],
                            "comp_rate": feat.get("comp_rate"), "k1_v2": k1_v2}
                    if class_poor_alert:
                        state["class_poor_alerts"] = state.get("class_poor_alerts", 0) + 1
                    if alert:
                        if is_known:
                            state["known_alerts"] = state.get("known_alerts", 0) + 1
                        else:
                            state["novel_alerts"] = state.get("novel_alerts", 0) + 1
                        state["alerts"] += 1
                        alerts_fh.write(json.dumps({
                            "hash": h, "universe": cfg["name"], "S": cfg["S"], "A": cfg["A"],
                            "features": feat, "ball": ball, "rows": rows, "known": is_known,
                            "found_at": rec["found_at"], "shard": shard,
                            "alert_kind": rec["alert_kind"],
                            "four_axis_estimate": rec["four_axis_estimate"],
                            "table": {"trans": table[0], "out": table[1]},
                        }, default=str) + "\n")
            except Exception as exc:
                rec["ball_error"] = str(exc)
        # append promising output (without full table except top file)
        if rec.get("ball") is not None or (feat.get("class_rate") is not None and feat["class_rate"] <= 0.8) \
                or (feat.get("alpha_trend") is not None and feat["alpha_trend"] <= -0.2):
            out_rec = dict(rec)
            fps_fh.write(json.dumps(out_rec, default=str) + "\n")
        score = feat.get("promising_score", 9.0)
        if feat.get("comp_rate") is not None:
            score += 0.15 * max(0.0, feat["comp_rate"])
        if k1_v2 is not None:
            score += 0.02 * k1_v2
        if rec.get("ball", {}).get("status") == "OK":
            b = rec["ball"]
            score = (score + 2.0 * max(0.0, b.get("margin", 1.0)) +
                     1.0 * b.get("h_type", 1.0) -
                     (2.5 if rec.get("candidate_alert") else 0.0) -
                     (1.0 if rec.get("class_poor_alert") else 0.0))
        full = dict(rec)
        full["four_axis_score"] = score
        full["combined_score"] = score
        full["table"] = {"trans": table[0], "out": table[1]}
        if h not in top or score < top[h].get("combined_score", 9.0):
            top[h] = full
        if len(top) > 260:
            order = sorted(top.values(), key=lambda r: (not r.get("candidate_alert", False),
                                                       r.get("combined_score", 9.0)))
            top.clear()
            for r in order[:180]:
                top[r["hash"]] = r
        state["promising_records"] += 1

    iteration = int(state.get("next_iter", 0))
    log("WORKER START shard=%d next_iter=%d deadline=%s" % (shard, iteration, deadline_epoch))
    try:
        while time.time() < deadline_epoch:
            t_iter = time.time()
            it_seed = int(hashlib.sha256(("%d:%d:%d" % (base_seed, shard, iteration)).encode()).hexdigest()[:16], 16)
            rng = np.random.default_rng(it_seed)
            cfg = configs[int(rng.choice(len(configs), p=weights))]
            S, A = cfg["S"], cfg["A"]
            perms = perms_cache[A]
            batch_size = int(cfg["batch"])
            tables = []
            if cfg.get("mutate") and mutation_pool:
                matched = [x for x in mutation_pool if x[1]["S"] == S and x[1]["A"] == A]
                if not matched:
                    matched = mutation_pool
                for _ in range(batch_size):
                    name, seedrec = matched[int(rng.integers(0, len(matched)))]
                    if seedrec["S"] == S and seedrec["A"] == A:
                        tables.append(mutate((seedrec["trans"], seedrec["out"]), S, A, rng))
                    else:
                        # re-encode mismatched seed is not valid; skip
                        continue
            else:
                TOTAL = (math.factorial(A) * (S ** A)) ** S
                idxs = rng.integers(0, TOTAL, size=batch_size, dtype=np.int64)
                for idx in idxs:
                    tables.append(decode_universe(int(idx), S, A, perms))
            if not tables:
                iteration += 1
                state["next_iter"] = iteration
                save()
                continue
            hashes = [table_hash(t[0], t[1]) for t in tables]
            screen_n = min(cfg["screen"], cfg["horizon"])
            per_auto = [[] for _ in tables]
            order_cap = min(200000, automata_c.max_order_for(A ** screen_n, threads=1,
                                                             total_budget=1 << 26, order_cap=200000))
            class_cap = 200000
            for n in range(1, screen_n + 1):
                res = automata_c.evaluate_level_batch(A, S, tables, n, order_cap, class_cap, threads=1)
                for j, (order, classes, status) in enumerate(res):
                    per_auto[j].append({"n": n, "order": order, "classes": classes, "status": status})
            pre_feats = [features(per_auto[j]) for j in range(len(tables))]
            flagged = []
            for j, f in enumerate(pre_feats):
                if f.get("n_ok", 0) < 2 or f.get("finite"):
                    continue
                cr = f.get("class_rate")
                if cr is not None and (cr <= 0.9 or f.get("decaying")
                                       or (f.get("alpha_g") is not None and f["alpha_g"] <= 0.75)
                                       or (f.get("alpha_class") is not None and f["alpha_class"] <= 0.5)):
                    flagged.append((cr, j))
            flagged.sort(key=lambda x: x[0])
            flagged = [j for _, j in flagged[:int(cfg.get("extra_cap", 40))]]
            extra_levels = list(range(screen_n + 1, cfg["horizon"] + 1))
            if flagged and extra_levels and time.time() < deadline_epoch:
                for n in extra_levels:
                    if time.time() >= deadline_epoch:
                        break
                    sub = [tables[j] for j in flagged]
                    res = automata_c.evaluate_level_batch(A, S, sub, n, order_cap, class_cap, threads=1)
                    for j, (order, classes, status) in zip(flagged, res):
                        per_auto[j].append({"n": n, "order": order, "classes": classes, "status": status})
            cands = []
            for j in range(len(tables)):
                rows = sorted(per_auto[j], key=lambda r: r["n"])
                feat = features(rows)
                if feat.get("finite") or feat.get("n_ok", 0) < 2:
                    continue
                cr = feat.get("class_rate"); ag = feat.get("alpha_g")
                at = feat.get("alpha_trend")
                promising = ((cr is not None and cr <= 0.9) or feat.get("decaying")
                             or (at is not None and at <= -0.2)
                             or (ag is not None and ag <= 0.75)
                             or (feat.get("alpha_class") is not None and feat["alpha_class"] <= 0.5)
                             or feat.get("label") == "candidate")
                if not promising:
                    continue
                h = hashes[j]
                if h in seen_hashes:
                    continue
                seen_hashes.add(h)
                cands.append((feat.get("promising_score", 9.0), j, feat, rows, h))
            cands.sort(key=lambda x: x[0])
            for ci, (score, j, feat, rows, h) in enumerate(cands[:6]):
                record(cfg, tables[j], rows, feat, h, False, do_ball=(ci < 2))
            state["batches"] += 1
            state["automata_screened"] += len(tables)
            state["universe_batches"][cfg["name"]] += 1
            state["universe_automata"][cfg["name"]] += len(tables)
            iteration += 1
            state["next_iter"] = iteration
            state["elapsed_this_process"] = time.time() - t_loop_start
            state["last_iter_sec"] = time.time() - t_iter
            save(force_top=(iteration % 3 == 0 or state["alerts"] > 0))
            if iteration % 5 == 1:
                log("iter=%d cfg=%s batch=%d screened=%d promising=%d alerts=%d(cp=%d) ball=%d best_margin=%s best_h=%s best_alpha_class=%s iter_sec=%.2f" % (
                    iteration, cfg["name"], len(tables), state["automata_screened"],
                    state["promising_records"], state["alerts"], state.get("class_poor_alerts", 0),
                    state["ball_censuses"],
                    None if state["best_margin"] is None else round(state["best_margin"]["margin"], 4),
                    None if state["best_h_type"] is None else round(state["best_h_type"]["h_type"], 4),
                    None if state.get("best_alpha_class") is None else round(state["best_alpha_class"]["alpha_class"], 4),
                    state["last_iter_sec"]))
        # final state update elapsed_total accumulates prior + current loop wall
        # (we avoid double counting by tracking a separate field in save)
    finally:
        state["elapsed_total"] = state.get("elapsed_total", 0.0)
        st = dict(state)
        st["elapsed_this_process"] = time.time() - t_loop_start
        st["timestamp"] = datetime.now(timezone.utc).isoformat()
        st["universe_batches"] = dict(state["universe_batches"])
        st["universe_automata"] = dict(state["universe_automata"])
        atomic_json(paths["state"], st)
        serial = [r for r in sorted(top.values(), key=lambda r: (not r.get("candidate_alert", False),
                                                                 r.get("combined_score", 9.0)))[:160]]
        atomic_json(paths["top"], {"shard": shard, "top_candidates": serial})
        fps_fh.close(); alerts_fh.close()
        log("WORKER STOP iter=%d batches=%d screened=%d promising=%d alerts=%d ball=%d" % (
            state.get("next_iter", 0), state["batches"], state["automata_screened"],
            state["promising_records"], state["alerts"], state["ball_censuses"]))
        log_fh.close()


# --------------------------------- parent -----------------------------------

def parent_merge(prev_offsets=None):
    """Merge shard outputs into global files and progress state."""
    offsets = prev_offsets or {}
    totals = {"batches": 0, "automata_screened": 0, "promising_records": 0,
              "ball_censuses": 0, "alerts": 0, "novel_alerts": 0, "known_alerts": 0,
              "elapsed_total": 0.0, "next_iter": 0}
    shards = {}
    top_all = {}
    for i in range(NUM_SHARDS):
        paths = shard_paths(i)
        st = {}
        if os.path.exists(paths["state"]):
            try:
                st = json.load(open(paths["state"]))
            except Exception:
                st = {}
        shards[i] = st
        for k in ("batches", "automata_screened", "promising_records", "ball_censuses", "alerts", "novel_alerts", "known_alerts"):
            totals[k] += int(st.get(k, 0) or 0)
        totals["elapsed_total"] += float(st.get("elapsed_this_process", 0.0) or 0.0)
        totals["next_iter"] += int(st.get("next_iter", 0) or 0)
        if os.path.exists(paths["top"]):
            try:
                td = json.load(open(paths["top"]))
                for rec in td.get("top_candidates", []):
                    top_all[rec["hash"]] = rec
            except Exception:
                pass
        # merge alerts incrementally
        if os.path.exists(paths["alerts"]):
            off = offsets.get(i, 0)
            try:
                with open(paths["alerts"], "rb") as fh:
                    fh.seek(off)
                    data = fh.read()
                    new_off = fh.tell()
                if data:
                    with open(GLOBAL_ALERTS, "ab") as gout:
                        gout.write(data)
                offsets[i] = new_off
            except Exception:
                pass
    ordered = sorted(top_all.values(),
                     key=lambda r: (not r.get("candidate_alert", False),
                                    r.get("combined_score", r.get("features", {}).get("promising_score", 9.0))))
    serial = [{k: v for k, v in r.items() if k != "table"} for r in ordered[:200]]
    state = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "totals": totals,
        "shards": {str(i): {
            "next_iter": s.get("next_iter", 0), "batches": s.get("batches", 0),
            "automata_screened": s.get("automata_screened", 0),
            "promising_records": s.get("promising_records", 0),
            "ball_censuses": s.get("ball_censuses", 0), "alerts": s.get("alerts", 0),
            "novel_alerts": s.get("novel_alerts", 0), "known_alerts": s.get("known_alerts", 0),
            "best_margin": s.get("best_margin"), "best_h_type": s.get("best_h_type"),
            "best_alpha_class": s.get("best_alpha_class"),
            "class_poor_alerts": s.get("class_poor_alerts", 0),
            "elapsed_this_process": s.get("elapsed_this_process"),
            "timestamp": s.get("timestamp"),
        } for i, s in shards.items()},
        "top_candidates_count": len(top_all),
        "best_margin": min((s.get("best_margin") for s in shards.values()
                            if s.get("best_margin")), default=None, key=lambda x: x["margin"]) if any(s.get("best_margin") for s in shards.values()) else None,
        "best_h_type": min((s.get("best_h_type") for s in shards.values()
                            if s.get("best_h_type")), default=None, key=lambda x: x["h_type"]) if any(s.get("best_h_type") for s in shards.values()) else None,
        "best_alpha_class": min((s.get("best_alpha_class") for s in shards.values()
                                 if s.get("best_alpha_class")), default=None,
                                key=lambda x: x["alpha_class"]) if any(s.get("best_alpha_class") for s in shards.values()) else None,
    }
    atomic_json(GLOBAL_STATE, state)
    atomic_json(GLOBAL_TOP, {"generated_at": state["generated_at"], "top_candidates": serial})
    return state, top_all, offsets


def build_seed_batch(top_all):
    # Build a raw candidate batch (up to 48) so post_run_filter.py can drop
    # atlas duplicates / profile collisions and still leave up to 20 novel seeds.
    RAW_LIMIT = 48
    PER_UNIVERSE = 6
    ordered = sorted(top_all.values(),
                     key=lambda r: (bool(r.get("known_atlas_fingerprint", False)),
                                    not r.get("candidate_alert", False),
                                    r.get("combined_score", r.get("features", {}).get("promising_score", 9.0))))
    chosen = []
    per_universe = defaultdict(int)
    known_added = 0
    # novel alerts first, then diverse novel top; cap known fingerprints to 4
    for rec in ordered:
        if len(chosen) >= RAW_LIMIT:
            break
        is_known = bool(rec.get("known_atlas_fingerprint", False))
        if is_known and known_added >= 4:
            continue
        if rec.get("candidate_alert") or per_universe[rec["universe"]] < PER_UNIVERSE:
            chosen.append(rec)
            per_universe[rec["universe"]] += 1
            if is_known:
                known_added += 1
    if len(chosen) < RAW_LIMIT:
        for rec in ordered:
            if len(chosen) >= RAW_LIMIT:
                break
            if rec not in chosen and not rec.get("known_atlas_fingerprint", False):
                chosen.append(rec)
    seeds = []
    for i, rec in enumerate(chosen, 1):
        tbl = rec.get("table")
        if not tbl:
            continue
        S, A = rec["S"], rec["A"]
        trans1 = [[int(x) + 1 for x in row] for row in tbl["trans"]]
        outs = images_to_cycle_strings(tbl["out"], A)
        name = "longrun_%02d_%s" % (i, rec["hash"][:8])
        seed = {
            "seed_id": "LONGRUN_%02d" % i,
            "name": name,
            "family": "long_run_%s" % rec["universe"],
            "kind": "mealy",
            "degree": A, "states": S, "alphabet": A,
            "transitions": trans1, "outputs": outs,
            "horizon": max(int(r["n"]) for r in rec["rows"]),
            "class_cap": 100000, "chain_order_cap": 5000,
            "notes": ("discovered by 4h sharded long_candidate_run; universe=%s; shard=%s; "
                      "screen_features=%s; known_atlas_fingerprint=%s" % (
                          rec["universe"], rec.get("shard"), json.dumps(rec.get("features"), default=str),
                          rec.get("known_atlas_fingerprint"))),
        }
        if rec.get("ball") and rec["ball"].get("status") == "OK":
            seed["provided_ball_census"] = rec["ball"]
            seed["provided_certificates"] = {"ball_census_from_long_run": True}
        seeds.append(seed)
    batch = {
        "description": "Four-axis v3 RAW candidate-aimed seeds discovered by sharded long_candidate_run completed %s; screening: class_rate/alpha/trend + alpha_class=class_rate/order_rate + comp_rate (Omega composition length, A<=4 solvable levels) + minimal reduced state count k1_v2; optional numpy ball census beta/gamma_max/margin/h_type; raw top %d candidates (ball/class-poor alerts first, diversity across universes) to be filtered by post_run_filter.py before ingestion. Axis4 ball generator rank d(G_n) is computed exactly by GAP at ingestion." % (
            datetime.now(timezone.utc).isoformat(), len(seeds)),
        "seeds": seeds,
    }
    path = RAW_BATCH
    with open(path, "w") as fh:
        json.dump(batch, fh, indent=1, default=str)
    return path, seeds


def parent_main(seconds, threads, base_seed, ingest_at_end, resume, fresh):
    if fresh and os.path.isdir(OUTDIR):
        for fn in os.listdir(OUTDIR):
            p = os.path.join(OUTDIR, fn)
            if os.path.isfile(p):
                os.remove(p)
    existing = os.path.exists(RUN_STATE)
    if existing and not fresh:
        try:
            rs = json.load(open(RUN_STATE))
        except Exception:
            rs = {}
    else:
        rs = {}
    cumulative_before = float(rs.get("cumulative_elapsed", 0.0)) if existing and not fresh else 0.0
    remaining = max(1.0, float(seconds) - cumulative_before)
    target = float(seconds)
    reserve = 240.0 if ingest_at_end else 15.0
    search_remaining = max(1.0, remaining - reserve)
    deadline = time.time() + search_remaining
    nshards = min(NUM_SHARDS, max(1, threads))
    run_id = rs.get("run_id") if (existing and not fresh and rs.get("run_id")) else datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    rs.update({"run_id": run_id, "seconds_target": target, "threads": threads,
               "base_seed": base_seed, "started_at": rs.get("started_at") or datetime.now(timezone.utc).isoformat(),
               "deadline": deadline, "cumulative_elapsed": cumulative_before,
               "nshards": nshards})
    atomic_json(RUN_STATE, rs)
    offsets = {}
    procs = []
    for i in range(nshards):
        cmd = [sys.executable, "-u", os.path.abspath(__file__), "--worker", "--shard", str(i),
               "--deadline", str(deadline), "--base-seed", str(base_seed)]
        if fresh:
            cmd.append("--fresh")
        env = dict(os.environ)
        for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                  "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
            env[k] = "1"
        logp = os.path.join(OUTDIR, "parent_worker_%d.log" % i)
        fh = open(logp, "a")
        p = subprocess.Popen(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT, env=env)
        procs.append((i, p, fh))
    print("long_run parent: run_id=%s shards=%d remaining=%.0fs deadline=%s ingest_at_end=%s" % (
        run_id, nshards, remaining, datetime.fromtimestamp(deadline, timezone.utc).isoformat(), ingest_at_end), flush=True)
    last_poll = 0.0
    parent_start = time.time()
    while True:
        alive = [p for _, p, _ in procs if p.poll() is None]
        now = time.time()
        if now - last_poll >= 8.0 or not alive:
            state, top_all, offsets = parent_merge(offsets)
            state["run_id"] = run_id
            state["cumulative_elapsed"] = cumulative_before + (now - parent_start)
            state["remaining"] = max(0.0, deadline - now)
            state["seconds_target"] = target
            atomic_json(GLOBAL_STATE, state)
            rs["cumulative_elapsed"] = state["cumulative_elapsed"]
            rs["deadline"] = deadline
            atomic_json(RUN_STATE, rs)
            t = state["totals"]
            line = "%s PARENT elapsed_total=%.1fs remaining=%.0fs shards_alive=%d batches=%d screened=%d promising=%d alerts=%d ball=%d best_margin=%s best_h=%s best_alpha_class=%s" % (
                datetime.now(timezone.utc).isoformat(), state["cumulative_elapsed"], state["remaining"],
                len(alive), t["batches"], t["automata_screened"], t["promising_records"],
                t["alerts"], t["ball_censuses"],
                None if state.get("best_margin") is None else round(state["best_margin"]["margin"], 4),
                None if state.get("best_h_type") is None else round(state["best_h_type"]["h_type"], 4),
                None if state.get("best_alpha_class") is None else round(state["best_alpha_class"]["alpha_class"], 4))
            print(line, flush=True)
            with open(PROGRESS_LOG, "a") as pf:
                pf.write(line + "\n")
            last_poll = now
        if not alive:
            break
        time.sleep(2.0)
    for i, p, fh in procs:
        try:
            p.wait(timeout=10)
        except Exception:
            p.terminate()
        fh.close()
    state, top_all, offsets = parent_merge(offsets)
    state["run_id"] = run_id
    state["cumulative_elapsed"] = cumulative_before + (time.time() - parent_start)
    state["finished_at"] = datetime.now(timezone.utc).isoformat()
    atomic_json(GLOBAL_STATE, state)
    rs["cumulative_elapsed"] = state["cumulative_elapsed"]
    rs["finished"] = True
    atomic_json(RUN_STATE, rs)
    # merge per-shard fingerprints into global? optional; keep shard files; write summary
    raw_path, raw_seeds = build_seed_batch(top_all)
    filter_rc = None
    if raw_seeds:
        fcmd = [sys.executable, "scripts/post_run_filter.py", raw_path,
                "--out", BATCH, "--max-seeds", "20"]
        print("POST_RUN_FILTER_START " + " ".join(fcmd), flush=True)
        with open(os.path.join(OUTDIR, "ingest.log"), "a") as logfh:
            logfh.write("$ " + " ".join(fcmd) + "\n"); logfh.flush()
            fr = subprocess.run(fcmd, cwd=ROOT, capture_output=True, text=True)
            logfh.write(fr.stdout + "\n" + fr.stderr + "\n"); logfh.flush()
        filter_rc = fr.returncode
        print("POST_RUN_FILTER exit=%d out=%s" % (filter_rc, (fr.stdout or fr.stderr).strip()[:300]), flush=True)
    if not os.path.exists(BATCH) and raw_seeds:
        # fallback only if filter subprocess failed to produce output
        with open(raw_path) as fh:
            raw_obj = json.load(fh)
        raw_obj["description"] = "FILTER_FALLBACK: " + raw_obj.get("description", "")
        with open(BATCH, "w") as fh:
            json.dump(raw_obj, fh, indent=1, default=str)
    try:
        filtered = json.load(open(BATCH)).get("seeds", []) if os.path.exists(BATCH) else []
    except Exception:
        filtered = []
    msg = "PARENT FINALIZED raw_seeds=%d filtered_seeds=%d filter_exit=%s batch=%s alerts=%d top=%d elapsed=%.1fs" % (
        len(raw_seeds), len(filtered), filter_rc, BATCH, state["totals"]["alerts"],
        len(top_all), state["cumulative_elapsed"])
    print(msg, flush=True)
    with open(PROGRESS_LOG, "a") as pf:
        pf.write("%s %s\n" % (datetime.now(timezone.utc).isoformat(), msg))
    if ingest_at_end and filtered:
        print("INGEST_START", flush=True)
        with open(os.path.join(OUTDIR, "ingest.log"), "a") as logfh:
            for cmd in ([sys.executable, "scripts/seed_ingest.py", BATCH],
                        [sys.executable, "scripts/candidate_study.py"],
                        [sys.executable, "scripts/writeback_seeds.py"],
                        [sys.executable, "scripts/report_seeds.py"]):
                logfh.write("$ " + " ".join(cmd) + "\n")
                logfh.flush()
                r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
                logfh.write(r.stdout + "\n" + r.stderr + "\n")
                logfh.flush()
                print("INGEST_CMD %s exit=%d" % (" ".join(cmd), r.returncode), flush=True)
    print("long_run parent done", flush=True)


def main():
    args = sys.argv[1:]
    if "--worker" in args:
        shard = int(args[args.index("--shard") + 1])
        deadline = float(args[args.index("--deadline") + 1])
        base_seed = int(args[args.index("--base-seed") + 1]) if "--base-seed" in args else 20261215
        fresh = "--fresh" in args
        worker_main(shard, deadline, base_seed, fresh)
        return
    ingest_at_end = "--ingest-at-end" in args
    fresh = "--fresh" in args
    resume = "--resume" in args
    args = [a for a in args if not a.startswith("--")]
    seconds = int(args[0]) if len(args) > 0 else 14400
    threads = int(args[1]) if len(args) > 1 else 8
    seed = int(args[2]) if len(args) > 2 else 20261215
    # auto-resume if run state exists and neither flag given
    if not fresh and not resume and os.path.exists(RUN_STATE):
        try:
            st = json.load(open(RUN_STATE))
            resume = not st.get("finished", False)
        except Exception:
            resume = False
    parent_main(seconds, threads, seed, ingest_at_end, resume, fresh)


if __name__ == "__main__":
    main()
