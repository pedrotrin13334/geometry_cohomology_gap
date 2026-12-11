#!/usr/bin/env python3
"""Ball and cycle-type census for the G=1 Bishop-Schesler group.

The group has A = Alt(6) and B_l = Alt(6) at every level.  We use the
level-2 action on the 36-point tree X_1 x X_2, with the six letters
labelled o,x,y,z,p,q and the H-generator acting on the second
coordinate at the z-letter.  The generating set is two Alt(6)
permutations for the top group and two for the lifted A.

The cycle type on 36 points is a lower bound for the number of
conjugacy classes in the ball.  The computation is a diagnostic for the
growth regime.

Outputs: bishop_g1_ball_classes.json and .tsv.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "bishop_g1_ball_classes.json")
TSV = os.path.join(HERE, "bishop_g1_ball_classes.tsv")

N1 = 6
N2 = 6
N = N1 * N2
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 300000

# Six letters: o=0, x=1, y=2, z=3, p=4, q=5.
Z = 3


def perm_from_cycles(n, cycles):
    p = list(range(n))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return p


def alt6_generators():
    # Two even permutations generating Alt(6): a 3-cycle and a 5-cycle
    # with overlapping support.
    a = perm_from_cycles(6, [[0, 1, 4]])
    b = perm_from_cycles(6, [[0, 1, 2, 3, 5]])
    return [a, b]


def top_perm(tau):
    p = np.empty(N, dtype=np.uint16)
    for i in range(N1):
        for j in range(N2):
            p[i * N2 + j] = tau[i] * N2 + j
    return p


def lifted_perm(sigma):
    p = np.empty(N, dtype=np.uint16)
    for i in range(N1):
        for j in range(N2):
            if i == Z:
                p[i * N2 + j] = i * N2 + sigma[j]
            else:
                p[i * N2 + j] = i * N2 + j
    return p


def cycle_type(p):
    n = len(p)
    seen = np.zeros(n, dtype=bool)
    lengths = []
    for i in range(n):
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


def main():
    t0 = time.time()
    gs = alt6_generators()
    gens = []
    for tau in gs:
        gens.append(top_perm(tau))
    for sigma in gs:
        gens.append(lifted_perm(sigma))
    # Inverses.
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint16))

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
        source="bishop_g1_ball_classes",
        model="G=1 Bishop-Schesler, level 2, 36 points",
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
