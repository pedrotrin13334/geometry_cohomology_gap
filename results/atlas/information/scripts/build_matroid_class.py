#!/usr/bin/env python3
"""Matroid class-number formula for index-2^m kernels (C125).

For N = ker(phi) with phi: S3^27 -> C2^m surjective (so N contains
A3^27 and has index 2^m), the class number is

    k(N) = sum over T subset of [27] of
           2^(|T| + m - 2 r(T)),

where r(T) is the rank of the sign vectors phi(e_i) for i in T.
This is the rank generating function of the binary matroid.

For m=1 this recovers the index-2 formula of C124. For the sibling
m=9. The general-position matroid maximizes every r(T), so it
minimizes k(N). That gives the rigorous lower bound

    k(N_4) >= 14904823581,
    alpha(N_4) >= 0.5559,
    sandwich floor >= 0.2284.

The concentrated estimate 3.813e12 is the upper scale, not a proven
upper bound. The exact sibling matroid is not identified.

Tables: matroid_class and matroid_class_summary. Report:
data/MATROID_CLASS.md.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path
from math import comb

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

N = 27
SIBLING_N4 = 1999004627104432128
SIBLING_G3 = 816293376
SIBLING_G4 = 1631774235698698006327984128


def class_sum(m, rank_fn):
    return sum(
        2 ** (j + m - 2 * rank_fn(j, t))
        for j in range(N + 1)
        for t in range(j + 1)
    )


def general_position_sum(m):
    return sum(
        comb(N, j) * 2 ** (j + m - 2 * min(j, m))
        for j in range(N + 1)
    )


def concentrated_sum(m):
    # m basis vectors plus N-m extra copies of the first basis vector
    # (N-m) copies + the basis vector itself = N-m+1 copies of e1
    copies = N - m + 1
    others = m - 1
    total = 0
    for a in range(copies + 1):
        for b in range(others + 1):
            if a == 0 and b == 0:
                r = 0
            elif a == 0:
                r = b
            else:
                r = 1 + b
            total += comb(copies, a) * comb(others, b) * 2 ** (
                a + b + m - 2 * r
            )
    return total


def main():
    m_sib = 9
    s_gen = general_position_sum(m_sib)
    s_conc = concentrated_sum(m_sib)
    iota = math.log2(SIBLING_G3) / math.log2(SIBLING_G4)
    alpha_gen = math.log2(s_gen) / math.log2(SIBLING_N4)
    alpha_conc = math.log2(s_conc) / math.log2(SIBLING_N4)
    floor_gen = alpha_gen - iota
    floor_conc = alpha_conc - iota

    # m=1 check: dense index-2 range
    m_dense = 1
    s_dense_min = general_position_sum(m_dense)  # all vectors equal? no
    # The m=1 range is computed by the support formula.
    dense_min = ((3 ** N + 3) // 2)
    dense_max = 3 ** N

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS matroid_class")
    con.execute(
        """
        CREATE TABLE matroid_class (
          m INTEGER, matroid TEXT, classes TEXT, log2_classes REAL,
          alpha REAL, iota REAL, floor REAL, status TEXT,
          PRIMARY KEY (m, matroid)
        )
        """
    )
    rows = [
        (m_sib, "general_position", str(s_gen), math.log2(s_gen),
         alpha_gen, iota, floor_gen, "rigorous lower bound"),
        (m_sib, "concentrated", str(s_conc), math.log2(s_conc),
         alpha_conc, iota, floor_conc, "upper scale, not proven"),
        (m_dense, "support_range_min", str(dense_min),
         math.log2(dense_min),
         math.log2(dense_min) / math.log2(511745184538734624768),
         math.log2(13060694016) / math.log2(6683747269421867033919422988288),
         math.log2(dense_min) / math.log2(511745184538734624768)
         - math.log2(13060694016)
         / math.log2(6683747269421867033919422988288),
         "exact range, C124"),
        (m_dense, "support_range_max", str(dense_max),
         math.log2(dense_max),
         math.log2(dense_max) / math.log2(511745184538734624768),
         math.log2(13060694016) / math.log2(6683747269421867033919422988288),
         math.log2(dense_max) / math.log2(511745184538734624768)
         - math.log2(13060694016)
         / math.log2(6683747269421867033919422988288),
         "exact range, C124"),
    ]
    con.executemany(
        "INSERT INTO matroid_class VALUES (?,?,?,?,?,?,?,?)", rows
    )
    con.execute("DROP TABLE IF EXISTS matroid_class_summary")
    con.execute(
        """
        CREATE TABLE matroid_class_summary (
          item TEXT PRIMARY KEY, value REAL, detail TEXT
        )
        """
    )
    summary = [
        ("sibling_classes_lower", float(s_gen),
         "general-position matroid, rigorous"),
        ("sibling_classes_upper_estimate", float(s_conc),
         "concentrated matroid, not proven"),
        ("sibling_alpha_lower", alpha_gen, "rigorous"),
        ("sibling_floor_lower", floor_gen, "rigorous"),
        ("dense_floor_lower", rows[2][6], "C124 exact range"),
    ]
    con.executemany(
        "INSERT INTO matroid_class_summary VALUES (?,?,?)", summary
    )
    con.commit()
    con.close()

    lines = [
        "# Matroid class-number formula for index-2^m kernels",
        "",
        "For $N=\\ker\\phi$ with $\\phi:S_3^{27}\\to C_2^m$ surjective,",
        "the kernel contains $A_3^{27}$ and has index $2^m$. Its class",
        "number is",
        "",
        "$$k(N)=\\sum_{T\\subseteq[27]}2^{|T|+m-2r(T)},$$",
        "",
        "where $r(T)$ is the rank of the sign vectors $\\phi(e_i)$ for",
        "$i\\in T$. This is the rank generating function of the binary",
        "matroid. For $m=1$ it recovers the index-2 formula of C124.",
        "",
        "## The sibling, m=9",
        "",
        "The general-position matroid maximizes every $r(T)$, so it",
        "minimizes $k(N)$. That gives the rigorous lower bound",
        "",
        "$$k(N_4)\\ge 14904823581.$$",
        "",
        "The corresponding class information is",
        "",
        "$$\\alpha(N_4)\\ge 0.5559.$$",
        "",
        "The maximum outer iota is 0.3275. The sibling level-4",
        "sandwich floor is therefore",
        "",
        "$$\\alpha(G_4)\\ge 0.5559-0.3275=0.2284.$$",
        "",
        "This replaces the vacuous rank floor $-0.0314$.",
        "",
        "The concentrated matroid gives $3.813\\times10^{12}$ classes",
        "and a floor of 0.3600, but that is an upper scale, not a",
        "proven upper bound. The exact sibling matroid is not",
        "identified, so the exact class number lies somewhere in",
        "between.",
        "",
        "## The dense group, m=1",
        "",
        "The $m=1$ formula gives the exact support range of C124:",
        "$k(N_4)\\in[3812798742495,7625597484987]$ and a floor in",
        "$[0.2793,0.2939]$.",
        "",
        "## Relation to the class-growth analysis",
        "",
        "Both level-4 kernels now have positive sandwich floors:",
        "the dense group at least 0.2793 and the sibling at least",
        "0.2284. The sibling's level-4 floor is rigorous but still",
        "below its level-3 floor 0.2628.",
        "",
        "The finite-level class-information floors are now positive",
        "for both groups at levels 3 and 4. The next step is the",
        "exact sibling matroid, which would pin the level-4 class",
        "number, and the rank gradient of the infinite level",
        "stabilizers, which is the bridge to the cost and the",
        "orbit-counting bound.",
        "",
        "Tables: `matroid_class` and `matroid_class_summary`.",
    ]
    (DATA / "MATROID_CLASS.md").write_text("\n".join(lines) + "\n")
    print("matroid_class:", "sibling lower", s_gen,
          f"alpha {alpha_gen:.4f} floor {floor_gen:.4f}",
          f"concentrated {s_conc}")


if __name__ == "__main__":
    main()
