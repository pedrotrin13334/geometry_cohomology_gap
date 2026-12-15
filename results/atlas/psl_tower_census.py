#!/usr/bin/env python3
"""PSL2(q) local factors in the local-group-agnostic tower engine.

For each q the local group is PSL2(q) in its projective-line action of
degree q+1, with the generators exported by psl_action_export.py
(X, Y, and W when needed).  The local conjugacy-class function is
computed inside the generated group by BFS on conjugation orbits, so
no external class table is needed.

Profiles:
  alt control        A5-A6-A7-A8
  PSL growing        PSL2(5)-PSL2(7)-PSL2(11)-PSL2(13)
  PSL fixed          PSL2(7) at four levels
  PSL-5 fixed        PSL2(5) at four levels (same abstract group as A5,
                     different local action, degree 6 against 5)
  mixed              A5-PSL2(7)-PSL2(11)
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


def load_perms(path):
    perms = []
    for line in open(path):
        vals = [int(x) - 1 for x in line.strip().split(',') if x != '']
        if vals:
            perms.append(vals)
    return perms


def perm_inv(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return tuple(q)


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(b)))


def closure(gens, n):
    ident = tuple(range(n))
    seen = {ident}
    front = [ident]
    while front:
        nxt = []
        for g in front:
            for gen in gens:
                h = compose(gen, g)
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
        front = nxt
    return seen


def class_table(gens, n):
    group = closure(gens, n)
    gens_t = [tuple(g) for g in gens]
    invs = [perm_inv(g) for g in gens_t]
    conj = gens_t + invs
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
    return table, len(group), len(set(table.values()))


def psl_level(q, three=False):
    path = "/tmp/fam/psl_%d_gens%s.txt" % (q, '3' if three else '')
    gens = load_perms(path)
    n = q + 1
    table, order, ncls = class_table(gens, n)
    expected = q * (q * q - 1) // 2
    print("PSL2(%d): degree %d, order %d (expected %d), classes %d"
          % (q, n, order, expected, ncls), flush=True)

    def fn(p, m, table=table):
        return table[tuple(int(v) for v in p)]

    patterns = ['base'] + ['all'] * (len(gens) - 1)
    return dict(m=n, local_gens=gens, pattern=patterns,
                class_fn=fn, name='PSL(%d)' % q)


def run(tag, levels, RMAX):
    N, rows = engine.census(levels, RMAX)
    names = '-'.join(l['name'] for l in levels)
    print("%s [%s] points %d" % (tag, names, N), flush=True)
    for R, ball, inv, mx, med in rows:
        rate = math.log(inv) / R if inv > 1 else 0.0
        print("  R=%d ball=%d inv=%d maxfiber=%d medfiber=%d rate=%.3f"
              % (R, ball, inv, mx, med, rate), flush=True)
    print(flush=True)


def main():
    alt = [engine.alt_level(m) for m in (5, 6, 7, 8)]
    run("alt-control", alt, 6)

    ps = [psl_level(q) for q in (5, 7, 11, 13)]
    run("psl-growing", ps, 5)

    p7 = psl_level(7)
    run("psl-fixed-7", [p7] * 4, 6)

    p5 = psl_level(5)
    run("psl-fixed-5", [p5] * 4, 6)

    run("mixed", [engine.alt_level(5), psl_level(7), psl_level(11)], 6)


if __name__ == "__main__":
    main()
