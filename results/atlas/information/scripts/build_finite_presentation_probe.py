#!/usr/bin/env python3
"""Finite-presentation probe for the 648 sibling (L6).

The 648 sibling `auto_011953` is the best finite-presentation target
produced by the channel class. This script records the structural
probe:

* the constant two-state automaton,
* the level orders and the activity growth,
* the level-1 and level-2 groups,
* the level-2 presentation as a seed for an L-presentation,
* the failure of the naive section endomorphism,
* the contracting-test status against Grigorchuk and Hanoi3.

It does not settle finite presentability. It records what was tested
and why the simple L-presentation route collapses.

Tables: finite_presentation_probe, finite_presentation_levels and
finite_presentation_checks. Report:
data/FINITE_PRESENTATION_PROBE.md.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

NAME = "auto_011953"
TRANS = "[[1,2,2],[1,2,2]]"
OUTS = "[[3,1,2],[2,1,3]]"
ROOT_A = "(1 3 2)"
ROOT_B = "(1 2)"

# level, degree, log2 order, classes, activity a, activity b
LEVELS = [
    (1, 3, math.log2(6), 3, 3, 2),
    (2, 9, math.log2(648), 17, 9, 8),
    (3, 27, math.log2(816293376), None, 27, 26),
    (4, 81, math.log2(1.631774235698698e27), None, 81, 80),
]

# The level-2 group: order 648, 17 classes, abelianization C2.
RELS2 = [
    "(a*b^-1)^2",
    "b^4",
    "(a*b)^4",
    "a^9",
    "a^-2*b*a*b^-1*a^-1*(b*a*b)^2",
    "(a*b*a^2)^4",
    "(a^-1*b^-1*a^-1)^6",
]

CHECKS = [
    ("grigorchuk_contracting", "true",
     "FR IsContracting returns true for GrigorchukGroup"),
    ("hanoi3_contracting", "true",
     "FR IsContracting returns true for HanoiGroup(3)"),
    ("sibling_contracting_900s", "no termination",
     "FR IsContracting does not terminate on the sibling in 900s"),
    ("sibling_activity", "full",
     "a moves 3^n points and b moves 3^n-1 points at levels 1 to 10"),
    ("naive_lpresentation", "collapses to C2",
     "both generators have sections (a,b,b), so sigma(a)=sigma(b)=a*b^2"),
    ("finite_presentability", "open",
     "no finite presentation or obstruction is known"),
]


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS finite_presentation_probe")
    con.execute(
        """
        CREATE TABLE finite_presentation_probe (
          item TEXT PRIMARY KEY, value TEXT, note TEXT
        )
        """
    )
    probe = [
        ("name", NAME, "the 648 sibling, index-2 subgroup of S3 wr S3"),
        ("trans", TRANS, "constant transition table, both states equal"),
        ("outs", OUTS, "root permutations a=(1 3 2), b=(1 2)"),
        ("root_group", "S3", "order 6, three classes"),
        ("level2_group", "648/17", "order 648, 17 classes"),
        ("level2_abelian", "C2", "AbelianInvariants = [2]"),
        ("level2_relators", "7", "two-generator presentation recorded"),
        ("level3_order", "816293376", "from the channel follow-up"),
        ("level4_order", "1.631774235698698e27", "from the channel follow-up"),
    ]
    con.executemany(
        "INSERT INTO finite_presentation_probe VALUES (?,?,?)", probe
    )

    con.execute("DROP TABLE IF EXISTS finite_presentation_levels")
    con.execute(
        """
        CREATE TABLE finite_presentation_levels (
          level INTEGER PRIMARY KEY, degree INTEGER, order_log2 REAL,
          classes INTEGER, activity_a INTEGER, activity_b INTEGER
        )
        """
    )
    con.executemany(
        "INSERT INTO finite_presentation_levels VALUES (?,?,?,?,?,?)",
        LEVELS,
    )

    con.execute("DROP TABLE IF EXISTS finite_presentation_checks")
    con.execute(
        """
        CREATE TABLE finite_presentation_checks (
          check_ TEXT PRIMARY KEY, result TEXT, note TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO finite_presentation_checks VALUES (?,?,?)", CHECKS
    )
    con.commit()
    con.close()

    lines = [
        "# Finite-presentation probe for the 648 sibling (L6)",
        "",
        "The 648 sibling `auto_011953` is the best finite-presentation",
        "target produced by the channel class. It is finitely generated,",
        "branch at levels 3 and 4 with maximal rigid stabilizers, and",
        "not known to be finitely presented.",
        "",
        "## The automaton",
        "",
        "The sibling is a constant two-state automaton on the ternary",
        "tree. Both states have the same transition table",
        "",
        "    trans = [[1,2,2],[1,2,2]]",
        "",
        "and the output permutations are",
        "",
        f"    a = {ROOT_A},  b = {ROOT_B}.",
        "",
        "The root group is $S_3$ of order 6. The level orders are",
        "6, 648, 816293376 and 1.631774235698698e27. The level-2",
        "group has order 648 and 17 classes, against 14 for Hanoi3.",
        "",
        "## Activity growth",
        "",
        "| level | degree | log2 order | classes | activity a | activity b |",
        "|---|---|---|---|---|---|",
    ]
    for level, degree, lo, classes, aa, ab in LEVELS:
        lines.append(
            f"| {level} | {degree} | {lo:.4f} | "
            f"{classes if classes is not None else 'open'} | {aa} | {ab} |"
        )

    lines += [
        "",
        "Generator $a$ moves every point of the level, and generator",
        "$b$ moves all but one, through level 10. The group is fully",
        "active at every measured level. Full activity also holds for",
        "Hanoi3, so it does not separate the two groups.",
        "",
        "## The contracting test",
        "",
        "The FR package `IsContracting` returns true for the Grigorchuk",
        "group and for Hanoi3. It does not terminate on the sibling",
        "within 900 seconds. The test searches for a finite nucleus, and",
        "a slow or absent nucleus is consistent with a large or infinite",
        "section set. This is evidence against quick contractibility, not",
        "a proof of non-contraction.",
        "",
        "## The level-2 seed presentation",
        "",
        "The level-2 group is a two-generator group of order 648 with",
        "17 classes and abelianization $C_2$. GAP gives the seed",
        "relations",
        "",
    ]
    for r in RELS2:
        lines.append(f"* `${r}$`")
    lines += [
        "",
        "These seven relators present the level-2 group. They are the",
        "natural seed for an L-presentation of the infinite group.",
        "",
        "## Why the naive L-presentation collapses",
        "",
        "Both generators have the same sections $(a,b,b)$ at the first",
        "level. The naive section endomorphism is therefore",
        "",
        "$$\\sigma(a)=\\sigma(b)=a b^2.$$",
        "",
        "With the level-1 seed $a^3$, $b^2$, $(ba)^2$, the level-2",
        "truncation contains $(ab^2)^2$ and $(ab^2)^3$, hence",
        "$ab^2=1$. The level-1 relations then force $a=b$ and the",
        "quotient collapses to $C_2$.",
        "",
        "The collapse is a failure of the naive level-1 seed, not of the",
        "group. The section map is a cocycle, not a homomorphism. A",
        "correct L-presentation needs an endomorphism that carries the",
        "root permutation action, as the Hanoi3 construction does with",
        "its conjugates $b^c$ and $c^b$. The level-2 seed above is the",
        "input for that construction.",
        "",
        "## What remains",
        "",
        "* A cocycle endomorphism on the two generators, with the root",
        "  permutation action encoded.",
        "* A check that the $\\sigma$-iterates of the level-2 relators",
        "  generate the level-3 and level-4 kernels.",
        "* A finite presentation, or an obstruction. Neither is known.",
        "",
        "Finite presentability remains open. The probe removes the",
        "naive route and records the level-2 seed for the correct one.",
        "",
        "Tables: `finite_presentation_probe`,",
        "`finite_presentation_levels` and",
        "`finite_presentation_checks`.",
    ]
    (DATA / "FINITE_PRESENTATION_PROBE.md").write_text(
        "\n".join(lines) + "\n"
    )
    print("finite_presentation_probe:", len(probe), "items,",
          len(LEVELS), "levels,", len(CHECKS), "checks")


if __name__ == "__main__":
    main()
