#!/usr/bin/env python3
"""Recursive wreath-class census for a Mealy automaton group.

The leaf cycle type can saturate while the conjugacy classes keep
growing, because the cycle type forgets the top-level class data.
This script counts the finer recursive invariant

    wd(p) = (wd(top p), multiset over cycles C of top p of
             (|C|, wd(product of the sections around C))),

which is a conjugacy invariant (distinct values give distinct
classes).  It tests whether a type-poor automaton group is also
class-poor.

Usage: python3 automata_wreath_class_census.py STATES ALPH INDEX LEVEL R CAP
"""

import itertools
import sys
import time

import numpy as np

STATES = int(sys.argv[1])
ALPH = int(sys.argv[2])
IDX = int(sys.argv[3])
LEVEL = int(sys.argv[4])
RMAX = int(sys.argv[5])
CAP = int(sys.argv[6]) if len(sys.argv) > 6 else 100000


def decode(idx):
    perms = list(itertools.permutations(range(1, ALPH + 1)))
    nperm = len(perms)
    codes = nperm * STATES ** ALPH
    trans = []
    root = []
    for _ in range(STATES):
        code = idx % codes
        idx //= codes
        pi = code % nperm
        rest = code // nperm
        row = []
        for _ in range(ALPH):
            row.append(rest % STATES)
            rest //= STATES
        trans.append(row)
        root.append([v - 1 for v in perms[pi]])
    return root, trans


def level_perms(root, trans, m):
    if m == 0:
        return [[0] for _ in range(STATES)]
    prev = level_perms(root, trans, m - 1)
    d = ALPH
    half = d ** (m - 1)
    out = []
    for s in range(STATES):
        p = [0] * (d * half)
        for x in range(d):
            img = root[s][x]
            sec = prev[trans[s][x]]
            base = x * half
            ibase = img * half
            for v in range(half):
                p[base + v] = ibase + sec[v]
        out.append(p)
    return out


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


def compose(a, b):
    return [a[b[i]] for i in range(len(b))]


def wd(p, m):
    d = ALPH
    if m == 1:
        return cycle_type(p, d)
    half = d ** (m - 1)
    top = [p[x * half] // half for x in range(d)]
    secs = []
    for x in range(d):
        base = x * half
        blk = top[x]
        secs.append([p[base + v] - blk * half for v in range(half)])
    data = []
    for cyc in cycles_of(top, d):
        prod = list(range(half))
        for x in cyc:
            prod = compose(secs[x], prod)
        data.append((len(cyc), wd(prod, m - 1)))
    data.sort()
    return (cycle_type(top, d), tuple(data))


def main():
    t0 = time.time()
    root, trans = decode(IDX)
    perms = level_perms(root, trans, LEVEL)
    n = ALPH ** LEVEL
    gens = [np.array(p, dtype=np.uint32) for p in perms]
    for p in list(gens):
        gens.append(np.argsort(p).astype(np.uint32))

    ident = np.arange(n, dtype=np.uint32)
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    wds = {wd(list(ident), LEVEL)}
    types = {cycle_type(list(ident), n)}
    rows = []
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
                    wds.add(wd(yl, LEVEL))
                    types.add(cycle_type(yl, n))
                    if len(ball) >= CAP:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        rows.append((R, len(ball), len(types), len(wds)))
        print("S=%d d=%d idx=%d m=%d R=%d ball=%d types=%d wreath=%d time=%.2f"
              % (STATES, ALPH, IDX, LEVEL, R, len(ball), len(types),
                 len(wds), time.time() - t0), flush=True)
        if capped or not nxt:
            break
    print("done wreath=%d time=%.2f" % (len(wds), time.time() - t0),
          flush=True)


if __name__ == "__main__":
    main()
