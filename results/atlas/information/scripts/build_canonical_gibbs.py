#!/usr/bin/env python3
"""Canonical Fisher-colored orbital Gibbs coordinate.

Builds the weighted orbital graph from the CGO lines, forms the normalized
Laplacian, and computes its spectral variance (heat capacity), second moment
and spectral gap.  Compares with the generating-set heat capacity.
"""

from __future__ import annotations

import ast
import csv
import math
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def parse_colors(s):
    inner = s.strip()
    if inner.startswith("["):
        inner = inner[1:-1]
    return [int(x) for x in re.findall(r"-?\d+", inner)]


def main():
    levels = {}
    orbitals = defaultdict(list)
    for path in [DATA / "canonical_gibbs_raw.log", DATA / "fiber_canonical_raw.log"]:
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            if line.startswith("CGH\t"):
                _, name, n, order, points, norb, b1 = line.split("\t")
                levels[(name, int(n))] = {
                    "order": int(order), "points": int(points),
                    "orbitals": int(norb), "b1": int(b1),
                }
            elif line.startswith("CGO\t"):
                parts = line.split("\t")
                if len(parts) != 7:
                    continue
                _, name, n, idx, size, colors, pairs = parts
                orbitals[(name, int(n))].append(
                    {"size": int(size), "colors": parse_colors(colors), "pairs": pairs}
                )

    gibbs = {}
    fiber_path = DATA / "fiber_tower_gibbs.tsv"
    if fiber_path.exists():
        with fiber_path.open() as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                if r["weight"] == "uniform" and r["heat_capacity"]:
                    gibbs[(r["name"], int(r["n"]))] = float(r["heat_capacity"])
    with (DATA / "gibbs_entropy.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["weight"] == "uniform" and r["heat_capacity"]:
                gibbs[(r["name"], int(r["n"]))] = float(r["heat_capacity"])

    rows = []
    for (name, n), meta in sorted(levels.items()):
        N = meta["points"]
        order = meta["order"]
        colors_by_pair = {}
        for orb in orbitals[(name, n)]:
            for pair in orb["pairs"].split(";"):
                if not pair:
                    continue
                u, v = pair.split(",")
                colors_by_pair[(int(u) - 1, int(v) - 1)] = orb["colors"]
        W = np.zeros((N, N))
        for u in range(N):
            for v in range(u + 1, N):
                cu = colors_by_pair.get((u, v), [])
                cv = colors_by_pair.get((v, u), [])
                colors = set(cu) | set(cv)
                w = sum(1.0 - c / order for c in colors)
                W[u, v] = W[v, u] = w
        deg = W.sum(axis=1)
        inv = np.zeros(N)
        nz = deg > 0
        inv[nz] = 1.0 / np.sqrt(deg[nz])
        L = np.eye(N) - (inv[:, None] * W * inv[None, :])
        vals = np.linalg.eigvalsh(L)
        q = float(np.var(vals))
        m2 = float(np.mean(vals ** 2))
        mean = float(np.mean(vals))
        gap = float(vals[1]) if N > 1 else 0.0

        # Color-layer Laplacians: one normalized Laplacian per centralizer
        # color.  This keeps the color information that the union-weight
        # scalarization collapses.
        all_colors = sorted({c for cols in colors_by_pair.values() for c in cols})
        layer_qs, layer_dims, layer_gaps, all_eigs = [], [], [], []
        for c in all_colors:
            Ac = np.zeros((N, N))
            for u in range(N):
                for v in range(u + 1, N):
                    cu = colors_by_pair.get((u, v), [])
                    cv = colors_by_pair.get((v, u), [])
                    if c in (set(cu) | set(cv)):
                        Ac[u, v] = Ac[v, u] = 1.0
            d = Ac.sum(axis=1)
            invc = np.zeros(N)
            nzc = d > 0
            invc[nzc] = 1.0 / np.sqrt(d[nzc])
            Lc = np.eye(N) - (invc[:, None] * Ac * invc[None, :])
            ev = np.linalg.eigvalsh(Lc)
            layer_qs.append(float(np.var(ev)))
            layer_dims.append(N)
            layer_gaps.append(float(ev[1]) if N > 1 else 0.0)
            all_eigs.extend(ev.tolist())
        q_layers_mean = (
            sum(d * q for d, q in zip(layer_dims, layer_qs)) / sum(layer_dims)
            if layer_dims else None
        )
        q_layers_union = float(np.var(all_eigs)) if all_eigs else None
        mean_layer_gap = float(np.mean(layer_gaps)) if layer_gaps else None
        q_gs = gibbs.get((name, n))
        ratio = (q / q_gs) if q_gs and q_gs > 0 else None
        rows.append((name, n, order, N, meta["orbitals"], meta["b1"],
                     q, m2, mean, gap, q_gs, ratio,
                     q_layers_mean, q_layers_union, len(all_colors), mean_layer_gap))
        ql = f"{q_layers_mean:.6f}" if q_layers_mean is not None else "None"
        print(f"{name:12s} n={n} q_can={q:.6f} q_layers={ql} "
              f"q_gs={q_gs} colors={len(all_colors)} gap={gap:.6f}")

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS canonical_gibbs")
    con.execute("""
        CREATE TABLE canonical_gibbs (
          name TEXT, n INTEGER, order_text TEXT, points INTEGER,
          orbitals INTEGER, b1 INTEGER,
          q_canonical REAL, m2_canonical REAL, mean_canonical REAL,
          gap_canonical REAL, q_generating_set REAL, ratio REAL,
          q_layers_mean REAL, q_layers_union REAL, n_colors INTEGER,
          mean_layer_gap REAL,
          PRIMARY KEY (name, n))
    """)
    con.executemany("INSERT INTO canonical_gibbs VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", rows)
    con.execute("DROP VIEW IF EXISTS v_canonical_gibbs")
    con.execute("CREATE VIEW v_canonical_gibbs AS SELECT * FROM canonical_gibbs ORDER BY name, n")
    con.commit()
    con.close()
    print("canonical_gibbs:", len(rows))


if __name__ == "__main__":
    main()