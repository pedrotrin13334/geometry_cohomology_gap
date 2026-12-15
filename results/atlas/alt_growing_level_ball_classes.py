#!/usr/bin/env python3
"""Ball and cycle-type census for the growing alternating tower.

The tower is

    G_1 = A_{m_1},   G_d = A_{m_d} wr G_{d-1},

with m_d = d + 4, so G_1 = A_5, G_2 = A_6 wr A_5 (30 points),
G_3 = A_7 wr A_6 wr A_5 (210 points), G_4 = A_8 wr G_3 (1680
points).

The compatible two-generator recursion is the one recorded in
growing_alternating_base.md:

    x_1, y_1 generate A_{m_1},
    x_d = (a_d, 1, ..., 1) x_{d-1},
    y_d = (b_d, ..., b_d) y_{d-1},

where a_d, b_d are the explicit even generators of A_{m_d} checked
here: a_d = (0,1,2) and b_d = (0,1,...,m_d-1) for odd m_d, and
b_d = (0,1,...,m_d-1)(0,1) for even m_d.

A point of level d is a pair (u, k) with u a point of level d-1 and
k in {0,...,m_d-1}.  The recursion above acts on such pairs directly.

Outputs: alt_growing_level_<d>_ball_classes.json and .tsv.

Usage: python3 alt_growing_level_ball_classes.py D [RMAX] [CAP]
"""

import json
import os
import sys
import time
from datetime import datetime, timezone
from itertools import product

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

D = int(sys.argv[1]) if len(sys.argv) > 1 else 3
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 6
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 300000

# m_d = d + 4 for levels d = 1..D.
MS = {d: d + 4 for d in range(1, D + 1)}
N = 1
for d in range(1, D + 1):
    N *= MS[d]

OUT = os.path.join(HERE, "alt_growing_level%d_ball_classes.json" % D)
TSV = os.path.join(HERE, "alt_growing_level%d_ball_classes.tsv" % D)


def perm_from_cycles(n, cycles):
    p = list(range(n))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return p


def ad_generators(m):
    """Two even permutations generating A_m."""
    a = perm_from_cycles(m, [[0, 1, 2]])
    long_pts = list(range(m))
    if m % 2 == 0:
        # Long cycle times (0 1): even, still transitive.
        long_pts_perm = perm_from_cycles(m, [long_pts])
        swap = perm_from_cycles(m, [[0, 1]])
        b = [long_pts_perm[swap[i]] for i in range(m)]
    else:
        b = perm_from_cycles(m, [long_pts])
    return a, b


def build_points(d):
    """Points of level d, with index map, recursively."""
    if d == 1:
        pts = [(k,) for k in range(MS[1])]
        return pts, {p: i for i, p in enumerate(pts)}
    sub, sub_idx = build_points(d - 1)
    pts = []
    for u in sub:
        for k in range(MS[d]):
            pts.append(u + (k,))
    return pts, {p: i for i, p in enumerate(pts)}


def main():
    t0 = time.time()
    pts, idx = build_points(D)

    # Build the compatible generators x_d, y_d as permutations of level d
    # points, recursively.  A level-d point is (u, k) with u of level d-1.
    # x_d(u,k) = (x_{d-1}(u), a_d(k) if u == base else k)
    # y_d(u,k) = (y_{d-1}(u), b_d(k))
    # where base is the first point of level d-1.
    def build_gens(d):
        if d == 1:
            a, b = ad_generators(MS[1])
            n1 = MS[1]
            return list(a), list(b)
        px, py = build_gens(d - 1)
        sub_pts, _ = build_points(d - 1)
        base = sub_pts[0]
        a, b = ad_generators(MS[d])
        md = MS[d]
        nsub = len(sub_pts)
        X = [0] * (nsub * md)
        Y = [0] * (nsub * md)
        for ui, u in enumerate(sub_pts):
            for k in range(md):
                i = ui * md + k
                # top part moves u, base part acts at the first block
                X[i] = px[ui] * md + (a[k] if u == base else k)
                Y[i] = py[ui] * md + b[k]
        return X, Y

    gx, gy = build_gens(D)

    # Sanity: the two generators should be even permutations of N points
    # and generate a transitive group.  Transitivity is checked by orbit.
    def parity(p):
        seen = [False] * N
        par = 0
        for i in range(N):
            if not seen[i]:
                l = 0
                j = i
                while not seen[j]:
                    seen[j] = True
                    j = p[j]
                    l += 1
                if l % 2 == 0:
                    par ^= 1
        return par

    assert parity(gx) == 0 and parity(gy) == 0, "generators must be even"

    seen = {0}
    stack = [0]
    while stack:
        i = stack.pop()
        for p in (gx, gy):
            j = p[i]
            if j not in seen:
                seen.add(j)
                stack.append(j)
    assert len(seen) == N, "generators not transitive: %d/%d" % (len(seen), N)

    gens = [np.array(gx, dtype=np.uint32), np.array(gy, dtype=np.uint32)]
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint32))

    def cycle_type(p):
        seen = np.zeros(N, dtype=bool)
        lengths = []
        for i in range(N):
            if not seen[i]:
                j = i
                l = 0
                while not seen[j]:
                    seen[j] = True
                    j = p[j]
                    l += 1
                lengths.append(l)
        lengths.sort()
        return tuple(lengths)

    ident = np.arange(N, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    types = {cycle_type(ident)}
    rows = [dict(R=0, ball=1, types=1, new_types=1)]
    capped = False
    for R in range(1, RMAX + 1):
        nxt = []
        new_types = 0
        for x in frontier:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    t = cycle_type(y)
                    if t not in types:
                        types.add(t)
                        new_types += 1
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        rows.append(dict(R=R, ball=len(ball), types=len(types),
                         new_types=new_types))
        print("D=%d R=%d ball=%d types=%d new=%d time=%.2f"
              % (D, R, len(ball), len(types), new_types, time.time() - t0),
              flush=True)
        if capped or not nxt:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="alt_growing_level_ball_classes",
        model="growing alternating tower, level %d, %d points" % (D, N),
        degrees=[MS[d] for d in range(1, D + 1)],
        cap=CAP,
        capped=capped,
        rows=rows,
        wall_s=time.time() - t0,
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("R\tball\ttypes\tnew_types\n")
        for r in rows:
            fh.write("%d\t%d\t%d\t%d\n"
                     % (r["R"], r["ball"], r["types"], r["new_types"]))
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
