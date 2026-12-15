#!/usr/bin/env python3
"""Analyse a sample_scan_c.py fingerprint JSON with the sieve stages.

Stage 1--3 on fingerprints: exponential order growth (order_rate),
class-poor (class_rate), finite exclusion.  Prints a ranked table and
writes a candidate TSV with the representative automaton ids.

Usage: python3 sample_sieve_analyze.py JSON [TOP]
"""

import json
import math
import os
import sys

path = sys.argv[1]
TOP = int(sys.argv[2]) if len(sys.argv) > 2 else 40

with open(path) as fh:
    d = json.load(fh)
STATES = d["states"]
ALPH = d["alphabet"]
PREFIX = d["source"].replace("_sample", "")


def slope(xs, ys):
    if len(xs) < 2:
        return None
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    den = sum((x - mx) ** 2 for x in xs)
    if not den:
        return None
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den


rows = []
for g in d["fingerprint_groups"]:
    lev = sorted(g["levels"], key=lambda r: r["n"])
    ok = [r for r in lev if r["status"] == 0]
    if len(ok) < 2:
        continue
    ns = [r["n"] for r in ok]
    lk = [math.log(r["classes"]) if r["classes"] > 0 else 0.0
          for r in ok]
    lo = [math.log(r["order"]) if r["order"] > 0 else 0.0 for r in ok]
    class_rate = slope(ns, lk)
    order_rate = slope(ns, lo)
    finite = (ok[-1]["order"] == ok[-2]["order"]
              and ok[-1]["classes"] == ok[-2]["classes"])
    max_lev = max(r["n"] for r in ok)
    rows.append(dict(name=g["name"], autoid=g["automata"][0],
                     size=g["size"], levels=lev,
                     n_ok=len(ok), max_ok_level=max_lev,
                     class_rate=class_rate, order_rate=order_rate,
                     finite=finite, statuses=[r["status"] for r in lev]))

rows.sort(key=lambda r: (r["finite"], r["class_rate"]
                         if r["class_rate"] is not None else 1e9))
print("%s: %d automata, %d fingerprints, %d with >=2 exact levels"
      % (os.path.basename(path), d["covered_automata"],
         d["unique_fingerprints"], len(rows)))
print("%-22s %8s %5s %5s %5s %8s %8s %s"
      % ("name", "size", "nok", "lev", "maxL", "classrate",
         "orderrate", "levels"))
for r in rows[:TOP]:
    levs = " ".join("L%d(%d,%d%s)" % (x["n"], x["order"], x["classes"],
                                      "" if x["status"] == 0
                                      else ",s%d" % x["status"])
                    for x in r["levels"])
    print("%-22s %8d %5d %5d %5d %8s %8s %s"
          % (r["name"], r["size"], r["n_ok"], len(r["levels"]),
             r["max_ok_level"],
             "%.3f" % r["class_rate"] if r["class_rate"] is not None
             else "-",
             "%.3f" % r["order_rate"] if r["order_rate"] is not None
             else "-", levs))

tsv = os.path.join(os.path.dirname(path),
                   "sample_candidates_%s.tsv" % PREFIX)
with open(tsv, "w") as fh:
    fh.write("name\tautoid\tsize\tclass_rate\torder_rate\tfinite\n")
    for r in rows:
        if r["finite"]:
            continue
        fh.write("%s\t%d\t%d\t%s\t%s\t0\n"
                 % (r["name"], r["autoid"], r["size"],
                    "%.6f" % r["class_rate"]
                    if r["class_rate"] is not None else "",
                    "%.6f" % r["order_rate"]
                    if r["order_rate"] is not None else ""))
print("wrote", tsv)
