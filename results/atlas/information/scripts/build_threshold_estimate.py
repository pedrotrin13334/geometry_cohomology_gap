#!/usr/bin/env python3
"""Record the conditional orbit-counting theorem and the L(n) estimate.

The orbit-counting lemma reduces to the threshold L(n), the maximum
word length of a conjugacy-class representative in G_n. If
L(n) <= e^(c sqrt n), then the number of levels reachable by words of
length at most R is O(log^2 R), and the finite quotient class counts
give a subexponential bound.

The estimate L(n) <= e^(c sqrt n) is not proved. It is the remaining
word-metric input.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def main():
    rows = [
        (
            "L(n) estimate",
            "open conjecture",
            "L(n) <= e^(c sqrt n). The maximum word length of a "
            "conjugacy-class representative in G_n is subexponential in n.",
        ),
        (
            "conditional level count",
            "theorem",
            "If L(n) <= e^(c sqrt n), the number of levels reachable by "
            "words of length at most R is O(log^2 R).",
        ),
        (
            "conditional class count",
            "theorem",
            "With n = O(log^2 R), log k(G_n) = O((log^2 R)! sqrt n), "
            "which is e^(O(log^2 R log log R)) = e^(o(R)).",
        ),
        (
            "conditional conjugacy growth",
            "theorem",
            "If L(n) <= e^(c sqrt n) and the shift orbit count is "
            "e^(O(sqrt n)), then Gamma_A has subexponential conjugacy "
            "growth.",
        ),
        (
            "remaining gap",
            "open",
            "Prove L(n) <= e^(c sqrt n) and the shift orbit bound.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS threshold_estimate")
    con.execute(
        """
        CREATE TABLE threshold_estimate (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO threshold_estimate VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Threshold estimate and conditional orbit counting",
        "",
        "The orbit-counting lemma reduces to the threshold `L(n)`, the",
        "maximum word length of a conjugacy-class representative in `G_n`.",
        "",
        "## The conjecture",
        "",
        "    L(n) <= e^(c sqrt n).",
        "",
        "The local groups `A_(n+4)` have class number `e^(O(sqrt n))`,",
        "so a representative supported on one block per distinct local",
        "class label has support `e^(O(sqrt n))`. The remaining cost is",
        "moving between the support blocks. The conjecture is that this",
        "cost is also subexponential in `n`.",
        "",
        "## Conditional theorem",
        "",
        "Assume `L(n) <= e^(c sqrt n)` and that the number of",
        "`psi`-orbits on the product of local class sets up to level `n`",
        "is at most `e^(c sqrt n)`. Then the number of conjugacy classes",
        "of `Gamma_A` reachable by words of length at most `R` is",
        "subexponential in `R`.",
        "",
        "Proof sketch. If `L(n) <= e^(c sqrt n) <= R`, then",
        "",
        "    n = O(log^2 R).",
        "",
        "At level `n`, the finite quotient class count is",
        "",
        "    k(G_n) = e^(alpha_n log |G_n|).",
        "",
        "With `n = O(log^2 R)`, the dominant term is",
        "",
        "    log k(G_n) = O((log^2 R)! sqrt n)",
        "               = e^(O(log^2 R log log R))",
        "               = e^(o(R)).",
        "",
        "Summing over the `O(log^2 R)` levels, and multiplying by the",
        "`e^(O(sqrt n))` shift orbit count, still gives `e^(o(R))`.",
        "",
        "## What is missing",
        "",
        "The estimate `L(n) <= e^(c sqrt n)` is not proved. It is a",
        "word-metric statement about the alternating tower. The shift",
        "orbit bound is also not proved.",
        "",
        "The conditional theorem shows that these two estimates are",
        "enough. The remaining work is purely word-metric and",
        "orbit-theoretic.",
        "",
        "The table is `threshold_estimate`.",
    ]
    (DATA / "THRESHOLD_ESTIMATE.md").write_text("\n".join(lines) + "\n")
    print("threshold_estimate:", len(rows), "rows")


if __name__ == "__main__":
    main()
