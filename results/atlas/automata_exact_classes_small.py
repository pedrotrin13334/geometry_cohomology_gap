#!/usr/bin/env python3
"""Exact conjugacy classes in a small Mealy-automaton level quotient.

For a level whose quotient group is small enough, enumerate the whole
group, compute its conjugacy classes by union-find over conjugation by
the generators, BFS the ball, and count the exact classes met.  This
is stage 4 of the sieve.

Usage: python3 automata_exact_classes_small.py STATES ALPH INDEX LEVEL RMAX CAP
"""

import itertools
import math
import sys
import time

STATES = int(sys.argv[1])
ALPH = int(sys.argv[2])
IDX = int(sys.argv[3])
LEVEL = int(sys.argv[4])
RMAX = int(sys.argv[5]) if len(sys.argv) > 5 else 10
CAP = int(sys.argv[6]) if len(sys.argv) > 6 else 200000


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


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(b)))


def inv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def main():
    t0 = time.time()
    root, trans = decode(IDX)
    perms = [tuple(p) for p in level_perms(root, trans, LEVEL)]
    gens = perms + [inv(p) for p in perms]
    ident = tuple(range(ALPH ** LEVEL))

    # enumerate the whole level group
    group = {ident: 0}
    elems = [ident]
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for s in perms:
                h = compose(g, s)  # right multiplication
                if h not in group:
                    group[h] = len(elems)
                    elems.append(h)
                    nxt.append(h)
        frontier = nxt
    print("group order", len(elems), flush=True)

    # union-find for conjugacy classes
    parent = list(range(len(elems)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[ry] = rx

    for g in elems:
        gi = group[g]
        for s in perms:
            conj = compose(compose(s, g), inv(s))
            union(gi, group[conj])
    classes = len({find(i) for i in range(len(elems))})
    print("classes", classes, flush=True)

    # ball BFS and exact class count
    ball = {ident}
    frontier = [ident]
    seenclasses = {find(group[ident])}
    for R in range(1, RMAX + 1):
        nxt = []
        for x in frontier:
            for s in gens:
                y = compose(x, s)
                if y not in ball:
                    ball.add(y)
                    nxt.append(y)
                    seenclasses.add(find(group[y]))
                    if len(ball) >= CAP:
                        break
            if len(ball) >= CAP:
                break
        frontier = nxt
        he = math.log(len(seenclasses)) / R
        hb = math.log(len(ball)) / R
        print("R=%d ball=%d exact_classes=%d h_exact=%.3f h_ball=%.3f "
              "time=%.2f"
              % (R, len(ball), len(seenclasses), he, hb,
                 time.time() - t0), flush=True)
        if len(ball) >= CAP or not nxt:
            break


if __name__ == "__main__":
    main()
