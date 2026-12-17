#!/usr/bin/env python3
"""Route C7 inner class-size defect M_N audit.

Adds the exact critical-depth inner defect for the high-order finite-state
automaton a2t_e18bc378b8 level 2 (order 324, nonabelian derived N of
order 81), computes centers of the nonabelian branch derived layers, and
summarizes the C6 level-3 -> level-4 growth in M_N.

Writes only output/routeC7_inner_obstruction.json.
"""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC7_inner_obstruction.json")
C6_CRIT = os.path.join(ROOT, "output", "routeC6_critical_inner.json")


def class_ids(elements, all_set, gens):
    pairs = [(g, C.inv(g)) for g in gens]
    ids = {}
    cid = 0
    for x0 in elements:
        if x0 in ids:
            continue
        orb = {x0}
        ids[x0] = cid
        q = [x0]
        while q:
            x = q.pop()
            for g, gi in pairs:
                y = C.compose(C.compose(g, x), gi)
                if y in all_set and y not in orb:
                    orb.add(y)
                    ids[y] = cid
                    q.append(y)
        cid += 1
    return ids, cid


def a2t_level2_inner():
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    auto = C.MealyAutomaton.from_a2t_rep(d["representatives"]["a2t_e18bc378b8"])
    lev = 2
    gens = auto.level_gens(lev, unique=True)
    G, ok = C.group_closure(gens, cap=5000)
    N, Ng, Ns, Nok = C.derived_subgroup(G, gens, cap=5000)
    N_ab = all(C.compose(x, y) == C.compose(y, x)
               for x in Ng for y in Ng) if Ng else True
    nid, ncls = class_ids(N, Ns, Ng if not N_ab else [C.identity(len(gens[0]))])
    qid, qcls = class_ids(N, Ns, gens)
    dist, comp = C.ball_distances(gens, 20, cap=5000)
    rows = []
    for R in range(0, min(12, max(dist.values())) + 1):
        L = [x for x in N if dist.get(x, 10 ** 9) <= R]
        if not L:
            continue
        nc = {}
        qc = {}
        for x in L:
            nc[nid[x]] = nc.get(nid[x], 0) + 1
            qc[qid[x]] = qc.get(qid[x], 0) + 1
        dN = len(nc)
        cN = len(qc)
        rows.append({
            "R": R, "layer_mass": len(L), "d_N": dN, "c_N": cN,
            "F_N": dN / cN if cN else None,
            "avg_M": len(L) / dN,
            "max_M": max(nc.values()),
            "max_Q_fibre": max(qc.values()),
        })
    return {
        "automaton": "a2t_e18bc378b8", "level": lev,
        "alphabet": 3, "group_order": len(G),
        "derived_order": len(N), "derived_abelian": bool(N_ab),
        "derived_classes": ncls, "derived_quotient_orbits": qcls,
        "critical_radius": 3 ** lev,
        "critical_row": [r for r in rows if r["R"] == 3 ** lev],
        "rows": rows,
    }


def branch_centers():
    out = []
    for name, lev in [("basilica", 4), ("grig012", 4), ("gs3", 3)]:
        auto = C.build_named_automaton(name)
        gens = auto.level_gens(lev, unique=True)
        G, ok = C.group_closure(gens, cap=6000)
        N, Ng, Ns, Nok = C.derived_subgroup(G, gens, cap=6000)
        Z = [x for x in N
             if all(C.compose(x, g) == C.compose(g, x) for g in Ng)]
        out.append({
            "name": name, "level": lev, "derived_order": len(N),
            "center_order": len(Z),
            "log_center_over_log_N": (math.log(len(Z)) / math.log(len(N))
                                      if len(Z) > 1 else 0.0),
        })
    return out


def c6_growth_summary():
    if not os.path.exists(C6_CRIT):
        return None
    d = json.load(open(C6_CRIT))
    out = []
    for r in d.get("groups", []):
        out.append({
            "name": r["name"], "level": r["level"],
            "derived_order": r["derived_order"],
            "derived_abelian": r["derived_abelian"],
            "max_derived_class_full": r["max_derived_class_full"],
            "critical_radius": r["critical_radius"],
            "critical_max_M": r["critical_row"]["max_M"],
            "critical_avg_M": r["critical_row"]["avg_M"],
            "critical_F_N": r["critical_row"]["F_N"],
        })
    # level3->4 deltas for binary branch groups
    deltas = {}
    by = {(x["name"], x["level"]): x for x in out}
    for name in ("basilica", "grig012"):
        if (name, 3) in by and (name, 4) in by:
            a = by[(name, 3)]
            b = by[(name, 4)]
            deltas[name] = {
                "max_derived_class_full_3": a["max_derived_class_full"],
                "max_derived_class_full_4": b["max_derived_class_full"],
                "critical_max_M_3": a["critical_max_M"],
                "critical_max_M_4": b["critical_max_M"],
                "critical_radius_3": a["critical_radius"],
                "critical_radius_4": b["critical_radius"],
            }
    return {"summary": out, "level3_to_4": deltas}


def main():
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC7_inner_obstruction",
    }
    result["a2t_high_order_level2"] = a2t_level2_inner()
    result["branch_centers"] = branch_centers()
    result["c6_growth_summary"] = c6_growth_summary()
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
