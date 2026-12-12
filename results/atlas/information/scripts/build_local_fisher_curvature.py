#!/usr/bin/env python3
"""Local Fisher metric and curvature of the three-axis manifold.

The global Gaussian Fisher metric is constant, so its curvature is
zero.  This script estimates a point-dependent metric.  At a query
point P it takes the k nearest family profiles, builds a Gaussian
kernel with bandwidth equal to the k-th distance, computes the
kernel-weighted covariance Sigma_h(P), and uses

    g(P) = Sigma_h(P)^{-1}

as the local Fisher metric.  The metric field is smoothed on a grid,
differentiated by finite differences, and the Christoffel symbols,
Riemann tensor, Ricci tensor, scalar curvature and the three
coordinate sectional curvatures are computed.  The curvature code is
validated on the stereographic S^3 metric, where the scalar curvature
is 6 and the sectional curvature is 1.

A Gaussian perturbation bootstrap repeats the field and measures the
sign stability of the scalar curvature.

The script writes

  local_fisher_metric       local metric at each family point
  local_fisher_curvature    curvature on the 16 x 16 x 16 grid
  local_fisher_summary      key-value summary

and the report data/LOCAL_FISHER_CURVATURE.md.
"""

from __future__ import annotations

import math
import sqlite3
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

K_NEIGHBOURS = 15
GRID = 16
SMOOTH = 0.8
BOOTSTRAP = 20
NOISE = 0.05


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def load_families(con):
    rows = con.execute(
        """
        SELECT name, tier, tier_label, alpha, iota, heat_capacity,
               log2_order
        FROM campaign_level
        WHERE alpha IS NOT NULL AND iota IS NOT NULL
          AND heat_capacity IS NOT NULL AND log2_order IS NOT NULL
        """
    ).fetchall()
    by_name = defaultdict(list)
    for r in rows:
        by_name[r[0]].append(r)
    out = []
    for name, rs in sorted(by_name.items()):
        out.append(
            {
                "name": name,
                "tier": rs[0][1],
                "tier_label": rs[0][2],
                "alpha": mean([r[3] for r in rs]),
                "iota": mean([r[4] for r in rs]),
                "q": mean([r[5] for r in rs]),
                "log2_order": mean([r[6] for r in rs]),
            }
        )
    return out


def local_metric_at(P, Y):
    d = np.linalg.norm(Y - P, axis=1)
    k = min(K_NEIGHBOURS, len(Y))
    idx = np.argpartition(d, k - 1)[:k]
    h = float(d[idx].max())
    if h < 1e-6:
        h = 1e-6
    w = np.exp(-(d[idx] ** 2) / (2.0 * h * h))
    W = w.sum()
    if W <= 0:
        return np.eye(3), 1.0, h, 0.0
    mu = (w[:, None] * Y[idx]).sum(axis=0) / W
    Z = Y[idx] - mu
    Sigma = (w[:, None, None] * (Z[:, :, None] * Z[:, None, :])).sum(axis=0) / W
    Sigma = Sigma + (1e-4 + 1e-6 * np.trace(Sigma)) * np.eye(3)
    g = np.linalg.inv(Sigma)
    ev = np.linalg.eigvalsh(Sigma)
    cond = float(ev[-1] / max(ev[0], 1e-12))
    eff = float(W * W / (w * w).sum())
    return g, cond, h, eff


def metric_field(Y, grid_points):
    n = len(grid_points)
    g = np.zeros((n, 3, 3))
    cond = np.zeros(n)
    h = np.zeros(n)
    eff = np.zeros(n)
    for i, P in enumerate(grid_points):
        gi, ci, hi, ei = local_metric_at(P, Y)
        g[i] = gi
        cond[i] = ci
        h[i] = hi
        eff[i] = ei
    return g, cond, h, eff


