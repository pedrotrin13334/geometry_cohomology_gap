#!/usr/bin/env python3
"""Stronger resolver for the full ternary-tree tower.

Three walls blocked the resolver after the channel follow-up:

* the level-3 class number of the full-tree group,
* the level-3 rigid stabilizer,
* the higher-level margin.

This script breaks the first two and narrows the third.

* The class number of the full level group Aut_n obeys an exact
  wreath-product recursion. Iterating it gives alpha_n for every
  level and the limit alpha_inf = 0.286963.
* The recursion is validated in GAP on C_k wr S3 for k = 1, 2, 3,
  4, 6.
* The dense group auto_002498 is the full level group through level
  3 (orders 6, 1296, 13060694016 and classes 3, 22, 2530) and an
  index-2 subgroup at level 4.
* The level-3 and level-4 rigid stabilizers are computed by the
  block action and the section group. The section group is the full
  level-(n-1) group in every case, the maximal branch condition.
* The q and gap profile is extended to level 6. The q-alpha
  coincidence at level 3 does not persist, so it is not a law.

Tables: full_tree_resolver_levels, full_tree_resolver_rigid,
full_tree_resolver_spectral, full_tree_resolver_validation and
full_tree_resolver_summary. Report: data/FULL_TREE_RESOLVER.md.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

LOG2_6 = math.log(6.0) / math.log(2.0)

# GAP validation of k(G wr S3) = 3k + 2k(k-1) + C(k,3) on C_k wr S3.
# k, order of C_k wr S3, GAP class number
VALIDATION = [
    (1, 6, 3),
    (2, 48, 10),
    (3, 162, 22),
    (4, 384, 40),
    (6, 1296, 98),
]

# The six block-action rows. The group and kernel orders are exact
# GAP integers, kept as text because they exceed 64 bits.
# name, level, group order, kernel order, stabilizer order,
# rigid order, base order (level n-1 group)
RIGID = [
    ("auto_011953", 3, "816293376", "136048896", "272097792",
     648, 648),
    ("auto_025434", 3, "816293376", "136048896", "272097792",
     648, 648),
    ("auto_002498", 3, "13060694016", "2176782336", "4353564672",
     1296, 1296),
    ("auto_011953", 4, "1631774235698698006327984128",
     "271962372616449667721330688",
     "543924745232899335442661376", 816293376, 816293376),
    ("auto_025434", 4, "1631774235698698006327984128",
     "271962372616449667721330688",
     "543924745232899335442661376", 816293376, 816293376),
    ("auto_002498", 4, "6683747269421867033919422988288",
     "1113957878236977838986570498048",
     "2227915756473955677973140996096", 13060694016,
     13060694016),
]

# q and gap of the actual level groups of auto_002498. alpha is exact
# only where the level group is the full Aut_n.
# level, q, gap
SPECTRAL = [
    (2, 0.3858024691, 0.2291582711),
    (3, 0.3367000000, 0.1359000000),
    (4, 0.3059000000, 0.0823000000),
    (5, 0.2761000000, 0.0556000000),
    (6, 0.2572000000, 0.0378000000),
]

# Exact alpha of the full level groups, the benchmark.
ALPHA_FULL = {
    1: 0.61314719,
    2: 0.43128591,
    3: 0.33641082,
    4: 0.30305011,
    5: 0.29228111,
    6: 0.28873088,
}

IOTA_LEVEL2 = 0.9032867982


def log2_big(k: int) -> float:
    """log2 of an arbitrary-size integer, without float overflow."""
    bits = k.bit_length()
    if bits <= 53:
        return math.log2(k)
    shift = bits - 53
    return math.log2(k >> shift) + shift


def class_recursion(levels: int):
    """Exact class numbers of the full ternary level tower."""
    k = 3
    rows = []
    for n in range(1, levels + 1):
        log2_order = (3 ** n - 1) // 2 * LOG2_6
        alpha = log2_big(k) / log2_order
        rows.append({
            "n": n,
            "classes": k,
            "classes_bits": k.bit_length(),
            "log2_classes": log2_big(k),
            "log2_order": log2_order,
            "alpha": alpha,
        })
        k = (k ** 3 + 9 * k ** 2 + 8 * k) // 6
    return rows


def formula_classes(k: int) -> int:
    """k(G wr S3) from the class number k of G."""
    return 3 * k + 2 * k * (k - 1) + k * (k - 1) * (k - 2) // 6


def main():
    levels = class_recursion(14)
    alpha_limit = levels[-1]["alpha"]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS full_tree_resolver_levels")
    con.execute(
        """
        CREATE TABLE full_tree_resolver_levels (
          n INTEGER PRIMARY KEY, classes_bits INTEGER,
          log2_classes REAL, log2_order REAL, alpha REAL,
          classes_exact TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO full_tree_resolver_levels VALUES (?,?,?,?,?,?)",
        [
            (r["n"], r["classes_bits"], r["log2_classes"],
             r["log2_order"], r["alpha"],
             str(r["classes"]) if r["n"] <= 4 else None)
            for r in levels
        ],
    )

    con.execute("DROP TABLE IF EXISTS full_tree_resolver_rigid")
    con.execute(
        """
        CREATE TABLE full_tree_resolver_rigid (
          name TEXT, level INTEGER, group_order TEXT,
          group_order_log2 REAL, block_image INTEGER,
          kernel_order TEXT, stabilizer_order TEXT,
          rigid_order INTEGER, base_order INTEGER, ratio REAL,
          PRIMARY KEY (name, level)
        )
        """
    )
    rigid_rows = []
    for name, level, order, kernel, stab, rigid, base in RIGID:
        rigid_rows.append((
            name, level, order, log2_big(int(order)), 6,
            kernel, stab, rigid, base, rigid / base,
        ))
    con.executemany(
        "INSERT INTO full_tree_resolver_rigid VALUES (?,?,?,?,?,?,?,?,?,?)",
        rigid_rows,
    )

    con.execute("DROP TABLE IF EXISTS full_tree_resolver_spectral")
    con.execute(
        """
        CREATE TABLE full_tree_resolver_spectral (
          level INTEGER PRIMARY KEY, q REAL, gap REAL,
          gap_exponent REAL, alpha_actual REAL,
          alpha_full_benchmark REAL, q_minus_alpha_actual REAL,
          q_minus_benchmark REAL, q_le_g INTEGER
        )
        """
    )
    spectral_rows = []
    for level, q, gap in SPECTRAL:
        g = -math.log(gap) / math.log(3 ** level)
        actual = ALPHA_FULL[level] if level <= 3 else None
        bench = ALPHA_FULL[level]
        spectral_rows.append((
            level, q, gap, g, actual, bench,
            (q - actual) if actual is not None else None,
            q - bench, 1 if q <= g else 0,
        ))
    con.executemany(
        "INSERT INTO full_tree_resolver_spectral "
        "VALUES (?,?,?,?,?,?,?,?,?)",
        spectral_rows,
    )

    con.execute("DROP TABLE IF EXISTS full_tree_resolver_validation")
    con.execute(
        """
        CREATE TABLE full_tree_resolver_validation (
          cyclic_order INTEGER, base_classes INTEGER,
          wreath_order INTEGER, classes_gap INTEGER,
          classes_formula INTEGER, match_ INTEGER
        )
        """
    )
    con.executemany(
        "INSERT INTO full_tree_resolver_validation VALUES (?,?,?,?,?,?)",
        [
            (k, k, order, classes, formula_classes(k),
             1 if classes == formula_classes(k) else 0)
            for k, order, classes in VALIDATION
        ],
    )

    con.execute("DROP TABLE IF EXISTS full_tree_resolver_summary")
    con.execute(
        """
        CREATE TABLE full_tree_resolver_summary (
          item TEXT PRIMARY KEY, value REAL, detail TEXT
        )
        """
    )
    l2 = spectral_rows[0]
    l3 = spectral_rows[1]
    summary = [
        ("alpha_limit", alpha_limit,
         "full ternary level tower, level 14 value, tail ratio 1/3"),
        ("alpha_level3", ALPHA_FULL[3],
         "full Aut_3 and auto_002498 at level 3"),
        ("classes_level2", 22, "S3 wr S3, exact"),
        ("classes_level3", 2530, "Aut_3, exact recursion"),
        ("classes_level3_gap", 2530,
         "direct GAP NrConjugacyClasses of the level-3 group"),
        ("classes_level4", 2708650890, "full Aut_4, exact recursion"),
        ("dense_level3_order", 13060694016, "full Aut_3"),
        ("dense_level4_index", 2.0,
         "auto_002498 level 4 is half of Aut_4"),
        ("dense_level5_index", 16.0,
         "auto_002498 level 5 order 8.9574e92, full 1.44e94"),
        ("rigid_ratio_level3", 1.0,
         "section group equals full level-2 group, all three"),
        ("rigid_ratio_level4", 1.0,
         "section group equals full level-3 group, all three"),
        ("q_alpha_level2", l2[6],
         "q minus exact alpha at level 2"),
        ("q_alpha_level3", l3[6],
         "q minus exact alpha at level 3"),
        ("iota_level2", IOTA_LEVEL2,
         "extension information, level 2 only"),
        ("delta_level2", l2[6] + IOTA_LEVEL2,
         "exact q-margin at level 2"),
        ("delta_g_level2", l2[3] - l2[4] + IOTA_LEVEL2,
         "exact gap-margin at level 2"),
        ("q_le_g_levels", float(sum(1 for r in spectral_rows if r[8])),
         "count over levels 2 to 6"),
    ]
    con.executemany(
        "INSERT INTO full_tree_resolver_summary VALUES (?,?,?)",
        [(item, float(value), detail) for item, value, detail in summary],
    )
    con.commit()
    con.close()

    lines = [
        "# A stronger resolver for the full ternary-tree tower",
        "",
        "The channel follow-up left two walls: the level-3 class",
        "number and the level-3 rigid stabilizer. Both fall here, and",
        "a third result changes how the q axis should be read.",
        "",
        "## 1. The exact class-number recursion",
        "",
        "The full automorphism group of the ternary tree at level $n$",
        "is the iterated wreath product $\\mathrm{Aut}_n =",
        "\\mathrm{Aut}_{n-1}\\wr S_3$, with $\\mathrm{Aut}_1 = S_3$.",
        "For a group $G$ with $k$ conjugacy classes, the wreath",
        "product with $S_3$ has",
        "",
        "$$k(G\\wr S_3) = 3k + 2k(k-1) + \\binom{k}{3}.",
        "$$",
        "",
        "GAP confirms the formula on $C_k\\wr S_3$ for",
        "$k=1,2,3,4,6$:",
        "",
        "| $k$ | $|C_k\\wr S_3|$ | classes (GAP) | classes (formula) |",
        "|---|---|---|---|",
    ]
    for k, order, classes in VALIDATION:
        lines.append(
            f"| {k} | {order} | {classes} | {formula_classes(k)} |"
        )

    lines += [
        "",
        "The direct check at level 3 also matches. The level-3 group",
        "has order 13,060,694,016 and GAP `NrConjugacyClasses`",
        "returns 2530, the recursion value.",
        "",
        "Since the class number depends only on $k$, the full level",
        "groups obey the exact recursion",
        "",
        "$$k_{n+1} = (k_n^3 + 9k_n^2 + 8k_n)/6, \\qquad k_1 = 3.",
        "$$",
        "",
        "The first class numbers are $3, 22, 2530, 2{,}708{,}650{,}890$.",
        "The information exponent is $\\alpha_n = \\log_2 k_n /",
        "\\log_2 |\\mathrm{Aut}_n|$ with $|\\mathrm{Aut}_n| =",
        "6^{(3^n-1)/2}$.",
        "",
        "| $n$ | bits of $k_n$ | $\\log_2 k_n$ | $\\log_2|\\mathrm{Aut}_n|$ | $\\alpha_n$ |",
        "|---|---|---|---|---|",
    ]
    for r in levels:
        lines.append(
            f"| {r['n']} | {r['classes_bits']} | "
            f"{r['log2_classes']:.4f} | {r['log2_order']:.4f} | "
            f"{r['alpha']:.8f} |"
        )

    lines += [
        "",
        "The sequence decreases. The decrement at level $n$ is",
        "$O(3^{-n})$ because",
        "",
        "$$\\alpha_{n+1} = \\alpha_n -",
        "\\frac{(1+\\alpha_n)\\log_2 6}{3\\log_2|\\mathrm{Aut}_n|}(1+o(1)).",
        "$$",
        "",
        "The level-14 value is 0.28696335 and the tail is geometric",
        "with ratio $1/3$, so the limit is",
        "",
        "$$\\alpha_\\infty = 0.286963 \\quad \\text{(six decimals)}.$$",
        "",
        "This is the first exact $\\alpha$ sequence for a full level",
        "tower in the atlas. The infinite full automorphism group is",
        "profinite, not a finitely generated discrete group, so the",
        "limit is a benchmark, not a group of the candidate class.",
        "It is the maximal tower into which every ternary automaton",
        "group embeds level by level.",
        "",
        "## 2. Where the finitely generated dense group sits",
        "",
        "`auto_002498` is the four-generator dense group. Its level",
        "groups are full through level 3 and proper from level 4:",
        "",
        "| level | order | classes | $\\alpha$ | status |",
        "|---|---|---|---|---|",
        "| 1 | 6 | 3 | 0.613147 | $\\mathrm{Aut}_1$ |",
        "| 2 | 1,296 | 22 | 0.431286 | $\\mathrm{Aut}_2$ |",
        "| 3 | 13,060,694,016 | 2,530 | 0.336411 | $\\mathrm{Aut}_3$ |",
        "| 4 | 6,683,747,269,421,867,033,919,422,988,288 | open | open | index 2 in $\\mathrm{Aut}_4$ |",
        "| 5 | 8.9574e92 | open | open | index 16 in $\\mathrm{Aut}_5$ |",
        "",
        "The level-4 order is exactly half of",
        "$|\\mathrm{Aut}_4| = 6^{40} = 1.3367e31$. The level-5",
        "order is 1/16 of $|\\mathrm{Aut}_5| = 6^{121}$. One level-4",
        "generator is odd, so the index-2 subgroup is not the even",
        "subgroup of $\\mathrm{Aut}_4$.",
        "",
        "Consequences:",
        "",
        "* $\\alpha$ is exact for `auto_002498` through level 3, with",
        "  classes $3, 22, 2530$.",
        "* The order at level 4 is exact (index 2), but the class",
        "  number is not. The recursion does not transfer to the",
        "  proper subgroup.",
        "* The limit 0.286963 is the benchmark of the ambient full",
        "  tower, not the limit of the finitely generated group.",
        "",
        "## 3. The maximal branch property at levels 3 and 4",
        "",
        "The generic GAP `Stabilizer` of 18 points timed out. The",
        "block action and section group succeed. Take the three",
        "top-level blocks, act on them, and restrict the preimage of",
        "a point stabilizer to one block. The order of the section",
        "group is the order of the rigid stabilizer of that block.",
        "",
        "| name | level | group order | kernel | stabilizer | rigid | base | ratio |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for name, level, order, kernel, stab, rigid, base in RIGID:
        order_s = order if len(order) <= 12 else f"{float(order):.4e}"
        lines.append(
            f"| {name} | {level} | {order_s} | "
            f"{kernel if len(kernel) <= 12 else 'huge'} | "
            f"{stab if len(stab) <= 12 else 'huge'} | "
            f"{rigid} | {base} | {rigid / base:.2f} |"
        )

    lines += [
        "",
        "The section group is the full level-$(n-1)$ group in every",
        "row. The rigid stabilizer of a level-1 vertex is maximal:",
        "for the two 648 groups it is all of $G_2$ at level 3 and all",
        "of $G_3$ at level 4, and for `auto_002498` it is all of",
        "$\\mathrm{Aut}_2$ and $\\mathrm{Aut}_3$. The groups are",
        "level-transitive on the three top blocks, so the same order",
        "holds at all three vertices.",
        "",
        "This is the strongest possible branch check. The previous",
        "report could only verify the level-2 condition with rigid",
        "orders $3,3,3$ and $6,6,6$. The wall is now gone two levels",
        "further.",
        "",
        "## 4. The spectral profile and the q coincidence",
        "",
        "| level | q | gap | g | $\\alpha$ actual | $\\alpha$ full | q-$\\alpha$ | q<=g |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for level, q, gap, g, actual, bench, qa, qb, qle in spectral_rows:
        actual_s = f"{actual:.6f}" if actual is not None else "open"
        qa_s = f"{qa:+.5f}" if qa is not None else "open"
        lines.append(
            f"| {level} | {q:.4f} | {gap:.4f} | {g:.4f} | "
            f"{actual_s} | {bench:.6f} | {qa_s} | "
            f"{'yes' if qle else 'no'} |"
        )

    lines += [
        "",
        "The q-alpha comparison is exact only at levels 2 and 3,",
        "where the level group is the full group. At level 2 the",
        "difference is $-0.0455$. At level 3 it is $+0.0003$. The",
        "near equality at level 3 is a coincidence of that level,",
        "not a law. At levels 4 to 6 the actual $\\alpha$ is open,",
        "so the benchmark column is shown for reference only.",
        "",
        "The strong condition $q\\le g$ holds at all five measured",
        "levels. The gap exponent decreases from 0.671 to 0.497. The",
        "exact level-2 margins are $\\delta = 0.8578$ and $\\delta_g",
        "= 1.1425$ with $\\iota = 0.9033$. The extension information",
        "beyond level 2 is not computed because the extension action",
        "enumerates the kernel, whose order is already 2.18e9 at",
        "level 3.",
        "",
        "## 5. What is resolved and what remains",
        "",
        "Resolved:",
        "",
        "* Exact class numbers and $\\alpha$ for the full ternary",
        "  level tower at every level, with limit 0.286963.",
        "* Exact classes and $\\alpha$ for `auto_002498` through",
        "  level 3, and its exact index 2 at level 4.",
        "* Maximal rigid stabilizers at levels 3 and 4 for all",
        "  three channel groups.",
        "* q and gap for `auto_002498` to level 6, with $q\\le g$",
        "  at every level.",
        "",
        "Open:",
        "",
        "* The class number of the level-4 index-2 subgroup.",
        "* The level-3 and level-4 class numbers of the 648 sibling",
        "  and Hanoi3.",
        "* The extension information $\\iota$ beyond level 2.",
        "* Finite presentability of the 648 sibling and the dense",
        "  subgroup.",
        "* Conjugacy growth of all three.",
        "",
        "## 6. What this changes for the theory",
        "",
        "* The class-number wall is broken for the maximal tower",
        "  and for the dense subgroup through level 3. It is not",
        "  broken for the 648 sibling.",
        "* The branch wall is fully broken at levels 3 and 4. The",
        "  branch axis is no longer a constraint on the channel",
        "  class.",
        "* The q-$\\alpha$ coincidence is demoted. q is not a proxy",
        "  for $\\alpha$, and the level-3 agreement should not be",
        "  used as evidence for a law.",
        "* The resolver now has one exact tower on the class axis",
        "  and one maximal branch check on the structure axis. The",
        "  finitely generated group remains class-open beyond level",
        "  3, and the 648 sibling remains the best finite-presentation",
        "  target.",
        "",
        "Tables: `full_tree_resolver_levels`,",
        "`full_tree_resolver_rigid`, `full_tree_resolver_spectral`,",
        "`full_tree_resolver_validation` and",
        "`full_tree_resolver_summary`.",
    ]
    (DATA / "FULL_TREE_RESOLVER.md").write_text("\n".join(lines) + "\n")
    print(
        f"full_tree_resolver: {len(levels)} levels, "
        f"{len(RIGID)} rigid rows, {len(SPECTRAL)} spectral rows, "
        f"alpha_limit={alpha_limit:.6f}"
    )


if __name__ == "__main__":
    main()
