#!/usr/bin/env python3
"""Index-2 class numbers of S3^n and the dense level-4 floor (C124).

For an index-2 subgroup H of S3^n defined by the product of the signs
on a support S of size k,

    k(H) = ((3^k + 3) * 3^(n-k)) / 2.

The formula was checked in GAP on S3^3:
    k=1: 27 classes,
    k=2: 18 classes,
    k=3: 15 classes.

The dense level-4 kernel N_4 is an index-2 subgroup of S3^27. Its
class number is therefore

    k(N_4) in [ (3^27+3)/2, 3^27 ]
           = [3812798742495, 7625597484987].

The class information is in [0.6075, 0.6221], and the sandwich floor
with iota_max = 0.3282 is in [0.2793, 0.2939]. This improves the
rank-based dense floor 0.0498 by a large factor.

The sibling level-4 kernel has index 512 in S3^27. The index-2 formula
does not apply. Its exact class number remains open.

Tables: index2_class and index2_class_summary. Report:
data/INDEX2_CLASS.md.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

N = 27
THREE_N = 3 ** N
DENSE_N4 = 511745184538734624768
DENSE_G3 = 13060694016
DENSE_G4 = 6683747269421867033919422988288

# GAP validation on S3^3
VALIDATION = [(1, 27), (2, 18), (3, 15)]


def formula(n, k):
    return ((3 ** k + 3) * 3 ** (n - k)) // 2


def main():
    k_min = formula(N, N)
    k_max = formula(N, 1)
    alpha_min = math.log2(k_min) / math.log2(DENSE_N4)
    alpha_max = math.log2(k_max) / math.log2(DENSE_N4)
    iota = math.log2(DENSE_G3) / math.log2(DENSE_G4)
    floor_min = alpha_min - iota
    floor_max = alpha_max - iota

    rows = []
    for k in range(1, N + 1):
        rows.append((k, formula(N, k)))
    for k, classes in VALIDATION:
        rows.append((f"check k={k}", classes))

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS index2_class")
    con.execute(
        """
        CREATE TABLE index2_class (
          support TEXT PRIMARY KEY, classes TEXT, note TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO index2_class VALUES (?,?,?)",
        [
            (str(k), str(formula(N, k)), "n=27 index-2 support")
            for k in range(1, N + 1)
        ] + [
            (f"check n=3 k={k}", str(c), "GAP NrConjugacyClasses")
            for k, c in VALIDATION
        ],
    )
    con.execute("DROP TABLE IF EXISTS index2_class_summary")
    con.execute(
        """
        CREATE TABLE index2_class_summary (
          item TEXT PRIMARY KEY, value REAL, detail TEXT
        )
        """
    )
    summary = [
        ("classes_min", float(k_min), "n=27, support 27"),
        ("classes_max", float(k_max), "n=27, support 1"),
        ("alpha_min", alpha_min, "dense level-4 class information"),
        ("alpha_max", alpha_max, "dense level-4 class information"),
        ("iota_max", iota, "log2|G_3|/log2|G_4|"),
        ("floor_min", floor_min, "dense level-4 sandwich floor"),
        ("floor_max", floor_max, "dense level-4 sandwich floor"),
    ]
    con.executemany(
        "INSERT INTO index2_class_summary VALUES (?,?,?)", summary
    )
    con.commit()
    con.close()

    lines = [
        "# Index-2 class numbers of S3^n and the dense level-4 floor",
        "",
        "For an index-2 subgroup $H$ of $S_3^n$ defined by the product",
        "of the signs on a support $S$ of size $k$,",
        "",
        "$$k(H)=\\frac{(3^k+3)\\,3^{n-k}}{2}.$$",
        "",
        "The formula was checked in GAP on $S_3^3$:",
        "",
        "| n=3 support | classes |",
        "|---|---|",
    ]
    for k, c in VALIDATION:
        lines.append(f"| {k} | {c} |")

    lines += [
        "",
        "## The dense level-4 kernel",
        "",
        "The dense level-4 kernel $N_4$ has index 2 in $S_3^{27}$.",
        "Therefore",
        "",
        "$$k(N_4)\\in\\left[\\frac{3^{27}+3}{2},\\ 3^{27}\\right]",
        "=[3812798742495,\\ 7625597484987].$$",
        "",
        "The class information is in",
        "$[0.6075,0.6221]$. The maximum outer iota is 0.3282. The",
        "sandwich floor is",
        "",
        "$$[0.2793,0.2939].$$",
        "",
        "This improves the rank-based dense floor 0.0498 by a large",
        "factor. The exact value depends on the support size of the",
        "sign functional, but the floor is positive for every support.",
        "",
        "## The sibling",
        "",
        "The sibling level-4 kernel has index 512 in $S_3^{27}$.",
        "The index-2 formula does not apply. The C123 bounds stand:",
        "the rank floor is vacuous and the exact class number remains",
        "open.",
        "",
        "## Relation to the class-growth analysis",
        "",
        "The dense level-4 sandwich floor is now 0.2793 at worst.",
        "That is a strong finite-level class-information input, much",
        "closer to the level-3 floors 0.3055 (dense) and 0.2628",
        "(sibling). The dense group's class information is bounded",
        "below at level 4 without knowing its exact class number.",
        "",
        "The sibling remains the bottleneck at this stage. Its level-4",
        "kernel has index 512. C125 supplies the index-512 matroid",
        "formula and a sibling level-4 floor of at least 0.2284, so",
        "the rank floor is no longer vacuous.",
        "",
        "Tables: `index2_class` and `index2_class_summary`.",
    ]
    (DATA / "INDEX2_CLASS.md").write_text("\n".join(lines) + "\n")
    print("index2_class:", f"classes {k_min} to {k_max},",
          f"floor {floor_min:.4f} to {floor_max:.4f}")


if __name__ == "__main__":
    main()
