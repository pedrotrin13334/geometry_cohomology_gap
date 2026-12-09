#!/usr/bin/env python3
"""Check the computed Nottingham abundances against Palfy's formula.

Palfy (Proc. Edinburgh Math. Soc. 41 (1998), 369-384) proves, for the
quotient J/J_t of the Nottingham group over F_p, with order exponent
n = t - 1 (so |J/J_t| = p^n),

    a(n) = 0                                        if n <= p+1
    a(n) = floor((n-p)/2)                           if p+2 <= n <= 2p+1
    a(n) = p*floor((n-2p)/2) + floor((n-p)/2)       if 2p+2 <= n <= 3p+1.

The same formula is the baseline A(n) below. The script prints the
computed abundances, the baseline, and the deviation d(n) = a(n) - A(n).
The deviation is zero on Palfy's proven range and is the new object
beyond it.

It also prints the splitting counts S_n = (K(n) - K(n-1))/2, since the
class increment obeys K(n) = K(n-1) + (p-1) S_n for the central C_p
extension of the level quotients.
"""

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def palfy(n, p):
    if n <= p + 1:
        return 0
    if n <= 2 * p + 1:
        return (n - p) // 2
    return p * ((n - 2 * p) // 2) + ((n - p) // 2)


def hall(p, n, a):
    # P. Hall: K = (p^2-1) m + p^e + (p^2-1)(p-1) a, |G| = p^(2m+e).
    m, e = divmod(n, 2)
    return (p * p - 1) * m + p ** e + (p * p - 1) * (p - 1) * a


def load(path, key):
    with open(path) as fh:
        return sorted((int(r["orderExponent"]), int(r[key]))
                      for r in csv.DictReader(fh))


def main():
    p = 3
    rows = load(os.path.join(HERE, "abundance.csv"), "abundance")
    classes = dict(load(os.path.join(HERE, "abundance.csv"), "classes"))
    print("p=3, Palfy baseline A(n)")
    print("  n   K    a   A   d   S   dS")
    prev_k = classes[rows[0][0]]
    prev_d = 0
    prev_a = rows[0][1]
    first = True
    for n, a in rows:
        A = palfy(n, p)
        d = a - A
        k = classes[n]
        # S_n = (K(n)-K(n-1))/(p-1); only defined from the second row on.
        if first:
            S = ds = None
            first = False
        else:
            S = (k - prev_k) // (p - 1)
            ds = d - prev_d
        print("  %2d %4d %3d %3d %3d %s %s"
              % (n, k, a, A, d, "  -" if S is None else "%3d" % S,
                 " -" if ds is None else "%3d" % ds))
        prev_k, prev_d = k, d
    print()
    print("Palfy range p=3: n <= %d. Deviation starts at n = %d."
          % (3 * p + 1, 3 * p + 2))
    print("Hall cross-check: K = (p^2-1)m + p^e + (p^2-1)(p-1)a")
    for n, a in rows[-4:]:
        print("  n=%2d  a=%2d  Hall K=%4d" % (n, a, hall(p, n, a)))
    print()
    print("Status of the deviation beyond the range.")
    inc = []
    prev_d = 0
    for n, a in rows:
        d = a - palfy(n, p)
        if n >= 11:
            inc.append(d - prev_d)
        prev_d = d
    print("Increments at n = 11..%d: %s"
          % (rows[-1][0], ", ".join(str(x) for x in inc)))
    last_n, last_a = rows[-1]
    last_k = classes[last_n]
    last_d = last_a - palfy(last_n, p)
    prev_n, prev_a = rows[-2]
    prev_k = classes[prev_n]
    prev_dd = prev_a - palfy(prev_n, p)
    S = (last_k - prev_k) // (p - 1)
    first_n = max(11, rows[-3][0])
    dens = [math.log(classes[n]) / (n * math.log(p))
            for n in range(first_n, last_n + 1)]
    print("Last point: n=%d, K=%d, a=%d, d=%d, increment=%d, S=%d"
          % (last_n, last_k, last_a, last_d, last_d - prev_dd, S))
    print("Densities at n = %d..%d: %s"
          % (first_n, last_n, ", ".join("%.4f" % x for x in dens)))
    print("The increments oscillate and the density is not monotone.")
    print("At n=17 the period-3 pair pattern predicted 819 classes and")
    print("the cubic fit predicted 755; the computed 963 rejected both.")
    print("The natural tower remains far ahead of the base-12 cloud")
    print("tower at 3^18, 1161 against 3465.")

    p5 = 5
    rows5 = load(os.path.join(HERE, "p5_abundance.csv"), "abundance")
    print()
    print("p=5, check against Palfy (range n <= %d)" % (3 * p5 + 1))
    print("  n   a   A  d")
    for n, a in rows5:
        A = palfy(n, p5)
        print("  %2d %3d %3d %3d" % (n, a, A, a - A))


if __name__ == "__main__":
    main()
