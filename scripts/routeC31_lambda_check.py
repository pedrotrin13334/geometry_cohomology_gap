#!/usr/bin/env python3
"""Light meet-in-the-middle check: is there a word of length <=15 in K_9
(trivial on depth-8 tree, nontrivial on depth-9 tree)?  Also checks the
explicit pure-power words a^16 (K_9) and b^16 (K_10) via tree action."""
import numpy as np

def gen_perms(depth):
    # arrays mapping leaf index -> leaf index, convention a=(1,b)sigma, b=(1,a)
    a = np.arange(1 << depth, dtype=np.int32)
    b = np.arange(1 << depth, dtype=np.int32)
    if depth == 0:
        return a, b
    ah, bh = gen_perms(depth - 1)
    half = 1 << (depth - 1)
    w = np.arange(half, dtype=np.int32)
    # a: 0w -> 1w ; 1w -> 0,b(w)
    a = np.empty(1 << depth, dtype=np.int32)
    a[:half] = half + w
    a[half:] = bh
    # b: 0w -> 0w ; 1w -> 1,a(w)
    b = np.empty(1 << depth, dtype=np.int32)
    b[:half] = w
    b[half:] = half + ah
    return a, b

def word_perm(word, depth):
    p = np.arange(1 << depth, dtype=np.int32)
    A, B = gen_perms(depth)
    # build fresh each call (cheap for occasional use)
    gens = {'a': A, 'A': np.argsort(A), 'b': B, 'B': np.argsort(B)}
    for ch in word:  # product left to right: p <- p o gen
        p = p[gens[ch]]
    return p

def main(depth=9, maxlen=15):
    A9, B9 = gen_perms(depth)
    A8, B8 = gen_perms(depth - 1)
    gens9 = {'a': A9, 'A': np.argsort(A9), 'b': B9, 'B': np.argsort(B9)}
    gens8 = {'a': A8, 'A': np.argsort(A8), 'b': B8, 'B': np.argsort(B8)}
    id8 = np.arange(1 << (depth - 1), dtype=np.int32).tobytes()
    # enumerate reduced words length <=8
    # entry: (word, len, perm8 uint8 bytes)
    all_words = []
    def dfs(word, p8, last):
        if word:
            all_words.append((word, len(word), p8.astype(np.uint8).tobytes()))
        if len(word) == 8:
            return
        for ch in 'aAbB':
            if last and ((last == 'a' and ch == 'A') or (last == 'A' and ch == 'a') or
                         (last == 'b' and ch == 'B') or (last == 'B' and ch == 'b')):
                continue
            q8 = p8[gens8[ch]]
            dfs(word + ch, q8, ch)
    dfs('', np.arange(1 << (depth - 1), dtype=np.int32), '')
    by_p8 = {}
    for word, ln, key in all_words:
        by_p8.setdefault(key, []).append((word, ln))
    print("enumerated words len<=8:", len(all_words), "distinct depth8 actions:", len(by_p8))
    id9 = np.arange(1 << depth, dtype=np.int32).tobytes()
    found = {}
    hits = 0
    for word, ln, key in all_words:
        p8 = np.frombuffer(key, dtype=np.uint8).astype(np.int32)
        inv8 = np.argsort(p8).astype(np.uint8).tobytes()
        lst = by_p8.get(inv8)
        if not lst:
            continue
        for w2, ln2 in lst:
            tot = ln + ln2
            if tot == 0 or tot > maxlen:
                continue
            # only need probe each pair once
            if word > w2 and len(word) == len(w2):
                continue
            hits += 1
            p9 = word_perm(word, depth)
            q9 = word_perm(w2, depth)
            prod = p9[q9]
            if prod.tobytes() != id9:
                found.setdefault(tot, []).append((word, w2))
    print("depth8-collision pairs probed:", hits)
    if found:
        for L in sorted(found):
            print("K9 word length <=15 found at length", L, "example split:", found[L][0])
    else:
        print("NO nonidentity element of K_9 of length <=15 (depth8 id, depth9 nonid).")
    # Check explicit power words a^16 and b^16 actions
    for w, name in [('a'*16, 'a^16'), ('b'*16, 'b^16')]:
        p8 = word_perm(w, 8); p9 = word_perm(w, 9); p10 = word_perm(w, 10)
        id_8 = np.arange(1<<8, dtype=np.int32)
        id_9 = np.arange(1<<9, dtype=np.int32)
        id_10 = np.arange(1<<10, dtype=np.int32)
        print(name, "trivial depth8:", np.array_equal(p8,id_8),
              "nontrivial depth9:", not np.array_equal(p9,id_9),
              "trivial depth9:", np.array_equal(p9,id_9),
              "nontrivial depth10:", not np.array_equal(p10,id_10),
              "trivial depth10:", np.array_equal(p10,id_10))

if __name__ == '__main__':
    main()
