#!/usr/bin/env python3
"""Parse the GAP cloud-tower output into a CSV table."""
import re
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "/tmp/cloud_tower.out"
text = open(path, errors="replace").read()
# Drop GAP syntax warnings and banner noise, keep from the first STEP.
i = text.find("STEP ")
if i < 0:
    print("no STEP records")
    sys.exit(1)
text = text[i:]
# Collapse whitespace so wrapped GAP lists become single lines.
flat = re.sub(r"\s+", " ", text)
chunks = flat.split("STEP ")[1:]

rows = []
for ch in chunks:
    def grab(pat, cast=str):
        m = re.search(pat, ch)
        return cast(m.group(1)) if m else ""
    row = {
        "order": grab(r"order (\d+) s (\d+) k (\d+)", int),
        "s": grab(r"order \d+ s (\d+) k \d+", int),
        "k": grab(r"s \d+ k (\d+) eta", int),
        "eta": grab(r"k \d+ eta ([\d.Ee+-]+) forced", float),
        "forced": grab(r"forced (\d+)", int),
        "h2": grab(r"H2 dim (\d+)", int),
        "cands": grab(r"candidates (\d+)", int),
        "mink": grab(r"min k (\d+) minimizers", int),
        "nmin": grab(r"minimizers (\d+)", int),
        "code": grab(r"CHOSEN code (\d+) coeffs", int),
        "coeffs": grab(r"coeffs \[([^\]]*)\] id"),
        "childk": grab(r"child k (\d+) order", int),
        "childorder": grab(r"child k \d+ order (\d+)", int),
        "S": grab(r"S size (\d+) Sdesc", int),
        "Sdesc": grab(r"Sdesc \[(.*?)\] child cloud"),
        "cloud": grab(r"child cloud \[(.*?)\] BC"),
        "BC": grab(r"BC ([\d.Ee+-]+) Hellinger2", float),
        "hell": grab(r"Hellinger2 ([\d.Ee+-]+)", float),
    }
    rows.append(row)

cols = ["order","s","k","eta","forced","h2","cands","mink","nmin","code",
        "coeffs","childk","childorder","S","Sdesc","cloud","BC","hell"]
out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/cloud_tower.csv"
with open(out, "w") as f:
    f.write(",".join(cols) + "\n")
    for r in rows:
        f.write(",".join(str(r[c]) for c in cols) + "\n")
print(f"{len(rows)} rows written to {out}")
for r in rows:
    print(r["s"], r["order"], r["k"], r["eta"], "S=", r["S"], "BC=", r["BC"])
