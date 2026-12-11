#!/usr/bin/env python3
"""The imprimitive block-diagonal family and its class-number stall.

Construction:

    G_1 = A_5,
    G_d = (G_{d-1} wr A_{b_d})^c,   c = 2.

The top A_{b_d}^c is intransitive.  It fixes each block of the block
system setwise, so base elements in different blocks are never
conjugated across blocks.  A block contains b_d base copies.

Two parameter choices are compared:

  fixed blocks:   b_d = 5,
  growing blocks: b_d = d + 4.

For a top A_b and a base with k conjugacy classes, the census profile
gives the exact class number

    k(G wr A_b) = sum over classes [g] of A_b
                    (1/|C(g)|) * sum over centralizer classes [c]
                        |c^C| * k^{n_g(c)},

where n_g(c) is the number of cycles of c on the cycles of g.  The
profile files profiles_census/A4.tsv ... A10.tsv store the histograms.

Output: imprimitive_stall.json and imprimitive_stall.tsv.
"""

import json
import math
import os
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILES = os.path.join(HERE, "profiles_census")
OUT = os.path.join(HERE, "imprimitive_stall.json")
TSV = os.path.join(HERE, "imprimitive_stall.tsv")


def parse_profile(name):
    path = os.path.join(PROFILES, name + ".tsv")
    rows = []
    buf = ""
    for raw in open(path):
        line = raw.rstrip("\n")
        if line.endswith("\\"):
            buf += line[:-1]
            continue
        line = buf + line
        buf = ""
        parts = line.split("\t")
        if parts[0] == "PROF":
            hist = [int(x) for x in parts[5].split(",")] if parts[5] else []
            rows.append(dict(csize=int(parts[3]), cycles=int(parts[4]),
                             hist=hist))
    return rows


def wreath_class(cA, rows):
    total = 0
    for row in rows:
        s = 0
        for n, h in enumerate(row["hist"], start=1):
            if h:
                s += h * cA ** n
        if s % row["csize"]:
            raise ArithmeticError("nonintegral Burnside sum")
        total += s // row["csize"]
    return total


