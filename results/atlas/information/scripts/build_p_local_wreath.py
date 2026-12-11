#!/usr/bin/env python3
"""Build the p-local wreath experiment table and report."""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
LOG = DATA / "p_local_wreath_raw.log"


def parse():
    rows = []
    if not LOG.exists():
        return rows
    for line in LOG.read_text().splitlines():
        if not line.startswith("PLOCAL\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 10 or parts[2] == "PLOCAL_GROUP":
            continue
        _, p, variant, n, kA, kB, k, order, alpha, runtime = parts
        if int(n) <= 0 or alpha == "nan":
            continue
        rows.append((
            int(p), variant, int(n), int(kA), int(kB), k, order,
            float(alpha), int(runtime),
        ))
    return rows


def main():
    rows = parse()
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS p_local_wreath")
    con.execute(
        """
        CREATE TABLE p_local_wreath (
          p INTEGER,
          variant TEXT,
          n INTEGER,
          k_base INTEGER,
          k_top INTEGER,
          k_wreath TEXT,
          group_order TEXT,
          alpha REAL,
          runtime_ms INTEGER,
          PRIMARY KEY (p, variant, n)
        )
        """
    )
    con.executemany(
        "INSERT INTO p_local_wreath VALUES (?,?,?,?,?,?,?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# p-local wreath experiment",
        "",
        "The class number is computed by the Burnside profile formula, not by",
        "enumerating the wreath product. Four variants are compared:",
        "",
        "- `UT3_Q`: `UT_3(F_p) wr Q_n`, with `Q_n` a Sylow p-subgroup of `S_n`.",
        "- `SylowA5_Q`: `Sylow_p(A5) wr Q_n`.",
        "- `UT3_S`: `UT_3(F_p) wr S_n`.",
        "- `A5_S`: `A5 wr S_n`, the original growing-rank family.",
        "",
        "The last two are not pro-p. They isolate the effect of the base and",
        "the top separately.",
        "",
    ]
    for p in (2, 3, 5):
        lines += [f"## p = {p}", "", "| n | UT3_Q | SylowA5_Q | UT3_S | A5_S |", "|---:|---:|---:|---:|---:|"]
        by_n = {}
        for r in rows:
            if r[0] != p:
                continue
            by_n.setdefault(r[2], {})[r[1]] = r[7]
        for n in sorted(by_n):
            vals = by_n[n]
            cells = []
            for var in ("UT3_Q", "SylowA5_Q", "UT3_S", "A5_S"):
                v = vals.get(var)
                cells.append("n/a" if v is None else f"{v:.4f}")
            lines.append(f"| {n} | " + " | ".join(cells) + " |")
        lines.append("")

    lines += [
        "## Reading",
        "",
        "The symmetric top preserves the subexponential decay. `UT3_S` falls",
        "from 0.617 at n=2 to 0.262 at n=12 for p=2, closely following the",
        "`A5_S` sequence. The class-poor base does what it should when the top",
        "is the full symmetric group.",
        "",
        "The pro-p top does not. `UT3_Q` stays near 0.49 to 0.66 for p=2,",
        "near 0.51 to 0.56 for p=3, and near 0.59 for p=5. The naive",
        "`SylowA5_Q` is even more class-rich, near 0.58 to 0.83. The Sylow",
        "p-subgroup of `S_n` is too small to fuse the decorations, so the class",
        "number grows exponentially with the log order and the exponent has a",
        "positive limit.",
        "",
        "The first try fails. Replacing both factors by p-groups gives a",
        "pro-p group, but it loses the class-poor mechanism. A better pro-p",
        "replacement needs a top group larger than the Sylow p-subgroup.",
        "",
        "## What the construction is",
        "",
        "For each fixed `n`, `UT_3(F_p) wr Q_n` is an ordinary wreath product.",
        "The sequence over `n` is a family of wreath products, not a single",
        "infinite wreath product. An inverse limit of compatible stages is a",
        "pro-p group with a wreath recursion. It should be called an iterated",
        "wreath product or a pro-p wreath recursion, not a single wreath",
        "product. A single pro-p wreath product requires a fixed pro-p top",
        "group, for example a pro-p Iwahori or a pro-p branch group.",
    ]
    (DATA / "P_LOCAL_WREATH.md").write_text("\n".join(lines) + "\n")
    print("p_local_wreath:", len(rows), "rows")


if __name__ == "__main__":
    main()
