#!/usr/bin/env python3
"""Record the complexity bounds and the atlas limits."""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

ROWS = [
    ("CentralizerSpectrum", "polynomial in |G|", "O(|G|)", "none",
     "|G| <= 200000 in the campaign",
     "class representatives only, no element enumeration in the spectrum"),
    ("CloudDistanceMatrix", "O(|G|^2)", "O(|G|^2)", "none",
     "small groups only",
     "dense distance matrix"),
    ("ExtensionProfile", "O(|N|^(|Q|-1) |Q|^2)", "O(|E|^2)",
     "small instances", "reference implementation",
     "materializes normalized sections"),
    ("SectionProfileC", "O(L (|Q|-1)^2)", "O(|E|^2 + |Q|^2 + |E|)",
     "|E| <= 4096", "L <= 100000000 sections",
     "L = min(limit, |N|^(|Q|-1)), histogram adds O(|E|) memory"),
    ("GibbsBarcodeC", "O(g N^2 log(1/eps) + E log E)", "O(N^2)",
     "N <= 1024", "binary levels up to 10",
     "dense matrix exponential and Kruskal"),
    ("OrbitalRank", "O(|G| |X|^2)", "O(|X|^2)", "none",
     "|X| <= 1024", "orbits on pairs"),
    ("ColoredBettiNumbers", "O(|gens| |X| + E log E)", "O(|X|^2)",
     "none", "|X| <= 1024", "colored Schreier edges"),
    ("NottinghamClassNumber", "exponential in t", "O(p^(t-1))",
     "small p and t", "tested small parameters",
     "C enumerator over the finite quotient"),
    ("SpectralLevel", "O(N^3)", "O(N^2)", "N <= 1024",
     "binary levels up to 10", "dense symmetric eigensolver"),
    ("CampaignLevel", "polynomial in |G_n|", "O(|G_n|)",
     "|G_n| <= 200000", "86 families",
     "class spectrum, centralizer sizes and class entropy"),
]


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS complexity_bounds")
    con.execute(
        """
        CREATE TABLE complexity_bounds (
          function TEXT PRIMARY KEY,
          time_bound TEXT,
          memory_bound TEXT,
          hard_limit TEXT,
          atlas_limit TEXT,
          notes TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO complexity_bounds VALUES (?,?,?,?,?,?)", ROWS
    )
    con.commit()
    con.close()

    lines = [
        "# Complexity bounds and atlas limits",
        "",
        "The table `complexity_bounds` records the explicit bounds. The level",
        "index enters through `N = |X|^n` and `|G_n|`.",
        "",
        "| function | time | memory | hard limit | atlas limit |",
        "|---|---|---|---|---|",
    ]
    for r in ROWS:
        cells = [str(x).replace("|", "\\|") for x in r]
        lines.append(
            f"| `{cells[0]}` | {cells[1]} | {cells[2]} | {cells[3]} | {cells[4]} |"
        )
    lines += [
        "",
        "The section kernel is the only exponential enumerator. Its full",
        "section count is `|N|^(|Q|-1)`, so a complete histogram is",
        "available only for small kernels or small quotients. Basilica level",
        "3 is the largest complete case in the atlas, with 2,097,152",
        "sections and 102,760,448 cocycle values.",
        "",
        "The spectral computations are dense eigensolves and stop at 1024",
        "vertices, which is binary level 10. The campaign class and centralizer",
        "computations stop at group order 200,000, except for the fiber tower",
        "spectrum, which uses the specialized 400-point action.",
    ]
    (DATA / "COMPLEXITY.md").write_text("\n".join(lines) + "\n")
    print("complexity_bounds:", len(ROWS), "rows")


if __name__ == "__main__":
    main()
