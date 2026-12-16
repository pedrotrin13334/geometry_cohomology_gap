#!/usr/bin/env python3
"""Structured state-ladder pilot: larger raw Mealy state counts up to 1000.

Generates structured families from small parents and screens them after
Myhill-Nerode minimization:
  * copy_periodic: periodic copies/shifts of a parent state machine;
  * cyclic_machine: translation state graph on Z_N with periodic outputs;
  * core_tail: parent active core plus a structured tail/cycle;
  * block_lift: block substitution of parent states (near N states).

Every table is minimized (k1_v2), screened with the C core at low levels
(order cap 5000, class cap 50000), and ball-censused with deduplicated
generator permutations (capped) to get beta/margin/h_type.  Results are
saved live after each chunk.

Desktop safety: 6 spawn workers, nice 19, last two cores reserved.

Usage: python3 scripts/state_ladder_search.py [--workers 6] [--seconds 240]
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
from post_run_filter import seed_to_table0, minimize_mealy

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
LADDER = [10, 30, 100, 300, 1000]
ORDER_CAP = 5000
CLASS_CAP = 50000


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


def load_parents():
    reps = lcr.load_atlas_reps()
    parents = []
    for nm in ["a2t_ef03468c01", "a3t_d50e0cd179", "a4b_3d21cab95a"]:
        if nm in reps:
            r = reps[nm]
            parents.append({"name": nm, "S": r["S"], "A": r["A"],
                            "trans": r["trans"], "out": r["out"]})
    p = os.path.join(DATA, "counterexample_seed_batch.json")
    if os.path.exists(p):
        for s in json.load(open(p)).get("seeds", []):
            if s["name"].endswith(("27537034", "3a3f5fbd")):
                tr, ou, A = seed_to_table0(s)
                parents.append({"name": s["name"], "S": len(tr), "A": A,
                                "trans": tr, "out": ou})
    seen = set(); out = []
    for p in parents:
        h = lcr.table_hash(p["trans"], p["out"])
        if h not in seen:
            seen.add(h); p["hash"] = h; out.append(p)
    return out


def table_valid(trans, out, S, A):
    if len(trans) != S or len(out) != S:
        return False
    for r in trans:
        if len(r) != A or any((not isinstance(x, int)) or x < 0 or x >= S for x in r):
            return False
    for r in out:
        if len(r) != A or sorted(r) != list(range(A)):
            return False
    return True


def structured_tables(parent, N, rng):
    """Return list of structured candidate tables approaching raw N states."""
    S0, A = parent["S"], parent["A"]
    trans, out = parent["trans"], parent["out"]
    perms = list(itertools.permutations(range(A)))
    ident = tuple(range(A))
    cands = []

    def add(family, t, o):
        S = len(t)
        if table_valid(t, o, S, A):
            cands.append({"family": family, "S": S, "A": A, "trans": t, "out": o})

    # 1) copy_periodic / block_lift: append periodic copies of parent states
    t = []; o = []
    for i in range(N):
        bi = i % S0
        o.append(list(out[bi]))
        # transitions rotate within state copies by block index
        block = i // S0
        row = []
        for x in range(A):
            tgt = trans[bi][x] + block * S0
            if tgt >= N:
                tgt %= N
            row.append(int(tgt))
        t.append(row)
    add("copy_periodic", t, o)
    # variant with shifted output permutation per block
    t2 = [r[:] for r in t]; o2 = []
    for i in range(N):
        bi = i % S0
        p = perms[(i + 1) % len(perms)] if i >= S0 else out[bi]
        o2.append(list(p))
    add("copy_periodic_twist", t2, o2)

    # 2) cyclic_machine: translation state graph on Z_N with periodic outputs
    for variant in range(2):
        if variant == 0:
            steps = [0, 1, 1][:A] if A >= 3 else [0, 1][:A]
            if len(steps) < A:
                steps = [x % max(1, A) for x in range(A)]
        else:
            steps = [x % A for x in range(A)]
        period = min(6, len(perms))
        o = [list(perms[i % period]) for i in range(N)]
        t = [[(i + steps[x]) % N for x in range(A)] for i in range(N)]
        add("cyclic_machine_%d" % variant, t, o)

    # 3) sparse_spinal: only first few states nontrivial root outputs
    o = [list(ident) for _ in range(N)]
    for i in range(min(S0, N)):
        o[i] = list(out[i % S0])
    t = []
    for i in range(N):
        if i < S0:
            row = [(trans[i][x] + 0) % N for x in range(A)]
        else:
            # chain/cycle sections
            row = [(i + (x % 2)) % N for x in range(A)]
        t.append(row)
    add("sparse_spinal", t, o)

    # 4) block_lift with twisted internal transitions
    b = max(1, N // S0)
    S = b * S0
    if S >= S0 and abs(S - N) <= N // 4 + S0:
        t = []; o = []
        for block in range(S0):
            for j in range(b):
                i = block * b + j
                o.append(list(perms[(j + block) % len(perms)]) if j > 0 else list(out[block]))
                row = []
                for x in range(A):
                    tb = trans[block][x]
                    tgt = tb * b + ((j + 1) % b)
                    row.append(int(tgt % S))
                t.append(row)
        add("block_lift", t, o)

    # 5) delay_chain: large minimal state count via delayed nontrivial outputs
    for variant in range(2):
        o = [list(ident) for _ in range(N)]
        if variant == 0:
            o[0] = list(perms[1]) if len(perms) > 1 else list(ident)
        else:
            for i in range(min(6, N)):
                o[i] = list(perms[i % len(perms)])
        t = []
        for i in range(N):
            row = []
            for x in range(A):
                step = 1 if x == 0 else 0
                row.append((i + step) % N)
            t.append(row)
        add("delay_chain_%d" % variant, t, o)

    # 6) affine_machine: affine maps of Z_N as transitions with periodic outputs
    for variant in range(2):
        o = [list(perms[i % min(6, len(perms))]) for i in range(N)]
        t = []
        for i in range(N):
            row = []
            for x in range(A):
                if variant == 0:
                    val = (i + x) % N
                else:
                    a = 1 if x == 0 else (N - 1 if N > 2 else 1)
                    val = (a * i + x) % N
                row.append(int(val))
            t.append(row)
        add("affine_machine_%d" % variant, t, o)

    # 7) block_twist: block lift with parent outputs preserved across block
    b = max(1, N // S0)
    S = b * S0
    if S >= S0 and abs(S - N) <= N // 4 + S0:
        t = []; o = []
        for block in range(S0):
            for j in range(b):
                o.append(list(out[block]))
                row = []
                for x in range(A):
                    tb = trans[block][x]
                    tgt = tb * b + ((j + block + 1) % b)
                    row.append(int(tgt % S))
                t.append(row)
        add("block_twist", t, o)

    # 8) active_core_chain: parent core plus sparse delayed-output tail
    t = []; o = []
    stride = max(1, N // 8)
    for i in range(N):
        if i < S0:
            t.append([int(trans[i][x] % N) for x in range(A)])
            o.append(list(out[i]))
        else:
            t.append([int((i - 1) % N if x == 0 else (i + x) % N) for x in range(A)])
            if i % stride == 0:
                o.append(list(out[i % S0]))
            else:
                o.append(list(ident))
    add("active_core_chain", t, o)

    return cands


def ball_census_large(trans, out, A, m, R, cap=4000, max_gens=16):
    S = len(trans)
    if A ** m > 256:
        return {"status": "POINT_BOUND", "ball_level": m, "ball_R": R}
    perms_np = lcr.level_perms_np(out, trans, m, S, A)
    n = A ** m
    seen = set()
    uniq = []
    for p in perms_np:
        b = bytes(memoryview(p).cast("B"))
        if b not in seen:
            seen.add(b)
            uniq.append(np.asarray(p, dtype=np.uint32))
    distinct = len(uniq)
    use = uniq[:max_gens]
    gens = []
    for p in use:
        inv = np.empty(n, dtype=np.uint32)
        inv[p] = np.arange(n, dtype=np.uint32)
        gens.append(p); gens.append(inv)
    ident = np.arange(n, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    hist = {}
    prev = 1
    last_ratio = None
    reached = 0
    capped = False
    for r in range(1, R + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    t = lcr.cycle_type_np(y)
                    hist[t] = hist.get(t, 0) + 1
                    if len(ball) >= cap:
                        capped = True; break
            if capped:
                break
        frontier = nxt
        last_ratio = len(ball) / prev if prev else None
        prev = len(ball)
        reached = r
        if capped or not nxt:
            break
    ball_n = len(ball)
    types = len(hist) + (1 if hist else 0)
    max_f = max(hist.values()) if hist else 1
    mean_f = sum(hist.values()) / len(hist) if hist else 1.0
    beta = math.log(ball_n) / R if ball_n > 1 else 0.0
    gmax = math.log(max_f) / R if max_f > 1 else 0.0
    gmean = math.log(mean_f) / R if mean_f > 1 else 0.0
    ht = math.log(types) / R if types > 1 else 0.0
    return {"status": "OK", "ball_level": m, "ball_R": R, "ball": ball_n,
            "types": types, "max_fiber": max_f, "mean_fiber": mean_f,
            "beta": beta, "gamma_max": gmax, "gamma_mean": gmean,
            "margin": beta - gmax, "h_type": ht,
            "ball_last_ratio": last_ratio, "ball_capped": capped,
            "ball_reached": reached, "generators_distinct": distinct,
            "generators_used": len(use)}


def flags_from(feat, ball):
    b = ball or {}
    s1 = ((not feat.get("finite")) and b.get("status") == "OK"
          and b.get("beta", 0) > 0.6 and (b.get("ball_last_ratio") or 0) > 1.5
          and not b.get("ball_capped"))
    s2 = b.get("h_type", 9) <= 0.35 and b.get("margin", 9) <= 0.05
    ac = feat.get("alpha_class")
    s3 = ((ac is not None and ac <= 0.4) or
          (feat.get("alpha_trend") is not None and feat["alpha_trend"] <= -0.2) or
          (feat.get("class_rate") is not None and feat["class_rate"] <= 0.8))
    prox = max(0.0, b.get("h_type", 9) - 0.35) + max(0.0, b.get("margin", 9) - 0.05)
    score = (0.0 if s1 else 2.0) + 1.5 * prox + 2.0 * max(0.0, b.get("margin", 9)) \
            + 3.0 * max(0.0, b.get("h_type", 9) - 0.25) - (1.5 if s2 else 0.0) - (0.7 if s3 else 0.0)
    return {"stage1_exponential_word_growth": bool(s1),
            "stage2_type_poor_ball": bool(s2),
            "stage3_class_budget": bool(s3),
            "stage2_proximity": prox, "ladder_score": score}


def eval_one(task):
    trans, out, S, A = task["trans"], task["out"], task["S"], task["A"]
    if not table_valid(trans, out, S, A):
        return {"hash": task["hash"], "error": "invalid_table"}
    t0 = time.time()
    red_t, red_o, mstats = minimize_mealy(trans, out, A)
    rec = dict(task)
    rec["minimization"] = mstats
    rec["reduced_states"] = mstats["reduced_states"]
    rec["k1_v2"] = mstats["nontrivial_states"]
    # low-level C screen
    max_deg_n = 1
    while A ** (max_deg_n + 1) <= 128 and max_deg_n < 5:
        max_deg_n += 1
    levels = list(range(1, max(3, min(4, max_deg_n)) + 1))
    levels = [n for n in levels if A ** n <= 128]
    rows = []
    for n in levels:
        res = automata_c.evaluate_level_batch(A, S, [(trans, out)], n,
                                              ORDER_CAP, CLASS_CAP, threads=1)
        order, classes, status = res[0]
        rows.append({"n": n, "order": order, "classes": classes, "status": status})
    feat = lcr.features(rows)
    feat = dict(feat)
    feat["k1_v2"] = mstats["nontrivial_states"]
    feat["raw_states"] = S
    # ball census at family-matched moderate level
    if A == 2:
        m, R, cap = 6, 8, 8000
    elif A == 3:
        m, R, cap = 3, 8, 8000
    else:
        m, R, cap = 2, 8, 8000
    try:
        ball = ball_census_large(trans, out, A, m, R, cap, max_gens=12)
    except Exception as exc:
        ball = {"status": "ERROR", "note": str(exc)}
    rec["rows"] = rows
    rec["features"] = feat
    rec["ball"] = ball
    rec["flags"] = flags_from(feat, ball) if ball.get("status") == "OK" else {
        "stage1_exponential_word_growth": False,
        "stage2_type_poor_ball": False,
        "stage3_class_budget": False,
        "stage2_proximity": 99.0, "ladder_score": 99.0}
    rec["eval_seconds"] = time.time() - t0
    return rec


def atomic_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(obj, fh, indent=1, default=str)
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--seconds", type=int, default=240)
    ap.add_argument("--tag", default="")
    ap.add_argument("--ladder", default="10,30,100,300,1000")
    args = ap.parse_args()
    ladder = [int(x) for x in args.ladder.split(",") if x.strip()]
    tag_suffix = ("_" + args.tag) if args.tag else ""
    t0 = time.time()
    parents = load_parents()
    print("state_ladder parents=%d: %s" % (len(parents), [p["name"] for p in parents]), flush=True)
    rng = np.random.default_rng(20261216)
    tasks = []
    seen = set()
    for p in parents:
        for N in ladder:
            for v in structured_tables(p, N, rng):
                h = lcr.table_hash(v["trans"], v["out"])
                if h in seen:
                    continue
                seen.add(h)
                tasks.append({
                    "hash": h, "parent": p["name"], "target_N": N,
                    "family": v["family"], "S": v["S"], "A": v["A"],
                    "trans": v["trans"], "out": v["out"],
                })
    print("state_ladder tasks=%d target ladder=%s tag=%s" % (len(tasks), ladder, args.tag), flush=True)
    # shuffle deterministic to avoid parent/N order bias across workers
    order = rng.permutation(len(tasks))
    tasks = [tasks[i] for i in order]
    live_path = os.path.join(DATA, "state_ladder%s_live.json" % tag_suffix)
    done_records = []
    chunks = [tasks[i::args.workers] for i in range(args.workers)]
    import multiprocessing as mp
    ctx = mp.get_context("spawn")
    deadline = t0 + args.seconds
    with ctx.Pool(args.workers, initializer=worker_init) as pool:
        for ci, res in enumerate(pool.imap_unordered(eval_one, tasks, chunksize=1)):
            done_records.append(res)
            if (ci + 1) % 10 == 0 or time.time() > deadline:
                ok = [r for r in done_records if "error" not in r]
                summary = {"updated_at": datetime.now(timezone.utc).isoformat(),
                           "completed": len(done_records), "tasks": len(tasks),
                           "n_stage1": sum(1 for r in ok if (r.get("flags") or {}).get("stage1_exponential_word_growth")),
                           "n_stage2": sum(1 for r in ok if (r.get("flags") or {}).get("stage2_type_poor_ball")),
                           "n_stage1_2": sum(1 for r in ok if (r.get("flags") or {}).get("stage1_exponential_word_growth")
                                               and (r.get("flags") or {}).get("stage2_type_poor_ball")),
                           "records": ok}
                atomic_json(live_path, summary)
                print("ladder progress %d/%d stage1=%d stage2=%d elapsed=%.1fs" % (
                    len(done_records), len(tasks), summary["n_stage1"], summary["n_stage2"],
                    time.time() - t0), flush=True)
            if time.time() > deadline + 30:
                break
    recs = [r for r in done_records if "error" not in r]
    recs.sort(key=lambda r: (
        not (r.get("flags") or {}).get("stage1_exponential_word_growth"),
        not (r.get("flags") or {}).get("stage2_type_poor_ball"),
        (r.get("flags") or {}).get("ladder_score", 99.0)))
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "parents": [p["name"] for p in parents],
        "ladder": ladder,
        "tasks_generated": len(tasks),
        "tasks_completed": len(recs),
        "elapsed_seconds": time.time() - t0,
        "n_stage1": sum(1 for r in recs if r["flags"]["stage1_exponential_word_growth"]),
        "n_stage2": sum(1 for r in recs if r["flags"]["stage2_type_poor_ball"]),
        "n_stage1_2": sum(1 for r in recs if r["flags"]["stage1_exponential_word_growth"]
                          and r["flags"]["stage2_type_poor_ball"]),
        "n_stage3": sum(1 for r in recs if r["flags"]["stage3_class_budget"]),
        "records": recs,
    }
    atomic_json(os.path.join(OUT, "state_ladder%s_results.json" % tag_suffix), summary)
    atomic_json(os.path.join(DATA, "state_ladder%s_results.json" % tag_suffix), summary)
    cols = ["hash", "parent", "target_N", "family", "S", "A", "reduced_states",
            "k1_v2", "trivial_classes", "finite", "comp_rate", "alpha_class", "alpha_trend",
            "class_rate", "order_rate", "stage1_exponential_word_growth",
            "stage2_type_poor_ball", "stage3_class_budget", "ladder_score",
            "ball_status", "beta", "gamma_max", "margin", "h_type", "ball_last_ratio",
            "ball_level", "ball_generators_distinct", "ball_generators_used"]
    with open(os.path.join(OUT, "state_ladder%s_results.csv" % tag_suffix), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in recs:
            f = r.get("features") or {}; b = r.get("ball") or {}; fl = r.get("flags") or {}
            m = r.get("minimization") or {}
            w.writerow({
                "hash": r["hash"], "parent": r["parent"], "target_N": r["target_N"],
                "family": r["family"], "S": r["S"], "A": r["A"],
                "reduced_states": r.get("reduced_states"), "k1_v2": r.get("k1_v2"),
                "trivial_classes": m.get("trivial_classes"),
                "finite": f.get("finite"), "comp_rate": f.get("comp_rate"),
                "alpha_class": f.get("alpha_class"), "alpha_trend": f.get("alpha_trend"),
                "class_rate": f.get("class_rate"), "order_rate": f.get("order_rate"),
                "stage1_exponential_word_growth": fl.get("stage1_exponential_word_growth"),
                "stage2_type_poor_ball": fl.get("stage2_type_poor_ball"),
                "stage3_class_budget": fl.get("stage3_class_budget"),
                "ladder_score": fl.get("ladder_score"),
                "ball_status": b.get("status"), "beta": b.get("beta"),
                "gamma_max": b.get("gamma_max"), "margin": b.get("margin"),
                "h_type": b.get("h_type"), "ball_last_ratio": b.get("ball_last_ratio"),
                "ball_level": b.get("ball_level"),
                "ball_generators_distinct": b.get("generators_distinct"),
                "ball_generators_used": b.get("generators_used"),
            })
    print("state_ladder: completed=%d/%d stage1=%d stage2=%d stage1&2=%d elapsed=%.1fs" % (
        len(recs), len(tasks), summary["n_stage1"], summary["n_stage2"],
        summary["n_stage1_2"], summary["elapsed_seconds"]), flush=True)
    # ladder summary by target_N/family
    byN = defaultdict(list)
    for r in recs:
        byN[r["target_N"]].append(r)
    for N in ladder:
        rs = byN.get(N, [])
        if not rs:
            continue
        print("N=%d n=%d reduced=[%d..%d] stage1=%d stage2=%d best_h=%s best_margin=%s" % (
            N, len(rs), min(r["reduced_states"] for r in rs),
            max(r["reduced_states"] for r in rs),
            sum(1 for r in rs if r["flags"]["stage1_exponential_word_growth"]),
            sum(1 for r in rs if r["flags"]["stage2_type_poor_ball"]),
            min((r["ball"].get("h_type") for r in rs if (r.get("ball") or {}).get("status") == "OK"), default=None),
            min((r["ball"].get("margin") for r in rs if (r.get("ball") or {}).get("status") == "OK"), default=None)))
    for r in recs[:12]:
        f = r["features"]; b = r.get("ball") or {}; fl = r["flags"]
        print("TOP", r["hash"][:10], r["parent"], r["family"], "S", r["S"], "A", r["A"],
              "red", r["reduced_states"], "k1", r["k1_v2"], "alpha", f.get("alpha_class"),
              "h", b.get("h_type"), "margin", b.get("margin"), "beta", b.get("beta"),
              "ratio", b.get("ball_last_ratio"), "s1", fl["stage1_exponential_word_growth"],
              "s2", fl["stage2_type_poor_ball"], "score", round(fl["ladder_score"], 3))


if __name__ == "__main__":
    main()
