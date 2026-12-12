#!/usr/bin/env python3
"""Record the first computational test of the stationary Osin ansatz.

The ansatz is a three-generator L-presentation:

    F = < a, b, t >,
    r1 = t^-1 a t b^-1,
    r2 = t w(a,b),
    shift psi with psi(t) = t,

and stage k is the quotient by the psi^j images of r1 and r2 for
j = 0..k-1. The semidirect product with psi is finitely presented.

GAP was used to test small words w and small injective endomorphisms.
The observed behaviour is:

* Stage 1 is infinite with abelianization Z and several low-index
  subgroups.
* Most stage-2 groups collapse to the trivial group.
* Some stage-2 groups are finite of order 2.
* Some stage-2 groups stay infinite but keep abelianization Z.
* No tested case gives a perfect infinite stage.

So the naive stationary ansatz does not reproduce Osin's collapse. A
single shift with a seed conjugacy relation either collapses the group,
makes it finite, or leaves an abelian quotient. The stationary Osin
limit needs a more sophisticated small cancellation design.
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
            "ansatz",
            "definition",
            "F = <a,b,t>, r1 = t^-1 a t b^-1, r2 = t w(a,b), shift psi "
            "with psi(t)=t. Stage k is the quotient by psi^j(r1), "
            "psi^j(r2), j=0..k-1.",
        ),
        (
            "stage 1",
            "observed",
            "Infinite with abelianization Z and several low-index "
            "subgroups, for every tested seed word w.",
        ),
        (
            "stage 2 collapse",
            "observed",
            "For psi = [a*b, a, t] and every tested w, stage 2 is the "
            "trivial group.",
        ),
        (
            "stage 2 finite",
            "observed",
            "Several psi and w combinations give a stage-2 group of "
            "order 2.",
        ),
        (
            "stage 2 infinite abelian",
            "observed",
            "psi = [a*b, b*a, t] with w = [a,b] keeps abelianization Z "
            "at stages 1 to 7. The group is infinite but not perfect.",
        ),
        (
            "perfect infinite stage",
            "not found",
            "No tested combination gives a perfect infinite stage. The "
            "two-class target is a simple group, so a perfect "
            "abelianization is necessary.",
        ),
        (
            "sharded search",
            "396 stage-2 groups",
            "Eight shards, four base endomorphisms, eleven images of t, "
            "word lengths 4, 6 and 8, three random trials each.",
        ),
        (
            "necessary filter",
            "167 candidates",
            "The filter was abelianization trivial and no proper "
            "subgroup of index at most 5.",
        ),
        (
            "triviality check",
            "all 167 trivial",
            "Every candidate has Size=1. No infinite perfect stage was "
            "found in the tested space.",
        ),
        (
            "lesson",
            "negative",
            "A single shift with a seed conjugacy relation either "
            "collapses the group, makes it finite, or leaves an abelian "
            "quotient. The naive stationary ansatz does not reproduce "
            "Osin's collapse.",
        ),
        (
            "next design",
            "open",
            "More sophisticated small cancellation: longer seed words, "
            "more seed generators, a non-trivial action on the stable "
            "letter, or a non-stationary approximation with several "
            "shifts.",
        ),
        (
            "status",
            "first ansatz tested and rejected",
            "The stationary Osin limit remains open.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS hnn_ansatz")
    con.execute(
        """
        CREATE TABLE hnn_ansatz (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO hnn_ansatz VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# First computational test of the stationary Osin ansatz",
        "",
        "The ansatz is a three-generator L-presentation.",
        "",
        "    F = < a, b, t >,",
        "    r1 = t^-1 a t b^-1,",
        "    r2 = t w(a,b),",
        "    shift psi with psi(t) = t.",
        "",
        "Stage `k` is the quotient by the `psi^j` images of `r1` and `r2`",
        "for `j = 0,...,k-1`. The semidirect product with `psi` is",
        "finitely presented.",
        "",
        "## Observed behaviour",
        "",
        "* Stage 1 is infinite with abelianization `Z` and several",
        "  low-index subgroups, for every tested seed word `w`.",
        "* For `psi = [a*b, a, t]` and every tested `w`, stage 2 is the",
        "  trivial group.",
        "* Several other `psi` and `w` combinations give a stage-2 group",
        "  of order 2.",
        "* `psi = [a*b, b*a, t]` with `w = [a,b]` keeps abelianization",
        "  `Z` at stages 1 to 7. The group is infinite but not perfect.",
        "* No tested combination gives a perfect infinite stage.",
        "",
        "## Sharded search",
        "",
        "The full search covers 396 stage-2 groups: four base",
        "endomorphisms, eleven images of `t`, word lengths 4, 6 and 8,",
        "and three random trials each. It was split across eight cores.",
        "",
        "The necessary filter, trivial abelianization and no proper",
        "subgroup of index at most 5, left 167 candidates. Every one of",
        "them has `Size=1`. No infinite perfect stage was found in the",
        "tested space.",
        "",
        "## Lesson",
        "",
        "A single shift with a seed conjugacy relation either collapses",
        "the group, makes it finite, or leaves an abelian quotient. The",
        "naive stationary ansatz does not reproduce Osin's collapse.",
        "",
        "The stationary Osin limit needs a more sophisticated small",
        "cancellation design: longer seed words, more seed generators, a",
        "non-trivial action on the stable letter, or a non-stationary",
        "approximation with several shifts.",
        "",
        "The table is `hnn_ansatz`.",
    ]
    (DATA / "HNN_ANSATZ.md").write_text("\n".join(lines) + "\n")
    print("hnn_ansatz:", len(rows), "rows")


if __name__ == "__main__":
    main()