def curvature(g, dg, dx, dy, dz):
    ginv = np.linalg.inv(g)
    shape = g.shape[:-2]
    Gamma = np.zeros(shape + (3, 3, 3))
    for l in range(3):
        for i in range(3):
            for j in range(3):
                Gamma[..., l, i, j] = 0.5 * sum(
                    ginv[..., l, k]
                    * (dg[..., j, k, i] + dg[..., i, k, j]
                       - dg[..., i, j, k])
                    for k in range(3)
                )
    dGamma = np.zeros(shape + (3, 3, 3, 3))
    for l in range(3):
        for i in range(3):
            for j in range(3):
                grads = np.gradient(
                    Gamma[..., l, i, j], dx, dy, dz, edge_order=2
                )
                for k in range(3):
                    dGamma[..., l, i, j, k] = grads[k]

    Riem = np.zeros(shape + (3, 3, 3, 3))
    for rho in range(3):
        for sigma in range(3):
            for mu in range(3):
                for nu in range(3):
                    val = (
                        dGamma[..., rho, nu, sigma, mu]
                        - dGamma[..., rho, mu, sigma, nu]
                    )
                    for lam in range(3):
                        val = val + (
                            Gamma[..., rho, mu, lam]
                            * Gamma[..., lam, nu, sigma]
                            - Gamma[..., rho, nu, lam]
                            * Gamma[..., lam, mu, sigma]
                        )
                    Riem[..., rho, sigma, mu, nu] = val

    Ricci = np.zeros(shape + (3, 3))
    for sigma in range(3):
        for nu in range(3):
            Ricci[..., sigma, nu] = sum(
                Riem[..., rho, sigma, rho, nu] for rho in range(3)
            )
    Riem_low = np.einsum("...rl,...lsmn->...rsmn", g, Riem)
    scalar = np.einsum("...ij,...ij->...", ginv, Ricci)
    k12 = Riem_low[..., 0, 1, 0, 1] / (
        g[..., 0, 0] * g[..., 1, 1] - g[..., 0, 1] ** 2
    )
    k13 = Riem_low[..., 0, 2, 0, 2] / (
        g[..., 0, 0] * g[..., 2, 2] - g[..., 0, 2] ** 2
    )
    k23 = Riem_low[..., 1, 2, 1, 2] / (
        g[..., 1, 1] * g[..., 2, 2] - g[..., 1, 2] ** 2
    )
    return scalar, k12, k13, k23


def sphere_test():
    n = 31
    xs = np.linspace(-1.2, 1.2, n)
    dx = xs[1] - xs[0]
    X, Y, Z = np.meshgrid(xs, xs, xs, indexing="ij")
    r2 = X ** 2 + Y ** 2 + Z ** 2
    om = 2.0 / (1.0 + r2)
    g = np.zeros((n, n, n, 3, 3))
    for i in range(3):
        g[..., i, i] = om ** 2
    dg = np.zeros((n, n, n, 3, 3, 3))
    coord = [X, Y, Z]
    for k in range(3):
        for i in range(3):
            dg[..., i, i, k] = -2.0 * om ** 3 * coord[k]
    scalar, k12, _, _ = curvature(g, dg, dx, dx, dx)
    c = n // 2
    return float(scalar[c, c, c]), float(k12[c, c, c])


