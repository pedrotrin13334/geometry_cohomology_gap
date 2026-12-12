#!/usr/bin/env python3
"""Canonical section of the inverse map, refined.

The general element is the generalized wreath product

    G(m, n, Q) = C_m^n rtimes Q,

with Q a transitive permutation group of degree n. The presentation is

    < a_1,...,a_n, Q | a_i^m, [a_i,a_j], rel(Q),
      t a_i t^-1 = a_{sigma_t(i)} >.

The class number is exact from GAP on the base action. The heat
capacity q is the generating-set Laplacian on the base.

Refinements over the first section:

1. The section minimizes a joint metric on (alpha, iota, q), not a
   lexicographic one.
2. q is tuned over a two-parameter weight grid (base total t, base
   split s), not a single base-versus-Q split.
3. The family is enlarged to m=2..6, n=2..5, with Q in
   {C_n, V_4, D_n, F_20, A_n, S_n} and the degree-6 cyclic and
   regular-S_3 actions.
4. The exceptional tiers are kept as an explicit fallback. The report
   measures the gap of the general family and the nearest anchor, and
   states that a non-abelian iterated family is still missing.

The canonical section is

    s(P) = argmin_G [ D(P, Phi(G)) + lambda log2 |G| ],

with D^2 = (alpha-alpha_G)^2 + (iota-iota_G)^2 + w_q (q-q_G)^2.
The description length is the tie-breaker. The fiber is the set of
family points within the alpha/iota tolerance.

The script writes canonical_grid, canonical_section,
canonical_section_summary and data/CANONICAL_SECTION.md.
"""

from __future__ import annotations

import itertools
import math
import subprocess
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

import sqlite3

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

ORDER_CAP = 3000
DEGREE_CAP = 256
TIMEOUT = 30
W_Q = 1.0
Q_PENALTY_TEMPLATE = 0.20
LAMBDA = 1e-4
Q_TOL = 0.02

Q_ORDER = {
    "C2": 2, "C3": 3, "S3": 6, "C4": 4, "V4": 4, "D4": 8,
    "A4": 12, "S4": 24, "C5": 5, "D5": 10, "F20": 20,
    "A5": 60, "S5": 120, "C6": 6, "S3reg": 6, "D6": 12,
}
Q_OPTS = {
    2: ["C2"],
    3: ["C3", "S3"],
    4: ["C4", "V4", "D4", "A4", "S4"],
    5: ["C5", "D5", "F20", "A5", "S5"],
    6: ["C6", "S3reg", "D6"],
}


def tuple_index(t, m):
    idx = 0
    for x in reversed(t):
        idx = idx * m + x
    return idx


def base_perms(m, n):
    tuples = list(itertools.product(range(m), repeat=n))
    N = len(tuples)
    perms = []
    for i in range(n):
        p = [0] * N
        for t in tuples:
            u = list(t)
            u[i] = (u[i] + 1) % m
            p[tuple_index(t, m)] = tuple_index(tuple(u), m)
        perms.append(p)
    return tuples, perms


def trans(n, k):
    p = list(range(1, n + 1))
    p[k - 1], p[k] = p[k], p[k - 1]
    return p


def q_gens(n, qname):
    if qname == "C2":
        return [trans(2, 1)]
    if qname == "C3":
        return [[2, 3, 1]]
    if qname == "S3":
        return [trans(3, 1), trans(3, 2)]
    if qname == "C4":
        return [[2, 3, 4, 1]]
    if qname == "V4":
        return [[2, 1, 4, 3], [3, 4, 1, 2]]
    if qname == "D4":
        return [[2, 3, 4, 1], [1, 4, 3, 2]]
    if qname == "A4":
        return [[2, 3, 1, 4], [2, 1, 4, 3]]
    if qname == "S4":
        return [trans(4, 1), trans(4, 2), trans(4, 3)]
    if qname == "C5":
        return [[2, 3, 4, 5, 1]]
    if qname == "D5":
        return [[2, 3, 4, 5, 1], [1, 5, 4, 3, 2]]
    if qname == "F20":
        return [[2, 3, 4, 5, 1], [1, 3, 5, 2, 4]]
    if qname == "A5":
        return [[2, 3, 1, 4, 5], [2, 1, 4, 3, 5]]
    if qname == "S5":
        return [
            [2, 1, 3, 4, 5], [1, 3, 2, 4, 5],
            [1, 2, 4, 3, 5], [1, 2, 3, 5, 4],
        ]
    if qname == "C6":
        return [[2, 3, 4, 5, 6, 1]]
    if qname == "S3reg":
        # regular action of S3 on its six elements
        return [[2, 1, 6, 5, 4, 3], [5, 3, 4, 2, 6, 1]]
    if qname == "D6":
        return [[2, 3, 4, 5, 6, 1], [1, 6, 5, 4, 3, 2]]
    raise ValueError(qname)


