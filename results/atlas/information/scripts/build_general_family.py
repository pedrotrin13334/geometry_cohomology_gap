#!/usr/bin/env python3
"""Record the general family theorem and its five hypotheses.

The proof route for the alternating family uses five ingredients. The
five hypotheses are necessary, but they are not sufficient. The
shared-shift necklace cost applies to every tower family, so none of
them is a Guba-Sapir counterexample.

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
            "necklace step",
            "fails for every tower family",
            "The shift cost along a spine is 2*max level, not the sum of "
            "the levels. The local word length of a class of defect d is "
            "Theta(d), so the defect is linear in word length and the "
            "necklace count is exponential.",
        ),
        (
            "alternating family",
            "fails the necklace step",
            "A_(d+n-1) for d >= 5 satisfies H1-H4, but the shared-shift "
            "cost makes the necklace count exponential.",
        ),
        (
            "symmetric family",
            "fails",
            "S_(d+n-1) fails H2: the sign lamplighter gives a quotient "
            "with exponential conjugacy growth.",
        ),
        (
            "Chevalley families",
            "fails the necklace step",
            "PSL_n(q) and similar families pass the presentation and "
            "defect checks, but the shared-shift cost applies.",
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
        "hypotheses. They are necessary but not sufficient. The",
        "shared-shift necklace cost applies to every tower family, so",
        "none of them is a Guba-Sapir counterexample.",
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
        "## Obstruction",
        "",
        "H1-H5 are necessary but not sufficient. The shared-shift",
        "necklace cost applies to every tower family. The defect is",
        "linear in word length and the necklace count is exponential in",
        "the defect. So every family satisfying H1-H5 has exponential",
        "conjugacy growth.",
        "",
        "## The frontier",
        "",
        "* The alternating family `A_(d+n-1)`, `d >= 5`, fails the",
        "  necklace step.",
        "* The symmetric family fails H2: the sign lamplighter gives a",
        "  quotient with exponential conjugacy growth.",
        "* Chevalley families such as `PSL_n(q)` fail the necklace step.",
        "",
        "No tower family in this paradigm is a Guba-Sapir counterexample.",
        "",
        "The table is `general_family`.",
    ]
    (DATA / "GENERAL_FAMILY.md").write_text("\n".join(lines) + "\n")
    print("general_family:", len(rows), "rows")


if __name__ == "__main__":
    main()
