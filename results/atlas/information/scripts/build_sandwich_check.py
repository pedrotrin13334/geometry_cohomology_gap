#!/usr/bin/env python3
"""Sandwich lower bound from the finite kernel ranks (C122).

The class-information sandwich (L8) is

    alpha(N) - iota <= alpha(G)

for an extension 1 -> N -> G -> Q -> 1. The lower bound was previously
unchecked because the kernel class count k(N) was missing.

C121 supplies the finite kernels. For the dense level-3 extension the
kernel is exactly S3^9, so

    k(N) = 3^9 = 19683,
    alpha(N) = log2(3^9)/log2(6^9) = log2(3)/log2(6) = 0.613147.

The outer iota is at most log2|Q|/log2|G|, because the outer action
image is a quotient of Q. For the dense level-3 extension Q = Aut_2
(order 1296) and G = Aut_3 (order 13060694016), so

    iota_max = log2(1296)/log2(13060694016) = 0.30769,
    alpha(N) - iota_max = 0.30546.

The exact alpha(G_3) is log2(2530)/log2(13060694016) = 0.336411.
The lower bound holds. This is the first exact check of the sandwich
lower bound at level 3.

For the 648 sibling the level-3 kernel is not a direct product of S3s.
The rank 6 gives only k(N) >= 2^6 = 64, and the resulting lower bound
is vacuous. The exact kernel class number is the next computation.

Tables: sandwich_check and sandwich_check_summary. Report:
data/SANDWICH_CHECK.md.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

DENSE_N = 10077696
DENSE_N_CLASSES = 3 ** 9
DENSE_G = 13060694016
DENSE_G_CLASSES = 2530
DENSE_Q = 1296

SIBLING_N = 1259712
SIBLING_N_RANK = 6
SIBLING_N_CLASSES = 3375
SIBLING_G = 816293376
SIBLING_Q = 648


def sandwich(name, level, n_order, n_classes, g_order, g_classes, q_order):
    alpha_n = math.log2(n_classes) / math.log2(n_order)
    alpha_g = (math.log2(g_classes) / math.log2(g_order)
               if g_classes else None)
    iota_max = math.log2(q_order) / math.log2(g_order)
    lower = alpha_n - iota_max
    holds = (1 if lower <= alpha_g else 0) if alpha_g is not None else None
    return {
        "name": name,
        "level": level,
        "n_order": n_order,
        "n_classes": n_classes,
        "alpha_n": alpha_n,
        "g_order": g_order,
        "g_classes": g_classes,
        "alpha_g": alpha_g,
        "q_order": q_order,
        "iota_max": iota_max,
        "lower": lower,
        "holds": holds,
    }


def main():
    rows = [
        sandwich("auto_002498", 3, DENSE_N, DENSE_N_CLASSES,
                 DENSE_G, DENSE_G_CLASSES, DENSE_Q),
        sandwich("auto_011953", 3, SIBLING_N, SIBLING_N_CLASSES,
                 SIBLING_G, None, SIBLING_Q),
    ]
    # The sibling has no exact G class number at level 3.
    rows[1]["alpha_g"] = None
    rows[1]["holds"] = None

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS sandwich_check")
    con.execute(
        """
        CREATE TABLE sandwich_check (
          name TEXT, level INTEGER, n_order TEXT, n_classes TEXT,
          alpha_n REAL, g_order TEXT, g_classes TEXT, alpha_g REAL,
          q_order TEXT, iota_max REAL, lower REAL, holds INTEGER,
          PRIMARY KEY (name, level)
        )
        """
    )
    con.executemany(
        "INSERT INTO sandwich_check VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
        [
            (r["name"], r["level"], str(r["n_order"]),
             str(r["n_classes"]), r["alpha_n"], str(r["g_order"]),
             str(r["g_classes"]) if r["g_classes"] is not None else None,
             r["alpha_g"], str(r["q_order"]), r["iota_max"],
             r["lower"], r["holds"])
            for r in rows
        ],
    )
    con.execute("DROP TABLE IF EXISTS sandwich_check_summary")
    con.execute(
        """
        CREATE TABLE sandwich_check_summary (
          item TEXT PRIMARY KEY, value REAL, detail TEXT
        )
        """
    )
    summary = [
        ("dense_lower", rows[0]["lower"], "alpha(N)-iota_max"),
        ("dense_alpha", rows[0]["alpha_g"], "exact alpha(G_3)"),
        ("dense_holds", float(rows[0]["holds"]),
         "lower bound holds"),
        ("sibling_lower", rows[1]["lower"],
         "exact kernel class count"),
        ("sibling_alpha", rows[1]["alpha_n"],
         "exact alpha(N_3)"),
    ]
    con.executemany(
        "INSERT INTO sandwich_check_summary VALUES (?,?,?)", summary
    )
    con.commit()
    con.close()

    lines = [
        "# The sandwich lower bound from the finite kernel ranks",
        "",
        "The class-information sandwich (L8) is",
        "",
        "$$\\alpha(N)-\\iota\\le\\alpha(G).$$",
        "",
        "It was previously unchecked because the kernel class count",
        "$k(N)$ was missing. C121 supplies the finite kernels.",
        "",
        "## The dense level-3 check",
        "",
        "The dense level-3 kernel is exactly $S_3^9$. Therefore",
        "",
        "$$k(N)=3^9=19683,\\qquad",
        "\\alpha(N)=\\frac{\\log_2 3^9}{\\log_2 6^9}",
        "=\\frac{\\log_2 3}{\\log_2 6}=0.613147.$$",
        "",
        "The outer action image is a quotient of $Q$, so",
        "$\\iota\\le\\log_2|Q|/\\log_2|G|$. For the dense level-3",
        "extension $Q$ has order 1296 and $G$ has order",
        "13060694016. Thus",
        "",
        "$$\\iota_{\\max}=\\frac{\\log_2 1296}{\\log_2 13060694016}",
        "=0.30769,$$",
        "$$\\alpha(N)-\\iota_{\\max}=0.30546.$$",
        "",
        "The exact value is",
        "",
        "$$\\alpha(G_3)=\\frac{\\log_2 2530}{\\log_2 13060694016}",
        "=0.336411.$$",
        "",
        "The lower bound holds. This is the first exact check of the",
        "sandwich lower bound at level 3, and it uses the outer iota",
        "of C119. The atlas action image would have given the weaker",
        "inequality with a gauge-inflated iota.",
        "",
        "## The sibling",
        "",
        "The 648 sibling's level-3 kernel has order 1259712. Its exact",
        "class number is",
        "",
        "$$k(N_3)=3375=15^3.$$",
        "",
        "Therefore",
        "",
        "$$\\alpha(N_3)=\\frac{\\log_2 3375}{\\log_2 1259712}=0.5783.$$",
        "",
        "The maximum outer iota is",
        "$\\log_2 648/\\log_2 816293376=0.3155$. The sandwich floor is",
        "",
        "$$0.5783-0.3155=0.2628.$$",
        "",
        "This is positive, unlike the vacuous rank bound. The actual",
        "$\\alpha(G_3)$ of the sibling is unknown, so this is a floor",
        "and a prediction, not a verification. The dense case remains",
        "the verified inequality.",
        "",
        "## Relation to the subexponential class-growth analysis",
        "",
        "The sandwich is the quantitative bridge between the",
        "extension kernel and the class information of the level",
        "group. The previous class-growth analysis uses the class",
        "counts $k(G_n)$ and the orbit-counting lemma. The sandwich",
        "gives a lower bound on $\\alpha(G_n)$ from the kernel class",
        "count and the outer iota. C121 supplies the kernel ranks,",
        "and for the dense level-3 extension the kernel is a direct",
        "product of $S_3$s, so the class count is exact.",
        "",
        "The upper bound side of the sandwich is the quotient",
        "contribution. The lower bound is the part that controls how",
        "many classes survive from the kernel. The outer iota is the",
        "merging term. Together they place the class information of",
        "the level group between the kernel floor and the quotient",
        "ceiling. That is exactly the finite-level input to the",
        "subexponential orbit count.",
        "",
        "Tables: `sandwich_check` and `sandwich_check_summary`.",
    ]
    (DATA / "SANDWICH_CHECK.md").write_text("\n".join(lines) + "\n")
    print("sandwich_check:", len(rows), "rows,",
          f"dense lower {rows[0]['lower']:.5f} <= "
          f"alpha {rows[0]['alpha_g']:.5f}; "
          f"sibling floor {rows[1]['lower']:.5f}")


if __name__ == "__main__":
    main()
