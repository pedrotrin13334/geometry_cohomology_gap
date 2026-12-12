#!/usr/bin/env python3
"""Record what is missing for the HNN-limit groups to be counterexamples.

The 99 unresolved stage-2 groups are not the counterexample. They are
truncations of a stationary L-presentation. A counterexample needs five
theorems about the limit N and the semidirect product G = N rtimes Z^d.

T1. Infinity. The limit N is infinite. The stage-2 groups are not yet
    known to be infinite. A small cancellation or normal form argument is
    missing.

T2. Two classes. N has two conjugacy classes, or the twisted action
    n -> m n phi^k(m)^-1 has subexponentially many orbits. The
    stationary small cancellation theorem is missing. The generator
    strategy is: make every seed generator conjugate to x, show the
    shift orbits generate N, and make every nonidentity power of x
    conjugate to x. Then every word is conjugate to x.

T3. Finite presentation. G is finitely presented. The L-presentation
    machinery gives the template. The shifts must be injective, commute,
    and preserve the relations.

T4. Exponential word growth. G has exponential growth. A free
    subsemigroup or the growth of the ascending HNN extension is needed.

T5. Subexponential class growth. Follows from T2 and the twisted orbit
    count. The orbit bound is open.

T1 and T2 are the core missing inputs. T3 and T4 have templates. T5 is
conditional on T2.

If T1 and T2 hold for a finite presentation, the finite presentation is
itself an infinite two-class group, which solves a well-known open
problem. The semidirect product would then be a Guba-Sapir
counterexample.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def main():
    rows = [
        (
            "T1 infinity",
            "open",
            "The limit N is infinite. The stage-2 groups are not yet "
            "known to be infinite. A small cancellation or normal form "
            "argument is missing.",
        ),
        (
            "T2 two classes",
            "open",
            "N has two conjugacy classes, or the twisted action has "
            "subexponentially many orbits. The stationary small "
            "cancellation theorem is missing.",
        ),
        (
            "T2 generator strategy",
            "necessary but not sufficient",
            "The shift orbit of the seed a is conjugate to x. But t_n "
            "is a word in x and a_n, and products of conjugates of x are "
            "not automatically conjugate to x.",
        ),
        (
            "product obstruction",
            "core difficulty",
            "Two conjugates of x generate a free group of rank 2 in "
            "general, and that free group has exponentially many classes. "
            "Generator conjugacy does not imply the subgroup is "
            "two-class.",
        ),
        (
            "covering problem",
            "core difficulty",
            "A finite seed set under one shift does not cover all words. "
            "Osin's iteration uses a sequence of stable letters, one for "
            "each element it makes conjugate. The stationary shift has "
            "to bridge this gap, and no such theorem is known.",
        ),
        (
            "T3 finite presentation",
            "template available",
            "G = N rtimes Z^d is finitely presented by the L-presentation "
            "template. The shifts must be injective, commute, and "
            "preserve the relations.",
        ),
        (
            "T4 exponential growth",
            "method available",
            "A free subsemigroup or the growth of the ascending HNN "
            "extension gives exponential word growth.",
        ),
        (
            "T5 class growth",
            "conditional on T2",
            "If N has two classes and the twisted action is transitive "
            "for each exponent k, the class growth is polynomial. The "
            "orbit bound is open.",
        ),
        (
            "consequence",
            "major",
            "If T1 and T2 hold for a finite presentation, the finite "
            "presentation is itself an infinite two-class group. This "
            "solves a well-known open problem.",
        ),
        (
            "status",
            "two core gaps",
            "T1 and T2 are the core missing inputs. T3 and T4 have "
            "templates. T5 is conditional on T2.",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS counterexample_certificate")
    con.execute(
        """
        CREATE TABLE counterexample_certificate (
          item TEXT PRIMARY KEY,
          status TEXT,
          note TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO counterexample_certificate VALUES (?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# What is missing for the HNN-limit groups to be counterexamples",
        "",
        "The 99 unresolved stage-2 groups are not the counterexample.",
        "They are truncations of a stationary L-presentation. A",
        "counterexample needs five theorems about the limit `N` and the",
        "semidirect product `G = N rtimes Z^d`.",
        "",
        "## T1. Infinity",
        "",
        "The limit `N` is infinite. The stage-2 groups are not yet known",
        "to be infinite. A small cancellation or normal form argument is",
        "missing.",
        "",
        "## T2. Two classes",
        "",
        "`N` has two conjugacy classes, or the twisted action",
        "`n -> m n phi^k(m)^-1` has subexponentially many orbits. The",
        "stationary small cancellation theorem is missing.",
        "",
        "The generator strategy: make every seed generator conjugate to",
        "`x`, show the shift orbits generate `N`, and make every",
        "nonidentity power of `x` conjugate to `x`. Then every word is",
        "conjugate to a power of `x`, and every nonidentity power is",
        "conjugate to `x`. So every element is conjugate to `x`.",
        "",
        "This strategy is necessary but not sufficient. The shift orbit",
        "of the seed `a` is conjugate to `x`. But the shift orbit of the",
        "stable letter is a word in `x` and the shift orbit of `a`, and",
        "products of conjugates of `x` are not automatically conjugate",
        "to `x`. Two conjugates of `x` generate a free group of rank 2",
        "in general, and that free group has exponentially many",
        "classes.",
        "",
        "A finite seed set under one shift also does not cover all",
        "words. Osin's iteration uses a sequence of stable letters, one",
        "for each element it makes conjugate. The stationary shift has",
        "to bridge this gap, and no such theorem is known.",
        "",
        "## T3. Finite presentation",
        "",
        "`G = N rtimes Z^d` is finitely presented. The L-presentation",
        "template gives the finite presentation. The shifts must be",
        "injective, commute, and preserve the relations.",
        "",
        "## T4. Exponential word growth",
        "",
        "`G` has exponential word growth. A free subsemigroup or the",
        "growth of the ascending HNN extension gives the proof.",
        "",
        "## T5. Subexponential class growth",
        "",
        "If `N` has two classes and the twisted action is transitive for",
        "each exponent `k`, the class growth is polynomial. The orbit",
        "bound is open.",
        "",
        "## The consequence",
        "",
        "If T1 and T2 hold for a finite presentation, the finite",
        "presentation is itself an infinite two-class group. This solves",
        "a well-known open problem. The semidirect product would then be",
        "a Guba-Sapir counterexample.",
        "",
        "The table is `counterexample_certificate`.",
    ]
    (DATA / "CERTIFICATE.md").write_text("\n".join(lines) + "\n")
    print("counterexample_certificate:", len(rows), "rows")


if __name__ == "__main__":
    main()
