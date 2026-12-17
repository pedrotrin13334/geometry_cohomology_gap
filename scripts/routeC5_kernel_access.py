#!/usr/bin/env python3
"""Route C5 branch level-kernel metric-access audit.

Exact BFS for the finite-state Basilica and GS3 groups:
- level kernels K_n = ker(G_n -> G_{n-1}) are abelian layers (binary:
  elementary abelian, contained in C_2^{2^{n-1}});
- computes shortest nonzero word length in K_n, layer ball masses
  L_R = B_R cap K_n, exact Q-orbit counts c_N and F_{K_n}(R)=|L_R|/c_N;
- tests conjugation-path ranks of shortest kernel elements (C5-4).

Writes only output/routeC5_kernel_access.json.
"""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC5_kernel_access.json")


def kernel_access(name, lev, Rmax, cap=120000):
    t0 = time.time()
    auto = C.build_named_automaton(name)
    gens = auto.level_gens(lev, unique=True)
    deg = len(gens[0])
    e = C.identity(deg)
    d = auto.A
    Mprev = d ** (lev - 1)

    def in_kernel(p):
        for w in range(Mprev):
            if p[w * d] // d != w:
                return False
        return True

    allg = list(gens) + [C.inv(g) for g in gens]
    dist = {e: 0}
    words = {e: ""}
    names = [chr(ord('a') + i) for i in range(len(gens))]
    allg_named = list(zip(gens, names)) + list(
        zip([C.inv(g) for g in gens], [x.upper() for x in names]))
    front = [e]
    shortest = None
    shortest_word = None
    rows = []
    cumulative = [e]
    cap_hit = False
    for R in range(1, Rmax + 1):
        nxt = []
        new_kernel = []
        for x in front:
            for g, nm in allg_named:
                y = C.compose(g, x)
                if y not in dist:
                    dist[y] = R
                    words[y] = nm + words[x]
                    nxt.append(y)
                    if y != e and in_kernel(y):
                        if shortest is None:
                            shortest = R
                            shortest_word = words[y]
                        new_kernel.append(y)
                    if len(dist) > cap:
                        cap_hit = True
                        break
            if cap_hit:
                break
        if cap_hit:
            break
        front = nxt
        cumulative.extend(new_kernel)
        # exact Q-orbits on L_R (including identity)
        L = list(cumulative)
        Lset = set(L)
        # orbits inside full K computed by conjugation predicate
        visited = set()
        cN = 0
        max_inter = 0
        for x in L:
            if x in visited:
                continue
            cN += 1
            orb = {x}
            q = [x]
            while q:
                z = q.pop()
                for g, gi in ((gens[0], C.inv(gens[0])),) if len(gens) == 1 else zip(gens, [C.inv(g) for g in gens]):
                    y = C.compose(C.compose(g, z), gi)
                    if y not in orb and in_kernel(y):
                        orb.add(y)
                        q.append(y)
            visited |= orb
            inter = len(orb & Lset)
            if inter > max_inter:
                max_inter = inter
        rows.append({
            "R": R,
            "ball_size": len(dist),
            "layer_mass": len(L),
            "c_N": cN,
            "F_N": len(L) / cN if cN else None,
            "max_orbit_intersection_L": max_inter,
        })
        if not nxt:
            break
    # conjugation path ranks of shortest kernel element
    conj = None
    nonid = [x for x in cumulative if x != e]
    if nonid:
        c = min(nonid, key=lambda x: dist.get(x, 10 ** 9))
        c_len = dist[c]
        per_gen = []
        for gi, a in enumerate(gens[:2]):
            ai = C.inv(a)
            ck = []
            x = c
            for k in range(8):
                ck.append(x)
                x = C.compose(C.compose(a, x), ai)
            sizes = []
            for p in range(1, min(6, len(ck)) + 1):
                sub, ok = C.group_closure(ck[:p], cap=5000)
                sizes.append(len(sub))
            per_gen.append({
                "generator_index": gi,
                "conj_lengths": [dist.get(z) for z in ck[:6]],
                "subgroup_sizes_prefix": sizes,
            })
        conj = {"c_length": c_len,
                "c_shortest_word": shortest_word,
                "per_generator": per_gen}
    return {
        "name": name, "level": lev, "alphabet": d,
        "degree": deg, "shortest_nonzero_kernel_word": shortest,
        "shortest_word": shortest_word,
        "ball_size_at_Rmax": len(dist),
        "cap_hit": cap_hit,
        "rows": rows,
        "conjugation_paths": conj,
        "seconds": round(time.time() - t0, 2),
    }


def main():
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC5_kernel_access",
    }
    basilica = []
    for lev, Rmax in [(4, 10), (5, 10), (6, 10), (7, 10), (8, 8)]:
        basilica.append(kernel_access("basilica", lev, Rmax))
    result["basilica_kernels"] = basilica
    gs3 = [kernel_access("gs3", 3, 10), kernel_access("gs3", 4, 10)]
    result["gs3_kernels"] = gs3
    # summary of shortest kernel lengths
    result["shortest_kernel_lengths"] = {
        "basilica": {r["level"]: r["shortest_nonzero_kernel_word"]
                     for r in basilica},
        "gs3": {r["level"]: r["shortest_nonzero_kernel_word"]
                for r in gs3},
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
