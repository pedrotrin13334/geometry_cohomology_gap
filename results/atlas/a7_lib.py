#!/usr/bin/env python3
"""A7 permutation utilities for the A7 tower.

Seven-point permutations, the alternating group, conjugacy classes,
centralizers and the induced action on the cycles of a permutation.
"""

from itertools import permutations

N = 7


def sign(p):
    s = 1
    seen = [False] * len(p)
    for i in range(len(p)):
        if seen[i]:
            continue
        length = 0
        x = i
        while not seen[x]:
            seen[x] = True
            length += 1
            x = p[x]
        if length % 2 == 0:
            s = -s
    return s


A7 = [tuple(p) for p in permutations(range(N)) if sign(p) == 1]
IDENTITY = tuple(range(N))


def comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def cycles(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i in seen:
            continue
        c = []
        x = i
        while x not in seen:
            seen.add(x)
            c.append(x)
            x = p[x]
        out.append(tuple(c))
    return out


def conj_classes():
    cls = {}
    reps = []
    for p in A7:
        if p in cls:
            continue
        cid = len(reps)
        reps.append(p)
        for g in A7:
            cls[comp(comp(g, p), inv(g))] = cid
    return cls, reps


CLS, CREPS = conj_classes()


def centralizer(p):
    return [g for g in A7 if comp(g, p) == comp(p, g)]


def induced_perm(g, cyc):
    """The permutation of cycle indices induced by g (which commutes)."""
    pos = {}
    for i, c in enumerate(cyc):
        for x in c:
            pos[x] = i
    return tuple(pos[g[c[0]]] for c in cyc)


def internal_avg(p, cB):
    """Average cB^(cycles of q on the cycles of p) over C(p)."""
    C = centralizer(p)
    cyc = cycles(p)
    total = 0
    for q in C:
        n = len(cycles(induced_perm(q, cyc)))
        total += cB ** n
    assert total % len(C) == 0
    return total // len(C)


def closure(gens, m):
    ident = tuple(range(m))
    seen = {ident}
    frontier = [ident]
    while frontier:
        x = frontier.pop()
        for g in gens:
            y = comp(g, x)
            if y not in seen:
                seen.add(y)
                frontier.append(y)
    return seen


def find_gens(image, m):
    gens = []
    generated = closure(gens, m)
    for h in image:
        if h not in generated:
            gens.append(h)
            generated = closure(gens, m)
    return gens
