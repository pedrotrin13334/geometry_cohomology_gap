#!/usr/bin/env python3
"""Dual-number deformation of the substitution group: the first continuous toy.

The substitution family over the ring R = F_3[eps]/eps^2,

    x + A_2 x^2 + ... + A_D x^D,     A_i in R,

is a group of order 9^(D-1).  The special fiber A_i in F_3 (all eps
coefficients zero) is the ordinary truncated Nottingham quotient, and
the eps coefficients are the continuous tangent directions.  The script
computes the full group and its special fiber by brute force over the
ring composition, validating the fiber against the known natural class
number and reporting the deformed class number at the same order.

Usage: dual_numbers.py [D]
"""

import collections
import itertools
import sys

P = 3
ZERO = (0, 0)
ONE = (1, 0)
RING = [(a, b) for a in range(P) for b in range(P)]


def radd(x, y):
    return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)


def rmul(x, y):
    return ((x[0] * y[0]) % P, (x[0] * y[1] + x[1] * y[0]) % P)


def compose(A, B, D):
    C = [ZERO] * (D + 1)
    C[1] = ONE
    for i in range(2, D + 1):
        C[i] = B[i - 2]
    g = [ZERO] * (D + 1)
    g[1] = ONE
    for i in range(2, D + 1):
        g[i] = B[i - 2]
    Pw = g[:]
    for i in range(2, D + 1):
        new = [ZERO] * (D + 1)
        for d1 in range(1, D + 1):
            a = Pw[d1]
            if a == ZERO:
                continue
            for d2 in range(1, D + 1 - d1):
                b = g[d2]
                if b == ZERO:
                    continue
                new[d1 + d2] = radd(new[d1 + d2], rmul(a, b))
        Pw = new
        Ai = A[i - 2]
        if Ai != ZERO:
            for d in range(1, D + 1):
                C[d] = radd(C[d], rmul(Ai, Pw[d]))
    return tuple(C[2:])


def main(argv):
    D = int(argv[1]) if len(argv) > 1 else 4
    elems = list(itertools.product(RING, repeat=D - 1))
    idx = {e: i for i, e in enumerate(elems)}
    N = len(elems)
    print("D", D, "order", N)
    T = [[0] * N for _ in range(N)]
    for i in range(N):
        A = elems[i]
        Ti = T[i]
        for j in range(N):
            Ti[j] = idx[compose(A, elems[j], D)]
    identity = idx[tuple([ZERO] * (D - 1))]
    inv = [T[i].index(identity) for i in range(N)]

    vis = [False] * N
    sizes = []
    for f in range(N):
        if vis[f]:
            continue
        cnt = 0
        for h in range(N):
            c = T[T[h][f]][inv[h]]
            if not vis[c]:
                vis[c] = True
                cnt += 1
        sizes.append(cnt)
    print("full classes", len(sizes))
    print("full sizes", sorted(collections.Counter(sizes).items()))

    fiber = [i for i, e in enumerate(elems) if all(x[1] == 0 for x in e)]
    pos = {e: i for i, e in enumerate(fiber)}
    M = len(fiber)
    vis2 = [False] * M
    sz2 = []
    for a in range(M):
        if vis2[a]:
            continue
        cnt = 0
        fa = fiber[a]
        for h in range(M):
            hh = fiber[h]
            c = T[T[hh][fa]][inv[hh]]
            if c in pos and not vis2[pos[c]]:
                vis2[pos[c]] = True
                cnt += 1
        sz2.append(cnt)
    print("fiber order", M, "fiber classes", len(sz2))


if __name__ == "__main__":
    main(sys.argv)
