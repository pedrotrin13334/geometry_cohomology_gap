#!/usr/bin/env python3
"""Class exponent of the contracting alternating-top family.

The level groups are G_d = G_{d-1} wr A_{m_d}.  The linear choice
m_d = d+4 uses the exact census profiles for A_6..A_10.  The fast
choice m_d = k_{d-1} uses the coloured-partition saddle point

    log p_c(c) = kappa c + o(c),   kappa = 1.6776014.

Outputs: contracting_top_class.json and .tsv.
"""

import json
import math
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILES = os.path.join(HERE, "profiles_census")
OUT = os.path.join(HERE, "contracting_top_class.json")
TSV = os.path.join(HERE, "contracting_top_class.tsv")

KAPPA = 1.6776013556246565


def parse_profile(name):
    rows = []
    buf = ""
    for raw in open(os.path.join(PROFILES, name + ".tsv")):
        line = raw.rstrip("\n")
        if line.endswith("\\"):
            buf += line[:-1]
            continue
        line = buf + line
        buf = ""
        parts = line.split("\t")
        if parts[0] == "PROF":
            hist = [int(x) for x in parts[5].split(",")] if parts[5] else []
            rows.append(dict(csize=int(parts[3]), hist=hist))
    return rows


def wreath_class(cA, rows):
    total = 0
    for row in rows:
        s = sum(h * (cA ** n) for n, h in enumerate(row["hist"], 1) if h)
        if s % row["csize"]:
            raise ArithmeticError("nonintegral")
        total += s // row["csize"]
    return total


def main():
    profiles = {m: parse_profile("A%d" % m) for m in range(4, 11)}

    linear = []
    k = 5
    order = 60
    linear.append(dict(d=1, m=5, alpha=math.log(k) / math.log(order)))
    for d in range(2, 7):
        m = d + 4
        k = wreath_class(k, profiles[m])
        order = order ** m * (math.factorial(m) // 2)
        linear.append(dict(d=d, m=m,
                           alpha=math.log(k) / math.log(order)))

    fast = []
    fast.append(dict(d=1, m=5, alpha=math.log(5) / math.log(60),
                     approx=False))
    # d=2 is the exact A5 wr A5.
    fast.append(dict(d=2, m=5, alpha=math.log(337) / math.log(60 ** 6),
                     approx=False))
    logk = math.log(337)
    logorder = math.log(60 ** 6)
    # d=3: m = k_2 = 337.
    m = 337.0
    log_Am = math.lgamma(m + 1.0) - math.log(2.0)
    logk = KAPPA * m
    logorder = m * logorder + log_Am
    fast.append(dict(d=3, m=m, alpha=logk / logorder, approx=True))
    # d=4: m = k_3 = exp(logk).
    m = math.exp(logk)
    log_Am = math.lgamma(m + 1.0) - math.log(2.0)
    logk4 = KAPPA * m
    logorder4 = m * logorder + log_Am
    fast.append(dict(d=4, m=m, alpha=logk4 / logorder4, approx=True))
    # d=5: m = k_4 = exp(logk4), too large for a float.  The exponent
    # is kappa / (logorder4 + log m - 1), and log m = logk4.
    alpha5 = KAPPA / (logorder4 + logk4 - 1.0)
    fast.append(dict(d=5, m=None, m_log=logk4, alpha=alpha5,
                     approx=True))

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="contracting_top_class",
        construction="G_1=A5, G_d=G_{d-1} wr A_{m_d}",
        kappa=KAPPA, linear=linear, fast=fast,
        note="linear m_d uses exact census profiles; fast m_d=k_{d-1} "
             "uses the saddle point and is asymptotic",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("family\td\tm\talpha\tapprox\n")
        for r in linear:
            fh.write("linear\t%d\t%d\t%.9f\t0\n"
                     % (r["d"], r["m"], r["alpha"]))
        for r in fast:
            if r["m"] is None:
                fh.write("fast\t%d\texp(log k4)\t%.9g\t1\n"
                         % (r["d"], r["alpha"]))
            else:
                fh.write("fast\t%d\t%.6g\t%.9g\t%d\n"
                         % (r["d"], r["m"], r["alpha"],
                            1 if r["approx"] else 0))
    print("linear")
    for r in linear:
        print("d=%d m=%d alpha=%.9f" % (r["d"], r["m"], r["alpha"]))
    print("fast")
    for r in fast:
        ms = "exp(log k4)" if r["m"] is None else "%.6g" % r["m"]
        print("d=%d m=%s alpha=%.6g" % (r["d"], ms, r["alpha"]))


if __name__ == "__main__":
    main()
