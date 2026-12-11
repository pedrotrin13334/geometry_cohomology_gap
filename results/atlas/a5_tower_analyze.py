#!/usr/bin/env python3
"""Analyze the A5 tower level-3 profile.

Reads the VALID and RESULT lines written by a5_tower.g, computes the
class exponent alpha = log k / log |G| for the A5-iterated tower and
for the mixed simple-base products over the A5 level-2 group, and
writes a5_tower.json.

The A5 tower is G_1 = A5, G_2 = A5 wr A5 (order 60^6, 337 classes),
G_3 = A5 wr G_2 (order 60^31).  The same profile gives B wr G_2 for
any class-poor base B.
"""

import json
import math
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "a5_tower_results.tsv")
OUT = os.path.join(HERE, "a5_tower.json")


def log_int(n):
    n = int(n)
    if n <= 1:
        return 0.0
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def parse():
    valid = []
    results = []
    if not os.path.exists(RESULTS):
        return valid, results
    lines = []
    buf = ""
    for raw in open(RESULTS):
        line = raw.rstrip("\n")
        if line.endswith("\\"):
            buf += line[:-1]
            continue
        lines.append(buf + line)
        buf = ""
    if buf:
        lines.append(buf)
    for line in lines:
        parts = line.split("\t")
        if parts[0] == "VALID":
            valid.append(dict(pair=parts[1], classes=int(parts[2]),
                              order=int(parts[3])))
        elif parts[0] == "RESULT":
            results.append(dict(base=parts[1], colors=int(parts[2]),
                                order=int(parts[3]),
                                classes=int(parts[4])))
    return valid, results


def enrich(row):
    row = dict(row)
    row["log10_order"] = round(log_int(row["order"]) / math.log(10), 2)
    row["log10_classes"] = round(log_int(row["classes"]) / math.log(10), 2)
    row["alpha"] = log_int(row["classes"]) / log_int(row["order"])
    return row


def main():
    valid, results = parse()
    valid = [enrich(r) for r in valid]
    results = [enrich(r) for r in results]
    tower = []
    a5_level2 = dict(base="A5_wr_A5", colors=5, classes=337,
                     order=60 ** 6)
    tower.append(enrich(dict(base="A5", colors=5, classes=5, order=60)))
    tower.append(enrich(a5_level2))
    for r in results:
        if r["base"] == "A5_over_A5tower":
            tower.append(dict(r))
            break
    mixed = [dict(r) for r in results if r["base"] != "A5_over_A5tower"]
    payload = dict(generated=datetime.now(timezone.utc).isoformat(),
                   source="a5_tower",
                   method="weighted centralizer-class profile",
                   validation=valid,
                   a5_tower=tower,
                   mixed=mixed)
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    for r in valid:
        print("VALID %-12s k=%d order=%.2e alpha=%.4f ok=%s"
              % (r["pair"], r["classes"], r["log10_order"],
                 r["alpha"], r["classes"] == 3105414
                 or r["pair"] != "A4_wr_G4"))
    print("A5 tower:")
    for r in tower:
        print("  %-14s order 1e%-6.2f classes 1e%-5.2f alpha=%.4f"
              % (r["base"], r["log10_order"], r["log10_classes"],
                 r["alpha"]))
    print("mixed over the A5 level-2 group:")
    for r in mixed:
        print("  %-14s order 1e%-6.2f classes 1e%-5.2f alpha=%.4f"
              % (r["base"], r["log10_order"], r["log10_classes"],
                 r["alpha"]))
    print("wrote %s" % OUT)


if __name__ == "__main__":
    main()
