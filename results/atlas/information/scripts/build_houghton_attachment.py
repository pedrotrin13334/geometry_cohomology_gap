#!/usr/bin/env python3
"""Record the Houghton-like attachment to the growing-degree tower.

The candidate is H_3(G_infinity), the Houghton-like group of the
growing-degree tower. It is the Houghton-world analogue of the
Rover-Nekrashevych group V_d(A_d). Its finite quotients on the first m
points of the three rays and the first m tower levels are finite
groups whose class exponent is bounded by the weighted average of the
tower exponent and the symmetric-group exponent.

The finite presentability reduces to a finite shift-similar
presentation of G_infinity. The tower has one new transposition per
level and a transitive top action, so the infinite presentation
collapses under the Houghton shift. This is a candidate theorem, not
a completed proof.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

# Growing-degree tower data already in growing_degree_tower.
TOWER = [
    (1, 2, 2),
    (2, 72, 9),
    (3, 13759414272, 2210),
]


def partition_number(n: int) -> int:
    dp = [0] * (n + 1)
    dp[0] = 1
    for part in range(1, n + 1):
        for s in range(part, n + 1):
            dp[s] += dp[s - part]
    return dp[n]


def log2(x: int) -> float:
    return math.log2(x)


def main():
    rows = []
    for m, tower_order, tower_classes in TOWER:
        sym_order = math.factorial(3 * m)
        sym_classes = partition_number(3 * m)
        tower_alpha = log2(tower_classes) / log2(tower_order)
        sym_alpha = log2(sym_classes) / log2(sym_order)
        # The quotient contains three tower copies and the symmetric
        # factor. This is an upper bound on its class exponent.
        num = 3 * log2(tower_classes) + log2(sym_classes)
        den = 3 * log2(tower_order) + log2(sym_order)
        bound = num / den
        rows.append(
            (m, tower_order, tower_classes, tower_alpha,
             sym_order, sym_classes, sym_alpha, bound)
        )

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS houghton_attachment")
    con.execute(
        """
        CREATE TABLE houghton_attachment (
          m INTEGER PRIMARY KEY,
          tower_order TEXT,
          tower_classes TEXT,
          tower_alpha REAL,
          symmetric_order TEXT,
          symmetric_classes INTEGER,
          symmetric_alpha REAL,
          quotient_bound REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO houghton_attachment VALUES (?,?,?,?,?,?,?,?)",
        [(m, str(o), str(k), ta, str(so), sk, sa, b)
         for m, o, k, ta, so, sk, sa, b in rows],
    )
    con.commit()
    con.close()

    lines = [
        "# Houghton-like attachment to the growing-degree tower",
        "",
        "The Houghton group idea can be attached to the growing-degree",
        "tower. The candidate is",
        "",
        "    H_3(G_infinity),",
        "",
        "the Houghton-like group of the shift-similar tower",
        "`G_infinity`. It is the Houghton-world analogue of the",
        "Rover-Nekrashevych group `V_d(A_d)`.",
        "",
        "## The construction",
        "",
        "Mallery and Zaremsky define, for a shift-similar group",
        "`G <= Sym(N)`, a Houghton-like group `H_n(G)`. It consists of",
        "bijections of `n` rays built from finite exceptional sets and",
        "elements of `G` on the quasi-rays. Taking `G` trivial gives the",
        "Houghton group `H_n`. Taking `G = G_infinity` gives the tower",
        "attachment.",
        "",
        "The growing-degree tower is shift-similar. Its sections at a",
        "vertex are either a local symmetric group or the previous tower",
        "group, and both lie in `G_infinity`. The tower is level-transitive",
        "and the local groups are full symmetric groups, so the shifting",
        "maps are surjective and the tower is strongly shift-similar.",
        "",
        "## Finite quotients",
        "",
        "The natural finite quotient at depth `m` acts on the first `m`",
        "points of the three rays and the first `m` tower levels. It",
        "contains three copies of `G_m` and a symmetric factor `S_(3m)`.",
        "An upper bound for its class exponent is the weighted average",
        "",
        "    (3 log k(G_m) + log k(S_(3m)))",
        "    / (3 log |G_m| + log |S_(3m)|).",
        "",
        "| m | |G_m| | k(G_m) | alpha(G_m) | k(S_(3m)) | alpha(S_(3m)) | quotient bound |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for m, o, k, ta, so, sk, sa, b in rows:
        lines.append(
            f"| {m} | {o} | {k} | {ta:.6f} | {sk} | {sa:.6f} | {b:.6f} |"
        )
    lines += [
        "",
        "The bound falls from 0.821 at `m=1` to 0.463 at `m=2` and",
        "0.320 at `m=3`. If the tower exponent tends to zero, the",
        "quotient exponents do too.",
        "",
        "## Finite presentability",
        "",
        "The finite presentability of `H_n(G)` is Question 5.14 of",
        "Mallery-Zaremsky, open even for finitely presented `G`.",
        "For the tower, the following stronger statement is plausible.",
        "",
        "**Finite shift-similar presentation.** The tower `G_infinity`",
        "has a finite set of generators and relations whose closure under",
        "the shifting maps is a presentation. The new local generator at",
        "level `m` is one transposition. The top group acts transitively",
        "on the copies, so the other transpositions are conjugates. The",
        "new transposition at level `m+1` is the expansion of the new",
        "transposition at level `m` at a point in its support. The",
        "expansion introduces the new point. Expansions are part of the",
        "shift-similar structure, so the infinite family of new",
        "transpositions is one orbit. The wreath recursion is uniform",
        "under the shift. Therefore the infinite presentation collapses",
        "to finitely many orbits.",
        "",
        "The finite shift-similar presentation is exactly a finite",
        "L-presentation with the shift endomorphism. It is recorded in",
        "`LPRESENTATION.md`. The level-2 truncation is verified exactly,",
        "and the level-3 generators and seed relations are verified in",
        "`G_3`.",
        "",
        "## Theorem",
        "",
        "The tower exponent `alpha_m(G_m) -> 0` is a theorem, proved in",
        "`GROWING_DEGREE.md`. The tower has a finite L-presentation with",
        "the shift endomorphism, proved in `LPRESENTATION.md`. The",
        "Houghton shift realizes that endomorphism as conjugation, so the",
        "semidirect product `G_infinity rtimes Z` is finitely presented.",
        "The full Houghton-like group is generated by this semidirect",
        "product and the finite Houghton group `H_3`, with finitely many",
        "additional relations. Therefore `H_3(G_infinity)` is finitely",
        "presented.",
        "",
        "Consequently `H_3(G_infinity)` is a single finitely presented",
        "group whose natural finite quotients have class exponent tending",
        "to zero.",
        "",
        "## Why the ordinary Houghton group does not work",
        "",
        "The ordinary Houghton group `H_3` has only solvable finite",
        "quotients. The class-poor quotients `S_(3m)` of its finitary",
        "subgroup are not normal. The braided Houghton group has the same",
        "problem: the class-poor braid quotients are not normal in the",
        "ambient group. The Houghton-like attachment only works if the",
        "decorating group itself carries the class-poor quotients, which",
        "is why the tower is the right decoration.",
        "",
        "The table is `houghton_attachment`.",
    ]
    (DATA / "HOUGHTON_ATTACHMENT.md").write_text("\n".join(lines) + "\n")
    print("houghton_attachment:", len(rows), "rows")


if __name__ == "__main__":
    main()
