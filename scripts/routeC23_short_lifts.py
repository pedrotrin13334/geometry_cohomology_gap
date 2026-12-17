#!/usr/bin/env python3
"""Route C23: reconstruct exact geodesic words for selected A5 lifts in G5.

Exact BFS with one discovery-letter byte per state (predecessor recoverable
because the Cayley graph is undirected and inverse transitions are known).
No parent index array needed.

Writes only output/routeC23_short_lifts.json.
"""
import collections
import json
import os
import sys
import time
from array import array

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
from routeC21_basilica_structure import sections_at_root

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC23_short_lifts.json")

# letters for transition indices used in routeC22 G5 BFS
LETTER = ["b", "B", "a", "A"]


def main():
    t0 = time.time()
    auto = C.build_named_automaton("basilica")
    gens3 = auto.level_gens(3, unique=True)
    G3, _ = C.group_closure(gens3, cap=100000)
    N3, _, _, _ = C.derived_subgroup(G3, gens3, cap=100000)
    N3set = set(N3)

    gens4 = auto.level_gens(4, unique=True)
    G4, _ = C.group_closure(gens4, cap=100000)
    n = len(G4)
    idx4 = {g: i for i, g in enumerate(G4)}
    e4 = C.identity(16)
    ei = idx4[e4]
    d4, _ = C.ball_distances(gens4, 60, cap=100000)
    dist4 = [d4[g] for g in G4]
    N4, _, _, _ = C.derived_subgroup(G4, gens4, cap=100000)

    A4 = []
    for y in N4:
        root, secs = sections_at_root(y, 2, 4)
        if root == (0, 1) and secs[0] in N3set and secs[1] in N3set:
            A4.append(y)
    A4idx = [idx4[y] for y in A4]

    ma = [idx4[C.compose(x, gens4[0])] for x in G4]
    mb = [idx4[C.compose(x, gens4[1])] for x in G4]
    mA = [idx4[C.compose(x, C.inv(gens4[0]))] for x in G4]
    mB = [idx4[C.compose(x, C.inv(gens4[1]))] for x in G4]

    nn = n * n
    total_states = 2 * nn
    dist = bytearray([255]) * total_states
    par = bytearray([255]) * total_states
    start = ei * n + ei
    dist[start] = 0
    par[start] = 254
    q = array("I", [start])
    head = 0
    while head < len(q):
        s = q[head]
        head += 1
        d = dist[s]
        rho = s // nn
        rem = s - rho * nn
        u = rem // n
        v = rem - u * n
        nd = d + 1
        base = rho * nn
        base2 = (1 - rho) * nn
        # transitions with indices
        ns0 = base + u * n + ma[v]
        if dist[ns0] == 255:
            dist[ns0] = nd; par[ns0] = 0; q.append(ns0)
        ns1 = base + u * n + mA[v]
        if dist[ns1] == 255:
            dist[ns1] = nd; par[ns1] = 1; q.append(ns1)
        ns2 = base2 + v * n + mb[u]
        if dist[ns2] == 255:
            dist[ns2] = nd; par[ns2] = 2; q.append(ns2)
        ns3 = base2 + mB[v] * n + u
        if dist[ns3] == 255:
            dist[ns3] = nd; par[ns3] = 3; q.append(ns3)

    def step(state, gi):
        rho = state // nn
        rem = state - rho * nn
        u = rem // n
        v = rem - u * n
        if gi == 0:  # b
            return rho * nn + u * n + ma[v]
        if gi == 1:  # B
            return rho * nn + u * n + mA[v]
        if gi == 2:  # a
            return (1 - rho) * nn + v * n + mb[u]
        if gi == 3:  # A
            return (1 - rho) * nn + mB[v] * n + u
        raise ValueError

    def word_of(state):
        out = []
        while state != start:
            g = par[state]
            if g == 255 or g == 254:
                raise RuntimeError("broken parent chain")
            out.append(LETTER[g])
            # predecessor = apply inverse generator to current state
            inv = {0: 1, 1: 0, 2: 3, 3: 2}[g]
            state = step(state, inv)
        return "".join(out[::-1])

    # Max A4 elements
    maxA4 = [i for i in A4idx if dist4[i] == 16]
    # A5 targets are pairs (i,j), state rho=0 code i*n+j
    targets = {}
    for label, (i, j) in [
        ("maxA4_1", (maxA4[0], ei)),
        ("1_maxA4", (ei, maxA4[0])),
        ("maxA4_maxA4", (maxA4[0], maxA4[0])),
        ("maxA4_other", (maxA4[0], maxA4[1])),
    ]:
        st = i * n + j
        w = word_of(st)
        targets[label] = {
            "d5": int(dist[st]),
            "d4_u": dist4[i],
            "d4_v": dist4[j],
            "excess": int(dist[st]) - dist4[i] - dist4[j],
            "word": w,
            "length": len(w),
            "letter_counts": dict(collections.Counter(w)),
            "beta_free": w.count("b") - w.count("B"),
            "alpha_free": w.count("a") - w.count("A"),
            "free_reduced_length": len(w),
        }

    # Also record distribution of word letter counts for all max-excess targets
    # is omitted for size; selected special targets suffice.

    res = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC23_short_lifts",
        "G5_order_visited": len(q),
        "maxA4_count": len(maxA4),
        "targets": targets,
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT, "in", res["seconds"], "s")


if __name__ == "__main__":
    main()
