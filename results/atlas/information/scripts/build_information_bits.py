#!/usr/bin/env python3
"""Bits-based information vector and strict order for the campaign.

The four components are:

  class_information   = log2 k(G_n)
  class_negentropy    = log2 k(G_n) - H_cl(G_n) = D(p_C || uniform)
  extension_information = I_alpha(n)
  gibbs_information   = H_n(theta) in bits

The class negentropy is zero for an abelian level group, because the class
distribution is uniform.  It measures the inhomogeneity of the class sizes,
not the total number of classes.  This removes the abelian trap of the raw
class exponent.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    rows = list(
        con.execute(
            """
            SELECT name, tier, tier_label, n, classes, alpha, class_entropy,
                   extension_Ialpha, iota, heat_capacity, gibbs_entropy,
                   information_index
            FROM campaign_level
            WHERE information_index IS NOT NULL
            ORDER BY tier, name, n
            """
        )
    )
    out = []
    for r in rows:
        k = r["classes"]
        hcl = r["class_entropy"]
        ia = r["extension_Ialpha"]
        hg = r["gibbs_entropy"]
        if k is None or hcl is None:
            continue
        class_info = math.log2(k)
        negentropy = max(class_info - hcl, 0.0)
        ext_info = ia if ia is not None else None
        gibbs_info = hg if hg is not None else None
        total = None
        if ext_info is not None and gibbs_info is not None:
            total = negentropy + ext_info + gibbs_info
        out.append(
            {
                "name": r["name"],
                "tier": r["tier"],
                "tier_label": r["tier_label"],
                "n": r["n"],
                "class_information": class_info,
                "class_negentropy": negentropy,
                "extension_information": ext_info,
                "gibbs_information": gibbs_info,
                "total_bits": total,
                "alpha": r["alpha"],
                "iota": r["iota"],
                "heat_capacity": r["heat_capacity"],
                "information_index": r["information_index"],
                "status": "complete" if total is not None else "partial",
            }
        )

    con.execute("DROP TABLE IF EXISTS campaign_bits")
    con.execute(
        """
        CREATE TABLE campaign_bits (
          name TEXT,
          tier INTEGER,
          tier_label TEXT,
          n INTEGER,
          class_information REAL,
          class_negentropy REAL,
          extension_information REAL,
          gibbs_information REAL,
          total_bits REAL,
          alpha REAL,
          iota REAL,
          heat_capacity REAL,
          information_index REAL,
          status TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    cols = list(out[0].keys())
    con.executemany(
        f"INSERT INTO campaign_bits VALUES ({','.join(['?']*len(cols))})",
        [tuple(r[c] for c in cols) for r in out],
    )
    con.execute("DROP VIEW IF EXISTS v_campaign_bits")
    con.execute(
        "CREATE VIEW v_campaign_bits AS SELECT * FROM campaign_bits "
        "WHERE total_bits IS NOT NULL ORDER BY total_bits DESC"
    )
    con.execute("DROP VIEW IF EXISTS v_campaign_negentropy")
    con.execute(
        "CREATE VIEW v_campaign_negentropy AS SELECT * FROM campaign_bits "
        "WHERE class_negentropy IS NOT NULL ORDER BY class_negentropy DESC"
    )
    con.commit()

    # Summary
    print("campaign_bits:", len(out))
    abelian = [r for r in out if r["alpha"] is not None and r["alpha"] > 0.999]
    if abelian:
        print(
            "abelian rows:", len(abelian),
            "mean class negentropy:", sum(r["class_negentropy"] for r in abelian) / len(abelian),
        )
    top = sorted(
        [r for r in out if r["total_bits"] is not None],
        key=lambda x: -x["total_bits"],
    )[:10]
    print("top total bits:")
    for r in top:
        print(
            f"  {r['tier_label']:22s} {r['name']:18s} n={r['n']} "
            f"neg={r['class_negentropy']:.2f} ext={r['extension_information']:.2f} "
            f"gibbs={r['gibbs_information']:.3f} total={r['total_bits']:.2f}"
        )
    con.close()


if __name__ == "__main__":
    main()
