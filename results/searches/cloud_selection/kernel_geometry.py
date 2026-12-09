#!/usr/bin/env python3
"""Kernel geometry of the candidate clouds at the critical group.

Reads the per-cocycle transport profiles written by candidate_clouds.g.
For every nonzero cocycle of Q2 (order 729, D = 7) the record contains

    S0, M0, C10 : split count, moved elements and centralizer load of
                  the first lift,
    S1, M1, C11 : the same data for the optimal second lift,
    CLOUD, CLOUD2 : the two child clouds.

The clouds are probability measures P on the centralizer line.  The
Hilbert feature map is Phi(P) = sqrt(P), whose inner product is the
Bhattacharyya coefficient, so Fisher-Rao is the chordal distance on the
sphere.  The transport functionals are linear in P, i.e. in the degree
two Veronese feature of Phi.  The script computes

  * the Hellinger Gram matrix of the 2186 child clouds and its spectrum,
  * kernel PCA coordinates and their correlation with the transport
    functionals and the next-level split S1,
  * kernel ridge regression of S1 from the child cloud, with the
    Hellinger kernel and the linear (transport) kernel, scored by
    leave-one-out R^2,
  * exact checks of the two-level conservation over the full candidate
    set.
"""
import re, sys, math
import numpy as np

P = 3
ORDER1 = int(sys.argv[2]) if len(sys.argv) > 2 else 729
ORDER2 = int(sys.argv[3]) if len(sys.argv) > 3 else 2187

def parse(path):
    rows = []
    for line in open(path, errors="replace"):
        if not line.startswith("ROW "):
            continue
        head, rest = line.split(" CLOUD ", 1)
        cloud1_s, cloud2_s = rest.rsplit(" CLOUD2 ", 1)
        d = {}
        for m in re.finditer(r"([A-Z0-9]+) (-?\d+)", head):
            d[m.group(1)] = int(m.group(2))
        c1 = [(int(a), int(b)) for a, b in re.findall(r"\[\s*(\d+)\s*,\s*(\d+)\s*\]", cloud1_s)]
        c2 = [(int(a), int(b)) for a, b in re.findall(r"\[\s*(\d+)\s*,\s*(\d+)\s*\]", cloud2_s)]
        d['cloud1'] = c1; d['cloud2'] = c2
        rows.append(d)
    return rows

def to_vec(cloud, order, shells):
    Pv = np.zeros(len(shells))
    idx = {c: i for i, c in enumerate(shells)}
    for c, m in cloud:
        Pv[idx[c]] = m / order
    return Pv

def gram(Pmat, kind):
    if kind == 'hellinger':
        S = np.sqrt(Pmat)
        return S @ S.T
    if kind == 'linear':
        return Pmat @ Pmat.T
    raise ValueError(kind)

def krr_loo(K, y, lam):
    n = len(y)
    A = K + lam * np.eye(n)
    Hi = np.linalg.solve(A, K)          # hat matrix H = K (K+lam I)^-1
    fit = Hi @ y
    hd = np.diag(Hi)
    res = (y - fit) / (1.0 - hd)
    ybar = y.mean()
    return 1.0 - np.sum(res**2) / np.sum((y - ybar)**2), fit

def krr_split(K, y, lam, seed=0):
    """80/20 train-test kernel ridge, returns test R^2."""
    rng = np.random.default_rng(seed)
    n = len(y)
    idx = rng.permutation(n)
    nt = int(0.8 * n)
    tr, te = idx[:nt], idx[nt:]
    A = K[np.ix_(tr, tr)] + lam * np.eye(nt)
    alpha = np.linalg.solve(A, y[tr] - y[tr].mean())
    pred = K[np.ix_(te, tr)] @ alpha + y[tr].mean()
    return 1.0 - np.sum((y[te] - pred)**2) / np.sum((y[te] - y[te].mean())**2)

def kpca(K, k=8):
    # center the kernel
    n = K.shape[0]
    one = np.ones((n, n)) / n
    Kc = K - one @ K - K @ one + one @ K @ one
    w, V = np.linalg.eigh(Kc)
    order = np.argsort(w)[::-1]
    w = w[order]; V = V[:, order]
    pos = w > max(1e-10, w[0] * 1e-12)
    w = w[pos]; V = V[:, pos]
    coords = V * np.sqrt(w)
    return w, coords, Kc

