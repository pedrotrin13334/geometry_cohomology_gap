#!/usr/bin/env python3
"""Build the campaign table from the cached campaign logs.

The campaign has tiers:
  1. three-state and four-state binary automata
  2. generalized Grigorchuk classes
  4. growing-rank A5 wr S_n
  5. branch groups (Grigorchuk, Basilica, Hanoi, GS3, FG)

The table stores the three-axis profile and the information index at every
level where all three coordinates are available.
"""

from __future__ import annotations

import csv
import math
import sqlite3
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

TIER_LABELS = {
    1: "binary automata",
    2: "generalized Grigorchuk",
    3: "alternating wreath towers",
    4: "growing rank",
    5: "branch groups",
    6: "fiber tower",
    8: "finite simple",
}


def load_gibbs():
    rows = defaultdict(dict)
    with (DATA / "campaign_gibbs.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            name = r["name"]
            n = int(r["n"])
            rows[(name, n)][r["weight"]] = r
    return rows


def load_extension():
    rows = {}
    path = DATA / "campaign_extension_raw.log"
    if not path.exists():
        return rows
    for line in path.read_text().splitlines():
        if not line.startswith("EA\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 8:
            continue
        _, name, n, on, on1, ker, ia, iao = parts
        rows[(name, int(n))] = float(ia)
    return rows


def load_cloud(con):
    rows = {}
    for name, n, order_text, classes, alpha, hcl, edef in con.execute(
        """
        SELECT name, n, order_text, classes, alpha, class_entropy, expected_defect
        FROM information_level
        WHERE alpha IS NOT NULL
        """
    ):
        rows[(name, int(n))] = {
            "order": order_text,
            "classes": classes,
            "alpha": alpha,
            "class_entropy": hcl,
            "expected_defect": edef,
        }
    return rows


def tier_of(name):
    if name.startswith("grig_"):
        return 2
    if name.startswith("a3_") or name.startswith("a4b_"):
        return 1
    if name == "growing_rank_A5":
        return 4
    return 5


def main():
    con = sqlite3.connect(DB)
    gibbs = load_gibbs()
    ext = load_extension()
    cloud = load_cloud(con)

    out = []
    for (name, n), weights in sorted(gibbs.items()):
        sk = weights.get("skew")
        un = weights.get("uniform")
        km = weights.get("kubo_mori_uniform")
        if sk is None or un is None:
            continue
        if n < 2:
            continue
        c = cloud.get((name, n))
        if c is None:
            continue
        ia = ext.get((name, n))
        alpha = c["alpha"]
        q = float(un["heat_capacity"]) if un["heat_capacity"] else None
        m2 = float(un["m2"]) if un["m2"] else None
        h = float(sk["entropy_bits"]) if sk["entropy_bits"] else None
        kubo = float(km["kubo_mori_bits"]) if km and km["kubo_mori_bits"] else None
        log2_order = math.log2(int(c["order"])) if c["order"] and int(c["order"]) > 1 else None
        iota = (ia / log2_order) if (ia is not None and log2_order) else None
        index = None
        volume = None
        if alpha is not None and iota is not None and q is not None:
            index = math.sqrt(alpha * alpha + iota * iota + q * q)
            volume = alpha * iota * q
        tier = tier_of(name)
        out.append(
            {
                "name": name,
                "tier": tier,
                "tier_label": TIER_LABELS.get(tier, "other"),
                "n": n,
                "order_text": c["order"],
                "log2_order": log2_order,
                "classes": c["classes"],
                "alpha": alpha,
                "class_entropy": c["class_entropy"],
                "expected_defect": c["expected_defect"],
                "extension_Ialpha": ia,
                "iota": iota,
                "m2": m2,
                "gibbs_entropy": h,
                "heat_capacity": q,
                "kubo_mori_bits": kubo,
                "information_index": index,
                "information_volume": volume,
                "status": "complete" if index is not None else "partial",
            }
        )


    # Tier 4: growing rank
    for name, n, N, alpha, ia, lo, q, H, m2, km, k in con.execute(
        """
        SELECT name, n, n_vertices, alpha, extension_Ialpha, order_log2,
               heat_capacity, entropy_bits, m2, kubo_mori_bits, class_number
        FROM growing_rank_axis
        """
    ):
        iota = (ia / lo) if (ia is not None and lo) else None
        index = None
        volume = None
        if alpha is not None and iota is not None and q is not None:
            index = math.sqrt(alpha * alpha + iota * iota + q * q)
            volume = alpha * iota * q
        out.append({
            "name": name, "tier": 4, "tier_label": TIER_LABELS[4],
            "n": int(n), "order_text": None, "log2_order": lo,
            "classes": int(k), "alpha": alpha, "class_entropy": None,
            "expected_defect": None, "extension_Ialpha": ia, "iota": iota,
            "m2": m2, "gibbs_entropy": H, "heat_capacity": q,
            "kubo_mori_bits": km, "information_index": index,
            "information_volume": volume,
            "status": "complete" if index is not None else "partial",
        })

    # Tier 5: branch groups from the tree_axis table
    for row in con.execute(
        """
        SELECT name, n, log2_order, class_information, cloud_alpha, iota,
               heat_capacity, gibbs_skew_entropy, gibbs_m2, kubo_mori_bits
        FROM tree_axis
        WHERE cloud_alpha IS NOT NULL AND iota IS NOT NULL
          AND heat_capacity IS NOT NULL
        """
    ):
        name, n, lo, klog, alpha, iota, q, H, m2, km = row
        k = round(2 ** klog) if klog is not None else None
        mapped = "grig012" if name == "grigorchuk" else name
        hrow = con.execute(
            "SELECT class_entropy FROM information_level WHERE name=? AND n=?",
            (mapped, int(n)),
        ).fetchone()
        hcl = hrow[0] if hrow else None
        index = math.sqrt(alpha * alpha + iota * iota + q * q)
        out.append({
            "name": name, "tier": 5, "tier_label": TIER_LABELS[5],
            "n": int(n), "order_text": None, "log2_order": lo,
            "classes": k, "alpha": alpha, "class_entropy": hcl,
            "expected_defect": None,
            "extension_Ialpha": iota * lo if lo else None,
            "iota": iota, "m2": m2, "gibbs_entropy": H,
            "heat_capacity": q, "kubo_mori_bits": km,
            "information_index": index,
            "information_volume": alpha * iota * q,
            "status": "complete",
        })

    # Tier 8: finite simple groups, alpha only.
    for n, q, order_text, classes, alpha in con.execute(
        "SELECT n, q, group_order, classes, alpha FROM psl_class_data"
    ):
        out.append({
            "name": f"PSL({n},{q})", "tier": 8,
            "tier_label": TIER_LABELS[8], "n": 1,
            "order_text": order_text,
            "log2_order": math.log2(int(order_text)),
            "classes": classes, "alpha": alpha,
            "class_entropy": None, "expected_defect": None,
            "extension_Ialpha": None, "iota": None, "m2": None,
            "gibbs_entropy": None, "heat_capacity": None,
            "kubo_mori_bits": None, "information_index": None,
            "information_volume": None, "status": "alpha only",
        })
    for d, base, order_text, classes, alpha, status in con.execute(
        "SELECT d, base_group, base_order, base_classes, base_alpha, status "
        "FROM family_counterexamples"
    ):
        out.append({
            "name": base, "tier": 8,
            "tier_label": TIER_LABELS[8], "n": 1,
            "order_text": order_text,
            "log2_order": math.log2(int(order_text)),
            "classes": classes, "alpha": alpha,
            "class_entropy": None, "expected_defect": None,
            "extension_Ialpha": None, "iota": None, "m2": None,
            "gibbs_entropy": None, "heat_capacity": None,
            "kubo_mori_bits": None, "information_index": None,
            "information_volume": None, "status": "alpha only",
        })

    con.execute("DROP TABLE IF EXISTS campaign_level")
    con.execute(
        """
        CREATE TABLE campaign_level (
          name TEXT,
          tier INTEGER,
          tier_label TEXT,
          n INTEGER,
          order_text TEXT,
          log2_order REAL,
          classes INTEGER,
          alpha REAL,
          class_entropy REAL,
          expected_defect REAL,
          extension_Ialpha REAL,
          iota REAL,
          m2 REAL,
          gibbs_entropy REAL,
          heat_capacity REAL,
          kubo_mori_bits REAL,
          information_index REAL,
          information_volume REAL,
          status TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    cols = list(out[0].keys()) if out else []
    con.executemany(
        f"INSERT INTO campaign_level VALUES ({','.join(['?'] * len(cols))})",
        [tuple(r[c] for c in cols) for r in out],
    )

    con.execute("DROP TABLE IF EXISTS campaign_family")
    con.execute(
        """
        CREATE TABLE campaign_family (
          name TEXT PRIMARY KEY,
          tier INTEGER,
          tier_label TEXT,
          levels INTEGER,
          first_n INTEGER,
          last_n INTEGER,
          max_alpha REAL,
          max_iota REAL,
          max_q REAL,
          max_index REAL
        )
        """
    )
    fam = defaultdict(list)
    for r in out:
        fam[r["name"]].append(r)
    fam_rows = []
    for name, rows in sorted(fam.items()):
        rows.sort(key=lambda x: x["n"])
        fam_rows.append(
            (
                name,
                rows[0]["tier"],
                rows[0]["tier_label"],
                len(rows),
                rows[0]["n"],
                rows[-1]["n"],
                max((r["alpha"] for r in rows if r["alpha"] is not None), default=None),
                max((r["iota"] for r in rows if r["iota"] is not None), default=None),
                max((r["heat_capacity"] for r in rows if r["heat_capacity"] is not None), default=None),
                max((r["information_index"] for r in rows if r["information_index"] is not None), default=None),
            )
        )
    con.executemany(
        "INSERT INTO campaign_family VALUES (?,?,?,?,?,?,?,?,?,?)", fam_rows
    )

    con.execute("DROP VIEW IF EXISTS v_campaign")
    con.execute("CREATE VIEW v_campaign AS SELECT * FROM campaign_level ORDER BY tier, name, n")
    con.execute("DROP VIEW IF EXISTS v_campaign_family")
    con.execute("CREATE VIEW v_campaign_family AS SELECT * FROM campaign_family ORDER BY tier, name")
    con.execute("DROP VIEW IF EXISTS v_campaign_index")
    con.execute(
        "CREATE VIEW v_campaign_index AS "
        "SELECT tier, tier_label, name, n, alpha, iota, heat_capacity, "
        "information_index, information_volume FROM campaign_level "
        "WHERE information_index IS NOT NULL ORDER BY information_index DESC"
    )
    con.commit()
    con.close()
    print(f"campaign_level: {len(out)} rows")
    print(f"campaign_family: {len(fam_rows)} families")
    for tier in sorted(TIER_LABELS):
        names = {r['name'] for r in out if r['tier'] == tier}
        if names:
            print(f"  tier {tier} ({TIER_LABELS[tier]}): {len(names)} families")


if __name__ == "__main__":
    main()
