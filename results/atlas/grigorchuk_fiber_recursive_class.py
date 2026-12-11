#!/usr/bin/env python3
"""Class exponent of the corrected Grigorchuk-fibered tower.

    G_1 = D_8,
    G_d = G_{d-1} x_{C_2} (A_{m_d} wr C_2),   m_d = |G_{d-1}|.

The top is the previous level group, so the projections are nested and
the tower is a valid level system.  The kernel of G_d -> G_{d-1} is
A_{m_d}^2.  The class number is bounded by

    k(G_d) <= k(G_{d-1}) k(A_{m_d} wr C_2),

and the order is |G_{d-1}| |A_{m_d}|^2.

Outputs: grigorchuk_fiber_recursive_class.json and .tsv.
"""

import json
import math
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "grigorchuk_fiber_recursive_class.json")
TSV = os.path.join(HERE, "grigorchuk_fiber_recursive_class.tsv")


def log_partition(m):
    if m < 10:
        small = {1: 0.0, 2: math.log(2), 3: math.log(3),
                 4: math.log(5), 5: math.log(7), 6: math.log(11),
                 7: math.log(15), 8: math.log(22), 9: math.log(30)}
        return small[m]
    return math.pi * math.sqrt(2.0 * m / 3.0) - math.log(4.0 * m * math.sqrt(3.0))


def log_alt(m):
    return math.lgamma(m + 1.0) - math.log(2.0)


def main():
    # Level 1: D_8, order 8, five classes.
    log_order = math.log(8.0)
    log_k = math.log(5.0)
    rows = [dict(d=1, m=None, log_k=log_k, log_order=log_order,
                 alpha=log_k / log_order, note="D_8")]

    # d = 2: m = |G_1| = 8.
    m = 8.0
    lp = log_partition(m)
    log_k = log_k + 2.0 * lp - math.log(2.0)
    log_order = log_order + 2.0 * log_alt(m)
    rows.append(dict(d=2, m=m, log_k=log_k, log_order=log_order,
                     alpha=log_k / log_order, note="G_1 x (A_8 wr C_2)"))

    # d = 3: m = |G_2| = 8 |A_8|^2.
    m = 8.0 * (math.factorial(8) // 2) ** 2
    lp = log_partition(m)
    log_k = log_k + 2.0 * lp - math.log(2.0)
    log_order = log_order + 2.0 * log_alt(m)
    rows.append(dict(d=3, m=m, log_k=log_k, log_order=log_order,
                     alpha=log_k / log_order, note="G_2 x (A_m wr C_2)"))

    # d = 4: m = |G_3| is too large for a float.  The exponent is
    # approx 2 log p(m) / (2 log|A_m|), computed in log space.
    log_m = log_order
    log_logp = (math.log(math.pi) + 0.5 * (math.log(2.0) + log_m
                                           - math.log(3.0)))
    log_logalt = log_m + math.log(log_m - 1.0)
    log_alpha = log_logp - log_logalt
    rows.append(dict(d=4, m=None, m_log=log_m,
                     log_alpha=log_alpha,
                     alpha=None, note="G_3 x (A_m wr C_2)"))

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="grigorchuk_fiber_recursive_class",
        construction="G_1=D_8, G_d=G_{d-1} x_{C_2} (A_{m_d} wr C_2)",
        m_choice="m_d = |G_{d-1}|",
        rows=rows,
        note="upper bound; p(m) uses Hardy-Ramanujan; d=4 in log space",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("d\tm\talpha\tlog_alpha\n")
        for r in rows:
            if r["alpha"] is not None:
                if r["m"] is not None:
                    fh.write("%d\t%d\t%.9g\t\n"
                             % (r["d"], r["m"], r["alpha"]))
                else:
                    fh.write("%d\t-\t%.9g\t\n"
                             % (r["d"], r["alpha"]))
            else:
                fh.write("%d\texp(%.6g)\t\t%.6g\n"
                         % (r["d"], r["m_log"], r["log_alpha"]))
    for r in rows:
        if r["alpha"] is not None:
            if r["m"] is not None:
                print("d=%d m=%d alpha=%.6g"
                      % (r["d"], r["m"], r["alpha"]))
            else:
                print("d=%d m=-\talpha=%.6g" % (r["d"], r["alpha"]))
        else:
            print("d=%d m=exp(%.6g) log_alpha=%.6g"
                  % (r["d"], r["m_log"], r["log_alpha"]))


if __name__ == "__main__":
    main()
