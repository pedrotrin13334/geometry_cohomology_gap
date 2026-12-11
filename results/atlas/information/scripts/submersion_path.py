#!/usr/bin/env python3
"""Submersion Fisher metric and path lengths for the campaign curves.

The full statistical manifold has three factors: the class simplex, the
cocycle simplex, and the Gibbs state space.  The profile map sends a point to
(H_cl, iota, q).  The submersion metric on the image is the inverse of the
Gram matrix of the coordinate gradients under the product Fisher metric:

    G_ab = < grad a, grad b >,    g_sub = G^{-1}.

This script computes a diagonal approximation:

  * the class component is the exact Fisher information of the class entropy
    on the class simplex,
  * the Gibbs component is the exact Fisher information of the heat capacity
    under the Kubo-Mori metric, for levels with at most 64 vertices,
  * the extension component is a Gaussian approximation from the atlas
    variance, because the full cocycle distribution is not stored for the
    campaign families.

The path length is compared with the Euclidean and Gaussian lengths on the
same reference sample.
"""

from __future__ import annotations

import csv
import importlib.util
import math
import sqlite3
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

spec = importlib.util.spec_from_file_location("gibbs", HERE / "gibbs_entropy.py")
gibbs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gibbs)


def parse_spectrum(s):
    if not s or s == "-":
        return []
    out = []
    for part in s.split(";"):
        if not part:
            continue
        c, m = part.split(":")
        out.append((int(c), int(m)))
    return out


def class_fisher(spectrum):
    """Fisher information of the class entropy on the class simplex."""
    spec = parse_spectrum(spectrum)
    N = sum(m for c, m in spec)
    if N == 0:
        return None
    total = 0.0
    for c, m in spec:
        total += (m * c * c / N) * (math.log2(c) - 1.0) ** 2
    return total


def gibbs_fisher(perms):
    """Fisher information of q under the Kubo-Mori metric at uniform weights."""
    k = len(perms)
    N = len(perms[0])
    theta = [1.0 / k] * k
    L = gibbs.laplacian(perms, theta, N)
    vals, vecs = np.linalg.eigh(L)
    vals = np.clip(vals, 0.0, None)
    Z = np.exp(-vals).sum()
    rho = np.exp(-vals) / Z
    # X_s = -0.5 (A_s + A_s^T)
    X = []
    for p in perms:
        idx = np.arange(N)
        A = np.zeros((N, N))
        A[p, idx] = 1.0
        X.append(-0.5 * (A + A.T))
    # diagonalize in the eigenbasis
    Xd = [vecs.T @ x @ vecs for x in X]
    # Kubo-Mori metric
    I = np.zeros((k, k))
    for s in range(k):
        for t in range(s, k):
            cov = np.sum(rho * np.diag(Xd[s]) * np.diag(Xd[t])) \
                  - np.sum(rho * np.diag(Xd[s])) * np.sum(rho * np.diag(Xd[t]))
            I[s, t] = cov
            I[t, s] = cov
    # gradient of q = Var(lambda)
    grad = np.zeros(k)
    mean = np.sum(vals) / N
    for s in range(k):
        dlam = np.diag(Xd[s])
        grad[s] = 2.0 * np.sum(vals * dlam) / N - 2.0 * mean * np.sum(dlam) / N
    gqq = float(grad @ I @ grad)
    return gqq if gqq > 0 else None


