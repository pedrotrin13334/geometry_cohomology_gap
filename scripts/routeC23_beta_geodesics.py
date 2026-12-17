#!/usr/bin/env python3
"""Route C23: geodesic abelian b-exponent ranges on A5 in G5.

For every G5 state reachable by exact BFS, track the minimum and maximum free
b-exponent beta along *geodesic* words.  beta increments +1 for generator b,
-1 for B, and 0 for a,A.  This tests how far the free beta of a geodesic
representative of an A5 element can differ from 0, relevant because a free
section lift requires exact equality beta(U)=beta(V).

Memory: ~132 MB (dist bytearray, queue array('I'), minb/maxb signed bytes).
Single-threaded, nice.  Writes only output/routeC23_beta_geodesics.json.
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
OUT = os.path.join(ROOT, "output", "routeC23_beta_geodesics.json")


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

    # multiplication tables on G4
    # convention as in routeC22: ma uses gens4[0] (=a in second section for
    # the root generator b transition), etc.
    ma = [idx4[C.compose(x, gens4[0])] for x in G4]
    mb = [idx4[C.compose(x, gens4[1])] for x in G4]
    mA = [idx4[C.compose(x, C.inv(gens4[0]))] for x in G4]
    mB = [idx4[C.compose(x, C.inv(gens4[1]))] for x in G4]

    nn = n * n
    total_states = 2 * nn
    dist = bytearray([255]) * total_states
    INF = 127
    minb = array("b", [INF]) * total_states
    maxb = array("b", [-INF]) * total_states
    start = ei * n + ei
    dist[start] = 0
    minb[start] = 0
    maxb[start] = 0
    q = array("I", [start])
    head = 0
    while head < len(q):
        s = q[head]
        head += 1
        d = dist[s]
        lo = minb[s]
        hi = maxb[s]
        rho = s // nn
        rem = s - rho * nn
        u = rem // n
        v = rem - u * n
        nd = d + 1
        base = rho * nn
        base2 = (1 - rho) * nn
        # candidates: (state, delta beta)
        cands = (
            (base + u * n + ma[v], 1),     # generator b
            (base + u * n + mA[v], -1),    # generator B
            (base2 + v * n + mb[u], 0),    # generator a
            (base2 + mB[v] * n + u, 0),    # generator A
        )
        for ns, delta in cands:
            if dist[ns] == 255:
                dist[ns] = nd
                minb[ns] = lo + delta
                maxb[ns] = hi + delta
                q.append(ns)
            elif dist[ns] == nd:
                nlo = lo + delta
                nhi = hi + delta
                if nlo < minb[ns]:
                    minb[ns] = nlo
                if nhi > maxb[ns]:
                    maxb[ns] = nhi

    visited = len(q)

    # A5 geodesic-beta statistics
    beta_range_hist = collections.Counter()
    max_dist_beta = collections.Counter()
    A5_entries = []
    for i in A4idx:
        for j in A4idx:
            st = i * n + j  # rho=0
            dd = dist[st]
            if dd == 255:
                continue
            lo = minb[st]
            hi = maxb[st]
            w = hi - lo
            beta_range_hist[w] += 1
            if dd == 32:
                max_dist_beta[(lo, hi)] += 1
            A5_entries.append((st, dd, lo, hi, i, j))

    # For each A5 element: min |beta| among geodesic reps, and whether 0 in range.
    abs_beta_min_hist = collections.Counter()
    zero_in_geodesic = 0
    for _, dd, lo, hi, _, _ in A5_entries:
        if lo <= 0 <= hi:
            zero_in_geodesic += 1
            absb = 0
        else:
            absb = min(abs(lo), abs(hi))
        abs_beta_min_hist[absb] += 1

    # Max-distance A5 elements beta ranges detailed
    max32_details = collections.Counter(
        (lo, hi) for st, dd, lo, hi, i, j in A5_entries if dd == 32
    )

    # Selected special states: (w,1) and (w,w) for w of maximal A4 dist16;
    # here w is an A4 index; A5 elements have pairs (i,j).
    maxA4 = [i for i in A4idx if dist4[i] == 16]
    special = {}
    for label, pair in [
        ("wmax_1", lambda i: (i, ei)),
        ("1_wmax", lambda i: (ei, i)),
    ]:
        vals = []
        for i in maxA4:
            i2, j2 = pair(i)
            st = i2 * n + j2
            vals.append({
                "d5": dist[st],
                "beta_min": minb[st],
                "beta_max": maxb[st],
                "d5_minus_32": dist[st] - 32,
            })
        special[label] = vals
    # Also beta range by distance for all A5
    beta_by_distance = collections.defaultdict(collections.Counter)
    for _, dd, lo, hi, _, _ in A5_entries:
        beta_by_distance[dd][(lo, hi)] += 1
    beta_by_distance_summary = {
        str(dd): {
            "count": sum(cnts.values()),
            "num_zero_in_range": sum(
                cnt for (lo, hi), cnt in cnts.items() if lo <= 0 <= hi
            ),
            "min_abs_beta_hist": {
                str(a): c
                for a, c in sorted(
                    collections.Counter(
                        min(abs(lo), abs(hi)) if not (lo <= 0 <= hi) else 0
                        for (lo, hi), cnt in cnts.items()
                        for _ in range(cnt)
                    ).items()
                )
            },
        }
        for dd, cnts in sorted(beta_by_distance.items())
    }

    res = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC23_beta_geodesics",
        "G5_order_visited": visited,
        "A5_count": len(A5_entries),
        "geodesic_beta_range_width_hist": {
            str(k): v for k, v in sorted(beta_range_hist.items())
        },
        "geodesic_zero_in_interval_A5_count": zero_in_geodesic,
        "min_abs_geodesic_beta_hist": {
            str(k): v for k, v in sorted(abs_beta_min_hist.items())
        },
        "max_distance_32_beta_ranges": {
            f"{lo}:{hi}": cnt for (lo, hi), cnt in sorted(max32_details.items())
        },
        "max_A4_index_count": len(maxA4),
        "special_wmax_pairs": special,
        "beta_by_A5_distance": beta_by_distance_summary,
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT, "in", res["seconds"], "s")


if __name__ == "__main__":
    main()
