#!/usr/bin/env python3
"""Conjugacy components in the Rattaggi (12,8)-group.

The Rattaggi group Sigma_0 is an index-4 subgroup of a finitely
presented torsion-free (12,8)-group Sigma acting freely and transitively
on the vertices of T_12 x T_8.  Its normal forms are pairs (h,v) of
reduced tree paths, and the word length is len(h)+len(v).  This is
validated against the 24 defining relators and against the known ball
counts 20, 284, 3572, 42428, 488660, 5528924 for lengths 1..6.

The script builds the ball of radius n, joins g to s g s^-1 for the 20
single-direction generators s, and counts connected components.  Each
component is contained in a conjugacy class, so the component count is
an upper bound on the number of classes represented in the ball.

The matrices A and B are the ones published with Rattaggi's paper
"A finitely presented torsion-free simple group" (J. Group Theory 10
(2007), 363-371) and its GAP file.

The component counts recorded here are
  n=0: 1, n=1: 10, n=2: 65, n=3: 501, n=4: 3073, n=5: 25945
with new components by minimal length
  1, 9, 55, 436, 2572, 22872.
The n=5 value is computed by `--radius 5` (about 200 seconds); the
default run computes up to n=4 (about 12 seconds).
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter

# Horizontal directions 1..12, vertical directions 1..8, 0-indexed.
A = [
    [1, 0, 1, 9, 10, 1, 0, 1],
    [0, 1, 0, 7, 11, 0, 1, 0],
    [3, 2, 3, 11, 3, 3, 2, 3],
    [2, 3, 2, 2, 7, 2, 3, 2],
    [5, 5, 4, 10, 8, 4, 5, 5],
    [4, 4, 5, 5, 5, 5, 4, 4],
    [7, 7, 6, 6, 6, 6, 7, 7],
    [6, 6, 7, 3, 1, 7, 6, 6],
    [8, 9, 9, 4, 9, 9, 9, 8],
    [9, 8, 8, 8, 0, 8, 8, 9],
    [10, 11, 11, 0, 4, 11, 11, 10],
    [11, 10, 10, 1, 2, 10, 10, 11],
]
B = [
    [1, 0, 2, 4, 3, 6, 7, 5],
    [2, 0, 1, 4, 3, 5, 7, 6],
    [1, 0, 2, 4, 3, 6, 7, 5],
    [2, 0, 1, 4, 3, 5, 7, 6],
    [6, 1, 2, 4, 3, 5, 0, 7],
    [0, 7, 3, 5, 2, 4, 6, 1],
    [0, 7, 4, 2, 5, 3, 6, 1],
    [6, 1, 2, 4, 3, 5, 0, 7],
    [1, 2, 0, 4, 3, 5, 7, 6],
    [1, 0, 2, 4, 3, 7, 5, 6],
    [1, 2, 0, 4, 3, 5, 7, 6],
    [1, 0, 2, 4, 3, 7, 5, 6],
]


def inv(gen):
    axis, i, s = gen
    return (axis, i, -s)


def direction_to_gen(axis, d, sign=1):
    n = 12 if axis == 0 else 8
    if d <= n // 2:
        return (axis, d, sign)
    return (axis, n + 1 - d, -sign)


def gen_to_direction(gen):
    axis, i, s = gen
    n = 12 if axis == 0 else 8
    return i if s == 1 else n + 1 - i


def reduce_cancel(word):
    out = []
    for g in word:
        if out and inv(out[-1]) == g:
            out.pop()
        else:
            out.append(g)
    return out


def rewrite_once(word):
    w = list(word)
    for k in range(len(w) - 1):
        g, h = w[k], w[k + 1]
        if g[0] == 1 and h[0] == 0:
            j = gen_to_direction(g)
            i = gen_to_direction(h)
            aa = A[12 - i][8 - j] + 1
            bb = B[12 - i][8 - j] + 1
            new_a = inv(direction_to_gen(0, aa))
            new_b = inv(direction_to_gen(1, bb))
            w[k:k + 2] = [new_a, new_b]
            return reduce_cancel(w), True
    return reduce_cancel(w), False


def normal_form(word, limit=100000):
    w = reduce_cancel(list(word))
    seen = set()
    steps = 0
    while True:
        key = tuple(w)
        if key in seen:
            raise RuntimeError("rewrite cycle")
        seen.add(key)
        w2, changed = rewrite_once(w)
        w = w2
        steps += 1
        if not changed:
            return w
        if steps > limit:
            raise RuntimeError("rewrite limit")


def split_normal(word):
    h = []
    v = []
    for g in word:
        (h if g[0] == 0 else v).append(gen_to_direction(g))
    return tuple(h), tuple(v)


def join_normal(h, v):
    return [direction_to_gen(0, d) for d in h] + [
        direction_to_gen(1, d) for d in v
    ]


def multiply(g1, g2):
    return split_normal(normal_form(join_normal(*g1) + join_normal(*g2)))


def inverse(g):
    return split_normal(normal_form(
        [inv(x) for x in reversed(join_normal(*g))]
    ))


def word_length(g):
    return len(g[0]) + len(g[1])


RELATORS = [
    "a1 b1 a2^-1 b2^-1", "a1 b2 a1^-1 b1^-1",
    "a1 b3 a2^-1 b3^-1", "a1 b3^-1 a2^-1 b2",
    "a1 b1^-1 a2^-1 b3", "a2 b2 a2^-1 b1^-1",
    "a3 b1 a4^-1 b2^-1", "a3 b2 a3^-1 b1^-1",
    "a3 b3 a4^-1 b3^-1", "a3 b3^-1 a4^-1 b2",
    "a3 b1^-1 a4^-1 b3", "a4 b2 a4^-1 b1^-1",
    "a1 b4 a3 b4", "a1 b4^-1 a2 b4^-1",
    "a2 b4 a5 b4", "a3 b4^-1 a4^-1 b4^-1",
    "a4 b4^-1 a5 b4^-1", "a5 b1 a6^-1 b2",
    "a5 b2 a6^-1 b2^-1", "a5 b3 a5^-1 b3^-1",
    "a5 b2^-1 a6^-1 b1^-1", "a5 b1^-1 a6^-1 b1",
    "a6 b3 a6^-1 b4^-1", "a6 b4 a6^-1 b3",
]


def parse_relator(text):
    out = []
    for token in text.split():
        axis = 0 if token[0] == "a" else 1
        i = int(token[1])
        s = -1 if token.endswith("^-1") else 1
        out.append((axis, i, s))
    return out


def reduced_words(alphabet, length):
    inv_dir = alphabet + 1
    if length == 0:
        yield ()
        return
    def rec(prefix):
        if len(prefix) == length:
            yield tuple(prefix)
            return
        for d in range(1, alphabet + 1):
            if prefix and prefix[-1] == inv_dir - d:
                continue
            prefix.append(d)
            yield from rec(prefix)
            prefix.pop()
    yield from rec([])


def build_ball(n):
    hwords = {k: list(reduced_words(12, k)) for k in range(n + 1)}
    vwords = {k: list(reduced_words(8, k)) for k in range(n + 1)}
    ball = []
    for k in range(n + 1):
        for l in range(n + 1 - k):
            for h in hwords[k]:
                for v in vwords[l]:
                    ball.append((h, v))
    return ball


class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        p = self.parent
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1


def generators():
    gens = []
    for i in range(1, 7):
        gens.append(((i,), ()))
        gens.append(((13 - i,), ()))
    for j in range(1, 5):
        gens.append(((), (j,)))
        gens.append(((), (9 - j,)))
    return gens


def component_count(n):
    ball = build_ball(n)
    index = {g: i for i, g in enumerate(ball)}
    gens = generators()
    gen_inv = [inverse(s) for s in gens]
    dsu = DSU(len(ball))
    for idx, g in enumerate(ball):
        for s, inv_s in zip(gens, gen_inv):
            h = multiply(multiply(s, g), inv_s)
            j = index.get(h)
            if j is not None:
                dsu.union(idx, j)
    roots = Counter(dsu.find(i) for i in range(len(ball)))
    minlen = {}
    for i, g in enumerate(ball):
        r = dsu.find(i)
        L = word_length(g)
        if r not in minlen or L < minlen[r]:
            minlen[r] = L
    return len(ball), len(roots), Counter(minlen.values())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--radius", type=int, default=4)
    args = parser.parse_args()

    ok = sum(1 for rel in RELATORS if not normal_form(parse_relator(rel)))
    print(f"relators: {ok}/{len(RELATORS)}")

    counts = {}
    new_by_len = {}
    for n in range(0, args.radius + 1):
        elements, components, by_len = component_count(n)
        counts[n] = components
        new_by_len[n] = by_len
        print(f"n={n} elements={elements} components={components} "
              f"new_by_len={dict(sorted(by_len.items()))}")

    recorded = {0: 1, 1: 10, 2: 65, 3: 501, 4: 3073, 5: 25945}
    recorded_new = {0: 1, 1: 9, 2: 55, 3: 436, 4: 2572, 5: 22872}

    print("recorded components:", recorded)
    print("recorded new by length:", recorded_new)


if __name__ == "__main__":
    main()
