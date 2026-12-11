#!/usr/bin/env python3
"""Class exponent of the Grigorchuk-fibered alternating family.

    G_d = Gamma_{d-1} x_{C_2} (A_{m_d} wr C_2),   m_d = |Gamma_{d-1}|.

The kernel of G_d -> Gamma_{d-1} is A_{m_d}^2, so the finite
lamplighter is bounded by C_2 wr C_2.  The class number is bounded by

    k(G_d) <= k(Gamma_{d-1}) k(A_{m_d} wr C_2),

and the order is |Gamma_{d-1}| |A_{m_d}|^2.  The base term dominates
when m_d grows, so the quotient exponent should tend to zero.

Gamma level data: orders and class numbers from grigorchuk_infinite_growth.

Outputs: grigorchuk_fiber_class.json and .tsv.
"""

import json
import math
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "grigorchuk_fiber_class.json")
TSV = os.path.join(HERE, "grigorchuk_fiber_class.tsv")

# level n: (order, classes)
GRIG = {
    1: (2, 2),
    2: (8, 5),
    3: (128, 20),
    4: (4096, 61),
    5: (2 ** 22, 619),
    6: (2 ** 42, 61216),
}


def log_partition(m):
    """Hardy-Ramanujan log p(m) for large m."""
    if m < 10:
        # exact small values
        small = {1: 0.0, 2: math.log(2), 3: math.log(3),
                 4: math.log(5), 5: math.log(7), 6: math.log(11),
                 7: math.log(15), 8: math.log(22), 9: math.log(30)}
        return small[m]
    return math.pi * math.sqrt(2.0 * m / 3.0) - math.log(4.0 * m * math.sqrt(3.0))


def log_alt(m):
    """log |A_m| = log(m!/2)."""
    return math.lgamma(m + 1.0) - math.log(2.0)


def main():
    rows = []
    for d in range(3, 8):
        n = d - 1
        if n not in GRIG:
            break
        order_g, k_g = GRIG[n]
        m = order_g
        log_p = log_partition(m)
        log_k = math.log(k_g) + 2.0 * log_p - math.log(2.0)
        log_order = math.log(order_g) + 2.0 * log_alt(m)
        rows.append(dict(d=d, gamma_level=n, m=m,
                         log_k=log_k, log_order=log_order,
                         alpha=log_k / log_order))

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="grigorchuk_fiber_class",
        construction="G_d = Gamma_{d-1} x_{C_2} (A_{m_d} wr C_2)",
        m_choice="m_d = |Gamma_{d-1}|",
        grig={str(k): v for k, v in GRIG.items()},
        rows=rows,
        note="upper bound; p(m) uses Hardy-Ramanujan",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("d\tgamma_level\tm\talpha\n")
        for r in rows:
            fh.write("%d\t%d\t%d\t%.9g\n"
                     % (r["d"], r["gamma_level"], r["m"], r["alpha"]))
    for r in rows:
        print("d=%d Gamma_%d m=%d alpha=%.6g"
              % (r["d"], r["gamma_level"], r["m"], r["alpha"]))


if __name__ == "__main__":
    main()