def path_length(points, metrics):
    total = 0.0
    for i in range(len(points) - 1):
        d = np.array(points[i + 1]) - np.array(points[i])
        inv = 0.5 * (metrics[i] + metrics[i + 1])
        total += float(np.sqrt(max(d @ inv @ d, 0.0)))
    return total


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    # Campaign rows with a class entropy and an atlas spectrum.
    rows = list(
        cur.execute(
            """
            SELECT cl.name, cl.n, cl.class_entropy, cl.iota, cl.heat_capacity,
                   cl.log2_order, l.spectrum
            FROM campaign_level cl
            JOIN presentation p ON p.name = cl.name
            JOIN level l ON l.presentation_id = p.id AND l.n = cl.n
            WHERE cl.class_entropy IS NOT NULL
              AND cl.iota IS NOT NULL
              AND cl.heat_capacity IS NOT NULL
            ORDER BY cl.name, cl.n
            """
        )
    )
    print("rows with cloud, extension, Gibbs:", len(rows))

    actions = gibbs.parse_actions(DATA / "campaign_level_actions.txt")

    # Extension variance from the reference profiles.
    last = {}
    for r in rows:
        last[r["name"]] = r["iota"]
    iota_values = np.array(list(last.values()))
    var_iota = float(np.var(iota_values))
    g_iota = 1.0 / var_iota if var_iota > 0 else 1.0
    print(f"extension variance {var_iota:.6f}, g_iota {g_iota:.4f}")

    # Gibbs variance fallback.
    q_values = np.array([r["heat_capacity"] for r in rows])
    var_q = float(np.var(q_values))
    g_q_fallback = 1.0 / var_q if var_q > 0 else 1.0

    by_family = defaultdict(list)
    for r in rows:
        name, n = r["name"], int(r["n"])
        g_cl = class_fisher(r["spectrum"])
        fam = actions.get((name, 2))
        perms = None
        if fam is not None:
            perms = fam["levels"].get(n)
        g_gibbs = None
        method = "gaussian"
        if perms is not None and len(perms[0]) <= 64:
            g_gibbs = gibbs_fisher(perms)
            if g_gibbs is not None:
                method = "kubo_mori"
        if g_gibbs is None:
            g_gibbs = g_q_fallback
        by_family[name].append(
            {
                "name": name,
                "n": n,
                "H": r["class_entropy"],
                "iota": r["iota"],
                "q": r["heat_capacity"],
                "g_cl": g_cl,
                "g_iota": g_iota,
                "g_gibbs": g_gibbs,
                "method": method,
            }
        )

    # Reference sample for the Gaussian comparison: last point per family.
    ref = np.array([[pts[-1]["H"], pts[-1]["iota"], pts[-1]["q"]] for pts in by_family.values()])
    mu = ref.mean(axis=0)
    cov = np.cov(ref, rowvar=False, ddof=0)
    gauss_metric = np.linalg.pinv(cov)
    print("reference profiles:", len(ref))
    print("mean", mu)
    print("cov\n", cov)

    out = []
    point_rows = []
    for name, pts in sorted(by_family.items()):
        pts.sort(key=lambda x: x["n"])
        if len(pts) < 2:
            continue
        coords = [(p["H"], p["iota"], p["q"]) for p in pts]
        sub_metrics = []
        for p in pts:
            g_cl = p["g_cl"]
            g_g = p["g_gibbs"]
            inv = np.diag([
                1.0 / g_cl if g_cl and g_cl > 0 else 0.0,
                1.0 / p["g_iota"] if p["g_iota"] > 0 else 0.0,
                1.0 / g_g if g_g > 0 else 0.0,
            ])
            sub_metrics.append(inv)
            point_rows.append(
                (
                    name, p["n"], p["H"], p["iota"], p["q"],
                    g_cl, p["g_iota"], g_g, p["method"],
                )
            )
        euc = path_length(coords, [np.eye(3)] * len(coords))
        gauss = path_length(coords, [gauss_metric] * len(coords))
        sub = path_length(coords, sub_metrics)
        steps = len(pts) - 1
        out.append(
            (
                name, pts[0]["n"], pts[-1]["n"], steps,
                euc, gauss, sub, euc / steps, gauss / steps, sub / steps,
            )
        )
        print(
            f"{name:22s} n={pts[0]['n']}..{pts[-1]['n']} "
            f"E={euc:.3f} G={gauss:.3f} S={sub:.3f}"
        )

    con.execute("DROP TABLE IF EXISTS submersion_path")
    con.execute(
        """
        CREATE TABLE submersion_path (
          name TEXT PRIMARY KEY,
          n_first INTEGER,
          n_last INTEGER,
          steps INTEGER,
          euclidean_length REAL,
          gaussian_length REAL,
          submersion_length REAL,
          euclidean_per_step REAL,
          gaussian_per_step REAL,
          submersion_per_step REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO submersion_path VALUES (?,?,?,?,?,?,?,?,?,?)", out
    )
    con.execute("DROP TABLE IF EXISTS submersion_points")
    con.execute(
        """
        CREATE TABLE submersion_points (
          name TEXT,
          n INTEGER,
          H_cl REAL,
          iota REAL,
          q REAL,
          g_class REAL,
          g_iota REAL,
          g_gibbs REAL,
          gibbs_method TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    con.executemany(
        "INSERT INTO submersion_points VALUES (?,?,?,?,?,?,?,?,?)", point_rows
    )
    con.execute("DROP VIEW IF EXISTS v_submersion_path")
    con.execute("CREATE VIEW v_submersion_path AS SELECT * FROM submersion_path ORDER BY submersion_per_step DESC")
    con.execute("DROP VIEW IF EXISTS v_submersion_points")
    con.execute("CREATE VIEW v_submersion_points AS SELECT * FROM submersion_points ORDER BY name, n")
    con.commit()
    con.close()
    print(f"wrote {len(out)} paths, {len(point_rows)} points")


if __name__ == "__main__":
    main()
