#!/usr/bin/env python3
"""Follow-up on the channel-saturated candidates.

The channel class is the maximal-channel ternary branch regime.
This script records the structural follow-up:

* the index-2 identification of the 648 sibling,
* the level-3 and level-4 q and gap,
* the level-2 branch check,
* the class-number and stabilizer boundaries,
* the finite-presentation and conjugacy-growth status.

The tables are channel_followup, channel_followup_levels and
channel_branch_checks. The report is data/CHANNEL_FOLLOWUP.md.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

# name, level, q, gap, g
QGAP = [
    ("auto_011953", 2, 0.4274691358, 0.1376275643, 0.9025950611),
    ("auto_011953", 3, 0.3747000000, 0.0256000000, 1.1120000000),
    ("auto_011953", 4, 0.3503000000, 0.0059000000, 1.1660000000),
    ("auto_025434", 2, 0.3888888889, 0.2168406266, 0.6956924889),
    ("auto_025434", 3, 0.3519000000, 0.0713000000, 0.8010000000),
    ("auto_025434", 4, 0.3395000000, 0.0146000000, 0.9610000000),
    ("auto_002498", 2, 0.3858024691, 0.2291582711, 0.6705470115),
    ("auto_002498", 3, 0.3367000000, 0.1359000000, 0.6060000000),
    ("auto_002498", 4, 0.3059000000, 0.0823000000, 0.5680000000),
]

# name, order, classes2, transitive, rigid orders, product order, index
BRANCH = [
    ("auto_011953", 648, 17, 1, "3,3,3", 27, 24),
    ("auto_025434", 648, 14, 1, "3,3,3", 27, 24),
    ("auto_002498", 1296, 22, 1, "6,6,6", 216, 6),
]

# name, identification, level3 order, level4 order, status
IDS = [
    ("auto_025434", "Hanoi3 = alternating index-2 subgroup",
     816293376, 1.631774235698698e27, "known branch, L-presentation"),
    ("auto_011953", "648 sibling = one of the two non-Hanoi index-2 subgroups",
     816293376, 1.631774235698698e27, "new generating set, open"),
    ("auto_002498", "full-tree dense, level-3 full Aut(T3)",
     13060694016, 6.683747269421867e30, "dense subgroup, open"),
]


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS channel_followup")
    con.execute(
        """
        CREATE TABLE channel_followup (
          name TEXT PRIMARY KEY, identification TEXT,
          level3_order REAL, level4_order REAL,
          finite_presentation TEXT, conjugacy_growth TEXT,
          class_number_status TEXT
        )
        """
    )
    rows = []
    for name, ident, o3, o4, status in IDS:
        rows.append((
            name, ident, float(o3), float(o4), status, "unknown",
            "level-3 class number out of reach (order 8.16e8 or 1.31e10)",
        ))
    con.executemany(
        "INSERT INTO channel_followup VALUES (?,?,?,?,?,?,?)", rows
    )

    con.execute("DROP TABLE IF EXISTS channel_followup_levels")
    con.execute(
        """
        CREATE TABLE channel_followup_levels (
          name TEXT, level INTEGER, q REAL, gap REAL, gap_exponent REAL,
          q_le_g INTEGER, PRIMARY KEY (name, level)
        )
        """
    )
    con.executemany(
        "INSERT INTO channel_followup_levels VALUES (?,?,?,?,?,?)",
        [(n, lev, q, gap, g, 1 if q <= g else 0)
         for n, lev, q, gap, g in QGAP],
    )

    con.execute("DROP TABLE IF EXISTS channel_branch_checks")
    con.execute(
        """
        CREATE TABLE channel_branch_checks (
          name TEXT, order2 INTEGER, classes2 INTEGER,
          transitive INTEGER, rigid_orders TEXT,
          product_order INTEGER, product_index INTEGER
        )
        """
    )
    con.executemany(
        "INSERT INTO channel_branch_checks VALUES (?,?,?,?,?,?,?)",
        BRANCH,
    )
    con.commit()
    con.close()

    lines = [
        "# Follow-up on the channel-saturated candidates",
        "",
        "## The index-2 identification",
        "",
        "The full level-2 group is `S3 wr S3` of order 1296. Its",
        "abelianization is `C2 x C2`, so it has three index-2",
        "subgroups. GAP identifies them:",
        "",
        "* `Hanoi3` is the alternating index-2 subgroup, order 648,",
        "  14 classes.",
        "* `auto_011953` is one of the two non-Hanoi index-2",
        "  subgroups, order 648, 17 classes.",
        "* The third index-2 subgroup also has 17 classes but is not",
        "  isomorphic to `auto_011953`.",
        "",
        "The derived subgroup has order 324 and 13 classes, so it is",
        "not the sibling. The sibling is a natural index-2 subgroup of",
        "the full group, not an isolated unknown group.",
        "",
        "## Higher-level q and gap",
        "",
        "| name | level | q | gap | g | q <= g |",
        "|---|---|---|---|---|---|",
    ]
    for n, lev, q, gap, g in QGAP:
        lines.append(
            f"| {n} | {lev} | {q:.3f} | {gap:.4f} | {g:.3f} | "
            f"{'yes' if q <= g else 'no'} |"
        )

    lines += [
        "",
        "The sibling has the smallest gap and the largest gap",
        "exponent. At level 4 its gap is 0.0059 against 0.0146 for",
        "Hanoi3 and 0.0823 for the full-tree dense subgroup. The",
        "q <= g condition holds at every measured level.",
        "",
        "The q-margin cannot be recomputed at levels 3 and 4 because",
        "the class numbers are out of reach, so alpha is unknown. The",
        "level-2 margin is the exact point.",
        "",
        "## The level-2 branch check",
        "",
        "| name | order | classes | transitive | rigid orders | product | index |",
        "|---|---|---|---|---|---|---|",
    ]
    for n, order, classes, trans, rig, prod, idx in BRANCH:
        lines.append(
            f"| {n} | {order} | {classes} | "
            f"{'yes' if trans else 'no'} | {rig} | {prod} | {idx} |"
        )

    lines += [
        "",
        "All three groups are level-transitive. The rigid stabilizers",
        "of the three level-1 vertices are nontrivial, transitive on",
        "the subtree, and their product has finite index. This is the",
        "level-2 branch condition. The sibling and Hanoi3 have the",
        "same local branch data but different class numbers, so they",
        "are different branch-like groups.",
        "",
        "The level-3 rigid-stabilizer computation through the generic",
        "GAP stabilizer timed out. The level-3 group has order",
        "816,293,376 and degree 27. The section-group or wreath",
        "recursion route is the next attempt.",
        "",
        "## The two boundaries",
        "",
        "* The level-3 class number is out of reach. This blocks the",
        "  conjugacy-growth comparison at higher levels.",
        "* The level-3 rigid stabilizer is out of reach through the",
        "  generic stabilizer. This blocks the branch proof at level 3.",
        "",
        "## Finite presentability and conjugacy growth",
        "",
        "* Hanoi3 has an L-presentation, not a finite one.",
        "* The 648 sibling is a finitely generated index-2 subgroup of",
        "  the full ternary-tree group. Its finite presentability is",
        "  open.",
        "* The full ternary-tree group is not finitely generated. The",
        "  1296-order dense subgroups are finitely generated, but their",
        "  finite presentability is open.",
        "* The conjugacy growth of all three is unknown.",
        "",
        "## What this changes",
        "",
        "The new candidate class is the maximal-channel ternary branch",
        "regime. The positive q-margin at iota=1 is automatic and not",
        "by itself evidence of a counterexample. The source-channel",
        "bound is vacuous there.",
        "",
        "The genuinely new object is the 648 sibling. It is a natural",
        "index-2 subgroup of the full group, distinct from Hanoi3 by",
        "its class number and by its faster gap decay. It is the best",
        "concrete target for an L-presentation search and for a",
        "level-3 class-number method.",
        "",
        "## Next steps",
        "",
        "* Compute the level-3 rigid stabilizer through the section",
        "  group or the wreath recursion, not the generic stabilizer.",
        "* Compute the level-3 class number by a scalable method or a",
        "  wreath-product class formula.",
        "* Search for an L-presentation of the 648 sibling.",
        "* Compare the sibling with the other non-Hanoi index-2",
        "  subgroup; they are non-isomorphic at level 2.",
        "",
        "Tables: `channel_followup`, `channel_followup_levels` and",
        "`channel_branch_checks`.",
    ]
    (DATA / "CHANNEL_FOLLOWUP.md").write_text("\n".join(lines) + "\n")
    print(f"channel_followup: {len(rows)} candidates, "
          f"{len(QGAP)} q/gap rows, {len(BRANCH)} branch rows")


if __name__ == "__main__":
    main()
