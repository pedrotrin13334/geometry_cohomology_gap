#!/usr/bin/env python3
"""Fisher-information path lengths for the level curves.

The three-axis profile P_n = (alpha_n, iota_n, q_n) is embedded in a
Gaussian statistical manifold with mean mu and covariance Sigma estimated
from the atlas.  The Fisher metric of that model is Sigma^{-1}.  The level
tower is a polyline in the manifold, and its Fisher length is the
Mahalanobis length of the polyline:

    L_F = sum_n sqrt( dP_n^T Sigma^{-1} dP_n ).

The diagonal version uses only the variances and is more stable for a small
sample.  The Euclidean length is the flat metric reference.

This is the Gaussian approximation to the full product Fisher metric.  The
next layer is the intrinsic Gibbs/Kubo-Mori path.
"""

from __future__ import annotations

import csv
import json
import sqlite3
from collections import defaultdict
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parent.parent / "data"
DB = DATA / "atlas_extended.sqlite"
OUT = DATA / "fisher_path.tsv"
OUT_JSON = DATA / "fisher_path.json"


def load_profiles(con):
    rows = []
    cur = con.execute(
        """
        SELECT name, n, cloud_alpha, iota, heat_capacity
        FROM tree_axis
        WHERE cloud_alpha IS NOT NULL AND iota IS NOT NULL
          AND heat_capacity IS NOT NULL
        ORDER BY name, n
        """
    )
    for name, n, a, i, q in cur:
        rows.append((name, int(n), float(a), float(i), float(q)))
    cur = con.execute(
        """
        SELECT name, n, alpha, extension_Ialpha, order_log2, heat_capacity
        FROM growing_rank_axis
        WHERE alpha IS NOT NULL AND order_log2 > 0
        ORDER BY n
        """
    )
    for name, n, a, ia, lo, q in cur:
        iota = float(ia) / float(lo)
        rows.append((name, int(n), float(a), iota, float(q)))
    return rows


def path_lengths(points, metric):
    total = 0.0
    for p, q in zip(points, points[1:]):
        d = np.array(q) - np.array(p)
        total += float(np.sqrt(max(d @ metric @ d, 0.0)))
    return total


def main():
    con = sqlite3.connect(DB)
    rows = load_profiles(con)
    by_family = defaultdict(list)
    for name, n, a, i, q in rows:
        by_family[name].append((n, (a, i, q)))
    for name in by_family:
        by_family[name].sort()

    # Reference sample: the last point of each family.
    last_points = np.array([pts[-1][1] for pts in by_family.values()])
    mu = last_points.mean(axis=0)
    sigma = np.cov(last_points, rowvar=False, ddof=0)
    diag = np.diag(np.diag(sigma))
    print("mean", mu)
    print("sigma\n", sigma)
    print("diag", np.diag(diag))

    pinv = np.linalg.pinv(sigma)
    diag_inv = np.linalg.pinv(diag)

    out = []
    out_json = {"mean": mu.tolist(), "sigma": sigma.tolist(), "paths": {}}
    for name, pts in sorted(by_family.items()):
        coords = [p for _, p in pts]
        levels = [n for n, _ in pts]
        euc = path_lengths(coords, np.eye(3))
        fish_diag = path_lengths(coords, diag_inv)
        fish_full = path_lengths(coords, pinv)
        steps = max(len(levels) - 1, 1)
        out.append(
            {
                "name": name,
                "n_first": levels[0],
                "n_last": levels[-1],
                "n_points": len(levels),
                "steps": steps,
                "euclidean_length": euc,
                "fisher_length_diag": fish_diag,
                "fisher_length_full": fish_full,
                "euclidean_per_step": euc / steps,
                "fisher_diag_per_step": fish_diag / steps,
                "fisher_full_per_step": fish_full / steps,
            }
        )
        out_json["paths"][name] = {
            "levels": levels,
            "points": coords,
            "euclidean_length": euc,
            "fisher_length_diag": fish_diag,
            "fisher_length_full": fish_full,
        }
        print(
            f"{name:20s} levels {levels[0]}..{levels[-1]} "
            f"E={euc:.4f} Fdiag={fish_diag:.4f} Ffull={fish_full:.4f}"
        )

    cols = list(out[0].keys())
    with OUT.open("w") as fh:
        fh.write("\t".join(cols) + "\n")
        for r in out:
            fh.write("\t".join(str(r[c]) for c in cols) + "\n")
    OUT_JSON.write_text(json.dumps(out_json, indent=2))
    print(f"wrote {OUT}")
    print(f"wrote {OUT_JSON}")

    # Atlas table
    con.execute("DROP TABLE IF EXISTS fisher_path")
    con.execute(
        """
        CREATE TABLE fisher_path (
          name TEXT PRIMARY KEY,
          n_first INTEGER,
          n_last INTEGER,
          n_points INTEGER,
          steps INTEGER,
          euclidean_length REAL,
          fisher_length_diag REAL,
          fisher_length_full REAL,
          euclidean_per_step REAL,
          fisher_diag_per_step REAL,
          fisher_full_per_step REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO fisher_path VALUES (?,?,?,?,?,?,?,?,?,?,?)",
        [
            (
                r["name"],
                r["n_first"],
                r["n_last"],
                r["n_points"],
                r["steps"],
                r["euclidean_length"],
                r["fisher_length_diag"],
                r["fisher_length_full"],
                r["euclidean_per_step"],
                r["fisher_diag_per_step"],
                r["fisher_full_per_step"],
            )
            for r in out
        ],
    )
    con.execute("DROP VIEW IF EXISTS v_fisher_path")
    con.execute("CREATE VIEW v_fisher_path AS SELECT * FROM fisher_path ORDER BY name")

    con.execute("DROP TABLE IF EXISTS fisher_path_points")
    con.execute(
        """
        CREATE TABLE fisher_path_points (
          name TEXT,
          n INTEGER,
          alpha REAL,
          iota REAL,
          q REAL,
          PRIMARY KEY (name, n)
        )
        """
    )
    point_rows = [
        (name, n, float(p[0]), float(p[1]), float(p[2]))
        for name, pts in sorted(by_family.items())
        for n, p in pts
    ]
    con.executemany(
        "INSERT INTO fisher_path_points VALUES (?,?,?,?,?)", point_rows
    )
    con.execute("DROP VIEW IF EXISTS v_fisher_path_points")
    con.execute(
        "CREATE VIEW v_fisher_path_points AS "
        "SELECT * FROM fisher_path_points ORDER BY name, n"
    )

    con.execute("DROP TABLE IF EXISTS fisher_metric")
    con.execute(
        """
        CREATE TABLE fisher_metric (
          id INTEGER PRIMARY KEY,
          mean_json TEXT,
          covariance_json TEXT,
          diagonal_json TEXT,
          reference_points INTEGER
        )
        """
    )
    con.execute(
        "INSERT INTO fisher_metric VALUES (1,?,?,?,?)",
        (
            json.dumps(mu.tolist()),
            json.dumps(sigma.tolist()),
            json.dumps(np.diag(diag).tolist()),
            len(last_points),
        ),
    )
    con.execute("DROP VIEW IF EXISTS v_fisher_metric")
    con.execute("CREATE VIEW v_fisher_metric AS SELECT * FROM fisher_metric")
    con.commit()
    con.close()


if __name__ == "__main__":
    main()
