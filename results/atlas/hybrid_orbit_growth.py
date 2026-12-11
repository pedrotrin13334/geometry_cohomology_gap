#!/usr/bin/env python3
"""Orbit growth of the Grigorchuk-alternating hybrid.

The finite level group is

    G_d = A_{m_d} wr Gamma_{d-1},

where Gamma_{d-1} is the standard Grigorchuk level group acting on
2^(d-1) points and m_d = d+4.  The generators are the four lifted
Grigorchuk generators and the two local alternating generators in
block 0.  The group is transitive on the N*m points.

The orbit ball of radius R is computed from the zero vertex.  A ratio
B(R)/B(R-1) that decays toward 1 is evidence for subexponential orbit
growth.  The growing-alternating-base family had a ratio stabilizing
near 1.199, which is exponential.

Usage: python3 -u hybrid_orbit_growth.py [Dmax] [Rmax]
"""

import json
import math
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "hybrid_orbit_growth.json")
TSV = os.path.join(HERE, "hybrid_orbit_growth.tsv")

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 18
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 50


def cyc(seq):
    p = list(range(max(seq) + 1))
    for a, b in zip(seq, seq[1:] + seq[:1]):
        p[a] = b
    return p


def alt_gen(m):
    a = list(range(m))
    a[0], a[1], a[2] = 1, 2, 0
    if m % 2 == 1:
        b = cyc(list(range(m)))
    else:
        b = cyc(list(range(1, m)))
        if len(b) < m:
            b = b + list(range(len(b), m))
    return a, b


def grig_level(n):
    if n == 1:
        return [[1, 0], [0, 1], [0, 1], [0, 1]]
    prev = grig_level(n - 1)
    half = 1 << (n - 1)
    size = 1 << n
    A = [0] * size
    B = [0] * size
    C = [0] * size
    D = [0] * size
    for x in range(size):
        bit = x // half
        y = x % half
        A[x] = (1 - bit) * half + y
        if bit == 0:
            B[x] = prev[0][y]
            C[x] = prev[0][y]
            D[x] = y
        else:
            B[x] = half + prev[2][y]
            C[x] = half + prev[3][y]
            D[x] = half + prev[1][y]
    return [A, B, C, D]


def hybrid_graph(d):
    n = d - 1
    N = 1 << n
    m = d + 4
    G = grig_level(n)
    V = N * m
    perms = []
    for g in G:
        p = [0] * V
        for i in range(N):
            base = i * m
            nb = g[i] * m
            for j in range(m):
                p[base + j] = nb + j
        perms.append(p)
    am, bm = alt_gen(m)
    la = [0] * V
    lb = [0] * V
    for i in range(N):
        base = i * m
        for j in range(m):
            la[base + j] = am[j] if i == 0 else j
            lb[base + j] = bm[j] if i == 0 else j
    perms.append(la)
    perms.append(lb)
    return V, perms


def growth(perms, rmax):
    V = len(perms[0])
    inv = []
    for p in perms:
        q = [0] * V
        for i in range(V):
            q[p[i]] = i
        inv.append(q)
    dist = [-1] * V
    dist[0] = 0
    frontier = [0]
    balls = [1]
    seen = 1
    for r in range(1, rmax + 1):
        nxt = []
        for v in frontier:
            for p in perms:
                u = p[v]
                if dist[u] < 0:
                    dist[u] = r
                    nxt.append(u)
            for q in inv:
                u = q[v]
                if dist[u] < 0:
                    dist[u] = r
                    nxt.append(u)
        frontier = nxt
        seen += len(nxt)
        balls.append(seen)
        if not frontier:
            break
    return balls


def main():
    t0 = time.time()
    rows = []
    for d in range(4, DMAX + 1):
        td = time.time()
        V, perms = hybrid_graph(d)
        balls = growth(perms, RMAX)
        ratios = [None if r == 0 else balls[r] / balls[r - 1]
                  for r in range(len(balls))]
        rates = [None if r == 0 else math.log(balls[r]) / r
                 for r in range(len(balls))]
        rows.append(dict(d=d, m=d + 4, V=V, balls=balls,
                         ratios=ratios, rates=rates,
                         seconds=time.time() - td))
        marks = [r for r in (10, 20, 30, 40, 50) if r < len(balls)]
        print("d", d, "V", V,
              [(r, balls[r], round(ratios[r], 4)) for r in marks],
              "t", round(time.time() - td, 1), flush=True)
    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="hybrid_orbit_growth",
        description="orbit growth of A_{d+4} wr Gamma_{d-1}",
        Dmax=DMAX, Rmax=RMAX, wall_s=time.time() - t0, rows=rows,
        note="ratio decaying toward 1 is evidence for subexponential "
             "orbit growth; the growing-alternating-base stabilized "
             "near 1.199",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("d\tm\tV\tR\tball\tratio\n")
        for row in rows:
            for r, b in enumerate(row["balls"]):
                if r == 0:
                    fh.write("%d\t%d\t%d\t0\t%d\t\n"
                             % (row["d"], row["m"], row["V"], b))
                else:
                    fh.write("%d\t%d\t%d\t%d\t%d\t%.6f\n"
                             % (row["d"], row["m"], row["V"], r, b,
                                row["ratios"][r]))
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
