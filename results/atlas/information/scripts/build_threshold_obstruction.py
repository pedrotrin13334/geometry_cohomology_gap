#!/usr/bin/env python3
"""Record the obstruction to the L(n) threshold estimate.

The conditional orbit-counting theorem assumed L(n) <= e^(c sqrt n),
where L(n) is the maximum word length of a conjugacy-class
representative in G_n = A_(n+4) wr G_(n-1).

That estimate is false. A conjugacy class can have a nontrivial local
element on every one of the D_(n-1) blocks. Any representative must
keep the same support, so its word length is at least D_(n-1), which is
superexponential in n.

The orbit-counting lemma needs a support-size reformulation. The
relevant quantity is the support size of classes reachable by words of
length at most R, not the maximum over all classes.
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
            "L(n) lower bound",
            "theorem",
            "L(n) >= D_(n-1). A class with a nontrivial local element on "
            "every block needs support on every block.",
        ),
        (
            "threshold conjecture",
            "false",
            "L(n) <= e^(c sqrt n) is false because D_(n-1) = (n+3)!/4! "
            "is superexponential.",
        ),
        (
            "support-size reformulation",
            "open",
            "The relevant quantity is the support size s of classes "
            "reachable by words of length at most R.",
        ),
        (
            "support count",
            "open",
            "The number of classes with support s is at most "
            "k(A_(n+4))^s times the number of support choices. This is "
            "not controlled without further merging.",
        ),
        (
            "orbit-counting lemma",
            "open",
            "Still open after the failure of the L(n) threshold.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS threshold_obstruction")
    con.execute(
        """
        CREATE TABLE threshold_obstruction (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO threshold_obstruction VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Obstruction to the L(n) threshold estimate",
        "",
        "The conditional orbit-counting theorem assumed",
        "",
        "    L(n) <= e^(c sqrt n),",
        "",
        "where `L(n)` is the maximum word length of a conjugacy-class",
        "representative in `G_n = A_(n+4) wr G_(n-1)`.",
        "",
        "## The counterexample",
        "",
        "A conjugacy class of `G_n` can have a nontrivial local element on",
        "every one of the `D_(n-1)` blocks. Conjugation permutes the",
        "blocks and conjugates the local values, but it does not remove",
        "the support. Any representative must have a nontrivial local",
        "element on every block.",
        "",
        "The word length is at least the number of blocks, because each",
        "block's local element needs its own generator. Therefore",
        "",
        "    L(n) >= D_(n-1) = (n+3)!/4!,",
        "",
        "which is superexponential in `n`.",
        "",
        "So the threshold conjecture is false. The conditional theorem",
        "is vacuous.",
        "",
        "## The support-size reformulation",
        "",
        "The orbit-counting lemma does not need the maximum over all",
        "classes. It needs the support size `s` of classes reachable by",
        "words of length at most `R`.",
        "",
        "The number of classes with support `s` is at most",
        "",
        "    k(A_(n+4))^s",
        "",
        "times the number of support choices. The word length is at least",
        "`s`, so the sum over `s <= R` is not controlled by the local",
        "class bound alone. Further merging by the shift and the top",
        "action is needed.",
        "",
        "## Status",
        "",
        "The threshold route is closed. The orbit-counting lemma remains",
        "open, now in support-size form.",
        "",
        "The table is `threshold_obstruction`.",
    ]
    (DATA / "THRESHOLD_OBSTRUCTION.md").write_text("\n".join(lines) + "\n")
    print("threshold_obstruction:", len(rows), "rows")


if __name__ == "__main__":
    main()
