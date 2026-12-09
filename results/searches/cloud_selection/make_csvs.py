#!/usr/bin/env python3
"""Generate CSV tables from the saved tower outputs."""
import re
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))

def parse_lookahead(path):
    text = open(path, errors="replace").read()
    rows = []
    for b in re.split(r"LEVEL ", text)[1:]:
        m = re.match(r"s (\d+) order (\d+) k (\d+) D (\d+) minS0 (\d+) nmin (\d+)", b)
        if not m:
            continue
        r = dict(s=int(m.group(1)), order=int(m.group(2)), k=int(m.group(3)),
                 D=int(m.group(4)), S0=int(m.group(5)), nmin=int(m.group(6)))
        ch = re.search(r"CHOSEN code (\d+) rank (\d+) rankQ (\d+) S0 (\d+) S1 (\d+) childD (\d+)", b)
        if ch:
            r.update(code=int(ch.group(1)), rank=int(ch.group(2)),
                     rankQ=int(ch.group(3)), S1=int(ch.group(5)),
                     childD=int(ch.group(6)))
        ck = re.search(r"CHILD k (\d+) nextk (\d+) BC ([-0-9.eE+]+) stepms (\d+)", b)
        if ck:
            r.update(childk=int(ck.group(1)), nextk=int(ck.group(2)),
                     BC=float(ck.group(3)), stepms=int(ck.group(4)))
        rows.append(r)
    return rows

def parse_capacity(path):
    text = open(path, errors="replace").read()
    rows = []
    for b in re.split(r"LEVEL ", text)[1:]:
        m = re.match(r"s (\d+) order (\d+) k (\d+)", b)
        if not m:
            continue
        r = dict(s=int(m.group(1)), order=int(m.group(2)), k=int(m.group(3)))
        h2 = re.search(r"H2DIM (\d+)", b)
        if h2: r["D"] = int(h2.group(1))
        sc = re.search(r"SCAN minS (\d+) nmin (\d+)", b)
        if sc: r["S0"] = int(sc.group(1)); r["nmin"] = int(sc.group(2))
        ch = re.search(r"CHOSEN code (\d+)(?: e (\d+))? rank (\d+) rankQ (\d+) tried (\d+) childD (\d+)", b)
        if ch:
            r["code"] = int(ch.group(1))
            r["e"] = int(ch.group(2)) if ch.group(2) else 0
            r["rank"] = int(ch.group(3))
            r["rankQ"] = int(ch.group(4))
            r["tried"] = int(ch.group(5))
            r["childD"] = int(ch.group(6))
        ck = re.search(r"CHILD k (\d+) S (\d+)", b)
        if ck:
            r["childk"] = int(ck.group(1)); r["S"] = int(ck.group(2))
        bc = re.search(r"BC ([-0-9.eE+]+)", b)
        if bc: r["BC"] = float(bc.group(1))
        rows.append(r)
    return rows

def parse_beam(path):
    text = open(path, errors="replace").read()
    segments = re.split(r"BEAM s (\d+) kept", text)
    rows = []
    for i in range(1, len(segments), 2):
        sp = int(segments[i])
        after = segments[i+1]
        for m in re.finditer(r"KEEP k (\d+) D (\d+) S0 (\d+) S1 (\d+) score (\d+) parent (\d+) code (\d+)", after):
            rows.append(dict(level=sp+1, k=int(m.group(1)), D=int(m.group(2)),
                             S0=int(m.group(3)), S1=int(m.group(4)),
                             score=int(m.group(5)), parent=int(m.group(6)),
                             code=int(m.group(7))))
    return rows

def write(rows, path, cols):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    return len(rows)

jobs = [
    ("tower_lookahead_narrow.out", "tower_lookahead_narrow.csv", parse_lookahead,
     ["s","order","k","D","S0","S1","childk","nextk","nmin","code","childD","BC","stepms"]),
    ("tower_lookahead_stride_full.out", "tower_lookahead_stride.csv", parse_lookahead,
     ["s","order","k","D","S0","S1","childk","nextk","nmin","code","childD","BC","stepms"]),
    ("tower_capacity_469_fixed.out", "tower_capacity_469_fixed.csv", parse_capacity,
     ["s","order","k","D","S0","nmin","code","rank","rankQ","tried","childD","childk","S","BC"]),
    ("tower_capacity_297_oldscanner.out", "tower_capacity_297_oldscanner.csv", parse_capacity,
     ["s","order","k","D","S0","nmin","code","rank","rankQ","tried","childD","childk","S","BC"]),
    ("tower_capacity_12_maxD.out", "tower_capacity_12_maxD.csv", parse_capacity,
     ["s","order","k","D","S0","nmin","code","rank","rankQ","tried","childD","childk","S","BC"]),
    ("tower_floor_12.out", "tower_floor_12.csv", parse_capacity,
     ["s","order","k","D","S0","nmin","code","e","rank","rankQ","tried","childD","childk","S","BC"]),
    ("tower_beam_full.out", "tower_beam_full.csv", parse_beam,
     ["level","k","D","S0","S1","score","parent","code"]),
]

for src, dst, fn, cols in jobs:
    sp = os.path.join(HERE, src)
    if not os.path.exists(sp):
        print("skip missing", src)
        continue
    rows = fn(sp)
    n = write(rows, os.path.join(HERE, dst), cols)
    print(f"{dst}: {n} rows")
