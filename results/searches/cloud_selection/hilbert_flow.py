#!/usr/bin/env python3
"""Intrinsic function-space embedding and flow for the clouds.

Two distribution metrics are realized as Euclidean norms on feature
spaces, so no arbitrary Euclidean coordinates are used.

* Hellinger / Fisher-Rao: the square-root density u = sqrt(P) lies in
  L^2, and ||u_P - u_Q||_2^2 = 2(1 - BC).

* Wasserstein-2 on the line: the quantile function q_P lies in
  L^2([0,1]), and ||q_P - q_Q||_2^2 = W2(P,Q)^2.  This is the
  Brenier/McCann isometry.  The space of quantile functions is
  infinite-dimensional, the clouds are vectors, and the straight line
  (1-t)q_P + t q_Q is the displacement interpolation, whose induced
  measures are the W2 geodesic.

The W2 kernel K(P,Q) = exp(-W2(P,Q)^2/(2 sigma^2)) is a Gaussian
kernel on the quantile vectors, hence positive definite.  Together
with the Hellinger kernel BC it gives a combined kernel whose RKHS is
infinite-dimensional and intrinsic.

Usage: hilbert_flow.py tower_base12_fisher.out
"""
import sys, math
import numpy as np
from cloud_geometry import parse_tower, vec, stats, bc, jsd, H, EPS, P

M = 2000  # quantile grid

def quantile(p, xs, us):
    cp = np.cumsum(p)
    idx = np.searchsorted(cp, us, side="right")
    idx = np.clip(idx, 0, len(xs) - 1)
    return xs[idx]

def w2_from_quantiles(qp, qq):
    return float(np.sqrt(np.mean((qp - qq) ** 2)))

def measure_from_quantile(qt, xs):
    # quantile values lie on xs; the mass is the fraction of u points
    counts = np.zeros(len(xs))
    for v in qt:
        counts[int(round(v))] += 1.0 / len(qt)
    return counts

def main(path, sigma=None):
    clouds = parse_tower(path)
    Emax = max(int(round(math.log(max(cl), P))) for _, _, _, cl in clouds)
    xs = np.arange(Emax + 1, dtype=float)
    Ps = [vec(cl, order, Emax) for _, order, _, cl in clouds]
    us = (np.arange(M) + 0.5) / M
    Qs = [quantile(p, xs, us) for p in Ps]
    n = len(Ps)
    W2 = np.array([[w2_from_quantiles(Qs[i], Qs[j]) for j in range(n)]
                   for i in range(n)])
    B = np.array([[bc(Ps[i], Ps[j]) for j in range(n)] for i in range(n)])
    # W2 kernel
    if sigma is None:
        vals = W2[W2 > 0]
        sigma = float(np.median(vals)) if len(vals) else 1.0
    K = np.exp(-W2 ** 2 / (2 * sigma ** 2))
    print(f"clouds: {n}  shells: {Emax+1}  sigma_W2: {sigma:.4f}")
    print(f"W2 kernel Gram rank: {np.linalg.matrix_rank(K)} of {n}")
    print(f"combined BC + W2 kernel rank: {np.linalg.matrix_rank(B + K)}")
    # check the isometry against the exact discrete W2
    from cloud_geometry import wasserstein
    err = max(abs(W2[i, j] - wasserstein(Ps[i], Ps[j], xs, 2))
              for i in range(n) for j in range(n))
    print(f"max |quantile W2 - discrete W2|: {err:.2e}")
    # path lengths and displacement flow
    Lw = sum(W2[i - 1, i] for i in range(1, n))
    print(f"\nW2 path length along the tower: {Lw:.4f}")
    print("\ndisplacement interpolation from the first to the last cloud:")
    print(f"  W2(P0,P1) = {W2[0, n-1]:.6f}")
    for k in range(11):
        t = k / 10
        qt = (1 - t) * Qs[0] + t * Qs[n - 1]
        Pt = measure_from_quantile(qt, xs)
        st = stats(Pt, xs)
        d0 = math.sqrt(t * t) * W2[0, n - 1]
        d1 = math.sqrt((1 - t) ** 2) * W2[0, n - 1]
        print(f"  t={t:.2f}  W2_to_start={d0:.5f}  W2_to_target={d1:.5f}  "
              f"mean={st['mean']:.3f}  var={st['var']:.3f}  H={st['H']:.4f}")
    # spherical geometry of the normalized quantile vectors
    nrm = [q / (np.linalg.norm(q) + 1e-15) for q in Qs]
    G = np.array([[float(nrm[i] @ nrm[j]) for j in range(n)] for i in range(n)])
    ang = math.acos(max(-1.0, min(1.0, G[0, n - 1])))
    print(f"\nangle between the first and last quantile vectors: {ang:.4f} rad")
    # kernel ridge regression of k from the combined kernel
    y = np.array([0.0 if k is None else float(k) for _, _, k, _ in clouds])
    Kc = B + K
    lam = 1e-3
    A = Kc + lam * np.eye(n)
    alpha = np.linalg.solve(A, y - y.mean())
    fit = Kc @ alpha + y.mean()
    r2 = 1.0 - ((y - fit) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    print(f"\nkernel ridge of k on BC + W2 kernel: train R^2 {r2:.4f}")
    # leave-one-out
    Hi = np.linalg.solve(A, Kc)
    res = (y - Hi @ y) / (1 - np.diag(Hi))
    r2loo = 1.0 - (res ** 2).sum() / ((y - y.mean()) ** 2).sum()
    print(f"kernel ridge leave-one-out R^2: {r2loo:.4f}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tower_base12_fisher.out")
