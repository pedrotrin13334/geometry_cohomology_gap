#!/usr/bin/env python3
"""Reproduce the ramification split analysis from the split dumps.

Each nottingham_split_t.txt file records, for every conjugacy class of
the quotient of order 3^(t-1), the class size, whether the class splits
in the central C_3 extension to order 3^t, and the ramification data
(ram, coeff, second) of its standard representative.  The script prints
the same per-depth table that is in ram_analysis.out.

Usage: python3 -I ram_analysis.py [outfile]
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def parse(path):
    header = {}
    rows = []
    with open(path) as fh:
        lines = [ln.rstrip("\n") for ln in fh if ln.strip()]
    for ln in lines:
        if ln.startswith("p="):
            header["p"] = ln
        elif ln.startswith("quotient orbits"):
            header["quotient"] = ln
        elif ln.startswith("base orbits"):
            header["base"] = ln
        elif ln.startswith("classSize"):
            continue
        elif ln.startswith("splits="):
            header["splits"] = ln
        else:
            f = ln.split(",")
            if len(f) == 5:
                rows.append((int(f[0]), int(f[1]), int(f[2]),
                             int(f[3]), int(f[4])))
    return header, rows


def main():
    out = sys.stdout
    if len(sys.argv) > 1:
        out = open(sys.argv[1], "w")
    for t in (13, 14, 15, 16):
        path = os.path.join(HERE, "nottingham_split_%d.txt" % t)
        header, rows = parse(path)
        total = len(rows)
        nsplit = sum(r[1] for r in rows)
        print("t=%d base_classes=%d splits=%d residue=%d"
              % (t, total, nsplit, (1 - t) % 3), file=out)
        rams = sorted({r[2] for r in rows})
        for ram in rams:
            tot = sum(1 for r in rows if r[2] == ram)
            spl = sum(1 for r in rows if r[2] == ram and r[1] == 1)
            print("  ram %2d total %3d split %3d rate %.2f"
                  % (ram, tot, spl, spl / tot if tot else 0.0), file=out)
        # Palfy baseline split count: 9 for odd t, 27 for even t.
        base = 9 if t % 2 else 27
        print("  [check] splits - Palfy baseline = %d, delta_a = %d"
              % (nsplit - base, (nsplit - base) // 8), file=out)
    if out is not sys.stdout:
        out.close()


if __name__ == "__main__":
    main()
