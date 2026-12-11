#!/usr/bin/env python3
"""Add the fiber tower, Aleshin and the A4-A7 towers to the bits tables."""

from __future__ import annotations

import csv
import json
import math
import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
ATLAS = HERE.parent.parent
DB = DATA / "atlas_extended.sqlite"


def spec_stats(pairs):
    N = sum(m for c, m in pairs)
    H = sum(m / N * math.log2(c) for c, m in pairs)
    S = sum(m / (c * N) for c, m in pairs)
    H2 = -math.log2(S)
    return N, H, H2, S


def parse_aleshin():
    rows = {}
    for line in (DATA / "aleshin_classes_raw.log").read_text().splitlines():
        if not line.startswith("ALES\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 5:
            continue
        _, n, order, k, spec = parts
        pairs = [(int(c), int(m)) for c, m in re.findall(r"\[\s*(\d+),\s*(\d+)\s*\]", spec)]
        rows[int(n)] = {"order": int(order), "classes": int(k), "pairs": pairs}
    return rows


def parse_aleshin_ext():
    rows = {}
    for line in (DATA / "aleshin_extension_raw.log").read_text().splitlines():
        if not line.startswith("EA\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 8:
            continue
        _, name, n, on, on1, ker, ia, iao = parts
        if name == "aleshin":
            rows[int(n)] = float(ia)
    return rows


def parse_fiber():
    text = (DATA / "fiber_tower_spectrum_raw.log").read_text()
    m = re.search(r"^FIBERSPEC\t(\[.*\])$", text, re.M)
    pairs = [(int(c), int(n)) for c, n in re.findall(r"\[\s*(\d+),\s*(\d+)\s*\]", m.group(1))]
    return pairs


def load_gibbs():
    rows = {}
    with (DATA / "gibbs_entropy.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["weight"] != "skew":
                continue
            rows[(r["name"], int(r["n"]))] = float(r["entropy_bits"])
    return rows


def main():
    con = sqlite3.connect(DB)
    gibbs = load_gibbs()
    aleshin = parse_aleshin()
    aleshin_ext = parse_aleshin_ext()
    fiber = parse_fiber()

    bits = []
    ren = []

    # Fiber tower 5gen, level 3
    N, H, H2, S = spec_stats(fiber)
    k = 1325
    ci = math.log2(k)
    neg = ci - H
    neg2 = ci - H2
    ext = 1.0  # outer action defect, the full lift defect is 12.8138
    gib = 0.03431808041493361
    alpha_ft = 0.3895128098988166
    iota_ft = ext / math.log2(103680000)
    q_ft = 0.14080000000000026
    idx_ft = math.sqrt(alpha_ft**2 + iota_ft**2 + q_ft**2)
    bits.append(("fiber_tower_5gen", 6, "fiber tower", 3, ci, neg, ext, gib,
                 neg + ext + gib, alpha_ft, iota_ft, q_ft, idx_ft, "complete"))
    ren.append(("fiber_tower_5gen", 6, "fiber tower", 3, ci, H2, neg2,
                4.0 / (S * S * (math.log(2) ** 2)), ext, gib,
                neg2 + ext + gib, neg + ext + gib))

    # Aleshin, levels 2..5
    for n in sorted(aleshin):
        if n < 2 or n not in aleshin_ext:
            continue
        rec = aleshin[n]
        N2, H, H2, S = spec_stats(rec["pairs"])
        ci = math.log2(rec["classes"])
        neg = ci - H
        neg2 = ci - H2
        ext = aleshin_ext[n]
        gib = gibbs.get(("aleshin", n))
        if gib is None:
            continue
        bits.append((f"aleshin", 7, "free-like", n, ci, neg, ext, gib,
                     neg + ext + gib, None, None, None, None, "complete"))
        ren.append((f"aleshin", 7, "free-like", n, ci, H2, neg2,
                    4.0 / (S * S * (math.log(2) ** 2)), ext, gib,
                    neg2 + ext + gib, neg + ext + gib))

    # A4-A7 partial rows from level4_row.json
    row_data = json.loads((ATLAS / "level4_row.json").read_text())
    for rec in row_data.get("results", []):
        name = rec["name"] + "_tower"
        k = int(rec["classes_level3"])
        ci = math.log2(k)
        gib = gibbs.get((name, 3))
        if gib is None:
            continue
        bits.append((name, 3, "alternating wreath towers", 3, ci, None, 0.0,
                     gib, None, None, 0.0, None, None, "partial_spectrum"))
        ren.append((name, 3, "alternating wreath towers", 3, ci, None, None,
                    None, 0.0, gib, None, None))

    con.executemany(
        "INSERT OR REPLACE INTO campaign_bits VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        bits,
    )
    con.executemany(
        "INSERT OR REPLACE INTO campaign_renyi2 VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
        ren,
    )
    # family rows
    fam = []
    for name, tier, label, n, ci, neg, ext, gib, total, alpha, iota, q, idx, status in bits:
        fam.append((name, tier, label, 1, n, n, alpha, iota, q, idx))
    con.executemany(
        "INSERT OR REPLACE INTO campaign_family VALUES (?,?,?,?,?,?,?,?,?,?)", fam
    )
    con.commit()
    con.close()
    print("extra bits:", len(bits), "extra renyi2:", len(ren))
    for r in bits:
        print(r[:9])


if __name__ == "__main__":
    main()
