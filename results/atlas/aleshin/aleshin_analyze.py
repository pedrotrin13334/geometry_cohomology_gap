#!/usr/bin/env python3
"""Analyze the Aleshin level-group run.

Reads aleshin_raw.log (GAP stdout) and aleshin_time.log (GNU time stderr)
and writes aleshin_levels.json and aleshin_levels.tsv.

The Aleshin automaton is the 3-state binary automaton generating the
free group F3 (Vorobets-Vorobets 2007).  Its level groups are all
2-groups on the computed levels, so the census of alternating
composition factors finds nothing.  This is the binary case m = 2 of
the fixed-alphabet barrier: every level group of a self-similar group
on the binary tree is a subgroup of the iterated wreath product of C2,
hence solvable.
"""

import json
import os
import re
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "aleshin_raw.log")
TIME = os.path.join(HERE, "aleshin_time.log")
OUT = os.path.join(HERE, "aleshin_levels.json")
TSV = os.path.join(HERE, "aleshin_levels.tsv")


def factor(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def main():
    levels = []
    for line in open(RAW):
        if not line.startswith("ALES"):
            continue
        parts = line.rstrip("\n").split("\t")
        if len(parts) < 4:
            continue
        n = int(parts[1])
        order = int(parts[2])
        solvable = parts[3].strip() == "true"
        levels.append(dict(n=n, order=order, solvable=solvable,
                           factorization={str(p): e for p, e
                                          in sorted(factor(order).items())}))
    wall = None
    rss = None
    if os.path.exists(TIME):
        text = open(TIME).read()
        m = re.search(r"Elapsed \(wall clock\).*?: ([\d:.]+)", text)
        if m:
            bits = [float(x) for x in m.group(1).split(":")]
            wall = 0.0
            for x in bits:
                wall = wall * 60 + x
        m = re.search(r"Maximum resident set size \(kbytes\): (\d+)", text)
        if m:
            rss = int(m.group(1))
    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="aleshin_levels",
        automaton="Aleshin, 3 states a,b,c over {0,1}, free group F3",
        references=[
            "M. Vorobets and Ya. Vorobets, On a series of finite automata "
            "defining free transformation groups, 2007",
            "arXiv:2405.17695, the Aleshin automaton is the smallest "
            "binary automaton generating a free nonabelian group",
        ],
        trans=[[3, 2], [2, 3], [1, 1]],
        outs=["(1,2)", "(1,2)", "()"],
        wreath_recursion="a=(01)(c,b), b=(01)(b,c), c=(a,a)",
        method="FR ActivityPerm and GAP Size/IsSolvable",
        wall_s=wall, maxrss_kb=rss, levels=levels,
    )
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("n\torder\tsolvable\tfactorization\n")
        for r in levels:
            fact = " * ".join("%d^%d" % (int(p), e)
                              for p, e in r["factorization"].items())
            fh.write("%d\t%d\t%s\t%s\n"
                     % (r["n"], r["order"], r["solvable"], fact))
    print("wrote", OUT, "and", TSV)
    print("levels", len(levels), "wall", wall, "maxrss", rss)
    for r in levels:
        print(r["n"], r["order"], r["solvable"], r["factorization"])


if __name__ == "__main__":
    main()