def log_int(n):
    n = int(n)
    if n <= 1:
        return 0.0
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def run_family(name, blocks, dmax, profiles):
    """blocks(d) gives b_d.  Returns rows and the final exact values."""
    k = 5                  # classes of G_1 = A_5
    order = 60             # |A_5|
    rows = [dict(d=1, b=5, log_order=log_int(order), log_k=log_int(k),
                 alpha=log_int(k) / log_int(order),
                 lamplighter=0, k=5, order=60)]
    for d in range(2, dmax + 1):
        b = blocks(d)
        rows_b = profiles[b]
        kb = wreath_class(k, rows_b)
        k = kb ** 2
        order = (order ** b * math.factorial(b) // 2) ** 2
        lo = log_int(order)
        lk = log_int(k)
        rows.append(dict(d=d, b=b, k=k, order=order,
                         log_order=lo, log_k=lk, alpha=lk / lo,
                         lamplighter=(b if b % 2 else b - 1)))
    return rows, k, order


def run_degree_family(dmax):
    """Blocks of size b_d = N_{d-1}, the degree of the previous level.

    The first wreath step is exact (b=5).  Later steps use the leading
    term k(G wr A_b) ~ k(G)^b / |A_b| for large b and large k, which is
    the dominant identity-class term of the Burnside sum.
    """
    rows = [dict(d=1, b=5, N=5, log_order=math.log(60.0),
                 log_k=math.log(5.0), alpha=math.log(5.0) / math.log(60.0),
                 lamplighter=0)]
    # d = 2 is the exact P_5 step.
    k = 337 ** 2
    order = 60 ** 12
    N = 2 * 5 * 5
    rows.append(dict(d=2, b=5, N=N, log_order=log_int(order),
                     log_k=log_int(k), alpha=log_int(k) / log_int(order),
                     lamplighter=5))
    lk = log_int(k)
    lo = log_int(order)
    for d in range(3, dmax + 1):
        b = N
        log_Ab = math.lgamma(b + 1.0) - math.log(2.0)
        lk = 2.0 * (b * lk - log_Ab)
        lo = 2.0 * (b * lo + log_Ab)
        N = 2 * N * b
        rows.append(dict(d=d, b=b, N=N, log_order=lo, log_k=lk,
                         alpha=lk / lo,
                         lamplighter=(b if b % 2 else b - 1)))
    return rows


def strip_big(rows):
    """Drop exact integers too large to stringify and store."""
    out = []
    for r in rows:
        s = dict(r)
        if isinstance(s.get("k"), int) and s["k"].bit_length() >= 10000:
            del s["k"]
        if isinstance(s.get("order"), int) and s["order"].bit_length() >= 10000:
            del s["order"]
        out.append(s)
    return out


def main():
    t0 = time.time()
    profiles = {}
    for b in range(4, 11):
        profiles[b] = parse_profile("A%d" % b)

    fixed, k_fixed, order_fixed = run_family("fixed", lambda d: 5, 6, profiles)
    growing, _, _ = run_family("growing", lambda d: d + 4, 6, profiles)
    degree = run_degree_family(8)

    # Log-space continuation of the fixed-b family, where the leading
    # term P_5(k) = k^5/60 + (25/12)k^3 + (1/2)k^2 + (12/5)k is enough.
    # We keep the exact correction 125/k^2 + 30/k^3 + 144/k^4 inside
    # the log, so the continuation is accurate to many digits.
    cont = []
    k_fixed = fixed[-1]["k"]
    order_fixed = fixed[-1]["order"]
    lk = log_int(k_fixed)
    lo = log_int(order_fixed)
    for d in range(fixed[-1]["d"] + 1, 11):
        # log P_5(k) = 5 log k - log 60 + log(1 + 125/k^2 + 30/k^3 + 144/k^4)
        if k_fixed.bit_length() < 1024:
            corr = (125.0 / k_fixed ** 2 + 30.0 / k_fixed ** 3
                    + 144.0 / k_fixed ** 4)
        else:
            corr = 0.0
        lk = 2.0 * (5.0 * lk - math.log(60.0) + math.log1p(corr))
        lo = 10.0 * lo + 2.0 * math.log(60.0)
        cont.append(dict(d=d, b=5, alpha=lk / lo, log_k=lk, log_order=lo))
        if k_fixed.bit_length() < 1024:
            k_fixed = wreath_class(k_fixed, profiles[5]) ** 2

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="imprimitive_stall",
        construction="G_1=A5, G_d=(G_{d-1} wr A_{b_d})^2",
        fixed=strip_big(fixed), growing=strip_big(growing),
        degree=strip_big(degree), fixed_continuation=cont,
        wall_s=time.time() - t0,
        note="fixed blocks keep the lamplighter bounded but the exponent "
             "stalls at a positive limit; growing blocks drive the "
             "exponent down but the lamplighter size b_d grows",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1, default=str)

    with open(TSV, "w") as fh:
        fh.write("family\td\tb\tlog_k\tlog_order\talpha\tlamplighter\n")
        for fam, rows in (("fixed", fixed), ("growing", growing)):
            for r in rows:
                fh.write("%s\t%d\t%d\t%.6f\t%.6f\t%.9f\t%d\n"
                         % (fam, r["d"], r["b"], r["log_k"],
                            r["log_order"], r["alpha"], r["lamplighter"]))
        for r in cont:
            fh.write("fixed\t%d\t5\t%.6f\t%.6f\t%.9f\t5\n"
                     % (r["d"], r["log_k"], r["log_order"], r["alpha"]))
        for r in degree:
            fh.write("degree\t%d\t%d\t%.6f\t%.6f\t%.9f\t%d\n"
                     % (r["d"], r["b"], r["log_k"], r["log_order"],
                        r["alpha"], r["lamplighter"]))

    print("fixed blocks (b=5)")
    for r in fixed + cont:
        print("d=%2d  b=%2d  alpha=%.9f  lamplighter=%d"
              % (r["d"], r["b"], r["alpha"], r.get("lamplighter", 5)))
    print("growing blocks (b=d+4)")
    for r in growing:
        print("d=%2d  b=%2d  alpha=%.9f  lamplighter=%d"
              % (r["d"], r["b"], r["alpha"], r["lamplighter"]))
    print("degree blocks (b=N_{d-1})")
    for r in degree:
        print("d=%2d  b=%d  alpha=%.9f  lamplighter=%d"
              % (r["d"], r["b"], r["alpha"], r["lamplighter"]))
    print("wall %.3f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
