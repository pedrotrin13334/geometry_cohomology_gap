#!/usr/bin/env python3
"""A universal extension construction and its fitted inverse.

The construction is the blueprint behind the class-information
sandwich.  An object U(n, x, y) is an extension

    1 -> N -> G -> Q -> 1

with

    n = log2 |G|,
    x = log2 k(N),
    y = log2 |A|,   A = Im(G -> Aut(N)),

and the maximal-merging section k(G) = k(N)/|A|.  The axes are

    alpha = (x - y) / n,
    iota  = y / n.

Given a point (alpha, iota, q) we fit n by a quadratic response
surface.  The inverse is

    n = f(alpha, iota, q),
    y = iota n,
    x = min((alpha + iota) n, n).

The cap x <= n is the feasibility condition k(N) <= |N| <= |G|.  When
the raw x exceeds n, the kernel is abelian and the target class count
lies above the orbit bound, which is still allowed by the sandwich.

The blueprint is not an existence theorem.  It gives the structural
parameters a group at that point must have.  To instantiate it, use the
nearest atlas family or small group.

The script writes

  universal_construction        fit coefficients and quality
  universal_inverse_demos       demo queries and their inverse
  data/UNIVERSAL_CONSTRUCTION.md
"""

from __future__ import annotations

import math
import sqlite3
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def load_families(con):
    rows = con.execute(
        """
        SELECT name, tier, tier_label, alpha, iota, heat_capacity,
               log2_order, classes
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
                "log2_classes": mean(
                    [math.log2(r[7]) for r in rs if r[7]]
                ),
            }
        )
    return out


def features(a, i, q):
    return [1.0, a, i, q, a * a, i * i, q * q, a * i, a * q, i * q]


def linear_features(a, i, q):
    return [1.0, a, i, q]


def fit(X, y):
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    pred = X @ coef
    ss_res = float(((y - pred) ** 2).sum())
    ss_tot = float(((y - y.mean()) ** 2).sum())
    r2 = 1.0 - ss_res / ss_tot if ss_tot else None
    return coef, r2


def loo(X, y):
    preds = []
    for k in range(len(y)):
        mask = np.ones(len(y), dtype=bool)
        mask[k] = False
        c, *_ = np.linalg.lstsq(X[mask], y[mask], rcond=None)
        preds.append(float(X[k] @ c))
    preds = np.array(preds)
    rmse = float(np.sqrt(((y - preds) ** 2).mean()))
    mae = float(np.abs(y - preds).mean())
    return preds, rmse, mae


def loo_log(X, y):
    ly = np.log2(np.maximum(y, 1e-9))
    preds = []
    for k in range(len(y)):
        mask = np.ones(len(y), dtype=bool)
        mask[k] = False
        c, *_ = np.linalg.lstsq(X[mask], ly[mask], rcond=None)
        preds.append(float(2 ** (X[k] @ c)))
    preds = np.array(preds)
    rmse = float(np.sqrt(((y - preds) ** 2).mean()))
    mae = float(np.abs(y - preds).mean())
    return preds, rmse, mae


def main():
    con = sqlite3.connect(DB)
    families = load_families(con)
    con.close()

    Xq = np.array([
        features(f["alpha"], f["iota"], f["q"]) for f in families
    ])
    Xl = np.array([
        linear_features(f["alpha"], f["iota"], f["q"]) for f in families
    ])
    y = np.array([f["log2_order"] for f in families], dtype=float)

    coef_lin, r2_lin = fit(Xl, y)
    coef_quad, r2_quad = fit(Xq, y)
    preds_quad, rmse_quad, mae_quad = loo(Xq, y)
    preds_lin, rmse_lin, mae_lin = loo(Xl, y)

    ly = np.log2(np.maximum(y, 1e-9))
    coef_llog, r2_llog_scale = fit(Xl, ly)
    coef_log, r2_log_scale = fit(Xq, ly)
    n_llog = 2 ** (Xl @ coef_llog)
    n_log = 2 ** (Xq @ coef_log)
    r2_llog = 1.0 - ((y - n_llog) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    r2_log = 1.0 - ((y - n_log) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    preds_llog, rmse_llog, mae_llog = loo_log(Xl, y)
    preds_log, rmse_log, mae_log = loo_log(Xq, y)

    def n_hat(a, i, q):
        return float(2 ** (np.array(features(a, i, q)) @ coef_log))

    def inverse(a, i, q):
        n = n_hat(a, i, q)
        ylog = i * n
        xraw = (a + i) * n
        x = min(xraw, n)
        return n, x, ylog, xraw

    # per-tier error of the primary log-quadratic model
    tier_err = defaultdict(list)
    for f, p in zip(families, preds_log):
        tier_err[f["tier"]].append(abs(f["log2_order"] - p))

    demos = [
        ("channel-rich", 0.195, 0.258, 0.124),
        ("alpha-rich", 0.800, 0.200, 0.280),
        ("branch", 0.560, 0.380, 0.300),
        ("low-volume", 0.200, 0.150, 0.050),
        ("extrapolate: high iota", 0.300, 0.600, 0.100),
        ("extrapolate: high alpha", 0.900, 0.050, 0.600),
        ("extrapolate: centre", 0.500, 0.500, 0.500),
        ("infeasible cap", 0.950, 0.150, 0.300),
    ]
    demo_rows = []
    for name, a, i, q in demos:
        n, x, ylog, xraw = inverse(a, i, q)
        nearest = min(
            families,
            key=lambda f: (f["alpha"] - a) ** 2
            + (f["iota"] - i) ** 2
            + (f["q"] - q) ** 2,
        )
        demo_rows.append(
            {
                "query": name,
                "alpha": a, "iota": i, "q": q,
                "log2_order": n,
                "log2_kernel_classes_raw": xraw,
                "log2_kernel_classes": x,
                "log2_action": ylog,
                "log2_classes": a * n,
                "feasible": 1 if xraw <= n + 1e-9 else 0,
                "nearest_family": nearest["name"],
                "nearest_tier": nearest["tier_label"],
                "nearest_log2_order": nearest["log2_order"],
            }
        )

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS universal_construction")
    con.execute(
        """
        CREATE TABLE universal_construction (
          model TEXT PRIMARY KEY,
          features INTEGER,
          r2 REAL,
          loo_rmse REAL,
          loo_mae REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO universal_construction VALUES (?,?,?,?,?)",
        [
            ("linear n ~ a,i,q", 4, r2_lin, rmse_lin, mae_lin),
            ("quadratic n ~ a,i,q", 10, r2_quad, rmse_quad, mae_quad),
            ("log-linear n", 4, r2_llog, rmse_llog, mae_llog),
            ("log-quadratic n (primary)", 10, r2_log, rmse_log, mae_log),
        ],
    )
    con.execute("DROP TABLE IF EXISTS universal_inverse_demos")
    con.execute(
        """
        CREATE TABLE universal_inverse_demos (
          query TEXT PRIMARY KEY, alpha REAL, iota REAL, q REAL,
          log2_order REAL, log2_kernel_classes_raw REAL,
          log2_kernel_classes REAL, log2_action REAL,
          log2_classes REAL, feasible INTEGER,
          nearest_family TEXT, nearest_tier TEXT,
          nearest_log2_order REAL
        )
        """
    )
    con.executemany(
        """
        INSERT INTO universal_inverse_demos VALUES (
          :query, :alpha, :iota, :q, :log2_order,
          :log2_kernel_classes_raw, :log2_kernel_classes,
          :log2_action, :log2_classes, :feasible,
          :nearest_family, :nearest_tier, :nearest_log2_order
        )
        """,
        demo_rows,
    )
    con.commit()
    con.close()

    def fmt(x, digits=3):
        return "-" if x is None else f"{x:.{digits}f}"

    coef_names = [
        "intercept", "alpha", "iota", "q", "alpha^2", "iota^2",
        "q^2", "alpha*iota", "alpha*q", "iota*q",
    ]
    lines = [
        "# A universal extension construction and its fitted inverse",
        "",
        "The construction is the blueprint behind the class-information",
        "sandwich. An object `U(n, x, y)` is an extension",
        "",
        "    1 -> N -> G -> Q -> 1",
        "",
        "with `n = log2 |G|`, `x = log2 k(N)` and `y = log2 |A|`, where",
        "`A = Im(G -> Aut(N))`. The maximal-merging section is",
        "`k(G) = k(N)/|A|`, so",
        "",
        "    alpha = (x - y) / n,    iota = y / n.",
        "",
        "The inverse is",
        "",
        "    n = f(alpha, iota, q),",
        "    y = iota n,",
        "    x = min((alpha + iota) n, n).",
        "",
        "The cap `x <= n` is the feasibility condition `k(N) <= |N| <= |G|`.",
        "When the raw value exceeds `n`, the kernel is abelian and the",
        "target class count lies above the orbit bound, which the",
        "sandwich still allows.",
        "",
        "## Fit",
        "",
        "| model | features | R^2 | LOO RMSE | LOO MAE |",
        "|---|---|---|---|---|",
        f"| linear | 4 | {fmt(r2_lin)} | {fmt(rmse_lin)} | {fmt(mae_lin)} |",
        f"| quadratic | 10 | {fmt(r2_quad)} | {fmt(rmse_quad)} | {fmt(mae_quad)} |",
        f"| log-linear | 4 | {fmt(r2_llog)} | {fmt(rmse_llog)} | {fmt(mae_llog)} |",
        f"| log-quadratic (primary) | 10 | {fmt(r2_log)} | {fmt(rmse_log)} | {fmt(mae_log)} |",
        "",
        f"The log-quadratic fit also has R^2 {fmt(r2_log_scale)} on the",
        "log-order scale. The log model is used for the inverse because",
        "it keeps the predicted order positive under extrapolation.",
        "",
        "Log-quadratic coefficients for `log2(log2 |G|)`:",
        "",
        "| term | coefficient |",
        "|---|---|",
    ]
    for name, c in zip(coef_names, coef_log):
        lines.append(f"| {name} | {fmt(float(c))} |")

    lines += [
        "",
        "Per-tier mean absolute error of the log-quadratic fit:",
        "",
        "| tier | families | mean absolute error |",
        "|---|---|---|",
    ]
    for tier in sorted(tier_err):
        label = next(
            f["tier_label"] for f in families if f["tier"] == tier
        )
        lines.append(
            f"| {tier} | {len(tier_err[tier])} | "
            f"{fmt(mean(tier_err[tier]))} |"
        )

    lines += [
        "",
        "## The inverse",
        "",
        "| query | point | n | x raw | x | y | log2 k(G) | feasible | nearest family |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for d in demo_rows:
        lines.append(
            f"| {d['query']} | ({d['alpha']:.2f}, {d['iota']:.2f}, "
            f"{d['q']:.2f}) | {fmt(d['log2_order'])} | "
            f"{fmt(d['log2_kernel_classes_raw'])} | "
            f"{fmt(d['log2_kernel_classes'])} | {fmt(d['log2_action'])} | "
            f"{fmt(d['log2_classes'])} | {d['feasible']} | "
            f"{d['nearest_family']} |"
        )

    lines += [
        "",
        "## What the construction does",
        "",
        "* It turns any point in the manifold into a structural",
        "  blueprint: a group order, a kernel class count and an action",
        "  image size.",
        f"* The primary log-quadratic fit has R^2 {fmt(r2_log)} on the",
        f"  order and LOO RMSE {fmt(rmse_log)} bits, with MAE",
        f"  {fmt(mae_log)} bits.",
        "* The blueprint is not an existence theorem. It gives the",
        "  parameters a group at that point must have. To instantiate",
        "  it, use the nearest atlas family or a small group with the",
        "  same profile.",
        "* The q axis enters the fit as an input. The construction does",
        "  not predict q from the structural parameters. q remains an",
        "  independent coordinate.",
        "",
        "## Extrapolation",
        "",
        "The extrapolation rows are points outside the dense part of the",
        "campaign. The blueprint assigns them a predicted order, kernel",
        "class count and action size. These are the extrapolated inverse",
        "values. They are only as reliable as the response surface, so",
        "the reliable use is to compare neighbouring points, not to",
        "quote a single extrapolated group.",
        "",
        "## Caveats",
        "",
        "* The fit is on 88 family mean profiles. The campaign is",
        "  unbalanced, with 65 of the 88 families in tier 1.",
        "* The maximal-merging section is a choice, not a theorem.",
        "  Other sections of the same fibre are possible.",
        "* The feasibility cap uses `k(N) <= |N|`, but the existence of",
        "  an action of the required size is not checked.",
        "* The q axis is an input, not an output.",
        "",
        "The tables are `universal_construction` and",
        "`universal_inverse_demos`.",
    ]
    (DATA / "UNIVERSAL_CONSTRUCTION.md").write_text("\n".join(lines) + "\n")
    print(f"universal_construction: linear R2={r2_lin:.3f}, "
          f"quadratic R2={r2_quad:.3f}, log R2={r2_log:.3f}")
    print(f"log-quadratic LOO RMSE={rmse_log:.3f}, MAE={mae_log:.3f}")
    print(f"universal_inverse_demos: {len(demo_rows)}")


if __name__ == "__main__":
    main()
