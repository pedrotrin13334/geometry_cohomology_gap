#!/usr/bin/env python3
"""Recursive fibered tree orbit of the corrected Grigorchuk tower.

G_1 = D_8, G_d = G_{d-1} x_{C_2} (A_{m_d} wr C_2).

A vertex has coordinates

    (i_d, j_d, i_{d-1}, j_{d-1}, ..., i_1, k_1),

where i_t is the C_2 root at stage t, j_t is the A_{m_t} block, and
(i_1,k_1) is the bottom D_8 binary tree.

The four fixed generators are the Grigorchuk generators a,b,c,d,
lifted with the matching alternating base components:

    A,C : sign 1, base a_{m_t} in block 0
    B,D : sign 0, base b_{m_t} in both blocks

At the bottom they act by the standard D_8 tree action:
    a: root swap, leaf fixed
    b: root fixed, leaf swap
    c: root swap, leaf swap on branch 0 only
    d: root fixed, leaf swap on branch 1 only

Outputs: grigorchuk_tower_orbit.json and .tsv.
"""

import json
import os
import random
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "grigorchuk_tower_orbit.json")
TSV = os.path.join(HERE, "grigorchuk_tower_orbit.tsv")

D = int(sys.argv[1]) if len(sys.argv) > 1 else 3
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 60
M = int(sys.argv[3]) if len(sys.argv) > 3 else 5
MODE = sys.argv[4] if len(sys.argv) > 4 else 'zero'


def cycle_perm(n, cyc):
    p = list(range(n))
    for a, b in zip(cyc, cyc[1:] + cyc[:1]):
        p[a] = b
    return p


def invert(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return q


def main():
    t0 = time.time()
    # Base permutations for stages 2..D.
    a = [None] * (D + 1)
    b = [None] * (D + 1)
    ai = [None] * (D + 1)
    bi = [None] * (D + 1)
    m = [0] * (D + 1)
    for t in range(2, D + 1):
        m[t] = M
        a[t] = cycle_perm(M, [0, 1, 2])
        b[t] = cycle_perm(M, list(range(M)))
        ai[t] = invert(a[t])
        bi[t] = invert(b[t])

    def apply(stage, v, gen):
        """Apply generator A,B,C,D or inverse a,b,c,d at a stage."""
        if stage == 1:
            i, k = v[0], v[1]
            if gen == 'A':
                return (1 - i, k)
            if gen == 'a':
                return (1 - i, k)
            if gen == 'B':
                return (i, 1 - k)
            if gen == 'b':
                return (i, 1 - k)
            if gen == 'C':
                return (1 - i, 1 - k if i == 0 else k)
            if gen == 'c':
                return (1 - i, 1 - k if i == 1 else k)
            if gen == 'D':
                return (i, k if i == 0 else 1 - k)
            if gen == 'd':
                return (i, k if i == 0 else 1 - k)
            raise ValueError(gen)
        i, j = v[0], v[1]
        rest = v[2:]
        if gen in ('A', 'a', 'C', 'c'):
            ni = 1 - i
        else:
            ni = i
        if gen in ('A', 'a', 'C', 'c'):
            nj = (a[stage][j] if gen in ('A', 'C') else ai[stage][j]) \
                if i == 0 else j
        else:
            nj = b[stage][j] if gen in ('B', 'D') else bi[stage][j]
        nrest = apply(stage - 1, rest, gen)
        return (ni, nj) + nrest

    def apply_top(v, gen):
        return apply(D, v, gen)

    gens = ('A', 'a', 'B', 'b', 'C', 'c', 'D', 'd')
    if MODE == 'random':
        rng = random.Random(1000 + D)
        vals = []
        for pos in range(2 * D):
            stage = D - pos // 2
            if pos % 2 == 1 and stage >= 2:
                vals.append(rng.randrange(M))
            else:
                vals.append(rng.randrange(2))
        start = tuple(vals)
    else:
        start = tuple([0] * (2 * D))
    seen = {start}
    frontier = {start}
    print("start", start, flush=True)
    balls = [1]
    ratios = [None]
    for r in range(1, RMAX + 1):
        nxt = set()
        for v in frontier:
            for g in gens:
                u = apply_top(v, g)
                if u not in seen:
                    seen.add(u)
                    nxt.add(u)
        frontier = nxt
        balls.append(len(seen))
        ratios.append(len(seen) / balls[-2])
        if r % 5 == 0 or r == RMAX or not frontier:
            print("D", D, "R", r, "orbit", len(seen),
                  "ratio", round(ratios[-1], 4), flush=True)
        if not frontier:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="grigorchuk_tower_orbit",
        stages=D, m=M, Rmax=RMAX, mode=MODE, start=list(start),
        balls=balls, ratios=ratios, wall_s=time.time() - t0,
        note="recursive fibered tree orbit of the corrected tower",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("R\torbit\tratio\n")
        for r, ball in enumerate(balls):
            fh.write("%d\t%d\t%s\n"
                     % (r, ball, "" if r == 0 else "%.6f" % ratios[r]))
    print("final orbit", balls[-1], "wall %.2f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
