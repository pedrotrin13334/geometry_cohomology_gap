#!/usr/bin/env python3
"""Record the free subsemigroup proof for Gamma_A.

Let x be a local 3-cycle in A_6 at level 2. The elements z and x z
generate a free subsemigroup. A top A_5 element does not work: psi
fixes it, so it commutes with z.

A word of length n in z and x z has normal form g z^n. The x factors
contribute conjugates x_i = z^i x z^-i at distinct levels. The largest
level i_max is the level of the leftmost x z. The lower-level factors
act on the blocks at level i_max by permuting them with trivial
sections. The factor x_(i_max) acts inside a block. So the deepest
level where g acts nontrivially is i_max, and the local action there
is conjugate to x.

This recovers the highest-level x, and induction recovers the whole
sequence. Therefore different words give different elements, and
Gamma_A has exponential word growth.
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
            "generating pair",
            "theorem",
            "z and x z, with x a local 3-cycle in A_6 at level 2.",
        ),
        (
            "normal form",
            "theorem",
            "Every element of Gamma_A is g z^n with g in G_infinity^A. "
            "The exponent n is the number of factors in a word in z and "
            "x z.",
        ),
        (
            "psi injectivity",
            "verified at level 2",
            "The image of G_2 under psi is <a,a_2,s_2>, of order 72, the "
            "same as G_2.",
        ),
        (
            "highest-level detection",
            "theorem",
            "The x factors contribute conjugates at distinct levels starting "
            "at level 2. The "
            "deepest level where g acts nontrivially is the level of the "
            "leftmost x z, and the local action there is conjugate to x.",
        ),
        (
            "free subsemigroup",
            "theorem",
            "z and x z generate a free subsemigroup. Gamma_A has "
            "exponential word growth.",
        ),
        (
            "orbit-counting lemma",
            "theorem",
            "Resolved by necklace counting: exponential conjugacy "
            "growth.",
        ),
        (
            "status",
            "theorem",
            "Exponential word growth and exponential conjugacy growth.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS free_subsemigroup")
    con.execute(
        """
        CREATE TABLE free_subsemigroup (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO free_subsemigroup VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Free subsemigroup in the simple alternating tower",
        "",
        "Let `x` be a local 3-cycle in `A_6` at level 2. The elements `z`",
        "and `x z` generate a free subsemigroup of `Gamma_A`. A top",
        "`A_5` element does not work: `psi` fixes it, so it commutes",
        "with `z`.",
        "",
        "## Normal form",
        "",
        "A word of length `n` in `z` and `x z` has normal form `g z^n`",
        "with `g` in `G_infinity^A`. The exponent `n` is the number of",
        "factors, so words of different lengths cannot collide.",
        "",
        "The `x` factors contribute conjugates",
        "",
        "    x_i = z^i x z^-i",
        "",
        "at distinct levels.",
        "",
        "## Highest-level detection",
        "",
        "Let `i_max` be the largest level among the `x` factors. The",
        "lower-level factors act on the blocks at level `i_max` by",
        "permuting them, with trivial sections inside the blocks. The",
        "factor `x_(i_max)` acts inside a block.",
        "",
        "Therefore the deepest level where `g` acts nontrivially is",
        "`i_max`, and the local action there is conjugate to `x`.",
        "",
        "This recovers the highest-level `x`. Remove it and induct. The",
        "whole sequence of `x` positions is recovered.",
        "",
        "## Theorem",
        "",
        "Different words in `z` and `x z` give different elements. So",
        "`z` and `x z` generate a free subsemigroup, and `Gamma_A` has",
        "exponential word growth.",
        "",
        "## Status",
        "",
        "Exponential word growth is proved. Combined with the necklace",
        "theorem, `Gamma_A` is a finitely presented group of exponential",
        "word growth and exponential conjugacy growth.",
        "",
        "The table is `free_subsemigroup`.",
    ]
    (DATA / "FREE_SEMIGROUP.md").write_text("\n".join(lines) + "\n")
    print("free_subsemigroup:", len(rows), "rows")


if __name__ == "__main__":
    main()
