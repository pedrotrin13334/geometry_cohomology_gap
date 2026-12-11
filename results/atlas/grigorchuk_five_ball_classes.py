#!/usr/bin/env python3
"""Five-generator level-3 ball and cycle-type census.

The group is the full level-3 fiber product of order 103,680,000.  The
five generators are A,B,C,D and the kernel generator W0.  The BFS uses
the symmetric closure.  For each radius it records the ball size and
the number of distinct cycle types on the 400-point tree.  The cycle
type is a coarse invariant, so its count is a lower bound for the
number of G_3-conjugacy classes in the ball.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "grigorchuk_five_ball_classes.json")

D = 3
M = 5
N = 2 * M * 2 * M * 2 * 2
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 300000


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


def build_generators():
    a = [None] * (D + 1)
    b = [None] * (D + 1)
    ai = [None] * (D + 1)
    bi = [None] * (D + 1)
    for t in range(2, D + 1):
        a[t] = cycle_perm(M, [0, 1, 2])
        b[t] = cycle_perm(M, list(range(M)))
        ai[t] = invert(a[t])
        bi[t] = invert(b[t])

    def apply(stage, v, gen):
        if stage == 1:
            i, k = v[0], v[1]
            return {'A': (1 - i, k), 'a': (1 - i, k),
                    'B': (i, 1 - k), 'b': (i, 1 - k),
                    'C': (1 - i, 1 - k if i == 0 else k),
                    'c': (1 - i, 1 - k if i == 1 else k),
                    'D': (i, k if i == 0 else 1 - k),
                    'd': (i, k if i == 0 else 1 - k)}[gen]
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
        return (ni, nj) + apply(stage - 1, rest, gen)

    verts = []
    for i3 in range(2):
        for j3 in range(M):
            for i2 in range(2):
                for j2 in range(M):
                    for i1 in range(2):
                        for k in range(2):
                            verts.append((i3, j3, i2, j2, i1, k))
    index = {v: i for i, v in enumerate(verts)}

    def kernel_perm(alpha0, alpha1):
        perm = [0] * N
        for v in verts:
            i3, j3, i2, j2, i1, k = v
            alpha = alpha0 if i3 == 0 else alpha1
            perm[index[v]] = index[(i3, alpha[j3], i2, j2, i1, k)]
        return perm

    gens = {}
    for g in ('A', 'B', 'C', 'D'):
        gens[g] = np.array([index[apply(D, v, g)] for v in verts],
                           dtype=np.uint16)
    gens['W'] = np.array(kernel_perm(a[2], list(range(M))),
                         dtype=np.uint16)
    # Inverses.
    for name in list(gens):
        gens[name + 'i'] = np.argsort(gens[name]).astype(np.uint16)
    return gens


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
    gens = build_generators()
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
            for g in gens.values():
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
        source="grigorchuk_five_ball_classes",
        generators="A,B,C,D,W0 and inverses",
        cap=CAP,
        capped=capped,
        rows=rows,
        wall_s=time.time() - t0,
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
