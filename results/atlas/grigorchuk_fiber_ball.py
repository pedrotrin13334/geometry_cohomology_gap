#!/usr/bin/env python3
"""Word ball of the Grigorchuk-fibered level-3 group.

G = D_8 x_{C_2} (A_5 wr C_2), order 28,800.  The two matched
generators are (r,x) and (s,y), where r,s generate D_8 and x,y
generate A_5 wr C_2, with the same C_2 image.

The BFS counts distinct permutations on the disjoint union of the two
natural sets, 4 + 10 = 14 points.  The free-group ball is
1 + 2(3^N - 1).

Outputs: grigorchuk_fiber_ball.json and .tsv.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "grigorchuk_fiber_ball.json")
TSV = os.path.join(HERE, "grigorchuk_fiber_ball.tsv")

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20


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


def embed_perm(p, offset, total):
    q = list(range(total))
    for i, v in enumerate(p):
        q[offset + i] = offset + v
    return q


def main():
    t0 = time.time()
    # D_8 on 4 points: r a 4-cycle, s a double transposition.
    r4 = cycle_perm(4, [0, 1, 2, 3])
    s4 = [1, 0, 3, 2]
    # A_5 wr C_2 on 10 points, blocks 0..4 and 5..9.
    a5 = cycle_perm(5, [0, 1, 2])
    b5 = cycle_perm(5, list(range(5)))
    t = [5, 6, 7, 8, 9, 0, 1, 2, 3, 4]
    # x = base a5 in block 0, top t.
    x = [0] * 10
    for i in range(10):
        x[i] = t[i]
    for i in range(5):
        x[i] = t[a5[i]]
    # y = b5 in both blocks.
    y = [b5[i % 5] + (0 if i < 5 else 5) for i in range(10)]

    total = 14
    p1 = embed_perm(r4, 0, total)
    q1 = embed_perm(x, 4, total)
    p1 = compose(p1, q1)
    p2 = embed_perm(s4, 0, total)
    q2 = embed_perm(y, 4, total)
    p2 = compose(p2, q2)

    gens = [p1, invert(p1), p2, invert(p2)]
    identity = list(range(total))
    seen = {bytes(identity)}
    frontier = {bytes(identity)}
    balls = [1]
    ratios = [None]
    for n in range(1, N + 1):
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
        free = 1 + 2 * (3 ** n - 1)
        print("N", n, "ball", len(seen), "free", free,
              "ratio", round(ratios[-1], 4), flush=True)
        if not frontier or len(seen) >= 28800:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="grigorchuk_fiber_ball",
        N=N, order_expected=28800,
        balls=balls, ratios=ratios, wall_s=time.time() - t0,
        note="level-3 fiber product D_8 x_{C_2} (A_5 wr C_2), "
             "word ball with two matched generators",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("N\tball\tfree\tratio\n")
        for n, ball in enumerate(balls):
            free = 1 + 2 * (3 ** n - 1)
            fh.write("%d\t%d\t%d\t%s\n"
                     % (n, ball, free,
                        "" if n == 0 else "%.6f" % ratios[n]))
    print("final ball", balls[-1], "wall %.2f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
