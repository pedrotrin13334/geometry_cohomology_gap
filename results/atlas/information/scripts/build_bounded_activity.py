#!/usr/bin/env python3
"""Record the two obstructions to the bounded-activity growing-degree tower.

Route 1: finite germ extensions. The theorem of Belk-Matucci-Zaremsky
applies to a bounded automata group on a fixed d-ary tree. The local
group at a point is virtually cyclic, and the alphabet is fixed. A
growing local group gives an infinite germ group and an unbounded
alphabet, so the theorem does not apply.

Route 2: Houghton-type ambient group. H_3 is finitely presented and
contains the finitary symmetric group on its three rays. The finitary
subgroup has class-poor quotients S_(3m), but these are not normal
quotients of H_3. Every finite quotient of H_3 is solvable, while
S_(3m) is non-solvable for 3m >= 5.

The note also records the status of the other routes for comparison.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def main():
    routes = [
        (
            "finite_germ_extensions",
            "bounded automata group on a fixed d-ary tree",
            "growing local group forces an infinite germ group and an "
            "unbounded alphabet",
            "closed",
            "The theorem gives type F_infinity but only for fixed d and "
            "virtually cyclic germs.",
        ),
        (
            "activity_filtration",
            "polynomial activity growth on a fixed d-ary tree",
            "the alphabet remains fixed and local groups remain subgroups "
            "of S_d",
            "closed",
            "Unbounded activity is allowed, unbounded local degree is not.",
        ),
        (
            "houghton_ambient",
            "H_3 finitely presented, contains FSym on three rays",
            "the class-poor quotients S_(3m) are not normal, and every "
            "finite quotient of H_3 is solvable",
            "closed",
            "Normality of the finite quotients is the obstruction.",
        ),
        (
            "growing_degree_cloning",
            "variable clone count and sparse degrees",
            "outside the standard cloning-system axioms",
            "closed",
            "Recorded in GROWING_CLONING.md.",
        ),
        (
            "fixed_large_alternating",
            "V_d(A_d) with fixed d",
            "gives uniformly small alpha but not a single group with "
            "alpha_n -> 0",
            "partial",
            "The infimum over finitely presented groups is zero.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS bounded_activity_obstruction")
    con.execute(
        """
        CREATE TABLE bounded_activity_obstruction (
          route TEXT PRIMARY KEY,
          hypothesis TEXT,
          failure TEXT,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO bounded_activity_obstruction VALUES (?,?,?,?,?)", routes
    )

    con.execute("DROP TABLE IF EXISTS houghton_normal_quotients")
    con.execute(
        """
        CREATE TABLE houghton_normal_quotients (
          normal_subgroup TEXT PRIMARY KEY,
          quotient TEXT,
          solvable INTEGER,
          class_poor INTEGER
        )
        """
    )
    quotients = [
        ("H_3", "trivial", 1, 0),
        ("FSym(X_3)", "Z^2", 1, 0),
        ("FAlt(X_3)", "metabelian extension of Z^2 by C_2", 1, 0),
        ("non-normal FSym(X_3)", "S_(3m) is not a quotient of H_3", 0, 1),
    ]
    con.executemany(
        "INSERT INTO houghton_normal_quotients VALUES (?,?,?,?)", quotients
    )
    con.commit()
    con.close()

    lines = [
        "# Bounded-activity growing-degree tower",
        "",
        "The target was a single finitely presented group with a growing",
        "local degree, bounded activity, and level class exponent tending",
        "to zero. Two routes were tested. Both are closed.",
        "",
        "## Route 1: finite germ extensions",
        "",
        "Belk, Matucci and Zaremsky prove that for a bounded automata",
        "group `G <= Aut(T_d)`, the Rover-Nekrashevych group `V_(d,r)G`",
        "has type `F_infinity`. The theorem is for a fixed `d`-ary tree.",
        "The local group at a rational point is virtually cyclic.",
        "",
        "The growing-degree tower has local groups `S_(n+1)` along a path.",
        "The inverse limit of these local groups is infinite and is not",
        "virtually cyclic. The tree also has unbounded branching, so it is",
        "not `T_d` for a fixed `d`. The theorem does not apply.",
        "",
        "The activity filtration `G_i` allows polynomial activity growth,",
        "but it still acts on a fixed `d`-ary tree. The local group at a",
        "vertex is a subgroup of `S_d`, hence bounded. Unbounded activity",
        "is allowed. Unbounded local degree is not.",
        "",
        "## Route 2: Houghton-type ambient group",
        "",
        "Houghton's group `H_3` is finitely presented. It fits in",
        "",
        "    1 -> FSym(X_3) -> H_3 -> Z^2 -> 1,",
        "",
        "where `FSym(X_3)` is the finitary symmetric group on the three",
        "rays. The finitary subgroup has class-poor finite quotients",
        "`S_(3m)`, with",
        "",
        "    alpha_m = log p(3m) / log((3m)!),",
        "",
        "which tends to zero.",
        "",
        "The problem is normality. The normal subgroups of `FSym(X_3)` are",
        "trivial, `FAlt(X_3)`, and `FSym(X_3)`. A finite-index normal",
        "subgroup of `H_3` therefore meets `FSym(X_3)` in `FAlt(X_3)` or",
        "`FSym(X_3)`. In the first case the quotient is a metabelian",
        "extension of `Z^2` by `C_2`. In the second case the quotient is",
        "a quotient of `Z^2`. Every finite quotient of `H_3` is solvable.",
        "",
        "The groups `S_(3m)` are non-solvable for `3m >= 5`. They are",
        "quotients of the non-normal finitary subgroup, not of `H_3`.",
        "The Houghton group cannot see them as normal quotients.",
        "",
        "This is the normality obstruction. The class-poor finite groups",
        "that come from growing symmetric groups are not normal quotients",
        "of the finitely presented ambient group. The normal quotients",
        "are solvable and class-rich.",
        "",
        "## Route status",
        "",
        "| route | status | obstruction |",
        "|---|---|---|",
        "| finite germ extensions | closed | infinite germ group, unbounded alphabet |",
        "| activity filtration | closed | fixed alphabet, bounded local group |",
        "| Houghton ambient group | closed | class-poor quotients are not normal |",
        "| growing-degree cloning | closed | variable clone count, sparse degrees |",
        "| fixed large alternating | partial | small alpha, not a single group |",
        "",
        "The single-group problem `alpha_n -> 0` remains open. The",
        "growing-degree tower is still the only known construction that",
        "reaches it, and it is not finitely presented.",
        "",
        "The tables are `bounded_activity_obstruction` and",
        "`houghton_normal_quotients`.",
    ]
    (DATA / "BOUNDED_ACTIVITY.md").write_text("\n".join(lines) + "\n")
    print("bounded_activity_obstruction:", len(routes), "routes")
    print("houghton_normal_quotients:", len(quotients), "rows")


if __name__ == "__main__":
    main()
