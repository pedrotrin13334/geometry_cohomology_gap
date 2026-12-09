#!/usr/bin/env python3
"""Localize the cloud problem in a low-dimensional intrinsic chart.

The combined kernel BC + exp(-W2^2/(2 sigma^2)) is intrinsic.  Kernel
PCA of the tower clouds plus the four critical-group child states gives
coordinates.  The question is whether log k and the split behavior are
functions of a few coordinates.  If they are, the problem localizes to
a small region of the cloud manifold.

Usage: cloud_localize.py tower_base12_fisher.out candidate_clouds.out
"""
import re, sys, math
import numpy as np
from cloud_geometry import (parse_tower, vec, stats, bc, wasserstein,
                            fisher_rao, H, EPS, P)
from hilbert_flow import quantile, w2_from_quantiles

M = 1000

def parse_candidate_states(path, base_k=41):
    rows = [l for l in open(path, errors="replace") if l.startswith("ROW ")]
    states = {}
    for l in rows:
        s0 = int(re.search(r"S0 (\d+)", l).group(1))
        spec = l.split(" CLOUD ", 1)[1].split(" CLOUD2 ", 1)[0].strip()
        states[spec] = base_k + 2 * (1 + s0)
    return [(k, spec) for spec, k in states.items()]

def main(tower_path, cand_path):
    clouds = parse_tower(tower_path)
    Emax = max(int(round(math.log(max(cl), P))) for _, _, _, cl in clouds)
    xs = np.arange(Emax + 1, dtype=float)
    us = (np.arange(M) + 0.5) / M
    Ps = [vec(cl, order, Emax) for _, order, _, cl in clouds]
    ks = [float(k) if k else np.nan for _, _, k, _ in clouds]
    labels = [f"tower s={s}" for s, _, _, _ in clouds]
    # add the four critical-group child states
    for k, spec in parse_candidate_states(cand_path):
        cl = {int(a): int(b) for a, b in
              re.findall(r"\[\s*(\d+)\s*,\s*(\d+)\s*\]", spec)}
        Ps.append(vec(cl, 3 ** 7, Emax))
        ks.append(float(k))
        labels.append(f"crit k={k}")
    n = len(Ps)
    Qs = [quantile(p, xs, us) for p in Ps]
    W2 = np.array([[w2_from_quantiles(Qs[i], Qs[j]) for j in range(n)]
                   for i in range(n)])
    B = np.array([[bc(Ps[i], Ps[j]) for j in range(n)] for i in range(n)])
    vals = W2[W2 > 0]
    sig = float(np.median(vals))
    K = B + np.exp(-W2 ** 2 / (2 * sig ** 2))
    one = np.ones((n, n)) / n
    Kc = K - one @ K - K @ one + one @ K @ one
    w, V = np.linalg.eigh(Kc)
    idx = np.argsort(w)[::-1]
    w = w[idx]; V = V[:, idx]
    pos = w > max(1e-12, w[0] * 1e-12)
    w = w[pos]; V = V[:, pos]
    coords = V * np.sqrt(w)
    tot = w.sum()
    print(f"clouds: {n}  effective dimension (participation): "
          f"{(w.sum()**2)/(w**2).sum():.3f}")
    print("spectrum:", ", ".join(f"{x/tot:.3f}" for x in w[:6]))
    # regress log k on the first d coordinates
    y = np.log(np.array(ks))
    ok = np.isfinite(y)
    print(f"\n{'d':>2} {'R2(log k)':>10}")
    for d in range(1, min(6, coords.shape[1]) + 1):
        X = np.column_stack([np.ones(ok.sum()), coords[ok, :d]])
        beta, *_ = np.linalg.lstsq(X, y[ok], rcond=None)
        pred = X @ beta
        r2 = 1 - ((y[ok] - pred) ** 2).sum() / ((y[ok] - y[ok].mean()) ** 2).sum()
        print(f"{d:>2} {r2:>10.4f}")
    print("\nchart coordinates:")
    for i in range(n):
        c = coords[i]
        print(f"  {labels[i]:>14}  " + "  ".join(f"{c[j]:+.3f}"
                                                 for j in range(min(3, coords.shape[1]))))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tower_base12_fisher.out",
         sys.argv[2] if len(sys.argv) > 2 else "candidate_clouds.out")
