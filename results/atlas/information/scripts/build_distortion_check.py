#!/usr/bin/env python3
"""Torsion versus torsion-free distortion in the lamplighter model.

Cleary proved that Z wr Z is at least exponentially distorted in
Baumslag's finitely presented metabelian group

    G = < a, s, t | [s,t], [a^t,a], a^s = a a^t >.

The distortion mechanism is the element a^(s^n) = (1 + x)^n.  In the
lamplighter Z wr Z the coefficients of (1 + x)^n are the binomial
coefficients, whose sum is 2^n, so the lamplighter word length is
exponential in n while the ambient word length is linear.

The self-similar metabelian groups of Kochloukova-Sidki use torsion
lamplighters C_p wr Z^d.  There the coefficients are reduced modulo p,
so their sum is bounded by (p-1)(n+1), and the lamplighter word length
is linear in n.  The exponential distortion mechanism is unavailable.

For a configuration f = sum c_k t^k a t^-k in C_p wr Z, the number of
lamp toggles is at least S(n) = sum c_k, because each occurrence of the
lamp generator contributes one toggle.  The word length is at most
2n + S(n), by walking to the far end of the support and back.  Hence
the distortion is exponential exactly when S(n) grows exponentially.

The script records S(n) for the torsion-free lamplighter, for p = 2,
and for p = 3.  It writes the table `distortion_check` and the report
`data/DISTORTION_CHECK.md`.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def coefficient_sum(n: int, p: int | None) -> int:
    """Sum of the coefficients of (1+x)^n, reduced mod p if p is given."""
    total = 0
    for k in range(n + 1):
        c = math.comb(n, k)
        if p is not None:
            c %= p
        total += c
    return total


def main():
    rows = []
    for n in range(0, 21):
        s_inf = coefficient_sum(n, None)
        s2 = coefficient_sum(n, 2)
        s3 = coefficient_sum(n, 3)
        rows.append(
            (
                n,
                1 << n,
                s2,
                s3,
                n,
                2 * n + s2,
                2 * n + s3,
            )
        )

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS distortion_check")
    con.execute(
        """
        CREATE TABLE distortion_check (
          n INTEGER PRIMARY KEY,
          torsion_free_sum INTEGER,
          p2_sum INTEGER,
          p3_sum INTEGER,
          ambient_length INTEGER,
          p2_lamplighter_length INTEGER,
          p3_lamplighter_length INTEGER
        )
        """
    )
    con.executemany(
        "INSERT INTO distortion_check VALUES (?,?,?,?,?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# Torsion versus torsion-free distortion",
        "",
        "Cleary proved that `Z wr Z` is at least exponentially distorted in",
        "Baumslag's finitely presented metabelian group. The mechanism is",
        "the element `a^(s^n) = (1+x)^n`. Its coefficients are the binomial",
        "coefficients, whose sum is `2^n`. The lamplighter word length is",
        "exponential in `n`, while the ambient word length is `n`.",
        "",
        "The self-similar metabelian groups of Kochloukova-Sidki use torsion",
        "lamplighters `C_p wr Z^d`. There the coefficients are reduced",
        "modulo `p`, so their sum is at most `(p-1)(n+1)`, and the",
        "lamplighter word length is at most `2n + (p-1)(n+1)`, linear in",
        "`n`. The exponential distortion mechanism is unavailable.",
        "",
        "For a configuration `sum c_k t^k a t^-k`, the number of lamp",
        "toggles is at least `S(n) = sum c_k`, because each occurrence of",
        "the lamp generator contributes one toggle. The word length is at",
        "most `2n + S(n)`, by walking to the far end of the support and",
        "back. So the distortion is exponential exactly when `S(n)` grows",
        "exponentially.",
        "",
        "| n | torsion-free S(n) | p=2 S(n) | p=3 S(n) | ambient | p=2 length | p=3 length |",
        "|---|---|---|---|---|---|---|",
    ]
    for n, s_inf, s2, s3, amb, l2, l3 in rows:
        lines.append(
            f"| {n} | {s_inf} | {s2} | {s3} | {amb} | {l2} | {l3} |"
        )
    lines += [
        "",
        "The torsion-free column doubles. The p=2 and p=3 columns stay",
        "linear. A tower with finite local groups is in the torsion case,",
        "so the known exponential distortion mechanism of Baumslag's group",
        "cannot be reused. This is the torsion obstruction to the",
        "distortion escape.",
        "",
        "The table is `distortion_check`.",
    ]
    (DATA / "DISTORTION_CHECK.md").write_text("\n".join(lines) + "\n")
    print("distortion_check:", len(rows), "rows")


if __name__ == "__main__":
    main()
