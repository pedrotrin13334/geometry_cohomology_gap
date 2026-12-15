#!/usr/bin/env python3
"""Sz(8) tower census via the Suzuki ovoid action, built in pure Python.

The Suzuki group Sz(q) has a 2-transitive action on the q^2+1 points
of its ovoid.  For q=8 this is 65 points.  GAP's library constructors
are slow here, but the library source gives the two 4x4 generators
and the ovoid parametrization explicitly, so we build the action
directly over GF(8).

Field: GF(2)[x]/(x^3+x+1), elements 0..7 as bits, Z = 2.

Generators (GAP grp/suzuki.gi, Z = Z(8)):
  M1 = [[1,0,0,0],[1,1,0,0],[1+Z,1,1,0],[1+Z+Z^4,Z,1,1]]
  M2 = [[0,0,0,1],[0,0,1,0],[0,1,0,0],[1,0,0,0]]

Ovoid: the 64 vectors [a^6+ab+b^4, b, a, 1] for a,b in GF(8), plus
the point at infinity [1,0,0,0].  The action on lines normalizes the
image of a vector by its fourth coordinate and reads (a,b) back.

The script verifies the generated order |Sz(8)| = 29120, computes the
conjugacy classes, and runs the general engine on the Sz(8) tower.
"""

import importlib.util
import math
import sys
from collections import Counter

import numpy as np

sys.argv = ['x', '6']
spec = importlib.util.spec_from_file_location(
    "engine", "general_tower_engine.py")
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)


def f8_mul(a, b):
    r = 0
    for i in range(3):
        if (b >> i) & 1:
            r ^= a << i
    for i in range(5, 2, -1):
        if (r >> i) & 1:
            r ^= (1 << i)
            r ^= (1 << (i - 2)) | (1 << (i - 3))
    return r & 7


def f8_pow(a, k):
    r = 1
    for _ in range(k):
        r = f8_mul(r, a)
    return r


def f8_inv(a):
    return f8_pow(a, 6)


def f8_add(a, b):
    return a ^ b


# sanity: Z = 2 has order 7 and 1..7 invertible
Z = 2
assert f8_pow(Z, 7) == 1 and all(f8_mul(x, f8_inv(x)) == 1 for x in range(1, 8))

one_plus_z = f8_add(1, Z)
one_plus_z_z4 = f8_add(one_plus_z, f8_pow(Z, 4))
M1 = [[1, 0, 0, 0],
      [1, 1, 0, 0],
      [one_plus_z, 1, 1, 0],
      [one_plus_z_z4, Z, 1, 1]]
M2 = [[0, 0, 0, 1],
      [0, 0, 1, 0],
      [0, 1, 0, 0],
      [1, 0, 0, 0]]


def ovoid_vec(a, b):
    return [f8_add(f8_add(f8_pow(a, 6), f8_mul(a, b)), f8_pow(b, 4)),
            b, a, 1]


def idx(a, b):
    return 1 + a * 8 + b


def matvec(M, v):
    out = []
    for i in range(4):
        s = 0
        for j in range(4):
            s = f8_add(s, f8_mul(M[i][j], v[j]))
        out.append(s)
    return out


def perm_from_matrix(M):
    perm = [0] * 65
    perm[0] = 0
    # image of infinity
    w = matvec(M, [1, 0, 0, 0])
    if w[3] != 0:
        inv = f8_inv(w[3])
        perm[0] = idx(f8_mul(w[2], inv), f8_mul(w[1], inv))
    for a in range(8):
        for b in range(8):
            w = matvec(M, ovoid_vec(a, b))
            if w[3] == 0:
                perm[idx(a, b)] = 0
            else:
                inv = f8_inv(w[3])
                perm[idx(a, b)] = idx(f8_mul(w[2], inv), f8_mul(w[1], inv))
    return tuple(perm)


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(b)))


def perm_inv(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return tuple(q)


def closure(gens, n):
    ident = tuple(range(n))
    seen = {ident}
    front = [ident]
    while front:
        nxt = []
        for x in front:
            for g in gens:
                y = compose(g, x)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        front = nxt
    return seen


def class_table(gens, n):
    group = closure(gens, n)
    gens_t = [tuple(g) for g in gens]
    conj = gens_t + [perm_inv(g) for g in gens_t]
    table = {}
    for g in group:
        if g in table:
            continue
        orbit = {g}
        front = [g]
        while front:
            nxt = []
            for x in front:
                for t in conj:
                    y = compose(compose(t, x), perm_inv(t))
                    if y not in orbit:
                        orbit.add(y)
                        nxt.append(y)
            front = nxt
        label = min(orbit)
        for x in orbit:
            table[x] = label
    return len(group), len(set(table.values())), table


def main():
    g1 = perm_from_matrix(M1)
    g2 = perm_from_matrix(M2)
    # both must be permutations
    for g in (g1, g2):
        assert sorted(g) == list(range(65))
    order, ncls, table = class_table([g1, g2], 65)
    print("Sz(8) ovoid action: order %d (expected 29120), classes %d"
          % (order, ncls), flush=True)

    def fn(P, m, table=table):
        return table[tuple(int(v) for v in P)]

    sz = dict(m=65, local_gens=[list(g1), list(g2)],
              pattern=['base', 'all'], class_fn=fn, name='Sz8')

    def run(tag, levels, RMAX):
        N, rows = engine.census(levels, RMAX)
        names = '-'.join(l['name'] for l in levels)
        print("%s [%s] points %d" % (tag, names, N), flush=True)
        for R, ball, inv, mx, med in rows:
            rate = math.log(inv) / R if inv > 1 else 0.0
            print("  R=%d ball=%d inv=%d maxfiber=%d medfiber=%d rate=%.3f"
                  % (R, ball, inv, mx, med, rate), flush=True)
        print(flush=True)

    run("sz8-1", [sz], 6)
    run("sz8-2", [sz, sz], 5)


if __name__ == "__main__":
    main()
