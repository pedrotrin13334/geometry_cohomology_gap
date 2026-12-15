#!/usr/bin/env python3
"""Growing-q Sz tower: Sz(8) at the top, Sz(32) below.

The Sz(32) action is built like the Sz(8) one, over
GF(32) = F_2[x]/(x^5+x^2+1) with Z = 2.  The ovoid has
32^2+1 = 1025 points.  A full class table for Sz(32) is out of
reach (order 32537600), so the local class function is the cycle
type on the 1025 points, which is still a conjugacy invariant and
keeps the transfer bound valid (it may merge classes, so the exact
counts are a lower bound).

Levels: [Sz8 with the full class table, Sz32 with the cycle-type
class function].  The point count is 65 * 1025 = 66625.
"""

import importlib.util
import math
import sys
from collections import Counter

import numpy as np

sys.argv = ['x', '6']
spec = importlib.util.spec_from_file_location(
    "sz", "sz_tower_census.py")
szmod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(szmod)
engine = szmod.engine


# GF(32): x^5 + x^2 + 1
E = 5
POLY_LOW = 0b00101  # x^2 + 1


def gf_mul(a, b):
    r = 0
    for i in range(E):
        if (b >> i) & 1:
            r ^= a << i
    for i in range(2 * E - 2, E - 1, -1):
        if (r >> i) & 1:
            r ^= (1 << i)
            r ^= POLY_LOW << (i - E)
    return r & ((1 << E) - 1)


def gf_pow(a, k):
    r = 1
    for _ in range(k):
        r = gf_mul(r, a)
    return r


def gf_inv(a):
    return gf_pow(a, 30)


def gf_add(a, b):
    return a ^ b


Z = 2
assert gf_pow(Z, 31) == 1 and all(gf_mul(x, gf_inv(x)) == 1 for x in range(1, 32))

one_plus_z = gf_add(1, Z)
# the matrix entry is 1 + Z + Z^RootInt(2q); RootInt(64) = 8 for q = 32
one_plus_z_zr = gf_add(one_plus_z, gf_pow(Z, 8))
M1 = [[1, 0, 0, 0],
      [1, 1, 0, 0],
      [one_plus_z, 1, 1, 0],
      [one_plus_z_zr, Z, 1, 1]]
M2 = [[0, 0, 0, 1],
      [0, 0, 1, 0],
      [0, 1, 0, 0],
      [1, 0, 0, 0]]


def ovoid_vec(a, b):
    return [gf_add(gf_add(gf_pow(a, 10), gf_mul(a, b)), gf_pow(b, 8)),
            b, a, 1]


def idx(a, b):
    return 1 + a * 32 + b


def matvec(M, v):
    return [gf_add(gf_add(gf_add(gf_mul(M[i][0], v[0]),
                                gf_mul(M[i][1], v[1])),
                          gf_mul(M[i][2], v[2])),
                    gf_mul(M[i][3], v[3]))
            for i in range(4)]


def perm_from_matrix(M):
    perm = [0] * 1025
    perm[0] = 0
    w = matvec(M, [1, 0, 0, 0])
    if w[3] != 0:
        inv = gf_inv(w[3])
        perm[0] = idx(gf_mul(w[2], inv), gf_mul(w[1], inv))
    for a in range(32):
        for b in range(32):
            w = matvec(M, ovoid_vec(a, b))
            if w[3] == 0:
                perm[idx(a, b)] = 0
            else:
                inv = gf_inv(w[3])
                perm[idx(a, b)] = idx(gf_mul(w[2], inv), gf_mul(w[1], inv))
    return tuple(perm)


def cycle_type(p, n):
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            out.append(l)
    out.sort()
    return tuple(out)


def main():
    s1 = perm_from_matrix(M1)
    s2 = perm_from_matrix(M2)
    for g in (s1, s2):
        assert sorted(g) == list(range(1025))
    # transitivity of the generated action on the ovoid
    seen = {0}
    front = [0]
    while front:
        nxt = []
        for x in front:
            for g in (s1, s2):
                y = g[x]
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        front = nxt
    print("Sz(32) ovoid orbit size %d of 1025" % len(seen), flush=True)

    sz32 = dict(m=1025, local_gens=[list(s1), list(s2)],
                pattern=['base', 'all'],
                class_fn=lambda P, m: cycle_type(P, 1025),
                name='Sz32')

    # Sz8 level with the full class table
    g1 = szmod.perm_from_matrix(szmod.M1)
    g2 = szmod.perm_from_matrix(szmod.M2)
    _, ncls, table = szmod.class_table([g1, g2], 65)
    print("Sz(8) classes %d" % ncls, flush=True)

    def fn8(P, m, table=table):
        return table[tuple(int(v) for v in P)]

    sz8 = dict(m=65, local_gens=[list(g1), list(g2)],
               pattern=['base', 'all'], class_fn=fn8, name='Sz8')

    def run(tag, levels, RMAX):
        N, rows = engine.census(levels, RMAX)
        names = '-'.join(l['name'] for l in levels)
        print("%s [%s] points %d" % (tag, names, N), flush=True)
        for R, ball, inv, mx, med in rows:
            rate = math.log(inv) / R if inv > 1 else 0.0
            print("  R=%d ball=%d inv=%d maxfiber=%d medfiber=%d rate=%.3f"
                  % (R, ball, inv, mx, med, rate), flush=True)
        print(flush=True)

    run("sz32-1", [sz32], 4)
    run("sz8-sz32", [sz8, sz32], 5)


if __name__ == "__main__":
    main()
