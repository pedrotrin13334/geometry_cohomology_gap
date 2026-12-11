#!/usr/bin/env python3
"""Ball growth of A_m with a 3-cycle and an m-cycle.

This is the local block of the fiber tower.  The script runs a BFS in
A_m with the two standard generators and their inverses and records the
ball sizes.  The ratios show whether the local block grows
exponentially or subexponentially.

Outputs: alt_block_growth.json and .tsv.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "alt_block_growth.json")
TSV = os.path.join(HERE, "alt_block_growth.tsv")

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 3000000


def cycle_perm(n, cyc):
    p = list(range(n))
    for a, b in zip(cyc, cyc[1:] + cyc[:1]):
        p[a] = b
    return np.array(p, dtype=np.uint8)


def main():
    rows = []
    for m in range(5, MMAX + 1):
        t0 = time.time()
        a = cycle_perm(m, [0, 1, 2])
        b = cycle_perm(m, list(range(m)))
        gens = [a, b, np.argsort(a).astype(np.uint8),
                np.argsort(b).astype(np.uint8)]
        ident = np.arange(m, dtype=np.uint8)
        ball = {ident.tobytes(): ident}
        frontier = [ident]
        sizes = [1]
        capped = False
        while frontier:
            nxt = []
            for x in frontier:
                for g in gens:
                    y = x[g]
                    key = y.tobytes()
                    if key not in ball:
                        ball[key] = y
                        nxt.append(y)
                        if len(ball) >= CAP:
                            capped = True
                            break
                if capped:
                    break
            frontier = nxt
            sizes.append(len(ball))
            if capped or not nxt:
                break
        rows.append(dict(m=m, order=len(ball), diameter=len(sizes) - 1,
                         sizes=sizes, capped=capped,
                         wall_s=time.time() - t0))
        print("m=%d order=%d diameter=%d capped=%s time=%.2f"
              % (m, len(ball), len(sizes) - 1, capped,
                 time.time() - t0), flush=True)
        print("  sizes", sizes, flush=True)

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="alt_block_growth",
        model="A_m with a 3-cycle and an m-cycle",
        rows=rows,
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("m\tR\tball\n")
        for r in rows:
            for R, s in enumerate(r["sizes"]):
                fh.write("%d\t%d\t%d\n" % (r["m"], R, s))
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
