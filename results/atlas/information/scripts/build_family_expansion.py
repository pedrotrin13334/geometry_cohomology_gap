#!/usr/bin/env python3
"""Insert the 2026-12-12 family expansion from data/family_expansion.json.

The records cover the V_d(G) fixed towers for G = A_d, S_d (d=4..10)
and the regular groups D8, Q8, S3, V4, C4, the all-blocks generating-set
realizations, the growing alternating tower A_6 wr A_5, the 648 sibling,
and the standard GS(3) recursion.  The limits cover the exact fixed-tower
limit for A_d and S_d.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
SRC = DATA / "family_expansion.json"
SOURCE = "family_expansion_20261212"


def main():
    if not SRC.exists():
        print(f"missing {SRC}")
        return
    payload = json.loads(SRC.read_text())
    recs = payload["records"]
    limits = payload["limits"]
    con = sqlite3.connect(DB)
    cur = con.cursor()
    names = sorted({r["name"] for r in recs})
    marks = ",".join("?" * len(names))
    for table in ("tree_axis", "campaign_bits", "campaign_family"):
        cur.execute(f"DELETE FROM {table} WHERE name IN ({marks})", names)
    cur.execute("""CREATE TABLE IF NOT EXISTS fixed_tower_limits(
        d INTEGER, local TEXT, group_name TEXT, order2_log2 REAL,
        k2 TEXT, alpha2 REAL, k3 TEXT, alpha3 REAL, alpha_limit REAL,
        upper_alpha REAL, lower_bound_old REAL, source TEXT,
        PRIMARY KEY(d, local))""")
    cur.execute("DELETE FROM fixed_tower_limits WHERE source=?", (SOURCE,))

    by_name = {}
    for r in recs:
        by_name.setdefault(r["name"], []).append(r)
        cur.execute("""INSERT INTO tree_axis(
            name,n,cloud_alpha,class_information,class_entropy,log2_order,
            extension_Ialpha,extension_Ialpha_full,iota,extension_Ialpha_out,
            extension_kernel,gibbs_skew_entropy,gibbs_m2,heat_capacity,
            kubo_mori_bits) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (r["name"], r["n"], r["alpha"], r["class_information"], None,
             r["order_log2"], r["extension_bits"], None, r["iota"],
             r["extension_bits"], None, r["H"], r["m2"], r["q"], r["kubo"]))
        cur.execute("""INSERT INTO campaign_bits(
            name,tier,tier_label,n,class_information,class_negentropy,
            extension_information,gibbs_information,total_bits,alpha,iota,
            heat_capacity,information_index,status)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (r["name"], r["tier"], r["tier_label"], r["n"],
             r["class_information"], None, r["extension_bits"], r["H"],
             None, r["alpha"], r["iota"], r["q"], r["index"], r["status"]))

    for name, rs in by_name.items():
        rs = sorted(rs, key=lambda x: x["n"])
        alphas = [r["alpha"] for r in rs if r["alpha"] is not None]
        iotas = [r["iota"] for r in rs if r["iota"] is not None]
        qs = [r["q"] for r in rs if r["q"] is not None]
        inds = [r["index"] for r in rs if r["index"] is not None]
        cur.execute("""INSERT INTO campaign_family(
            name,tier,tier_label,levels,first_n,last_n,max_alpha,max_iota,
            max_q,max_index) VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (name, rs[0]["tier"], rs[0]["tier_label"], len(rs),
             rs[0]["n"], rs[-1]["n"],
             max(alphas) if alphas else None,
             max(iotas) if iotas else None,
             max(qs) if qs else None,
             max(inds) if inds else None))

    for lim in limits:
        cur.execute("""INSERT OR REPLACE INTO fixed_tower_limits(
            d,local,group_name,order2_log2,k2,alpha2,k3,alpha3,alpha_limit,
            upper_alpha,lower_bound_old,source) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
            (lim["d"], lim["local"], lim["group"], lim["order2_log2"],
             lim["k2"], lim["alpha2"], lim["k3"], lim["alpha3"],
             lim["alpha_limit"], lim["upper_alpha"], lim["lower_bound_old"],
             SOURCE))
        if lim["local"] == "A":
            cur.execute("""UPDATE fixed_alternating_bounds
                SET level2_classes=?, level2_alpha=?, lower_alpha=? WHERE d=?""",
                (int(lim["k2"]), lim["alpha2"], lim["alpha_limit"], lim["d"]))
    con.commit()
    print(f"family expansion: {len(recs)} records, {len(by_name)} families, "
          f"{len(limits)} limits")


if __name__ == "__main__":
    main()
