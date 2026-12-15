#!/usr/bin/env python3
"""Ball census for a named family from an exported level action.

Reads a text file with one generator per line, each line a
comma-separated list of 1-based images of the level-m permutation.
BFS the ball with the generators and inverses, histogram the cycle
types, and report

  beta      = log(ball)/R
  h_type    = log(types)/R
  gamma_max = log(max cycle-type fiber)/R
  margin    = beta - gamma_max

Usage: python3 named_family_ball_census.py FILE [RMAX] [CAP]
"""

import math
import sys
import time

import numpy as np

PATH = sys.argv[1]
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 200000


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
    lines = [l.strip() for l in open(PATH) if l.strip()]
    gens = [np.array([int(x) - 1 for x in l.split(",")], dtype=np.uint32)
            for l in lines]
    N = len(gens[0])
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint32))

    ident = np.arange(N, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    hist = {}
    capped = False
    rows = []
    for R in range(1, RMAX + 1):
        nxt = []
        for x in frontier:
            for g in gens:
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
        rows.append((R, len(ball), len(hist) + 1, maxf))
        beta = math.log(len(ball)) / R
        htype = math.log(len(hist) + 1) / R
        gmax = math.log(maxf) / R
        print("%s R=%d ball=%d types=%d maxfib=%d beta=%.3f h_type=%.3f "
              "gmax=%.3f margin=%.3f time=%.2f"
              % (PATH.split("/")[-1], R, len(ball), len(hist) + 1, maxf,
                 beta, htype, gmax, beta - gmax, time.time() - t0),
              flush=True)
        if capped or not nxt:
            break
    print("done capped=%s time=%.2f" % (capped, time.time() - t0))


if __name__ == "__main__":
    main()
