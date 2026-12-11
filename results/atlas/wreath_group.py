#!/usr/bin/env python3
"""Generic alternating-group utilities for the level-4 row.

For A_n (n = 4,5,6,7) this provides the elements, conjugacy classes,
centralizers, cycle actions and the sigma-orbit contribution
N(sigma, blocks; M) for a class of A_n wr A_n, with a local average
table M indexed by the classes of A_n.
"""

from collections import Counter
from itertools import permutations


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


class PermGroup:
    def __init__(self, n):
        self.n = n
        self.elems = [tuple(p) for p in permutations(range(n))
                      if sign(p) == 1]
        self.identity = tuple(range(n))
        cls = {}
        reps = []
        for p in self.elems:
            if p in cls:
                continue
            cid = len(reps)
            reps.append(p)
            for g in self.elems:
                cls[comp(comp(g, p), inv(g))] = cid
        self.cls = cls
        self.reps = reps
        self._scache = {}

    def centralizer(self, p):
        return [g for g in self.elems if comp(g, p) == comp(p, g)]

    def induced_perm(self, g, cyc):
        pos = {}
        for i, c in enumerate(cyc):
            for x in c:
                pos[x] = i
        return tuple(pos[g[c[0]]] for c in cyc)

    def internal_avg(self, p, cB):
        C = self.centralizer(p)
        cyc = cycles(p)
        total = 0
        for q in C:
            total += cB ** len(cycles(self.induced_perm(q, cyc)))
        assert total % len(C) == 0
        return total // len(C)

    def sigma_data(self, sigma):
        if sigma in self._scache:
            return self._scache[sigma]
        cyc = cycles(sigma)
        C = self.centralizer(sigma)
        cnt = Counter(self.induced_perm(tau, cyc) for tau in C)
        data = (cyc, list(cnt.items()), sum(cnt.values()))
        self._scache[sigma] = data
        return data

    def contribution(self, sigma, blocks, M):
        """N(sigma, blocks) with local table M indexed by A_n classes."""
        cyc, perms, csize = self.sigma_data(sigma)
        m = len(cyc)
        P = []
        for c in cyc:
            p = blocks[c[0]]
            for x in c[1:]:
                p = comp(blocks[x], p)
            P.append(self.cls[p])
        total = 0
        tsize = 0
        for perm, weight in perms:
            ok = True
            for j in range(m):
                if P[perm[j]] != P[j]:
                    ok = False
                    break
            if not ok:
                continue
            tsize += weight
            prod = 1
            for cyc2 in cycles(perm):
                prod *= M[P[cyc2[0]]]
            total += weight * prod
        assert tsize > 0
        assert total % tsize == 0
        return total // tsize
