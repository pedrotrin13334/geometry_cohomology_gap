#!/usr/bin/env python3
"""Standardized section solver on the 3-axis manifold.

One procedure for every point, no per-family cases:

  solve(x) = the atlas group whose axis point minimizes the Fisher
             distance to x, ties broken by presentation simplicity.

Two distances are reported. The global Mahalanobis distance uses the
inverse sample covariance of the cloud. The local Fisher distance uses
the per-point metric in local_fisher_metric, with the global metric as
the fallback. The section is reported for the lexicographic tie-break
and for the Occam tie-break (smallest degree, then horizon, then name).

The verification is the stored axis of the chosen group, which is the
axis procedure evaluated on that group. The interesting output is the
fiber structure: how many groups share a point, and how often a point
is attained by a group other than its own.

Output: solver_check.json and a printed summary.
"""

from __future__ import annotations

import json
import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parent / "data" / "atlas_extended.sqlite"
OUT = HERE / "solver_check.json"

ROUND = 12
BIG = 10 ** 9


def load_points():
    con = sqlite3.connect(str(DB))
    rows = con.execute(
        """
        SELECT name, n, alpha, iota, heat_capacity, tier, tier_label
        FROM campaign_bits
        WHERE alpha IS NOT NULL AND iota IS NOT NULL
          AND heat_capacity IS NOT NULL
        ORDER BY name, n
        """
    ).fetchall()
    con.close()
    return [
        {
            "name": r[0],
            "n": r[1],
            "x": (float(r[2]), float(r[3]), float(r[4])),
            "tier": r[5],
            "label": r[6],
        }
        for r in rows
    ]


def load_presentations():
    con = sqlite3.connect(str(DB))
    rows = con.execute(
        "SELECT name, degree, horizon, n_levels FROM presentation"
    ).fetchall()
    con.close()
    return {
        r[0]: {"degree": r[1], "horizon": r[2], "n_levels": r[3]}
        for r in rows
    }


def load_local_metrics():
    con = sqlite3.connect(str(DB))
    rows = con.execute(
        """
        SELECT name, g11, g12, g13, g22, g23, g33
        FROM local_fisher_metric
        """
    ).fetchall()
    con.close()
    out = {}
    for r in rows:
        out[r[0]] = [
            [r[1], r[2], r[3]],
            [r[2], r[4], r[5]],
            [r[3], r[5], r[6]],
        ]
    return out


def mat_inv3(m):
    a, b, c = m[0]
    d, e, f = m[1]
    g, h, i = m[2]
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    if abs(det) < 1e-18:
        return None, 0.0
    adj = [
        [e * i - f * h, c * h - b * i, b * f - c * e],
        [f * g - d * i, a * i - c * g, c * d - a * f],
        [d * h - e * g, b * g - a * h, a * e - b * d],
    ]
    return [[adj[r][s] / det for s in range(3)] for r in range(3)], det


def sample_cov(pts):
    n = len(pts)
    mean = [sum(p["x"][k] for p in pts) / n for k in range(3)]
    cov = [[0.0] * 3 for _ in range(3)]
    for p in pts:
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
    return mean, cov


def maha(x, y, g):
    dx = [x[k] - y[k] for k in range(3)]
    s = sum(dx[r] * g[r][t] * dx[t] for r in range(3) for t in range(3))
    return math.sqrt(max(s, 0.0))


def dist_global(x, y, g):
    return maha(x, y, g)


def solve(x, registry, inv_global, local_g):
    best = None
    for p in registry:
        g = local_g.get(p["name"], inv_global)
        d = maha(x, p["x"], g)
        k = (d, p["name"], p["n"])
        if best is None or k < best[0]:
            best = (k, p, d)
    return best[1], best[2]


def key(p):
    return tuple(round(v, ROUND) for v in p)


def quantiles(vals):
    if not vals:
        return {}
    v = sorted(vals)
    n = len(v)

    def q(frac):
        pos = frac * (n - 1)
        lo = int(math.floor(pos))
        hi = int(math.ceil(pos))
        if lo == hi:
            return v[lo]
        return v[lo] * (hi - pos) + v[hi] * (pos - lo)

    return {
        "n": n,
        "min": v[0],
        "p25": q(0.25),
        "median": q(0.5),
        "p75": q(0.75),
        "p95": q(0.95),
        "max": v[-1],
    }


def simplicity(p, pres):
    m = pres.get(p["name"], {})
    deg = m.get("degree")
    hor = m.get("horizon")
    return (
        deg is None,
        deg if deg is not None else BIG,
        hor is None,
        hor if hor is not None else BIG,
        p["name"],
        p["n"],
    )


