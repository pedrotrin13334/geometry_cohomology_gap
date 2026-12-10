#!/usr/bin/env python3
"""Conjugacy class data of the Nottingham quotient from the substitution law.

Elements are x + a_2 x^2 + ... + a_DEG x^DEG over F_3, encoded as base-3
vectors.  The group law is composition truncated at degree DEG.  The
script builds the full multiplication table, the inverses, and the
conjugacy class sizes.  This is the direct validation that the class
data used by the scans can be recovered from the substitution action,
without GAP's class algorithm.

Usage: symbolic_classes.py DEG
"""

import collections
import sys

P = 3
DEG = int(sys.argv[1])
M = DEG - 1
N = P ** M


def encode(a):
    idx = 0
    mul = 1
    for k in range(2, DEG + 1):
        idx += a[k] * mul
        mul *= P
    return idx


def digits(idx):
    a = [0] * (DEG + 1)
    a[1] = 1
    for k in range(2, DEG + 1):
        a[k] = idx % P
        idx //= P
    return a


def mul_poly(A, B):
    C = [0] * (DEG + 1)
    for i in range(1, DEG + 1):
        ai = A[i]
        if ai:
            for j in range(1, DEG + 1 - i):
                bj = B[j]
                if bj:
                    C[i + j] = (C[i + j] + ai * bj) % P
    return C


def compose(A, B):
    """Return A o B, truncated at degree DEG."""
    C = B[:]
    Pw = B[:]
    for i in range(2, DEG + 1):
        Pw = mul_poly(Pw, B)
        if A[i]:
            ai = A[i]
            for k in range(DEG + 1):
                C[k] = (C[k] + ai * Pw[k]) % P
    return C


def main():
    elems = [digits(i) for i in range(N)]
    # multiplication table T[i][j] = elems[i] o elems[j]
    T = [[0] * N for _ in range(N)]
    for i in range(N):
        A = elems[i]
        Ti = T[i]
        for j in range(N):
            Ti[j] = encode(compose(A, elems[j]))

    # inverses: inv[i] is the index with T[i][inv[i]] = 0
    inv = [T[i].index(0) for i in range(N)]

    # conjugacy classes by brute force: class(f) = { h f h^-1 : h }
    visited = [False] * N
    sizes = []
    for f in range(N):
        if visited[f]:
            continue
        # the orbit loop over all h gives the whole class
        cnt = 0
        for h in range(N):
            c = T[T[h][f]][inv[h]]
            if not visited[c]:
                visited[c] = True
                cnt += 1
        sizes.append(cnt)

    print("DEG", DEG, "order", N, "classes", len(sizes))
    print("class size multiset", sorted(collections.Counter(sizes).items()))
    print("centralizer size multiset",
          sorted(collections.Counter(N // s for s in sizes).items()))


if __name__ == "__main__":
    main()
