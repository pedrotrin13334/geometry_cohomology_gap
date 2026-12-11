#!/usr/bin/env python3
"""Orbit growth of the A5-fibered growing-alternating-base family.

The finite-level tree has level degrees

    5, m_d, 5, m_{d-1}, ..., 5, m_2, 5.

The generators act by the fibered recursion

    x_t = (x_{t-1}, (a_t, 1, 1, 1, 1), t1),
    y_t = (y_{t-1}, (b_t, ..., b_t), t2),

where t1 = (1,2,3) and t2 = (1,2,3,4,5) generate A_5, and a_t, b_t
generate A_{m_t}.  The root permutation is the fixed A_5 image of the
top generator, and the deeper action is diagonal.

A vertex is a tuple of length 2d-1.  The ball is the orbit of the zero
vertex under x_d, y_d and their inverses.

Outputs: fiber_product_orbit.json and .tsv.
"""

import json
import math
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "fiber_product_orbit.json")
TSV = os.path.join(HERE, "fiber_product_orbit.tsv")

D = int(sys.argv[1]) if len(sys.argv) > 1 else 4
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 40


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
    # 0-based top permutations of A_5.
    t1 = cycle_perm(5, [0, 1, 2])
    t2 = cycle_perm(5, [0, 1, 2, 3, 4])
    t1i = invert(t1)
    t2i = invert(t2)

    # Base generators for stages 2..D: m_t = 2t+1 (odd).
    a = [None] * (D + 1)
    b = [None] * (D + 1)
    ai = [None] * (D + 1)
    bi = [None] * (D + 1)
    m = [0] * (D + 1)
    for t in range(2, D + 1):
        m[t] = 2 * t + 1
        a[t] = cycle_perm(m[t], [0, 1, 2])
        b[t] = cycle_perm(m[t], list(range(m[t])))
        ai[t] = invert(a[t])
        bi[t] = invert(b[t])
    print("degrees", [m[t] for t in range(2, D + 1)],
          "depth", 2 * D - 1, flush=True)

    def apply(stage, v, which):
        """Apply x (which='x') or y (which='y') at a stage."""
        if stage == 1:
            if which == 'x':
                return (t1[v[0]],) + tuple(v[1:])
            return (t2[v[0]],) + tuple(v[1:])
        c1, c2 = v[0], v[1]
        if which == 'x':
            nc1 = t1[c1]
            nc2 = a[stage][c2] if c1 == 0 else c2
        elif which == 'xi':
            nc1 = t1i[c1]
            nc2 = ai[stage][c2] if c1 == 0 else c2
        elif which == 'y':
            nc1 = t2[c1]
            nc2 = b[stage][c2]
        else:  # yi
            nc1 = t2i[c1]
            nc2 = bi[stage][c2]
        rest = apply(stage - 1, v[2:], which)
        return (nc1, nc2) + rest

    def apply_top(v, which):
        return apply(D, v, which)

    zero = tuple([0] * (2 * D - 1))
    seen = {zero}
    frontier = {zero}
    balls = [1]
    ratios = [None]
    for r in range(1, RMAX + 1):
        nxt = set()
        for v in frontier:
            for which in ('x', 'xi', 'y', 'yi'):
                u = apply_top(v, which)
                if u not in seen:
                    seen.add(u)
                    nxt.add(u)
        frontier = nxt
        balls.append(len(seen))
        ratios.append(None if r == 0 else len(seen) / balls[-2])
        if r % 5 == 0 or r == RMAX or not frontier:
            print("R", r, "ball", len(seen),
                  "ratio", None if ratios[-1] is None
                  else round(ratios[-1], 4), flush=True)
        if not frontier:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="fiber_product_orbit",
        D=D, Rmax=RMAX, degrees=[m[t] for t in range(2, D + 1)],
        balls=balls, ratios=ratios, wall_s=time.time() - t0,
        note="orbit of the zero vertex in the A5-fibered family",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("R\tball\tratio\n")
        for r, ball in enumerate(balls):
            fh.write("%d\t%d\t%s\n"
                     % (r, ball, "" if r == 0 else "%.6f" % ratios[r]))
    print("wrote", OUT, "wall %.2f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