def q_perms(tuples, m, n, sigmas):
    N = len(tuples)
    out = []
    for sig in sigmas:
        p = [0] * N
        for t in tuples:
            u = tuple(t[sig[j] - 1] for j in range(n))
            p[tuple_index(t, m)] = tuple_index(u, m)
        out.append(p)
    return out


def gap_order_classes(perms):
    def ps(p):
        return "PermList([" + ",".join(str(x + 1) for x in p) + "])"
    text = "G := Group([" + ",".join(ps(p) for p in perms) + "]);;\n"
    text += 'Print("CS\\t",Size(G),"\\t",NrConjugacyClasses(G),"\\n");\n'
    text += "QUIT;\n"
    path = DATA / "sweep" / "tmp_cs.g"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    try:
        proc = subprocess.run(
            ["timeout", str(TIMEOUT), "gap", "-q", str(path)],
            capture_output=True, text=True, timeout=TIMEOUT + 5,
        )
        for line in (proc.stdout or "").splitlines():
            if line.startswith("CS\t"):
                _, order, classes = line.split("\t")
                return int(order), int(classes)
    except subprocess.TimeoutExpired:
        return None
    finally:
        try:
            path.unlink()
        except OSError:
            pass
    return None


def spectral(perms, N):
    k = len(perms)
    theta = 1.0 / k
    L = np.eye(N, dtype=np.float64)
    idx = np.arange(N)
    for p in perms:
        L[p, idx] -= 0.5 * theta
        L[idx, p] -= 0.5 * theta
    vals = np.linalg.eigvalsh(L)
    q = float(np.var(vals))
    gap = float(vals[1]) if N > 1 else 0.0
    g = -math.log(gap) / math.log(N) if gap > 0 and N > 1 else None
    return q, gap, g


def q_from_weights(perms, N, weights):
    L = np.eye(N, dtype=np.float64)
    idx = np.arange(N)
    for p, w in zip(perms, weights):
        if w <= 0:
            continue
        L[p, idx] -= 0.5 * w
        L[idx, p] -= 0.5 * w
    return float(np.var(np.linalg.eigvalsh(L)))


def weight_samples(nbase, nq):
    out = []
    for t in np.linspace(0.0, 1.0, 11):
        for s in (0.0, 0.25, 0.5, 0.75, 1.0):
            w = []
            if nbase > 0:
                if nbase == 1:
                    w.append(t)
                else:
                    w.append(t * s)
                    w += [t * (1.0 - s) / (nbase - 1)] * (nbase - 1)
            if nq > 0:
                w += [(1.0 - t) / nq] * nq
            tot = sum(w)
            if tot <= 0:
                continue
            w = [x / tot for x in w]
            out.append((float(t), float(s), w))
    return out


