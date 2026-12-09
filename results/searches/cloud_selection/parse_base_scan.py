#!/usr/bin/env python3
"""Parse base_scan.out into base_scan.csv."""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for line in open(os.path.join(HERE, "base_scan.out"), errors="replace"):
    if line.startswith("#") or line.startswith("n,") or not line.strip():
        continue
    if line.startswith("BASE"):
        break
    parts = line.strip().split(",")
    if len(parts) == 9:
        rows.append(parts)
with open(os.path.join(HERE, "base_scan.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["n", "id", "k", "D", "forced", "rank", "abelian",
                "exponent", "class"])
    w.writerows(rows)
print(f"{len(rows)} rows written to base_scan.csv")
