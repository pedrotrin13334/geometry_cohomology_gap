#!/usr/bin/env python3
"""The imprimitive diagonal product.

At degree m_i = 24 * 2^i the two components are

    x_i = product of disjoint 3-cycles on a random triple system,
    y_i = product of disjoint transpositions on a random pair system.

Both are even and block-preserving, and for m >= 24 a random pair
generates A_{m_i}.  The diagonal product is

    G = <x, y> <= prod_i A_{m_i},
    x = (x_i),   y = (y_i).

The level factors remain the full alternating groups, so the quotient
exponent is the same as in the original diagonal product.  The
question is whether a fixed word in x, y acts as a long cycle in every
factor.  Such a word would be an infinite-order shift candidate and
could rebuild the lamplighter.  If every fixed word has bounded
cycles, the block-preserving generators have removed the shift.

Outputs
  imprimitive_diagonal_generators.json
  imprimitive_diagonal_product_check.g
  imprimitive_diagonal_words.json
  imprimitive_diagonal_words.tsv

Usage: python3 -u imprimitive_diagonal_product.py [Lmax] [seed]
"""

import itertools
import json
import math
import os
import random
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
GEN_JSON = os.path.join(HERE, "imprimitive_diagonal_generators.json")
CHECK_G = os.path.join(HERE, "imprimitive_diagonal_product_check.g")
WORDS_JSON = os.path.join(HERE, "imprimitive_diagonal_words.json")
WORDS_TSV = os.path.join(HERE, "imprimitive_diagonal_words.tsv")

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 20261210

# m_i = 24 * 2^i
DEGREES = [24 * (2 ** i) for i in range(4)]


def perm_from_cycles(m, cycles):
    p = list(range(m))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return p


def random_block_generators(m, rng):
    """Random triple system for x and random pair system for y."""
    q = list(range(m))
    rng.shuffle(q)
    triples = [q[j:j + 3] for j in range(0, m, 3)]
    x = perm_from_cycles(m, triples)

    p = list(range(m))
    rng.shuffle(p)
    pairs = [p[j:j + 2] for j in range(0, m, 2)]
    y = perm_from_cycles(m, pairs)
    return x, y, triples, pairs


