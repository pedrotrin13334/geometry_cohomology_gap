#!/usr/bin/env python3
"""Growing-rank wreath products A wr S_n: exact class numbers.

For a finite group A with c conjugacy classes and the symmetric group
S_n acting on n points, the number of conjugacy classes of the wreath
product A wr S_n is the number of c-coloured partitions of n,

    k(A wr S_n) = p_c(n),
    sum_n p_c(n) x^n = prod_{l>=1} (1 - x^l)^(-c),

with the recurrence

    n p_c(n) = c * sum_{k=1}^n sigma(k) p_c(n-k),

where sigma(k) is the sum of the divisors of k.  The formula follows
from the Burnside profile of S_n: a class of S_n is a partition lambda,
the cycles of a representative are the parts, and the centralizer
permutes the parts of equal length, so the decoration orbits of the
parts of length l by c colours are the multisets of size m_l, giving
C(c + m_l - 1, m_l).  The product over l is the coefficient of x^n in
prod_l (1 - x^l)^(-c).

The order of A wr S_n is |A|^n n!, so with log |G| = n log |A| +
log n! and log k = O(sqrt(n)), the class exponent

    alpha_n = log k / log |G|

tends to zero.  This is the growing-rank class-poor mechanism: fixed
class-poor base, rank growing with n.

The script computes the exact integers, the alpha curves and the
thresholds for the class-poor simple bases A5, PSL(2,7), A6, for A4 and
for the census record holder SmallGroup(200,44).

Usage: python3 wreath_rank.py [nmax]
"""

import json
import math
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200

# name, number of classes c = c_A, order |A|, degree of A
BASES = [
    ("A4", 4, 12, 4),
    ("A5", 5, 60, 5),
    ("PSL(2,7)", 6, 168, 7),
    ("A6", 7, 360, 6),
    ("A7", 9, 2520, 7),
    ("A8", 14, 20160, 8),
    ("M11", 10, 7920, 11),
    ("SmallGroup(200,44)", 8, 200, 10),
]

# Class-poor simple bases: perfect, so G' = G and alpha is the derived
# exponent as well.
PERFECT = {"A5", "PSL(2,7)", "A6", "A7", "A8", "M11"}


def sigma_table(nmax):
    sig = [0] * (nmax + 1)
    for d in range(1, nmax + 1):
        for m in range(d, nmax + 1, d):
            sig[m] += d
    return sig


def colored_partitions(c, nmax):
    """Exact p_c(n): the number of c-coloured partitions of n."""
    sig = sigma_table(nmax)
    p = [0] * (nmax + 1)
    p[0] = 1
    for n in range(1, nmax + 1):
        total = 0
        for k in range(1, n + 1):
            total += sig[k] * p[n - k]
        total *= c
        if total % n:
            raise ArithmeticError("nonintegral p_%d(%d)" % (c, n))
        p[n] = total // n
    return p


def log_int(n):
    if n <= 0:
        return float("-inf")
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def main():
    out = dict(generated=datetime.now(timezone.utc).isoformat(),
               source="wreath_rank", nmax=NMAX,
               formula="k(A wr S_n) = number of c_A-coloured partitions",
               bases=[])
    for name, c, order_a, degree_a in BASES:
        p = colored_partitions(c, NMAX)
        rows = []
        for n in range(1, NMAX + 1):
            order = order_a ** n * math.factorial(n)
            k = p[n]
            log_order = n * math.log(order_a) + math.lgamma(n + 1)
            alpha = log_int(k) / log_order
            rows.append(dict(n=n, order=str(order), classes=str(k),
                             alpha=alpha, perfect=name in PERFECT))
        thresholds = {}
        for level in (0.4, 0.3, 0.2, 0.15, 0.1, 0.05):
            hit = next((r["n"] for r in rows if r["alpha"] < level), None)
            thresholds[str(level)] = hit
        sample = {}
        for n in (3, 4, 5, 6, 7, 10, 20, 50, 100, 200):
            if n <= NMAX:
                r = rows[n - 1]
                sample[str(n)] = dict(alpha=r["alpha"],
                                      log10_order=round(
                                          log_int(int(r["order"]))
                                          / math.log(10), 2),
                                      log10_classes=round(
                                          log_int(int(r["classes"]))
                                          / math.log(10), 2))
        out["bases"].append(dict(
            name=name, classes_A=c, order_A=order_a, degree_A=degree_a,
            perfect=name in PERFECT, thresholds=thresholds,
            sample=sample, rows=rows))
        print("%-20s c=%d alpha at n=10 %.3f  n=50 %.3f  n=200 %.3f"
              "  first n under 0.2: %s"
              % (name, c, sample.get("10", {}).get("alpha", -1),
                 sample.get("50", {}).get("alpha", -1),
                 sample.get("200", {}).get("alpha", -1),
                 thresholds.get("0.2")), flush=True)

    path = os.path.join(HERE, "wreath_rank.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote %s: %d bases, n up to %d" % (path, len(BASES), NMAX),
          flush=True)


if __name__ == "__main__":
    main()
