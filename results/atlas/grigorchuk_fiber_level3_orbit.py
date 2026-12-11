#!/usr/bin/env python3
"""Level-3 orbit of the corrected Grigorchuk-fibered tower.

G_2 = D_8 x_{C_2} (A_5 wr C_2) acts on 4 x 10 = 40 points.
G_3 = G_2 x_{C_2} (A_5 wr C_2) acts on 40 x 10 = 400 points.

The generators are the four matched lifts

    ((a,x), h1), ((b,y), h2), ((c,x), h1), ((d,y), h2),

where a,b,c,d are the Grigorchuk D_8 generators, x,y generate
A_5 wr C_2, and h1,h2 are the same two generators on the new layer.

The script computes the orbit of the zero vertex under the generators
and their inverses.  This is a finite level-3 orbit, not an asymptotic
growth curve.

Outputs: grigorchuk_fiber_level3_orbit.json.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "grigorchuk_fiber_level3_orbit.json")


def invert(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return q


def compose(p, q):
    return [p[q[i]] for i in range(len(p))]


def product_perm(g, h):
    """Permutation on the product set, point (u,v) at u*len(h)+v."""
    nh = len(h)
    p = [0] * (len(g) * nh)
    for u in range(len(g)):
        for v in range(nh):
            p[u * nh + v] = g[u] * nh + h[v]
    return p


def main():
    t0 = time.time()
    # Grigorchuk D_8 on the binary tree of depth 2, points (k,l).
    a = [2, 3, 0, 1]      # root swap, sections (1,1)
    b = [1, 0, 3, 2]      # root identity, sections (tau,tau)
    c = [3, 2, 0, 1]      # root swap, sections (tau,1)
    d = [0, 1, 3, 2]      # root identity, sections (1,tau)

    # A_5 wr C_2 on 10 points, blocks 0..4 and 5..9.
    def cyc(n, seq):
        p = list(range(n))
        for x, y in zip(seq, seq[1:] + seq[:1]):
            p[x] = y
        return p

    a5 = cyc(5, [0, 1, 2])
    b5 = cyc(5, list(range(5)))
    t = [5, 6, 7, 8, 9, 0, 1, 2, 3, 4]
    x = [t[a5[i]] if i < 5 else t[i] for i in range(10)]
    y = [b5[i % 5] + (0 if i < 5 else 5) for i in range(10)]

    # G_2 generators on 40 points.
    g2 = [product_perm(a, x), product_perm(b, y),
          product_perm(c, x), product_perm(d, y)]

    # G_3 generators on 40 x 10 = 400 points.
    h1, h2 = x, y
    gens = []
    for g, h in ((g2[0], h1), (g2[1], h2),
                 (g2[2], h1), (g2[3], h2)):
        gens.append(product_perm(g, h))
    gens += [invert(p) for p in gens]

    n = 400
    zero = 0
    seen = {zero}
    frontier = {zero}
    for r in range(1, 101):
        nxt = set()
        for v in frontier:
            for g in gens:
                u = g[v]
                if u not in seen:
                    seen.add(u)
                    nxt.add(u)
        frontier = nxt
        if r % 5 == 0 or not frontier:
            print("R", r, "orbit", len(seen), flush=True)
        if not frontier:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="grigorchuk_fiber_level3_orbit",
        level=3, degree=n, orbit=len(seen),
        wall_s=time.time() - t0,
        note="zero-vertex orbit on the product action of the corrected "
             "level-3 fiber product",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    print("orbit", len(seen), "of", n,
          "wall %.2f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
