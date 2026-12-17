#!/usr/bin/env python3
"""Route C13: small-level lower-central stratum ball masses and fractions.

For basilica L4, grig012 L4, gs3 L3 and a2t L2, computes at selected radii
the mass of each stratum gamma_j \\ gamma_{j+1} meeting L_R, its fraction of
L_R, the theoretical class bound min(|N'|,|gamma_{j+2}|), and the exact
maximum N-class size among stratum elements in L_R.

Writes only output/routeC13_strata_masses.json.
"""
import json
import math
import os
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
import routeC8_abelian_layers as C8
import routeC12_lower_central as C12

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC13_strata_masses.json")


def analyze(label, gens, radii, cap=6000):
    t0 = time.time()
    e = C.identity(len(gens[0]))
    G, ok = C.group_closure(gens, cap=cap)
    gsets, glists = C12.lower_central_sets(gens, G, maxterms=12, cap=cap)
    N = glists.get(2, [e])
    Ns = gsets.get(2, {e})
    n_gens = C8.greedy_generators(N, Ns, list(N), cap=cap) if len(N) > 1 else []
    if n_gens:
        N2, N2g, N2s, N2ok = C.derived_subgroup(N, n_gens, cap=cap)
        n_ids, _, n_sizes = C8.orbit_map(N, Ns, n_gens, cap=cap)
    else:
        N2, N2s = [e], {e}
        n_ids = {x: i for i, x in enumerate(N)}
        n_sizes = [1] * len(N)
    class_idx = max(gsets.keys())
    last_set = gsets[class_idx]
    stable_nontrivial = (len(last_set) > 1 and
                         last_set == gsets.get(class_idx - 1, set()))

    def gamma_set(i):
        return gsets.get(i, last_set)

    dist, comp = C.ball_distances(gens, 60, cap=cap)
    rows = []
    for R in radii:
        L = [x for x in N if dist.get(x, 10 ** 9) <= R]
        if not L:
            continue
        strata = {}
        for j in range(2, class_idx + 1):
            if stable_nontrivial and j == class_idx:
                elems = [x for x in L if x in last_set]
                B = max(1, min(len(N2), len(last_set)))
            else:
                gj = gamma_set(j)
                gj1 = gamma_set(j + 1)
                elems = [x for x in L if x in gj and x not in gj1]
                B = max(1, min(len(N2), len(gamma_set(j + 2))))
            if not elems:
                continue
            maxactual = max(n_sizes[n_ids[x]] for x in elems)
            strata[str(j)] = {
                "mass": len(elems),
                "fraction_of_L": len(elems) / len(L),
                "class_bound_B": B,
                "max_actual_full_class": maxactual,
                "bound_tight": maxactual == B,
                "weighted_contribution": len(elems) / B,
            }
        d_lower = sum(v["weighted_contribution"] for v in strata.values())
        rows.append({
            "R": R, "L_size": len(L), "strata": strata,
            "d_N_strat_lower": d_lower,
            "global_L_over_N2": len(L) / len(N2),
            "strat_over_global": d_lower / (len(L) / len(N2)),
            "fraction_deeper_than_gamma3":
                sum(v["mass"] for k, v in strata.items()
                    if int(k) >= 3) / len(L),
        })
    return {"label": label, "orders": {str(k): len(v)
                                       for k, v in gsets.items()},
            "N2_order": len(N2), "rows": rows,
            "seconds": round(time.time() - t0, 2)}


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC13_strata_masses",
    }
    out = []
    for name, lev, radii in [
            ("basilica", 4, [12, 16]),
            ("grig012", 4, [12, 16]),
            ("gs3", 3, [10, 12]),
    ]:
        auto = C.build_named_automaton(name)
        gens = auto.level_gens(lev, unique=True)
        out.append(analyze("%s_L%d" % (name, lev), gens, radii, cap=6000))
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    rep = d["representatives"]["a2t_e18bc378b8"]
    auto = C.MealyAutomaton.from_a2t_rep(rep)
    gens = auto.level_gens(2, unique=True)
    out.append(analyze("a2t_e18bc378b8_L2", gens, [9], cap=4000))
    result["groups"] = out
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
