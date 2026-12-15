#!/usr/bin/env python3
"""Regular-action towers: the sieve-passing design.

A level is a finite group H acting on itself regularly.  The local
generators are the left multiplications by two generators of H, so
the local action has as many points as |H| but only as many cycle
types as H has element orders.  The tower is built by the same
compatible recursion as the general engine:

  G_n = H_n wr_reg G_{n-1},   points |H_1| * ... * |H_n|.

The local factors are simple (A_5, A_6, ...) and their degrees are
unbounded, so the tower satisfies the local-factor hypothesis.  The
question is whether its ball is type-poor and class-poor, that is,
whether it passes the sieve and could be a counterexample.

The census tracks both the exact invariants and the permutation cycle
types of the ball, so the type sieve and the exact-class screen are
both evaluated.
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
alt_gens = engine.alt_gens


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
    return group, table


def regular_level(m0, degree_name):
    """H = <alt_gens(m0)> acting on itself by left multiplication."""
    a, b = alt_gens(m0)
    H, htab = class_table([tuple(a), tuple(b)], m0)
    els = sorted(H)
    idx = {x: i for i, x in enumerate(els)}
    e = idx[tuple(range(m0))]
    n = len(els)

    def left(g):
        P = [0] * n
        for i, x in enumerate(els):
            P[i] = idx[compose(g, x)]
        return P

    gens = [left(tuple(a)), left(tuple(b))]

    # P(e) is the index of the abstract element represented by P.
    def fn(P, m, e=e, els=els, htab=htab):
        h = els[int(P[e])]
        return htab[h]

    return dict(m=n, local_gens=gens, pattern=['base', 'all'],
                class_fn=fn, name=degree_name)


def cycle_type_perm(P, n):
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = P[j]
                l += 1
            out.append(l)
    out.sort()
    return tuple(out)


def census(levels, RMAX):
    gens0 = engine.build_gens(levels)
    N = len(gens0[0])
    gens = [np.array(g, dtype=np.uint32) for g in gens0]
    gens += [np.argsort(g).astype(np.uint32) for g in gens0]
    ident = np.arange(N, dtype=np.uint32)
    seen = {ident.tobytes()}
    front = [ident]
    counts = Counter({engine.exact_inv(ident, levels): 1})
    types = {cycle_type_perm(list(ident), N)}
    rows = []
    for R in range(1, RMAX + 1):
        nxt = []
        for x in front:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key in seen:
                    continue
                seen.add(key)
                nxt.append(y)
                counts[engine.exact_inv(y, levels)] += 1
                types.add(cycle_type_perm(list(y), N))
        front = nxt
        sizes = sorted(counts.values())
        rows.append((R, len(seen), len(counts), len(types), sizes[-1]))
        if not nxt:
            break
    return N, rows


def run(tag, levels, RMAX):
    N, rows = census(levels, RMAX)
    names = '-'.join(l['name'] for l in levels)
    print("%s [%s] points %d" % (tag, names, N), flush=True)
    for R, ball, inv, types, mx in rows:
        ri = math.log(inv) / R if inv > 1 else 0.0
        rt = math.log(types) / R if types > 1 else 0.0
        print("  R=%d ball=%d inv=%d types=%d rate_inv=%.3f rate_types=%.3f maxfiber=%d"
              % (R, ball, inv, types, ri, rt, mx), flush=True)
    print(flush=True)


def main():
    r5 = regular_level(5, 'regA5')
    r6 = regular_level(6, 'regA6')
    run("regA5-1", [r5], 6)
    run("regA5-2", [r5, r5], 6)
    run("regA5-3", [r5, r5, r5], 5)
    run("regA5-regA6", [r5, r6], 4)


if __name__ == "__main__":
    main()
