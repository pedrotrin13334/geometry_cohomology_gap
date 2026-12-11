#!/usr/bin/env python3
"""Renyi-2 cloud coordinate and bits vector for the campaign."""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def parse_spectrum(s):
    out = []
    for part in s.split(";"):
        if not part:
            continue
        c, m = part.split(":")
        out.append((int(c), int(m)))
    return out


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    rows = list(
        con.execute(
            """
            SELECT cb.name, cb.tier, cb.tier_label, cb.n,
                   cb.class_information, cb.extension_information,
                   cb.gibbs_information, cb.total_bits,
                   l.spectrum
            FROM campaign_bits cb
            JOIN presentation p ON p.name = CASE cb.name WHEN 'grigorchuk' THEN 'grig012' ELSE cb.name END
            JOIN level l ON l.presentation_id = p.id AND l.n = cb.n
            WHERE cb.total_bits IS NOT NULL
            """
        )
    )
    out = []
    for r in rows:
        spec = parse_spectrum(r["spectrum"])
        N = sum(m for c, m in spec)
        if N == 0:
            continue
        S = sum(m / (c * N) for c, m in spec)
        if S <= 0:
            continue
        H2 = -math.log2(S)
        k = 2 ** r["class_information"]
        neg2 = max(r["class_information"] - H2, 0.0)
        gH2 = 4.0 / (S * S * (math.log(2) ** 2))
        total2 = neg2 + r["extension_information"] + r["gibbs_information"]
        out.append(
            (
                r["name"], r["tier"], r["tier_label"], r["n"],
                r["class_information"], H2, neg2, gH2,
                r["extension_information"], r["gibbs_information"],
                total2, r["total_bits"],
            )
        )
    con.execute("DROP TABLE IF EXISTS campaign_renyi2")
    con.execute(
        """
        CREATE TABLE campaign_renyi2 (
          name TEXT,
          tier INTEGER,
          tier_label TEXT,
          n INTEGER,
          class_information REAL,
          renyi2_entropy REAL,
          renyi2_negentropy REAL,
          renyi2_fisher REAL,
          extension_information REAL,
          gibbs_information REAL,
          total_bits_renyi2 REAL,
          total_bits_shannon REAL,
          PRIMARY KEY (name, n)
        )
        """
    )
    con.executemany(
        "INSERT INTO campaign_renyi2 VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", out
    )
    con.execute("DROP VIEW IF EXISTS v_campaign_renyi2")
    con.execute(
        "CREATE VIEW v_campaign_renyi2 AS SELECT * FROM campaign_renyi2 "
        "ORDER BY total_bits_renyi2 DESC"
    )
    con.commit()
    print("campaign_renyi2:", len(out))
    for r in sorted(out, key=lambda x: -x[10])[:12]:
        print(
            f"{r[2]:22s} {r[0]:18s} n={r[3]} H2={r[5]:.3f} "
            f"neg2={r[6]:.2f} gH2={r[7]:.1f} total2={r[10]:.2f}"
        )
    con.close()


if __name__ == "__main__":
    main()
