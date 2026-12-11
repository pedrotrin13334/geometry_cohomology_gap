#!/usr/bin/env python3
"""Diagonal tied orbit growth.

The finite level group is

    G_d = A_{m_d} x Gamma_{d-1},   m_d = 2^d,

with the alternating group acting diagonally: the same element in every
Grigorchuk block.  The base is a single copy of A_{m_d}, not the full
independent base A_{m_d}^N, so there is no lamplighter layer.  The
generators are the four lifted Grigorchuk generators and the two
diagonal alternating generators.

Usage: python3 -u diagonal_tied_growth.py [Dmax] [Rmax]
"""

import json
import math
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "diagonal_tied_growth.json")
TSV = os.path.join(HERE, "diagonal_tied_growth.tsv")

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 100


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


def diag_graph(d):
    n = d - 1
    N = 1 << n
    m = 1 << d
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
    da = [0] * V
    db = [0] * V
    for i in range(N):
        base = i * m
        for j in range(m):
            da[base + j] = base + am[j]
            db[base + j] = base + bm[j]
    perms.append(da)
    perms.append(db)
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
    for d in range(6, DMAX + 1):
        td = time.time()
        V, perms = diag_graph(d)
        balls = growth(perms, RMAX)
        ratios = [None if r == 0 else balls[r] / balls[r - 1]
                  for r in range(len(balls))]
        rows.append(dict(d=d, m=1 << d, V=V, balls=balls,
                         ratios=ratios, seconds=time.time() - td))
        marks = [r for r in (20, 40, 60, 80, 100) if r < len(balls)]
        print("d", d, "m", 1 << d, "V", V,
              [(r, balls[r], round(ratios[r], 5)) for r in marks],
              "t", round(time.time() - td, 1), flush=True)
    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="diagonal_tied_growth",
        description="diagonal tying A_{2^d} x Gamma_{d-1}",
        Dmax=DMAX, Rmax=RMAX, wall_s=time.time() - t0, rows=rows,
        note="diagonal base, no lamplighter; polynomial orbit growth; "
             "quotient exponent tends to zero",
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