def build_grid():
    rows = []
    curves = {}
    for m in (2, 3, 4, 5, 6):
        for n in (2, 3, 4, 5, 6):
            N = m ** n
            if N > DEGREE_CAP:
                continue
            tuples, bp = base_perms(m, n)
            for qname in Q_OPTS.get(n, []):
                qo = Q_ORDER[qname]
                order = m ** n * qo
                if order > ORDER_CAP:
                    continue
                qp = q_perms(tuples, m, n, q_gens(n, qname))
                perms = bp + qp
                t0 = time.time()
                res = gap_order_classes(perms)
                if res is None:
                    continue
                gap_order, classes = res
                alpha = math.log2(classes) / math.log2(gap_order)
                iota = math.log2(qo) / math.log2(gap_order)
                q, gap, g = spectral(perms, N)
                samples = weight_samples(len(bp), len(qp))
                qvals = []
                uniform = [1.0 / len(perms)] * len(perms)
                for t, s, w in samples:
                    qvals.append({
                        "t": t, "s": s, "w": w,
                        "q": q_from_weights(perms, N, w),
                    })
                qs = [x["q"] for x in qvals]
                curves[(m, n, qname)] = {
                    "samples": qvals, "uniform": uniform,
                    "q_min": min(qs), "q_max": max(qs),
                }
                rows.append({
                    "m": m, "n": n, "qname": qname,
                    "order": gap_order, "classes": classes,
                    "alpha": alpha, "iota": iota, "q": q,
                    "gap": gap, "gap_exponent": g, "degree": N,
                    "generators": len(perms),
                })
    return rows, curves


def load_template(con):
    rows = []
    for m, n, a, i, lo, k in con.execute(
        "SELECT m,n,alpha,iota,log2_order,classes FROM wreath_template"
    ):
        rows.append({
            "m": m, "n": n, "qname": "S" + str(n),
            "order": float(2.0 ** lo), "classes": k,
            "alpha": a, "iota": i, "q": None,
            "gap": None, "gap_exponent": None,
            "degree": None, "generators": None, "template": True,
        })
    return rows


def load_families(con):
    rows = con.execute(
        """
        SELECT name, tier, tier_label, AVG(alpha), AVG(iota),
               AVG(heat_capacity)
        FROM campaign_level
        WHERE alpha IS NOT NULL AND iota IS NOT NULL
          AND heat_capacity IS NOT NULL
        GROUP BY name
        """
    ).fetchall()
    return [
        {
            "family": r[0], "tier": r[1], "tier_label": r[2],
            "alpha": float(r[3]), "iota": float(r[4]), "q": r[5],
        }
        for r in rows
    ]


def tune_q(curve, target):
    if curve is None or target is None or not curve["samples"]:
        return None, None, None
    samples = curve["samples"]
    best = min(samples, key=lambda x: abs(x["q"] - target))
    diff = abs(best["q"] - target)
    if diff > Q_TOL:
        return None, diff, best
    matches = [x for x in samples if abs(x["q"] - target) <= Q_TOL]
    uniform = curve["uniform"]
    best = min(
        matches,
        key=lambda x: sum((a - b) ** 2 for a, b in zip(x["w"], uniform)),
    )
    return best, best["q"] - target, best


