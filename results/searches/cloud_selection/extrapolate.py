#!/usr/bin/env python3
"""Rolling, backtested extrapolation of the natural class-growth path.

The computed Nottingham levels give a finite path.  Candidate models are
backtested by fitting on the early levels and predicting the held-out
ones.  The local exponential fit of the class numbers, log k = a + b n,
is the most reliable simple model; the splits themselves are too noisy
to extrapolate directly.  The script reports the backtest errors, fits
the model on a trailing window, and writes predictions with residual
bands to extrapolation.csv.

Usage: extrapolate.py [ABUNDANCE_CSV] [WINDOW] [HORIZON]
"""

import math
import sys

import numpy as np


def load(path):
    ns, ks = [], []
    with open(path) as fh:
        for line in fh:
            parts = line.strip().split(",")
            if len(parts) >= 2 and parts[0].isdigit():
                ns.append(int(parts[0]))
                ks.append(int(parts[1]))
    return np.array(ns, dtype=float), np.array(ks, dtype=float)


def candidate_models(train_n, train_k, test_n):
    lnk = np.log(train_k)
    out = {}
    a = np.polyfit(train_n, lnk, 1)
    out["exp_n"] = np.exp(np.polyval(a, test_n))
    b = np.polyfit(np.log(train_n), lnk, 1)
    out["power_n"] = np.exp(np.polyval(b, np.log(test_n)))
    c = np.polyfit(train_n, lnk, 2)
    out["exp_n2"] = np.exp(np.polyval(c, test_n))
    d = np.polyfit(np.log(train_n), lnk, 2)
    out["power_n2"] = np.exp(np.polyval(d, np.log(test_n)))
    return out


def split_recursion(train_n, train_k, test_n, p=3):
    s = (train_k[1:] - train_k[:-1] - (p - 1)) / (p - 1)
    sn = train_n[:-1]
    a = np.polyfit(sn, np.log(s), 1)
    kk = train_k[-1]
    for nn in range(int(train_n[-1]) + 1, int(test_n[-1]) + 1):
        kk = kk + (p - 1) * (1 + math.exp(np.polyval(a, nn - 1)))
    return np.full(len(test_n), kk)


def main(argv):
    path = argv[1] if len(argv) > 1 else \
        "/home/pedro/Documents/code/geometry_cohomology_gap/results/" \
        "searches/nottingham/abundance.csv"
    window = int(argv[2]) if len(argv) > 2 else 8
    horizon = int(argv[3]) if len(argv) > 3 else 4
    n, k = load(path)
    keep = n >= 6
    n, k = n[keep], k[keep]
    print("computed levels")
    print("n", n.astype(int))
    print("k", k.astype(int))

    print("\nbacktest (fit on n<=cut, predict the rest)")
    for cut in range(int(n[-4]), int(n[-1])):
        tr = n <= cut
        te = n > cut
        if te.sum() == 0:
            continue
        preds = candidate_models(n[tr], k[tr], n[te])
        preds["split"] = split_recursion(n[tr], k[tr], n[te])
        for name, pv in preds.items():
            err = np.abs(pv - k[te]) / k[te]
            print(f"  cut {cut:2d} {name:8s} "
                  f"relerr {np.round(err, 3)}")

    print(f"\nforecast: local exponential on the last {window} levels")
    tr = n[-window:]
    kt = k[-window:]
    coef = np.polyfit(tr, np.log(kt), 1)
    resid = np.log(kt) - np.polyval(coef, tr)
    sigma = float(np.sqrt((resid @ resid) / max(1, len(tr) - 2)))
    fut = np.arange(int(n[-1]) + 1, int(n[-1]) + horizon + 1)
    pred = np.exp(np.polyval(coef, fut))
    lo = pred * np.exp(-1.96 * sigma)
    hi = pred * np.exp(+1.96 * sigma)
    print(f"  local rate b = {coef[0]:.4f}, sigma = {sigma:.4f}")
    out = ["n,k_pred,k_lo,k_hi"]
    for nn, pp, ll, hh in zip(fut, pred, lo, hi):
        print(f"  n={nn:2d} k_pred={pp:8.1f} band [{ll:8.1f}, {hh:8.1f}]")
        out.append(f"{nn},{pp:.1f},{ll:.1f},{hh:.1f}")
    with open("extrapolation.csv", "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("wrote extrapolation.csv")


if __name__ == "__main__":
    main(sys.argv)
