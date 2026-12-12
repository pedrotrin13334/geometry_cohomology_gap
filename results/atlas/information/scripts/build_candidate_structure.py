#!/usr/bin/env python3
"""Record the literature check and the structure of the 99 candidates.

Literature:
* Finitely presented groups with few conjugacy classes are still open.
  The problem is FP17 in the 2026 Kapovich-Myasnikov-Shpilrain list.
* Makovsky's slides state that Osin's HNN and small cancellation method
  cannot give finitely presented groups. The finitely presented case is
  open, not impossible.
* No paper was found on stationary small cancellation combined with
  finite L-presentations for few conjugacy classes.

Structure of the candidates:
* After substituting t = w^-1, each candidate is a two-generator group
  with three nontrivial relators.
* Relator lengths are 16 to 41. The relators share long pieces. For
  candidate 128, a piece of length 5 sits in a relator of length 18, so
  the presentation fails C'(1/4) and C'(1/6).
* The deficiency is 2 - 3 = -1. The groups are not one-relator.
* All 99 have trivial abelianization and no proper subgroup of index at
  most 6.
* No quotient to A5, A6, A7, PSL(2,7), PSL(2,8), PSL(2,11), PSL(2,13),
  PSL(2,16), PSL(2,17), PSL(2,19) or PSL(3,3) for representative 128.
* Size, IsTrivial, Knuth-Bendix, KBMAG automatic structure and
  low-index subgroup search all time out or fail.

Conclusion: the candidates are not standard small cancellation groups,
not one-relator groups, and not accessible by the standard decision
tools. The literature suggests the finite presentation barrier for
few-conjugacy-class groups is fundamental for Osin's method. A new
idea is needed.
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
            "literature FP17",
            "open",
            "Finitely presented groups with few conjugacy classes are "
            "still open. The problem is FP17 in the 2026 "
            "Kapovich-Myasnikov-Shpilrain list.",
        ),
        (
            "literature Osin barrier",
            "warning",
            "Makovsky's slides state that Osin's HNN and small "
            "cancellation method cannot give finitely presented groups. "
            "The finitely presented case is open, not impossible.",
        ),
        (
            "literature stationary L-presentation",
            "no result found",
            "No paper was found on stationary small cancellation "
            "combined with finite L-presentations for few conjugacy "
            "classes.",
        ),
        (
            "candidate presentation",
            "two generators, three relators",
            "After t = w^-1, each candidate is a two-generator group "
            "with three nontrivial relators.",
        ),
        (
            "relator lengths",
            "16 to 41",
            "The relators are long but share long pieces. Candidate 128 "
            "has a shared piece of length 5 inside a relator of length "
            "18.",
        ),
        (
            "small cancellation",
            "fails",
            "The piece of length 5 in a relator of length 18 violates "
            "C'(1/4) and C'(1/6). The candidates are not standard small "
            "cancellation groups.",
        ),
        (
            "deficiency",
            "-1",
            "Two generators and three relators give deficiency -1. The "
            "groups are not one-relator.",
        ),
        (
            "decision tools",
            "fail",
            "Size, IsTrivial, Knuth-Bendix, KBMAG automatic structure "
            "and low-index subgroup search all time out or fail on "
            "representative 128.",
        ),
        (
            "necessary conditions",
            "not sufficient",
            "Perfect, no low-index subgroups and no small finite "
            "quotients are necessary for a two-class group. They are not "
            "evidence for few classes. Thompson T and the Higman group "
            "share the profile and have exponential class growth.",
        ),
        (
            "stage-2 limitation",
            "one iteration",
            "The conjugacy mechanism has run only one step. The shift is "
            "an automorphism, so it preserves the class structure. The "
            "stage-2 groups are not expected to be two-class.",
        ),
        (
            "epistemic status",
            "no evidence for few classes",
            "The only reason to hope was the design intent. The stage-2 "
            "truncations do not realize it. The burden is on T2, and T2 "
            "is unproven.",
        ),
        (
            "conclusion",
            "new idea needed",
            "The candidates are not small cancellation or one-relator "
            "groups. The literature suggests the finite presentation "
            "barrier for few-class groups is fundamental for Osin's "
            "method.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS candidate_structure")
    con.execute(
        """
        CREATE TABLE candidate_structure (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO candidate_structure VALUES (?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# Literature check and structure of the 99 candidates",
        "",
        "## Literature",
        "",
        "* Finitely presented groups with few conjugacy classes are still",
        "  open. The problem is FP17 in the 2026",
        "  Kapovich-Myasnikov-Shpilrain list.",
        "* Makovsky's slides state that Osin's HNN and small cancellation",
        "  method cannot give finitely presented groups. The finitely",
        "  presented case is open, not impossible.",
        "* No paper was found on stationary small cancellation combined",
        "  with finite L-presentations for few conjugacy classes.",
        "",
        "## Structure of the candidates",
        "",
        "After substituting `t = w^-1`, each candidate is a",
        "two-generator group with three nontrivial relators. Relator",
        "lengths are 16 to 41. The relators share long pieces. For",
        "candidate 128, a piece of length 5 sits in a relator of length",
        "18, so the presentation fails `C'(1/4)` and `C'(1/6)`.",
        "",
        "The deficiency is `2 - 3 = -1`, so the groups are not",
        "one-relator. All 99 have trivial abelianization and no proper",
        "subgroup of index at most 6. Representative 128 has no quotient",
        "to `A5`, `A6`, `A7`, `PSL(2,7)`, `PSL(2,8)`, `PSL(2,11)`,",
        "`PSL(2,13)`, `PSL(2,16)`, `PSL(2,17)`, `PSL(2,19)` or",
        "`PSL(3,3)`.",
        "",
        "`Size`, `IsTrivial`, Knuth-Bendix, KBMAG automatic structure",
        "and low-index subgroup search all time out or fail.",
        "",
        "## Necessary is not sufficient",
        "",
        "Perfect, no low-index subgroups and no small finite quotients",
        "are necessary for a two-class group. They are not evidence for",
        "few classes. Thompson T and the Higman group share the profile",
        "and have exponential class growth.",
        "",
        "The conjugacy mechanism has run only one step at stage 2. The",
        "shift is an automorphism, so it preserves the class structure.",
        "The stage-2 groups are not expected to be two-class. The only",
        "reason to hope was the design intent, and the truncations do",
        "not realize it. The burden is on T2, and T2 is unproven.",
        "",
        "## Conclusion",
        "",
        "The candidates are not standard small cancellation groups, not",
        "one-relator groups, and not accessible by the standard decision",
        "tools. The literature suggests the finite presentation barrier",
        "for few-conjugacy-class groups is fundamental for Osin's",
        "method. A new idea is needed.",
        "",
        "The table is `candidate_structure`.",
    ]
    (DATA / "CANDIDATE_STRUCTURE.md").write_text("\n".join(lines) + "\n")
    print("candidate_structure:", len(rows), "rows")


if __name__ == "__main__":
    main()
