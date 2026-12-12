#!/usr/bin/env python3
"""Record the fixed-target Osin ansatz.

The first multi-shift design collapsed at stage 2. The next variant uses
a fixed target x and a single internal stable letter t:

    r1 = t^-1 a t x^-1,
    r2 = t w(x,a),

with a shift psi that fixes x. The stage-k relations conjugate the
psi-images of a to x. If the orbits cover the limit, every element is
conjugate to x.

GAP tested small images of a and t. The observed behaviour:

* most variants collapse to the trivial group at stage 2,
* a few are finite of order 2,
* one variant stays infinite but keeps abelianization Z:
  psi(x)=x, psi(a)=a x a^-1, psi(t)=t, w=[x,a].

No perfect infinite stage was found in the tested space.

The fixed-target idea is closer to Osin's construction than the
a-to-b seed relation, but the short seed words and the fixed stable
letter still over-constrain the group. The next design needs longer
small cancellation words and a nontrivial action on the stable letters.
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
            "F = <x,a,t>, r1 = t^-1 a t x^-1, r2 = t w(x,a), shift "
            "psi fixes x. Stage k is the quotient by the psi^j images of "
            "r1 and r2.",
        ),
        (
            "target",
            "fixed x",
            "All conjugacy relations point to the same target x, as in "
            "Osin's construction. This avoids the a-to-b-to-c chain "
            "collapse.",
        ),
        (
            "tested images",
            "small",
            "Five images of a and five images of t, with two short words "
            "w. The images include a*x, x*a, a*x*a^-1, a^2, a*x*a, and "
            "t, t*a, a*t, t*x, x*t.",
        ),
        (
            "observed collapse",
            "most cases",
            "Most stage-2 groups are trivial. A few are finite of order "
            "2.",
        ),
        (
            "infinite case",
            "one",
            "psi(x)=x, psi(a)=a x a^-1, psi(t)=t, w=[x,a]. Stage 2 is "
            "infinite with abelianization Z and five low-index subgroups.",
        ),
        (
            "perfect infinite stage",
            "not found",
            "No tested combination gives trivial abelianization and an "
            "infinite group.",
        ),
        (
            "longer-word search",
            "720 stage-2 groups",
            "Ten images of a, twelve images of t, and six random words "
            "of lengths 8, 10 and 12. Split across eight shards.",
        ),
        (
            "longer-word filter",
            "468 candidates",
            "The necessary filter was trivial abelianization and no "
            "proper subgroup of index at most 5.",
        ),
        (
            "longer-word evaluation",
            "369 trivial, 99 unresolved",
            "369 candidates have Size=1. The other 99 did not finish a "
            "Size computation within 30 seconds.",
        ),
        (
            "representative 128",
            "unresolved",
            "The parameters are a->a*x, t->t*a*t^-1, w=a*x^2*a^4*x*a^2. "
            "KBMAG failed to build an automatic structure, IsTrivial did "
            "not finish in 60 seconds, there is no A5 quotient, and "
            "Knuth-Bendix with 5000 equations failed. The group is not "
            "yet known to be trivial or infinite.",
        ),
        (
            "stable letter elimination",
            "99 two-generator groups",
            "Substituting t=w^-1 gives a two-generator presentation for "
            "each unresolved candidate. All 99 have trivial "
            "abelianization, no proper subgroup of index at most 6, and "
            "a Size computation that times out.",
        ),
        (
            "finite quotient tests",
            "none found",
            "Representative 128 has no quotient to A5, A6, A7, "
            "PSL(2,7), PSL(2,8), PSL(2,11), PSL(2,13), PSL(2,16), "
            "PSL(2,17), PSL(2,19) or PSL(3,3). The A8 search timed out.",
        ),
        (
            "automatic structure",
            "fails",
            "KBMAG reports maximum number of word-differences exceeded "
            "for representative 128, with and without the diff1 option.",
        ),
        (
            "long Size and IsTrivial",
            "timed out",
            "The 600-second Size and IsTrivial run on the reduced "
            "representative times out. The coset table calculation "
            "repeatedly increases its limit and returns no verdict.",
        ),
        (
            "lesson",
            "negative",
            "The fixed target is the right shape, but short seed words "
            "and a fixed stable letter still over-constrain the group. "
            "The next design needs longer words and a nontrivial action "
            "on the stable letters.",
        ),
        (
            "status",
            "fixed-target ansatz rejected in the tested space",
            "The multi-shift and fixed-target variants both need a more "
            "delicate small cancellation design.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS hnn_fixed_target")
    con.execute(
        """
        CREATE TABLE hnn_fixed_target (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO hnn_fixed_target VALUES (?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# Fixed-target Osin ansatz",
        "",
        "The first multi-shift design collapsed at stage 2. The next",
        "variant uses a fixed target `x` and a single internal stable",
        "letter `t`.",
        "",
        "    r1 = t^-1 a t x^-1,",
        "    r2 = t w(x,a),",
        "    psi fixes x.",
        "",
        "Stage `k` is the quotient by the `psi^j` images of `r1` and",
        "`r2`. All conjugacy relations point to the same target `x`, as",
        "in Osin's construction. This avoids the `a`-to-`b`-to-`c` chain",
        "collapse.",
        "",
        "## Observed behaviour",
        "",
        "GAP tested five images of `a` and five images of `t`, with two",
        "short words `w`.",
        "",
        "* Most stage-2 groups are trivial.",
        "* A few are finite of order 2.",
        "* One case stays infinite:",
        "  `psi(x)=x`, `psi(a)=a x a^-1`, `psi(t)=t`, `w=[x,a]`.",
        "  Its abelianization is `Z` and it has five low-index",
        "  subgroups.",
        "* No tested combination gives trivial abelianization and an",
        "  infinite group.",
        "",
        "## Longer-word search",
        "",
        "A second search used ten images of `a`, twelve images of `t`,",
        "and six random words of lengths 8, 10 and 12, for 720 stage-2",
        "groups split across eight shards.",
        "",
        "The necessary filter left 468 candidates. Of these, 369 have",
        "`Size=1`. The other 99 did not finish a `Size` computation",
        "within 30 seconds.",
        "",
        "Representative 128 has `a->a*x`, `t->t*a*t^-1` and",
        "`w=a*x^2*a^4*x*a^2`. KBMAG failed to build an automatic",
        "structure, `IsTrivial` did not finish in 60 seconds, there is",
        "no `A5` quotient, and Knuth-Bendix with 5000 equations failed.",
        "The group is not yet known to be trivial or infinite.",
        "",
        "## Decision procedure",
        "",
        "Substituting `t=w^-1` gives a two-generator presentation for",
        "each unresolved candidate. All 99 reduced groups have trivial",
        "abelianization, no proper subgroup of index at most 6, and a",
        "`Size` computation that times out.",
        "",
        "Representative 128 has no quotient to `A5`, `A6`, `A7`,",
        "`PSL(2,7)`, `PSL(2,8)`, `PSL(2,11)`, `PSL(2,13)`, `PSL(2,16)`,",
        "`PSL(2,17)`, `PSL(2,19)` or `PSL(3,3)`. The `A8` search timed",
        "out. KBMAG's automatic structure fails with the maximum number",
        "of word-differences exceeded, with and without the `diff1`",
        "option. The 600-second `Size` and `IsTrivial` run on the",
        "reduced representative times out. The coset table calculation",
        "repeatedly increases its limit and returns no verdict.",
        "",
        "The group is not yet known to be trivial or infinite. The",
        "evidence is consistent with an infinite simple group, but it is",
        "not a proof.",
        "",
        "## Lesson",
        "",
        "The fixed target is the right shape, but short seed words and a",
        "fixed stable letter still over-constrain the group. The next",
        "design needs longer small cancellation words and a nontrivial",
        "action on the stable letters.",
        "",
        "The table is `hnn_fixed_target`.",
    ]
    (DATA / "HNN_FIXED_TARGET.md").write_text("\n".join(lines) + "\n")
    print("hnn_fixed_target:", len(rows), "rows")


if __name__ == "__main__":
    main()
