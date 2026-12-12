#!/usr/bin/env python3
"""Record the four classical Chevalley families.

The families PSL_n(q), PSU_n(q), PSp_2n(q) and PSO_n(q), with q fixed
and n growing, share the same proof route:

H1. Curtis-Tits presentation. The embedding adds a bounded number of
simple roots.
H2. Simple local groups for large n.
H3. q-partition defect. Each generator acts on a 2-dimensional
subspace, so the defect is at most 2L.
H4. Root element highest-level detection.
H5. Transitive action on the projective or polar space.

Each family passes the finite-presentation and defect checks, but the
shared-shift cost makes the defect linear in word length. The necklace
count is exponential, so the families are not counterexamples.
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
            "PSL_n(q)",
            "A_(n-1)",
            "adds one simple root",
            "Curtis-Tits",
            "simple",
            "q-partition, defect at most 2L",
            "root element",
            "projective space",
            "not proved, necklace step fails",
        ),
        (
            "PSU_n(q)",
            "^2A_(n-1)",
            "adds one or two roots",
            "Curtis-Tits",
            "simple for large n",
            "q-partition, defect at most 2L",
            "root element",
            "polar space",
            "not proved, necklace step fails",
        ),
        (
            "PSp_2n(q)",
            "C_n",
            "adds one simple root",
            "Curtis-Tits",
            "simple for n >= 2",
            "q-partition, defect at most 2L",
            "root element",
            "polar space",
            "not proved, necklace step fails",
        ),
        (
            "PSO_n(q)",
            "B_n or D_n",
            "adds one or two roots",
            "Curtis-Tits",
            "simple for large n",
            "q-partition, defect at most 2L",
            "root element",
            "polar space",
            "not proved, necklace step fails",
        ),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS classical_families")
    con.execute(
        """
        CREATE TABLE classical_families (
          family TEXT PRIMARY KEY,
          root_system TEXT,
          embedding TEXT,
          presentation TEXT,
          H2 TEXT,
          H3 TEXT,
          H4 TEXT,
          H5 TEXT,
          status TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO classical_families VALUES (?,?,?,?,?,?,?,?,?)", rows
    )
    con.commit()
    con.close()

    lines = [
        "# Classical Chevalley families",
        "",
        "The four classical families share the same proof route.",
        "",
        "| family | root system | embedding | H2 | H3 | H4 | H5 | status |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for family, roots, emb, pres, h2, h3, h4, h5, status in rows:
        lines.append(
            f"| {family} | {roots} | {emb} | {h2} | {h3} | {h4} | {h5} | {status} |"
        )
    lines += [
        "",
        "H1 is the Curtis-Tits presentation in every case. The embedding",
        "adds a bounded number of simple roots: one for `PSL` and `PSp`,",
        "one or two for `PSU` and `PSO`.",
        "",
        "H3 is uniform. Each root or torus generator acts on a",
        "2-dimensional subspace, so it changes the q-partition defect by",
        "at most 2. A word of length `L` has defect at most `2L`, and the",
        "number of q-coloured partitions of defect at most `2L` is",
        "`e^(O(sqrt L))`.",
        "",
        "## Status",
        "",
        "Each of `PSL_n(q)`, `PSU_n(q)`, `PSp_2n(q)` and `PSO_n(q)`,",
        "with `q` fixed and `n` growing, has the finite-presentation and",
        "defect structure. The Guba-Sapir counterexample claim is false:",
        "the shared-shift cost makes the defect linear in word length",
        "and the necklace count exponential.",
        "",
        "The higher transitivity on the projective or polar space does",
        "not remove the positional freedom of the necklace.",
        "",
        "The table is `classical_families`.",
    ]
    (DATA / "CLASSICAL_FAMILIES.md").write_text("\n".join(lines) + "\n")
    print("classical_families:", len(rows), "families")


if __name__ == "__main__":
    main()
