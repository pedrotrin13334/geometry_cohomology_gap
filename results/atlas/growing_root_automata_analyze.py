#!/usr/bin/env python3
"""Analyze the growing-root automata verification.

Reads growing_root_automata.log and writes growing_root_automata.json
and growing_root_automata.tsv.  The expected class number of B wr S_n
is p_{c_B}(n), the number of c_B-coloured partitions of n, where c_B is
the class number of the block group B.
"""

import json
import os
import re
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "growing_root_automata.log")
TIME = os.path.join(HERE, "growing_root_automata_time.log")
OUT = os.path.join(HERE, "growing_root_automata.json")
TSV = os.path.join(HERE, "growing_root_automata.tsv")


def sigma(n):
    total = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            total += d
            if d * d != n:
                total += n // d
        d += 1
    return total


def pcol(c, n):
    p = [0] * (n + 1)
    p[0] = 1
    sig = [0] + [sigma(k) for k in range(1, n + 1)]
    for m in range(1, n + 1):
        t = 0
        for k in range(1, m + 1):
            t += sig[k] * p[m - k]
        p[m] = c * t // m
    return p[n]


# Class numbers of the block groups: A at level 2, A wr A at level 3.
C_BLOCK = {
    ("C2", 2): 2,
    ("A4", 2): 4,
    ("A5", 2): 5,
    ("C2", 3): 5,
    ("A4", 3): 78,
    ("A5", 3): 337,
    ("C2", 4): 20,
}


def main():
    lines = []
    for raw in open(RAW):
        line = raw.rstrip("\n")
        if lines and (lines[-1].startswith("ROOT")
                      or lines[-1].startswith("CLASSES")):
            parts = lines[-1].split("\t")
            if (lines[-1].startswith("ROOT") and len(parts) < 7) or \
               (lines[-1].startswith("CLASSES") and len(parts) < 5):
                lines[-1] = lines[-1] + "\t" + line
                continue
        lines.append(line)

    roots = []
    classes = {}
    for line in lines:
        parts = [p for p in line.split("\t") if p != ""]
        if line.startswith("ROOT") and len(parts) >= 7:
            label, level, n, size, expected, ok = parts[1:7]
            key = (label, int(level), int(n))
            roots.append(dict(label=label, level=int(level), n=int(n),
                              order=int(size), expected=int(expected),
                              order_ok=(ok.strip() == "true")))
        elif line.startswith("CLASSES") and len(parts) >= 5:
            label, level, n, nc = parts[1:5]
            classes[(label, int(level), int(n))] = int(nc)

    for r in roots:
        c = C_BLOCK[(r["label"], r["level"])]
        predicted = pcol(c, r["n"])
        r["block_classes"] = c
        r["predicted_classes"] = predicted
        r["classes"] = classes.get((r["label"], r["level"], r["n"]))
        r["classes_ok"] = (None if r["classes"] is None
                           else r["classes"] == predicted)

    wall = None
    rss = None
    if os.path.exists(TIME):
        text = open(TIME).read()
        m = re.search(r"Elapsed \(wall clock\).*?: ([\d:.]+)", text)
        if m:
            bits = [float(x) for x in m.group(1).split(":")]
            wall = 0.0
            for x in bits:
                wall = wall * 60 + x
        m = re.search(r"Maximum resident set size \(kbytes\): (\d+)", text)
        if m:
            rss = int(m.group(1))

    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="growing_root_automata",
        description="level-2 and level-3 quotients of the growing-root "
                    "construction, root degree n and block group B",
        wall_s=wall, maxrss_kb=rss, results=roots,
        notes=[
            "the group is <sigma, tau, e1(B)> on n blocks of degree d",
            "expected order |B|^n n!",
            "expected class number p_{c_B}(n)",
        ],
    )
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("label\tlevel\tn\torder\texpected_order\torder_ok\t"
                 "block_classes\tclasses\tpredicted_classes\tclasses_ok\n")
        for r in roots:
            fh.write("%s\t%d\t%d\t%d\t%d\t%s\t%d\t%s\t%d\t%s\n"
                     % (r["label"], r["level"], r["n"], r["order"],
                        r["expected"], r["order_ok"], r["block_classes"],
                        "" if r["classes"] is None else r["classes"],
                        r["predicted_classes"],
                        "" if r["classes_ok"] is None else r["classes_ok"]))
    print("wrote", OUT, "and", TSV)
    print("wall", wall, "maxrss", rss)
    for r in roots:
        print(r["label"], r["level"], r["n"], r["order_ok"],
              r["classes"], r["predicted_classes"], r["classes_ok"])


if __name__ == "__main__":
    main()
