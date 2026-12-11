#!/usr/bin/env python3
"""Build the pro-p self-similar family table and report."""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
LOG = DATA / "pro_p_self_similar_raw.log"


def parse():
    rows = []
    if not LOG.exists():
        return rows
    for line in LOG.read_text().splitlines():
        if not line.startswith("SELFSS\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 9 or parts[1] == "SELFSS_FAIL":
            continue
        _, route, p, n, m, order, classes, alpha, runtime = parts
        rows.append((
            route, int(p), int(n), int(m), order, int(classes),
            float(alpha), int(runtime),
        ))
    return rows


def main():
    rows = parse()
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS pro_p_self_similar")
    con.execute(
        """
        CREATE TABLE pro_p_self_similar (
          route TEXT,
          p INTEGER,
          n INTEGER,
          m INTEGER,
          group_order TEXT,
          classes INTEGER,
          alpha REAL,
          runtime_ms INTEGER,
          PRIMARY KEY (route, p, n, m)
        )
        """
    )
    con.executemany(
        "INSERT INTO pro_p_self_similar VALUES (?,?,?,?,?,?,?,?)", rows
    )
    con.commit()
    con.close()

    def table(route, p):
        subset = [r for r in rows if r[0] == route and r[1] == p]
        lines = ["| n | m | order | classes | alpha |", "|---:|---:|---:|---:|---:|"]
        for r in subset:
            lines.append(
                f"| {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]:.4f} |"
            )
        return lines

    lines = [
        "# Pro-p self-similar families",
        "",
        "Two pro-p self-similar families are compared.",
        "",
        "**Route UT.** `UT_n(Z_p)` is the pro-p unitriangular group. It acts",
        "on the p-adic flag tree, so it is pro-p self-similar. The finite",
        "quotients `UT_n(Z/p^m)` are the p-groups in the table.",
        "",
        "**Route CONG.** The principal congruence subgroup `Gamma(p)` of",
        "`SL_n(Z_p)` is pro-p and acts on the p-adic lattice tree. Its finite",
        "quotients `K_{n,m} = ker(SL_n(Z/p^m) -> SL_n(F_p))` are the p-groups",
        "in the table.",
        "",
        "The finite field case `UT_n(F_p)` is included as the baseline for",
        "the unipotent mechanism.",
        "",
    ]
    for p in (2, 3):
        lines += [f"## UT_n(Z/p^m), p = {p}", ""] + table("UT", p) + [""]
    for p in (2, 3):
        lines += [f"## UT_n(F_p), p = {p}", ""] + table("UT_FIELD", p) + [""]
    for p in (2, 3):
        lines += [f"## K_{{n,m}}, p = {p}", ""] + table("CONG", p) + [""]

    lines += [
        "## Reading",
        "",
        "The p-adic unitriangular family is class-poorer than its finite",
        "field baseline at the same n. For p=2 the exponent falls from 0.743",
        "at n=3 to 0.563 at n=5 for m=2, and from 0.725 at n=3 to 0.614 at",
        "n=4 for m=3. The field baseline falls from 0.774 at n=3 to 0.540 at",
        "n=6.",
        "",
        "The congruence family is class-rich at m=2 because that quotient is",
        "abelian. At m=3 it becomes nonabelian and the exponent falls from",
        "0.887 at n=2 to 0.679 at n=3 for p=2. The p=3, n=2, m=3 value is",
        "0.706.",
        "",
        "Both routes are genuine pro-p self-similar families and both show a",
        "decreasing exponent. The decrease is slower than in `A5 wr S_n`, and",
        "the data do not yet show whether the limit is zero. They are the",
        "right testbed for a pro-p class-growth conjecture because they are",
        "self-similar and pro-p without being wreath products of finite",
        "groups.",
        "",
        "The next test is to extend the UT table to larger n or m, where the",
        "class number can still be computed by the pc presentation, and to",
        "fit the decay of the exponent.",
    ]
    (DATA / "PRO_P_SELF_SIMILAR.md").write_text("\n".join(lines) + "\n")
    print("pro_p_self_similar:", len(rows), "rows")


if __name__ == "__main__":
    main()
