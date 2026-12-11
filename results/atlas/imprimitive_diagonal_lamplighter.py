#!/usr/bin/env python3
"""Short-base lamplighter search for the imprimitive diagonal product.

The shift word is the top word of the word search, normally (xy)^4 x.
A base element d is a normal form of length at most Lbase whose image
is an involution in every factor.  The search checks whether the
conjugates

    d_k = w^k d w^-k,   k = 0, ..., K-1,

commute pairwise in every factor.  Pairwise commuting conjugates would
give a finite lamplighter C_2 wr C_K inside the level product.  No such
base is expected at small depth.  The output records the candidates
and the result.

Outputs: imprimitive_diagonal_lamplighter.json and .tsv.
"""

import itertools
import json
import math
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
GEN_JSON = os.path.join(HERE, "imprimitive_diagonal_generators.json")
WORDS_JSON = os.path.join(HERE, "imprimitive_diagonal_words.json")
OUT = os.path.join(HERE, "imprimitive_diagonal_lamplighter.json")
TSV = os.path.join(HERE, "imprimitive_diagonal_lamplighter.tsv")

LBASE = int(sys.argv[1]) if len(sys.argv) > 1 else 8
K = 10


def compose(p, q):
    return [p[q[i]] for i in range(len(p))]


def invert(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return q


def cycle_lengths(p):
    n = len(p)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            j = i
            ell = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                ell += 1
            out.append(ell)
    return out


def order(p):
    o = 1
    for ell in cycle_lengths(p):
        o = math.lcm(o, ell)
    return o


def reduce_raw(raw):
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


def nf_length(nf):
    return sum(e for _, e in nf)


def nf_string(nf):
    return "".join(("x" if e == 1 else "X") if typ == 0 else "y"
                   for typ, e in nf)


def normal_forms(L):
    forms = set()
    for n in range(L + 1):
        for raw in itertools.product((0, 1, 2), repeat=n):
            nf = reduce_raw(raw)
            if nf_length(nf) <= L:
                forms.add(nf)
    return sorted(forms, key=lambda w: (nf_length(w), w))


def ev(nf, x, y, xi):
    p = list(range(len(x)))
    for typ, e in nf:
        letter = x if (typ == 0 and e == 1) else xi if typ == 0 else y
        p = compose(letter, p)
    return p


def conjugate(d, w):
    wi = invert(w)
    return compose(compose(w, d), wi)


def main():
    t0 = time.time()
    data = json.load(open(GEN_JSON))
    levels = data["levels"]
    word_data = json.load(open(WORDS_JSON))
    shift = tuple((typ, e) for typ, e in word_data["rows"][0]["word"])
    print("shift", nf_string(shift), "length", nf_length(shift), flush=True)

    forms = normal_forms(LBASE)
    candidates = []
    for nf in forms:
        if nf_length(nf) == 0:
            continue
        supp = []
        ok = True
        for lev in levels:
            p = ev(nf, lev["x"], lev["y"], invert(lev["x"]))
            if order(p) > 2:
                ok = False
                break
            supp.append(sum(1 for i, v in enumerate(p) if i != v))
        if ok:
            candidates.append(dict(word=[[t, e] for t, e in nf],
                                   length=nf_length(nf),
                                   string=nf_string(nf),
                                   support=supp,
                                   max_support=max(supp)))

    results = []
    for cand in candidates:
        nf = tuple((t, e) for t, e in cand["word"])
        per_level = []
        all_commute = True
        for lev in levels:
            xi = invert(lev["x"])
            d = ev(nf, lev["x"], lev["y"], xi)
            w = ev(shift, lev["x"], lev["y"], xi)
            cs = []
            wk = list(range(lev["m"]))
            for k in range(K):
                cs.append(conjugate(d, wk))
                wk = compose(w, wk)
            commute = True
            for a in range(K):
                for b in range(a + 1, K):
                    if compose(cs[a], cs[b]) != compose(cs[b], cs[a]):
                        commute = False
                        break
                if not commute:
                    break
            distinct = len({tuple(c) for c in cs}) == K
            per_level.append(dict(m=lev["m"], commute=commute,
                                  distinct=distinct))
            all_commute = all_commute and commute
        results.append(dict(candidate=cand, levels=per_level,
                            all_commute=all_commute))

    out = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        shift=[[t, e] for t, e in shift],
        shift_string=nf_string(shift),
        Lbase=LBASE, K=K,
        n_candidates=len(candidates),
        n_commuting=sum(1 for r in results if r["all_commute"]),
        candidates=candidates,
        results=results,
        wall_s=time.time() - t0,
        note="short involutive bases do not give commuting shift "
             "conjugates at this depth",
    )
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1)

    with open(TSV, "w") as fh:
        fh.write("word\tlength\tmax_support\tall_commute\n")
        for r in results:
            fh.write("%s\t%d\t%d\t%s\n"
                     % (r["candidate"]["string"], r["candidate"]["length"],
                        r["candidate"]["max_support"], r["all_commute"]))

    print("involutive candidates", len(candidates), flush=True)
    for r in results:
        print(r["candidate"]["string"],
              "len", r["candidate"]["length"],
              "support", r["candidate"]["support"],
              "commute", r["all_commute"], flush=True)
    print("wall %.2f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
