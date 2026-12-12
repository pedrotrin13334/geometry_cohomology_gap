#!/usr/bin/env python3
"""Record the decoupling strategy for the simple alternating tower.

The word growth and conjugacy growth were entangled because the easy
word-growth proofs used a quotient, and a quotient with exponential
conjugacy growth forces the ambient group to have exponential
conjugacy growth.

The decoupling is to prove exponential word growth with a free
subsemigroup inside Gamma_A. A free subsemigroup is a subgroup
phenomenon. It does not force the ambient group to have exponential
conjugacy growth. The group and its finite L-presentation stay the
same.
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
            "quotient route",
            "rejected",
            "A quotient with exponential word growth also has exponential "
            "conjugacy growth. Monotonicity then forces the ambient group "
            "to have exponential conjugacy growth. This killed the "
            "Houghton-like group and the cyclic symmetric attachment.",
        ),
        (
            "subgroup route",
            "candidate",
            "A free subsemigroup inside Gamma_A gives exponential word "
            "growth. A subgroup does not force exponential conjugacy "
            "growth. The group and its finite presentation stay the same.",
        ),
        (
            "finite presentability",
            "maintained",
            "Gamma_A = G_infinity^A rtimes_psi Z is finitely presented by "
            "the finite L-presentation of the alternating tower.",
        ),
        (
            "free subsemigroup proof",
            "open",
            "Find two elements of Gamma_A, for example conjugates of a "
            "local 3-cycle by different powers of the shift, that "
            "generate a free subsemigroup.",
        ),
        (
            "orbit-counting lemma",
            "open",
            "Bound the number of psi-orbits on the conjugacy classes of "
            "G_n^A reachable by words of length at most R by a "
            "subexponential function of R.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS decoupling")
    con.execute(
        """
        CREATE TABLE decoupling (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO decoupling VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# Decoupling word growth from conjugacy growth",
        "",
        "The word growth and conjugacy growth of the simple alternating",
        "tower were entangled for a proof-theoretic reason. The easy",
        "word-growth proofs used a quotient, and a quotient with",
        "exponential conjugacy growth forces the ambient group to have",
        "exponential conjugacy growth. That is what killed the",
        "Houghton-like group and the cyclic symmetric attachment.",
        "",
        "The decoupling is to prove exponential word growth with a free",
        "subsemigroup inside `Gamma_A`. A free subsemigroup is a subgroup",
        "phenomenon. It does not force the ambient group to have",
        "exponential conjugacy growth.",
        "",
        "## The group stays the same",
        "",
        "`Gamma_A = G_infinity^A rtimes_psi Z` with",
        "",
        "    G_1 = A_5,   G_n = A_(n+4) wr G_(n-1).",
        "",
        "Finite presentability is maintained by the finite",
        "L-presentation of the alternating tower. The local groups are",
        "simple non-abelian, so there is no finite shift-invariant",
        "quotient.",
        "",
        "## The subgroup route",
        "",
        "Find two elements of `Gamma_A` that generate a free subsemigroup.",
        "Natural candidates are conjugates of a local 3-cycle by different",
        "powers of the shift:",
        "",
        "    u = z x z^-1,   v = z^2 x z^-2,",
        "",
        "with `x` a nontrivial element of `A_5`. The normal form in the",
        "ascending HNN extension and the simplicity of the local groups",
        "are the tools for a ping-pong or normal-form proof.",
        "",
        "A free subsemigroup gives",
        "",
        "    word growth of Gamma_A is exponential.",
        "",
        "It does not give any information about conjugacy growth, which",
        "is exactly the decoupling we want.",
        "",
        "## The conjugacy side",
        "",
        "The conjugacy classes of `Gamma_A` are the orbits of",
        "",
        "    g -> h psi^m(g) h^-1,   h in G_infinity^A, m in Z.",
        "",
        "The finite quotient class exponent gives",
        "",
        "    k(G_n^A) = |G_n^A|^(alpha_n),   alpha_n -> 0.",
        "",
        "This is a lower bound mechanism. The missing piece is the",
        "orbit-counting lemma: the number of `psi`-orbits on the",
        "conjugacy classes of `G_n^A` reachable by words of length at",
        "most `R` is subexponential in `R`.",
        "",
        "## Status",
        "",
        "The decoupling keeps the simple alternating tower and its finite",
        "presentation. The two remaining tasks are independent:",
        "",
        "1. Prove a free subsemigroup in `Gamma_A`.",
        "2. Prove the orbit-counting lemma for `psi` on the conjugacy",
        "classes.",
        "",
        "The table is `decoupling`.",
    ]
    (DATA / "DECOUPLING.md").write_text("\n".join(lines) + "\n")
    print("decoupling:", len(rows), "rows")


if __name__ == "__main__":
    main()
