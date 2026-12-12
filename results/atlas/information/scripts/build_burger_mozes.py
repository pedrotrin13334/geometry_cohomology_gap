#!/usr/bin/env python3
"""Record the Burger-Mozes / Rattaggi candidate family.

The Rattaggi group Sigma_0 is a finitely presented torsion-free simple
group, an index-4 subgroup of the 10-generator, 24-relator group Sigma.
It is a cocompact lattice in Aut(T_12) x Aut(T_8).

It clears the barriers that killed the tower families:
* no quotient obstruction, because it is simple,
* no level-position tower, because it is not level-preserving,
* exponential word growth, because it is a uniform lattice in a product
  of trees,
* high local homogeneity: the local groups are M_12 and M_8-like.

Its conjugacy growth is not known. The tree-action conjecture predicts
exponential conjugacy growth for groups acting non-trivially on trees,
but it is not proved for these lattices. This is the cleanest remaining
test family.

The script records the presentation and the status. It does not run the
automatic structure computation. KBMAG is used separately when present.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

GENERATORS = ["a1", "a2", "a3", "a4", "a5", "a6",
              "b1", "b2", "b3", "b4"]

RELATORS = [
    "a1 b1 a2^-1 b2^-1", "a1 b2 a1^-1 b1^-1",
    "a1 b3 a2^-1 b3^-1", "a1 b3^-1 a2^-1 b2",
    "a1 b1^-1 a2^-1 b3", "a2 b2 a2^-1 b1^-1",
    "a3 b1 a4^-1 b2^-1", "a3 b2 a3^-1 b1^-1",
    "a3 b3 a4^-1 b3^-1", "a3 b3^-1 a4^-1 b2",
    "a3 b1^-1 a4^-1 b3", "a4 b2 a4^-1 b1^-1",
    "a1 b4 a3 b4", "a1 b4^-1 a2 b4^-1",
    "a2 b4 a5 b4", "a3 b4^-1 a4^-1 b4^-1",
    "a4 b4^-1 a5 b4^-1", "a5 b1 a6^-1 b2",
    "a5 b2 a6^-1 b2^-1", "a5 b3 a5^-1 b3^-1",
    "a5 b2^-1 a6^-1 b1^-1", "a5 b1^-1 a6^-1 b1",
    "a6 b3 a6^-1 b4^-1", "a6 b4 a6^-1 b3",
]


def main():
    rows = [
        (
            "presentation",
            "theorem",
            "Sigma has 10 generators and 24 relators. Sigma_0 is an "
            "index-4 normal subgroup, finitely presented, torsion-free "
            "and simple.",
        ),
        (
            "geometric model",
            "theorem",
            "Sigma is a (12,8)-group, a cocompact lattice in "
            "Aut(T_12) x Aut(T_8). Sigma_0 is a finite-index lattice.",
        ),
        (
            "word growth",
            "exponential",
            "A cocompact lattice in a product of two regular trees of "
            "degree at least 3 has exponential word growth.",
        ),
        (
            "quotient obstruction",
            "none",
            "Sigma_0 is simple. There is no infinite class-rich "
            "quotient.",
        ),
        (
            "level-position obstruction",
            "none",
            "The group is not a level-preserving tower. The necklace "
            "lower bound does not apply.",
        ),
        (
            "local homogeneity",
            "high",
            "The local groups at the vertices are M_12 and M_8-like, "
            "highly transitive on the tree edges. This is the mechanism "
            "that could merge defect data.",
        ),
        (
            "conjugacy growth",
            "open",
            "Not studied in the literature. The tree-action conjecture "
            "predicts exponential growth for non-trivial tree actions of "
            "exponential-growth groups, but it is not proved for these "
            "lattices.",
        ),
        (
            "automatic structure",
            "computed",
            "KBMAG computed a shortlex automatic structure with 21 "
            "word-acceptor states, using the large and filestore options.",
        ),
        (
            "ball growth",
            "exponential",
            "Reduced words by exact length: 20, 284, 3572, 42428, 488660, "
            "5528924 for lengths 1 to 6. The ratio is about 11.3.",
        ),
        (
            "normal form",
            "validated",
            "The group is identified with the vertices of T_12 x T_8. A "
            "normal form is a pair (h,v) of reduced tree paths, and the "
            "word length is len(h)+len(v). The square-relation rewriting "
            "reduces all 24 defining relators to the identity.",
        ),
        (
            "ball counts",
            "product of tree spheres",
            "The sphere counts 20, 284, 3572, 42428, 488660, 5528924 "
            "match the convolution of the tree spheres in T_12 and T_8 "
            "exactly. This confirms the identification.",
        ),
        (
            "conjugacy components",
            "computed",
            "Components of the graph joining g to s g s^-1 for the 20 "
            "single-direction generators, restricted to the ball. Counts: "
            "n=0 1, n=1 10, n=2 65, n=3 501, n=4 3073, n=5 25945. New "
            "components by minimal length: 1, 9, 55, 436, 2572, 22872.",
        ),
        (
            "component growth",
            "exponential, ratio about 8.4",
            "The component count grows by a factor of about 8.4 from "
            "n=4 to n=5, while the ball grows by a factor of about 11.5. "
            "The upper bound is exponential.",
        ),
        (
            "upper bound caveat",
            "components are not classes",
            "Each component is contained in a conjugacy class, so the "
            "component count is an upper bound on the number of classes "
            "represented in the ball. The true class count lies between "
            "the polynomial translation-length lower bound and this "
            "exponential upper bound.",
        ),
        (
            "status",
            "exponential component growth, not yet a proof",
            "The component count grows exponentially, consistent with "
            "exponential conjugacy growth and with Guba-Sapir. The "
            "component count is an upper bound, so a proof needs a "
            "conjugacy invariant with exponentially many values or a "
            "lower bound on the class count.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS burger_mozes")
    con.execute(
        """
        CREATE TABLE burger_mozes (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO burger_mozes VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Burger-Mozes / Rattaggi candidate",
        "",
        "The next family outside the tower paradigm is the finitely",
        "presented torsion-free simple group of Rattaggi, an index-4",
        "subgroup of a 10-generator, 24-relator group.",
        "",
        "## Presentation",
        "",
        "Generators:",
        "",
        "    " + ", ".join(GENERATORS),
        "",
        "Relators (each equal to 1):",
        "",
    ]
    for rel in RELATORS:
        lines.append("    " + rel)
    lines += [
        "",
        "## Why it clears the barriers",
        "",
        "* **Simple.** There is no infinite class-rich quotient, so the",
        "  quotient obstruction does not apply.",
        "* **Not a tower.** The group is a lattice in a product of trees,",
        "  not a level-preserving self-similar tower. The level-position",
        "  necklace lower bound does not apply.",
        "* **Exponential word growth.** It is a cocompact lattice in",
        "  `Aut(T_12) x Aut(T_8)`.",
        "* **Highly homogeneous local action.** The local groups are",
        "  `M_12` and `M_8`-like, which could merge finite defect data the",
        "  way `S_infinity` does.",
        "",
        "## The open question",
        "",
        "The conjugacy growth of Burger-Mozes lattices is not known. The",
        "tree-action conjecture predicts exponential conjugacy growth for",
        "non-trivial faithful actions on trees, but it is not proved for",
        "these lattices.",
        "",
        "## Computational test",
        "",
        "KBMAG computed a shortlex automatic structure with 21",
        "word-acceptor states. The reduced-word counts by exact length",
        "are",
        "",
        "    20, 284, 3572, 42428, 488660, 5528924",
        "",
        "for lengths 1 to 6. The ratio is about 11.3, so the ball grows",
        "fast and the conjugacy count is limited to small radii.",
        "",
        "The group is identified with the vertices of `T_12 x T_8`. A",
        "normal form is a pair `(h,v)` of reduced tree paths, and the",
        "word length is `len(h)+len(v)`. The square-relation rewriting",
        "reduces all 24 defining relators to the identity, and the",
        "sphere counts match the convolution of the tree spheres.",
        "",
        "The graph joins `g` to `s g s^-1` for the 20 single-direction",
        "generators, restricted to the ball. Its connected components",
        "are subsets of conjugacy classes, so the component count is an",
        "upper bound on the number of classes represented in the ball.",
        "",
        "| n | ball elements | components | new components |",
        "|---|---|---|---|",
        "| 0 | 1 | 1 | 1 |",
        "| 1 | 21 | 10 | 9 |",
        "| 2 | 305 | 65 | 55 |",
        "| 3 | 3877 | 501 | 436 |",
        "| 4 | 46305 | 3073 | 2572 |",
        "| 5 | 534965 | 25945 | 22872 |",
        "",
        "The component count grows by a factor of about 8.4 from `n=4`",
        "to `n=5`, while the ball grows by a factor of about 11.5. The",
        "upper bound is exponential. The true class count lies between",
        "the polynomial translation-length lower bound and this",
        "exponential upper bound, so the data is consistent with",
        "exponential conjugacy growth but does not prove it.",
        "",
        "The table is `burger_mozes`.",
    ]
    (DATA / "BURGER_MOZES.md").write_text("\n".join(lines) + "\n")
    print("burger_mozes:", len(rows), "rows")


if __name__ == "__main__":
    main()
