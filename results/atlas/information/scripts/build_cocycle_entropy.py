#!/usr/bin/env python3
"""Add the small-kernel cocycle entropy rows."""

from __future__ import annotations

import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS cocycle_entropy")
    con.execute(
        """
        CREATE TABLE cocycle_entropy (
          name TEXT,
          n INTEGER,
          kernel_order TEXT,
          quotient_order TEXT,
          sections INTEGER,
          min_distinct INTEGER,
          entropy_bits REAL,
          profile TEXT,
          status TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    rows = []
    path = DATA / "cocycle_entropy_raw.log"
    if path.exists():
        for line in path.read_text().splitlines():
            if not line.startswith("COC\t"):
                continue
            parts = line.split("\t")
            if len(parts) != 9:
                continue
            _, name, n, ker, q, sections, mind, H, profile = parts
            rows.append(
                (name, int(n), ker, q, int(sections), int(mind), float(H),
                 profile.strip(), "split")
            )
    con.executemany(
        "INSERT OR REPLACE INTO cocycle_entropy VALUES (?,?,?,?,?,?,?,?,?)", rows
    )
    con.execute("DROP VIEW IF EXISTS v_cocycle_entropy")
    con.execute("CREATE VIEW v_cocycle_entropy AS SELECT * FROM cocycle_entropy")
    con.commit()
    con.close()
    print("cocycle_entropy:", len(rows))


if __name__ == "__main__":
    main()
