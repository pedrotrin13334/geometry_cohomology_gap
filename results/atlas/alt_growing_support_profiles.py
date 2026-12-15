#!/usr/bin/env python3
"""Support-profile census for the growing alternating tower.

For g in W_D acting on the product tree X_1 x ... x X_D, the section
at a vertex v is the induced map on the subtree below v after the
level action is factored out.  Conjugation transports sections:

    section_{h(v)}(h g h^{-1}) = h_v section_v(g) h_v^{-1},

so the set of vertices with nontrivial section is transported by h.
Hence the vector

    prof(g) = (number of nontrivial sections at depth 1,
               ... at depth D-1)

is a conjugacy invariant.  Distinct profiles give distinct classes,
so the profile count in a ball is a lower bound for its class count.

This is the support-invariant test for the radius-growth lemma.

Usage: python3 alt_growing_support_profiles.py D [RMAX] [CAP]
"""

import sys
import time

import numpy as np

D = int(sys.argv[1]) if len(sys.argv) > 1 else 3
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 6
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 200000

MS = {d: d + 4 for d in range(1, D + 1)}
DIMS = [MS[d] for d in range(1, D + 1)]
N = 1
for m in DIMS:
    N *= m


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


def support_profile(p, dims):
    """Counts of nontrivial sections at each tree depth 1..len(dims)-1."""
    depth = len(dims)
    if depth == 1:
        return ()
    m = dims[0]
    n = len(p) // m
    tau = [p[j * n] // n for j in range(m)]
    counts = [0] * (depth - 1)
    for j in range(m):
        base = j * n
        imgbase = tau[j] * n
        sec = [p[base + i] - imgbase for i in range(n)]
        if any(sec[i] != i for i in range(n)):
            counts[0] += 1
        sub = support_profile(sec, dims[1:])
        for k in range(len(sub)):
            counts[k + 1] += sub[k]
    return tuple(counts)


def main():
    t0 = time.time()
    gx, gy = build_gens(D)
    gens = [np.array(gx, dtype=np.uint32), np.array(gy, dtype=np.uint32)]
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint32))

    ident = np.arange(N, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    profiles = {support_profile(list(ident), DIMS)}
    rows = [dict(R=0, ball=1, profiles=1)]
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
                    profiles.add(support_profile(list(y), DIMS))
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        rows.append(dict(R=R, ball=len(ball), profiles=len(profiles)))
        print("D=%d R=%d ball=%d profiles=%d time=%.2f"
              % (D, R, len(ball), len(profiles), time.time() - t0),
              flush=True)
        if capped or not nxt:
            break
    print("done D=%d capped=%s time=%.2f"
          % (D, capped, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
