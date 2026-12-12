#!/usr/bin/env python3
"""The branch-group barrier for the hybrid tower.

The hybrid tower is an iterated wreath product of finite PSL(2,q)
groups acting on the projective points. The action is spherically
transitive, and the rigid stabilizer of each level has finite index.
So the tower is a branch group.

Every known infinite branch group is infinitely presented. The
Grigorchuk group, the Hanoi towers group, the Gupta-Sidki groups, the
Aleshin group, and the Basilica group all have finite L-presentations
rather than finite presentations.

Kourovka Problem 15.13 asks whether an infinite finitely presented
branch group exists. It is open. A finitely presented hybrid tower
would answer it. So the finite-presentation step of the tower
construction is not a technical gap. It is an open problem of the same
difficulty as 15.13.

The finitely presented self-similar groups that are known, such as the
lamplighter, the S-arithmetic groups, and the metabelian groups of
Kochloukova-Sidki, are not branch. They have infinite local groups or
non-branch actions. The branch regime with finite local groups remains
infinitely presented.

The script writes the table `branch_barrier` and the report
`data/BRANCH_BARRIER.md`.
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
            "hybrid tower",
            "branch group",
            "The hybrid tower is an iterated wreath product of finite "
            "PSL(2,q) groups acting on the projective points. The action "
            "is spherically transitive and the rigid stabilizer of each "
            "level has finite index, so the tower is a branch group.",
        ),
        (
            "known branch groups",
            "infinitely presented",
            "The Grigorchuk group, the Hanoi towers group, the "
            "Gupta-Sidki groups, the Aleshin group, and the Basilica "
            "group are branch and not finitely presented. They have "
            "finite L-presentations, not finite presentations.",
        ),
        (
            "Kourovka 15.13",
            "open",
            "It is open whether an infinite finitely presented branch "
            "group exists. The question is posed by Bartholdi, "
            "Grigorchuk, and Sunic.",
        ),
        (
            "finite local groups",
            "known examples",
            "All known infinite branch groups with finite local groups "
            "are infinitely presented. The finitely presented "
            "self-similar groups with finite-state actions, such as the "
            "lamplighter, the S-arithmetic groups, and the metabelian "
            "groups of Kochloukova-Sidki, are not branch.",
        ),
        (
            "presentation barrier",
            "major open problem",
            "A finitely presented hybrid tower would be the first known "
            "infinite finitely presented branch group. That is a major "
            "open problem, independent of Guba-Sapir.",
        ),
        (
            "consequence",
            "blocked at finite presentation",
            "The tower cannot be assumed finitely presented. The "
            "finite-presentation step is not a technical gap. It is an "
            "open problem of the same difficulty as Kourovka 15.13.",
        ),
        (
            "status",
            "no-go unless 15.13 is solved",
            "The hybrid tower is blocked at finite presentability. A "
            "successful construction must avoid the branch-group regime, "
            "for example by using infinite local groups or a non-branch "
            "action.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS branch_barrier")
    con.execute(
        """
        CREATE TABLE branch_barrier (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO branch_barrier VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# The branch-group barrier",
        "",
        "The hybrid tower is an iterated wreath product of finite",
        "`PSL(2,q)` groups acting on the projective points. The action is",
        "spherically transitive, and the rigid stabilizer of each level",
        "has finite index. So the tower is a branch group.",
        "",
        "Every known infinite branch group is infinitely presented. The",
        "Grigorchuk group, the Hanoi towers group, the Gupta-Sidki",
        "groups, the Aleshin group, and the Basilica group all have",
        "finite L-presentations rather than finite presentations.",
        "",
        "Kourovka Problem 15.13 asks whether an infinite finitely",
        "presented branch group exists. It is open. A finitely presented",
        "hybrid tower would answer it. So the finite-presentation step of",
        "the tower construction is not a technical gap. It is an open",
        "problem of the same difficulty as 15.13.",
        "",
        "The finitely presented self-similar groups that are known, such",
        "as the lamplighter, the S-arithmetic groups, and the metabelian",
        "groups of Kochloukova-Sidki, are not branch. They have infinite",
        "local groups or non-branch actions. The branch regime with",
        "finite local groups remains infinitely presented.",
        "",
        "Status: the hybrid tower is blocked at finite presentability. A",
        "successful construction must avoid the branch-group regime, for",
        "example by using infinite local groups or a non-branch action.",
        "",
        "The table is `branch_barrier`.",
    ]
    (DATA / "BRANCH_BARRIER.md").write_text("\n".join(lines) + "\n")
    print("branch_barrier:", len(rows), "rows")


if __name__ == "__main__":
    main()
