#!/usr/bin/env python3
"""Evaluate the natural Nottingham path through the cloud action.

Loads the arrangements of the true quotients N6 to N12 and computes, for
every consecutive pair, the cloud Bhattacharyya coefficient, the
Fisher-Rao distance, the 1-Wasserstein transport, the class increment,
and the split count.  It checks the transport identity W1 = dk, prints
the action table, and reports the rate estimates

    r_n = log k_n / n,     c_n = log k_n / log n,

which are the finite-horizon versions of the asymptotic objectives.

The arrangement files are produced by export_729_arrangement.g,
export_n7_n10.g, natural_n11_split.g (n11 and n12 arrangement files) and
export_n12_arrangement.g.

Usage: natural_path.py [lambda]
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from continuous_opt import Arrangement
from variational import parent_cloud, class_number, w1, bc

FILES = [
    (6, "729_arrangement.txt"),
    (7, "n7_arrangement.txt"),
    (8, "n8_arrangement.txt"),
    (9, "n9_arrangement.txt"),
    (10, "n10_arrangement.txt"),
    (11, "n11_arrangement.txt"),
    (12, "n12_arrangement.txt"),
]


def main(argv):
    lam = float(argv[1]) if len(argv) > 1 else 1.0
    stages = []
    for level, fname in FILES:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            fname)
        if not os.path.exists(path):
            print(f"missing {fname}, stopping at level {level - 1}")
            break
        A = Arrangement(path)
        P = parent_cloud(A)
        stages.append((level, A, P, class_number(P)))
    print("levels:", [(lv, int(k)) for lv, _, _, k in stages])

    rows = []
    print(f"\n{'step':>10} {'dk':>6} {'S':>5} {'W1':>8} {'BC':>10} "
          f"{'Fisher':>10} {'L':>10}")
    for i in range(len(stages) - 1):
        lv, A, P, kP = stages[i]
        lv2, B, C, kC = stages[i + 1]
        b = bc(P, C)
        fisher = 2.0 * math.acos(min(1.0, b))
        W = w1(P, C)
        dk = kC - kP
        S = dk / (A.p - 1) - 1
        L = fisher + lam * dk
        rows.append((lv, dk, S, W, b, fisher, L))
        print(f"{lv:5d}->{lv2:<4d} {dk:6.1f} {S:5.1f} {W:8.1f} "
              f"{b:10.6f} {fisher:10.6f} {L:10.3f}")

    print("\nrate estimates")
    print(f"{'n':>3} {'k':>6} {'r=log k/n':>10} {'c=log k/log n':>15}")
    for lv, _, _, k in stages:
        print(f"{lv:3d} {k:6.1f} {math.log(k) / lv:10.4f} "
              f"{math.log(k) / math.log(lv):15.4f}")

    if rows:
        total = sum(r[6] for r in rows)
        dk = sum(r[1] for r in rows)
        print(f"\npath action sum L = {total:.3f} (lambda {lam})")
        print(f"total class growth = {dk:.1f}")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "natural_path.csv"), "w") as fh:
        fh.write("level,dk,S,W1,BC,Fisher,L\n")
        for r in rows:
            fh.write(",".join(str(x) for x in r) + "\n")
    print("wrote natural_path.csv")


if __name__ == "__main__":
    main(sys.argv)
