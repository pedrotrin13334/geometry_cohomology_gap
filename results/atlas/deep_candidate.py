#!/usr/bin/env python3
"""Deep extension of one atlas candidate.

Usage: python3 -u deep_candidate.py NAME SOURCE_JSON START NMAX CAP
"""

import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = sys.argv[1]
SOURCE = sys.argv[2]
START = int(sys.argv[3]) if len(sys.argv) > 3 else 9
NMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 16
CAP = int(sys.argv[5]) if len(sys.argv) > 5 else 100000000

sys.argv = ["depth_pass.py", "1", str(NMAX), str(CAP), str(START)]
import depth_pass as dp

with open(os.path.join(HERE, SOURCE)) as fh:
    data = json.load(fh)
states = data.get("states")
alph = data.get("alphabet")
if states is None or alph is None:
    if "automata3" in SOURCE:
        states, alph = 3, 2
    elif "automata2t" in SOURCE:
        states, alph = 2, 3
    else:
        states, alph = 4, 2
rep = data["representatives"][NAME]
script = dp.make_script(NAME, rep, states, alph)
print("script", script, flush=True)
t0 = time.time()
subprocess.run(["timeout", "1800", "gap", "-q", "-b", script],
               stdin=subprocess.DEVNULL, check=False)
elapsed = time.time() - t0
rows = {}
base_path = os.path.join(HERE, "depth_pass.json")
if os.path.exists(base_path):
    base = json.load(open(base_path))
    for r in base["presentations"].get(NAME, []):
        rows[r["n"]] = r
for r in dp.parse(os.path.join(dp.OUT, NAME + ".tsv")):
    rows[r["n"]] = r
seq = [rows[n] for n in sorted(rows)]
ok = [r for r in seq if r["status"] == "OK"]
print("elapsed %.1f s, %d rows (%d OK)" % (elapsed, len(seq), len(ok)),
      flush=True)
for r in seq:
    print("  n=%-2d order=%-12d k=%-8d d2=%-10s cen=%-4s %s"
          % (r["n"], r["order"], r["classes"], r["derived2"],
             r["center"], r["status"]), flush=True)


def slope(xs, ys):
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    den = sum((x - mx) ** 2 for x in xs)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den


if len(ok) >= 3:
    ns = [r["n"] for r in ok]
    lk = [math.log(r["classes"]) for r in ok]
    lo = [math.log(r["order"]) for r in ok]
    w = min(4, len(ok))
    rate = slope(ns[-w:], lk[-w:])
    prev = slope(ns[:-w + 1], lk[:-w + 1]) if len(ok) - w >= 2 else None
    alpha = lk[-1] / lo[-1] if lo[-1] > 0 else None
    step = lk[-1] - lk[-2]
    print("last rate %.3f, previous %.3f, last step %.3f, alpha_g %.3f"
          % (rate, -1 if prev is None else prev, step, alpha), flush=True)
