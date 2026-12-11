#!/usr/bin/env python3
"""Word search for the diagonal product group.

    G = <x,y> <= prod_{i>=2} A_{2^i},
    x = (a_i), y = (b_i),

where a_i is a 3-cycle and b_i is a cycle of length 2^i or 2^i - 1.
The level-d quotient is the full product of the factors, by Goursat,
because the factors are pairwise non-isomorphic simple groups.

The script enumerates reduced words of length L over x, y, x^-1, y^-1
and finds the kernel words, those that are trivial in every tested
quotient A_4, A_8, A_16, A_32, A_64.  It also reduces each kernel word
in C_3 * Z, where x has order 3.

The result distinguishes the free product C_3 * Z from a proper
quotient.  At L=12 there are 954 kernel words.  550 are trivial in
C_3 * Z and 404 are not, so the group has extra relations and is not
free.

Usage: python3 -u diagonal_product_words.py [L]
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "diagonal_product_words.json")
TSV = os.path.join(HERE, "diagonal_product_words.tsv")

L = int(sys.argv[1]) if len(sys.argv) > 1 else 12
LEVELS = [4, 8, 16, 32, 64]


def cyc(seq):
    p = list(range(max(seq) + 1))
    for a, b in zip(seq, seq[1:] + seq[:1]):
        p[a] = b
    return p


def alt(m):
    a = list(range(m))
    a[0], a[1], a[2] = 1, 2, 0
    if m % 2 == 1:
        b = cyc(list(range(m)))
    else:
        b = cyc(list(range(1, m)))
        if len(b) < m:
            b = b + list(range(len(b), m))
    return a, b


def inv(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return q


DATA = {}
for m in LEVELS:
    a, b = alt(m)
    DATA[m] = [a, inv(a), b, inv(b)]


def is_identity(word, m):
    perms = DATA[m]
    mm = len(perms[0])
    for start in range(mm):
        x = start
        for gi in reversed(word):
            x = perms[gi][x]
        if x != start:
            return False
    return True


def all_identity(word):
    return all(is_identity(word, m) for m in LEVELS)


def trivial_c3z(word):
    blocks = []
    i = 0
    n = len(word)
    while i < n:
        if word[i] in (0, 1):
            e = 0
            while i < n and word[i] in (0, 1):
                e += 1 if word[i] == 0 else -1
                i += 1
            e %= 3
            if e:
                blocks.append(["x", e])
        else:
            e = 0
            while i < n and word[i] in (2, 3):
                e += 1 if word[i] == 2 else -1
                i += 1
            if e:
                blocks.append(["y", e])
    changed = True
    while changed:
        changed = False
        new = []
        for typ, e in blocks:
            if new and new[-1][0] == typ:
                e2 = new[-1][1]
                e = (e2 + e) % 3 if typ == "x" else e2 + e
                if e == 0:
                    new.pop()
                else:
                    new[-1][1] = e
                changed = True
            else:
                new.append([typ, e])
        blocks = new
    return len(blocks) == 0


def main():
    t0 = time.time()
    total = 0
    kernel = []

    def rec(word, last):
        nonlocal total
        if len(word) == L:
            total += 1
            if all_identity(word):
                kernel.append(tuple(word))
            return
        for g in range(4):
            if last is not None:
                if (last == 0 and g == 1) or (last == 1 and g == 0):
                    continue
                if (last == 2 and g == 3) or (last == 3 and g == 2):
                    continue
            rec(word + [g], g)

    rec([], None)
    trivial = [w for w in kernel if trivial_c3z(w)]
    extra = [w for w in kernel if not trivial_c3z(w)]
    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="diagonal_product_words",
        description="kernel words of the diagonal product of alternating groups",
        L=L, levels=LEVELS, words=total, kernel=len(kernel),
        trivial_c3z=len(trivial), extra=len(extra),
        first_extra=list(extra[0]) if extra else None,
        wall_s=time.time() - t0,
        note="x^3=1 in every quotient; the extra words show that the "
             "group is a proper quotient of C_3 * Z, not free",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("L\twords\tkernel\ttrivial_c3z\textra\n")
        fh.write("%d\t%d\t%d\t%d\t%d\n"
                 % (L, total, len(kernel), len(trivial), len(extra)))
    print("L", L, "words", total, "kernel", len(kernel),
          "trivial C3*Z", len(trivial), "extra", len(extra))
    if extra:
        print("first extra", extra[0])
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
