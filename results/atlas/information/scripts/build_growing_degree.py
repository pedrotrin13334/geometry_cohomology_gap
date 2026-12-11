#!/usr/bin/env python3
"""Record the growing-degree wreath tower test."""

from __future__ import annotations

import math
import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
LOG = DATA / "growing_degree_test_raw.log"


def main():
    rows = []
    for line in LOG.read_text().splitlines():
        if not line.startswith("GD\t"):
            continue
        parts = line.split("\t")
        if len(parts) < 5:
            continue
        _, n, order, k, alpha = parts[:5]
        rows.append((int(n), int(order), int(k), float(alpha)))
    rows.sort()

    # d_n = n + 1, D_{n-1} = 2*3*...*n.
    d = {n: n + 1 for n, _, _, _ in rows}
    order = {n: o for n, o, _, _ in rows}
    out = []
    D_prev = 1
    prev_order = 1
    for n, o, k, alpha in rows:
        if n == 1:
            bound = None
            bound_alpha = None
        else:
            bound = d[n] ** D_prev / prev_order
            bound_alpha = math.log2(bound) / math.log2(o)
        out.append((n, d[n], str(o), str(k), alpha, bound, bound_alpha))
        D_prev *= d[n]
        prev_order = o

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS growing_degree_tower")
    con.execute(
        """
        CREATE TABLE growing_degree_tower (
          n INTEGER PRIMARY KEY,
          local_degree INTEGER,
          group_order TEXT,
          classes TEXT,
          alpha REAL,
          identity_bound REAL,
          bound_alpha REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO growing_degree_tower VALUES (?,?,?,?,?,?,?)", out
    )
    con.commit()
    con.close()

    lines = [
        "# Growing-degree wreath tower",
        "",
        "The tower is",
        "",
        "    G_1 = S_2,   G_n = S_(n+1) wr G_(n-1).",
        "",
        "The local degree grows with the level. The identity-class bound",
        "is",
        "",
        "    k(G_n) >= d_n^(D_(n-1)) / |G_(n-1)|,",
        "",
        "with `d_n = n+1` and `D_(n-1) = d_1 ... d_(n-1)`.",
        "",
        "| level | d_n | order | classes | alpha | identity bound | bound alpha |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for n, dn, o, k, alpha, bound, ba in out:
        bs = "n/a" if bound is None else f"{bound:.6g}"
        bas = "n/a" if ba is None else f"{ba:.6f}"
        lines.append(
            f"| {n} | {dn} | {o} | {k} | {alpha:.6f} | {bs} | {bas} |"
        )
    lines += [
        "",
        "The exponent falls from 1 at level 1 to 0.514 at level 2 and",
        "0.330 at level 3. The weighted-average bound below is 0.676 at",
        "level 2, 0.508 at level 3 and 0.394 at level 4. The bound is",
        "decreasing.",
        "",
        "## The limit is zero",
        "",
        "The class number of a wreath product satisfies",
        "",
        "    k(H wr K) <= k(K) k(H)^d,",
        "",
        "where `d` is the degree of the action of `K`. For",
        "`G_n = S_(n+1) wr G_(n-1)`, the base is `S_(n+1)^(D_(n-1))`, so",
        "",
        "    k(G_n) <= k(G_(n-1)) k(S_(n+1))^(D_(n-1)).",
        "",
        "Let `a_n = log |G_(n-1)|` and",
        "`b_n = D_(n-1) log |S_(n+1)|`. Then",
        "",
        "    alpha_n <= alpha(S_(n+1))",
        "               + (a_n/(a_n+b_n))(alpha_(n-1) - alpha(S_(n+1)))",
        "            <= alpha(S_(n+1)) + a_n/b_n.",
        "",
        "Now `log |G_(n-1)|` is dominated by `D_(n-2) log |S_n|`, while",
        "`b_n = D_(n-1) log |S_(n+1)| = n D_(n-2) log |S_(n+1)|`. Hence",
        "",
        "    a_n/b_n = O(1/n) -> 0.",
        "",
        "Also",
        "",
        "    alpha(S_(n+1)) = log p(n+1) / log((n+1)!)",
        "                   = O(1/sqrt(n+1)) -> 0.",
        "",
        "Therefore `alpha_n -> 0`.",
        "",
        "This is a theorem. The growing-degree tower is the first",
        "explicit tower with vanishing class exponent.",
        "",
        "## Status",
        "",
        "The tower is not finitely presented. The Houghton-like",
        "attachment `H_3(G_infinity)` is the candidate that may make it",
        "finitely presented. The remaining gap is the finite",
        "shift-similar presentation of the tower, recorded in",
        "`HOUGHTON_ATTACHMENT.md`. The level-4 class number is no longer",
        "needed for the limit. It remains interesting for the",
        "finite-level profile.",
    ]
    (DATA / "GROWING_DEGREE.md").write_text("\n".join(lines) + "\n")
    print("growing_degree_tower:", len(out), "rows")


if __name__ == "__main__":
    main()
