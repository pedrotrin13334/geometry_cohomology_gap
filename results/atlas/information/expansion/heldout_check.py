#!/usr/bin/env python3
"""Out-of-sample check for the d=11,12 fixed towers.

Training set: the old atlas registry (d <= 10). Held-out points: the
constructed V_d level-2 groups at d=11,12, axis (alpha2, 1/(d+1), q2).
The query is the same standardized section: nearest old point under the
Fisher-Mahalanobis metric. The residual measures the chart extension.
The alpha2 trend is fitted on d=4..10 and extrapolated to d=11,12.
"""

from __future__ import annotations

import json
import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parent / "data" / "atlas_extended.sqlite"
OUT = HERE / "heldout_check.json"


def mat_inv3(m):
    a, b, c = m[0]
    d, e, f = m[1]
    g, h, i = m[2]
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    adj = [
        [e * i - f * h, c * h - b * i, b * f - c * e],
        [f * g - d * i, a * i - c * g, c * d - a * f],
        [d * h - e * g, b * g - a * h, a * e - b * d],
    ]
    return [[adj[r][s] / det for s in range(3)] for r in range(3)], det


def load_old():
    con = sqlite3.connect(str(DB))
    rows = con.execute(
        """
        SELECT name, n, alpha, iota, heat_capacity
        FROM campaign_bits
        WHERE alpha IS NOT NULL AND iota IS NOT NULL
          AND heat_capacity IS NOT NULL
        ORDER BY name, n
        """
    ).fetchall()
    con.close()
    return [
        {"name": r[0], "n": r[1], "x": (float(r[2]), float(r[3]), float(r[4]))}
        for r in rows
    ]


def load_heldout():
    out = {}
    for name in ("A11", "S11", "A12", "S12"):
        line = next(
            l
            for l in (HERE / f"heldout_{name}.tsv").read_text().splitlines()
            if l.split("\t")[0] == name
        )
        f = line.split("\t")
        out[name] = {
            "name": name,
            "d": int(f[1]),
            "a2": float(f[6]),
            "a3": float(f[7]),
            "ainf": float(f[8]),
        }
    lines = (HERE / "heldout_gibbs.tsv").read_text().splitlines()
    hdr = lines[0].split("\t")
    idx = {h: i for i, h in enumerate(hdr)}
    for line in lines[1:]:
        f = line.split("\t")
        if len(f) < len(hdr) or f[idx["weight"]] != "uniform":
            continue
        fam = f[idx["name"]]
        parts = fam.split("_")
        key = parts[1] + parts[0][1:]
        out[key]["q"] = float(f[idx["heat_capacity"]])
        out[key]["m2"] = float(f[idx["m2"]])
        out[key]["H"] = float(f[idx["entropy_bits"]])
    for rec in out.values():
        rec["iota"] = 1.0 / (rec["d"] + 1)
        rec["x"] = (rec["a2"], rec["iota"], rec["q"])
    return out


def cov_inv(points):
    n = len(points)
    mean = [sum(p["x"][k] for p in points) / n for k in range(3)]
    cov = [[0.0] * 3 for _ in range(3)]
    for p in points:
        dx = [p["x"][k] - mean[k] for k in range(3)]
        for r in range(3):
            for s in range(3):
                cov[r][s] += dx[r] * dx[s]
    for r in range(3):
        for s in range(3):
            cov[r][s] /= max(n - 1, 1)
    tr = sum(cov[k][k] for k in range(3)) / 3.0
    for k in range(3):
        cov[k][k] += 1e-9 * tr
    inv, _ = mat_inv3(cov)
    return mean, inv


def maha(x, y, inv):
    dx = [x[k] - y[k] for k in range(3)]
    s = sum(dx[r] * inv[r][t] * dx[t] for r in range(3) for t in range(3))
    return math.sqrt(max(s, 0.0))


def nearest(x, registry, inv):
    best = None
    for p in registry:
        d = maha(x, p["x"], inv)
        k = (d, p["name"], p["n"])
        if best is None or k < best[0]:
            best = (k, p)
    return best[1], best[0][0]


def fit_trend(train, local):
    """Fit alpha2(d) = A + B/d + C/d^2 on d=4..10 and predict."""
    rows = []
    for p in train:
        parts = p["name"].split("_")
        if len(parts) < 3 or parts[2] != "min" or p["n"] != 2:
            continue
        if parts[1] != local:
            continue
        d = int(parts[0][1:])
        if 4 <= d <= 10:
            rows.append((d, p["x"][0]))
    if len(rows) < 3:
        return None
    # normal equations for the 3 basis functions
    XtX = [[0.0] * 3 for _ in range(3)]
    Xty = [0.0] * 3
    for d, y in rows:
        b = [1.0, 1.0 / d, 1.0 / (d * d)]
        for r in range(3):
            Xty[r] += b[r] * y
            for s in range(3):
                XtX[r][s] += b[r] * b[s]
    inv, _ = mat_inv3(XtX)
    coef = [sum(inv[r][s] * Xty[s] for s in range(3)) for r in range(3)]
    pred = {}
    for d in (11, 12):
        b = [1.0, 1.0 / d, 1.0 / (d * d)]
        pred[d] = sum(coef[k] * b[k] for k in range(3))
    return {"coef": coef, "pred": pred, "train": rows}


def main():
    old = load_old()
    held = load_heldout()
    mean, inv = cov_inv(old)
    result = {"training_groups": len(old), "heldout": {}, "trend": {}}
    for key, rec in sorted(held.items()):
        q, d = nearest(rec["x"], old, inv)
        result["heldout"][key] = {
            "d": rec["d"],
            "point": rec["x"],
            "alpha_inf": rec["ainf"],
            "nearest_old": (q["name"], q["n"]),
            "nearest_old_point": q["x"],
            "residual_mahalanobis": d,
        }
    for local in ("A", "S"):
        result["trend"][local] = fit_trend(old, local)
    OUT.write_text(json.dumps(result, indent=1) + "\n")

    print(f"training groups {len(old)}")
    for key, rec in sorted(result["heldout"].items()):
        print(
            f"{key}: point=({rec['point'][0]:.6f}, {rec['point'][1]:.6f}, "
            f"{rec['point'][2]:.6f}) alpha_inf={rec['alpha_inf']:.6f}"
        )
        print(
            f"   nearest old {rec['nearest_old']} "
            f"residual={rec['residual_mahalanobis']:.6f}"
        )
    for local in ("A", "S"):
        tr = result["trend"][local]
        if not tr:
            continue
        print(f"trend {local}: coef={tr['coef']}")
        for d in (11, 12):
            actual = held[f"{'A' if local == 'A' else 'S'}{d}"]["a2"]
            print(
                f"   d={d} predicted {tr['pred'][d]:.6f} "
                f"actual {actual:.6f} "
                f"error {tr['pred'][d] - actual:+.2e}"
            )


if __name__ == "__main__":
    main()
