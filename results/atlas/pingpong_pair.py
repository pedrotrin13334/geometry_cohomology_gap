#!/usr/bin/env python3
"""Search for a self-similar ping-pong pair in the symbolic model.

The model is the one-level section recursion from pingpong_sections.py.
A word has a recursive support: the set of first-level vertices whose
section contains the recursive generator H.  A candidate ping-pong pair
(u,v) must have disjoint recursive supports, and each must move the
other's recursive support off its own support at the top level.

This is a finite diagnostic.  It does not prove a free subgroup.  It
records whether the simplest self-similar ping-pong pattern occurs.

Outputs: pingpong_pair.json and pingpong_pair.tsv.
"""

import json
import os
from datetime import datetime, timezone

from pingpong_sections import compose, gens, identity

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pingpong_pair.json")
TSV = os.path.join(HERE, "pingpong_pair.tsv")

RMAX = 7


def supp(elem):
    return frozenset(i for i, s in enumerate(elem[1]) if 'H' in s)


def image(perm, s):
    return frozenset(perm[i] for i in s)


def main():
    g = gens()
    ident = identity()
    seen = {ident: ''}
    frontier = [(ident, '')]
    words = [('', ident)]
    for length in range(1, RMAX + 1):
        nxt = []
        for elem, word in frontier:
            for name, gen in g.items():
                new = compose(elem, gen)
                if new in seen:
                    continue
                w = word + name
                seen[new] = w
                nxt.append((new, w))
                words.append((w, new))
        frontier = nxt
        print("L=%d ball=%d" % (length, len(seen)), flush=True)

    candidates = []
    n = len(words)
    for i in range(n):
        wi, ui = words[i]
        si = supp(ui)
        if not si:
            continue
        pi = ui[0]
        for j in range(i + 1, n):
            wj, vj = words[j]
            sj = supp(vj)
            if not sj or si & sj:
                continue
            pj = vj[0]
            if image(pi, sj) & si:
                continue
            if image(pj, si) & sj:
                continue
            candidates.append(dict(u=wi, v=wj,
                                   supp_u=sorted(si),
                                   supp_v=sorted(sj)))
    print("candidates", len(candidates))
    for c in candidates[:20]:
        print(c)

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="pingpong_pair",
        model="one-level symbolic section model",
        rmax=RMAX,
        ball=len(seen),
        candidates=len(candidates),
        examples=candidates[:50],
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("u\tv\tsupp_u\tsupp_v\n")
        for c in candidates:
            fh.write("%s\t%s\t%s\t%s\n"
                     % (c["u"], c["v"],
                        ",".join(map(str, c["supp_u"])),
                        ",".join(map(str, c["supp_v"]))))
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
