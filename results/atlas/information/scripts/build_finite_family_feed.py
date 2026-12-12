#!/usr/bin/env python3
"""Append user-supplied finitely presentable families to the campaign.

The feed is `data/finite_families.tsv`, one row per finite group or
finite level:

    name<TAB>level<TAB>order<TAB>classes<TAB>alpha<TAB>iota<TAB>q<TAB>status

Lines starting with `#` and blank lines are ignored.  Leave `alpha`
empty to compute it as log2(classes)/log2(order).  Leave `iota` or `q`
empty for an alpha-only row.  A nonempty status overrides the automatic
one.

Feed rows are written to `campaign_level` and `campaign_family` with
tier 9, label `finite presentable`.  Run this after
`build_campaign_atlas.py` and before `build_family_landscape.py`.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
FEED = DATA / "finite_families.tsv"

TIER = 9
TIER_LABEL = "finite presentable"


def optional_float(text):
    text = text.strip()
    return float(text) if text else None


def load_feed():
    if not FEED.exists():
        return []
    rows = []
    for line in FEED.read_text().splitlines():
        line = line.rstrip("\n")
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 8:
            print(f"skip malformed row: {line!r}")
            continue
        name, level, order, classes, alpha, iota, q, status = parts
        try:
            n = int(level)
            order_n = int(order)
            k = int(classes)
        except ValueError:
            print(f"skip non-integer row: {line!r}")
            continue
        a = optional_float(alpha)
        if a is None and order_n > 1 and k > 0:
            a = math.log2(k) / math.log2(order_n)
        i = optional_float(iota)
        h = optional_float(q)
        log2_order = math.log2(order_n) if order_n > 1 else None
        index = None
        volume = None
        if a is not None and i is not None and h is not None:
            index = math.sqrt(a * a + i * i + h * h)
            volume = a * i * h
        if not status.strip():
            if index is not None:
                status = "complete"
            elif a is not None:
                status = "alpha only"
            else:
                status = "catalog only"
        rows.append(
            {
                "name": name.strip(),
                "tier": TIER,
                "tier_label": TIER_LABEL,
                "n": n,
                "order_text": str(order_n),
                "log2_order": log2_order,
                "classes": k,
                "alpha": a,
                "class_entropy": None,
                "expected_defect": None,
                "extension_Ialpha": (i * log2_order if i is not None and log2_order else None),
                "iota": i,
                "m2": None,
                "gibbs_entropy": None,
                "heat_capacity": h,
                "kubo_mori_bits": None,
                "information_index": index,
                "information_volume": volume,
                "status": status.strip(),
            }
        )
    return rows


def main():
    rows = load_feed()
    if not rows:
        print("finite_family_feed: 0 rows")
        return

    con = sqlite3.connect(DB)
    con.executemany(
        """
        INSERT OR REPLACE INTO campaign_level (
          name, tier, tier_label, n, order_text, log2_order, classes,
          alpha, class_entropy, expected_defect, extension_Ialpha,
          iota, m2, gibbs_entropy, heat_capacity, kubo_mori_bits,
          information_index, information_volume, status
        ) VALUES (
          :name, :tier, :tier_label, :n, :order_text, :log2_order,
          :classes, :alpha, :class_entropy, :expected_defect,
          :extension_Ialpha, :iota, :m2, :gibbs_entropy,
          :heat_capacity, :kubo_mori_bits, :information_index,
          :information_volume, :status
        )
        """,
        rows,
    )

    names = sorted({r["name"] for r in rows})
    for name in names:
        fam = con.execute(
            """
            SELECT COUNT(*), MIN(n), MAX(n), MAX(alpha), MAX(iota),
                   MAX(heat_capacity), MAX(information_index)
            FROM campaign_level WHERE name = ?
            """,
            (name,),
        ).fetchone()
        levels, first_n, last_n, max_alpha, max_iota, max_q, max_index = fam
        con.execute(
            """
            INSERT OR REPLACE INTO campaign_family VALUES
            (?,?,?,?,?,?,?,?,?,?)
            """,
            (
                name, TIER, TIER_LABEL, levels, first_n, last_n,
                max_alpha, max_iota, max_q, max_index,
            ),
        )
    con.commit()
    con.close()
    print(f"finite_family_feed: {len(rows)} rows, {len(names)} families")


if __name__ == "__main__":
    main()
