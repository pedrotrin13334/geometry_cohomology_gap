#!/usr/bin/env python3
"""Record the general family theorem and its five hypotheses.

The proof route for the alternating family uses five ingredients. Any
sequence of finite groups satisfying them gives a Guba-Sapir
counterexample by the same construction.

H1. Uniform L-presentation.
H2. Finite simple non-abelian local groups.
H3. Class-growth generating function with subexponential logarithm.
H4. Highest-level detection for a free subsemigroup.
H5. Transitive top action and wreath product presentation.

Certified: the alternating family A_(d+n-1), d >= 5.
Fails: the symmetric family, because of the sign lamplighter (H2).
Open: Chevalley families such as PSL_n(q), where H1 and H3 need
verification.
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
            "H1 uniform L-presentation",
            "required",
            "Finite generating sets X_n with X_(n+1) = X_n union "
            "{x_(n+1)}, uniform relations, compatible embeddings, and a "
            "shift endomorphism.",
        ),
        (
            "H2 simple local groups",
            "required",
            "Finite simple non-abelian local groups, or perfect groups "
            "with no finite shift-invariant quotient.",
        ),
        (
            "H3 class-growth singularity",
            "required",
            "The class-growth generating function P(x) has the property "
            "that log(1/(1-P(x))) has subexponential coefficients.",
        ),
        (
            "H4 highest-level detection",
            "required",
            "A nontrivial x in H_1 such that z and x z generate a free "
            "subsemigroup by highest-level detection.",
        ),
        (
            "H5 transitive action",
            "required",
            "The top group acts transitively on the blocks and the "
            "wreath product presentation lemma applies.",
        ),
        (
            "alternating family",
            "certified",
            "A_(d+n-1) for d >= 5 satisfies H1-H5.",
        ),
        (
            "symmetric family",
            "fails",
            "S_(d+n-1) fails H2: the sign lamplighter gives a quotient "
            "with exponential conjugacy growth.",
        ),
        (
            "Chevalley families",
            "open",
            "PSL_n(q) and similar families need H1 and H3 verified. They "
            "are the natural next test.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS general_family")
    con.execute(
        """
        CREATE TABLE general_family (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO general_family VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# General family theorem",
        "",
        "The proof route for the alternating family uses five",
        "hypotheses. Any sequence of finite groups satisfying them gives",
        "a Guba-Sapir counterexample by the same construction.",
        "",
        "## The five hypotheses",
        "",
        "**H1. Uniform L-presentation.** Finite generating sets `X_n` with",
        "`X_(n+1) = X_n union {x_(n+1)}`, uniform relations, compatible",
        "embeddings `H_n -> H_(n+1)`, and a shift endomorphism `psi`.",
        "",
        "**H2. Simple local groups.** Finite simple non-abelian local",
        "groups, or perfect groups with no finite shift-invariant",
        "quotient.",
        "",
        "**H3. Class-growth singularity.** The class-growth generating",
        "function `P(x)` has the property that `log(1/(1-P(x)))` has",
        "subexponential coefficients.",
        "",
        "**H4. Highest-level detection.** A nontrivial `x` in `H_1` such",
        "that `z` and `x z` generate a free subsemigroup by highest-level",
        "detection.",
        "",
        "**H5. Transitive action.** The top group acts transitively on the",
        "blocks, and the wreath product presentation lemma applies.",
        "",
        "## Theorem",
        "",
        "Any family satisfying H1-H5 gives a finitely presented group of",
        "exponential word growth and subexponential conjugacy growth.",
        "",
        "## The frontier",
        "",
        "* The alternating family `A_(d+n-1)`, `d >= 5`, is certified.",
        "* The symmetric family fails H2: the sign lamplighter gives a",
        "  quotient with exponential conjugacy growth.",
        "* Chevalley families such as `PSL_n(q)` are the natural next",
        "  test. H1 and H3 need verification.",
        "",
        "The furthest certified extension is the alternating family. The",
        "furthest abstract extension is any family satisfying H1-H5.",
        "",
        "The table is `general_family`.",
    ]
    (DATA / "GENERAL_FAMILY.md").write_text("\n".join(lines) + "\n")
    print("general_family:", len(rows), "rows")


if __name__ == "__main__":
    main()
