#!/usr/bin/env python3
"""Ball census for the class-poor wreath towers tw_{d,i}.

The tower is G_n = A wr G_{n-1} with a fixed transitive group A of
degree d.  The compatible generators are built by the recursion

    g_j^(1) = a_j,
    g_j^(lev)(u,k) = ( g_j^(lev-1)(u),
                       a_j(k) if u == base block else k ),

where a_j generate A and the top acts on the blocks.  These generate
the full G_n and are compatible across levels, so the ball is the
image of the infinite self-similar closure.

Usage: python3 tw_tower_ball_census.py GENS_FILE D LEVEL RMAX CAP
"""

import math
import sys
import time

import numpy as np

PATH = sys.argv[1]
D = int(sys.argv[2])
LEVEL = int(sys.argv[3])
RMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 8
CAP = int(sys.argv[5]) if len(sys.argv) > 5 else 200000


def build_level(gens, d, n):
    perms = [list(g) for g in gens]
    for lev in range(2, n + 1):
        prev = perms
        size = d ** (lev - 1)
        new = []
        for j in range(len(gens)):
            p = [0] * (size * d)
            for u in range(size):
                shift = prev[j][u] * d
                if u == 0:
                    for k in range(d):
                        p[u * d + k] = shift + gens[j][k]
                else:
                    for k in range(d):
                        p[u * d + k] = shift + k
            new.append(p)
        perms = new
    return perms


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
    gens = []
    for line in open(PATH):
        line = line.strip()
        if line:
            gens.append([int(x) - 1 for x in line.split(",")])
    perms = build_level(gens, D, LEVEL)
    N = D ** LEVEL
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
        print("%s d=%d lev=%d R=%d ball=%d types=%d maxfib=%d beta=%.3f "
              "h_type=%.3f margin=%.3f time=%.2f"
              % (PATH.split("/")[-1], D, LEVEL, R, len(ball), types, maxf,
                 beta, math.log(types) / R, beta - gmax,
                 time.time() - t0), flush=True)
        if capped or not nxt:
            break
    print("done capped=%s time=%.2f" % (capped, time.time() - t0))


if __name__ == "__main__":
    main()
