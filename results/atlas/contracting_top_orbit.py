#!/usr/bin/env python3
"""Orbit growth of the contracting alternating-top family.

The level group is G_d = G_{d-1} wr A_{m_d}, but the generators are
self-similar:

    x_t = (x_{t-1}, 1, ..., 1) alpha_t,
    y_t = (1, y_{t-1}, 1, ..., 1) beta_t,

with alpha_t = (1,2,3) and beta_t a cycle of length m_t (odd).  The
section of a word at a vertex is a word in the previous generators,
and the top permutations distribute the letters among the branches.

A vertex at depth D is a tuple of coordinates, one per level.  The
ball is the orbit of the zero vertex under x_D, y_D and inverses.

Outputs: contracting_top_orbit.json and .tsv.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "contracting_top_orbit.json")
TSV = os.path.join(HERE, "contracting_top_orbit.tsv")

D = int(sys.argv[1]) if len(sys.argv) > 1 else 4
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 60
CUSTOM = None
if len(sys.argv) > 3:
    CUSTOM = [int(x) for x in sys.argv[3].split(',')]
    if len(CUSTOM) != D:
        raise SystemExit("the degree list must have length D")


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
    m = [0] * (D + 1)
    alpha = [None] * (D + 1)
    beta = [None] * (D + 1)
    alphai = [None] * (D + 1)
    betai = [None] * (D + 1)
    for t in range(1, D + 1):
        m[t] = CUSTOM[t - 1] if CUSTOM else 2 * t + 3
        alpha[t] = cycle_perm(m[t], [0, 1, 2])
        beta[t] = cycle_perm(m[t], list(range(m[t])))
        alphai[t] = invert(alpha[t])
        betai[t] = invert(beta[t])

    def apply(stage, v, which):
        if stage == 0:
            return v
        i = v[0]
        rest = v[1:]
        if which == 'x':
            ni = alpha[stage][i]
            nrest = apply(stage - 1, rest, 'x') if i == 0 else rest
        elif which == 'xi':
            ni = alphai[stage][i]
            nrest = apply(stage - 1, rest, 'xi') if i == 0 else rest
        elif which == 'y':
            ni = beta[stage][i]
            nrest = apply(stage - 1, rest, 'y') if i == 1 else rest
        else:
            ni = betai[stage][i]
            nrest = apply(stage - 1, rest, 'yi') if i == 1 else rest
        return (ni,) + nrest

    zero = tuple([0] * D)
    seen = {zero}
    frontier = {zero}
    balls = [1]
    ratios = [None]
    for r in range(1, RMAX + 1):
        nxt = set()
        for v in frontier:
            for which in ('x', 'xi', 'y', 'yi'):
                u = apply(D, v, which)
                if u not in seen:
                    seen.add(u)
                    nxt.add(u)
        frontier = nxt
        balls.append(len(seen))
        ratios.append(len(seen) / balls[-2])
        if r % 5 == 0 or r == RMAX or not frontier:
            print("R", r, "ball", len(seen), "ratio", round(ratios[-1], 4),
                  flush=True)
        if not frontier:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="contracting_top_orbit",
        D=D, Rmax=RMAX, degrees=[m[t] for t in range(1, D + 1)],
        balls=balls, ratios=ratios, wall_s=time.time() - t0,
        note="orbit of the zero vertex in the contracting "
             "alternating-top family",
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
