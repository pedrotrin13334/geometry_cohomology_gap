#!/usr/bin/env python3
"""Build the three-axis fingerprint table.

Joins the cloud coordinate (class exponent and class information), the
extension coordinate (action defect), and the Gibbs coordinate (heat
capacity, skew entropy, Kubo-Mori curvature) on the common families.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
DB = DATA / "atlas_extended.sqlite"

NAME_MAP = {
    "grigorchuk": "grig012",
    "basilica": "basilica",
    "hanoi3": "hanoi3",
    "gs3": "gs3",
    "fg": "fg",
}


def build_extension_families(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS extension_families (
          name TEXT,
          n INTEGER,
          order_n TEXT,
          order_n1 TEXT,
          kernel_order TEXT,
          I_alpha REAL,
          I_alpha_out REAL,
          PRIMARY KEY (name, n)
        )
        """
    )
    rows = []
    for path in [
        DATA / "extension_actions_families_raw.log",
        DATA / "extension_actions_small_raw.log",
    ]:
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            if not line.startswith("EA\t"):
                continue
            parts = line.split("\t")
            if len(parts) != 8:
                continue
            _, name, n, on, on1, ker, ia, iao = parts
            rows.append((name, int(n), on, on1, ker, float(ia), float(iao)))
    con.executemany(
        "INSERT OR REPLACE INTO extension_families VALUES (?,?,?,?,?,?,?)", rows
    )
    print("extension_families:", len(rows))


def build_tree_axis(con):
    con.execute("DROP TABLE IF EXISTS tree_axis")
    con.execute(
        """
        CREATE TABLE tree_axis AS
        SELECT
          g.name AS name,
          g.n AS n,
          COALESCE(i.alpha, d.alpha) AS cloud_alpha,
          i.class_information AS class_information,
          i.class_entropy AS class_entropy,
          i.log2_order AS log2_order,
          e.I_alpha_out AS extension_Ialpha,
          e.I_alpha AS extension_Ialpha_full,
          CASE WHEN i.log2_order > 0
               THEN e.I_alpha_out / i.log2_order ELSE NULL END AS iota,
          e.I_alpha_out AS extension_Ialpha_out,
          e.kernel_order AS extension_kernel,
          g.entropy_bits AS gibbs_skew_entropy,
          u.m2 AS gibbs_m2,
          u.heat_capacity AS heat_capacity,
          k.kubo_mori_bits AS kubo_mori_bits
        FROM gibbs_entropy g
        LEFT JOIN gibbs_entropy u
          ON u.name = g.name AND u.n = g.n AND u.weight = 'uniform'
        LEFT JOIN gibbs_entropy k
          ON k.name = g.name AND k.n = g.n AND k.weight = 'kubo_mori_uniform'
        LEFT JOIN extension_families e
          ON e.name = g.name AND e.n = g.n
        LEFT JOIN information_level i
          ON i.name = CASE g.name
               WHEN 'grigorchuk' THEN 'grig012'
               ELSE g.name
             END
             AND i.n = g.n
        LEFT JOIN deep_hubs d
          ON d.name = g.name AND d.n = g.n
        WHERE g.weight = 'skew'
        """
    )
    con.execute("DROP VIEW IF EXISTS v_tree_axis")
    con.execute("CREATE VIEW v_tree_axis AS SELECT * FROM tree_axis ORDER BY name, n")
    n = con.execute("SELECT COUNT(*) FROM tree_axis").fetchone()[0]
    print("tree_axis:", n)


def main():
    con = sqlite3.connect(DB)
    build_extension_families(con)
    build_tree_axis(con)
    con.commit()
    con.close()


if __name__ == "__main__":
    main()
