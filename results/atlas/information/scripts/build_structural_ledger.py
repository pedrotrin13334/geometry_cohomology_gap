#!/usr/bin/env python3
"""Build the branch-group structural ledger."""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

ROWS = [
    ("grigorchuk",
     "yes, regular branch over K = <(ab)^2>^G of index 16",
     "yes", "yes", "yes", "intermediate",
     "transitive on levels 1 to 6",
     "Grigorchuk 1984; Bartholdi-Grigorchuk-Sunic, Branch groups"),
    ("basilica",
     "no", "yes, weakly regular branch over B'", "no", "no",
     "exponential", "transitive on levels 1 to 4",
     "Bartholdi-Grigorchuk"),
    ("hanoi3",
     "yes, regular branch", "yes", "no, maps onto D_infinity",
     "not recorded", "exponential", "transitive on levels 1 to 3",
     "Bartholdi-Grigorchuk"),
    ("gs3",
     "yes, regular branch over G'", "yes", "yes", "yes, torsion 3-group",
     "not recorded", "transitive on levels 1 to 3",
     "Bartholdi-Grigorchuk; Gupta-Sidki 1983"),
    ("fg",
     "yes, regular branch over [G,G]", "yes", "yes", "no",
     "intermediate", "transitive on levels 1 to 3",
     "Fabrykowski-Gupta 1985; Bartholdi-de la Harpe"),
    ("fiber_tower_5gen",
     "finite level-3 quotient, infinite branch status open",
     "not applicable to the finite quotient",
     "not applicable to the finite quotient", "not recorded",
     "exponential at the infinite level (ball 300k at radius 8)",
     "4 orbits of size 100 on the 400-point action",
     "campaign data, GROWTH_BRIDGE.md"),
]


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS structural_ledger")
    con.execute(
        """
        CREATE TABLE structural_ledger (
          family TEXT PRIMARY KEY,
          branch TEXT,
          weakly_branch TEXT,
          just_infinite TEXT,
          torsion TEXT,
          growth TEXT,
          finite_level_check TEXT,
          source TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO structural_ledger VALUES (?,?,?,?,?,?,?,?)", ROWS
    )
    con.commit()
    con.close()

    lines = [
        "# Branch-group structural ledger",
        "",
        "The infinite structural properties are collected from the",
        "literature. The finite-level checks are computations in this atlas.",
        "They are evidence for the level action, not proofs of the infinite",
        "branch or just-infinite properties.",
        "",
        "| family | branch | weakly branch | just infinite | torsion | growth | finite-level check |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in ROWS:
        lines.append(
            f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} |"
        )
    lines += [
        "",
        "The Grigorchuk, Gupta-Sidki and Fabrykowski-Gupta groups are branch",
        "and just infinite. The Basilica group is weakly branch but not",
        "branch and not just infinite. The ternary Hanoi group is regular",
        "branch but not just infinite.",
        "",
        "The fiber tower entry is a scope statement. The atlas computes the",
        "finite level-3 quotient of order 103,680,000 acting on 400 points.",
        "That quotient is not an infinite branch group, and its infinite",
        "branch and just-infinite properties are not verified here. The",
        "statement is recorded so the scope is explicit.",
        "",
        "Sources: Grigorchuk, Degrees of growth of finitely generated groups",
        "(1984). Bartholdi, Grigorchuk and Sunic, Branch groups, Handbook of",
        "Algebra 3 (2003). Bartholdi and Grigorchuk, On the spectrum of Hecke",
        "type operators (2000). Fabrykowski and Gupta, On groups with",
        "subexponential growth (1985). Gupta and Sidki, On the Burnside",
        "problem for finitely generated groups (1983).",
    ]
    (DATA / "STRUCTURAL_LEDGER.md").write_text("\n".join(lines) + "\n")
    print("structural_ledger:", len(ROWS), "rows")


if __name__ == "__main__":
    main()
