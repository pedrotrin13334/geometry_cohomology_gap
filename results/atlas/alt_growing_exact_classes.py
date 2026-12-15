#!/usr/bin/env python3
"""Exact-class sampling in the diagonal ball of the alternating tower.

For W_3 = A_7 wr (A_6 wr A_5) acting on 210 points, an element g has
a top block permutation sigma on 30 points.  The pair

  ( class of sigma in A_6 wr S_5,
    wreath class data of g over A_7 wr S_30 )

is a conjugacy invariant of W_3: conjugacy in W_3 implies conjugacy
in the two larger wreath products, so distinct values give distinct
W_3-classes.  The A_6 and A_7 local products are classified exactly,
including the split classes ((5,1) for A_6, (7) for A_7) that the
cycle type alone does not see.

This gives a lower bound for the number of classes in the R-ball that
is strictly finer than the cycle-type count, and a better sampling
fraction kappa.  The full class number of W_3 is known from the
atlas: log k(W_3) = 0.194067 * log|W_3| with
|W_3| = 2520^30 * 360^5 * 60.

Usage: python3 alt_growing_exact_classes.py [RMAX] [CAP]
"""

import math
import sys
import time

import numpy as np

RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 200000

M1, M2, M3 = 5, 6, 7
N1 = M1
N2 = M1 * M2
N = N2 * M3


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


def sign_of_conjugator(p, m, split_type):
    """Sign of a conjugator from p to a canonical representative.

    Called for the split types: (5,) in A_5, (5,1) in A_6, (7,) in A_7.
    """
    h = [None] * m
    if split_type == (5,):
        cyc = []
        j = 0
        while True:
            cyc.append(j)
            j = p[j]
            if j == 0:
                break
        for i, v in enumerate(cyc):
            h[v] = i
    elif split_type == (1, 5):
        # the 5-cycle of p, mapped to 0..4 in order; fixed point to 5
        cyc = None
        for c in cycles_of(p, m):
            if len(c) == 5:
                cyc = c
                break
        if cyc is None:
            return 0
        for i, v in enumerate(cyc):
            h[v] = i
        fixed = [i for i in range(m) if h[i] is None]
        h[fixed[0]] = 5
    elif split_type == (7,):
        cyc = list(range(m))  # p is a 7-cycle; start at 0
        # reorder as the cycle of p from 0
        cyc = []
        j = 0
        while True:
            cyc.append(j)
            j = p[j]
            if j == 0:
                break
        for i, v in enumerate(cyc):
            h[v] = i
    else:
        return 0
    return parity(h)


def local_class(p, m):
    """Exact A_m conjugacy class: cycle type plus split parity."""
    ct = cycle_type(p, m)
    if m == 5 and ct == (5,):
        return (ct, sign_of_conjugator(p, m, ct))
    if m == 6 and ct == (1, 5):
        return (ct, sign_of_conjugator(p, m, ct))
    if m == 7 and ct == (7,):
        return (ct, sign_of_conjugator(p, m, ct))
    return (ct, 0)


def compose(a, b):
    return [a[b[i]] for i in range(len(b))]


def wreath_data(p, dims):
    """Recursive exact wreath data over the full symmetric top.

    Returns (top_class_data, cycle_product_data) where top_class_data
    is the exact class data of the top permutation in the lower
    wreath product, and cycle_product_data is the multiset of
    (cycle length, exact local class of the product).
    """
    if len(dims) == 1:
        m = dims[0]
        return (local_class(p, m), ())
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
    sub_top, _ = wreath_data(top, dims[1:])
    return (sub_top, tuple(data))


def block_of_30(p):
    """The level-2 block permutation and A_6 sections of a 30-point perm."""
    m = M2
    nsub = N2 // m
    top = [p[b * m] // m for b in range(nsub)]
    secs = []
    for b in range(nsub):
        base = b * m
        blk = top[b]
        secs.append([(p[base + k] - blk * m) for k in range(m)])
    return top, secs


def top2_class(sigma30):
    """Exact class data of sigma30 in A_6 wr S_5."""
    top, secs = block_of_30(sigma30)
    data = []
    for cyc in cycles_of(top, M1):
        prod = list(range(M2))
        for b in cyc:
            prod = compose(secs[b], prod)
        data.append((len(cyc), local_class(prod, M2)))
    data.sort()
    return (local_class(top, M1), tuple(data))


def exact_invariant(g):
    m = M3
    nsub = N // m
    sigma = [g[u * m] // m for u in range(nsub)]
    _, data7 = wreath_data(g, [M3, M2, M1])
    return (top2_class(sigma), data7)


def build_gens3():
    # level-1 and level-2 generators
    a1, b1 = alt_gens(M1)
    a2, b2 = alt_gens(M2)
    # level-2 points (x1,x2), index x1*M2+x2
    X2 = [0] * N2
    Y2 = [0] * N2
    for x1 in range(M1):
        for x2 in range(M2):
            i = x1 * M2 + x2
            X2[i] = a1[x1] * M2 + (a2[x2] if x1 == 0 else x2)
            Y2[i] = b1[x1] * M2 + b2[x2]
    a3, b3 = alt_gens(M3)
    X3 = [0] * N
    Y3 = [0] * N
    for u in range(N2):
        for k in range(M3):
            i = u * M3 + k
            X3[i] = X2[u] * M3 + (a3[k] if u == 0 else k)
            Y3[i] = Y2[u] * M3 + b3[k]
    return X3, Y3


def main():
    t0 = time.time()
    gx, gy = build_gens3()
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
        print("R=%d ball=%d exact_invariants=%d cycle_types=%d time=%.2f"
              % (R, len(ball), len(invs), len(types),
                 time.time() - t0), flush=True)
        if capped or not nxt:
            break

    log_order = 30 * math.log(2520) + 5 * math.log(360) + math.log(60)
    log_k = 0.194067 * log_order
    class_rate = log_k / 3.0
    R = rows[-1]["R"]
    inv = rows[-1]["exact_invariants"]
    h_type = math.log(inv) / R
    kappa = math.log(inv) / log_k
    print("log|W_3|=%.3f log k(W_3)=%.3f class_rate=%.3f"
          % (log_order, log_k, class_rate), flush=True)
    print("R=%d exact lower bound=%d h_type=%.4f kappa=%.4f"
          % (R, inv, h_type, kappa), flush=True)

    import json
    data = dict(
        source="alt_growing_exact_classes",
        model="W_3 = A_7 wr A_6 wr A_5, 210 points, compatible generators",
        log_order=log_order,
        log_k=log_k,
        class_rate_per_level=class_rate,
        kappa_final=kappa,
        rows=rows,
    )
    with open("alt_growing_exact_classes.json", "w") as fh:
        json.dump(data, fh, indent=1)
    with open("alt_growing_exact_classes.tsv", "w") as fh:
        fh.write("R\tball\texact_invariants\tcycle_types\n")
        for r in rows:
            fh.write("%d\t%d\t%d\t%d\n"
                     % (r["R"], r["ball"], r["exact_invariants"],
                        r["cycle_types"]))
    print("wrote alt_growing_exact_classes.json and .tsv", flush=True)


if __name__ == "__main__":
    main()
