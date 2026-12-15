#!/usr/bin/env python3
"""Distinct top-cycle lengths in the diagonal ball.

For g in W_D and its action on the level-D points, the top block
permutation is the action of g on Omega_{D-1}.  The decoration lemma
uses cycles of pairwise distinct lengths of this top permutation:
c such cycles give 2^c / prod(l_i) classes over the top class.

This script reports, over the ball of radius R,
  - the maximum number of distinct top-cycle lengths,
  - the distribution (how many ball elements have at least k),
for the diagonal R = 2D.

Usage: python3 alt_growing_cycle_lengths.py D [RMAX] [CAP]
"""

import sys
import time

import numpy as np

D = int(sys.argv[1]) if len(sys.argv) > 1 else 4
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 2 * D
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 200000

MS = {d: d + 4 for d in range(1, D + 1)}
N = 1
for d in range(1, D + 1):
    N *= MS[d]
M = MS[D]
NSUB = N // M


def perm_from_cycles(n, cycles):
    p = list(range(n))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return p


def ad_generators(m):
    a = perm_from_cycles(m, [[0, 1, 2]])
    if m % 2 == 0:
        long_perm = perm_from_cycles(m, [list(range(m))])
        swap = perm_from_cycles(m, [[0, 1]])
        b = [long_perm[swap[i]] for i in range(m)]
    else:
        b = perm_from_cycles(m, [list(range(m))])
    return a, b


def build_points(d):
    if d == 1:
        return [(k,) for k in range(MS[1])]
    sub = build_points(d - 1)
    return [u + (k,) for u in sub for k in range(MS[d])]


def build_gens(d):
    if d == 1:
        a, b = ad_generators(MS[1])
        return list(a), list(b)
    px, py = build_gens(d - 1)
    sub_pts = build_points(d - 1)
    base = sub_pts[0]
    a, b = ad_generators(MS[d])
    md = MS[d]
    nsub = len(sub_pts)
    X = [0] * (nsub * md)
    Y = [0] * (nsub * md)
    for ui, u in enumerate(sub_pts):
        for k in range(md):
            i = ui * md + k
            X[i] = px[ui] * md + (a[k] if u == base else k)
            Y[i] = py[ui] * md + b[k]
    return X, Y


def top_distinct_lengths(p):
    top = [p[u * M] // M for u in range(NSUB)]
    seen = [False] * NSUB
    lengths = set()
    for i in range(NSUB):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = top[j]
                l += 1
            lengths.add(l)
    return len(lengths)


def main():
    t0 = time.time()
    gx, gy = build_gens(D)
    gens = [np.array(gx, dtype=np.uint32), np.array(gy, dtype=np.uint32)]
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint32))

    ident = np.arange(N, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    best = top_distinct_lengths(list(ident))
    hist = {}
    rows = [dict(R=0, ball=1, max=best)]
    capped = False
    for R in range(1, RMAX + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    c = top_distinct_lengths(list(y))
                    hist[c] = hist.get(c, 0) + 1
                    if c > best:
                        best = c
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        rows.append(dict(R=R, ball=len(ball), max=best))
        print("D=%d R=%d ball=%d max_distinct=%d time=%.2f"
              % (D, R, len(ball), best, time.time() - t0), flush=True)
        if capped or not nxt:
            break
    print("histogram (distinct lengths: count):",
          sorted(hist.items())[-10:], flush=True)
    print("done D=%d capped=%s time=%.2f"
          % (D, capped, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