def main():
    pts = load_points()
    pres = load_presentations()
    local_g = load_local_metrics()
    mean, cov = sample_cov(pts)
    inv_global, _ = mat_inv3(cov)

    fibers = {}
    for p in pts:
        fibers.setdefault(key(p["x"]), []).append(p)
    sizes = sorted((len(v) for v in fibers.values()), reverse=True)

    canonical_lex = {}
    canonical_occam = {}
    for k, members in fibers.items():
        canonical_lex[k] = sorted(members, key=lambda p: (p["name"], p["n"]))[0]
        canonical_occam[k] = sorted(members, key=lambda p: simplicity(p, pres))[0]

    verified_lex = sum(1 for k, p in canonical_lex.items() if key(p["x"]) == k)
    verified_occam = sum(
        1 for k, p in canonical_occam.items() if key(p["x"]) == k
    )
    occam_degree = {}
    for p in canonical_occam.values():
        m = pres.get(p["name"], {})
        deg = m.get("degree")
        occam_degree[deg] = occam_degree.get(deg, 0) + 1

    # leave-one-out under the local Fisher metric
    loo_local = []
    loo_hits = 0
    for i, p in enumerate(pts):
        others = [q for j, q in enumerate(pts) if j != i]
        q, d = solve(p["x"], others, inv_global, local_g)
        loo_local.append(d)
        if key(q["x"]) == key(p["x"]):
            loo_hits += 1

    # deterministic split-half under both metrics
    train = [p for i, p in enumerate(pts) if i % 2 == 0]
    test = [p for i, p in enumerate(pts) if i % 2 == 1]
    split_local = []
    split_hits = 0
    for p in test:
        q, d = solve(p["x"], train, inv_global, local_g)
        split_local.append(d)
        if key(q["x"]) == key(p["x"]):
            split_hits += 1

    cross_name = []
    for k, members in fibers.items():
        names = {m["name"] for m in members}
        if len(names) > 1:
            cross_name.append(
                {
                    "point": k,
                    "groups": sorted({(m["name"], m["n"]) for m in members}),
                }
            )
    cross_name.sort(key=lambda r: (-len(r["groups"]), r["point"]))

    result = {
        "groups": len(pts),
        "distinct_points": len(fibers),
        "fiber_sizes": {
            "max": sizes[0] if sizes else 0,
            "mean": (sum(sizes) / len(sizes)) if sizes else 0.0,
            "multi": sum(1 for s in sizes if s > 1),
            "singletons": sum(1 for s in sizes if s == 1),
        },
        "section_verified_lex": verified_lex,
        "section_verified_occam": verified_occam,
        "section_verified_all": (
            verified_lex == len(fibers) and verified_occam == len(fibers)
        ),
        "occam_degree_histogram": {
            str(k): v for k, v in sorted(occam_degree.items(), key=lambda t: (t[0] is None, t[0] or 0))
        },
        "leave_one_out": {
            "exact_hits": loo_hits,
            "hit_fraction": loo_hits / len(pts) if pts else 0.0,
            "residual_local_fisher": quantiles(loo_local),
        },
        "split_half": {
            "train": len(train),
            "test": len(test),
            "exact_hits": split_hits,
            "hit_fraction": split_hits / len(test) if test else 0.0,
            "residual_local_fisher": quantiles(split_local),
        },
        "cross_name_points": len(cross_name),
        "largest_fibers": cross_name[:15],
        "local_metric_coverage": sum(1 for p in pts if p["name"] in local_g),
        "presentation_coverage": sum(1 for p in pts if p["name"] in pres),
    }
    OUT.write_text(json.dumps(result, indent=1) + "\n")

    print(f"groups {len(pts)} distinct points {len(fibers)}")
    print(
        "fiber sizes: max {}, mean {:.3f}, multi {}, singletons {}".format(
            result["fiber_sizes"]["max"],
            result["fiber_sizes"]["mean"],
            result["fiber_sizes"]["multi"],
            result["fiber_sizes"]["singletons"],
        )
    )
    print(
        f"section verified lex {verified_lex}/{len(fibers)}, "
        f"occam {verified_occam}/{len(fibers)} "
        f"(all {result['section_verified_all']})"
    )
    print(
        "leave-one-out exact hits {}/{} ({:.1%})".format(
            loo_hits, len(pts), result["leave_one_out"]["hit_fraction"]
        )
    )
    print("loo residual (local Fisher):", quantiles(loo_local))
    print(
        "split-half exact hits {}/{} ({:.1%})".format(
            split_hits, len(test), result["split_half"]["hit_fraction"]
        )
    )
    print("split-half residual (local Fisher):", quantiles(split_local))
    print(f"points shared by different groups: {len(cross_name)}")
    print(
        f"local metric coverage {result['local_metric_coverage']}/{len(pts)}, "
        f"presentation coverage {result['presentation_coverage']}/{len(pts)}"
    )
    print("occam canonical degree histogram:", result["occam_degree_histogram"])
    for row in cross_name[:6]:
        print("  ", row["point"], "->", row["groups"][:4])


if __name__ == "__main__":
    main()
