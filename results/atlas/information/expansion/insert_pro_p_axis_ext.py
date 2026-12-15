#!/usr/bin/env python3
"""Insert the extended pro-p axis rows and verify the stored ones."""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parent / "data" / "atlas_extended.sqlite"
LOG = HERE / "pro_p_axis_ext.log"
SOURCE = "pro_p_axis_ext_20261213"


def parse():
    rows = []
    for line in LOG.read_text().splitlines():
        if not line.startswith("PAX\t"):
            continue
        p = line.split("\t")
        rows.append(
            {
                "route": p[1],
                "p": int(p[2]),
                "n": int(p[3]),
                "m": int(p[4]),
                "order": int(float(p[5])),
                "classes": int(float(p[6])),
                "alpha": float(p[7]),
                "q": float(p[8]),
                "derived": int(float(p[9])),
                "iota": float(p[10]),
            }
        )
    return rows


def main():
    rows = parse()
    con = sqlite3.connect(str(DB))
    cur = con.cursor()
    inserted = 0
    verified = 0
    mism = []
    for r in rows:
        old = cur.execute(
            "SELECT q, iota FROM pro_p_axes WHERE route=? AND p=? AND n=? AND m=?",
            (r["route"], r["p"], r["n"], r["m"]),
        ).fetchone()
        if old is None:
            cur.execute(
                """
                INSERT INTO pro_p_axes(
                  route,p,n,m,ord,classes,alpha,q,derived,iota,source)
                VALUES (?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    r["route"], r["p"], r["n"], r["m"], r["order"],
                    r["classes"], r["alpha"], r["q"], r["derived"],
                    r["iota"], SOURCE,
                ),
            )
            inserted += 1
        elif abs(old[0] - r["q"]) < 1e-9 and abs(old[1] - r["iota"]) < 1e-9:
            verified += 1
        else:
            mism.append((r, old))
    con.commit()
    total = cur.execute("SELECT COUNT(*) FROM pro_p_axes").fetchone()[0]
    con.close()
    print(f"parsed {len(rows)}, inserted {inserted}, verified {verified}, "
          f"mismatches {len(mism)}, table rows {total}")
    for r, old in mism:
        print("MISMATCH", r["route"], r["p"], r["n"], r["m"],
              "stored", old, "new", (r["q"], r["iota"]))


if __name__ == "__main__":
    main()
