#!/usr/bin/env python3
"""Light meet-in-the-middle search for B'-words in the level kernel K_n.

A word w is in K_n = St_B(n-1)/St_B(n) iff it acts trivially on the
depth-(n-1) binary tree and nontrivially on the depth-n tree.  Restricting
to pi(w) = (0,0) (i.e. w in B') gives the beta_n metric used in C35.

Method: enumerate all reduced words over {a,A,b,B} of length <= ceil(L/2)
and store their depth-(n-1) action (as bytes) together with abelianization.
For each word look up partners with inverse depth-(n-1) action and opposite
abelianization such that the total length <= L; verify the product action
at depth n from scratch.  No BFS over G_n is used.  Single-threaded.

Usage: python3 routeC35_lambda_search.py --n 8 --max-len 18
       (default prints the small table used in the C35 report).
"""
import argparse
import time

import numpy as np

OPP = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}
DELT = {'a': (1, 0), 'A': (-1, 0), 'b': (0, 1), 'B': (0, -1)}


def gen_perms(depth):
    if depth == 0:
        return np.zeros(1, dtype=np.int32), np.zeros(1, dtype=np.int32)
    ah, bh = gen_perms(depth - 1)
    half = 1 << (depth - 1)
    w = np.arange(half, dtype=np.int32)
    a = np.empty(1 << depth, dtype=np.int32)
    a[:half] = half + w
    a[half:] = bh
    b = np.empty(1 << depth, dtype=np.int32)
    b[:half] = w
    b[half:] = half + ah
    return a, b


def build_gens(depth):
    A, B = gen_perms(depth)
    inv = lambda p: np.argsort(p).astype(np.int32)
    return {
        'a': A.astype(np.int32), 'A': inv(A),
        'b': B.astype(np.int32), 'B': inv(B),
    }


def enum_words(maxlen, gens, depth, use16):
    dt = np.uint16 if use16 else np.uint8
    out = []

    def dfs(word, p, al, be, last):
        if word:
            out.append((word, len(word), al, be, p.astype(dt).tobytes()))
        if len(word) == maxlen:
            return
        for ch in 'aAbB':
            if last and OPP[last] == ch:
                continue
            da, db = DELT[ch]
            dfs(word + ch, p[gens[ch]], al + da, be + db, ch)

    dfs('', np.arange(1 << depth, dtype=np.int32), 0, 0, '')
    return out


def search(n, max_total, use16=None):
    if use16 is None:
        use16 = (n >= 10)
    half = (max_total + 1) // 2
    depth = n - 1
    gens = build_gens(depth)
    words = enum_words(half, gens, depth, use16)
    table = {}
    for word, ln, al, be, key in words:
        table.setdefault((key, al, be), []).append((word, ln))
    gens_full = build_gens(n)
    id_n = np.arange(1 << n, dtype=np.int32)
    dt = np.uint16 if use16 else np.uint8
    found = {}
    for word, ln, al, be, key in words:
        p = np.frombuffer(key, dtype=dt).astype(np.int32)
        inv_bytes = np.argsort(p).astype(dt).tobytes()
        for w2, ln2 in table.get((inv_bytes, -al, -be), []):
            tot = ln + ln2
            if tot == 0 or tot > max_total:
                continue
            pf = np.arange(1 << n, dtype=np.int32)
            for ch in word:
                pf = pf[gens_full[ch]]
            for ch in w2:
                pf = pf[gens_full[ch]]
            if not np.array_equal(pf, id_n):
                found.setdefault(tot, []).append(word + w2)
    return found, len(words)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int)
    ap.add_argument('--max-len', type=int)
    args = ap.parse_args()
    if args.n is not None:
        t = time.time()
        found, nw = search(args.n, args.max_len)
        print('n=%d max=%d words=%d time=%.2fs' %
              (args.n, args.max_len, nw, time.time() - t))
        print({k: len(v) for k, v in sorted(found.items())})
        if found:
            print('example:', found[min(found)][0])
        return
    table = [(3, 16), (4, 16), (5, 16), (6, 16), (7, 18), (8, 18),
             (9, 18), (10, 18)]
    for n, max_total in table:
        t = time.time()
        found, nw = search(n, max_total)
        print('n=%d max=%d words=%d time=%.2fs lens=%s' %
              (n, max_total, nw, time.time() - t,
               {k: len(v) for k, v in sorted(found.items())}))
        if found:
            print('  example:', found[min(found)][0])


if __name__ == '__main__':
    main()
