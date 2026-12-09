#!/usr/bin/env python3
"""Parse cloud_tower_fast.g output into a CSV and print growth summaries."""
import re
import sys
import math

path = sys.argv[1] if len(sys.argv) > 1 else "/tmp/cloud_tower_fast.out"
out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/cloud_tower_fast.csv"
text = open(path, errors="replace").read()
lines = [l.strip() for l in text.splitlines()]

levels = []
cur = None
for l in lines:
    m = re.match(r"LEVEL s (\d+) order (\d+) k (\d+) forced (\d+)", l)
    if m:
        if cur: levels.append(cur)
        cur = {"s": int(m.group(1)), "order": int(m.group(2)),
               "k": int(m.group(3)), "forced": int(m.group(4))}
        continue
    if cur is None: continue
    m = re.match(r"PARENTCLOUD (\[.*\])", l)
    if m: cur["parentcloud"] = m.group(1); continue
    m = re.match(r"H2DIM (\d+) cands (\d+) setupms (\d+)", l)
    if m:
        cur["D"] = int(m.group(1)); cur["cands"] = int(m.group(2))
        cur["setupms"] = int(m.group(3)); continue
    m = re.match(r"SCAN minS (\d+) nmin (\d+) bestBC ([-0-9.eE+]+) ms (\d+)", l)
    if m:
        cur["S"] = int(m.group(1)); cur["nmin"] = int(m.group(2))
        cur["scanBC"] = float(m.group(3)); cur["scanms"] = int(m.group(4)); continue
    m = re.match(r"CHOSEN code (\d+) coeffs (\[.*?\]) rank (\d+) rankQ (\d+) tries (\d+) childorder (\d+)", l)
    if m:
        cur["code"] = int(m.group(1)); cur["coeffs"] = m.group(2)
        cur["rank"] = int(m.group(3)); cur["rankQ"] = int(m.group(4)); cur["tries"] = int(m.group(5)); cur["childorder"] = int(m.group(6)); continue
    m = re.match(r"CHILD k (\d+) S (\d+) Sdesc (\[.*\])", l)
    if m:
        cur["childk"] = int(m.group(1)); cur["S"] = int(m.group(2))
        cur["Sdesc"] = m.group(3); continue
    m = re.match(r"CHILDCLOUD (\[.*\])", l)
    if m: cur["childcloud"] = m.group(1); continue
    m = re.match(r"BC ([-0-9.eE+]+) HELLINGER2 ([-0-9.eE+]+) stepms (\d+)", l)
    if m:
        cur["BC"] = float(m.group(1)); cur["hell"] = float(m.group(2))
        cur["stepms"] = int(m.group(3)); continue
if cur: levels.append(cur)

cols = ["s","order","k","eta","forced","D","cands","S","nmin","code",
        "coeffs","rank","childk","childorder","BC","hell","scanms","stepms",
        "skip","global_slope","local_slope"]
with open(out, "w") as f:
    f.write(",".join(cols) + "\n")
    prev = None
    for r in levels:
        eta = math.log(r["k"]) / math.log(r["order"])
        slope_g = math.log(r["k"]) / math.log(r["s"]) if r["s"] > 1 else float("nan")
        slope_l = float("nan")
        if prev and r["s"] > prev["s"] and r["k"] > prev["k"]:
            slope_l = (math.log(r["k"]) - math.log(prev["k"])) / \
                      (math.log(r["s"]) - math.log(prev["s"]))
        r["eta"] = eta; r["global_slope"] = slope_g; r["local_slope"] = slope_l
        r["skip"] = ""
        f.write(",".join(str(r.get(c, "")) for c in cols) + "\n")
        prev = r

print(f"{len(levels)} levels parsed into {out}")
print(f"{'s':>3} {'k':>12} {'eta':>8} {'S':>8} {'S/k':>8} {'BC':>8} {'glob':>6} {'loc':>7}")
for r in levels:
    sk = r["S"] / r["k"] if "S" in r and r["k"] else float("nan")
    print(f"{r['s']:>3} {r['k']:>12} {r['eta']:>8.4f} {r.get('S',''):>8} "
          f"{sk:>8.3f} {r.get('BC',float('nan')):>8.4f} "
          f"{r['global_slope']:>6.2f} {r['local_slope']:>7.2f}")
