#!/usr/bin/env python3
"""Route C6 collision/chief-layer diagnostics for nonabelian branch layers.

For small regular-branch quotients with N=G' nonabelian, computes at
selected radii the exact Q-class partition of L_R = B_R cap N, collision
sums Sigma_Q = sum_C |C cap L_R|^2, the Cauchy-Schwarz collision lower
bound |L|^2/Sigma_Q, exact c_N, max class fiber, and the N-class
collision data.  Quantifies when an exponential collision/chief-layer
term could supply classes versus when large inner class sizes defeat it.

Writes only output/routeC6_collision_terms.json.
"""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC6_collision_terms.json")


def class_ids(elements, all_set, action_gens):
    gen_pairs = [(g, C.inv(g)) for g in action_gens]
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
            for g, gi in gen_pairs:
                y = C.compose(C.compose(g, x), gi)
                if y in all_set and y not in orb:
                    orb.add(y)
                    ids[y] = cid
                    q.append(y)
        cid += 1
    return ids, cid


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
    q_ids, q_total = class_ids(N_list, N_set, gens)
    n_ids, n_total = class_ids(
        N_list, N_set,
        N_gens if not N_abelian else [C.identity(len(gens[0]))])
    dist, complete = C.ball_distances(gens, 40, cap=cap)
    diam = max(dist.values())
    Rcrit = d ** lev
    selected = sorted(set(
        [r for r in (4, 6, 8, 10, 12, 16, 18, 20, 24, 28, 32)
         if r <= diam] +
        [min(Rcrit, diam), diam]
    ))
    rows = []
    for R in selected:
        L = [x for x in N_list if dist.get(x, 10 ** 9) <= R]
        if not L:
            continue
        qc = {}
        for x in L:
            cid = q_ids[x]
            qc[cid] = qc.get(cid, 0) + 1
        nc = {}
        for x in L:
            cid = n_ids[x]
            nc[cid] = nc.get(cid, 0) + 1
        SigmaQ = sum(v * v for v in qc.values())
        SigmaN = sum(v * v for v in nc.values())
        cN = len(qc)
        dN = len(nc)
        Lsize = len(L)
        rows.append({
            "R": R,
            "layer_mass": Lsize,
            "d_N": dN,
            "c_N": cN,
            "F_N": dN / cN if cN else None,
            "collision_sum_Q": SigmaQ,
            "collision_sum_N": SigmaN,
            "collision_lb_Q": (Lsize * Lsize / SigmaQ) if SigmaQ else None,
            "max_Q_fiber": max(qc.values()),
            "avg_Q_class_in_L": Lsize / cN if cN else None,
            "collision_over_L_Q": SigmaQ / Lsize if Lsize else None,
            "collision_lb_over_cN": (
                (Lsize * Lsize / SigmaQ) / cN if cN and SigmaQ else None),
        })
    return {
        "name": name, "level": lev, "group_order": len(G),
        "derived_order": len(N_list), "derived_abelian": bool(N_abelian),
        "diameter": diam, "critical_radius": Rcrit,
        "rows": rows,
        "seconds": round(time.time() - t0, 2),
    }


def main():
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC6_collision_terms",
    }
    out = []
    for name, lev in [("basilica", 4), ("grig012", 4), ("gs3", 3)]:
        rec = analyze(name, lev)
        if rec:
            out.append(rec)
    result["groups"] = out
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
