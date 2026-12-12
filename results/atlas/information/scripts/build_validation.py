#!/usr/bin/env python3
"""Record the validation audit of the positive Guba-Sapir route.

The first audit found that the necklace series is exponential in the
defect, not polynomial. A later attempt weighted a bead of defect d at
level i by i*d and found a subexponential count. That model was wrong:
the shift cost along a spine is shared, and the local word length of a
class of defect d is Theta(d). A necklace of total defect D costs O(D).

The necklace count is exponential in the defect, and the defect is
linear in word length. The tower has exponential conjugacy growth. It
is not a Guba-Sapir counterexample. The finite-presentability,
exponential-word-growth and local class-growth parts survive. The
literature sources are real. The atlas build and the key computational
checks pass.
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
            "necklace singularity",
            "true",
            "The necklace series is exponential in the defect.",
        ),
        (
            "necklace count computation",
            "exponential in defect",
            "Counts 1,3,6,14,28,68,148,358,845,2061,5018,12458 for "
            "D=1..12, last ratio 2.48.",
        ),
        (
            "top group merging",
            "none",
            "Local classes are conjugacy classes of the local group. "
            "Conjugation by the local section preserves them, so the "
            "psi-orbit count is the actual class count.",
        ),
        (
            "word-length conversion",
            "linear in defect",
            "A class of defect d has local word length Theta(d). The "
            "level constraint is i >= d-3. The shift cost along a spine "
            "is shared. A necklace of total defect D costs O(D).",
        ),
        (
            "subexponential conjugacy growth",
            "false",
            "The defect is linear in word length and the necklace count "
            "is exponential in the defect.",
        ),
        (
            "Guba-Sapir counterexample",
            "false for this construction",
            "The construction has exponential conjugacy growth and "
            "satisfies Guba-Sapir.",
        ),
        (
            "finite presentability",
            "survives",
            "The alternating L-presentation is a proof sketch but not "
            "affected by the necklace error.",
        ),
        (
            "exponential word growth",
            "survives with correction",
            "The original free subsemigroup used a top A_5 element, which "
            "commutes with z. The corrected choice is a local 3-cycle in "
            "A_6 at level 2.",
        ),
        (
            "local class-growth",
            "survives",
            "c_m(L) <= e^(O(sqrt L)) is proved by the defect bound.",
        ),
        (
            "literature sources",
            "verified",
            "Guba-Sapir, Bartholdi, Mallery-Zaremsky, GKKL, "
            "Feit-Fine/Macdonald and Fink are real and relevant.",
        ),
        (
            "script checks",
            "pass",
            "Atlas build passes. Level-2 generator order and PSL class "
            "data are correct. The shared-shift cost check passes.",
        ),
        (
            "paper",
            "not a counterexample paper",
            "A paper claiming a Guba-Sapir counterexample would be "
            "wrong. An honest paper can present the construction and "
            "the necklace obstruction as a negative result.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS validation_audit")
    con.execute(
        """
        CREATE TABLE validation_audit (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO validation_audit VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Validation audit of the positive Guba-Sapir route",
        "",
        "The audit was run before writing the paper. The necklace series",
        "is exponential in the defect. A later weighted-count attempt",
        "used a wrong level-per-defect cost and is rejected. The defect",
        "is linear in word length, so the exponential defect count is an",
        "exponential word-length count.",
        "",
        "## The defect grading",
        "",
        "The necklace generating function is",
        "",
        "    N(x) = sum_{k>=1} phi(k)/k * log(1/(1-P(x^k))).",
        "",
        "The earlier argument placed the dominant singularity at `x=1`.",
        "That is wrong. The singularity of `log(1/(1-P(x)))` is where",
        "`P(x)=1`, i.e. where the nonempty partition generating function",
        "equals 1. The equation `P(x)=1` has a positive root inside the",
        "unit disk, at `x` about `0.37`.",
        "",
        "Therefore the necklace series has radius of convergence",
        "strictly less than 1, and its coefficients grow exponentially in",
        "the defect.",
        "",
        "## The computation",
        "",
        "The number of necklaces of partitions for defect `D=1,...,12`",
        "is",
        "",
        "    1, 3, 6, 14, 28, 68, 148, 358, 845, 2061, 5018, 12458.",
        "",
        "The last ratio is 2.48. This is exponential growth in the",
        "defect.",
        "",
        "## The word-length correction",
        "",
        "The defect is linear in word length. A class of defect `d` has",
        "local word length `Theta(d)`, at least `d/2` and at most `3d`",
        "in the 3-cycle generators. The level constraint is `i >= d-3`.",
        "The shift cost along a spine is shared: beads at levels",
        "`i_1 < ... < i_k` have total `z`-count `2*i_k`, not the sum of",
        "the levels. A necklace of total defect `D` costs `O(D)`.",
        "",
        "So the necklace step proves exponential conjugacy growth. The",
        "alternating tower is not a Guba-Sapir counterexample.",
        "",
        "## What survives",
        "",
        "* Finite presentability of the alternating tower, modulo the",
        "  L-presentation induction. The necklace correction does not",
        "  affect it.",
        "* Exponential word growth from the free subsemigroup `z, xz`,",
        "  after correcting `x` to a local 3-cycle in `A_6`.",
        "* The local class-growth bound `c_m(L) <= e^(O(sqrt L))` for",
        "  the single alternating groups.",
        "* The Chevalley-family structural analysis.",
        "",
        "## What is withdrawn",
        "",
        "* The subexponential conjugacy growth claim is false.",
        "* The construction satisfies Guba-Sapir.",
        "* The family and Chevalley-family counterexample claims are",
        "  false. The shared-shift cost applies to every tower family.",
        "",
        "## Literature",
        "",
        "The cited sources are real and relevant:",
        "",
        "* Guba-Sapir, *On the conjugacy growth functions of groups*,",
        "  Illinois J. Math. 54 (2010).",
        "* Bartholdi, *Endomorphic presentations of branch groups*,",
        "  J. Algebra 268 (2003).",
        "* Mallery-Zaremsky, *Houghton-like groups from shift-similar",
        "  groups*, J. Combin. Algebra 9 (2025).",
        "* Guralnick-Kantor-Kassabov-Lubotzky, *Presentation of finite",
        "  simple groups: a computational approach*, JAMS 21 (2008).",
        "* Feit-Fine (1960) and Macdonald (1981) for the q-partition",
        "  class formula.",
        "",
        "The error is internal, not a citation problem.",
        "",
        "## Script checks",
        "",
        "The atlas build passes. The level-2 generator order",
        "`362,797,056,000,000` and the PSL class data are correct. The",
        "defect-graded necklace count and the corrected shared-shift",
        "cost model both pass their checks.",
        "",
        "## Paper recommendation",
        "",
        "A paper claiming a Guba-Sapir counterexample would be wrong. An",
        "honest paper can present the construction, the finite",
        "presentability, the exponential word growth, and the necklace",
        "obstruction as a negative result. The shared-shift cost model",
        "explains why the tower families cannot be counterexamples.",
        "",
        "The table is `validation_audit`.",
    ]
    (DATA / "VALIDATION.md").write_text("\n".join(lines) + "\n")
    print("validation_audit:", len(rows), "rows")


if __name__ == "__main__":
    main()
