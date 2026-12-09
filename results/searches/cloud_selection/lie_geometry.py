#!/usr/bin/env python3
"""Lie-theoretic approximations of the cloud trajectory.

Three structures are used.

1. Gaussian Wasserstein half-plane.  Approximating a cloud on
   x = log_3 c by a Gaussian N(m, s^2), the 1D Bures-Wasserstein
   distance is d^2 = (dm)^2 + (ds)^2.  The Gaussian manifold is the
   upper half-plane with the Euclidean metric, and translations and
   the Euclidean rotations of the plane act by isometries.  The
   trajectory's turning angles measure the sawtooth.

2. Hellinger sphere and the orthogonal action.  The unit vectors
   u = sqrt(P)/||sqrt(P)|| live on the sphere.  The orthogonal group
   acts transitively by isometries, and the Fisher-Rao distance is the
   chordal angle.  Principal angles between the subspaces spanned by
   consecutive windows of u vectors give a Grassmannian metric on the
   trajectory.

3. Dually flat exponential family.  The softmax family P_theta has
   natural parameters theta = log P and a flat e-connection: the
   e-geodesic is P_t proportional to P^{1-t} Q^t.  The canonical
   divergence is the Kullback-Leibler divergence, reported here in the
   smoothed symmetric form.

Usage: lie_geometry.py tower_base12_fisher.out
"""
import re, sys, math, csv
import numpy as np
from cloud_geometry import (parse_tower, vec, stats, wasserstein,
                            fisher_rao, bc, jsd, H, EPS, P)

def gaussian_w2(m1, s1, m2, s2):
    return math.sqrt((m1 - m2) ** 2 + (s1 - s2) ** 2)

def metric_turning(D):
    """Comparison angles at each interior point of a metric path."""
    n = len(D)
    out = [0.0]
    for i in range(1, n - 1):
        a, b, c = D[i - 1][i], D[i][i + 1], D[i - 1][i + 1]
        if a < 1e-12 or b < 1e-12:
            out.append(0.0); continue
        cos = (a * a + b * b - c * c) / (2 * a * b)
        out.append(math.acos(max(-1.0, min(1.0, cos))))
    out.append(0.0)
    return out

def sqrt_unit(p):
    u = np.sqrt(p)
    return u / (np.linalg.norm(u) + 1e-15)

def principal_angles(U, V):
    # U, V: lists of unit vectors; return the principal angles
    A = np.array(U).T; B = np.array(V).T
    M = A.T @ B
    sv = np.linalg.svd(M, compute_uv=False)
    sv = np.clip(sv, 0.0, 1.0)
    return [math.acos(x) for x in sv]

def main(path):
    clouds = parse_tower(path)
    Emax = max(int(round(math.log(max(cl), P))) for _, _, _, cl in clouds)
    xs = np.arange(Emax + 1, dtype=float)
    Ps = [vec(cl, order, Emax) for _, order, _, cl in clouds]
    st = [stats(p, xs) for p in Ps]
    ms = [s["mean"] for s in st]
    sds = [math.sqrt(max(s["var"], 0.0)) for s in st]
    n = len(Ps)
    Dfr = [[fisher_rao(Ps[i], Ps[j]) for j in range(n)] for i in range(n)]
    Dw2 = [[wasserstein(Ps[i], Ps[j], xs, 2) for j in range(n)] for i in range(n)]
    turns_fr = metric_turning(Dfr)
    turns_w2 = metric_turning(Dw2)
    print(f"clouds: {len(Ps)}  orders: {clouds[0][1]} to {clouds[-1][1]}")
    print(f"\n{'s':>3} {'mean':>7} {'sd':>7} {'gaussW2':>9} {'exactW2':>8} "
          f"{'FR':>7} {'turnFR':>7} {'turnW2':>7}")
    for i, (s, order, k, cl) in enumerate(clouds):
        if i == 0:
            g = e = 0.0; fr = 0.0
        else:
            g = gaussian_w2(ms[i - 1], sds[i - 1], ms[i], sds[i])
            e = wasserstein(Ps[i - 1], Ps[i], xs, 2)
            fr = fisher_rao(Ps[i - 1], Ps[i])
        print(f"{s:>3} {ms[i]:>7.3f} {sds[i]:>7.3f} {g:>9.4f} {e:>8.4f} "
              f"{fr:>7.4f} {turns_fr[i]:>7.4f} {turns_w2[i]:>7.4f}")
    # Gaussian half-plane geodetic statistics
    L = sum(gaussian_w2(ms[i - 1], sds[i - 1], ms[i], sds[i])
            for i in range(1, len(Ps)))
    print(f"\nGaussian half-plane path length: {L:.4f}")
    print("intrinsic comparison angles (radians), large values mark the sawtooth:")
    print("  FR: " + ", ".join(f"{t:.3f}" for t in turns_fr))
    print("  W2: " + ", ".join(f"{t:.3f}" for t in turns_w2))
    # Grassmannian principal angles between consecutive 3-cloud windows
    U = [sqrt_unit(p) for p in Ps]
    print("\nGrassmannian distance between consecutive 3-cloud windows:")
    for i in range(2, len(U) - 3):
        ang = principal_angles(U[i - 1:i + 2], U[i + 2:i + 5])
        gd = math.sqrt(sum(a * a for a in ang))
        print(f"  s={clouds[i][0]:>2}: principal angles "
              + " ".join(f"{a:.3f}" for a in ang) + f"  geodesic {gd:.4f}")
    # e-geodesic KL and Fisher-Rao, consecutive pairs
    print("\ne-geodesic pairs: KL(P||Q) smoothed, JSD, Fisher-Rao")
    for i in range(1, len(Ps)):
        p = Ps[i - 1] + 1e-9; q = Ps[i] + 1e-9
        p /= p.sum(); q /= q.sum()
        kl = float((p * np.log(p / q)).sum())
        print(f"  s={clouds[i][0]:>2}: KL {kl:.4f}  JSD {jsd(p, q):.4f}  "
              f"FR {fisher_rao(p, q):.4f}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tower_base12_fisher.out")
