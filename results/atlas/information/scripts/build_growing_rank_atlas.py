#!/usr/bin/env python3
"""Add the fixed-generating-set growing-rank three-axis data to the atlas."""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def main():
    con = sqlite3.connect(DB)
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS growing_rank_axis (
          name TEXT,
          n INTEGER,
          n_vertices INTEGER,
          generators INTEGER,
          m2 REAL,
          entropy_bits REAL,
          heat_capacity REAL,
          kubo_mori_bits REAL,
          class_number TEXT,
          order_log2 REAL,
          alpha REAL,
          extension_Ialpha REAL,
          extension_split INTEGER,
          PRIMARY KEY (name, n)
        )
        """
    )
    rows = []
    with (DATA / "growing_rank_axis.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            def f(key):
                v = r.get(key, "")
                return None if v in ("", "None") else float(v)

            rows.append(
                (
                    r["name"],
                    int(r["n"]),
                    int(r["N"]),
                    int(r["generators"]),
                    f("m2"),
                    f("entropy_bits"),
                    f("heat_capacity"),
                    f("kubo_mori_bits"),
                    r["class_number"],
                    f("order_log2"),
                    f("alpha"),
                    f("extension_Ialpha"),
                    int(r["extension_split"]),
                )
            )
    con.executemany(
        "INSERT OR REPLACE INTO growing_rank_axis VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
        rows,
    )
    con.execute("DROP VIEW IF EXISTS v_growing_rank_axis")
    con.execute(
        "CREATE VIEW v_growing_rank_axis AS "
        "SELECT * FROM growing_rank_axis ORDER BY n"
    )
    con.commit()
    con.close()
    print("growing_rank_axis:", len(rows))


if __name__ == "__main__":
    main()
