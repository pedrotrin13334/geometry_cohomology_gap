#!/usr/bin/env python3
"""Record the orbit-counting strategy for the conjugacy growth of Gamma_A.

The conjugacy classes of Gamma_A are the orbits of

    g -> h psi^m(g) h^-1,   h in G_infinity^A, m in Z.

The orbit-counting lemma asks for a subexponential bound on the number
of these orbits reachable by words of length at most R.

The strategy is to stratify by level n and local word length L. At
level n the local groups are alternating groups A_(i+4), whose class
numbers are e^(O(sqrt i)). The missing input is the threshold L(n),
the maximum word length of a conjugacy-class representative in G_n.
If L(n) is small compared to the word budget, the class-poorness of the
local groups gives a subexponential bound. If L(n) is large, the bound
degrades to the exponential word count.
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
            "local class bound",
            "theorem",
            "k(A_m) = e^(O(sqrt m)). The local groups are class-poor.",
        ),
        (
            "stratification",
            "strategy",
            "Stratify elements by level n and local word length L, with "
            "n + L <= R.",
        ),
        (
            "threshold L(n)",
            "open",
            "Maximum word length of a conjugacy-class representative in "
            "G_n. If L(n) is small against the word budget, the local "
            "class bound gives subexponential growth. If L(n) is large, "
            "the bound degrades to the exponential word count.",
        ),
        (
            "shift orbit bound",
            "open",
            "Bound the number of psi-orbits on the product of local class "
            "sets at levels up to n.",
        ),
        (
            "orbit-counting lemma",
            "open",
            "Subexponential bound on the number of orbits reachable by "
            "words of length at most R.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS orbit_counting")
    con.execute(
        """
        CREATE TABLE orbit_counting (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO orbit_counting VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Orbit counting for the conjugacy growth of Gamma_A",
        "",
        "The conjugacy classes of `Gamma_A` are the orbits of",
        "",
        "    g -> h psi^m(g) h^-1,   h in G_infinity^A, m in Z.",
        "",
        "The orbit-counting lemma asks for a subexponential bound on the",
        "number of these orbits reachable by words of length at most `R`.",
        "",
        "## Stratification",
        "",
        "Write an element of word length at most `R` in the normal form",
        "`g z^k` with `|k| <= R`. The element `g` has support at levels",
        "`1,...,n` and local word length `L`, with `n + L <= R`.",
        "",
        "At level `i` the local group is `A_(i+4)`. Its class number is",
        "",
        "    k(A_(i+4)) = e^(O(sqrt i)).",
        "",
        "So the local groups are class-poor.",
        "",
        "## The threshold L(n)",
        "",
        "The missing input is `L(n)`, the maximum word length of a",
        "conjugacy-class representative in `G_n`.",
        "",
        "* If `L(n)` is small compared to the word budget, the ball of",
        "  radius `L` in `G_n` contains class representatives, and the",
        "  number of classes is at most `k(G_n) = e^(alpha_n log |G_n|)`.",
        "  The sum over levels then has a chance to be subexponential.",
        "* If `L(n)` is large, the ball does not reach the class",
        "  representatives, and the bound degrades to the number of words",
        "  of length `L`, which is exponential in `L`.",
        "",
        "So the orbit-counting lemma reduces to a comparison between",
        "`L(n)` and the word budget `R`, and to a bound on the number of",
        "`psi`-orbits on the product of local class sets.",
        "",
        "## What is known",
        "",
        "* The local class bound `k(A_m) = e^(O(sqrt m))` is a theorem.",
        "* The finite quotient class exponent `alpha_n -> 0` is a",
        "  theorem.",
        "* The threshold `L(n)` is open.",
        "* The shift orbit bound is open.",
        "",
        "The orbit-counting lemma is still open. The stratification",
        "identifies exactly what is missing.",
        "",
        "The table is `orbit_counting`.",
    ]
    (DATA / "ORBIT_COUNTING.md").write_text("\n".join(lines) + "\n")
    print("orbit_counting:", len(rows), "rows")


if __name__ == "__main__":
    main()
