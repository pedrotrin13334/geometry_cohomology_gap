#!/usr/bin/env python3
"""Word ball of the split-section contracting family at level 2.

The generators are

    x = (x_1, y_1, 1, ..., 1) alpha_2,
    y = (y_1, x_1, 1, ..., 1) beta_2,

with x_1 = (1,2,3) and y_1 = (1,...,5) generating A_5, alpha_2 a
3-cycle and beta_2 an m_2-cycle.  The first two branches carry the
previous generators in both orders, so every word splits between them.

The level-2 group is A_5 wr A_{m_2}.  The BFS counts distinct
permutations in the ball of radius N.  The free model is F_2, whose
ball has 1 + 2(3^N - 1) reduced words.

Outputs: contracting_split_ball.json and .tsv.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "contracting_split_ball.json")
TSV = os.path.join(HERE, "contracting_split_ball.tsv")

N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
M = int(sys.argv[2]) if len(sys.argv) > 2 else 7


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


def compose(p, q):
    return [p[q[i]] for i in range(len(p))]


def main():
    t0 = time.time()
    x1 = cycle_perm(5, [0, 1, 2])
    y1 = cycle_perm(5, list(range(5)))
    alpha = cycle_perm(M, [0, 1, 2])
    beta = cycle_perm(M, list(range(M)))

    def split_wreath(top, s0, s1):
        p = [0] * (M * 5)
        for i in range(M):
            for j in range(5):
                sec = s0 if i == 0 else s1 if i == 1 else list(range(5))
                p[i * 5 + j] = top[i] * 5 + sec[j]
        return p

    x = split_wreath(alpha, x1, y1)
    y = split_wreath(beta, y1, x1)
    gens = [x, invert(x), y, invert(y)]

    identity = list(range(M * 5))
    seen = {bytes(identity)}
    frontier = {bytes(identity)}
    balls = [1]
    ratios = [None]
    for r in range(1, N + 1):
        nxt = set()
        for p in frontier:
            pl = list(p)
            for g in gens:
                q = compose(g, pl)
                key = bytes(q)
                if key not in seen:
                    seen.add(key)
                    nxt.add(key)
        frontier = nxt
        balls.append(len(seen))
        ratios.append(len(seen) / balls[-2])
        free = 1 + 2 * (3 ** r - 1)
        print("N", r, "ball", len(seen), "free", free,
              "ratio", round(ratios[-1], 4), flush=True)
        if not frontier:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="contracting_split_ball",
        N=N, M=M, balls=balls, ratios=ratios,
        wall_s=time.time() - t0,
        note="split-section recursion x=(x1,y1,1...), y=(y1,x1,1...) "
             "at level 2, against the free group F_2",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("N\tball\tfree\tratio\n")
        for r, ball in enumerate(balls):
            free = 1 + 2 * (3 ** r - 1)
            fh.write("%d\t%d\t%d\t%s\n"
                     % (r, ball, free,
                        "" if r == 0 else "%.6f" % ratios[r]))
    print("final ball", balls[-1], "wall %.2f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
