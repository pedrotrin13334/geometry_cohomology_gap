#!/usr/bin/env python3
"""Exact-class sampling in the diagonal ball of the alternating tower, depth D.

Generalises alt_growing_exact_classes.py to W_D = A_{D+4} wr ... wr A_5.
The invariant is the recursive wreath class data over full symmetric
tops.  The classes of A_m that split in S_m are resolved at every
level: a class splits exactly when its cycle type consists of
distinct odd parts, and the split is distinguished by the sign of a
conjugator to a canonical representative.  Distinct invariant values
give distinct W_D-classes, and every W_D-class has a value.

Usage: python3 alt_growing_exact_classes_d.py D [RMAX] [CAP]
"""

import json
import math
import sys
import time

import numpy as np

D = int(sys.argv[1]) if len(sys.argv) > 1 else 4
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 2 * D
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 200000

MS = {d: d + 4 for d in range(1, D + 1)}
BUILD_DIMS = [MS[d] for d in range(1, D + 1)]
WDIMS = list(reversed(BUILD_DIMS))
N = 1
for m in BUILD_DIMS:
    N *= m


def perm_from_cycles(n, cycles):
    p = list(range(n))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return p


def alt_gens(m):
    a = perm_from_cycles(m, [[0, 1, 2]])
    if m % 2 == 0:
        long_perm = perm_from_cycles(m, [list(range(m))])
        swap = perm_from_cycles(m, [[0, 1]])
        b = [long_perm[swap[i]] for i in range(m)]
    else:
        b = perm_from_cycles(m, [list(range(m))])
    return a, b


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


def parity(p):
    seen = [False] * len(p)
    par = 0
    for i in range(len(p)):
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


def is_split_type(ct):
    """A conjugacy class of A_m splits in S_m exactly when its cycle
    type consists of distinct odd parts."""
    return all(l % 2 == 1 for l in ct) and len(set(ct)) == len(ct)


def split_parity(p, m, ct):
    """Parity of a conjugator from p to the canonical representative
    of its split type.  The cycles are laid out by decreasing length,
    each starting at its minimal point.  The canonical permutation is
    then the product of cycles (0..l1-1)(l1..l1+l2-1)..., which is
    even because every part is odd, and the parity of the conjugator
    distinguishes the two A_m-classes of the split S_m-class."""
    by_len = {}
    for c in cycles_of(p, m):
        by_len.setdefault(len(c), []).append(c)
    h = [None] * m
    pos = 0
    for lam in sorted(ct, reverse=True):
        for c in by_len[lam]:
            start = min(c)
            j = start
            while True:
                h[j] = pos
                pos += 1
                j = p[j]
                if j == start:
                    break
    return parity(h)


def local_class(p, m):
    ct = cycle_type(p, m)
    if is_split_type(ct):
        return (ct, split_parity(p, m, ct))
    return (ct, 0)


def compose(a, b):
    return [a[b[i]] for i in range(len(b))]


def wreath_data(p, dims):
    if len(dims) == 1:
        return local_class(p, dims[0])
    m = dims[0]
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
        data.append((len(cyc), local_class(prod, m)))
    data.sort()
    return (wreath_data(top, dims[1:]), tuple(data))


def exact_invariant(g):
    return wreath_data(g, WDIMS)


def build_points(d):
    if d == 1:
        return [(k,) for k in range(MS[1])]
    sub = build_points(d - 1)
    return [u + (k,) for u in sub for k in range(MS[d])]


def build_gens(d):
    if d == 1:
        a, b = alt_gens(MS[1])
        return list(a), list(b)
    px, py = build_gens(d - 1)
    sub_pts = build_points(d - 1)
    base = sub_pts[0]
    a, b = alt_gens(MS[d])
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


def main():
    t0 = time.time()
    gx, gy = build_gens(D)
    gens = [np.array(gx, dtype=np.uint32), np.array(gy, dtype=np.uint32)]
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint32))

    ident = np.arange(N, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    invs = {exact_invariant(list(ident))}
    types = {cycle_type(list(ident), N)}
    rows = [dict(R=0, ball=1, exact_invariants=1, cycle_types=1)]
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
                    yl = list(y)
                    invs.add(exact_invariant(yl))
                    types.add(cycle_type(yl, N))
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        rows.append(dict(R=R, ball=len(ball),
                         exact_invariants=len(invs),
                         cycle_types=len(types)))
        print("D=%d R=%d ball=%d exact_invariants=%d cycle_types=%d time=%.2f"
              % (D, R, len(ball), len(invs), len(types),
                 time.time() - t0), flush=True)
        if capped or not nxt:
            break

    # order and class number of W_D with m_d = d + 4
    log_order = 0.0
    nsub = 1
    for d in range(1, D + 1):
        log_order += nsub * math.log(math.factorial(MS[d]) // 2)
        nsub *= MS[d]
    alphas = {2: 0.257137, 3: 0.194067, 4: 0.172982}
    alpha = alphas.get(D)
    log_k = alpha * log_order if alpha is not None else None
    R = rows[-1]["R"]
    inv = rows[-1]["exact_invariants"]
    kappa = math.log(inv) / log_k if log_k else None
    print("log|W_%d|=%.3f alpha=%s log k=%s kappa=%s"
          % (D, log_order, alpha, log_k, kappa), flush=True)

    data = dict(
        source="alt_growing_exact_classes_d",
        model="W_%d with degrees %s, %d points"
              % (D, BUILD_DIMS, N),
        dims=BUILD_DIMS,
        log_order=log_order,
        alpha=alpha,
        log_k=log_k,
        kappa_final=kappa,
        rows=rows,
    )
    with open("alt_growing_exact_classes_d%d.json" % D, "w") as fh:
        json.dump(data, fh, indent=1)
    with open("alt_growing_exact_classes_d%d.tsv" % D, "w") as fh:
        fh.write("R\tball\texact_invariants\tcycle_types\n")
        for r in rows:
            fh.write("%d\t%d\t%d\t%d\n"
                     % (r["R"], r["ball"], r["exact_invariants"],
                        r["cycle_types"]))
    print("wrote outputs for D=%d" % D, flush=True)


if __name__ == "__main__":
    main()
