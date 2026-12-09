#!/usr/bin/env python3
"""Build the p=2 Nottingham abundance table from the enumerator outputs.

Reads nottingham_p2_small.out and nottingham_p2_ext.out (the class
numbers for T=2..24), converts to order exponent n = T-1, and computes
the abundance from P. Hall's formula for p=2,

    k(G) = 3 m + 2^e + 3 a,   |G| = 2^(2m+e).

Writes p2_abundance.csv and prints the Palfy comparison. Palfy's formula
for p=2 covers n <= 7. The deviation beyond it is the new data.

The splitting count is S_n = K(n) - K(n-1), because p-1 = 1.
"""

import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
STANDALONE = os.path.join(HERE, "standalone")


def palfy(n, p):
    if n <= p + 1:
        return 0
    if n <= 2 * p + 1:
        return (n - p) // 2
    return p * ((n - 2 * p) // 2) + ((n - p) // 2)


def parse(path):
    out = {}
    cur = None
    with open(path) as fh:
        for ln in fh:
            m = re.match(r"== (?:p=(\d+) )?T=(\d+)", ln.strip())
            if m:
                cur = int(m.group(2))
                continue
            m = re.search(r"classes=(\d+)", ln)
            if m and cur is not None:
                out[cur] = int(m.group(1))
    return out


def main():
    classes = {}
    for name in ("nottingham_p2_small.out", "nottingham_p2_ext.out", "nottingham_p2_ext2.out"):
        path = os.path.join(STANDALONE, name)
        if os.path.exists(path):
            classes.update(parse(path))
    rows = []
    for T in sorted(classes):
        n = T - 1
        k = classes[T]
        m, e = divmod(n, 2)
        rem = k - 3 * m - 2 ** e
        if rem < 0 or rem % 3:
            print("bad Hall value at T=%d n=%d k=%d" % (T, n, k))
            continue
        a = rem // 3
        rows.append((n, 2 ** n, k, a))
    with open(os.path.join(HERE, "p2_abundance.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["orderExponent", "order", "classes", "abundance"])
        w.writerows(rows)
    print("p=2 table: n=1..%d" % rows[-1][0])
    print("  n   K    a    A    d   S   dS")
    prev = None
    prev_d = 0
    for n, order, k, a in rows:
        A = palfy(n, 2)
        d = a - A
        if prev is None:
            S = ds = None
        else:
            S = k - prev
            ds = d - prev_d
        print("  %2d %4d %4d %4d %4d %s %s"
              % (n, k, a, A, d,
                 "  -" if S is None else "%4d" % S,
                 "  -" if ds is None else "%3d" % ds))
        prev = k
        prev_d = d


if __name__ == "__main__":
    main()