def invert(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return q


def compose(p, q):
    """p after q: (p o q)(i) = p[q[i]]."""
    return [p[q[i]] for i in range(len(p))]


def cycle_lengths(p):
    n = len(p)
    seen = [False] * n
    lengths = []
    for i in range(n):
        if not seen[i]:
            j = i
            ell = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                ell += 1
            lengths.append(ell)
    return lengths


def perm_order(p):
    o = 1
    for ell in cycle_lengths(p):
        o = math.lcm(o, ell)
    return o


def support_size(p):
    return sum(1 for i, v in enumerate(p) if i != v)


def reduce_raw(raw):
    """Reduce a raw letter word to the normal form of C_3 * C_2.

    A normal form is a tuple of syllables (type, exponent), where type
    0 means x^exponent with exponent 1 or 2, and type 1 means y.
    """
    syl = []
    for letter in raw:
        if letter in (0, 1):
            e = 1 if letter == 0 else 2
            if syl and syl[-1][0] == 0:
                ne = (syl[-1][1] + e) % 3
                syl.pop()
                if ne:
                    syl.append((0, ne))
            else:
                syl.append((0, e))
        else:
            if syl and syl[-1][0] == 1:
                syl.pop()
            else:
                syl.append((1, 1))
    return tuple(syl)


def normal_form_length(nf):
    return sum(e for _, e in nf)


def word_string(word):
    return "".join(("x" if e == 1 else "X") if typ == 0 else "y"
                   for typ, e in word)


def reduced_words(L):
    """All normal forms of letter length at most L in C_3 * C_2."""
    forms = set()
    for n in range(L + 1):
        for raw in itertools.product((0, 1, 2), repeat=n):
            nf = reduce_raw(raw)
            if normal_form_length(nf) <= L:
                forms.add(nf)
    return sorted(forms, key=lambda w: (normal_form_length(w), w))


def eval_word(nf, x, y, xinv):
    """Evaluate a normal form, returning a permutation.

    Letters are applied left to right.  x has order 3 and y order 2.
    """
    n = len(x)
    p = list(range(n))
    for typ, e in nf:
        if typ == 0:
            letter = x if e == 1 else xinv
        else:
            letter = y
        p = compose(letter, p)
    return p


def main():
    t0 = time.time()
    rng = random.Random(SEED)
    levels = []
    for m in DEGREES:
        x, y, triples, pairs = random_block_generators(m, rng)
        levels.append(dict(m=m, x=x, y=y, triples=triples, pairs=pairs))
        print("degree", m,
              "x order", perm_order(x),
              "y order", perm_order(y),
              "x support", support_size(x),
              "y support", support_size(y), flush=True)

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        seed=SEED, sequence="m_i = 24 * 2^i", levels=levels,
        note="random block-preserving generators of A_m",
    )
    with open(GEN_JSON, "w") as fh:
        json.dump(data, fh, indent=1)

    # GAP generation check.
    with open(CHECK_G, "w") as fh:
        fh.write("# generated by imprimitive_diagonal_product.py\n")
        fh.write("Print(\"# imprimitive diagonal product checks\\n\");\n")
        for lev in levels:
            m = lev["m"]
            xs = ",".join(str(v + 1) for v in lev["x"])
            ys = ",".join(str(v + 1) for v in lev["y"])
            fh.write("x := PermList([%s]);;\n" % xs)
            fh.write("y := PermList([%s]);;\n" % ys)
            fh.write("G := Group(x, y);;\n")
            fh.write("A := AlternatingGroup(%d);;\n" % m)
            fh.write("Print(\"M\\t%d\\tORDER\\t\", Size(G), \"\\tAM\\t\", "
                     "Size(A), \"\\tEQ\\t\", Size(G) = Size(A), \"\\n\");\n"
                     % m)
        fh.write("QUIT;\n")

    # Word search.
    words = reduced_words(LMAX)
    print("reduced words up to length", LMAX, ":", len(words), flush=True)
    xinvs = [invert(lev["x"]) for lev in levels]
    rows = []
    for w in words:
        perms = []
        for idx, lev in enumerate(levels):
            p = eval_word(w, lev["x"], lev["y"], xinvs[idx])
            lengths = cycle_lengths(p)
            mx = max(lengths) if lengths else 1
            perms.append(dict(m=lev["m"], maxcycle=mx,
                              order=perm_order(p),
                              support=support_size(p)))
        ratios = [d["maxcycle"] / d["m"] for d in perms]
        rows.append(dict(word=[[typ, e] for typ, e in w],
                         length=normal_form_length(w),
                         levels=perms,
                         min_ratio=min(ratios),
                         max_ratio=max(ratios),
                         max_order=max(d["order"] for d in perms)))
    rows.sort(key=lambda r: (r["min_ratio"], r["max_order"]), reverse=True)

    out = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        seed=SEED, Lmax=LMAX, degrees=DEGREES,
        n_words=len(words), rows=rows,
        note="word search for a fixed long-cycle shift in the "
             "imprimitive diagonal product",
    )
    with open(WORDS_JSON, "w") as fh:
        json.dump(out, fh, indent=1)
    with open(WORDS_TSV, "w") as fh:
        fh.write("word\tlength\tmin_ratio\tmax_ratio")
        for lev in levels:
            fh.write("\tmaxcycle_%d\torder_%d" % (lev["m"], lev["m"]))
        fh.write("\n")
        for r in rows:
            fh.write("%s\t%d\t%.6f\t%.6f"
                     % (word_string(r["word"]),
                        r["length"], r["min_ratio"], r["max_ratio"]))
            for d in r["levels"]:
                fh.write("\t%d\t%d" % (d["maxcycle"], d["order"]))
            fh.write("\n")

    print("top words by minimum cycle ratio")
    for r in rows[:10]:
        print("word", word_string(r["word"]),
              "len", r["length"],
              "min_ratio %.4f" % r["min_ratio"],
              "maxcycle",
              [d["maxcycle"] for d in r["levels"]],
              "order",
              [d["order"] for d in r["levels"]])
    print("wall %.2f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
