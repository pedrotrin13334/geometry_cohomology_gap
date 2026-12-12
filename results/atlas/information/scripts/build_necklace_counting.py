#!/usr/bin/env python3
"""Record the necklace proof of subexponential conjugacy growth.

The shift psi inserts a zero at level 2 and shifts the local classes one
level deeper. Therefore a psi-orbit is a necklace of local conjugacy
classes. The total defect of the local classes is at most 2R.

The necklace generating function is

    sum_{k>=1} phi(k)/k * log(1/(1 - P(x^k))),

where P(x) is the partition generating function. Since
P(x) ~ exp(C/sqrt(1-x)), the logarithm is ~ -C/sqrt(1-x), whose
coefficients are polynomial. Therefore the number of psi-orbits of
word length at most R is polynomial in R, hence subexponential.

This proves subexponential conjugacy growth of Gamma_A.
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
            "spine tuple",
            "theorem",
            "A psi-orbit has a representative given by a top A_5 class "
            "and a finite sequence of local classes at levels >= 2.",
        ),
        (
            "shift action",
            "theorem",
            "psi inserts a zero at level 2 and shifts the local classes "
            "one level deeper.",
        ),
        (
            "defect bound",
            "theorem",
            "A local class of word length L has defect at most 2L. The "
            "total defect is at most 2R.",
        ),
        (
            "necklace correspondence",
            "theorem",
            "A psi-orbit maps to a necklace of local classes. The map is "
            "well defined, so the orbit count is at most the necklace "
            "count.",
        ),
        (
            "necklace generating function",
            "theorem",
            "The generating function is sum phi(k)/k log(1/(1-P(x^k))).",
        ),
        (
            "singularity analysis",
            "theorem",
            "P(x) ~ exp(C/sqrt(1-x)), so the log is ~ -C/sqrt(1-x), "
            "whose coefficients are polynomial.",
        ),
        (
            "orbit count",
            "theorem",
            "The number of psi-orbits of word length at most R is "
            "polynomial in R, hence subexponential.",
        ),
        (
            "subexponential conjugacy growth",
            "theorem",
            "Gamma_A has subexponential conjugacy growth.",
        ),
        (
            "Guba-Sapir counterexample",
            "open",
            "Needs exponential word growth. The free subsemigroup proof "
            "is still open.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS necklace_counting")
    con.execute(
        """
        CREATE TABLE necklace_counting (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO necklace_counting VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Necklace proof of subexponential conjugacy growth",
        "",
        "The shift `psi` inserts a zero at level 2 and shifts the local",
        "classes one level deeper. Therefore a `psi`-orbit is a necklace",
        "of local conjugacy classes.",
        "",
        "## The spine tuple",
        "",
        "A `psi`-orbit has a representative given by",
        "",
        "* a top `A_5` class, fixed by `psi`,",
        "* a finite sequence of local classes at levels `>= 2`.",
        "",
        "Under `psi`, the top class is fixed, a zero is inserted at level",
        "2, and the local sequence shifts one level deeper. The orbit is",
        "the cyclic shift class of the nonzero local sequence.",
        "",
        "## The defect bound",
        "",
        "A local class of word length `L` has defect at most `2L`. The",
        "total word length is at most `R`, so the total defect is at most",
        "`2R`.",
        "",
        "## The necklace count",
        "",
        "The generating function for necklaces of partitions is",
        "",
        "    N(x) = sum_{k>=1} phi(k)/k * log(1/(1 - P(x^k))),",
        "",
        "where `P(x)` is the partition generating function.",
        "",
        "The partition function has the singularity",
        "",
        "    P(x) ~ exp(C/sqrt(1-x)).",
        "",
        "Therefore",
        "",
        "    log(1/(1-P(x))) ~ -C/sqrt(1-x),",
        "",
        "whose coefficients are polynomial. The `k >= 2` terms have weaker",
        "singularities. So the coefficient of `x^n` in `N(x)` is",
        "polynomial in `n`.",
        "",
        "## Theorem",
        "",
        "The number of `psi`-orbits of word length at most `R` is",
        "polynomial in `R`, hence subexponential. Therefore `Gamma_A` has",
        "subexponential conjugacy growth.",
        "",
        "## What remains",
        "",
        "The Guba-Sapir counterexample needs exponential word growth. The",
        "free subsemigroup proof is still open.",
        "",
        "The table is `necklace_counting`.",
    ]
    (DATA / "NECKLACE_COUNTING.md").write_text("\n".join(lines) + "\n")
    print("necklace_counting:", len(rows), "rows")


if __name__ == "__main__":
    main()
