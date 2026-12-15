#!/usr/bin/env python3
"""Splitting test for the growing alternating tower.

For an element g of W_d = A_{m_d} wr W_{d-1} acting on the level-d
points, define the refined invariant recursively:

    inv_1(g) = cycle type of g on X_1,
    inv_d(g) = ( inv_{d-1}(top(g)),
                 sorted multiset over cycles C of top(g) of
                 ( |C|, cycle type of the product of the
                        A_{m_d}-sections around C ) ).

This is a conjugacy invariant: conjugacy in W_d permutes the cycles of
the top and conjugates the local products, so it preserves the data.
It is the cycle-type refinement of the wreath-product class formula.
Distinct invariants therefore give distinct conjugacy classes.

For each ball radius the script counts:
  - distinct refined invariants (a lower bound for classes in the ball),
  - distinct top invariants,
  - the fibre size over each top invariant (min, mean, max, and how
    many top invariants have fibre 1, 2, 3 or more).

The fibre sizes are the numerical form of the splitting lemma.

Usage: python3 alt_growing_splitting.py D [RMAX] [CAP]
"""

import sys
import time
from itertools import product

import numpy as np

D = int(sys.argv[1]) if len(sys.argv) > 1 else 3
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 6
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 300000

MS = {d: d + 4 for d in range(1, D + 1)}
N = 1
for d in range(1, D + 1):
    N *= MS[d]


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
        pts = [(k,) for k in range(MS[1])]
        return pts, {p: i for i, p in enumerate(pts)}
    sub, _ = build_points(d - 1)
    pts = []
    for u in sub:
        for k in range(MS[d]):
            pts.append(u + (k,))
    return pts, {p: i for i, p in enumerate(pts)}


def build_gens(d):
    if d == 1:
        a, b = ad_generators(MS[1])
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
            X[i] = px[ui] * md + (a[k] if u == base else k)
            Y[i] = py[ui] * md + b[k]
    return X, Y


def cycles_of(p, n):
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            cyc = []
            j = i
            while not seen[j]:
                seen[j] = True
                cyc.append(j)
                j = p[j]
            out.append(cyc)
    return out


def cycle_type(p, n):
    return tuple(sorted(len(c) for c in cycles_of(p, n)))


def compose(a, b):
    return [a[b[i]] for i in range(len(b))]


def inv(p, d):
    if d == 1:
        return (cycle_type(p, MS[1]),)
    m = MS[d]
    nsub = len(p) // m
    top = [p[u * m] // m for u in range(nsub)]
    secs = []
    for u in range(nsub):
        base = u * m
        blk = top[u]
        secs.append([(p[base + k] - blk * m) for k in range(m)])
    data = []
    for cyc in cycles_of(top, nsub):
        prod = list(range(m))
        for u in cyc:
            prod = compose(secs[u], prod)
        data.append((len(cyc), cycle_type(prod, m)))
    data.sort()
    return (inv(top, d - 1), tuple(data))


def main():
    t0 = time.time()
    gx, gy = build_gens(D)
    gens = [np.array(gx, dtype=np.uint32), np.array(gy, dtype=np.uint32)]
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint32))

    ident = np.arange(N, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    ident_list = list(ident)
    f0 = inv(ident_list, D)
    m0 = MS[D]
    nsub0 = N // m0
    top0 = [ident_list[u * m0] // m0 for u in range(nsub0)]
    ti0 = inv(top0, D - 1)
    full = {f0}
    top_invs = {ti0}
    fiber = {ti0: {f0}}
    rows = [dict(R=0, ball=1, full=1, top=1, mean=1,
                 min=1, max=1, one=1, two=0, three=0, more=0)]
    capped = False
    for R in range(1, RMAX + 1):
        nxt = []
        for x in frontier:
            xl = list(x)
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = y
                    nxt.append(y)
                    yl = list(y)
                    f = inv(yl, D)
                    full.add(f)
                    m = MS[D]
                    # top invariant of y: the block permutation
                    nsub = N // m
                    top = [yl[u * m] // m for u in range(nsub)]
                    t = inv(top, D - 1)
                    top_invs.add(t)
                    fiber.setdefault(t, set()).add(f)
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        sizes = [len(s) for s in fiber.values()]
        rows.append(dict(
            R=R, ball=len(ball), full=len(full), top=len(top_invs),
            mean=(sum(sizes) / len(sizes)) if sizes else 0,
            min=min(sizes) if sizes else 0,
            max=max(sizes) if sizes else 0,
            one=sum(1 for s in sizes if s == 1),
            two=sum(1 for s in sizes if s == 2),
            three=sum(1 for s in sizes if s == 3),
            more=sum(1 for s in sizes if s >= 4)))
        r = rows[-1]
        print("D=%d R=%d ball=%d full=%d top=%d fiber mean=%.2f min=%d max=%d "
              "[1:%d 2:%d 3:%d 4+:%d] time=%.2f"
              % (D, R, r["ball"], r["full"], r["top"], r["mean"], r["min"],
                 r["max"], r["one"], r["two"], r["three"], r["more"],
                 time.time() - t0), flush=True)
        if capped or not nxt:
            break

    print("done D=%d capped=%s time=%.2f"
          % (D, capped, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
