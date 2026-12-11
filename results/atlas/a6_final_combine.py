#!/usr/bin/env python3
"""Combine the base-element formula with the non-base GAP profile.

The base block is a6_base_formula.json (931 classes, exact formula).
The non-base block is a6_hybrid_tower.json (1,813 classes, image or
class method).  Both are summed per base to give the exact class
number of B wr (A6 wr A6), and the final A6 tower exponents are written
to a6_final_tower.json.
"""

import json
import math
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "a6_base_formula.json")
NONBASE = os.path.join(HERE, "a6_hybrid_tower.json")
OUT = os.path.join(HERE, "a6_final_tower.json")

BASE_ORDER = {
    "A4": 12,
    "A5": 60,
    "PSL27": 168,
    "A6": 360,
    "A7": 2520,
    "A8": 20160,
    "M11": 7920,
    "M12": 95040,
}
DEGREE = 36
TOP_ORDER = 360 ** 7  # |A6 wr A6|


def log_int(n):
    n = int(n)
    if n <= 1:
        return 0.0
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def main():
    with open(BASE) as fh:
        base = json.load(fh)
    with open(NONBASE) as fh:
        nonbase = json.load(fh)
    if not nonbase.get("complete"):
        raise SystemExit("non-base profile incomplete")
    if base["validation"]["mismatches"]:
        raise SystemExit("base formula validation failed")
    nb = {r["base"]: int(r["sum"]) for r in nonbase["nonbase_sums"]}
    results = []
    for name, btot in base["totals"].items():
        k = int(btot) + nb[name]
        order = BASE_ORDER[name] ** DEGREE * TOP_ORDER
        results.append(dict(
            base=name, colors=next(
                r["colors"] for r in nonbase["nonbase_sums"]
                if r["base"] == name),
            order=str(order), classes=str(k),
            log10_order=round(log_int(order) / math.log(10), 2),
            log10_classes=round(log_int(k) / math.log(10), 2),
            alpha=log_int(k) / log_int(order),
            base_part=str(int(btot)), nonbase_part=str(nb[name])))
    tower = []
    a6_class = next(r for r in results if r["base"] == "A6")
    tower.append(dict(level=1, order="360", classes="7",
                      alpha=log_int(7) / log_int(360)))
    tower.append(dict(level=2, order=str(360 ** 7), classes="2744",
                      alpha=log_int(2744) / log_int(360 ** 7)))
    tower.append(dict(level=3, order=a6_class["order"],
                      classes=a6_class["classes"],
                      alpha=a6_class["alpha"]))
    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="a6_final_tower",
        base_classes=base["base_classes"],
        nonbase_classes=nonbase["nonbase_total"],
        base_validation=base["validation"],
        nonbase_complete=nonbase["complete"],
        profile_file=nonbase.get("profile_file"),
        tower=tower,
        results=results)
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote %s" % OUT)
    print("A6 tower:")
    for r in tower:
        print("  level %d order 1e%.2f classes 1e%.2f alpha=%.4f"
              % (r["level"], log_int(int(r["order"])) / math.log(10),
                 log_int(int(r["classes"])) / math.log(10), r["alpha"]))
    print("mixed bases over the A6 level-2 group:")
    for r in results:
        print("  %-5s order 1e%.2f classes 1e%.2f alpha=%.4f"
              % (r["base"], r["log10_order"], r["log10_classes"],
                 r["alpha"]))


if __name__ == "__main__":
    main()
