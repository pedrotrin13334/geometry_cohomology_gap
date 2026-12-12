#!/usr/bin/env python3
"""Record the conjugacy growth obstruction for the Houghton-like group.

H_3(G_infinity) surjects onto the Houghton group H_3. Guba and Sapir
note that Houghton groups have exponential conjugacy growth. Growth is
monotone under quotients, so H_3(G_infinity) has exponential conjugacy
growth. It is not a Guba-Sapir counterexample.

The finite quotient class exponent alpha(Q_n) -> 0 does not contradict
this. The finite quotients Q_n are class-poor, but the infinite
quotient H_3 has exponentially many conjugacy classes, and those lift
to distinct classes of H_3(G_infinity).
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
            "H_3",
            "exponential",
            "exponential",
            "theorem",
            "Guba-Sapir 2010, cited in Cox 2020.",
        ),
        (
            "H_3(G_infinity)",
            "exponential",
            "exponential",
            "theorem",
            "Surjects onto H_3. Growth is monotone under quotients.",
        ),
        (
            "G_infinity",
            "not defined",
            "not defined",
            "not applicable",
            "Direct limit, not finitely generated as an abstract group.",
        ),
        (
            "Q_n",
            "finite",
            "class exponent -> 0",
            "theorem",
            "Normal finite quotient. Class-poor, but does not bound the "
            "ambient conjugacy growth.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS conjugacy_growth")
    con.execute(
        """
        CREATE TABLE conjugacy_growth (
          group_name TEXT PRIMARY KEY,
          word_growth TEXT,
          conjugacy_growth TEXT,
          status TEXT,
          reason TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO conjugacy_growth VALUES (?,?,?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# Conjugacy growth of the Houghton-like group",
        "",
        "The finite quotient class exponent of `H_3(G_infinity)` tends to",
        "zero. That does not imply subexponential conjugacy growth of the",
        "infinite group. In fact, the opposite holds.",
        "",
        "## The quotient argument",
        "",
        "The Houghton-like group `H_3(G_infinity)` maps onto the Houghton",
        "group `H_3` by forgetting the decorations. The map is surjective",
        "because every Houghton element has trivial decoration.",
        "",
        "Guba and Sapir note that Houghton groups have exponential",
        "conjugacy growth. The reference is V. Guba and M. Sapir, *On the",
        "conjugacy growth functions of groups*, Illinois J. Math. 54",
        "(2010), 301-313. The statement is cited in Cox, *Invariable",
        "generation and the Houghton groups* (2020).",
        "",
        "Growth is monotone under quotients. Let",
        "",
        "    pi : H_3(G_infinity) -> H_3",
        "",
        "be the quotient map. Choose finite generating sets so that the",
        "word length in the quotient is at most the word length in the",
        "group. Every conjugacy class of `H_3` has a nonempty preimage in",
        "`H_3(G_infinity)`, and distinct quotient classes have disjoint",
        "preimages. If `h_1` and `h_2` are not conjugate in `H_3`, their",
        "lifts cannot be conjugate in `H_3(G_infinity)`, because applying",
        "`pi` would give a conjugacy in `H_3`.",
        "",
        "Therefore the number of conjugacy classes of `H_3(G_infinity)`",
        "meeting the ball of radius `R` is at least the number of",
        "conjugacy classes of `H_3` meeting the ball of radius `R`.",
        "Since `H_3` has exponential conjugacy growth, so does",
        "`H_3(G_infinity)`.",
        "",
        "The same argument applies to word growth. `H_3` has exponential",
        "word growth, and the quotient map shows that `H_3(G_infinity)`",
        "has exponential word growth.",
        "",
        "## Theorem",
        "",
        "`H_3(G_infinity)` has exponential word growth and exponential",
        "conjugacy growth. It is not a Guba-Sapir counterexample.",
        "",
        "## Why the finite quotient exponent does not help",
        "",
        "The finite quotients `Q_n` have class exponent tending to zero.",
        "That means `k(Q_n) = |Q_n|^{o(1)}`. The kernel `N_n` is infinite",
        "and contains the conjugacy classes that are not seen by `Q_n`.",
        "The quotient `H_3` is a different quotient, and its conjugacy",
        "classes are exponentially many. The decorations do not merge",
        "them, because the quotient map is surjective.",
        "",
        "The finite-quotient alpha problem and the conjugacy-growth",
        "problem are genuinely different. The Houghton attachment solves",
        "the first and cannot solve the second.",
        "",
        "## Status",
        "",
        "The Houghton attachment is a solution to the single-group",
        "finite-presentability problem with vanishing class exponent. The",
        "Guba-Sapir counterexample remains open. A counterexample would",
        "need a finitely presented group of exponential word growth whose",
        "conjugacy growth is subexponential, and the Houghton quotient",
        "rules out the current construction.",
        "",
        "The table is `conjugacy_growth`.",
    ]
    (DATA / "CONJUGACY_GROWTH.md").write_text("\n".join(lines) + "\n")
    print("conjugacy_growth:", len(rows), "rows")


if __name__ == "__main__":
    main()
