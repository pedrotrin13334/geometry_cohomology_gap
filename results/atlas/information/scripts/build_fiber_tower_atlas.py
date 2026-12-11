#!/usr/bin/env python3
"""Add the fiber-tower level-3 profile to the campaign tables."""

from __future__ import annotations

import csv
import math
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def load_gibbs():
    rows = defaultdict(dict)
    with (DATA / "fiber_tower_gibbs.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            rows[r["name"]][r["weight"]] = r
    return rows


def main():
    con = sqlite3.connect(DB)
    gibbs = load_gibbs()
    ext = None
    for line in (DATA / "fiber_tower_extension_raw.log").read_text().splitlines():
        if line.startswith("FT\t"):
            parts = line.split("\t")
            ext = {
                "order": int(parts[1]),
                "order4": int(parts[2]),
                "kernel": int(parts[3]),
                "Ialpha": float(parts[4]),
                "IalphaOut": float(parts[5]),
            }
    rows = []
    for name, classes, tier in [
        ("fiber_tower_5gen", 1325, 6),
        ("fiber_tower_4gen", 65, 6),
    ]:
        w = gibbs[name]
        un, sk, km = w["uniform"], w["skew"], w.get("kubo_mori_uniform")
        if name == "fiber_tower_5gen" and ext:
            order = ext["order"]
            ia = ext["IalphaOut"]
        else:
            order = 28800
            ia = None
        lo = math.log2(order)
        alpha = math.log2(classes) / lo
        iota = (ia / lo) if ia is not None else None
        q = float(un["heat_capacity"])
        H = float(sk["entropy_bits"])
        m2 = float(un["m2"])
        kubo = float(km["kubo_mori_bits"]) if km and km["kubo_mori_bits"] else None
        index = math.sqrt(alpha * alpha + iota * iota + q * q) if iota is not None else None
        vol = alpha * iota * q if iota is not None else None
        rows.append({
            "name": name, "tier": tier, "tier_label": "fiber tower",
            "n": 3, "order_text": str(order), "log2_order": lo,
            "classes": classes, "alpha": alpha, "class_entropy": None,
            "expected_defect": None, "extension_Ialpha": ia, "iota": iota,
            "m2": m2, "gibbs_entropy": H, "heat_capacity": q,
            "kubo_mori_bits": kubo, "information_index": index,
            "information_volume": vol,
            "status": "complete" if index is not None else "partial",
        })
    cols = list(rows[0].keys())
    con.executemany(
        f"INSERT OR REPLACE INTO campaign_level VALUES ({','.join(['?']*len(cols))})",
        [tuple(r[c] for c in cols) for r in rows],
    )
    for r in rows:
        con.execute(
            "INSERT OR REPLACE INTO campaign_family VALUES (?,?,?,?,?,?,?,?,?,?)",
            (r["name"], r["tier"], r["tier_label"], 1, r["n"], r["n"],
             r["alpha"], r["iota"], r["heat_capacity"], r["information_index"]),
        )
    con.execute("DROP VIEW IF EXISTS v_fiber_tower")
    con.execute("CREATE VIEW v_fiber_tower AS SELECT * FROM campaign_level WHERE tier=6")
    con.execute("DROP TABLE IF EXISTS fiber_tower_extension")
    con.execute(
        """
        CREATE TABLE fiber_tower_extension (
          name TEXT PRIMARY KEY,
          group_order INTEGER,
          quotient_order INTEGER,
          kernel_order INTEGER,
          Ialpha_outer REAL,
          Ialpha_full REAL
        )
        """
    )
    if ext:
        con.execute(
            "INSERT INTO fiber_tower_extension VALUES (?,?,?,?,?,?)",
            ("fiber_tower_5gen", ext["order"], ext["order4"], ext["kernel"],
             ext["IalphaOut"], ext["Ialpha"]),
        )
    con.commit()
    con.close()
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
