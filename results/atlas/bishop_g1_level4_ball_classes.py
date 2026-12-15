#!/usr/bin/env python3
"""Level-4 ball and cycle-type census for the G=1 Bishop-Schesler group.

The tree has 6^4 = 1296 points.  The generators are two Alt(6)
permutations for the top group and two for the lifted A, continued
from the level-3 script by the same recursive portrait: the lifted
generator follows the x-letters and applies a rooted Alt(6)
permutation at the letter after the first z.

The cycle type on 1296 points is a lower bound for the number of
conjugacy classes in the ball.  The point of the run is the
fixed-radius comparison with levels 2 and 3: if the type count at
fixed R grows with the level, the quotient-transfer principle turns
that growth into exponential conjugacy growth of the limit.

Usage: python3 bishop_g1_level4_ball_classes.py [RMAX] [CAP]
Outputs: bishop_g1_level4_ball_classes.json and .tsv.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone
from itertools import product

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "bishop_g1_level4_ball_classes.json")
TSV = os.path.join(HERE, "bishop_g1_level4_ball_classes.tsv")

D = 4
N1 = 6
N = N1 ** D
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 300000

O, X, Y, Z, P, Q = range(6)


def perm_from_cycles(n, cycles):
    p = list(range(n))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return p


def alt6_generators():
    a = perm_from_cycles(6, [[0, 1, 4]])
    b = perm_from_cycles(6, [[0, 1, 2, 3, 5]])
    return [a, b]


def act_lifted(level, coords, sigma):
    """Action of the lifted A generator on a D-level word."""
    if level == 0:
        return coords
    c = coords[0]
    if c == X:
        return (c,) + act_lifted(level - 1, coords[1:], sigma)
    if c == Z and level >= 2:
        return (c, sigma[coords[1]]) + coords[2:]
    return coords


def main():
    t0 = time.time()
    verts = list(product(range(N1), repeat=D))
    index = {v: i for i, v in enumerate(verts)}
    gs = alt6_generators()

    gens = []
    for tau in gs:
        p = np.empty(N, dtype=np.uint16)
        for v in verts:
            p[index[v]] = index[(tau[v[0]],) + v[1:]]
        gens.append(p)
    for sigma in gs:
        p = np.empty(N, dtype=np.uint16)
        for v in verts:
            p[index[v]] = index[act_lifted(D, v, sigma)]
        gens.append(p)
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint16))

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

    ident = np.arange(N, dtype=np.uint16)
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
        print("R=%d ball=%d types=%d new=%d time=%.2f"
              % (R, len(ball), len(types), new_types, time.time() - t0),
              flush=True)
        if capped or not nxt:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="bishop_g1_level4_ball_classes",
        model="G=1 Bishop-Schesler, level 4, 1296 points",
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
