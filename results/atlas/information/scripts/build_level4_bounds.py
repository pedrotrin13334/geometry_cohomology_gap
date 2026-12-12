#!/usr/bin/env python3
"""Level-4 kernel bounds and sandwich floors (C123).

The direct conjugacy class counts of the level-4 kernels are out of
reach. `NrConjugacyClasses` timed out at 300 seconds for both the
dense and the sibling kernel.

The level-4 kernel N_4 is a subgroup of S3^27. The index is 2 for the
dense group and 512 for the sibling. The abelianization gives the
number of linear characters, hence a lower bound on k(N_4). The index
gives an upper bound: each S3^27 class splits into at most index
classes. Therefore

    k(N_4) in [2^d, index * 3^27],
    alpha(N_4) in [log2 2^d / log2|N_4|,
                   log2(index*3^27) / log2|N_4|].

The sandwich floor is alpha(N_4) - iota_max, with
iota_max = log2|G_3|/log2|G_4|.

Tables: level4_bounds and level4_bounds_summary. Report:
data/LEVEL4_BOUNDS.md.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

SIX27 = 6 ** 27
S3_27_CLASSES = 3 ** 27

GROUPS = [
    # name, N4 order, G3 order, G4 order, rank
    ("auto_002498", 511745184538734624768, 13060694016,
     6683747269421867033919422988288, 26),
    ("auto_011953", 1999004627104432128, 816293376,
     1631774235698698006327984128, 18),
]


def main():
    rows = []
    for name, n4, g3, g4, rank in GROUPS:
        index = SIX27 // n4
        k_lower = 2 ** rank
        k_upper = index * S3_27_CLASSES
        alpha_lower = math.log2(k_lower) / math.log2(n4)
        alpha_upper = math.log2(k_upper) / math.log2(n4)
        iota_max = math.log2(g3) / math.log2(g4)
        floor_lower = alpha_lower - iota_max
        floor_upper = alpha_upper - iota_max
        rows.append({
            "name": name,
            "n4": n4,
            "index": index,
            "rank": rank,
            "k_lower": k_lower,
            "k_upper": k_upper,
            "alpha_lower": alpha_lower,
            "alpha_upper": alpha_upper,
            "iota_max": iota_max,
            "floor_lower": floor_lower,
            "floor_upper": floor_upper,
            "positive": 1 if floor_lower > 0 else 0,
        })

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS level4_bounds")
    con.execute(
        """
        CREATE TABLE level4_bounds (
          name TEXT PRIMARY KEY, kernel_order TEXT, index_s3 INTEGER,
          rank INTEGER, k_lower TEXT, k_upper TEXT,
          alpha_lower REAL, alpha_upper REAL, iota_max REAL,
          floor_lower REAL, floor_upper REAL, positive INTEGER
        )
        """
    )
    con.executemany(
        "INSERT INTO level4_bounds VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
        [
            (r["name"], str(r["n4"]), r["index"], r["rank"],
             str(r["k_lower"]), str(r["k_upper"]), r["alpha_lower"],
             r["alpha_upper"], r["iota_max"], r["floor_lower"],
             r["floor_upper"], r["positive"])
            for r in rows
        ],
    )
    con.execute("DROP TABLE IF EXISTS level4_bounds_summary")
    con.execute(
        """
        CREATE TABLE level4_bounds_summary (
          item TEXT PRIMARY KEY, value REAL, detail TEXT
        )
        """
    )
    summary = [
        ("rows", float(len(rows)), "level-4 kernels"),
        ("exact_class_timeout_seconds", 300.0,
         "NrConjugacyClasses timed out for both"),
        ("dense_floor_lower", rows[0]["floor_lower"],
         "positive from the rank"),
        ("sibling_floor_lower", rows[1]["floor_lower"],
         "vacuous from the rank"),
    ]
    con.executemany(
        "INSERT INTO level4_bounds_summary VALUES (?,?,?)", summary
    )
    con.commit()
    con.close()

    lines = [
        "# Level-4 kernel bounds and sandwich floors",
        "",
        "The direct conjugacy class counts of the level-4 kernels are",
        "out of reach. `NrConjugacyClasses` timed out at 300 seconds",
        "for both the dense and the sibling kernel.",
        "",
        "The level-4 kernel is a subgroup of $S_3^{27}$. The index is",
        "2 for the dense group and 512 for the sibling. The",
        "abelianization gives the number of linear characters, hence",
        "a lower bound on $k(N_4)$. The index gives an upper bound,",
        "because each $S_3^{27}$ class splits into at most index",
        "classes. Therefore",
        "",
        "$$k(N_4)\\in[2^d,\\ \\mathrm{index}\\cdot 3^{27}],$$",
        "$$\\alpha(N_4)\\in\\left[",
        "\\frac{d}{\\log_2|N_4|},",
        "\\frac{\\log_2(\\mathrm{index}\\cdot3^{27})}{\\log_2|N_4|}",
        "\\right].$$",
        "",
        "The sandwich floor is $\\alpha(N_4)-\\iota_{\\max}$, with",
        "$\\iota_{\\max}=\\log_2|G_3|/\\log_2|G_4|$.",
        "",
        "## Results",
        "",
        "| name | |N_4| | index | rank | alpha lower | alpha upper | iota max | floor lower | floor upper |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['name']} | {r['n4']:.3e} | {r['index']} | "
            f"{r['rank']} | {r['alpha_lower']:.4f} | "
            f"{r['alpha_upper']:.4f} | {r['iota_max']:.4f} | "
            f"{r['floor_lower']:+.4f} | {r['floor_upper']:.4f} |"
        )

    lines += [
        "",
        "The dense group has a positive floor from the rank alone:",
        "$0.0498$. The exact class number would raise it. The sibling's",
        "rank floor is negative, $-0.0314$, so its level-4 sandwich",
        "floor is vacuous without the exact class count.",
        "",
        "## Relation to the class-growth analysis",
        "",
        "The level-4 kernel class number is the sandwich input at",
        "level 4. The direct count is out of reach, so the bounds are",
        "the honest substitute. For the dense group the rank bound",
        "already gives a positive floor. For the sibling the exact",
        "class number is needed, exactly as at level 3, where the",
        "exact count 3375 turned a vacuous rank bound into a positive",
        "floor.",
        "",
        "The class-growth analysis at level 4 is correspondingly",
        "limited. The dense case has a positive sandwich floor and a",
        "class-information bracket. The sibling has a bracket but no",
        "positive lower floor from the rank.",
        "",
        "The infinite rank gradient remains the open step. The finite",
        "kernel rank densities continue to decay: $1.9\\times10^{-9}$",
        "for the dense group and $2.1\\times10^{-8}$ for the sibling at",
        "level 4. That is consistent with cost near 1 and",
        "subexponential orbit growth, but the true rank gradient of",
        "the infinite level stabilizers is not computed.",
        "",
        "Tables: `level4_bounds` and `level4_bounds_summary`.",
    ]
    (DATA / "LEVEL4_BOUNDS.md").write_text("\n".join(lines) + "\n")
    print("level4_bounds:", len(rows), "rows,",
          f"dense floor {rows[0]['floor_lower']:+.4f},",
          f"sibling floor {rows[1]['floor_lower']:+.4f}")


if __name__ == "__main__":
    main()
