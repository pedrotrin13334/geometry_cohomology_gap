#!/usr/bin/env python3
"""Finalize the overnight Monte Carlo sweep.

Reads data/sweep/results.tsv, writes data/sweep.sqlite with the
samples, cell aggregates and summary, and writes data/SWEEP_REPORT.md.
With feed=True, inserts a curated subset into campaign_level as
tier 15 (Monte Carlo sweep), leaving q and the other missing axes NULL.

Run manually any time:
  python3 build_sweep_report.py
  python3 build_sweep_report.py --no-feed
"""

from __future__ import annotations

import argparse
import csv
import math
import random
import sqlite3
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import pearsonr, spearmanr

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
SWEEP = DATA / "sweep"
RESULTS = SWEEP / "results.tsv"
DB = DATA / "sweep.sqlite"
MAIN_DB = DATA / "atlas_extended.sqlite"

HEADER = [
    "id", "kind", "cell", "style", "name", "d", "s", "n", "status",
    "log2_order", "log2_order_prev", "log2_kernel", "log2_classes",
    "alpha", "iota", "ia", "prime", "seconds", "note",
]
FLOATS = [
    "log2_order", "log2_order_prev", "log2_kernel", "log2_classes",
    "alpha", "iota", "ia", "seconds",
]


def read_rows():
    if not RESULTS.exists():
        return []
    rows = []
    with RESULTS.open() as fh:
        reader = csv.reader(fh, delimiter="\t")
        header = next(reader, None)
        if header is None:
            return []
        for parts in reader:
            if len(parts) != len(HEADER):
                continue
            row = dict(zip(HEADER, parts))
            try:
                row["id"] = int(row["id"])
            except ValueError:
                continue
            for key in FLOATS:
                v = row.get(key, "")
                row[key] = float(v) if v not in ("", "None") else None
            try:
                row["prime"] = int(row.get("prime", 0) or 0)
            except ValueError:
                row["prime"] = 0
            for key in ("d", "s", "n"):
                try:
                    row[key] = int(row.get(key, 0) or 0)
                except ValueError:
                    row[key] = 0
            rows.append(row)
    return rows


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def median(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else 0.5 * (xs[n // 2 - 1] + xs[n // 2])


def metrics(y, pred):
    y = np.asarray(y, dtype=float)
    pred = np.asarray(pred, dtype=float)
    err = pred - y
    return {
        "n": len(y),
        "mae": float(np.abs(err).mean()),
        "medae": float(np.median(np.abs(err))),
        "rmse": float(np.sqrt((err ** 2).mean())),
        "within1": float(np.mean(np.abs(err) <= 1)),
        "within2": float(np.mean(np.abs(err) <= 2)),
        "bias": float(err.mean()),
    }


def load_atlas_profiles(con):
    rows = con.execute(
        """
        SELECT name, alpha, iota, heat_capacity, log2_order
        FROM campaign_level
        WHERE alpha IS NOT NULL AND iota IS NOT NULL
          AND heat_capacity IS NOT NULL AND log2_order IS NOT NULL
          AND tier != 15
        """
    ).fetchall()
    by = defaultdict(list)
    for name, a, i, q, lo in rows:
        by[name].append((a, i, q, lo))
    out = []
    for name, vals in by.items():
        out.append((
            name,
            mean([v[0] for v in vals]),
            mean([v[1] for v in vals]),
            mean([v[2] for v in vals]),
            mean([v[3] for v in vals]),
        ))
    return out


def fit_l3(profiles):
    X = np.array([[1.0, a, i] for _, a, i, _, _ in profiles])
    y = np.array([math.log2(lo) for _, _, _, _, lo in profiles])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    return coef


def load_wreath(con):
    try:
        return con.execute(
            "SELECT m, n, alpha, iota, log2_order FROM wreath_template"
        ).fetchall()
    except sqlite3.OperationalError:
        return []


def wreath_nearest(alpha, iota, grid):
    if not grid:
        return None, None, None
    pts = np.array([[g[2], g[3]] for g in grid])
    d = np.linalg.norm(pts - np.array([alpha, iota]), axis=1)
    k = int(np.argmin(d))
    return float(d[k]), grid[k][0], grid[k][1]


def build_db(rows, summary, cells):
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS sweep_samples")
    cols = []
    for h in HEADER:
        if h in ("id", "d", "s", "n", "prime"):
            cols.append(f"{h} INTEGER")
        elif h in FLOATS:
            cols.append(f"{h} REAL")
        else:
            cols.append(f"{h} TEXT")
    con.execute(
        "CREATE TABLE sweep_samples (" + ", ".join(cols) + ")"
    )
    con.executemany(
        "INSERT INTO sweep_samples VALUES (" +
        ",".join(["?"] * len(HEADER)) + ")",
        [[r.get(h) for h in HEADER] for r in rows],
    )
    con.execute("DROP TABLE IF EXISTS sweep_cells")
    con.execute(
        """
        CREATE TABLE sweep_cells (
          cell TEXT PRIMARY KEY, kind TEXT, attempts INTEGER,
          ok INTEGER, trivial INTEGER, order_cap INTEGER,
          kernel_cap INTEGER, timeout INTEGER, error INTEGER,
          success_rate REAL, mean_alpha REAL, mean_iota REAL,
          pgroup_fraction REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO sweep_cells VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
        cells,
    )
    con.execute("DROP TABLE IF EXISTS sweep_summary")
    con.execute(
        "CREATE TABLE sweep_summary (item TEXT PRIMARY KEY, value TEXT)"
    )
    con.executemany("INSERT INTO sweep_summary VALUES (?,?)", summary)
    con.commit()
    con.close()


def feed_campaign(rows, grid):
    if not MAIN_DB.exists():
        return 0
    ok = [
        r for r in rows
        if r["status"] == "ok" and r["alpha"] is not None
        and r["iota"] is not None
    ]
    if not ok:
        return 0
    mc_ok = [r for r in ok if r["kind"] != "wreath"]
    ref_ok = [r for r in ok if r["kind"] == "wreath"]
    selected = {}
    for r in mc_ok:
        if r["kind"] == "fr":
            selected[r["name"]] = r
    for r in ref_ok:
        selected[r["name"]] = r
    for key in ("alpha", "iota"):
        for r in sorted(mc_ok, key=lambda x: x.get(key) or -1,
                        reverse=True)[:100]:
            selected[r["name"]] = r
    for r in sorted(
        mc_ok, key=lambda x: (x["alpha"] or 0) + 2 * (x["iota"] or 0),
        reverse=True,
    )[:100]:
        selected[r["name"]] = r
    with_dist = []
    for r in mc_ok:
        d, _, _ = wreath_nearest(r["alpha"], r["iota"], grid)
        if d is not None:
            with_dist.append((d, r))
    for d, r in sorted(with_dist, key=lambda x: x[0],
                       reverse=True)[:100]:
        selected[r["name"]] = r
    rng = random.Random(20261212)
    pool = [r for r in mc_ok if r["kind"] in
            ("automaton", "presentation", "perm")]
    rng.shuffle(pool)
    for r in pool[:200]:
        selected[r["name"]] = r

    con = sqlite3.connect(MAIN_DB)
    n = 0
    for r in selected.values():
        name = "sweep_" + r["name"]
        n_feed = r["n"] if r["n"] > 0 else (
            r["s"] if r["kind"] == "wreath" else 1
        )
        lo = r["log2_order"]
        lc = r["log2_classes"]
        order_text = str(int(round(2 ** lo))) if lo is not None else ""
        classes = int(round(2 ** lc)) if lc is not None else None
        ia = (r["iota"] * lo) if (r["iota"] is not None and lo) else None
        con.execute(
            """
            INSERT OR REPLACE INTO campaign_level (
              name, tier, tier_label, n, order_text, log2_order,
              classes, alpha, class_entropy, expected_defect,
              extension_Ialpha, iota, m2, gibbs_entropy,
              heat_capacity, kubo_mori_bits, information_index,
              information_volume, status
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                name, 15, "Monte Carlo sweep", n_feed, order_text,
                lo, classes, r["alpha"], None, None, ia, r["iota"],
                None, None, None, None, None, None,
                f"sweep {r['kind']} alpha-iota",
            ),
        )
        con.execute(
            """
            INSERT OR REPLACE INTO campaign_family VALUES
            (?,?,?,?,?,?,?,?,?,?)
            """,
            (
                name, 15, "Monte Carlo sweep", 1, n_feed, n_feed,
                r["alpha"], r["iota"], None, None,
            ),
        )
        n += 1
    con.commit()
    con.close()
    return n


def main(feed=True):
    rows = read_rows()
    if not rows:
        print("build_sweep_report: no rows")
        return
    mc_rows = [r for r in rows if r["kind"] != "wreath"]
    ref_rows = [r for r in rows if r["kind"] == "wreath"]
    ok = [
        r for r in mc_rows
        if r["status"] == "ok" and r["alpha"] is not None
        and r["iota"] is not None
    ]
    ref_ok = [
        r for r in ref_rows
        if r["status"] == "ok" and r["alpha"] is not None
    ]
    status = defaultdict(int)
    for r in mc_rows:
        status[r["status"]] += 1
    by_kind = defaultdict(list)
    for r in ok:
        by_kind[r["kind"]].append(r)

    con = sqlite3.connect(MAIN_DB)
    profiles = load_atlas_profiles(con)
    grid = load_wreath(con)
    con.close()
    coef = fit_l3(profiles) if profiles else None

    # L3 prospective predictions (alpha, iota only, since the sweep
    # has no q)
    pred_rows = []
    if coef is not None:
        for r in ok:
            if r["log2_order"] is None:
                continue
            x = np.array([1.0, r["alpha"], r["iota"]])
            pred = float(2 ** (x @ coef))
            pred_rows.append((r, pred))
    pred_by_kind = defaultdict(list)
    for r, p in pred_rows:
        pred_by_kind[r["kind"]].append((r["log2_order"], p))
    pred_metrics = {}
    for kind, vals in pred_by_kind.items():
        pred_metrics[kind] = metrics(
            [v[0] for v in vals], [v[1] for v in vals]
        )
    all_metrics = (
        metrics([r["log2_order"] for r, _ in pred_rows],
                [p for _, p in pred_rows])
        if pred_rows else None
    )

    # wreath coverage and feasibility
    dists = []
    core = 0
    feas = 0
    for r in ok:
        d, _, _ = wreath_nearest(r["alpha"], r["iota"], grid)
        if d is not None:
            dists.append(d)
            if d <= 0.10:
                core += 1
        if (r["alpha"] or 0) + 2 * (r["iota"] or 0) <= 1.0 + 1e-9:
            feas += 1

    # cell aggregates
    cell_stats = defaultdict(lambda: {
        "n": 0, "ok": 0, "trivial": 0, "order_cap": 0,
        "kernel_cap": 0, "timeout": 0, "error": 0,
        "alpha": [], "iota": [], "prime": 0,
    })
    for r in mc_rows:
        st = cell_stats[r["cell"]]
        st["n"] += 1
        if r["status"] in st:
            st[r["status"]] += 1
        else:
            st["error"] += 1
        if r["status"] == "ok":
            if r["alpha"] is not None:
                st["alpha"].append(r["alpha"])
            if r["iota"] is not None:
                st["iota"].append(r["iota"])
            if r["prime"]:
                st["prime"] += 1
    cells = []
    for cell, st in sorted(cell_stats.items()):
        kind = cell.split("_")[0]
        if kind.startswith("pres"):
            kind = "presentation"
        elif kind.startswith("perm"):
            kind = "perm"
        elif kind.startswith("auto"):
            kind = "automaton"
        cell_ok = st["ok"]
        cells.append((
            cell, kind, st["n"], cell_ok, st["trivial"],
            st["order_cap"], st["kernel_cap"], st["timeout"],
            st["error"], cell_ok / st["n"] if st["n"] else 0.0,
            mean(st["alpha"]), mean(st["iota"]),
            (st["prime"] / cell_ok) if cell_ok else 0.0,
        ))

    pgroup = sum(1 for r in ok if r["prime"])
    selfsim = sum(1 for r in ok if r["kind"] in ("automaton", "fr"))
    summary = [
        ("rows", str(len(mc_rows))),
        ("ok", str(len(ok))),
        ("wreath_reference", str(len(ref_rows))),
        ("wreath_reference_ok", str(len(ref_ok))),
        ("status_ok", str(status.get("ok", 0))),
        ("status_trivial", str(status.get("trivial", 0))),
        ("status_order_cap", str(status.get("order_cap", 0))),
        ("status_kernel_cap", str(status.get("kernel_cap", 0))),
        ("status_timeout", str(status.get("timeout", 0))),
        ("status_error", str(status.get("error", 0))),
        ("ok_fraction", f"{len(ok) / max(len(mc_rows), 1):.6f}"),
        ("pgroup_ok", str(pgroup)),
        ("pgroup_fraction", f"{pgroup / max(len(ok), 1):.6f}"),
        ("self_similar_ok", str(selfsim)),
        ("self_similar_fraction",
         f"{selfsim / max(len(ok), 1):.6f}"),
        ("feasible_ok", str(feas)),
        ("feasible_fraction", f"{feas / max(len(ok), 1):.6f}"),
        ("wreath_median_distance",
         f"{median(dists):.6f}" if dists else "-"),
        ("wreath_within_0.10",
         f"{core / max(len(dists), 1):.6f}" if dists else "-"),
        ("alpha_mean", f"{mean([r['alpha'] for r in ok]):.6f}"),
        ("alpha_median", f"{median([r['alpha'] for r in ok]):.6f}"),
        ("iota_mean", f"{mean([r['iota'] for r in ok]):.6f}"),
        ("iota_median", f"{median([r['iota'] for r in ok]):.6f}"),
    ]
    if all_metrics:
        for key, val in all_metrics.items():
            summary.append((f"l3_{key}", f"{val:.6f}"))

    build_db(rows, summary, cells)
    fed = feed_campaign(rows, grid) if feed else 0

    lines = [
        "# Overnight Monte Carlo sweep",
        "",
        "Adaptive Monte Carlo over automata, pro-p presentation",
        "towers, permutation groups, named self-similar groups and",
        "exact wreath products. The allocator expands the frontier",
        "from small to large parameters and keeps cells with a high",
        "yield of feasible, nontrivial groups.",
        "",
        "## Counts",
        "",
        f"* {len(mc_rows)} Monte Carlo attempts, {len(ok)} ok "
        f"({len(ok) / max(len(mc_rows), 1):.1%}).",
        f"* Status: {dict(status)}.",
        f"* Plus {len(ref_ok)} exact wreath reference points "
        f"({len(ref_rows)} grid rows).",
        f"* Pro-p levels among ok: {pgroup} "
        f"({pgroup / max(len(ok), 1):.1%}).",
        f"* Self-similar levels among ok: {selfsim} "
        f"({selfsim / max(len(ok), 1):.1%}).",
        f"* Feasible for the maximal-merging line: {feas} "
        f"({feas / max(len(ok), 1):.1%}).",
        f"* Wreath median distance "
        f"{median(dists):.3f}; within 0.10 "
        f"{core / max(len(dists), 1):.1%}." if dists else
        "* Wreath template unavailable.",
        "",
        "## By kind",
        "",
        "| kind | ok rows | mean alpha | mean iota | pro-p fraction |",
        "|---|---|---|---|---|",
    ]
    for kind in sorted(by_kind):
        rs = by_kind[kind]
        lines.append(
            f"| {kind} | {len(rs)} | "
            f"{mean([r['alpha'] for r in rs]):.3f} | "
            f"{mean([r['iota'] for r in rs]):.3f} | "
            f"{sum(1 for r in rs if r['prime']) / len(rs):.0%} |"
        )

    lines += [
        "",
        "## Prospective order forecast (L3, fitted on the atlas)",
        "",
        "| kind | n | MAE (bits) | median | within 2 |",
        "|---|---|---|---|---|",
    ]
    for kind in sorted(pred_metrics):
        m = pred_metrics[kind]
        lines.append(
            f"| {kind} | {m['n']} | {m['mae']:.3f} | "
            f"{m['medae']:.3f} | {m['within2']:.0%} |"
        )
    if all_metrics:
        m = all_metrics
        lines.append(
            f"| all | {m['n']} | {m['mae']:.3f} | "
            f"{m['medae']:.3f} | {m['within2']:.0%} |"
        )

    lines += [
        "",
        "This is a genuine out-of-sample test. The L3 model has three",
        "parameters and was fitted only on the atlas, not on the sweep.",
        "It uses alpha and iota because the sweep does not compute q.",
        "",
        "## Extremes",
        "",
        "| name | kind | alpha | iota | prime | log2 order |",
        "|---|---|---|---|---|---|",
    ]
    for r in sorted(ok, key=lambda x: x["alpha"] or 0,
                    reverse=True)[:10]:
        lines.append(
            f"| {r['name']} | {r['kind']} | {r['alpha']:.3f} | "
            f"{r['iota']:.3f} | {r['prime']} | "
            f"{r['log2_order']:.2f} |"
        )
    lines += [
        "",
        "Top by `alpha + 2 iota`:",
        "",
        "| name | kind | alpha | iota | alpha+2iota | prime |",
        "|---|---|---|---|---|---|",
    ]
    for r in sorted(
        ok, key=lambda x: (x["alpha"] or 0) + 2 * (x["iota"] or 0),
        reverse=True,
    )[:10]:
        lines.append(
            f"| {r['name']} | {r['kind']} | {r['alpha']:.3f} | "
            f"{r['iota']:.3f} | "
            f"{(r['alpha'] or 0) + 2 * (r['iota'] or 0):.3f} | "
            f"{r['prime']} |"
        )

    lines += [
        "",
        "## Best cells",
        "",
        "| cell | attempts | ok | success | mean alpha | mean iota |",
        "|---|---|---|---|---|---|",
    ]
    best = sorted(
        [c for c in cells if c[2] >= 20],
        key=lambda c: (c[9], c[3]), reverse=True,
    )[:25]
    for c in best:
        lines.append(
            f"| {c[0]} | {c[2]} | {c[3]} | {c[9]:.0%} | "
            f"{c[10]:.3f} | {c[11]:.3f} |"
        )

    lines += [
        "",
        "## Interpretation",
        "",
        "* The sweep is deliberately biased to infinite self-similar",
        "  groups (automata and named groups) and to pro-p towers",
        "  (p-class quotients of random presentations).",
        "* Success is a nontrivial level group under the order and",
        "  kernel caps. Over-cap cells are recorded, not hidden.",
        "* The pro-p tag is computed from the order: a prime power",
        "  identifies the self-similar p-groups and the pro-p",
        "  quotients.",
        "* The L3 forecast is the same three-parameter model as the",
        "  parsimony test, using alpha and iota. Its error on the",
        "  sweep is a true external test of the theory.",
        "* The wreath distance checks whether the new points land near",
        "  the non-maximal template or in an exceptional region.",
        "",
        f"The curated feed added {fed} rows to campaign_level tier 15."
        if feed else "The campaign feed was skipped.",
        "",
        "Tables: `sweep_samples`, `sweep_cells`, `sweep_summary` in",
        "`data/sweep.sqlite`.",
    ]
    (DATA / "SWEEP_REPORT.md").write_text("\n".join(lines) + "\n")
    print(f"build_sweep_report: {len(rows)} rows, {len(ok)} ok, "
          f"fed {fed}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-feed", action="store_true")
    args = ap.parse_args()
    main(feed=not args.no_feed)
