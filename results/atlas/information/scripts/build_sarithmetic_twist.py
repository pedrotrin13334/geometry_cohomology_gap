#!/usr/bin/env python3
"""The S-arithmetic Borel twist fails the same quantitative race.

Kochloukova and Sidki show that the projective Borel group

    G = U(m, A) rtimes Q,
    A = F_p[x^{+-1}, 1/f_1, ..., 1/f_{n-1}],
    Q = (F_p^* Q_0)^m,

is transitive self-similar, finite-state, and finitely presented for
n >= 2.  This is the Borel subgroup, not the full S-arithmetic group.
It is solvable.

For m = 2 the group is metabelian,

    G = A rtimes Q,   Q = <x, y> = Z^2,

with x acting by multiplication by x and y by multiplication by 1+x.

Conjugacy classes.  Conjugation by (g, r) sends (f, q) to

    (r f + (1 - q) g, q).

For q = 1 the class is the multiplicative Q-orbit of f.  The orbit of
f is {x^i (1+x)^j f}.  The number of polynomials of degree <= N is
p^{N+1}.  The orbit size is at most the number of monomials
x^i (1+x)^j of degree <= N, which is O(N^2).  So the number of q = 1
classes of degree <= N is at least p^{N+1}/O(N^2), exponential in N.

The Frobenius twist.  The field automorphism phi: x -> x^p sends a
monomial x^k to x^{pk}.  On monomials of degree <= N its orbit size is
O(log_p N).  The twist merges at most a logarithmic factor.  The
number of twisted q = 1 classes is still p^{N+1}/(N^2 log N),
exponential in N.

Distortion.  The group has finite coefficients, so the known
exponential distortion mechanism of Baumslag's torsion-free group is
unavailable.  The metabelian lamplighter inside it has polynomial
distortion by Davis-Olshanskii.  The word length of a class of degree
N is polynomial in N.

Consequence.  The class count is exponential in N and the word length
is polynomial in N, so the class growth in the word metric is
exponential.  The S-arithmetic Borel twist fails for the same
quantitative reason as the PSL tower: the twist order is logarithmic
in the class count.

The script writes the table `sarithmetic_twist` and the report
`data/SARITHMETIC_TWIST.md`.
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
            "S-arithmetic self-similar group",
            "solvable Borel subgroup",
            "The Kochloukova-Sidki self-similar group is the projective "
            "Borel group U(m,A) rtimes Q, not the full S-arithmetic "
            "group. It is solvable, finitely presented for n>=2, and "
            "transitive self-similar.",
        ),
        (
            "metabelian model",
            "A rtimes Z^2",
            "For m=2, G=A rtimes Q with A=F_p[x^{+-1},1/(1+x)] and "
            "Q=<x,y>=Z^2, where x acts by multiplication by x and y by "
            "multiplication by 1+x.",
        ),
        (
            "q=1 classes",
            "exponential",
            "For q=1 the conjugacy class is the multiplicative Q-orbit "
            "of f, namely {x^i(1+x)^j f}. There are p^{N+1} polynomials "
            "of degree <=N and the orbit size is O(N^2), so the number "
            "of q=1 classes is at least p^{N+1}/O(N^2), exponential in "
            "N.",
        ),
        (
            "Frobenius twist",
            "logarithmic",
            "The field automorphism phi: x -> x^p sends x^k to x^{pk}. "
            "On monomials of degree <=N its orbit size is O(log_p N). "
            "The twist merges at most a logarithmic factor.",
        ),
        (
            "twisted class count",
            "still exponential",
            "The number of twisted q=1 classes is p^{N+1}/(N^2 log N), "
            "exponential in N. The twist order is logarithmic in the "
            "class count, the same quantitative obstruction as the PSL "
            "tower.",
        ),
        (
            "distortion",
            "polynomial",
            "The group has finite coefficients, so the exponential "
            "distortion mechanism of Baumslag's torsion-free group is "
            "unavailable. The metabelian lamplighter inside it has "
            "polynomial distortion by Davis-Olshanskii. The word length "
            "of a class of degree N is polynomial in N.",
        ),
        (
            "consequence",
            "S-arithmetic twist fails",
            "The class count is exponential in N and the word length is "
            "polynomial in N, so the class growth in the word metric is "
            "exponential. The S-arithmetic Borel twist does not produce "
            "a counterexample.",
        ),
        (
            "status",
            "S-arithmetic route closed",
            "The S-arithmetic Borel route is closed. The branch barrier "
            "remains the fundamental obstruction for the finite-local-"
            "group tower.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS sarithmetic_twist")
    con.execute(
        """
        CREATE TABLE sarithmetic_twist (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany("INSERT INTO sarithmetic_twist VALUES (?,?,?)", rows)
    con.commit()
    con.close()

    lines = [
        "# The S-arithmetic Borel twist",
        "",
        "Kochloukova and Sidki show that the projective Borel group",
        "",
        "`G = U(m,A) rtimes Q`,",
        "`A = F_p[x^{+-1}, 1/f_1, ..., 1/f_{n-1}]`,",
        "`Q = (F_p^* Q_0)^m`,",
        "",
        "is transitive self-similar, finite-state, and finitely presented",
        "for `n >= 2`. This is the Borel subgroup, not the full",
        "S-arithmetic group. It is solvable.",
        "",
        "For `m=2` the group is metabelian,",
        "",
        "`G = A rtimes Q`, `Q = <x,y> = Z^2`,",
        "",
        "with `x` acting by multiplication by `x` and `y` by",
        "multiplication by `1+x`.",
        "",
        "## Conjugacy classes",
        "",
        "Conjugation by `(g,r)` sends `(f,q)` to",
        "",
        "`(r f + (1-q) g, q)`.",
        "",
        "For `q=1` the class is the multiplicative `Q`-orbit of `f`.",
        "The orbit is `{x^i (1+x)^j f}`. The number of polynomials of",
        "degree at most `N` is `p^{N+1}`. The orbit size is at most the",
        "number of monomials `x^i (1+x)^j` of degree at most `N`, which",
        "is `O(N^2)`. So the number of `q=1` classes of degree at most",
        "`N` is at least `p^{N+1}/O(N^2)`, exponential in `N`.",
        "",
        "## The Frobenius twist",
        "",
        "The field automorphism `phi: x -> x^p` sends a monomial `x^k` to",
        "`x^{pk}`. On monomials of degree at most `N` its orbit size is",
        "`O(log_p N)`. The twist merges at most a logarithmic factor.",
        "The number of twisted `q=1` classes is still",
        "`p^{N+1}/(N^2 log N)`, exponential in `N`.",
        "",
        "## Distortion",
        "",
        "The group has finite coefficients, so the known exponential",
        "distortion mechanism of Baumslag's torsion-free group is",
        "unavailable. The metabelian lamplighter inside it has polynomial",
        "distortion by Davis-Olshanskii. The word length of a class of",
        "degree `N` is polynomial in `N`.",
        "",
        "## Consequence",
        "",
        "The class count is exponential in `N` and the word length is",
        "polynomial in `N`, so the class growth in the word metric is",
        "exponential. The S-arithmetic Borel twist fails for the same",
        "quantitative reason as the PSL tower: the twist order is",
        "logarithmic in the class count.",
        "",
        "Status: the S-arithmetic Borel route is closed. The branch",
        "barrier remains the fundamental obstruction for the",
        "finite-local-group tower.",
        "",
        "The table is `sarithmetic_twist`.",
    ]
    (DATA / "SARITHMETIC_TWIST.md").write_text("\n".join(lines) + "\n")
    print("sarithmetic_twist:", len(rows), "rows")


if __name__ == "__main__":
    main()
