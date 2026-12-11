#!/usr/bin/env python3
"""Validation of the growing-root subexponential candidate.

Part 1: exact p_c(c) for growing c, checking that log p_c(c)/c
approaches the saddle constant kappa.

Part 2: the exact level-2 decay.  For a fixed block group A the
level-2 quotient is A wr S_n, with

    k(A wr S_n) = p_{c_A}(n),
    |A wr S_n| = |A|^n n!,
    alpha_n = log p_{c_A}(n) / (n log|A| + log n!).

The table shows alpha_n decreasing with n for A = C2, A4, A5.

Writes growing_root_validation.json and growing_root_validation.tsv.
"""

import json
import math
import os
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "growing_root_validation.json")
TSV = os.path.join(HERE, "growing_root_validation.tsv")

KAPPA = 1.6776013556246565


def sigma(n):
    total = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            total += d
            if d * d != n:
                total += n // d
        d += 1
    return total


def pcol(c, n):
    p = [0] * (n + 1)
    p[0] = 1
    sig = [0] + [sigma(k) for k in range(1, n + 1)]
    for m in range(1, n + 1):
        t = 0
        for k in range(1, m + 1):
            t += sig[k] * p[m - k]
        p[m] = c * t // m
    return p[n]


def main():
    start = time.time()
    convergence = []
    for c in [100, 200, 500, 506, 1000, 2000]:
        t0 = time.time()
        v = pcol(c, c)
        ratio = math.log(abs(v)) / c
        convergence.append(dict(
            c=c, digits=len(str(v)), ratio=ratio,
            kappa_minus=KAPPA - ratio, seconds=time.time() - t0,
        ))
        print("c", c, "digits", len(str(v)),
              "ratio %.9f" % ratio, "gap %.6f" % (KAPPA - ratio),
              "%.2f s" % (time.time() - t0), flush=True)

    bases = [
        ("C2", 2, 2),
        ("A4", 4, 12),
        ("A5", 5, 60),
    ]
    level2 = []
    ns = [5, 10, 20, 50, 100, 200]
    for name, c, order in bases:
        for n in ns:
            k = pcol(c, n)
            ln_order = n * math.log(order) + math.lgamma(n + 1)
            alpha = math.log(k) / ln_order
            level2.append(dict(base=name, c_A=c, order=order, n=n,
                               k=str(k), alpha=alpha))
            print(name, "n", n, "alpha %.6f" % alpha, flush=True)

    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="growing_root_validation",
        kappa=KAPPA,
        convergence=convergence,
        level2=level2,
        wall_s=time.time() - start,
    )
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("# convergence: log p_c(c)/c against kappa\n")
        fh.write("c\tdigits\tratio\tkappa_minus\n")
        for r in convergence:
            fh.write("%d\t%d\t%.9f\t%.6f\n"
                     % (r["c"], r["digits"], r["ratio"], r["kappa_minus"]))
        fh.write("# level 2: k(A wr S_n)=p_{c_A}(n)\n")
        fh.write("base\tc_A\torder\tn\tk\talpha\n")
        for r in level2:
            fh.write("%s\t%d\t%d\t%d\t%s\t%.6f\n"
                     % (r["base"], r["c_A"], r["order"], r["n"],
                        r["k"], r["alpha"]))
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