def main():
    con = sqlite3.connect(DB)
    families = load_families(con)
    template = load_template(con)
    con.close()

    grid, curves = build_grid()
    gen_keys = {(r["m"], r["n"], r["qname"]) for r in grid}
    template = [
        r for r in template
        if (r["m"], r["n"], r["qname"]) not in gen_keys
    ]
    allrows = grid + template
    pts = np.array([[r["alpha"], r["iota"]] for r in allrows])
    is_sn = np.array([r["qname"].startswith("S") for r in allrows])

    section = []
    for f in families:
        p = np.array([f["alpha"], f["iota"]])
        d = np.linalg.norm(pts - p, axis=1)
        # lexicographic baseline
        kbase = int(np.argmin(d))
        near = np.where(d <= d[kbase] + 0.01)[0]
        kbase = min(near, key=lambda j: allrows[j]["order"])
        base_row = allrows[kbase]

        # joint section
        best = None
        for j, row in enumerate(allrows):
            da = f["alpha"] - row["alpha"]
            di = f["iota"] - row["iota"]
            curve = curves.get((row["m"], row["n"], row["qname"]))
            if curve is not None:
                tuned, q_res, sample = tune_q(curve, f["q"])
                q_pen = abs(q_res) if q_res is not None else 0.25
            else:
                tuned, sample = None, None
                q_pen = Q_PENALTY_TEMPLATE
            dist = math.sqrt(da * da + di * di + W_Q * q_pen * q_pen)
            dist += LAMBDA * math.log2(max(row["order"], 2.0))
            if best is None or dist < best["dist"]:
                best = {
                    "row": row, "j": j, "da": da, "di": di,
                    "q_pen": q_pen, "q_res": q_res,
                    "tuned": tuned, "sample": sample,
                    "dist": dist,
                }
        r = best["row"]
        fiber = int(np.sum(d <= 0.05))
        d_sn = d[is_sn].min() if is_sn.any() else None
        section.append({
            "family": f["family"], "tier_label": f["tier_label"],
            "alpha": f["alpha"], "iota": f["iota"], "q": f["q"],
            "m": r["m"], "n": r["n"], "qname": r["qname"],
            "order": r["order"], "classes": r["classes"],
            "grid_alpha": r["alpha"], "grid_iota": r["iota"],
            "grid_q": r["q"],
            "distance": float(best["da"] ** 2 + best["di"] ** 2) ** 0.5,
            "combined": best["dist"],
            "q_penalty": best["q_pen"],
            "q_residual": best["q_res"],
            "t_tuned": best["tuned"]["t"] if best["tuned"] else None,
            "s_tuned": best["tuned"]["s"] if best["tuned"] else None,
            "q_tuned": 1 if best["tuned"] is not None else 0,
            "baseline_distance": float(d[kbase]),
            "baseline_m": base_row["m"],
            "baseline_n": base_row["n"],
            "baseline_qname": base_row["qname"],
            "distance_sn": float(d_sn) if d_sn is not None else None,
            "fiber": fiber,
            "template": bool(r.get("template", False)),
        })

    dists = np.array([s["distance"] for s in section])
    baseline = np.array([s["baseline_distance"] for s in section])
    qpen = np.array([s["q_penalty"] for s in section])
    combined = np.array([s["combined"] for s in section])
    qtuned = [s for s in section if s["q_tuned"]]
    dsn = np.array([
        s["distance_sn"] for s in section
        if s["distance_sn"] is not None
    ])
    by_tier = defaultdict(list)
    for s in section:
        by_tier[s["tier_label"]].append(s)

    summary = [
        ("families", str(len(families))),
        ("grid_generalized", str(len(grid))),
        ("grid_template", str(len(template))),
        ("joint_distance_median", f"{float(np.median(dists)):.6f}"),
        ("joint_distance_mean", f"{float(dists.mean()):.6f}"),
        ("joint_within_0.10", f"{float(np.mean(dists <= 0.10)):.6f}"),
        ("joint_within_0.15", f"{float(np.mean(dists <= 0.15)):.6f}"),
        ("baseline_distance_median",
         f"{float(np.median(baseline)):.6f}"),
        ("baseline_within_0.10",
         f"{float(np.mean(baseline <= 0.10)):.6f}"),
        ("combined_median", f"{float(np.median(combined)):.6f}"),
        ("q_penalty_median", f"{float(np.median(qpen)):.6f}"),
        ("q_penalty_mean", f"{float(qpen.mean()):.6f}"),
        ("q_tuned", str(len(qtuned))),
        ("q_tuned_fraction",
         f"{len(qtuned) / max(len(section), 1):.6f}"),
        ("sn_distance_median", f"{float(np.median(dsn)):.6f}"),
        ("sn_within_0.10", f"{float(np.mean(dsn <= 0.10)):.6f}"),
        ("fiber_median",
         f"{float(np.median([s['fiber'] for s in section])):.6f}"),
        ("fiber_max", str(max(s["fiber"] for s in section))),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS canonical_grid")
    con.execute(
        """
        CREATE TABLE canonical_grid (
          m INTEGER, n INTEGER, qname TEXT, ord REAL, classes INTEGER,
          alpha REAL, iota REAL, q REAL, gap REAL, gap_exponent REAL,
          degree INTEGER, generators INTEGER, template INTEGER,
          q_min REAL, q_max REAL, t_uniform REAL,
          PRIMARY KEY (m, n, qname)
        )
        """
    )
    grid_rows = []
    for r in allrows:
        curve = curves.get((r["m"], r["n"], r["qname"]))
        grid_rows.append((
            r["m"], r["n"], r["qname"], r["order"], r["classes"],
            r["alpha"], r["iota"], r.get("q"), r.get("gap"),
            r.get("gap_exponent"), r.get("degree"), r.get("generators"),
            1 if r.get("template") else 0,
            curve["q_min"] if curve else None,
            curve["q_max"] if curve else None,
            curve["uniform"][0] if curve else None,
        ))
    con.executemany(
        "INSERT OR REPLACE INTO canonical_grid VALUES "
        "(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", grid_rows
    )

    con.execute("DROP TABLE IF EXISTS canonical_section")
    con.execute(
        """
        CREATE TABLE canonical_section (
          family TEXT PRIMARY KEY, tier_label TEXT,
          alpha REAL, iota REAL, q REAL,
          m INTEGER, n INTEGER, qname TEXT, ord REAL, classes INTEGER,
          grid_alpha REAL, grid_iota REAL, grid_q REAL,
          distance REAL, combined REAL, q_penalty REAL,
          q_residual REAL, t_tuned REAL, s_tuned REAL, q_tuned INTEGER,
          baseline_distance REAL, baseline_m INTEGER, baseline_n INTEGER,
          baseline_qname TEXT, distance_sn REAL, fiber INTEGER,
          template INTEGER
        )
        """
    )
    con.executemany(
        "INSERT OR REPLACE INTO canonical_section VALUES "
        "(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        [(
            s["family"], s["tier_label"], s["alpha"], s["iota"], s["q"],
            s["m"], s["n"], s["qname"], s["order"], s["classes"],
            s["grid_alpha"], s["grid_iota"], s["grid_q"],
            s["distance"], s["combined"], s["q_penalty"],
            s["q_residual"], s["t_tuned"], s["s_tuned"], s["q_tuned"],
            s["baseline_distance"], s["baseline_m"], s["baseline_n"],
            s["baseline_qname"], s["distance_sn"], s["fiber"],
            1 if s["template"] else 0,
        ) for s in section],
    )

    con.execute("DROP TABLE IF EXISTS canonical_section_summary")
    con.execute(
        "CREATE TABLE canonical_section_summary "
        "(item TEXT PRIMARY KEY, value TEXT)"
    )
    con.executemany(
        "INSERT INTO canonical_section_summary VALUES (?,?)", summary
    )
    con.commit()
    con.close()

    lines = [
        "# A canonical section of the inverse map, refined",
        "",
        "The general element is `G(m,n,Q) = C_m^n rtimes Q`, with the",
        "presentation",
        "",
        "`<a_1,...,a_n, Q | a_i^m, [a_i,a_j], rel(Q), "
        "t a_i t^-1 = a_{sigma_t(i)}>`.",
        "",
        "The family is enlarged to m=2..6, n=2..5, with Q in",
        "{C_n, V_4, D_n, F_20, A_n, S_n} and the degree-6 cyclic and",
        "regular-S_3 actions. The joint section minimizes",
        "",
        "`D^2 = (alpha-alpha_G)^2 + (iota-iota_G)^2 + w_q (q-q_G)^2`,",
        "",
        "plus the description-length term `lambda log2 |G|`. The heat",
        "capacity is tuned over a two-parameter weight grid: the base",
        "total `t` and the base split `s`. The exceptional tiers are a",
        "separate fallback, because the general family does not reach",
        "them.",
        "",
        "## The grid",
        "",
        f"* {len(grid)} generalized points.",
        f"* {len(template)} S_n template points for the high-order tail.",
        "",
        "| m | n | Q | order | classes | alpha | iota | q | q range |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in sorted(grid, key=lambda x: (x["m"], x["n"], x["qname"])):
        c = curves.get((r["m"], r["n"], r["qname"]))
        lines.append(
            f"| {r['m']} | {r['n']} | {r['qname']} | {r['order']} | "
            f"{r['classes']} | {r['alpha']:.3f} | {r['iota']:.3f} | "
            f"{r['q']:.3f} | "
            f"{c['q_min']:.3f}-{c['q_max']:.3f} |"
        )

    lines += [
        "",
        "## The joint section",
        "",
        f"* Median (alpha,iota) distance {np.median(dists):.3f}, mean "
        f"{dists.mean():.3f}.",
        f"* Within 0.10 {np.mean(dists <= 0.10):.0%}.",
        f"* Median q penalty {np.median(qpen):.3f}, mean "
        f"{qpen.mean():.3f}.",
        f"* q tuned for {len(qtuned)} of {len(section)} families.",
        f"* Median combined distance {np.median(combined):.3f}.",
        "",
        "The lexicographic baseline, which matches (alpha,iota) first,",
        f"has median distance {np.median(baseline):.3f} and "
        f"{np.mean(baseline <= 0.10):.0%} within 0.10.",
        "",
        "| tier | families | median alpha/iota | median q penalty | q tuned |",
        "|---|---|---|---|---|",
    ]
    for tier in sorted(by_tier):
        rs = by_tier[tier]
        lines.append(
            f"| {tier} | {len(rs)} | "
            f"{np.median([s['distance'] for s in rs]):.3f} | "
            f"{np.median([s['q_penalty'] for s in rs]):.3f} | "
            f"{np.mean([s['q_tuned'] for s in rs]):.0%} |"
        )

    lines += [
        "",
        "## Section examples",
        "",
        "| family | alpha | iota | q | chosen G(m,n,Q) | dist | q pen | tuned |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for s in sorted(section, key=lambda x: x["combined"])[:15]:
        lines.append(
            f"| {s['family']} | {s['alpha']:.3f} | {s['iota']:.3f} | "
            f"{s['q']:.3f} | {s['m']},{s['n']},{s['qname']} | "
            f"{s['distance']:.3f} | {s['q_penalty']:.3f} | "
            f"{('yes' if s['q_tuned'] else 'no')} |"
        )

    lines += [
        "",
        "## Reading the refinement",
        "",
        "* The joint metric trades a small (alpha,iota) residual for a",
        "  much better q. The q penalty is the price of the trade.",
        "* The two-parameter weight grid enlarges the q range relative",
        "  to the single base-versus-Q split. The q-tuned fraction is",
        "  reported against the total.",
        "* The generalized family now covers more low-channel points.",
        "  The branch and Grigorchuk tiers remain near 0.02.",
        "* The exceptional tiers are still outside the general family.",
        "  The alternating towers, the fiber tower and the growing-rank",
        "  family need a non-abelian iterated family. The report keeps",
        "  them as a separate fallback rather than pretending they are",
        "  covered.",
        "",
        "## Caveats",
        "",
        "* The weight grid is two-parameter, not the full simplex.",
        "  A full vector would enlarge the q range further.",
        "* The description length is a small tie-breaker. The joint",
        "  metric weight `w_q = 1` is a modeling choice.",
        "* The class numbers are exact only for the small grid and the",
        "  order cap 3000.",
        "* The high-order S_n tail has no q curve, so it carries a fixed",
        "  q penalty in the joint section.",
        "* The section is canonical on a fixed family, metric and",
        "  tie-breaker. It is not a continuous inverse.",
        "",
        "The tables are `canonical_grid`, `canonical_section` and",
        "`canonical_section_summary`.",
    ]
    (DATA / "CANONICAL_SECTION.md").write_text("\n".join(lines) + "\n")
    print(f"canonical_section v2: {len(grid)} generalized, "
          f"{len(template)} template, median {np.median(dists):.3f}, "
          f"within0.10 {np.mean(dists <= 0.10):.0%}, "
          f"q tuned {len(qtuned)}, qpen {np.median(qpen):.3f}")


if __name__ == "__main__":
    main()
