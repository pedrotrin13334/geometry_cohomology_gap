#!/usr/bin/env python3
"""Route C10: ball-local inner-defect bound via the second derived ball.

Computes exact small-level data for the bound
  M_N(R) <= |B_{2R}(Q) cap N'|,
  M_Q(R) <= o_N |B_{2R}(Q) cap N'|,
and the collision consequence
  c_N(L_R) >= |L_R| / (o_N |B_{2R}(Q) cap N'|).

Writes only output/routeC10_ball_inner.json.
"""
import json
import os
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
import routeC8_abelian_layers as C8

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC10_ball_inner.json")


def analyze(label, gens, radii, cap=6000):
    t0 = time.time()
    deg = len(gens[0])
    e = C.identity(deg)
    G, ok = C.group_closure(gens, cap=cap)
    if not ok:
        return {"label": label, "complete": False}
    N, Ng, Ns, Nok = C.derived_subgroup(G, gens, cap=cap)
    n_gens = C8.greedy_generators(N, Ns, Ng, cap=cap) if len(N) > 1 else []
    if n_gens:
        N2, N2g, N2s, N2ok = C.derived_subgroup(N, n_gens, cap=cap)
    else:
        N2, N2s = [e], {e}
    n2_list = list(N2)
    C_Q_N = [g for g in G
             if all(C.commutator(g, n) == e for n in n_gens)]
    Z_N = [x for x in N
           if all(C.commutator(x, n) == e for n in n_gens)]
    o_N = (len(G) * len(Z_N)) / (len(N) * len(C_Q_N)) if C_Q_N else None
    if n_gens:
        n_ids, _, _ = C8.orbit_map(N, Ns, n_gens, cap=cap)
    else:
        n_ids = {x: i for i, x in enumerate(N)}
    q_ids, _, _ = C8.orbit_map(N, Ns, gens, cap=cap)
    dist, comp = C.ball_distances(gens, 60, cap=cap)
    rows = []
    for R in radii:
        L = [x for x in N if dist.get(x, 10 ** 9) <= R]
        if not L:
            continue
        nc = Counter(n_ids[x] for x in L)
        qc = Counter(q_ids[x] for x in L)
        bN2 = [x for x in n2_list if dist.get(x, 10 ** 9) <= 2 * R]
        M_N = max(nc.values())
        M_Q = max(qc.values())
        c_N = len(qc)
        bound_MQ = o_N * len(bN2)
        rows.append({
            "R": R,
            "L_size": len(L),
            "exact_c_N": c_N,
            "exact_M_N": M_N,
            "exact_M_Q": M_Q,
            "N2_order": len(n2_list),
            "B_2R_cap_N2": len(bN2),
            "o_N": o_N,
            "bound_MN_2R_N2": len(bN2),
            "bound_MQ_oN_2R_N2": bound_MQ,
            "collision_lower": (len(L) / bound_MQ) if bound_MQ else None,
            "ok_MN": M_N <= len(bN2),
            "ok_MQ": M_Q <= bound_MQ,
            "ok_cN_ge_collision":
                c_N + 1e-9 >= len(L) / bound_MQ if bound_MQ else None,
        })
    return {
        "label": label, "degree": deg, "group_order": len(G),
        "N_order": len(N), "N2_order": len(N2),
        "o_N": o_N, "diameter": max(dist.values()),
        "ball_complete": bool(comp), "rows": rows,
        "seconds": round(time.time() - t0, 2),
    }


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC10_ball_inner",
    }
    out = []
    for name, lev, radii in [
            ("basilica", 4, [4, 6, 8, 10, 12, 16]),
            ("grig012", 4, [4, 6, 8, 10, 12, 16]),
            ("gs3", 3, [4, 6, 8, 10, 12, 27]),
    ]:
        auto = C.build_named_automaton(name)
        gens = auto.level_gens(lev, unique=True)
        out.append(analyze("%s_L%d" % (name, lev), gens, radii, cap=6000))
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    rep = d["representatives"]["a2t_e18bc378b8"]
    auto = C.MealyAutomaton.from_a2t_rep(rep)
    gens = auto.level_gens(2, unique=True)
    out.append(analyze("a2t_e18bc378b8_L2", gens, [3, 5, 7, 9], cap=4000))
    result["groups"] = out
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
