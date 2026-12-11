#!/usr/bin/env python3
"""Base-element block of the A6 tower profile, by the structural formula.

All 931 classes with sigma = id are computed by

  N(g) = (1/|T|) sum_{tau in T} prod_{cycles of tau} N(a_i),

with T the stabilizer of the block decoration and N(a) the centralizer
average on the cycles of a.  This replaces the GAP centralizer-class
enumeration for every base class, including all the heavy ones.

The script validates against the hybrid shard rows already computed
for base classes (cA = 7) and writes the totals used by the final
combiner.

Usage: python3 -u a6_base_formula.py
"""

import json
import math
import os
import sys
from datetime import datetime, timezone

import structural_base_formula as sbf

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = os.path.join(HERE, "a6_parallel", "classes.tsv")
HYBRID = os.path.join(HERE, "a6_hybrid")
OUT_JSON = os.path.join(HERE, "a6_base_formula.json")
OUT_TSV = os.path.join(HERE, "a6_base_formula.tsv")

BASES = [
    ("A4", 4),
    ("A5", 5),
    ("PSL27", 6),
    ("A6", 7),
    ("A7", 9),
    ("A8", 14),
    ("M11", 10),
    ("M12", 15),
]

_cache = {}


def N(a, cB):
    key = (a, cB)
    if key not in _cache:
        _cache[key] = sbf.internal_avg(a, cB)
    return _cache[key]


def base_data(a_tuple):
    """For each tau in T, the representative block of every tau-cycle."""
    data = []
    for tau in sbf.AELEMS:
        if all(sbf.CLS[a_tuple[tau[i]]] == sbf.CLS[a_tuple[i]]
               for i in range(6)):
            data.append([cyc[0] for cyc in sbf.cycles(tau)])
    return data


def formula_sum(data, a_tuple, cB):
    total = 0
    for reps in data:
        prod = 1
        for i in reps:
            prod *= N(a_tuple[i], cB)
        total += prod
    assert total % len(data) == 0
    return total // len(data)


def shard_rows():
    rows = {}
    for w in range(8):
        path = os.path.join(HYBRID, "hybrid_profile_%d.tsv" % w)
        if not os.path.exists(path):
            continue
        for line in sbf.read_joined(path):
            parts = line.split("\t")
            if parts[0] in ("IMG", "CLS") and len(parts) >= 6:
                try:
                    rows[int(parts[1])] = (int(parts[2]),
                                           [int(x) for x in parts[4].split(",")])
                except ValueError:
                    pass
    return rows


def main():
    reps = {}
    for line in sbf.read_joined(CLASSES):
        parts = line.split("\t")
        if parts[0] == "CLASS":
            reps[int(parts[1])] = [int(x) for x in parts[2].split(",")]
    base = {}
    for i, images in reps.items():
        sigma, blocks = sbf.decode(images)
        if all(x == j for j, x in enumerate(sigma)):
            base[i] = blocks
    print("base classes", len(base), flush=True)

    totals = {name: 0 for name, _ in BASES}
    per_class = []
    for count, i in enumerate(sorted(base), start=1):
        blocks = base[i]
        data = base_data(blocks)
        vals = {}
        for name, cA in BASES:
            v = formula_sum(data, blocks, cA)
            vals[name] = v
            totals[name] += v
        per_class.append((i, vals))
        if count % 100 == 0:
            print("base", count, "/", len(base), flush=True)

    rows = shard_rows()
    checked = 0
    mismatches = 0
    examples = []
    for i, vals in per_class:
        if i not in rows:
            continue
        size, hist = rows[i]
        ref = sum(h * 7 ** n for n, h in enumerate(hist, start=1))
        if ref % size:
            mismatches += 1
            continue
        ref //= size
        got = vals["A6"]
        checked += 1
        if ref != got:
            mismatches += 1
            if len(examples) < 5:
                examples.append((i, ref, got))
    print("validation checked", checked, "mismatches", mismatches,
          examples, flush=True)

    with open(OUT_TSV, "w") as fh:
        fh.write("class\t" + "\t".join(name for name, _ in BASES) + "\n")
        for i, vals in per_class:
            fh.write("%d\t%s\n"
                     % (i, "\t".join(str(vals[name]) for name, _ in BASES)))
    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="a6_base_formula",
        method="base-element cycle-index formula",
        base_classes=len(base),
        totals={name: str(totals[name]) for name, _ in BASES},
        validation=dict(checked=checked, mismatches=mismatches,
                        examples=examples),
        per_class_file=OUT_TSV)
    with open(OUT_JSON, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote", OUT_JSON)
    print("totals", {k: v for k, v in payload["totals"].items()})


if __name__ == "__main__":
    main()
