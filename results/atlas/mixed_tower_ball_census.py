#!/usr/bin/env python3
"""Ball census for a mixed tower with prescribed local generators.

Levels: G_1 = A_1, G_lev = A_lev wr G_{lev-1}.  Each line of each
generator file is a permutation of the local alphabet, 1-based, and
the same number of generators is used at every level.  The compatible
recursion is

    g_j^(lev)(u,k) = ( g_j^(lev-1)(u),
                       a_j(k) if u == base block else k ).

Usage: python3 mixed_tower_ball_census.py FILES RMAX CAP
  FILES is a comma-separated list, one generator file per level.
"""

import math
import sys
import time

import numpy as np

FILES = sys.argv[1].split(",")
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 200000


def read_gens(path):
    gens = []
    for line in open(path):
        line = line.strip()
        if line:
            gens.append([int(x) - 1 for x in line.split(",")])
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
    levels = [read_gens(f) for f in FILES]
    r = len(levels[0])
    for lev in levels:
        assert len(lev) == r, "generator count mismatch"
    perms = [list(g) for g in levels[0]]
    d_prev = len(levels[0][0])
    for lev in range(1, len(levels)):
        gens = levels[lev]
        d = len(gens[0])
        new = []
        for j in range(r):
            p = [0] * (d_prev * d)
            for u in range(d_prev):
                shift = perms[j][u] * d
                if u == 0:
                    for k in range(d):
                        p[u * d + k] = shift + gens[j][k]
                else:
                    for k in range(d):
                        p[u * d + k] = shift + k
            new.append(p)
        perms = new
        d_prev *= d
    N = d_prev
    garr = [np.array(p, dtype=np.uint32) for p in perms]
    for p in list(garr):
        garr.append(np.argsort(p).astype(np.uint32))

    ident = np.arange(N, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    hist = {}
    capped = False
    for R in range(1, RMAX + 1):
        nxt = []
        for x in frontier:
            for g in garr:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    t = cycle_type(list(y))
                    hist[t] = hist.get(t, 0) + 1
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        counts = list(hist.values())
        maxf = max(counts) if counts else 1
        types = len(hist) + 1
        beta = math.log(len(ball)) / R
        gmax = math.log(maxf) / R
        print("%s lev=%d N=%d R=%d ball=%d types=%d maxfib=%d beta=%.3f "
              "h_type=%.3f margin=%.3f time=%.2f"
              % (FILES[-1].split("/")[-1], len(FILES), N, R, len(ball),
                 types, maxf, beta, math.log(types) / R, beta - gmax,
                 time.time() - t0), flush=True)
        if capped or not nxt:
            break
    print("done capped=%s" % capped)


if __name__ == "__main__":
    main()