def main():
    con = sqlite3.connect(DB)
    families = load_families(con)
    con.close()

    X = np.array([[f["alpha"], f["iota"], f["q"]] for f in families])
    mu = X.mean(axis=0)
    sigma = np.cov(X, rowvar=False, ddof=0)
    L = np.linalg.cholesky(sigma + 1e-10 * np.eye(3))
    Y = np.linalg.solve(L, (X - mu).T).T

    # local metric at the family points
    fam_metrics = []
    for f, p in zip(families, Y):
        g, cond, h, eff = local_metric_at(p, Y)
        fam_metrics.append(
            {
                "name": f["name"], "tier": f["tier"],
                "tier_label": f["tier_label"],
                "alpha": f["alpha"], "iota": f["iota"], "q": f["q"],
                "g11": float(g[0, 0]), "g12": float(g[0, 1]),
                "g13": float(g[0, 2]), "g22": float(g[1, 1]),
                "g23": float(g[1, 2]), "g33": float(g[2, 2]),
                "condition": cond, "bandwidth": h, "effective_n": eff,
            }
        )

    # grid in whitened coordinates
    lo = Y.min(axis=0) - 0.6
    hi = Y.max(axis=0) + 0.6
    axes = [np.linspace(lo[i], hi[i], GRID) for i in range(3)]
    spacing = [axes[i][1] - axes[i][0] for i in range(3)]
    grid_points = [
        np.array([axes[0][i], axes[1][j], axes[2][k]])
        for i in range(GRID) for j in range(GRID) for k in range(GRID)
    ]
    g_flat, cond, h, eff = metric_field(Y, grid_points)
    g = g_flat.reshape(GRID, GRID, GRID, 3, 3)
    cond = cond.reshape(GRID, GRID, GRID)
    h = h.reshape(GRID, GRID, GRID)
    eff = eff.reshape(GRID, GRID, GRID)

    # smooth the metric components
    gs = np.zeros_like(g)
    for i in range(3):
        for j in range(3):
            gs[..., i, j] = gaussian_filter(
                g[..., i, j], sigma=SMOOTH, mode="nearest"
            )
    ev = np.linalg.eigvalsh(gs)
    valid = (
        (cond < 1e6)
        & (ev[..., 0] > 1e-9)
        & np.isfinite(gs).all(axis=(3, 4))
    )
    # also drop the outer boundary layer
    valid[0, :, :] = False
    valid[-1, :, :] = False
    valid[:, 0, :] = False
    valid[:, -1, :] = False
    valid[:, :, 0] = False
    valid[:, :, -1] = False

    dg = np.zeros(gs.shape + (3,))
    for i in range(3):
        for j in range(3):
            grads = np.gradient(
                gs[..., i, j], spacing[0], spacing[1], spacing[2],
                edge_order=2,
            )
            for k in range(3):
                dg[..., i, j, k] = grads[k]

    scalar, k12, k13, k23 = curvature(
        gs, dg, spacing[0], spacing[1], spacing[2]
    )

    # bootstrap
    rng = np.random.default_rng(0)
    boot_scalar = []
    boot_k = []
    for _ in range(BOOTSTRAP):
        Yb = Y + rng.normal(0.0, NOISE, Y.shape)
        gb, condb, hb, effb = metric_field(Yb, grid_points)
        gb = gb.reshape(GRID, GRID, GRID, 3, 3)
        gsb = np.zeros_like(gb)
        for i in range(3):
            for j in range(3):
                gsb[..., i, j] = gaussian_filter(
                    gb[..., i, j], sigma=SMOOTH, mode="nearest"
                )
        dgb = np.zeros(gsb.shape + (3,))
        for i in range(3):
            for j in range(3):
                grads = np.gradient(
                    gsb[..., i, j], spacing[0], spacing[1], spacing[2],
                    edge_order=2,
                )
                for k in range(3):
                    dgb[..., i, j, k] = grads[k]
        sb, kb12, kb13, kb23 = curvature(
            gsb, dgb, spacing[0], spacing[1], spacing[2]
        )
        boot_scalar.append(sb)
        boot_k.append((kb12, kb13, kb23))
    boot_scalar = np.array(boot_scalar)
    boot_k = np.array(boot_k)

    boot_mean = boot_scalar.mean(axis=0)
    boot_std = boot_scalar.std(axis=0)
    signs = np.sign(boot_scalar)
    orig_sign = np.sign(scalar)
    sign_agreement = (signs == orig_sign[None, ...]).mean(axis=0)

    # nearest family and tier for each grid point
    nearest = []
    for P in grid_points:
        d = np.linalg.norm(Y - P, axis=1)
        j = int(np.argmin(d))
        nearest.append(families[j])
    nearest = np.array(nearest, dtype=object).reshape(GRID, GRID, GRID)

    # inverse whitening for reporting
    Xg = (L @ np.array(grid_points).T).T + mu
    Xg = Xg.reshape(GRID, GRID, GRID, 3)

    # tables
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS local_fisher_metric")
    con.execute(
        """
        CREATE TABLE local_fisher_metric (
          name TEXT PRIMARY KEY, tier INTEGER, tier_label TEXT,
          alpha REAL, iota REAL, q REAL,
          g11 REAL, g12 REAL, g13 REAL, g22 REAL, g23 REAL, g33 REAL,
          condition REAL, bandwidth REAL, effective_n REAL
        )
        """
    )
    con.executemany(
        """
        INSERT INTO local_fisher_metric VALUES (
          :name, :tier, :tier_label, :alpha, :iota, :q,
          :g11, :g12, :g13, :g22, :g23, :g33,
          :condition, :bandwidth, :effective_n
        )
        """,
        fam_metrics,
    )

    con.execute("DROP TABLE IF EXISTS local_fisher_curvature")
    con.execute(
        """
        CREATE TABLE local_fisher_curvature (
          ix INTEGER, iy INTEGER, iz INTEGER,
          alpha REAL, iota REAL, q REAL,
          condition REAL, scalar REAL, k12 REAL, k13 REAL, k23 REAL,
          boot_scalar_mean REAL, boot_scalar_std REAL,
          sign_stability REAL, valid INTEGER,
          nearest_family TEXT, nearest_tier TEXT,
          PRIMARY KEY (ix, iy, iz)
        )
        """
    )
    cur_rows = []
    for ix in range(GRID):
        for iy in range(GRID):
            for iz in range(GRID):
                cur_rows.append(
                    (
                        ix, iy, iz,
                        float(Xg[ix, iy, iz, 0]),
                        float(Xg[ix, iy, iz, 1]),
                        float(Xg[ix, iy, iz, 2]),
                        float(cond[ix, iy, iz]),
                        float(scalar[ix, iy, iz]),
                        float(k12[ix, iy, iz]),
                        float(k13[ix, iy, iz]),
                        float(k23[ix, iy, iz]),
                        float(boot_mean[ix, iy, iz]),
                        float(boot_std[ix, iy, iz]),
                        float(sign_agreement[ix, iy, iz]),
                        1 if valid[ix, iy, iz] else 0,
                        nearest[ix, iy, iz]["name"],
                        nearest[ix, iy, iz]["tier_label"],
                    )
                )
    con.executemany(
        "INSERT INTO local_fisher_curvature VALUES "
        "(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        cur_rows,
    )

    vmask = valid
    vals = scalar[vmask]
    k12v = k12[vmask]
    k13v = k13[vmask]
    k23v = k23[vmask]
    agree = sign_agreement[vmask]
    summary = [
        ("families", str(len(families))),
        ("grid", str(GRID)),
        ("grid_points", str(GRID ** 3)),
        ("valid_points", str(int(vmask.sum()))),
        ("valid_fraction", f"{float(vmask.mean()):.6f}"),
        ("condition_median", f"{float(np.median(cond[vmask])):.6f}"),
        ("condition_max", f"{float(np.max(cond[vmask])):.6f}"),
        ("scalar_mean", f"{float(np.mean(vals)):.6f}"),
        ("scalar_median", f"{float(np.median(vals)):.6f}"),
        ("scalar_min", f"{float(np.min(vals)):.6f}"),
        ("scalar_max", f"{float(np.max(vals)):.6f}"),
        ("scalar_positive_fraction", f"{float((vals > 0).mean()):.6f}"),
        ("k12_mean", f"{float(np.mean(k12v)):.6f}"),
        ("k13_mean", f"{float(np.mean(k13v)):.6f}"),
        ("k23_mean", f"{float(np.mean(k23v)):.6f}"),
        ("k12_positive_fraction", f"{float((k12v > 0).mean()):.6f}"),
        ("k13_positive_fraction", f"{float((k13v > 0).mean()):.6f}"),
        ("k23_positive_fraction", f"{float((k23v > 0).mean()):.6f}"),
        ("sign_stability_mean", f"{float(np.mean(agree)):.6f}"),
        ("sign_stability_above_0_8", f"{float((agree >= 0.8).mean()):.6f}"),
        ("boot_std_median", f"{float(np.median(boot_std[vmask])):.6f}"),
        ("sphere_scalar", f"{sphere_test()[0]:.6f}"),
        ("sphere_k12", f"{sphere_test()[1]:.6f}"),
    ]
    con.execute("DROP TABLE IF EXISTS local_fisher_summary")
    con.execute(
        "CREATE TABLE local_fisher_summary (item TEXT PRIMARY KEY, value TEXT)"
    )
    con.executemany("INSERT INTO local_fisher_summary VALUES (?,?)", summary)
    con.commit()
    con.close()

    # curvature by tier
    tier_scalar = defaultdict(list)
    for ix in range(GRID):
        for iy in range(GRID):
            for iz in range(GRID):
                if valid[ix, iy, iz]:
                    tier_scalar[nearest[ix, iy, iz]["tier_label"]].append(
                        float(scalar[ix, iy, iz])
                    )

    def fmt(x, digits=3):
        return "-" if x is None else f"{x:.{digits}f}"

    sp_s, sp_k = sphere_test()
    lines = [
        "# Local Fisher metric and curvature",
        "",
        "The global Gaussian Fisher metric is constant and therefore",
        "flat. This is the point-dependent version. At each query point",
        "the k nearest family profiles define a Gaussian kernel with",
        "bandwidth equal to the k-th distance. The kernel-weighted",
        "covariance `Sigma_h(P)` gives the local metric",
        "`g(P) = Sigma_h(P)^{-1}`.",
        "",
        "## Method",
        "",
        f"* {len(families)} family mean profiles, whitened by the global",
        "  covariance.",
        f"* k = {K_NEIGHBOURS} nearest neighbours.",
        f"* {GRID} x {GRID} x {GRID} grid.",
        f"* Metric components smoothed with Gaussian sigma {SMOOTH}.",
        "* Curvature from finite differences: Christoffel symbols,",
        "  Riemann tensor, Ricci tensor, scalar curvature and the three",
        "  coordinate sectional curvatures.",
        f"* Curvature code validated on stereographic S^3: scalar "
        f"{sp_s:.3f}, K12 {sp_k:.3f}.",
        "",
        "## Coverage",
        "",
        f"* {int(vmask.sum())} valid grid points out of {GRID ** 3}",
        f"  ({100.0 * vmask.mean():.1f}%).",
        f"* Condition number median {np.median(cond[vmask]):.2f}, "
        f"maximum {np.max(cond[vmask]):.2f}.",
        "* Invalid points are extrapolation regions, ill-conditioned",
        "  local covariances, or the outer grid boundary.",
        "",
        "## Curvature",
        "",
        "| statistic | value |",
        "|---|---|",
        f"| scalar mean | {np.mean(vals):.3f} |",
        f"| scalar median | {np.median(vals):.3f} |",
        f"| scalar range | {np.min(vals):.3f} to {np.max(vals):.3f} |",
        f"| scalar positive fraction | {(vals > 0).mean():.3f} |",
        f"| K12 mean | {np.mean(k12v):.3f} |",
        f"| K13 mean | {np.mean(k13v):.3f} |",
        f"| K23 mean | {np.mean(k23v):.3f} |",
        f"| K12 positive fraction | {(k12v > 0).mean():.3f} |",
        f"| K13 positive fraction | {(k13v > 0).mean():.3f} |",
        f"| K23 positive fraction | {(k23v > 0).mean():.3f} |",
        "",
        "## Bootstrap stability",
        "",
        f"Each run perturbs the whitened family profiles by Gaussian",
        f"noise sigma={NOISE} and recomputes the metric field and the",
        "curvature.",
        "",
        f"* Mean sign agreement with the original: {np.mean(agree):.3f}.",
        f"* Fraction of valid points with sign agreement >= 0.8: "
        f"{(agree >= 0.8).mean():.3f}.",
        f"* Median bootstrap standard deviation of the scalar: "
        f"{np.median(boot_std[vmask]):.3f}.",
        "",
        "## Curvature by regime",
        "",
        "| nearest tier | valid points | mean scalar | positive fraction |",
        "|---|---|---|---|",
    ]
    for tier in sorted(tier_scalar):
        arr = np.array(tier_scalar[tier])
        lines.append(
            f"| {tier} | {len(arr)} | {arr.mean():.3f} | "
            f"{(arr > 0).mean():.3f} |"
        )

    lines += [
        "",
        "## Reading the result",
        "",
        "* Positive scalar curvature means the local trade-offs bend like",
        "  a sphere: nearby information profiles converge. Negative",
        "  scalar curvature means they bend like a saddle: the axes",
        "  trade off in opposite directions in different neighbourhoods.",
        "* The three sectional curvatures separate the coordinate",
        "  planes. K12 is the alpha-iota plane, K13 the alpha-q plane,",
        "  K23 the iota-q plane. Their signs can differ.",
        "* The tier table shows which regimes carry which curvature.",
        "  The automata region dominates the sample, so it dominates",
        "  the valid grid.",
        "",
        "## Caveats",
        "",
        "* The local covariance is a kernel estimate from 15 points.",
        "  The bandwidth is adaptive, but the estimate is noisy.",
        "* The curvature is a second derivative of a smoothed field.",
        "  Noise is amplified. The bootstrap sign stability is the",
        "  relevant reliability measure, not the point value.",
        "* The local Gaussian model is an approximation to the full",
        "  Fisher metric of the class-size distribution.",
        "* The grid is in the whitened chart. Curvature is a scalar",
        "  invariant, but the smoothing is chart-dependent.",
        "",
        "The tables are `local_fisher_metric`,",
        "`local_fisher_curvature` and `local_fisher_summary`.",
    ]
    (DATA / "LOCAL_FISHER_CURVATURE.md").write_text("\n".join(lines) + "\n")
    print(f"valid points: {int(vmask.sum())}/{GRID ** 3}")
    print(f"scalar mean={np.mean(vals):.3f}, median={np.median(vals):.3f}, "
          f"positive fraction={(vals > 0).mean():.3f}")
    print(f"sign stability mean={np.mean(agree):.3f}, "
          f"above 0.8={(agree >= 0.8).mean():.3f}")
    print(f"sphere test: scalar={sp_s:.3f}, K12={sp_k:.3f}")


if __name__ == "__main__":
    main()