def main(path):
    rows = parse(path)
    if not rows:
        print("no ROW lines in", path); return
    print("candidates:", len(rows))
    # shells of the first child clouds
    shells = sorted({c for r in rows for c, m in r['cloud1']})
    Pmat = np.array([to_vec(r['cloud1'], ORDER1, shells) for r in rows])
    S0 = np.array([r['S0'] for r in rows], float)
    S1 = np.array([r['S1'] for r in rows], float)
    M0 = np.array([r['M0'] for r in rows], float)
    M1 = np.array([r['M1'] for r in rows], float)
    C10 = np.array([r['C10'] for r in rows], float)
    C11 = np.array([r['C11'] for r in rows], float)
    a0 = 1 + S0; a1 = 1 + S1
    mass0 = M0 / ORDER1; mass1 = M1 / ORDER2

    # exact two-level invariants over the full candidate set
    print("\ntwo-level transport invariants:")
    from collections import defaultdict
    g = defaultdict(list)
    for i, r in enumerate(rows):
        g[(int(S0[i]), int(S1[i]))].append(i)
    for k in sorted(g):
        idx = g[k]
        ms = mass0[idx] + mass1[idx]
        cs = C10[idx] + C11[idx]
        print(f"  (S0,S1)={k} n={len(idx):5d}  W1sum={2*(a0[idx]+a1[idx]).mean():8.1f}"
              f"  masssum min/max {ms.min():.9f}/{ms.max():.9f}"
              f"  C1sum min/max {cs.min():.0f}/{cs.max():.0f}")
    print("  total W1sum =", np.unique(2*(a0 + a1), return_counts=True))

    # kernels
    print("\nspectrum of the Hellinger Gram matrix:")
    K = gram(Pmat, 'hellinger')
    w, coords, Kc = kpca(K, 8)
    energy = w / w.sum()
    print(f"  rank>{1e-9}: {len(w)}  participation {(w.sum()**2)/np.sum(w**2):.3f}"
          f"  top energies {np.array2string(energy[:6], precision=4)}")
    print("  correlations of the top kernel coordinates with transport data:")
    names = ['S0', 'a0', 'mass0', 'C10', 'S1', 'a1', 'mass1', 'C11']
    vals = [S0, a0, mass0, C10, S1, a1, mass1, C11]
    for j in range(min(6, coords.shape[1])):
        corr = [np.corrcoef(coords[:, j], v)[0, 1] for v in vals]
        print(f"  PC{j+1}: " + "  ".join(f"{n}={c:+.3f}" for n, c in zip(names, corr)))

    # linear reconstruction of the split count from the cloud measure
    X0 = np.column_stack([np.ones(len(Pmat)), Pmat])
    beta, *_ = np.linalg.lstsq(X0, S0, rcond=None)
    pred0 = X0 @ beta
    print(f"\nlinear reconstruction of S0 from the child cloud: R^2 "
          f"{1 - np.sum((S0-pred0)**2)/np.sum((S0-S0.mean())**2):.6f}"
          f"  (dim {X0.shape[1]})")
    # kernel ridge regression of the next-level split
    print("\nkernel ridge regression of S1 from the child cloud:")
    y = S1 - S1.mean()
    for kind in ['hellinger', 'linear']:
        Kk = gram(Pmat, kind)
        best = None
        for lam in [1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0]:
            r2, _ = krr_loo(Kk, y, lam)
            if best is None or r2 > best[1]:
                best = (lam, r2)
        print(f"  {kind:>10}: best lambda {best[0]:g}  LOO R^2 {best[1]:.4f}")
        bestt = None
        for lam in [1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0]:
            r2 = np.mean([krr_split(Kk, S1, lam, seed=s) for s in range(5)])
            if bestt is None or r2 > bestt[1]:
                bestt = (lam, r2)
        print(f"  {kind:>10}: best lambda {bestt[0]:g}  5-fold test R^2 {bestt[1]:.4f}")
    # quadratic baseline
    X = np.column_stack([Pmat, Pmat**2])
    X = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(X, S1, rcond=None)
    pred = X @ beta
    print(f"  quadratic regression on shell masses: train R^2 "
          f"{1 - np.sum((S1-pred)**2)/np.sum((S1-S1.mean())**2):.4f}"
          f"  (dim {X.shape[1]})")

    # regression of moved mass and centralizer load
    print("\nkernel ridge regression, LOO R^2 (Hellinger):")
    for nm, tgt in [('mass1', mass1), ('C11', C11), ('S0', S0), ('mass0', mass0)]:
        yy = tgt - tgt.mean()
        best = None
        for lam in [1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0]:
            r2, _ = krr_loo(K, yy, lam)
            if best is None or r2 > best[1]:
                best = (lam, r2)
        print(f"  {nm:>6}: lambda {best[0]:g}  R^2 {best[1]:.4f}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "candidate_clouds.out")
