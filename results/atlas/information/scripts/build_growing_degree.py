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
        "0.330 at level 3. This is the first growing-degree tower that",
        "does not flatten at the fixed-degree A4 value of about 0.27.",
        "",
        "The identity bound at level 3 is 0.173, below the actual 0.330.",
        "The actual exponent is still above the bound, but the trend is",
        "downward.",
        "",
        "## Status",
        "",
        "This is a positive finite-level test, not yet a finitely",
        "presented group. The tower is level-dependent: the local degree",
        "grows with the level. A finitely presented group with this",
        "growing-degree level structure is the next target. Houghton-type",
        "groups and growing-degree Rover-Nekrashevych groups are the",
        "known candidates.",
        "",
        "The next computation is the level-4 class number. It needs the",
        "2210-class profile of `G_3`, which is too large for direct",
        "enumeration. The symbolic class calculus from the Nottingham",
        "programme is the tool for that step.",
    ]
    (DATA / "GROWING_DEGREE.md").write_text("\n".join(lines) + "\n")
    print("growing_degree_tower:", len(out), "rows")


if __name__ == "__main__":
    main()
