#!/usr/bin/env python3
"""Add the deep-level top-hub profiles to the extended atlas."""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def parse_spectrum(s: str):
    if not s or s == "-":
        return []
    out = []
    for part in s.split(";"):
        if not part:
            continue
        c, m = part.split(":")
        out.append((int(c), int(m)))
    return out


def main():
    con = sqlite3.connect(DB)
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS deep_hubs (
          name TEXT,
          n INTEGER,
          ord TEXT,
          classes INTEGER,
          abelian TEXT,
          derived2 INTEGER,
          center INTEGER,
          spectrum TEXT,
          class_entropy REAL,
          expected_defect REAL,
          alpha REAL,
          status TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    rows = []
    for path in [DATA / "deep_hubs_raw.log", DATA / "champ_deep_raw.log",
                 DATA / "deep2_raw.log"]:
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            if not (line.startswith("DEEP\t") or line.startswith("CHAMP\t")):
                continue
            parts = line.split("\t")
            if len(parts) != 9:
                continue
            _, name, n, order, classes, abelian, d2, center, spectrum = parts
            if classes == "CAP":
                rows.append(
                    (name, int(n), order, None, None, None, None, None,
                     None, None, None, "ORDERCAP")
                )
                continue
            spec = parse_spectrum(spectrum)
            total = sum(m for c, m in spec)
            h_cl = None
            e_def = None
            if total > 0 and spec:
                h_cl = sum(m * math.log2(c) for c, m in spec) / total
                e_def = math.log2(total) - h_cl
            k = int(classes)
            N = int(order)
            alpha = math.log(k) / math.log(N) if k > 0 and N > 1 else None
            rows.append(
                (
                    name,
                    int(n),
                    order,
                    k,
                    abelian,
                    int(d2) if d2 not in ("-", "") else None,
                    int(center) if center not in ("-", "") else None,
                    spectrum,
                    h_cl,
                    e_def,
                    alpha,
                    "OK",
                )
            )
    con.executemany(
        "INSERT OR REPLACE INTO deep_hubs VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", rows
    )
    con.execute("DROP VIEW IF EXISTS v_deep_hubs")
    con.execute("CREATE VIEW v_deep_hubs AS SELECT * FROM deep_hubs ORDER BY name, n")
    con.commit()
    con.close()
    print("deep_hubs:", len(rows))


if __name__ == "__main__":
    main()