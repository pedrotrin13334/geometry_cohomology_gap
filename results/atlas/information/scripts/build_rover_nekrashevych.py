#!/usr/bin/env python3
"""Record the Rover-Nekrashevych candidate, the A4 tower test, and the
positive lower bound that rules the candidate out."""

from __future__ import annotations

import json
import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
ATLAS = HERE.parent.parent
DB = DATA / "atlas_extended.sqlite"


def main():
    row = json.loads((ATLAS / "level4_row.json").read_text())["results"][0]
    level4_order = int(row["order_level4"])
    level4_classes = int(row["classes_level4"])
    level4_alpha = float(row["alpha"])

    levels = [
        (1, 12, 4, math.log2(4) / math.log2(12), "A4"),
        (2, 12**5, 78, math.log2(78) / math.log2(12**5), "A4 wr A4"),
        (3, 12**21, 3105414, math.log2(3105414) / math.log2(12**21),
         "A4 wr (A4 wr A4)"),
        (4, level4_order, level4_classes, level4_alpha, "A4 wr G3"),
    ]

    # Identity-class bound: k(G_n) >= 4^(4^(n-1)) / |G_{n-1}|.
    # This is Burnside applied to the action of G_{n-1} on the
    # 4-colourings of the 4^(n-1) leaves.
    bounds = {}
    for n, order, k, alpha, name in levels:
        if n == 1:
            bounds[n] = (None, None)
            continue
        prev_order = levels[n - 2][1]
        bound = 4 ** (4 ** (n - 1)) / prev_order
        bounds[n] = (bound, math.log2(bound) / math.log2(order))

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS rover_nekrashevych")
    con.execute(
        """
        CREATE TABLE rover_nekrashevych (
          n INTEGER PRIMARY KEY,
          group_name TEXT,
          group_order TEXT,
          classes TEXT,
          alpha REAL,
          lower_bound REAL,
          bound_alpha REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO rover_nekrashevych VALUES (?,?,?,?,?,?,?)",
        [(n, name, str(order), str(k), alpha, bounds[n][0], bounds[n][1])
         for n, order, k, alpha, name in levels],
    )
    con.commit()
    con.close()

    lines = [
        "# Rover-Nekrashevych candidate",
        "",
        "The candidate was `V_4(A_4)`, the A4-synchronous",
        "Rover-Nekrashevych group. It is finitely presented, virtually",
        "simple, contains the Higman-Thompson group `V_4`, and has",
        "exponential word growth.",
        "",
        "Its level-`n` quotient is the A4 iterated wreath tower:",
        "",
        "| level | group | order | classes | alpha | identity bound | bound alpha |",
        "|---:|---|---:|---:|---:|---:|---:|",
    ]
    for n, order, k, alpha, name in levels:
        b, ba = bounds[n]
        bs = "n/a" if b is None else f"{b:.6g}"
        bas = "n/a" if ba is None else f"{ba:.6f}"
        lines.append(
            f"| {n} | {name} | {order} | {k} | {alpha:.6f} | {bs} | {bas} |"
        )
    lines += [
        "",
        "## The positive lower bound",
        "",
        "The identity class of `G_{n-1}` contributes to `k(G_n)` the number",
        "of orbits of `G_{n-1}` on the 4-colourings of its `4^(n-1)`",
        "leaves. That number is at least the number of colourings divided",
        "by the group order, so",
        "",
        "    k(G_n) >= 4^(4^(n-1)) / |G_{n-1}|.",
        "",
        "Since `|G_{n-1}| = 12^((4^(n-1)-1)/3)`, this gives",
        "",
        "    log k(G_n) >= 4^(n-1) log 4 - ((4^(n-1)-1)/3) log 12.",
        "",
        "Dividing by `log |G_n| = ((4^n-1)/3) log 12` and taking the",
        "limit,",
        "",
        "    alpha_n >= log(16/3) / (4 log 12) + o(1) = 0.1684 + o(1).",
        "",
        "So `alpha_n` does not tend to zero. The direction `alpha_n -> 0`",
        "is refuted.",
        "",
        "## The candidate fails",
        "",
        "By the lift argument, every class of the level-`n` quotient has a",
        "representative in `V_4(A_4)` of word length `O(4^n)`. Therefore",
        "",
        "    k_V(C 4^n) >= k(G_n) >= exp(0.558 4^(n-1)).",
        "",
        "This is exponential in the radius. `V_4(A_4)` has exponential",
        "conjugacy growth. It satisfies Guba-Sapir and is not a",
        "counterexample.",
        "",
        "The finite exponents 0.5579, 0.3507, 0.2865 and 0.2713 lie above",
        "the bound, as they must. The bound is 0.2463 at level 2, 0.1870",
        "at level 3 and 0.1730 at level 4, approaching 0.1684.",
        "",
        "The table is `rover_nekrashevych`.",
    ]
    (DATA / "ROVER_NEKRASHEVYCH.md").write_text("\n".join(lines) + "\n")
    print("rover_nekrashevych:", len(levels), "levels")


if __name__ == "__main__":
    main()
