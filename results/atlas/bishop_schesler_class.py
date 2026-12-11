#!/usr/bin/env python3
"""Class exponent of the Bishop-Schesler wreath tower.

The level group is an iterated wreath product

    W_n = Alt(d_0) wr Alt(d_1) wr ... wr Alt(d_{n-1}),

with the top Alt(d_0) acting on d_0 points and the deeper groups in the
base.  The class number of one wreath step is computed by the exact
Burnside profile when the degree is at most 10 and the base class
number is small.  Otherwise the leading identity term

    k(W wr Alt(b)) ~ k(W)^b / |Alt(b)|

is used.  The script prints the top exponent for increasing depth for
a fast and a linear degree sequence.
"""

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from imprimitive_stall import parse_profile, wreath_class, log_int  # noqa


def log_alt(b):
    return math.lgamma(b + 1.0) - math.log(2.0)


def log_partition(b):
    if b < 10:
        small = {1: 0.0, 2: math.log(2), 3: math.log(3),
                 4: math.log(5), 5: math.log(7), 6: math.log(11),
                 7: math.log(15), 8: math.log(22), 9: math.log(30)}
        return small[b]
    return math.pi * math.sqrt(2.0 * b / 3.0) - math.log(4.0 * b * math.sqrt(3.0))


def exponent(seq, profiles):
    """seq is top to bottom.  Returns the top exponent."""
    b = seq[-1]
    lk = log_partition(b)
    lL = log_alt(b)
    for b in reversed(seq[:-1]):
        if b <= 10 and lk < 80.0:
            k = int(round(math.exp(lk)))
            rows = profiles[b]
            kk = wreath_class(k, rows)
            lk = log_int(kk)
            order = (int(round(math.exp(lL))) ** b) * math.factorial(b) // 2
            lL = log_int(order)
        else:
            lk = b * lk - log_alt(b)
            lL = b * lL + log_alt(b)
    return lk / lL


def main():
    profiles = {b: parse_profile("A%d" % b) for b in range(4, 11)}
    fast = [5, 10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7]
    linear = [5, 6, 7, 8, 9, 10, 20, 100, 1000]
    for name, seq in (("fast", fast), ("linear", linear)):
        print(name)
        for n in range(2, len(seq) + 1):
            e = exponent(seq[:n], profiles)
            print("  n=%d d_top=%d d_bottom=%d alpha=%.6g"
                  % (n, seq[0], seq[n - 1], e))


if __name__ == "__main__":
    main()
