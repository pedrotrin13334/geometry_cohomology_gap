#!/usr/bin/env python3
"""Verify the first extra law of the diagonal product.

With x^3 = 1, the first extra kernel word is

    (x^-1 y x y^-1)^2 = 1.

The script evaluates the word in A_m for m = 4, 8, ..., 1024 with the
standard generators (a 3-cycle and a cycle) and records the number of
moved points.  Zero means the law holds at that level.
"""

import json
import os
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "diagonal_product_law.json")
TSV = os.path.join(HERE, "diagonal_product_law.tsv")

WORD = (0, 0, 0, 0, 0, 2, 0, 3, 1, 2, 0, 3)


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


def main():
    t0 = time.time()
    rows = []
    for m in [4, 8, 16, 32, 64, 128, 256, 512, 1024]:
        a, b = alt(m)
        g = [a, inv(a), b, inv(b)]
        moved = 0
        for start in range(m):
            p = start
            for gi in reversed(WORD):
                p = g[gi][p]
            if p != start:
                moved += 1
        rows.append(dict(m=m, moved=moved, identity=(moved == 0)))
        print("m", m, "moved", moved, "identity", moved == 0, flush=True)
    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="diagonal_product_law",
        word=list(WORD),
        law="(x^-1 y x y^-1)^2 = 1 using x^3 = 1",
        rows=rows, wall_s=time.time() - t0,
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("m\tmoved\tidentity\n")
        for r in rows:
            fh.write("%d\t%d\t%s\n" % (r["m"], r["moved"], r["identity"]))
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
