#!/usr/bin/env python3
"""Record the engineering barrier for a necklace-passing family.

The question is whether a family can keep the finite presentation,
exponential word growth and class-poor local data, and also collapse the
level-position necklace.

The answer recorded here is a reduction, not a construction.

1. Level-position lower bound. In a level-preserving tower, subsets of
   levels carrying local 3-cycles give C(I,L) distinct classes of word
   length O(I). This is the necklace obstruction.

2. Quotient monotonicity. A quotient of a group has at most the class
   growth of the group. So a construction with an infinite finitely
   generated quotient H has class growth at least that of H. H must
   itself be class-poor.

3. Head-group requirement. In a semidirect or wreath construction the
   head H is a quotient. Known finitely generated class-poor groups are
   finite, virtually nilpotent with polynomial growth, or not finitely
   generated. None supplies an infinite finitely generated head of
   exponential growth.

4. Tower escape. The tower avoids the quotient obstruction by using
   finite heads at each level. The limit then has the level-position
   necklace, so the escape fails.

5. Just-infinite requirement. A counterexample must have no infinite
   class-rich quotient. The known finitely presented just-infinite
   groups are Thompson-like or branch-like. The known ones have
   exponential conjugacy growth.

6. Remaining target. A new finitely presented just-infinite group with a
   highly homogeneous action and no symmetric or alternating local
   structure. This is a different construction, not another local group
   in the tower.

So the family search reduces to the open Guba-Sapir problem. The atlas
records the reduction and the known barriers.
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
            "level-position lower bound",
            "theorem",
            "Subsets of levels 1..I of size L carrying local 3-cycles give "
            "C(I,L) distinct classes of word length O(I). The level "
            "pattern is invariant under the shift.",
        ),
        (
            "quotient monotonicity",
            "theorem",
            "If Gamma surjects onto H, the class growth of Gamma is at "
            "least the class growth of H. Distinct H-classes lift to "
            "distinct Gamma-classes.",
        ),
        (
            "head-group requirement",
            "necessary condition",
            "In a semidirect or wreath construction the head H is a "
            "quotient. H must have subexponential class growth.",
        ),
        (
            "known class-poor heads",
            "insufficient",
            "Finite groups have constant class growth but bounded word "
            "growth. Virtually nilpotent groups have polynomial class "
            "growth but polynomial word growth. S_infinity is class-poor "
            "but not finitely generated.",
        ),
        (
            "tower escape",
            "fails",
            "The tower uses finite heads at each level, so the quotient "
            "obstruction does not apply. The limit then has the "
            "level-position necklace, so the escape fails.",
        ),
        (
            "just-infinite requirement",
            "necessary condition",
            "A counterexample must have no infinite class-rich quotient. "
            "This forces a just-infinite or nearly just-infinite group.",
        ),
        (
            "known just-infinite groups",
            "class-rich",
            "Thompson T and V, the Higman-Thompson groups, Brin's nV and "
            "the known branch-like groups have exponential conjugacy "
            "growth.",
        ),
        (
            "finite local groups",
            "theorem",
            "A finite square complex gives finite vertex groups. Local "
            "transitivity is bounded by the local degree.",
        ),
        (
            "defect homogeneity",
            "necessary condition",
            "Subexponential class growth needs unbounded local "
            "homogeneity to collapse defect configurations larger than "
            "the local degree.",
        ),
        (
            "infinite local groups",
            "conflict",
            "Infinite links make the tree non-locally-finite and the "
            "square complex infinite. Finite presentability is lost, or "
            "the construction becomes a tower and the level-position "
            "necklace returns.",
        ),
        (
            "Burger-Mozes trade-off",
            "barrier",
            "In the product-of-trees lattice construction, finite "
            "presentation and unbounded local homogeneity cannot both "
            "hold.",
        ),
        (
            "remaining target",
            "open",
            "A new finitely presented just-infinite group with a highly "
            "homogeneous action and no symmetric or alternating local "
            "structure. This is a different construction, not another "
            "local group in the tower.",
        ),
        (
            "status",
            "reduction to Guba-Sapir",
            "The family search reduces to the open problem. No known "
            "family passes the necklace.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS engineering_barrier")
    con.execute(
        """
        CREATE TABLE engineering_barrier (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO engineering_barrier VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Engineering barrier for a necklace-passing family",
        "",
        "The target is a family that keeps finite presentation, exponential",
        "word growth and class-poor local data, and also collapses the",
        "level-position necklace.",
        "",
        "## 1. The level-position lower bound",
        "",
        "In a level-preserving tower, choose `L` levels from `1..I` and put",
        "a 3-cycle at each. The nested word has word length `2I+L`.",
        "Distinct subsets give distinct classes, so there are at least",
        "`C(I,L)` classes. This is the necklace obstruction.",
        "",
        "## 2. Quotient monotonicity",
        "",
        "A quotient has at most the class growth of the ambient group.",
        "If `Gamma` surjects onto `H`, the classes of `H` lift to distinct",
        "classes of `Gamma`. So `Gamma` has at least the class growth of",
        "`H`.",
        "",
        "## 3. The head-group requirement",
        "",
        "In a semidirect or wreath construction the head is a quotient.",
        "The head must therefore be class-poor. The known finitely",
        "generated class-poor groups are finite, virtually nilpotent with",
        "polynomial growth, or not finitely generated. None gives an",
        "infinite finitely generated head of exponential growth.",
        "",
        "## 4. Why the tower escape fails",
        "",
        "The tower avoids the head obstruction by using finite heads at",
        "each level. The limit then has independent level positions, and",
        "the level-position lower bound applies. The escape fails.",
        "",
        "## 5. The just-infinite requirement",
        "",
        "A counterexample must have no infinite class-rich quotient. This",
        "forces a just-infinite or nearly just-infinite group. The known",
        "finitely presented just-infinite groups are Thompson-like or",
        "branch-like, and the known ones have exponential conjugacy",
        "growth.",
        "",
        "## 6. The remaining target",
        "",
        "A new finitely presented just-infinite group with a highly",
        "homogeneous action and no symmetric or alternating local",
        "structure. That is a different construction, not another choice",
        "of local group in the tower.",
        "",
        "## 7. The finite-presentation and homogeneity trade-off",
        "",
        "The Burger-Mozes construction sharpens the barrier. A finite",
        "square complex gives finite vertex groups, so the local action",
        "is only `k`-transitive for a bounded `k`. Defect configurations",
        "larger than `k` are not collapsed by the local group.",
        "",
        "Unbounded local homogeneity needs an infinite local group, which",
        "needs an infinite link. Then the tree is not locally finite and",
        "the square complex is infinite. Finite presentability is lost,",
        "or the construction becomes a tower and the level-position",
        "necklace returns.",
        "",
        "So in the product-of-trees lattice construction, finite",
        "presentation and unbounded local homogeneity cannot both hold.",
        "The modification that would force subexponential class growth",
        "breaks the finite presentation.",
        "",
        "## Conclusion",
        "",
        "The family search reduces to the open Guba-Sapir problem. No",
        "known family passes the necklace. The honest current result is",
        "the barrier itself.",
        "",
        "The table is `engineering_barrier`.",
    ]
    (DATA / "ENGINEERING_BARRIER.md").write_text("\n".join(lines) + "\n")
    print("engineering_barrier:", len(rows), "rows")


if __name__ == "__main__":
    main()
