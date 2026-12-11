#!/usr/bin/env python3
"""Structural contribution for base-element classes of A wr A.

For g = (a_1,...,a_d; id) the centralizer is an extension of
K = prod C(a_i) by T = {tau in A : a_{tau(i)} conjugate to a_i for all
i}.  Along a tau-orbit of blocks, the product of the conjugating
elements is q in C(a_i), and the number of cycles of (b;tau) on the
cycles of g is the sum of the cycle counts of the q's on the cycles of
the a_i.  The sum over the b's therefore factorizes:

  N(g) = (1/|T|) sum_{tau in T} prod_{cycles of tau} N(a_i),

where N(a) = (1/|C(a)|) sum_{q in C(a)} c_B^(cycles of q on the
cycles of a).

This script validates the formula against the seeded class-method
rows from the A6 run.
"""

import itertools
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = os.path.join(HERE, "a6_parallel", "classes.tsv")
HYBRID = os.path.join(HERE, "a6_hybrid")


def read_joined(path):
    out = []
    buf = ""
    for raw in open(path):
        line = raw.rstrip("\n")
        if line.endswith("\\"):
            buf += line[:-1]
            continue
        out.append(buf + line)
        buf = ""
    if buf:
        out.append(buf)
    return out


def sign(p):
    s = 1
    seen = [False] * len(p)
    for i in range(len(p)):
        if seen[i]:
            continue
        l = 0
        x = i
        while not seen[x]:
            seen[x] = True
            l += 1
            x = p[x]
        if l % 2 == 0:
            s = -s
    return s


A = [p for p in itertools.permutations(range(6)) if sign(p) == 1]
AELEMS = [tuple(p) for p in A]


def comp(p, q):
    return tuple(p[q[i]] for i in range(6))


def inv(p):
    r = [0] * 6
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
        out.append(c)
    return out


def conj_classes():
    cls = {}
    next_id = 0
    for p in AELEMS:
        if p in cls:
            continue
        orbit = set()
        for q in AELEMS:
            orbit.add(comp(comp(q, p), inv(q)))
        for x in orbit:
            cls[x] = next_id
        next_id += 1
    return cls


CLS = conj_classes()


def centralizer(a):
    return [q for q in AELEMS if comp(q, a) == comp(a, q)]


def internal_avg(a, cB):
    """N(a): average over C(a) of cB^(cycles on the cycles of a)."""
    ca = centralizer(a)
    acyc = [set(c) for c in cycles(a)]
    total = 0
    for q in ca:
        perm = []
        for s in acyc:
            img = {q[x] for x in s}
            perm.append(acyc.index(img))
        n = len(cycles(tuple(perm)))
        total += cB ** n
    assert total % len(ca) == 0
    return total // len(ca)


def base_contribution(a_tuple, cB):
    """The formula for g = (a_tuple; id)."""
    d = len(a_tuple)
    T = []
    for tau in AELEMS:
        if all(CLS[a_tuple[tau[i]]] == CLS[a_tuple[i]] for i in range(d)):
            T.append(tau)
    vals = {}
    total = 0
    for tau in T:
        prod = 1
        for cyc in cycles(tau):
            i = cyc[0]
            if i not in vals:
                vals[i] = internal_avg(a_tuple[i], cB)
            prod *= vals[i]
        total += prod
    assert total % len(T) == 0, (total, len(T))
    return total // len(T)


def decode(images):
    p = [x - 1 for x in images]
    sigma = [None] * 6
    blocks = []
    for i in range(6):
        block = [p[6 * i + j] for j in range(6)]
        bs = {x // 6 for x in block}
        sigma[i] = list(bs)[0]
        blocks.append(tuple(x % 6 for x in block))
    return tuple(sigma), tuple(blocks)


def seeded_rows():
    rows = {}
    for w in range(8):
        path = os.path.join(HYBRID, "hybrid_profile_%d.tsv" % w)
        if not os.path.exists(path):
            continue
        for line in read_joined(path):
            parts = line.split("\t")
            if parts[0] == "CLS" and len(parts) >= 6:
                rows[int(parts[1])] = (int(parts[2]), [int(x) for x in parts[4].split(",")])
    return rows


def main():
    reps = {}
    for line in read_joined(CLASSES):
        parts = line.split("\t")
        if parts[0] == "CLASS":
            reps[int(parts[1])] = [int(x) for x in parts[2].split(",")]
    rows = seeded_rows()
    checked = 0
    for idx in sorted(rows):
        if idx not in reps:
            continue
        sigma, blocks = decode(reps[idx])
        if any(s != i for i, s in enumerate(sigma)):
            continue
        csize, hist = rows[idx]
        ref = sum(h * 7 ** n for n, h in enumerate(hist, start=1))
        assert ref % csize == 0
        ref //= csize
        got = base_contribution(blocks, 7)
        checked += 1
        print("class %d identity_blocks %d ref %d formula %d %s"
              % (idx, sum(1 for a in blocks if a == tuple(range(6))), ref, got,
                 "OK" if ref == got else "MISMATCH"), flush=True)
        if ref != got:
            break
    print("checked", checked)


if __name__ == "__main__":
    main()
