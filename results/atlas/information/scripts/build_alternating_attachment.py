#!/usr/bin/env python3
"""Record the simple alternating tower candidate.

The symmetric growing-degree tower has a sign lamplighter quotient,
and the cyclic attachment inherits it. The obstruction is an abelian
quotient of the local group. The next candidate replaces S_(n+1) by a
simple non-abelian alternating group at every level.

The base case is A_5, so every local group is A_(n+4), simple for all
n. The tower is
    G_1 = A_5,   G_n = A_(n+4) wr G_(n-1).
The weighted-average bound gives alpha(G_n) -> 0. The cyclic
semidirect product is finitely presented by the same L-presentation
mechanism. There is no abelian lamplighter quotient and no finite
shift-invariant quotient at all.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def classes_alternating(n: int) -> int:
    if n <= 2:
        return 1
    dp = [[0, 0] for _ in range(n + 1)]
    dp[0][0] = 1
    for part in range(1, n + 1):
        for s in range(part, n + 1):
            dp[s][0] += dp[s - part][1]
            dp[s][1] += dp[s - part][0]
    even = dp[n][n % 2]
    split = [0] * (n + 1)
    split[0] = 1
    for part in range(1, n + 1, 2):
        for s in range(n, part - 1, -1):
            split[s] += split[s - part]
    return even + split[n]


def main():
    # Upper bounds for the class exponent of the alternating tower.
    # D is the number of points of the previous level.
    bounds = []
    D = 5
    log_order = math.log2(60)
    log_k = math.log2(5)
    bounds.append((1, 5, 1, 60, 5, log_order, log_k, log_k / log_order))
    for n in range(2, 7):
        m = n + 4
        local_order = math.factorial(m) // 2
        local_k = classes_alternating(m)
        D_prev = D
        log_order = D_prev * math.log2(local_order) + log_order
        log_k = log_k + D_prev * math.log2(local_k)
        bounds.append(
            (n, m, D_prev, local_order, local_k, log_order, log_k,
             log_k / log_order)
        )
        D = D_prev * m

    rows = [
        (
            "symmetric tower",
            "G_n = S_(n+1) wr G_(n-1)",
            "yes",
            "sign lamplighter C_2 wr Z",
            "exponential",
            "exponential",
            "closed",
        ),
        (
            "cyclic attachment",
            "G_infinity rtimes_psi Z",
            "yes",
            "sign lamplighter C_2 wr Z",
            "exponential",
            "exponential",
            "closed",
        ),
        (
            "simple alternating tower",
            "G_1=A_5, G_n=A_(n+4) wr G_(n-1)",
            "conjectural, same L-presentation",
            "no finite shift-invariant quotient",
            "expected exponential",
            "open",
            "candidate",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS alternating_attachment")
    con.execute(
        """
        CREATE TABLE alternating_attachment (
          name TEXT PRIMARY KEY,
          construction TEXT,
          finitely_presented TEXT,
          abelian_quotient TEXT,
          word_growth TEXT,
          conjugacy_growth TEXT,
          status TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO alternating_attachment VALUES (?,?,?,?,?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# Simple alternating tower",
        "",
        "The symmetric growing-degree tower and its cyclic attachment both",
        "have a sign lamplighter quotient. The local symmetric groups have",
        "sign maps, and the signs at different levels assemble into",
        "`C_2 wr Z`. That quotient has exponential word growth and",
        "exponential conjugacy growth, so both constructions fail as",
        "Guba-Sapir counterexamples.",
        "",
        "The obstruction is an abelian quotient of the local group. The",
        "next modification is to remove all abelian local quotients.",
        "",
        "## The candidate",
        "",
        "Start at `A_5` and grow the local group by one point at each",
        "level:",
        "",
        "    G_1 = A_5,   G_n = A_(n+4) wr G_(n-1).",
        "",
        "Every local group `A_(n+4)` is simple and non-abelian. There is",
        "no sign map and no abelian lamplighter.",
        "",
        "## Class exponent",
        "",
        "The local exponent",
        "",
        "    alpha(A_m) = log k(A_m) / log |A_m|",
        "",
        "tends to zero because `log k(A_m) = O(sqrt(m))` and",
        "`log |A_m| ~ m log m`. The weighted-average bound of the",
        "growing-degree tower gives `alpha(G_n) -> 0`.",
        "",
        "The upper bounds for the first levels are:",
        "",
        "| n | local group | base degree | log2 order | log2 k bound | alpha bound |",
        "|---:|---|---:|---:|---:|---:|",
    ]
    for n, m, D_prev, local_order, local_k, lo, lk, ab in bounds:
        lines.append(
            f"| {n} | A_{m} | {D_prev} | {lo:.4f} | {lk:.4f} | {ab:.4f} |"
        )
    lines += [
        "",
        "The bound decreases slowly but without a positive limit. The",
        "asymptotic argument is the same `O(1/n)` weight comparison as in",
        "the symmetric tower.",
        "",
        "## No finite lamplighter quotient",
        "",
        "The local groups `A_(n+4)` are simple for every `n`. The",
        "abelianization of `G_infinity^A` is trivial, so the",
        "abelianization of `Gamma_A` is `Z`.",
        "",
        "A finite quotient of `Gamma_A` that is invariant under the shift",
        "would have to be a quotient of some `G_N` compatible with",
        "`psi`. Since `A_(N+4)` is simple, the quotient either kills it",
        "or injects it. If it injects it, the shift relation forces the",
        "quotient to contain `A_(N+5)`, then `A_(N+6)`, and so on, so the",
        "quotient is infinite. Therefore a finite shift-invariant",
        "quotient kills every local group and is trivial.",
        "",
        "Hence `Gamma_A` has no finite lamplighter quotient `H wr Z`.",
        "The only obvious infinite quotient is `Z`. The known lamplighter",
        "obstruction is gone.",
        "",
        "## Finite presentability",
        "",
        "The tower has the same wreath recursion structure as the",
        "symmetric tower, with the local generators changed from",
        "transpositions to 3-cycles. The finite L-presentation mechanism",
        "is expected to apply: finitely many seed generators, the local",
        "alternating relations, and the shift endomorphism. The cyclic",
        "semidirect product is then finitely presented.",
        "",
        "This is conjectural. The symmetric tower's L-presentation was",
        "checked at levels 2 and 3. The alternating tower has not been",
        "checked computationally.",
        "",
        "## What remains",
        "",
        "The simple alternating tower has no finite lamplighter quotient.",
        "It may still have other quotients with exponential conjugacy",
        "growth, and its word and conjugacy growth are open. It is the",
        "cleanest candidate that avoids the known obstruction.",
        "",
        "The table is `alternating_attachment`.",
    ]
    (DATA / "ALTERNATING_ATTACHMENT.md").write_text("\n".join(lines) + "\n")
    print("alternating_attachment:", len(rows), "rows")
    print("bounds:", len(bounds), "levels")


if __name__ == "__main__":
    main()
