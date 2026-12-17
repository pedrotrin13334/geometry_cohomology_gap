#!/usr/bin/env python3
"""Route C12: lower-central stratification bound for inner N-classes.

Computes lower central series gamma_i(Q), exact ball intersections and an
exact class-count lower bound using
  x in gamma_j(Q)  =>  [x,N] subset gamma_{j+2}(Q), N=gamma_2(Q),
so N-classes in the stratum gamma_j \\ gamma_{j+1} have size at most
min(|N'|, |gamma_{j+2}|).  This is a non-second-derived mechanism: it can
bound d_N(L_R) using deeper lower-central terms.

Writes only output/routeC12_lower_central.json.
"""
import json
import math
import os
import sys
import time
from collections import Counter, deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
import routeC8_abelian_layers as C8

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC12_lower_central.json")


def lower_central_sets(gens, G, maxterms=12, cap=6000):
    e = C.identity(len(gens[0]))
    sets = {1: set(G)}
    lists = {1: list(G)}
    cur_gens = list(gens)
    for i in range(2, maxterms + 1):
        comms = []
        for g in gens:
            for x in cur_gens:
                c = C.commutator(g, x)
                if c != e:
                    comms.append(c)
        seen = set()
        seeds = []
        for c in comms:
            if c not in seen:
                seen.add(c)
                seeds.append(c)
        q = deque(seeds)
        while q:
            x = q.popleft()
            for g in gens:
                y = C.compose(C.compose(g, x), C.inv(g))
                if y not in seen:
                    seen.add(y)
                    seeds.append(y)
                    q.append(y)
        if not seeds:
            sets[i] = {e}
            lists[i] = [e]
            break
        H, ok = C.group_closure(seeds, cap=cap)
        sets[i] = set(H)
        lists[i] = H
        prev = sets.get(i - 1, set())
        if len(H) == len(prev) and sets[i].issubset(prev):
            # stabilised non-trivially (or trivially); gamma_k = H for k>=i
            break
        cur_gens = C8.greedy_generators(H, set(H), seeds, cap=cap)
        if len(H) == 1:
            break
    return sets, lists


def analyze(label, gens, radii, cap=6000):
    t0 = time.time()
    e = C.identity(len(gens[0]))
    G, ok = C.group_closure(gens, cap=cap)
    if not ok:
        return {"label": label, "complete": False}
    gsets, glists = lower_central_sets(gens, G, maxterms=12, cap=cap)
    N = glists.get(2, [e])
    Ns = gsets.get(2, {e})
    n_gens = C8.greedy_generators(N, Ns, list(N), cap=cap) if len(N) > 1 else []
    if n_gens:
        N2, N2g, N2s, N2ok = C.derived_subgroup(N, n_gens, cap=cap)
    else:
        N2, N2s = [e], {e}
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
    class_idx = max(gsets.keys())
    last_set = gsets[class_idx]
    # If iteration stopped at maximum terms without a trivial end, lower
    # central series may be stabilised at last_set (verified by equality
    # check in lower_central_sets); treat beyond as last_set. If last_set
    # is trivial it is correct either way.
    def gamma_set(i):
        if i in gsets:
            return gsets[i]
        return last_set
    rows = []
    for R in radii:
        L = [x for x in N if dist.get(x, 10 ** 9) <= R]
        if not L:
            continue
        nc = Counter(n_ids[x] for x in L)
        qc = Counter(q_ids[x] for x in L)
        d_N = len(nc)
        c_N = len(qc)
        stratum_counts = Counter()
        bounds = {}
        stable_nontrivial = (len(last_set) > 1 and
                             last_set == gamma_set(class_idx - 1))
        if stable_nontrivial:
            # lower central series stabilised at last_set (e.g. non-nilpotent Q)
            for j in range(2, class_idx):
                gj = gamma_set(j)
                gj1 = gamma_set(j + 1)
                strata = [x for x in L if x in gj and x not in gj1]
                stratum_counts[j] = len(strata)
                bounds[j] = max(1, min(len(N2), len(gamma_set(j + 2))))
            # elements in stable term: [x,N] subset N' anyway; use min bound
            stratum_counts[class_idx] = len(
                [x for x in L if x in last_set])
            bounds[class_idx] = max(1, min(len(N2), len(last_set)))
        else:
            for j in range(2, class_idx + 1):
                gj = gamma_set(j)
                gj1 = gamma_set(j + 1)
                strata = [x for x in L if x in gj and x not in gj1]
                stratum_counts[j] = len(strata)
                B = min(len(N2), len(gamma_set(j + 2)))
                bounds[j] = max(1, B)
        # include elements not in gamma2? L subset N=gamma2 so none
        strat_float = sum(stratum_counts[j] / bounds[j]
                          for j in stratum_counts)
        strat_int = sum(math.ceil(stratum_counts[j] / bounds[j])
                        for j in stratum_counts if stratum_counts[j] > 0)
        rows.append({
            "R": R, "L_size": len(L),
            "exact_d_N": d_N, "exact_c_N": c_N,
            "N2_order": len(N2), "o_N": o_N,
            "stratum_counts": dict(stratum_counts),
            "class_bounds_by_stratum": {str(j): bounds[j]
                                        for j in stratum_counts},
            "d_N_strat_lower_float": strat_float,
            "d_N_strat_lower_int": strat_int,
            "c_N_strat_lower_float":
                (strat_float / o_N) if o_N else None,
            "ok_d_N_le": strat_float <= d_N + 1e-9,
            "ok_c_N_le": (strat_float / o_N <= c_N + 1e-9) if o_N else True,
        })
    return {
        "label": label, "group_order": len(G),
        "lower_central_orders": {str(k): len(v) for k, v in gsets.items()},
        "N_order": len(N), "N2_order": len(N2), "o_N": o_N,
        "diameter": max(dist.values()), "rows": rows,
        "seconds": round(time.time() - t0, 2),
    }


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC12_lower_central",
    }
    out = []
    for name, lev, radii in [
            ("basilica", 4, [8, 12, 16]),
            ("grig012", 4, [8, 12, 16]),
            ("gs3", 3, [8, 10, 12, 27]),
    ]:
        auto = C.build_named_automaton(name)
        gens = auto.level_gens(lev, unique=True)
        out.append(analyze("%s_L%d" % (name, lev), gens, radii, cap=6000))
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    rep = d["representatives"]["a2t_e18bc378b8"]
    auto = C.MealyAutomaton.from_a2t_rep(rep)
    gens = auto.level_gens(2, unique=True)
    out.append(analyze("a2t_e18bc378b8_L2", gens, [5, 7, 9], cap=4000))
    result["groups"] = out
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
