#!/usr/bin/env python3
"""Route C22: exact G_5 word-length distribution via compact pair-state BFS,
exact A_5 ball access at R=2^5=32, and lift-excess distribution over A_4^2.

A level-5 element is uniquely encoded by (root parity, sections in G_4 x G_4):
  * b=(1,a): (rho,u,v) -> (rho, u, v a)
  * B=(1,A): (rho,u,v) -> (rho, u, v A)
  * a=(1,b)sigma: (rho,u,v) -> (1-rho, v, u b)
  * A=(B,1)sigma: (rho,u,v) -> (1-rho, v B, u)
using right multiplication by the generator in the word convention of
routeC4_common.  Only |G_5|=2^23 states are reachable out of 2*|G_4|^2, so a
bytearray distance table of size 33,554,432 and an array('I') queue give the
exact diameter and the exact distance of every element of A_5 (the preimage
of A_4 x A_4 under psi_5, a 4096-element elementary abelian subgroup).

Also records:
  * exact excess dist(lift(u,v)) - (dist(u)+dist(v)) for all (u,v) in A_4^2;
  * leaf-distance distribution of A_4 and large-deviation/Chernoff rate table
    used in the conditional additive-excess bound.

Writes only output/routeC22_ball_access.json.
"""
import collections
import json
import math
import os
import sys
import time
from array import array

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
from routeC21_basilica_structure import sections_at_root

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC22_ball_access.json")


def main():
    t0 = time.time()
    auto = C.build_named_automaton("basilica")

    # G4 and its generator multiplication tables on indices
    gens4 = auto.level_gens(4, unique=True)
    G4, _ = C.group_closure(gens4, cap=100000)
    n = len(G4)
    idx = {g: i for i, g in enumerate(G4)}
    e4 = C.identity(2 ** 4)
    ei = idx[e4]
    ma = [idx[C.compose(x, gens4[0])] for x in G4]
    mb = [idx[C.compose(x, gens4[1])] for x in G4]
    mA = [idx[C.compose(x, C.inv(gens4[0]))] for x in G4]
    mB = [idx[C.compose(x, C.inv(gens4[1]))] for x in G4]

    # direct G4 distances
    d4, _ = C.ball_distances(gens4, 60, cap=100000)
    dist4 = [d4[g] for g in G4]

    # A4: preimage of N3 x N3 under psi_4
    gens3 = auto.level_gens(3, unique=True)
    G3, _ = C.group_closure(gens3, cap=100000)
    N3, _, _, _ = C.derived_subgroup(G3, gens3, cap=100000)
    N3set = set(N3)
    N4, _, _, _ = C.derived_subgroup(G4, gens4, cap=100000)
    A4 = []
    for y in N4:
        root, secs = sections_at_root(y, 2, 4)
        if root == (0, 1) and secs[0] in N3set and secs[1] in N3set:
            A4.append(y)
    A4idx = [idx[y] for y in A4]
    leaf_counts = collections.Counter(dist4[i] for i in A4idx)

    # Compact exact BFS over G5 pair states
    nn = n * n
    total_states = 2 * nn
    dist = bytearray([255]) * total_states
    start = ei * n + ei
    dist[start] = 0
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
        ns = base + u * n + ma[v]
        if dist[ns] == 255:
            dist[ns] = nd
            q.append(ns)
        ns = base + u * n + mA[v]
        if dist[ns] == 255:
            dist[ns] = nd
            q.append(ns)
        base2 = (1 - rho) * nn
        ns = base2 + v * n + mb[u]
        if dist[ns] == 255:
            dist[ns] = nd
            q.append(ns)
        ns = base2 + mB[v] * n + u
        if dist[ns] == 255:
            dist[ns] = nd
            q.append(ns)

    visited = len(q)
    g5_hist = collections.Counter()
    maxd = 0
    for i in range(visited):
        dd = dist[q[i]]
        g5_hist[dd] += 1
        if dd > maxd:
            maxd = dd
    ball32 = sum(c for d, c in g5_hist.items() if d <= 32)

    # A5 distances and exact excess over section distances
    a5_hist = collections.Counter()
    excess_hist = collections.Counter()
    a5_reachable = 0
    a5_le32 = 0
    for i in A4idx:
        di = dist4[i]
        for j in A4idx:
            st = i * n + j  # rho=0, sections (i,j)
            dd = dist[st]
            if dd != 255:
                a5_reachable += 1
                a5_hist[dd] += 1
                if dd <= 32:
                    a5_le32 += 1
                excess_hist[dd - (di + dist4[j])] += 1

    # Large-deviation (Chernoff) rates for uniform A4 leaf sum
    Ntot = len(A4)

    def rate_nats(a):
        best = 0.0
        for it in range(1, 20000):
            t = it * 0.001
            m = sum(math.exp(-t * d) * c for d, c in leaf_counts.items()) / Ntot
            val = -t * a - math.log(m)
            if val > best:
                best = val
        return best

    allowed_nats = math.log(2.0) / 12.0 * 16.0  # bits loss R/12; N=R/16 leaves
    rate_table = []
    for K in range(5, 12):
        a = 16 - K  # leaf average threshold for overhead K per internal node
        r = rate_nats(a)
        bits_loss_per_R = r / (16.0 * math.log(2.0))
        rate_table.append({
            "constant_excess_K": K,
            "leaf_average_threshold": a,
            "chernoff_nats_per_leaf": round(r, 4),
            "bits_loss_per_R": round(bits_loss_per_R, 5),
            "allowance_bits_per_R": round(1.0 / 12.0, 5),
            "beats_A_n_margin": bits_loss_per_R < (1.0 / 12.0),
        })

    mean_leaf = sum(d * c for d, c in leaf_counts.items()) / Ntot
    res = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC22_ball_access",
        "G4_order": n,
        "G5_order_visited": visited,
        "G5_diameter_exact": maxd,
        "G5_ball_le_32": ball32,
        "G5_ball_le_32_fraction": ball32 / visited,
        "G5_distance_histogram": {str(d): c for d, c in sorted(g5_hist.items())},
        "A4_order": len(A4),
        "A4_distance_counts": {str(d): c for d, c in sorted(leaf_counts.items())},
        "A4_mean_distance": mean_leaf,
        "A5_reachable": a5_reachable,
        "A5_distance_histogram": {str(d): c for d, c in sorted(a5_hist.items())},
        "A5_le_32": a5_le32,
        "A5_ball_fraction": a5_le32 / a5_reachable if a5_reachable else None,
        "A5_lift_excess_counts": {
            str(k): v for k, v in sorted(excess_hist.items())
        },
        "A5_lift_excess_max": max(excess_hist) if excess_hist else None,
        "A5_lift_excess_mean": (
            sum(k * v for k, v in excess_hist.items()) / a5_reachable
            if a5_reachable else None
        ),
        "leaf_large_deviation": {
            "allowed_nats_per_leaf_for_R_over_12_bits": round(allowed_nats, 4),
            "table": rate_table,
        },
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT, "in", res["seconds"], "s")


if __name__ == "__main__":
    main()
