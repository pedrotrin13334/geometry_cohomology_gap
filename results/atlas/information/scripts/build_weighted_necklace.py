#!/usr/bin/env python3
"""Record the necklace cost model and the corrected conclusion.

An earlier attempt weighted a bead of defect d at level i by i*d. That
model is wrong. In the semidirect product the shift cost of a spine is
shared: a nested word with beads at levels i_1 < ... < i_k has z-count
2*i_k, not the sum of the levels.

The local word length of a class of defect d in A_m is Theta(d). The
3-cycle generators give length at least d/2 and at most 3d. The level
constraint is i >= d-3. So a bead of defect d costs O(d) in total, and
a necklace of total defect D costs O(D).

The number of level patterns of total defect D is exponential in D. The
simplest rigorous lower bound is the number of subsets of levels 1..I of
size L, each carrying a 3-cycle of defect 2 and local length 1. The
nested word has z-count 2I and L local letters, so the word length is
2I + L. The count is C(I,L), which is exponential in I. Distinct subsets
give distinct classes because the level pattern is invariant under the
shift.

So the tower has exponential conjugacy growth. It is not a Guba-Sapir
counterexample.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def main():
    samples = []
    for I in (10, 20, 40, 80):
        L = I // 2
        count = math.comb(I, L)
        samples.append((I, L, count, math.log2(count) / I, 2 * I + L))

    rows = [
        (
            "level-per-defect model",
            "rejected",
            "The model cost i*d per bead. It ignores that the shift cost "
            "is shared along a spine and that the local word length is "
            "already Theta(d). The model is not the word metric of the "
            "semidirect product.",
        ),
        (
            "shared shift cost",
            "theorem",
            "A nested word with beads at levels i_1 < ... < i_k has "
            "z-count 2*i_k. The shifts cancel between adjacent beads.",
        ),
        (
            "local word length",
            "theorem",
            "A class of defect d in A_m has word length at least d/2 and "
            "at most 3d in the 3-cycle generators.",
        ),
        (
            "cost of a necklace",
            "O(D)",
            "The level constraint is i >= d-3. A necklace of total defect "
            "D can be realized at maximum level D+O(1) with local word "
            "length O(D). The total word length is O(D).",
        ),
        (
            "level-pattern lower bound",
            "theorem, exponential",
            "Subsets of levels 1..I of size L with 3-cycle beads give "
            "C(I,L) distinct classes of word length 2I+L. At I=80, "
            "L=40, log2 C(I,L)/I is about 0.956.",
        ),
        (
            "conjugacy growth",
            "exponential",
            "The defect is linear in word length, and the number of "
            "necklaces is exponential in the defect.",
        ),
        (
            "Guba-Sapir counterexample",
            "false for this construction",
            "The corrected cost model restores the exponential "
            "conjugacy growth conclusion.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS weighted_necklace")
    con.execute(
        """
        CREATE TABLE weighted_necklace (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO weighted_necklace VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Necklace cost model: correction",
        "",
        "An earlier script weighted a bead of defect `d` at level `i` by",
        "`i*d` and concluded that the weighted count was subexponential.",
        "That model is wrong.",
        "",
        "## Shared shift cost",
        "",
        "In the semidirect product, the local word at level `i` is a",
        "conjugate `z^i w z^-i`. A product of beads at levels",
        "`i_1 < ... < i_k` can be written with the shifts nested:",
        "",
        "    z^i_1 w_1 z^(i_2-i_1) w_2 ... z^-i_k.",
        "",
        "The total `z`-count is `2*i_k`, not the sum of the levels. The",
        "shift cost is shared along a spine.",
        "",
        "## Local word length",
        "",
        "A class of defect `d` in `A_m` has word length at least `d/2`",
        "and at most `3*d` in the 3-cycle generators. A `3`-cycle has",
        "defect `2` and costs at most three generators. A product of",
        "`d/2` 3-cycles costs at most `3*d`.",
        "",
        "## Cost of a necklace",
        "",
        "The level constraint is `i >= d-3`, so a bead of defect `d`",
        "can be placed at level `O(d)`. A necklace of total defect `D`",
        "costs `O(D)` in word length, not `O(D^2)`.",
        "",
        "## Level-pattern lower bound",
        "",
        "Choose a subset of `L` levels from `1..I`, each carrying a",
        "3-cycle. The nested word has `z`-count `2*I` and `L` local",
        "letters, so the word length is `2*I+L`. Distinct subsets give",
        "distinct classes because the level pattern is invariant under",
        "the shift. The number of classes is at least `C(I,L)`.",
        "",
        "| I | L | C(I,L) | log2 C(I,L)/I | word length |",
        "|---:|---:|---:|---:|---:|",
    ]
    for I, L, count, ratio, cost in samples:
        lines.append(f"| {I} | {L} | {count} | {ratio:.3f} | {cost} |")
    lines += [
        "",
        "The ratio is near `1`, so the count is exponential in `I`.",
        "",
        "## Conclusion",
        "",
        "The defect is linear in word length and the necklace count is",
        "exponential in the defect. The tower has exponential conjugacy",
        "growth. The construction is not a Guba-Sapir counterexample.",
        "",
        "The table is `weighted_necklace`.",
    ]
    (DATA / "WEIGHTED_NECKLACE.md").write_text("\n".join(lines) + "\n")
    print("weighted_necklace:", len(rows), "rows")
    for sample in samples:
        print(sample)


if __name__ == "__main__":
    main()
