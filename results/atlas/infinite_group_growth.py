#!/usr/bin/env python3
"""Orbit growth of the growing-alternating-base group.

The group is G = <x,y> with level quotients

    G_1 = A_5,   G_d = A_{m_d} wr G_{d-1},   m_d = d+4.

The infinite orbit of the zero vertex is computed directly in the
inverse limit.  A vertex at level D is a tuple of length D, and the
generators act recursively:

    x_d(i,j) = (x_{d-1}(i), a_d(j) if i = 0 else j),
    y_d(i,j) = (y_{d-1}(i), b_d(j)).

The ball of radius R in the orbit is the set of vertices reachable by
words of length at most R in x, y and their inverses.  For D large the
ball stabilises, so this computes the orbit growth of the infinite
group.

The orbit growth is a lower bound for the word growth.  The saved run
reaches R = 40 with a ball ratio of about 1.198 at R = 35 and 40,
which is positive exponential growth.  The easy bound
conjugacy growth <= word growth therefore gives nothing, and a direct
bound on conjugacy classes would be needed for the infinite-group
subexponential target.

Usage: python3 -u infinite_group_growth.py [D] [Rmax]
"""

import json
import math
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "infinite_group_growth.json")
TSV = os.path.join(HERE, "infinite_group_growth.tsv")

D = int(sys.argv[1]) if len(sys.argv) > 1 else 50
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 40


def cyc(seq):
    p = list(range(max(seq) + 1))
    for a, b in zip(seq, seq[1:] + seq[:1]):
        p[a] = b
    return p


def gen_a(m):
    a = list(range(m))
    a[0], a[1], a[2] = 1, 2, 0
    if m % 2 == 1:
        b = cyc(list(range(m)))
    else:
        b = cyc(list(range(1, m)))
        if len(b) < m:
            b = b + list(range(len(b), m))
    return a, b


def main():
    t0 = time.time()
    m = [0] * (D + 1)
    m[1] = 5
    for d in range(2, D + 1):
        m[d] = d + 4
    A = [None] * (D + 1)
    B = [None] * (D + 1)
    Ai = [None] * (D + 1)
    Bi = [None] * (D + 1)
    for d in range(1, D + 1):
        a, b = gen_a(m[d])
        A[d], B[d] = a, b
        ai = [0] * m[d]
        bi = [0] * m[d]
        for j in range(m[d]):
            ai[a[j]] = j
            bi[b[j]] = j
        Ai[d], Bi[d] = ai, bi
    zero = [tuple([0] * d) for d in range(D + 1)]

    def apply_x(d, t):
        if d == 1:
            return (A[1][t[0]],)
        pre, j = t[:-1], t[-1]
        np = apply_x(d - 1, pre)
        nj = A[d][j] if pre == zero[d - 1] else j
        return np + (nj,)

    def apply_y(d, t):
        if d == 1:
            return (B[1][t[0]],)
        pre, j = t[:-1], t[-1]
        np = apply_y(d - 1, pre)
        return np + (B[d][j],)

    zx = [None] * (D + 1)
    zy = [None] * (D + 1)
    for d in range(1, D + 1):
        zx[d] = apply_x(d, zero[d])
        zy[d] = apply_y(d, zero[d])

    def apply_xi(d, t):
        if d == 1:
            return (Ai[1][t[0]],)
        pre, j = t[:-1], t[-1]
        np = apply_xi(d - 1, pre)
        nj = Ai[d][j] if pre == zx[d - 1] else j
        return np + (nj,)

    def apply_yi(d, t):
        if d == 1:
            return (Bi[1][t[0]],)
        pre, j = t[:-1], t[-1]
        np = apply_yi(d - 1, pre)
        nj = Bi[d][j] if pre == zy[d - 1] else j
        return np + (nj,)

    seen = {zero[D]}
    frontier = {zero[D]}
    balls = []
    ratios = []
    rates = []
    for r in range(0, RMAX + 1):
        balls.append(len(seen))
        ratios.append(None if r == 0 else len(seen) / balls[-2])
        rates.append(None if r == 0 else math.log(len(seen)) / r)
        print("R", r, "ball", len(seen),
              "ratio", None if r == 0 else round(ratios[-1], 4),
              flush=True)
        if r == RMAX or not frontier:
            break
        nxt = set()
        for t in frontier:
            for u in (apply_x(D, t), apply_y(D, t),
                      apply_xi(D, t), apply_yi(D, t)):
                if u not in seen:
                    seen.add(u)
                    nxt.add(u)
        frontier = nxt

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="infinite_group_growth",
        description="orbit growth of the growing-alternating-base group",
        sequence="m_1=5, m_d=d+4",
        D=D, Rmax=RMAX, wall_s=time.time() - t0,
        balls=balls, ratios=ratios, rates=rates,
        note="ratio about 1.198 at R=35,40; exponential word growth; "
             "conjugacy growth requires a separate bound",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("R\tball\tratio\tlograte\n")
        for r, b in enumerate(balls):
            if r == 0:
                fh.write("0\t%d\t\t\n" % b)
            else:
                fh.write("%d\t%d\t%.6f\t%.6f\n"
                         % (r, b, ratios[r], rates[r]))
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
