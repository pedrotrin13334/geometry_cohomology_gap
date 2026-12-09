#!/usr/bin/env python3
"""Analyze the abundance and splitting sequences of the Nottingham quotients.

Reads abundance.csv with columns orderExponent,classes,abundance and prints:
  - the splitting counts s_T = (k_T - k_{T-1})/2,
  - successive ratios of the abundance and of the splitting counts,
  - the effective local polynomial degree of the abundance.
"""
import csv
import math

rows = []
with open("abundance.csv", newline="") as f:
    for r in csv.DictReader(f):
        rows.append((int(r["orderExponent"]), int(r["classes"]), int(r["abundance"])))
rows.sort()

print("T  classes  abundance  s_T   a_ratio  s_ratio  local_degree")
prev_k = None
prev_a = None
prev_s = None
for T, k, a in rows:
    s = None if prev_k is None else (k - prev_k) // 2
    ar = None if prev_a in (None, 0) else a / prev_a
    sr = None if prev_s in (None, 0) or s is None else s / prev_s
    deg = None
    if prev_a not in (None, 0) and prev_a > 0 and a > 0:
        deg = math.log(a / prev_a) / math.log(T / (T - 1))
    print(f"{T:2d} {k:8d} {a:10d} {str(s):>5} "
          f"{'' if ar is None else f'{ar:.3f}':>8} "
          f"{'' if sr is None else f'{sr:.3f}':>8} "
          f"{'' if deg is None else f'{deg:.2f}':>12}")
    prev_k, prev_a, prev_s = k, a, s
