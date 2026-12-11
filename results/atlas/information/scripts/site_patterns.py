#!/usr/bin/env python3
"""Pattern analysis of the five-site separation relation.

Groups the decidable pairs by their five-bit status pattern and by family,
and lists the presentations that participate in the most all-five pairs.
"""

from __future__ import annotations

import json
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path

DB = Path(__file__).resolve().parent.parent.parent / "atlas.sqlite"
OUT = Path(__file__).resolve().parent.parent / "data"
OUT.mkdir(parents=True, exist_ok=True)

SITES = ["level_growth", "cloud", "extension", "orbital", "gibbs"]


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    rows = [
        dict(r)
        for r in cur.execute(
            """
            SELECT pa.name AS a, pa.family AS fa, pa.source AS sa,
                   pb.name AS b, pb.family AS fb, pb.source AS sb,
                   p.level_growth, p.cloud, p.extension, p.orbital, p.gibbs,
                   p.nc_level_growth, p.nc_cloud, p.nc_extension,
                   p.nc_orbital, p.nc_gibbs
            FROM pair p
            JOIN presentation pa ON pa.id = p.a
            JOIN presentation pb ON pb.id = p.b
            WHERE p.level_growth != 2 AND p.cloud != 2 AND p.extension != 2
              AND p.orbital != 2 AND p.gibbs != 2
            """
        )
    ]

    for r in rows:
        r["pattern"] = "".join(str(r[s]) for s in SITES)
        r["family_pair"] = tuple(sorted((r["fa"], r["fb"])))

    pattern_counts = Counter(r["pattern"] for r in rows)
    print("patterns:")
    for pat, c in pattern_counts.most_common():
        print(f"  {pat}  {c}")

    # All-five pairs by family pair
    five = [r for r in rows if r["pattern"] == "11111"]
    five_family = Counter(r["family_pair"] for r in five)
    print("\nAll-five pairs by family pair:")
    for fam, c in five_family.most_common(20):
        print(f"  {fam}: {c}")

    # Hub presentations in all-five pairs
    hub = Counter()
    for r in five:
        hub[r["a"]] += 1
        hub[r["b"]] += 1
    print("\nTop presentations by all-five pair count:")
    for name, c in hub.most_common(20):
        print(f"  {name}: {c}")

    # Rare patterns
    rare = [
        "00100",  # extension only
        "00001",  # gibbs only
        "00011",  # orbital + gibbs
        "00101",  # extension + gibbs
        "00111",  # extension + orbital + gibbs
        "01111",  # cloud + extension + orbital + gibbs
        "11100",  # growth + cloud + extension
        "11011",  # growth + cloud + orbital + gibbs
        "11001",  # growth + cloud + gibbs
        "01101",  # cloud + orbital + gibbs
    ]
    print("\nRare patterns, first 20 pairs each:")
    rare_out = {}
    for pat in rare:
        subset = [r for r in rows if r["pattern"] == pat]
        rare_out[pat] = subset[:20]
        print(f"\n  {pat}: {len(subset)} pairs")
        for r in subset[:5]:
            print(f"    {r['a']} ({r['fa']}) vs {r['b']} ({r['fb']})")

    # Per-family all-five fraction
    fam_counts = Counter()
    fam_five = Counter()
    for r in rows:
        for fam in set(r["family_pair"]):
            fam_counts[fam] += 1
            if r["pattern"] == "11111":
                fam_five[fam] += 1
    print("\nAll-five fraction by family:")
    fam_table = []
    for fam, c in fam_counts.most_common():
        frac = fam_five[fam] / c if c else 0.0
        fam_table.append({"family": fam, "pairs": c, "five": fam_five[fam], "fraction": frac})
        print(f"  {fam:22s} pairs={c:6d} five={fam_five[fam]:6d} frac={frac:.3f}")

    out = {
        "pairs": len(rows),
        "pattern_counts": dict(pattern_counts),
        "five_family": {"|".join(k): v for k, v in five_family.most_common()},
        "hub": dict(hub.most_common()),
        "rare": {
            pat: [
                {
                    "a": r["a"],
                    "fa": r["fa"],
                    "b": r["b"],
                    "fb": r["fb"],
                    "n": max(
                        r["nc_level_growth"],
                        r["nc_cloud"],
                        r["nc_extension"],
                        r["nc_orbital"],
                        r["nc_gibbs"],
                    ),
                }
                for r in subset[:100]
            ]
            for pat, subset in rare_out.items()
        },
        "family_table": fam_table,
    }
    (OUT / "site_patterns.json").write_text(json.dumps(out, indent=2))
    print(f"\nwrote {OUT / 'site_patterns.json'}")


if __name__ == "__main__":
    main()
