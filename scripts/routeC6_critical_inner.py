#!/usr/bin/env python3
"""Route C6: critical-depth ball growth vs inner class-size defect M_N.

Exact full-radius computations on small finite-state branch quotients:
basilica levels 3,4; grig012 levels 3,4; gs3 levels 2,3.
For each group and radius R:
  ball_size, L_R=B_R cap N (N=G'), d_N, c_N, F_N=d_N/c_N,
  avg M = |L|/d_N, max M = max N-class intersection with L.
At the critical depth R_crit = d^level it records whether the C5-2
exponential level-ball hypothesis holds and how large M_N becomes.

Writes only output/routeC6_critical_inner.json.
"""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC6_critical_inner.json")


def orbit_ids(elements, all_set, action_gens, cap=6000):
    """Return dict element -> orbit id under conjugation by action_gens."""
    gen_pairs = [(g, C.inv(g)) for g in action_gens]
    ids = {}
    oid = 0
    for x0 in elements:
        if x0 in ids:
            continue
        orb = {x0}
        ids[x0] = oid
        q = [x0]
        while q:
            x = q.pop()
            for g, gi in gen_pairs:
                y = C.compose(C.compose(g, x), gi)
                if y in all_set and y not in orb:
                    orb.add(y)
                    ids[y] = oid
                    q.append(y)
        oid += 1
    return ids, oid


def analyze(name, lev, cap=6000):
    t0 = time.time()
    auto = C.build_named_automaton(name)
    d = auto.A
    gens = auto.level_gens(lev, unique=True)
    G, ok = C.group_closure(gens, cap=cap)
    if not ok:
        return None
    N_list, N_gens, N_set, N_ok = C.derived_subgroup(G, gens, cap=cap)
    N_abelian = all(C.compose(x, y) == C.compose(y, x)
                    for x in N_gens for y in N_gens) if N_gens else True
    # N-class ids (conjugation by N) and Q-class ids (conjugation by Q)
    n_ids, n_classes = orbit_ids(N_list, N_set, N_gens if not N_abelian
                                 else [C.identity(len(gens[0]))],
                                 cap=cap)
    q_ids, q_classes = orbit_ids(N_list, N_set, gens, cap=cap)
    # Full balls by radius
    dist, complete = C.ball_distances(gens, 40, cap=cap)
    diam = max(dist.values())
    # group by radius for N
    N_by_R = {}
    for x in N_list:
        if x in dist:
            N_by_R.setdefault(dist[x], []).append(x)
    rows = []
    cumulative = []
    for R in range(diam + 1):
        if R in N_by_R:
            cumulative.extend(N_by_R[R])
        if not cumulative:
            continue
        counts = {}
        for x in cumulative:
            cid = n_ids[x]
            counts[cid] = counts.get(cid, 0) + 1
        qcounts = {}
        for x in cumulative:
            qid = q_ids[x]
            qcounts[qid] = qcounts.get(qid, 0) + 1
        dN = len(counts)
        cN = len(qcounts)
        Mmax = max(counts.values())
        avgM = len(cumulative) / dN
        rows.append({
            "R": R,
            "ball_size": sum(1 for x, dd in dist.items() if dd <= R),
            "layer_mass": len(cumulative),
            "d_N": dN,
            "c_N": cN,
            "F_N": dN / cN if cN else None,
            "avg_M": avgM,
            "max_M": Mmax,
        })
    Rcrit = d ** lev
    ball_crit = sum(1 for x, dd in dist.items() if dd <= Rcrit)
    row_crit = None
    for r in rows:
        if r["R"] == Rcrit:
            row_crit = r
            break
    # if Rcrit exceeds diameter, use last row and note saturation
    if row_crit is None:
        row_crit = rows[-1]
    # full N class-size stats
    full_counts = {}
    for x in N_list:
        cid = n_ids[x]
        full_counts[cid] = full_counts.get(cid, 0) + 1
    max_full_class = max(full_counts.values())
    return {
        "name": name, "level": lev, "alphabet": d,
        "group_order": len(G),
        "diameter_or_ball_radius": diam,
        "ball_complete": complete and len(dist) < cap,
        "derived_order": len(N_list),
        "derived_abelian": bool(N_abelian),
        "derived_classes": n_classes,
        "derived_quotient_orbits": q_classes,
        "max_derived_class_full": max_full_class,
        "log2_max_derived_class": math.log2(max_full_class),
        "critical_radius": Rcrit,
        "critical_ball_size": ball_crit,
        "critical_log_ball_over_R": math.log(ball_crit) / Rcrit if Rcrit else None,
        "critical_row": row_crit,
        "critical_Mmax_over_R": (row_crit["max_M"] / Rcrit),
        "critical_log_Mmax_over_R": (
            math.log(row_crit["max_M"]) / Rcrit if row_crit["max_M"] > 0 else 0),
        "rows": rows,
        "rows_compact": [
            [r["R"], r["ball_size"], r["layer_mass"], r["d_N"], r["c_N"],
             round(r["F_N"], 2), round(r["avg_M"], 2), r["max_M"]]
            for r in rows
        ],
        "seconds": round(time.time() - t0, 2),
    }


def main():
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC6_critical_inner",
    }
    out = []
    for name, lev in [("basilica", 3), ("basilica", 4),
                      ("grig012", 3), ("grig012", 4),
                      ("gs3", 2), ("gs3", 3)]:
        rec = analyze(name, lev)
        if rec:
            out.append(rec)
    result["groups"] = out
    summary = []
    for r in out:
        summary.append({
            "name": r["name"], "level": r["level"],
            "group_order": r["group_order"],
            "derived_order": r["derived_order"],
            "derived_abelian": r["derived_abelian"],
            "max_derived_class_full": r["max_derived_class_full"],
            "critical_radius": r["critical_radius"],
            "critical_ball_size": r["critical_ball_size"],
            "critical_log_ball_over_R": r["critical_log_ball_over_R"],
            "critical_max_M": r["critical_row"]["max_M"],
            "critical_F_N": r["critical_row"]["F_N"],
            "critical_avg_M": r["critical_row"]["avg_M"],
        })
    result["critical_summary"] = summary
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
