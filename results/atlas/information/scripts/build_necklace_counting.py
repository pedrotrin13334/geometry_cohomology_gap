#!/usr/bin/env python3
"""Record the defect-graded necklace count.

The shift psi adds a 1 to each local partition and inserts the identity
at level 2. Removing the 1s gives the reduced partition, whose size is
the defect. The reduced partitions are invariant under the shift.

A psi-orbit is therefore the cyclic shift class of the sequence of
reduced partitions. Conversely, every necklace of reduced partitions is
realized by choosing a high enough starting level and padding with 1s.

So the number of psi-orbits equals the number of necklaces of reduced
partitions. Graded by defect, that number grows exponentially.

The defect is linear in word length. A class of defect d has local word
length Theta(d) in the 3-cycle generators, and the level constraint is
i >= d-3. The shift cost along a spine is shared: beads at levels
i_1 < ... < i_k have z-count 2*i_k, not the sum of the levels. So a
necklace of total defect D costs O(D).

The necklace count is exponential in D, hence exponential in word
length. The tower has exponential conjugacy growth. It is not a
Guba-Sapir counterexample. The earlier weighted-count reopening used a
wrong level-per-defect cost; see build_weighted_necklace.py.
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
            "psi adds a 1 to each local partition and inserts the "
            "identity at level 2. The reduced partition is invariant.",
        ),
        (
            "necklace correspondence",
            "theorem, bijection",
            "A psi-orbit is the cyclic shift class of the sequence of "
            "reduced partitions. Every necklace is realized by padding "
            "with 1s at a high enough level.",
        ),
        (
            "necklace count",
            "exponential in defect",
            "Counts 1,3,6,14,28,68,148,358,845,2061,5018,12458 for "
            "defect D=1..12, last ratio 2.48. The grading variable is "
            "defect, not word length.",
        ),
        (
            "word-length grading",
            "linear in defect",
            "A class of defect d has local word length Theta(d). The "
            "level constraint is i >= d-3 and the shift cost along a "
            "spine is shared. A necklace of total defect D costs O(D).",
        ),
        (
            "conjugacy growth",
            "exponential",
            "The number of necklaces is exponential in the total defect, "
            "and the total defect is linear in the word length.",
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
        "# Corrected necklace conclusion: exponential conjugacy growth",
        "",
        "The earlier argument treated the necklace count as an upper",
        "bound and placed the singularity at `x=1`. Both moves were",
        "wrong.",
        "",
        "## The shift on partitions",
        "",
        "The endomorphism `psi` maps a local class at level `i` to level",
        "`i+1` by adding a fixed point. On partitions, it adds a part of",
        "size 1. Removing all the 1s gives the **reduced partition**,",
        "whose size is the defect. The reduced partition is invariant",
        "under `psi`.",
        "",
        "## The bijection",
        "",
        "A `psi`-orbit is the cyclic shift class of the sequence of",
        "reduced partitions. Conversely, every necklace of reduced",
        "partitions is realized by choosing a high enough starting level",
        "and padding with 1s. So the number of `psi`-orbits equals the",
        "number of necklaces of reduced partitions.",
        "",
        "## The count",
        "",
        "The number of necklaces of partitions for defect `D=1,...,12`",
        "is",
        "",
        "    1, 3, 6, 14, 28, 68, 148, 358, 845, 2061, 5018, 12458.",
        "",
        "The last ratio is 2.48. This is exponential growth in the",
        "defect.",
        "",
        "## The word-length grading",
        "",
        "The defect is linear in word length. A class of defect `d` has",
        "local word length `Theta(d)`: at least `d/2` and at most `3d`",
        "in the 3-cycle generators. The level constraint is `i >= d-3`.",
        "The shift cost along a spine is shared, so beads at levels",
        "`i_1 < ... < i_k` have total `z`-count `2*i_k`, not the sum of",
        "the levels. A necklace of total defect `D` costs `O(D)`.",
        "",
        "## Conclusion",
        "",
        "The number of necklaces is exponential in the defect, and the",
        "defect is linear in word length. The tower has exponential",
        "conjugacy growth. It is not a Guba-Sapir counterexample.",
        "",
        "The earlier weighted-count reopening used a wrong",
        "level-per-defect cost. The corrected cost model is in",
        "`weighted_necklace`.",
        "",
        "The table is `necklace_counting`.",
    ]
    (DATA / "NECKLACE_COUNTING.md").write_text("\n".join(lines) + "\n")
    print("necklace_counting:", len(rows), "rows")


if __name__ == "__main__":
    main()
