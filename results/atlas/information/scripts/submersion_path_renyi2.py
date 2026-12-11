#!/usr/bin/env python3
"""Submersion Fisher path with the Renyi-2 cloud coordinate."""

from __future__ import annotations

import math
import sqlite3
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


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
    rows = list(
        con.execute(
            """
            SELECT r.name, r.tier, r.tier_label, r.n, r.renyi2_entropy,
                   r.renyi2_fisher, r.extension_information,
                   r.gibbs_information, cl.iota, cl.heat_capacity,
                   sp.g_gibbs
            FROM campaign_renyi2 r
            JOIN campaign_level cl ON cl.name = r.name AND cl.n = r.n
            LEFT JOIN submersion_points sp ON sp.name = r.name AND sp.n = r.n
            WHERE r.extension_information IS NOT NULL
              AND r.gibbs_information IS NOT NULL
            ORDER BY r.name, r.n
            """
        )
    )
    print("rows:", len(rows))
    by_family = defaultdict(list)
    for r in rows:
        by_family[r["name"]].append(r)

    # Reference sample for the Gaussian comparison.
    ref = np.array([
        [pts[-1]["renyi2_entropy"], pts[-1]["iota"], pts[-1]["heat_capacity"]]
        for pts in by_family.values()
    ])
    cov = np.cov(ref, rowvar=False, ddof=0)
    gauss = np.linalg.pinv(cov)
    iota_var = float(np.var([pts[-1]["iota"] for pts in by_family.values()]))
    g_iota = 1.0 / iota_var if iota_var > 0 else 1.0
    q_var = float(np.var([pts[-1]["heat_capacity"] for pts in by_family.values()]))
    g_q_fallback = 1.0 / q_var if q_var > 0 else 1.0
    print("reference", len(ref), "g_iota", g_iota, "g_q_fallback", g_q_fallback)

    out = []
    points_out = []
    for name, pts in sorted(by_family.items()):
        pts.sort(key=lambda x: x["n"])
        if len(pts) < 2:
            continue
        coords = [
            (p["renyi2_entropy"], p["iota"], p["heat_capacity"])
            for p in pts
        ]
        metrics = []
        for p in pts:
            gH = p["renyi2_fisher"]
            gG = p["g_gibbs"] if p["g_gibbs"] is not None else g_q_fallback
            inv = np.diag([
                1.0 / gH if gH and gH > 0 else 0.0,
                1.0 / g_iota if g_iota > 0 else 0.0,
                1.0 / gG if gG and gG > 0 else 0.0,
            ])
            metrics.append(inv)
            points_out.append(
                (name, p["n"], p["renyi2_entropy"], p["iota"],
                 p["heat_capacity"], gH, g_iota, gG)
            )
        euc = path_length(coords, [np.eye(3)] * len(coords))
        gau = path_length(coords, [gauss] * len(coords))
        sub = path_length(coords, metrics)
        steps = len(pts) - 1
        out.append((name, pts[0]["n"], pts[-1]["n"], steps,
                    euc, gau, sub, euc/steps, gau/steps, sub/steps))
        print(f"{name:22s} E={euc:.3f} G={gau:.3f} S2={sub:.3f}")

    con.execute("DROP TABLE IF EXISTS submersion_path_renyi2")
    con.execute("""
        CREATE TABLE submersion_path_renyi2 (
          name TEXT PRIMARY KEY, n_first INTEGER, n_last INTEGER, steps INTEGER,
          euclidean_length REAL, gaussian_length REAL, renyi2_length REAL,
          euclidean_per_step REAL, gaussian_per_step REAL, renyi2_per_step REAL)
    """)
    con.executemany("INSERT INTO submersion_path_renyi2 VALUES (?,?,?,?,?,?,?,?,?,?)", out)
    con.execute("DROP TABLE IF EXISTS submersion_points_renyi2")
    con.execute("""
        CREATE TABLE submersion_points_renyi2 (
          name TEXT, n INTEGER, H2 REAL, iota REAL, q REAL,
          g_H2 REAL, g_iota REAL, g_gibbs REAL, PRIMARY KEY (name, n))
    """)
    con.executemany("INSERT INTO submersion_points_renyi2 VALUES (?,?,?,?,?,?,?,?)", points_out)
    con.execute("DROP VIEW IF EXISTS v_submersion_path_renyi2")
    con.execute("CREATE VIEW v_submersion_path_renyi2 AS SELECT * FROM submersion_path_renyi2 ORDER BY renyi2_per_step DESC")
    con.execute("DROP VIEW IF EXISTS v_submersion_points_renyi2")
    con.execute("CREATE VIEW v_submersion_points_renyi2 AS SELECT * FROM submersion_points_renyi2 ORDER BY name, n")
    con.commit()
    con.close()
    print("paths", len(out), "points", len(points_out))


if __name__ == "__main__":
    main()
