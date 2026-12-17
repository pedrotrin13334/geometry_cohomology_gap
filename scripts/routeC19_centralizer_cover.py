#!/usr/bin/env python3
"""Route C19: new non-second-derived inner class bound via centralizers
of subgroups.

For any subgroup A<=N and x in C_N(A), A<=C_N(x), so
  |x^N| <= [N:A].
Hence d_N(L_R) >= |L_R cap C_N(A)| / [N:A] and
c_N(L_R) >= d_N / o_N.  In particular for A abelian, A<=C_N(A) and
also d_N >= |L_R cap A|/[N:A] (or |L_R cap C_N(A)|/[N:A]).

Enumerates all abelian subgroups A of the small derived layers
(basilica L4, grig012 L4, gs3 L3, a2t L2) using bitmask centralizers
and records the best bounds at selected radii.

Writes only output/routeC19_centralizer_cover.json.
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
import routeC8_abelian_layers as C8

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC19_centralizer_cover.json")


def analyze(label, gens, radii, cap=6000):
    t0 = time.time()
    e = C.identity(len(gens[0]))
    G, ok = C.group_closure(gens, cap=cap)
    N, Ng, Ns, Nok = C.derived_subgroup(G, gens, cap=cap)
    n_gens = C8.greedy_generators(N, Ns, Ng, cap=cap) if len(N) > 1 else []
    if n_gens:
        N2, _, _, _ = C.derived_subgroup(N, n_gens, cap=cap)
    else:
        N2 = [e]
    C_Q_N = [g for g in G if all(C.commutator(g, n) == e for n in n_gens)]
    Z_N = [x for x in N if all(C.commutator(x, n) == e for n in n_gens)]
    o_N = (len(G) * len(Z_N) / (len(N) * len(C_Q_N))) if C_Q_N else None
    elems = list(N)
    n = len(elems)
    idx = {x: i for i, x in enumerate(elems)}
    dist, comp = C.ball_distances(gens, 60, cap=cap)
    Lmasks = {}
    for R in radii:
        mask = 0
        for i, x in enumerate(elems):
            if dist.get(x, 10 ** 9) <= R:
                mask |= (1 << i)
        Lmasks[R] = mask
    # commutation bitmasks
    comm_mask = [0] * n
    for i, x in enumerate(elems):
        m = 0
        for j, y in enumerate(elems):
            if C.compose(x, y) == C.compose(y, x):
                m |= (1 << j)
        comm_mask[i] = m
    e_idx = idx[e]
    visited = set()
    best_A = {R: (0, None) for R in radii}
    best_C = {R: (0, None) for R in radii}
    maxabel = 0
    count = 0
    stack = [(frozenset([e_idx]), -1, [], 1 << e_idx)]
    while stack:
        sub, last, gs, submask = stack.pop()
        if sub in visited:
            continue
        visited.add(sub)
        count += 1
        Hsize = len(sub)
        maxabel = max(maxabel, Hsize)
        Nindex = n // Hsize
        # centralizer of A = intersection of comm_mask over elements in sub
        cm = (1 << n) - 1
        for i in sub:
            cm &= comm_mask[i]
        csize = cm.bit_count()
        for R in radii:
            Lm = Lmasks[R]
            interA = (submask & Lm).bit_count()
            interC = (cm & Lm).bit_count()
            vA = interA / Nindex if Nindex else 0
            vC = interC / Nindex if Nindex else 0
            if vA > best_A[R][0]:
                best_A[R] = (vA, (Hsize, interA, Nindex))
            if vC > best_C[R][0]:
                best_C[R] = (vC, (Hsize, csize, interC, Nindex))
        # extend abelian subgroup by elements >last commuting with sub
        for k in range(last + 1, n):
            if (submask >> k) & 1:
                continue
            # commute with all sub elements: k bit in every comm_mask[j], j in sub
            if all((comm_mask[j] >> k) & 1 for j in sub):
                Hel, _ = C.group_closure(gs + [elems[k]], cap=n + 5)
                newset = frozenset(idx[x] for x in Hel)
                if newset not in visited:
                    newmask = 0
                    for ii in newset:
                        newmask |= (1 << ii)
                    stack.append((newset, k, gs + [elems[k]], newmask))
    rows = []
    for R in radii:
        Lsize = Lmasks[R].bit_count()
        rows.append({
            "R": R, "L_size": Lsize,
            "N_order": n, "N2_order": len(N2), "o_N": o_N,
            "global_d_over_N2": Lsize / len(N2),
            "best_abelian_A_d_lower": best_A[R][0],
            "best_abelian_A_detail_size_inter_index": best_A[R][1],
            "best_abelian_A_c_lower": (best_A[R][0] / o_N) if o_N else None,
            "best_CN_A_d_lower": best_C[R][0],
            "best_CN_A_detail": best_C[R][1],
            "best_CN_A_c_lower": (best_C[R][0] / o_N) if o_N else None,
        })
    return {
        "label": label, "group_order": len(G), "N_order": n,
        "N2_order": len(N2), "o_N": o_N, "diameter": max(dist.values()),
        "num_abelian_subgroups": count, "max_abelian_order": maxabel,
        "rows": rows, "seconds": round(time.time() - t0, 2),
    }


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC19_centralizer_cover",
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
