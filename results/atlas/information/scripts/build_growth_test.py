#!/usr/bin/env python3
"""Record the growth test for the simple alternating tower.

The subexponential conjugacy growth question is entangled with the
word growth. Gamma_A is an ascending HNN extension of a locally finite
group. Such groups can have intermediate growth. If Gamma_A has
intermediate growth, it is not a Guba-Sapir counterexample even if its
conjugacy growth is subexponential.

The finite quotient class exponent alpha(G_n) -> 0 gives a
subexponential lower bound for the number of conjugacy classes at
level n, but it does not bound the conjugacy classes of the infinite
group. The missing piece is an orbit-counting lemma for the action of
the shift psi on the conjugacy classes of G_infinity^A.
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
            "Gamma_A word growth",
            "open",
            "Ascending HNN extension of a locally finite group. "
            "Intermediate growth is possible. A free subsemigroup "
            "argument is missing.",
        ),
        (
            "Gamma_A conjugacy growth",
            "open",
            "The finite quotient class exponent does not bound the "
            "infinite group. The missing piece is an orbit-counting "
            "lemma for psi on the conjugacy classes of G_infinity^A.",
        ),
        (
            "Guba-Sapir hypothesis",
            "not yet known",
            "Requires exponential word growth. If Gamma_A has "
            "intermediate growth, it is not a counterexample even with "
            "subexponential conjugacy growth.",
        ),
        (
            "finite quotients G_n^A",
            "subexponential class exponent",
            "alpha(G_n^A) -> 0. This is a lower bound mechanism, not an "
            "upper bound for the ambient conjugacy growth.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS growth_test")
    con.execute(
        """
        CREATE TABLE growth_test (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO growth_test VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Growth test for the simple alternating tower",
        "",
        "The simple alternating tower has no finite shift-invariant",
        "quotient, so the known lamplighter obstruction is gone. The next",
        "test is conjugacy growth. It cannot be separated from the word",
        "growth.",
        "",
        "## The word growth",
        "",
        "`Gamma_A = G_infinity^A rtimes_psi Z` is an ascending HNN",
        "extension of a locally finite group. The base is a union of",
        "finite simple groups `G_n^A = A_(n+4) wr G_(n-1)^A`, and the",
        "stable letter acts by the embedding `psi`.",
        "",
        "Ascending HNN extensions of locally finite groups can have",
        "intermediate growth. If `Gamma_A` has intermediate growth, then",
        "its conjugacy growth is subexponential automatically, but it is",
        "not a Guba-Sapir counterexample, because the conjecture requires",
        "exponential word growth.",
        "",
        "The word growth is open. A free subsemigroup would prove",
        "exponential growth. A growth estimate showing intermediate",
        "growth would close the candidate.",
        "",
        "## The conjugacy growth",
        "",
        "Every element of `Gamma_A` can be written as `g z^k` with `g` in",
        "`G_infinity^A`. The `z^k` component is invariant under",
        "conjugation. The `G_infinity^A` component is acted upon by",
        "conjugation and by the shift `psi`.",
        "",
        "The conjugacy classes are the orbits of the action",
        "",
        "    g -> h psi^m(g) h^-1,   h in G_infinity^A, m in Z.",
        "",
        "The finite quotient class exponent gives",
        "",
        "    k(G_n^A) = |G_n^A|^(alpha_n),   alpha_n -> 0.",
        "",
        "This is a lower bound mechanism. It does not bound the number of",
        "orbits of `psi` on the union of the conjugacy classes. The",
        "missing piece is an orbit-counting lemma: the number of",
        "`psi`-orbits on the conjugacy classes of `G_n^A` that can be",
        "reached by words of length at most `R` is subexponential in",
        "`R`.",
        "",
        "## Status",
        "",
        "The simple alternating tower remains the only candidate, but the",
        "subexponential conjugacy growth is not established. The next",
        "steps are:",
        "",
        "1. Determine the word growth of `Gamma_A`.",
        "2. Prove the orbit-counting lemma for `psi` on the conjugacy",
        "classes of `G_infinity^A`.",
        "",
        "The table is `growth_test`.",
    ]
    (DATA / "GROWTH_TEST.md").write_text("\n".join(lines) + "\n")
    print("growth_test:", len(rows), "rows")


if __name__ == "__main__":
    main()
