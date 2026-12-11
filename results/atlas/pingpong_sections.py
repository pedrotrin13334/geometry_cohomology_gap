#!/usr/bin/env python3
"""Symbolic section search for the Bishop-Schesler recursion.

The model keeps one recursive generator H and one top permutation B.
The H generator has section H at the vertex 0 and a rooted section r at
the vertices 1 and 2.  The B generator permutes the three vertices and
has trivial sections.  The script enumerates words in H, B and B^-1 and
counts how many first-level sections contain the recursive H.

The point is to test the single-spine intuition.  If every word has H
in at most one first-level section, the group is effectively spinal.
If some word has H in two or more distinct sections, the group can have
several active spines and the free-subgroup route is not excluded.

Outputs: pingpong_sections.json and pingpong_sections.tsv.
"""

import json
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pingpong_sections.json")
TSV = os.path.join(HERE, "pingpong_sections.tsv")

N = 3
RMAX = 8
MAX_WORD = 24


def concat(a, b):
    """Concatenate two section words, capped."""
    w = tuple(a) + tuple(b)
    if len(w) > MAX_WORD:
        return w[:MAX_WORD]
    return w


def compose(g, h):
    """Compose g after h in the wreath recursion."""
    pi, s = g
    tau, t = h
    top = tuple(pi[tau[i]] for i in range(N))
    sec = tuple(concat(s[tau[i]], t[i]) for i in range(N))
    return (top, sec)


def identity():
    return ((0, 1, 2), ((), (), ()))


def gens():
    H = ((0, 1, 2), (('H',), ('r',), ('r',)))
    B = ((1, 2, 0), ((), (), ()))
    Bi = ((2, 0, 1), ((), (), ()))
    return {'H': H, 'B': B, 'b': Bi}


def h_count(elem):
    return sum(1 for s in elem[1] if 'H' in s)


def main():
    g = gens()
    ident = identity()
    seen = {ident: ''}
    frontier = [(ident, '')]
    rows = []
    examples = {}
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
                c = h_count(new)
                if c >= 2:
                    examples.setdefault(c, (w, [s for s in new[1]]))
        frontier = nxt
        maxc = max((h_count(e) for e, _ in frontier), default=0)
        rows.append(dict(length=length, ball=len(seen),
                         new=len(nxt), max_h_sections=maxc))
        print("L=%d ball=%d new=%d max_h_sections=%d"
              % (length, len(seen), len(nxt), maxc), flush=True)
        if not nxt:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="pingpong_sections",
        model="H section H at 0, r at 1,2; B a 3-cycle; B inverse",
        rmax=RMAX,
        rows=rows,
        examples={str(k): v for k, v in sorted(examples.items())},
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("length\tball\tnew\tmax_h_sections\n")
        for r in rows:
            fh.write("%d\t%d\t%d\t%d\n"
                     % (r["length"], r["ball"], r["new"],
                        r["max_h_sections"]))
    for k, v in sorted(examples.items()):
        print("example with %d H-sections: word=%s sections=%s"
              % (k, v[0], v[1]))
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
