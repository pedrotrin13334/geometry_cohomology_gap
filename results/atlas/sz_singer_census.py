#!/usr/bin/env python3
"""Sz(8) tower with a Singer-cycle generator.

The standard Sz(8) generators are a unipotent of order 4 and an
involution, and they give a sparse ball (94 elements at R=5).  The
Suzuki tori have orders q-1 = 7 and q +- sqrt(2q) + 1 = 13, 5, not
q^2+1 = 65: the q^2+1 factor splits and there is no order-65
element.  The largest cyclic generator is an order-13 element, which
acts on the 65 ovoid points as five 13-cycles.

The script finds an order-13 element with cycle type (13,)*5 in the
closure, verifies that it and the involution generate Sz(8), and
reruns the tower census.
"""

import importlib.util
import math
import sys

import numpy as np

sys.argv = ['x', '6']
spec = importlib.util.spec_from_file_location(
    "sz", "sz_tower_census.py")
szmod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(szmod)
engine = szmod.engine


def order(p):
    n = len(p)
    seen = [False] * n
    o = 1
    for i in range(n):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            o = o * l // math.gcd(o, l)
    return o


def cycle_lengths(p):
    n = len(p)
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
    g1 = szmod.perm_from_matrix(szmod.M1)
    g2 = szmod.perm_from_matrix(szmod.M2)
    group = szmod.closure([g1, g2], 65)
    print("group order", len(group), flush=True)

    singer = None
    for x in group:
        if order(x) == 13 and cycle_lengths(x) == (13,) * 5:
            singer = x
            break
    if singer is None:
        print("no order-13 element with five 13-cycles found")
        return
    print("long generator cycle type", cycle_lengths(singer), flush=True)

    # verify generation
    gens = [singer, g2]
    if len(szmod.closure(gens, 65)) != 29120:
        gens = [singer, g1]
        print("singer+involution failed, trying singer+unipotent", flush=True)
    print("generated order", len(szmod.closure(gens, 65)), flush=True)

    _, ncls, table = szmod.class_table(gens, 65)
    print("classes", ncls, flush=True)

    def fn(P, m, table=table):
        return table[tuple(int(v) for v in P)]

    lvl = dict(m=65, local_gens=[list(gens[0]), list(gens[1])],
               pattern=['base', 'all'], class_fn=fn, name='Sz8s')

    def run(tag, levels, RMAX):
        N, rows = engine.census(levels, RMAX)
        names = '-'.join(l['name'] for l in levels)
        print("%s [%s] points %d" % (tag, names, N), flush=True)
        for R, ball, inv, mx, med in rows:
            rate = math.log(inv) / R if inv > 1 else 0.0
            print("  R=%d ball=%d inv=%d maxfiber=%d medfiber=%d rate=%.3f"
                  % (R, ball, inv, mx, med, rate), flush=True)
        print(flush=True)

    run("sz8s-1", [lvl], 6)
    run("sz8s-2", [lvl, lvl], 5)


if __name__ == "__main__":
    main()
