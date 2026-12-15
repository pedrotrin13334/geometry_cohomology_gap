#!/usr/bin/env python3
"""Insert the level-4 V6(A6) axis row, the Bishop-Schesler G-trivial
level 4, into the atlas."""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parent / "data" / "atlas_extended.sqlite"

d = 6
log2_360 = math.log2(360)
order_log2 = (1 + d + d * d + d ** 3) * log2_360
ext_log2 = (1 + d + d * d) * log2_360

line = next(
    l for l in (HERE / "level4_v6.log").read_text().splitlines()
    if l.startswith("V6L4CLASS\t")
)
parts = line.split("\t")
k3_log2 = float(parts[5])
k4_log2 = float(parts[6])

lines = (HERE / "level4_gibbs.tsv").read_text().splitlines()
hdr = lines[0].split("\t")
idx = {h: i for i, h in enumerate(hdr)}
q = m2 = H = None
for l in lines[1:]:
    p = l.split("\t")
    if len(p) < len(hdr):
        continue
    if p[idx["weight"]] == "uniform":
        q = float(p[idx["heat_capacity"]])
        m2 = float(p[idx["m2"]])
    elif p[idx["weight"]] == "skew":
        H = float(p[idx["entropy_bits"]])

alpha = k4_log2 / order_log2
iota = ext_log2 / order_log2
index = math.sqrt(alpha * alpha + iota * iota + q * q)

con = sqlite3.connect(str(DB))
cur = con.cursor()
cur.execute(
    """
    INSERT OR REPLACE INTO campaign_bits(
      name,tier,tier_label,n,class_information,class_negentropy,
      extension_information,gibbs_information,total_bits,alpha,iota,
      heat_capacity,information_index,status)
    VALUES ('V6_A_min',8,'V_d(G) towers',4,?,?,?,?,NULL,?,?,?,?,'complete')
    """,
    (k4_log2, None, ext_log2, H, alpha, iota, q, index),
)
cur.execute(
    """
    INSERT OR REPLACE INTO tree_axis(
      name,n,cloud_alpha,class_information,class_entropy,log2_order,
      extension_Ialpha,extension_Ialpha_full,iota,extension_Ialpha_out,
      extension_kernel,gibbs_skew_entropy,gibbs_m2,heat_capacity,
      kubo_mori_bits)
    VALUES ('V6_A_min',4,?,?,NULL,?,?,NULL,?,?,NULL,?,?,?,NULL)
    """,
    (alpha, k4_log2, order_log2, ext_log2, iota, ext_log2, H, m2, q),
)
rows = cur.execute(
    """
    SELECT alpha, iota, heat_capacity, information_index
    FROM campaign_bits WHERE name='V6_A_min'
    """
).fetchall()
cur.execute(
    """
    UPDATE campaign_family
    SET levels=?, first_n=2, last_n=4, max_alpha=?, max_iota=?,
        max_q=?, max_index=?
    WHERE name='V6_A_min'
    """,
    (
        len(rows),
        max(r[0] for r in rows),
        max(r[1] for r in rows),
        max(r[2] for r in rows),
        max(r[3] for r in rows),
    ),
)
con.commit()
complete = cur.execute(
    """
    SELECT COUNT(*) FROM campaign_bits
    WHERE alpha IS NOT NULL AND iota IS NOT NULL
      AND heat_capacity IS NOT NULL
    """
).fetchone()[0]
con.close()
print(f"level4 inserted: alpha={alpha:.9f} iota={iota:.9f} q={q:.9f} "
      f"index={index:.9f} k4_log2={k4_log2:.6f}")
print(f"complete points {complete}")
