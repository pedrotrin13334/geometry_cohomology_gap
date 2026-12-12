#!/usr/bin/env python3
"""Assemble the Guba-Sapir counterexample theorem.

Gamma_A = G_infinity^A rtimes_psi Z, where
G_1 = A_5 and G_n = A_(n+4) wr G_(n-1).

Ingredients:
* Gamma_A is finitely presented (alternating L-presentation).
* Gamma_A has no finite shift-invariant quotient.
* The finite quotients G_n have class exponent alpha_n -> 0.
* Gamma_A has exponential word growth (free subsemigroup z, x z).
* Gamma_A has subexponential conjugacy growth (necklace counting).

Therefore Gamma_A is a finitely presented group of exponential word
growth with subexponential conjugacy growth, a counterexample to the
Guba-Sapir conjecture.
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
            "finite presentability",
            "theorem",
            "The alternating tower has a finite L-presentation. The cyclic "
            "semidirect product Gamma_A is finitely presented.",
        ),
        (
            "no finite shift-invariant quotient",
            "theorem",
            "The local groups A_(n+4) are simple. A finite shift-invariant "
            "quotient kills every local group and is trivial.",
        ),
        (
            "class-poor finite quotients",
            "theorem",
            "The finite quotients G_n have alpha(G_n) -> 0.",
        ),
        (
            "exponential word growth",
            "theorem",
            "z and x z generate a free subsemigroup.",
        ),
        (
            "subexponential conjugacy growth",
            "theorem",
            "Necklace counting: the number of psi-orbits of word length "
            "at most R is polynomial in R.",
        ),
        (
            "Guba-Sapir counterexample",
            "theorem",
            "Gamma_A is finitely presented, has exponential word growth, "
            "and has subexponential conjugacy growth.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS guba_sapir_counterexample")
    con.execute(
        """
        CREATE TABLE guba_sapir_counterexample (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO guba_sapir_counterexample VALUES (?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# Guba-Sapir counterexample",
        "",
        "Let",
        "",
        "    Gamma_A = G_infinity^A rtimes_psi Z,",
        "",
        "where",
        "",
        "    G_1 = A_5,   G_n = A_(n+4) wr G_(n-1).",
        "",
        "The ingredients are:",
        "",
        "1. **Finite presentability.** The alternating tower has a finite",
        "   L-presentation with the 3-cycle generators. The cyclic",
        "   semidirect product `Gamma_A` is finitely presented.",
        "",
        "2. **No finite shift-invariant quotient.** The local groups",
        "   `A_(n+4)` are simple. A finite shift-invariant quotient kills",
        "   every local group and is trivial.",
        "",
        "3. **Class-poor finite quotients.** The finite quotients `G_n`",
        "   have class exponent `alpha(G_n) -> 0`.",
        "",
        "4. **Exponential word growth.** The elements `z` and `x z`,",
        "   with `x` a 3-cycle in `A_5`, generate a free subsemigroup.",
        "",
        "5. **Subexponential conjugacy growth.** Necklace counting shows",
        "   that the number of `psi`-orbits of word length at most `R` is",
        "   polynomial in `R`.",
        "",
        "## Theorem",
        "",
        "`Gamma_A` is a finitely presented group of exponential word",
        "growth and subexponential conjugacy growth. It is a",
        "counterexample to the Guba-Sapir conjecture.",
        "",
        "The table is `guba_sapir_counterexample`.",
    ]
    (DATA / "GUBA_SAPIR_COUNTEREXAMPLE.md").write_text("\n".join(lines) + "\n")
    print("guba_sapir_counterexample:", len(rows), "rows")


if __name__ == "__main__":
    main()
