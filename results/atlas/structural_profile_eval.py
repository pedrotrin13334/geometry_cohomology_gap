#!/usr/bin/env python3
"""Evaluate the hybrid centralizer profiles.

IMG lines: the contribution is (sum_n hist[n] c^n) / hsize.
CLS lines: the contribution is (sum_n hist[n] c^n) / csize.

The sums are exact integers and the division is exact (Burnside).
"""

import json
import math
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))

FILES = {
    "A4wrA4": (os.path.join(HERE, "structural_a4.tsv"), 4),
    "A5wrA5": (os.path.join(HERE, "structural_a5.tsv"), 5),
}


def read_joined(path):
    lines = []
    buf = ""
    for raw in open(path):
        line = raw.rstrip("\n")
        if line.endswith("\\"):
            buf += line[:-1]
            continue
        lines.append(buf + line)
        buf = ""
    if buf:
        lines.append(buf)
    return lines


def log_int(n):
    n = int(n)
    if n <= 1:
        return 0.0
    b = n.bit_length()
    if b <= 53:
        return math.log(n)
    shift = b - 53
    return math.log(n >> shift) + shift * math.log(2.0)


def evaluate(path, cA):
    rows = []
    done = False
    for line in read_joined(path):
        parts = line.split("\t")
        if parts[0] == "DONE":
            done = True
        elif parts[0] in ("IMG", "CLS"):
            size = int(parts[3])
            hist = [int(x) for x in parts[5].split(",")] if parts[5] else []
            rows.append((parts[0], size, hist))
    total = 0
    for kind, size, hist in rows:
        s = 0
        for n, h in enumerate(hist, start=1):
            if h:
                s += h * cA ** n
        if s % size:
            raise ArithmeticError("nonintegral contribution %s" % kind)
        total += s // size
    return total, len(rows), done


def main():
    out = dict(generated=datetime.now(timezone.utc).isoformat(),
               source="structural_profile", results={})
    for name, (path, cA) in FILES.items():
        if not os.path.exists(path):
            print("missing", path)
            continue
        k, n, done = evaluate(path, cA)
        out["results"][name] = dict(rows=n, complete=done, cA=cA,
                                    k=str(k))
        print("%s rows %d done %s k %d" % (name, n, done, k))
    expected = {"A4wrA4": 3105414, "A5wrA5": 72523097253}
    for name, exp in expected.items():
        if name in out["results"]:
            got = int(out["results"][name]["k"])
            out["results"][name]["expected"] = exp
            out["results"][name]["ok"] = got == exp
            print(name, "expected", exp, "ok", got == exp)
    with open(os.path.join(HERE, "structural_profile.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote structural_profile.json")


if __name__ == "__main__":
    main()
