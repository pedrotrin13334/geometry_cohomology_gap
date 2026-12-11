#!/usr/bin/env python3
"""Bound the class exponent of the fixed alternating tower.

The growing-degree obstruction says that a growing local degree leaves
the standard cloning-system theorem. The way around it is to fix the
local degree and take the local group large. The group V_d(A_d) is
finitely presented for each fixed d, and its level tower is the iterated
wreath product A_d wr A_d wr ... . The class exponent of that tower is
bounded above by log k(A_d) / log |A_d|, which tends to zero with d.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
RAW = DATA / "fixed_alternating_level2_raw.log"

D_MAX = 40


def classes_alternating(n: int) -> int:
    """Number of conjugacy classes of A_n.

    A partition of n gives an even class in S_n exactly when n minus the
    number of parts is even. It splits in A_n exactly when all parts are
    odd and distinct. The first count is a parity-refined partition DP,
    the second is a distinct-odd-part DP.
    """
    if n <= 2:
        return 1
    dp = [[0, 0] for _ in range(n + 1)]
    dp[0][0] = 1
    for part in range(1, n + 1):
        for s in range(part, n + 1):
            dp[s][0] += dp[s - part][1]
            dp[s][1] += dp[s - part][0]
    even = dp[n][n % 2]

    split = [0] * (n + 1)
    split[0] = 1
    for part in range(1, n + 1, 2):
        for s in range(n, part - 1, -1):
            split[s] += split[s - part]
    return even + split[n]


def log2_factorial(n: int) -> float:
    return math.lgamma(n + 1) / math.log(2)


def main():
    exact = {}
    if RAW.exists():
        for line in RAW.read_text().splitlines():
            if not line.startswith("FA\t"):
                continue
            parts = line.split("\t")
            if len(parts) != 4:
                continue
            _, d, order, k = parts
            d, order, k = int(d), int(order), int(k)
            exact[d] = (order, k, math.log2(k) / math.log2(order))

    rows = []
    for d in range(3, D_MAX + 1):
        k = classes_alternating(d)
        order_bits = log2_factorial(d) - 1.0
        upper = math.log2(k) / order_bits
        lower = ((d - 1) * math.log2(d) - order_bits) / (d * order_bits)
        e = exact.get(d)
        e_k, e_alpha = (None, None) if e is None else (e[1], e[2])
        rows.append((d, str(math.factorial(d) // 2), str(k), upper, lower,
                     e_k, e_alpha))

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS fixed_alternating_bounds")
    con.execute(
        """
        CREATE TABLE fixed_alternating_bounds (
          d INTEGER PRIMARY KEY,
          group_order TEXT,
          classes TEXT,
          upper_alpha REAL,
          lower_alpha REAL,
          level2_classes INTEGER,
          level2_alpha REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO fixed_alternating_bounds VALUES (?,?,?,?,?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# Fixed alternating tower",
        "",
        "The growing-degree tower is not finitely presented by the standard",
        "cloning-system theorem. The way around the obstruction is to fix",
        "the local degree and let the local group be large.",
        "",
        "For a fixed finite group `H <= S_d`, the iterated wreath tower",
        "",
        "    G_1 = H,   G_n = H wr G_(n-1)",
        "",
        "is the level tower of the Rover-Nekrashevych group `V_d(H)`. That",
        "group is finitely presented for every finite `H`. Take `H = A_d`.",
        "",
        "## The upper bound",
        "",
        "Every element of `H wr K` has a top part in `K` and a base part in",
        "`H^d`, where `d` is the degree of the action of `K`. The base has",
        "at most `k(H)^d` conjugacy classes, and conjugating by `K` can only",
        "merge them. Therefore",
        "",
        "    k(H wr K) <= k(K) k(H)^d.",
        "",
        "With `G_n = H wr G_(n-1)` the top group acts on `d^(n-1)` leaves,",
        "so",
        "",
        "    log k(G_n) <= log k(G_(n-1)) + d^(n-1) log k(H).",
        "",
        "Unrolling gives the geometric sum",
        "",
        "    log k(G_n) <= ((d^n - 1)/(d - 1)) log k(H).",
        "",
        "The order is",
        "",
        "    log |G_n| = ((d^n - 1)/(d - 1)) log |H|.",
        "",
        "Dividing, the factors cancel and",
        "",
        "    alpha_n <= log k(H) / log |H|",
        "",
        "for every `n`.",
        "",
        "For `H = A_d` the right side is `log k(A_d) / log (d!/2)`, which",
        "tends to zero with `d`.",
        "",
        "## The table",
        "",
        "The lower bound is the identity-class bound",
        "",
        "    k(G_n) >= d^(d^(n-1)) / |G_(n-1)|,",
        "",
        "which gives the limit",
        "",
        "    alpha_n >= ((d-1) log d - log |A_d|) / (d log |A_d|).",
        "",
        "| d | order | k(A_d) | upper alpha | lower alpha | level-2 k | level-2 alpha |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for d, order, k, upper, lower, e_k, e_alpha in rows:
        if e_k is None:
            ks, als = "n/a", "n/a"
        else:
            ks, als = str(e_k), f"{e_alpha:.6f}"
        lines.append(
            f"| {d} | {order} | {k} | {upper:.6f} | {lower:.6f} | {ks} | {als} |"
        )
    lines += [
        "",
        "The exact level-2 rows are `A_4 wr A_4` with 78 classes and",
        "`A_5 wr A_5` with 337 classes. The latter gives alpha 0.2369,",
        "below the A4 tower level-4 value of 0.2713. The `A_6 wr A_6`",
        "computation was stopped after 60 seconds, so its level-2 row is",
        "left open.",
        "",
        "## What this proves",
        "",
        "For every `epsilon > 0` there is a finitely presented group, namely",
        "`V_d(A_d)` for `d` large, whose level class exponents are all below",
        "`epsilon`. The infimum of the asymptotic class exponent over",
        "finitely presented self-similar groups is zero.",
        "",
        "This bypasses the growing-degree obstruction. It does not give one",
        "finitely presented group with `alpha_n -> 0`. For fixed `d` the",
        "upper bound is a positive constant, and the lower bound is also",
        "positive. A single group with `alpha_n -> 0` still needs the",
        "growing-degree tower, and that remains outside the standard",
        "cloning-system theorem.",
        "",
        "The table is `fixed_alternating_bounds`.",
    ]
    (DATA / "FIXED_ALTERNATING.md").write_text("\n".join(lines) + "\n")
    print("fixed_alternating_bounds:", len(rows), "rows")


if __name__ == "__main__":
    main()
