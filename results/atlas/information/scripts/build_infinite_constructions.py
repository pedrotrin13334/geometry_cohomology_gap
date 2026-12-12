#!/usr/bin/env python3
"""Presentation-level data for the infinite constructions.

The finite-level campaign records the three axes.  This table records
the infinite groups behind the constructions, or the limits of the
finite-level families, with the presentation data that decides whether
the axes can be used at all:

    presentation type, generators, relations, deficiency,
    word growth, conjugacy growth, torsion, simplicity,
    branch property, self-similarity, three-axis status.

Unknown entries are marked as unknown.  The report groups the rows by
presentation type and links each row to the relevant atlas table.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

ROWS = [
    {
        "name": "Rattaggi Sigma",
        "nature": "product-of-trees lattice",
        "ambient": "Aut(T12) x Aut(T8)",
        "presentation": "finite",
        "generators": "10",
        "relations": "24",
        "deficiency": "-14",
        "word_growth": "exponential",
        "conjugacy_growth": "open, component data",
        "torsion": "torsion-free",
        "simple": "no",
        "branch": "no",
        "self_similar": "no",
        "three_axis": "class/components only",
        "notes": "Sigma_0 is index 4, simple, torsion-free and finitely presented.",
    },
    {
        "name": "Rattaggi Sigma_0",
        "nature": "simple product-of-trees lattice",
        "ambient": "Aut(T12) x Aut(T8)",
        "presentation": "finite",
        "generators": "3",
        "relations": "62",
        "deficiency": "-59",
        "word_growth": "exponential",
        "conjugacy_growth": "open, component data",
        "torsion": "torsion-free",
        "simple": "yes",
        "branch": "no",
        "self_similar": "no",
        "three_axis": "class/components only",
        "notes": "Total relation length 4866. Simple, torsion-free, finitely presented.",
    },
    {
        "name": "S-arithmetic Borel PU(m,A)",
        "nature": "S-arithmetic self-similar",
        "ambient": "Borel subgroup of PU(m,A)",
        "presentation": "finite, type F_n for n>=2",
        "generators": "unknown",
        "relations": "unknown",
        "deficiency": "unknown",
        "word_growth": "exponential",
        "conjugacy_growth": "exponential, q=1 classes",
        "torsion": "p-torsion",
        "simple": "no",
        "branch": "no",
        "self_similar": "yes",
        "three_axis": "asymptotic only",
        "notes": "Solvable Borel group U(m,A) rtimes Q with finite coefficients.",
    },
    {
        "name": "Lamplighter C_p wr Z",
        "nature": "lamplighter",
        "ambient": "wreath product",
        "presentation": "finite",
        "generators": "2",
        "relations": "2",
        "deficiency": "0",
        "word_growth": "exponential",
        "conjugacy_growth": "exponential",
        "torsion": "p-torsion",
        "simple": "no",
        "branch": "no",
        "self_similar": "yes",
        "three_axis": "asymptotic only",
        "notes": "Polynomial distortion by Davis-Olshanskii.",
    },
    {
        "name": "Baumslag group",
        "nature": "metabelian",
        "ambient": "finitely presented metabelian",
        "presentation": "finite",
        "generators": "3",
        "relations": "3",
        "deficiency": "0",
        "word_growth": "exponential",
        "conjugacy_growth": "exponential",
        "torsion": "torsion-free",
        "simple": "no",
        "branch": "no",
        "self_similar": "unknown",
        "three_axis": "not computed",
        "notes": "Contains Z wr Z with at least exponential distortion.",
    },
    {
        "name": "Houghton H_n, n>=3",
        "nature": "Houghton group",
        "ambient": "eventual translations of n rays",
        "presentation": "finite for n>=3",
        "generators": "unknown",
        "relations": "unknown",
        "deficiency": "unknown",
        "word_growth": "exponential",
        "conjugacy_growth": "unknown",
        "torsion": "torsion-free",
        "simple": "no",
        "branch": "no",
        "self_similar": "no",
        "three_axis": "not computed",
        "notes": "H_3 is finitely presented and of type F_{n-1}.",
    },
    {
        "name": "Thompson F",
        "nature": "Thompson group",
        "ambient": "piecewise linear homeomorphisms",
        "presentation": "finite",
        "generators": "2",
        "relations": "2",
        "deficiency": "0",
        "word_growth": "exponential",
        "conjugacy_growth": "exponential",
        "torsion": "torsion-free",
        "simple": "no",
        "branch": "no",
        "self_similar": "no",
        "three_axis": "not computed",
        "notes": "Contains Z wr Z undistorted by Cleary.",
    },
    {
        "name": "Free group F_2",
        "nature": "free group",
        "ambient": "rank 2 free group",
        "presentation": "finite",
        "generators": "2",
        "relations": "0",
        "deficiency": "2",
        "word_growth": "exponential",
        "conjugacy_growth": "exponential",
        "torsion": "torsion-free",
        "simple": "no",
        "branch": "no",
        "self_similar": "unknown",
        "three_axis": "not computed",
        "notes": "Class-rich baseline. Conjugacy classes are cyclic words.",
    },
    {
        "name": "BS(1,2)",
        "nature": "Baumslag-Solitar",
        "ambient": "metabelian",
        "presentation": "finite",
        "generators": "2",
        "relations": "1",
        "deficiency": "1",
        "word_growth": "exponential",
        "conjugacy_growth": "exponential",
        "torsion": "torsion-free",
        "simple": "no",
        "branch": "no",
        "self_similar": "yes",
        "three_axis": "not computed",
        "notes": "Simplest finitely presented exponential-growth metabelian group.",
    },
    {
        "name": "Heisenberg group",
        "nature": "nilpotent",
        "ambient": "3-dimensional Heisenberg",
        "presentation": "finite",
        "generators": "3",
        "relations": "3",
        "deficiency": "0",
        "word_growth": "polynomial",
        "conjugacy_growth": "polynomial",
        "torsion": "torsion-free",
        "simple": "no",
        "branch": "no",
        "self_similar": "unknown",
        "three_axis": "not computed",
        "notes": "Polynomial-growth contrast with a small class count.",
    },
    {
        "name": "HNN stationary ansatz",
        "nature": "HNN limit",
        "ambient": "ascending HNN extension",
        "presentation": "finite at each stage, limit open",
        "generators": "3",
        "relations": "2",
        "deficiency": "1",
        "word_growth": "unknown, stages collapse",
        "conjugacy_growth": "unknown",
        "torsion": "unknown",
        "simple": "no",
        "branch": "no",
        "self_similar": "no",
        "three_axis": "not computed",
        "notes": "167 stage-2 candidates, all trivial.",
    },
    {
        "name": "HNN fixed target",
        "nature": "HNN limit",
        "ambient": "fixed-target HNN ansatz",
        "presentation": "finite at each stage, limit open",
        "generators": "3",
        "relations": "2",
        "deficiency": "1",
        "word_growth": "unknown",
        "conjugacy_growth": "unknown",
        "torsion": "unknown",
        "simple": "no",
        "branch": "no",
        "self_similar": "no",
        "three_axis": "not computed",
        "notes": "99 unresolved groups, no finite quotients to the tested simple groups.",
    },
    {
        "name": "Grigorchuk group",
        "nature": "branch group",
        "ambient": "automorphisms of binary tree",
        "presentation": "finite L-presentation",
        "generators": "4 (a,b,c,d)",
        "relations": "finite L-presentation",
        "deficiency": "infinite",
        "word_growth": "intermediate",
        "conjugacy_growth": "exponential, lower bounds",
        "torsion": "2-group",
        "simple": "no, just infinite",
        "branch": "yes",
        "self_similar": "yes",
        "three_axis": "complete levels 2-5",
        "notes": "Not finitely presented.",
    },
    {
        "name": "Hanoi towers group",
        "nature": "branch group",
        "ambient": "automorphisms of ternary tree",
        "presentation": "finite L-presentation",
        "generators": "3",
        "relations": "finite L-presentation",
        "deficiency": "infinite",
        "word_growth": "exponential",
        "conjugacy_growth": "unknown",
        "torsion": "2-torsion",
        "simple": "no",
        "branch": "yes",
        "self_similar": "yes",
        "three_axis": "one level",
        "notes": "Not finitely presented.",
    },
    {
        "name": "Gupta-Sidki 3-group",
        "nature": "branch group",
        "ambient": "automorphisms of ternary tree",
        "presentation": "finite L-presentation",
        "generators": "2",
        "relations": "finite L-presentation",
        "deficiency": "infinite",
        "word_growth": "exponential",
        "conjugacy_growth": "unknown",
        "torsion": "3-group",
        "simple": "no",
        "branch": "yes",
        "self_similar": "yes",
        "three_axis": "two levels",
        "notes": "Not finitely presented.",
    },
    {
        "name": "Alternating tower",
        "nature": "self-similar wreath tower",
        "ambient": "iterated wreath product",
        "presentation": "finite L-presentation",
        "generators": "finite at each level",
        "relations": "infinite",
        "deficiency": "infinite",
        "word_growth": "exponential",
        "conjugacy_growth": "exponential, necklace",
        "torsion": "yes",
        "simple": "no",
        "branch": "yes",
        "self_similar": "yes",
        "three_axis": "A4/A5/A6 levels",
        "notes": "Necklace defect is linear in the word length.",
    },
    {
        "name": "PSL hybrid tower",
        "nature": "self-similar wreath tower",
        "ambient": "iterated wreath product of PSL(2,q)",
        "presentation": "finite L-presentation",
        "generators": "finite at each level",
        "relations": "infinite",
        "deficiency": "infinite",
        "word_growth": "exponential",
        "conjugacy_growth": "twist fails, exponential expected",
        "torsion": "yes",
        "simple": "no",
        "branch": "yes",
        "self_similar": "yes",
        "three_axis": "class data only",
        "notes": "Blocked at finite presentability, Kourovka 15.13.",
    },
    {
        "name": "Growing rank A5 wr S_n",
        "nature": "growing-rank family",
        "ambient": "finite wreath products",
        "presentation": "finite at each level",
        "generators": "grows with n",
        "relations": "finite at each level",
        "deficiency": "unknown",
        "word_growth": "exponential in the level",
        "conjugacy_growth": "not computed",
        "torsion": "yes",
        "simple": "no",
        "branch": "no, growing rank",
        "self_similar": "yes at each level",
        "three_axis": "19 complete levels",
        "notes": "The only channel-rich campaign tier.",
    },
    {
        "name": "Fiber tower",
        "nature": "self-similar fiber tower",
        "ambient": "iterated wreath product",
        "presentation": "finite at each level",
        "generators": "unknown",
        "relations": "finite at each level",
        "deficiency": "unknown",
        "word_growth": "exponential",
        "conjugacy_growth": "unknown",
        "torsion": "yes",
        "simple": "no",
        "branch": "yes",
        "self_similar": "yes",
        "three_axis": "2 levels, one partial",
        "notes": "Level-3 action on 400 points.",
    },
    {
        "name": "Burger-Mozes universal group U(sigma)",
        "nature": "universal product-of-trees group",
        "ambient": "Aut(T12) x Aut(T8)",
        "presentation": "not finitely presented",
        "generators": "infinite",
        "relations": "infinite",
        "deficiency": "infinite",
        "word_growth": "exponential",
        "conjugacy_growth": "unknown",
        "torsion": "lattice torsion-free",
        "simple": "no",
        "branch": "no",
        "self_similar": "no",
        "three_axis": "not computed",
        "notes": "The lattice Sigma is finitely presented; the universal group is not.",
    },
]


def main():
    columns = list(ROWS[0].keys())
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS infinite_constructions")
    con.execute(
        """
        CREATE TABLE infinite_constructions (
          name TEXT PRIMARY KEY,
          nature TEXT,
          ambient TEXT,
          presentation TEXT,
          generators TEXT,
          relations TEXT,
          deficiency TEXT,
          word_growth TEXT,
          conjugacy_growth TEXT,
          torsion TEXT,
          simple TEXT,
          branch TEXT,
          self_similar TEXT,
          three_axis TEXT,
          notes TEXT
        )
        """
    )
    con.executemany(
        f"INSERT INTO infinite_constructions VALUES ({','.join(['?'] * len(columns))})",
        [tuple(r[c] for c in columns) for r in ROWS],
    )
    con.commit()
    con.close()

    finite = [
        r for r in ROWS
        if r["presentation"] == "finite"
        or r["presentation"].startswith("finite,")
        or r["presentation"].startswith("finite for")
    ]
    lpresented = [r for r in ROWS if "L-presentation" in r["presentation"]]
    open_rows = [
        r for r in ROWS
        if r["presentation"] in ("not finitely presented",)
        or "limit open" in r["presentation"]
    ]
    finite_level = [
        r for r in ROWS if r["presentation"] == "finite at each level"
    ]

    lines = [
        "# Infinite constructions and presentation-level data",
        "",
        "The finite-level campaign records the three axes. This table",
        "records the infinite groups behind the constructions, or the",
        "limits of the finite-level families, with the presentation data",
        "that decides whether the axes can be used at all.",
        "",
        "## Coverage",
        "",
        f"* {len(ROWS)} infinite constructions or limits.",
        f"* {len(finite)} finitely presented, "
        f"{sum(1 for r in finite if r['generators'] != 'unknown')} with "
        "explicit generator/relation data.",
        f"* {len(lpresented)} with a finite L-presentation.",
        f"* {len(finite_level)} finite-level families.",
        f"* {len(open_rows)} with an open or non-finitely-presented limit.",
        "",
        "## The table",
        "",
        "| construction | nature | presentation | generators | relations | deficiency | word growth | conjugacy growth | torsion | simple | branch | self-similar | axes |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in ROWS:
        lines.append(
            f"| {r['name']} | {r['nature']} | {r['presentation']} | "
            f"{r['generators']} | {r['relations']} | {r['deficiency']} | "
            f"{r['word_growth']} | {r['conjugacy_growth']} | "
            f"{r['torsion']} | {r['simple']} | {r['branch']} | "
            f"{r['self_similar']} | {r['three_axis']} |"
        )

    lines += [
        "",
        "## By presentation type",
        "",
        "### Finite presentations",
        "",
    ]
    for r in finite:
        rel_word = "relation" if r["relations"] == "1" else "relations"
        lines.append(
            f"* {r['name']}: {r['generators']} generators, "
            f"{r['relations']} {rel_word}, deficiency {r['deficiency']}. "
            f"{r['notes']}"
        )
    lines += [
        "",
        "### Finite L-presentations",
        "",
    ]
    for r in lpresented:
        lines.append(
            f"* {r['name']}: {r['generators']} generators, "
            f"{r['relations']}. {r['notes']}"
        )
    lines += [
        "",
        "### Finite-level families",
        "",
    ]
    for r in finite_level:
        lines.append(
            f"* {r['name']}: {r['generators']}, {r['relations']}. "
            f"{r['notes']}"
        )
    lines += [
        "",
        "### Open or non-finitely-presented limits",
        "",
    ]
    for r in open_rows:
        lines.append(f"* {r['name']}: {r['notes']}")

    lines += [
        "",
        "## What the presentation layer adds",
        "",
        "* The axis atlas measures finite levels. The infinite group can",
        "  be finitely presented, have a finite L-presentation, or have no",
        "  finite presentation at all. The three-axis data is only",
        "  meaningful as a construction if the limit exists in the",
        "  intended presentation class.",
        "* The finite-presentation rows are the ones where the word",
        "  metric and the class-growth question are well posed at the",
        "  level of the whole group. The L-presentation rows are the",
        "  branch and self-similar families, where the finite levels are",
        "  meaningful but the limit is infinitely presented.",
        "* The open rows are the HNN limits and the universal",
        "  product-of-trees group. Their presentation class is not",
        "  settled.",
        "* The growing-rank family is finite at every level but has no",
        "  finitely generated infinite limit. It is a sequence, not an",
        "  infinite group.",
        "",
        "The table is `infinite_constructions`.",
    ]
    (DATA / "INFINITE_CONSTRUCTIONS.md").write_text("\n".join(lines) + "\n")
    print(f"infinite_constructions: {len(ROWS)} rows")


if __name__ == "__main__":
    main()
