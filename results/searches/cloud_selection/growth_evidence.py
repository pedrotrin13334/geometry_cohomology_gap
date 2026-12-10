#!/usr/bin/env python3
"""Evidence for or against subexponential class growth in the natural tower.

Candidate growth laws (|G_n| = p^n, so log |G_n| = n log p):
  E: k_n = a b^n        exponential in n = positive power of |G_n|
  P: k_n = a n^c        polynomial in n = polylog in |G_n| (subexponential)
  I: k_n = a exp(c (log n)^d)   intermediate (d<1 is subexponential)
  M: log k = a + b n + c log n  mixed

The script fits each law, compares residuals and information criteria,
backtests on the held-out tail, and performs finite-size scaling of the
rate r_n = log k_n / n and the exponent c_n = log k_n / log n.  A rate
consistent with zero, or a finite exponent limit, is evidence for
subexponential growth; a positive rate limit is evidence against it.

Usage: growth_evidence.py [ABUNDANCE_CSV]
"""

import math
import sys

import numpy as np
from scipy.optimize import curve_fit


def load(path):
    ns, ks = [], []
    with open(path) as fh:
        for line in fh:
            parts = line.strip().split(",")
            if len(parts) >= 2 and parts[0].isdigit():
                ns.append(int(parts[0]))
                ks.append(int(parts[1]))
    return np.array(ns, float), np.array(ks, float)


def fit_stats(x, y, pred, kparams):
    rss = float(np.sum((y - pred) ** 2))
    n = len(y)
    aic = n * math.log(rss / n) + 2 * kparams
    bic = n * math.log(rss / n) + kparams * math.log(n)
    return rss, aic, bic


def main(argv):
    path = argv[1] if len(argv) > 1 else \
        "/home/pedro/Documents/code/geometry_cohomology_gap/results/" \
        "searches/nottingham/abundance.csv"
    n, k = load(path)
    keep = n >= 6
    n, k = n[keep], k[keep]
    ln = np.log(n)
    lnk = np.log(k)
    print("n", n.astype(int))
    print("k", k.astype(int))

    # full-range fits
    fits = {}
    a = np.polyfit(n, lnk, 1)
    fits["E exp_n"] = (np.polyval(a, n), 2)
    b = np.polyfit(ln, lnk, 1)
    fits["P power_n"] = (np.polyval(b, ln), 2)
    Xm = np.vstack([np.ones_like(n), n, ln]).T
    coefm = np.linalg.lstsq(Xm, lnk, rcond=None)[0]
    fits["M mixed"] = (Xm @ coefm, 3)
    # intermediate: log k = A + C (log n)^d, grid over d
    best = None
    for d in np.linspace(0.1, 2.0, 191):
        X = np.vstack([np.ones_like(n), ln ** d]).T
        coef = np.linalg.lstsq(X, lnk, rcond=None)[0]
        rss = float(np.sum((lnk - X @ coef) ** 2))
        if best is None or rss < best[0]:
            best = (rss, d, coef)
    fits["I intermediate"] = (np.vstack([np.ones_like(n), ln ** best[1]]).T
                              @ best[2], 3)
    print(f"\nfull-range fits (n=6..18), intermediate d={best[1]:.2f}")
    print(f"{'model':>15} {'RSS':>10} {'AIC':>8} {'BIC':>8} {'max|res|':>9}")
    for name, (pred, kp) in fits.items():
        rss, aic, bic = fit_stats(n, lnk, pred, kp)
        print(f"{name:>15} {rss:10.4f} {aic:8.2f} {bic:8.2f} "
              f"{np.max(np.abs(lnk - pred)):9.4f}")

    # backtest: fit on n<=15, predict 16..18
    tr = n <= 15
    te = n > 15
    print(f"\nbacktest train n<=15 test n={n[te].astype(int)}")
    for name, kp in (("E exp_n", 2), ("P power_n", 2), ("M mixed", 3)):
        if name == "E exp_n":
            coef = np.polyfit(n[tr], lnk[tr], 1)
            pred = np.polyval(coef, n[te])
        elif name == "P power_n":
            coef = np.polyfit(ln[tr], lnk[tr], 1)
            pred = np.polyval(coef, ln[te])
        else:
            X = np.vstack([np.ones(tr.sum()), n[tr], ln[tr]]).T
            coef = np.linalg.lstsq(X, lnk[tr], rcond=None)[0]
            Xt = np.vstack([np.ones(te.sum()), n[te], ln[te]]).T
            pred = Xt @ coef
        err = np.abs(np.exp(pred) - k[te]) / k[te]
        print(f"  {name:>10} relerr {np.round(err, 3)}")

    # finite-size scaling of the rate
    r = lnk / n
    print("\nrate scaling r_n = log k_n / n")
    print(f"  r values {np.round(r, 4)}")
    for deg in (1, 2):
        X = np.vstack([np.ones_like(n)] + [1.0 / n ** j
                                           for j in range(1, deg + 1)]).T
        coef = np.linalg.lstsq(X, r, rcond=None)[0]
        resid = r - X @ coef
        dof = len(n) - (deg + 1)
        s2 = float(resid @ resid) / dof if dof > 0 else float("nan")
        cov = s2 * np.linalg.inv(X.T @ X)
        se = math.sqrt(cov[0, 0])
        print(f"  {deg+1} params: r_inf = {coef[0]:.4f} +/- {se:.4f} "
              f"(coefs {np.round(coef, 4)})")

    # finite-size scaling of the exponent
    c = lnk / ln
    print("\nexponent scaling c_n = log k_n / log n")
    print(f"  c values {np.round(c, 4)}")
    X = np.vstack([np.ones_like(n), 1.0 / n]).T
    coef = np.linalg.lstsq(X, c, rcond=None)[0]
    resid = c - X @ coef
    s2 = float(resid @ resid) / (len(n) - 2)
    cov = s2 * np.linalg.inv(X.T @ X)
    print(f"  c_inf = {coef[0]:.4f} +/- {math.sqrt(cov[0,0]):.4f}")


if __name__ == "__main__":
    main(sys.argv)
