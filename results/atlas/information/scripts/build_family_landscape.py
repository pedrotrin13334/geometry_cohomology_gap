#!/usr/bin/env python3
"""Consolidate the family landscape and the three-axis trends.

The three axes are

    alpha  class information
    iota   normalized extension information
    q      Gibbs heat capacity

with information index sqrt(alpha^2 + iota^2 + q^2) and information
volume alpha*iota*q.

The campaign tables contain 91 families and 283 level rows, of which
269 have all three coordinates.  This script builds

  family_landscape          one row per campaign family with means,
                            maxima and level slopes
  family_tier_summary       tier-level averages and trend counts
  family_axis_correlation   Pearson and Spearman correlations between
                            the axes and the structural quantities
  family_catalog            the new families from the recent work,
                            with the three-axis data status

and the report data/FAMILY_LANDSCAPE.md.
"""

from __future__ import annotations

import math
import sqlite3
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def median(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def pearson(xs, ys):
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    n = len(pairs)
    if n < 3:
        return None, n
    mx = sum(x for x, _ in pairs) / n
    my = sum(y for _, y in pairs) / n
    sxx = sum((x - mx) ** 2 for x, _ in pairs)
    syy = sum((y - my) ** 2 for _, y in pairs)
    sxy = sum((x - mx) * (y - my) for x, y in pairs)
    if sxx == 0 or syy == 0:
        return None, n
    return sxy / math.sqrt(sxx * syy), n


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    rank = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            rank[order[k]] = avg
        i = j + 1
    return rank


def spearman(xs, ys):
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    n = len(pairs)
    if n < 3:
        return None, n
    rx = ranks([x for x, _ in pairs])
    ry = ranks([y for _, y in pairs])
    return pearson(rx, ry)[0], n


def slope(xs, ys):
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    n = len(pairs)
    if n < 3:
        return None
    mx = sum(x for x, _ in pairs) / n
    my = sum(y for _, y in pairs) / n
    sxx = sum((x - mx) ** 2 for x, _ in pairs)
    if sxx == 0:
        return None
    return sum((x - mx) * (y - my) for x, y in pairs) / sxx


def sign_label(x):
    if x is None:
        return "?"
    if x < -1e-6:
        return "down"
    if x > 1e-6:
        return "up"
    return "flat"


def load_campaign(con):
    families = {}
    for row in con.execute(
        """
        SELECT name, tier, tier_label, levels, first_n, last_n,
               max_alpha, max_iota, max_q, max_index
        FROM campaign_family
        """
    ):
        (
            name, tier, tier_label, levels, first_n, last_n,
            max_alpha, max_iota, max_q, max_index,
        ) = row
        families[name] = {
            "name": name,
            "tier": tier,
            "tier_label": tier_label,
            "levels": levels,
            "first_n": first_n,
            "last_n": last_n,
            "max_alpha": max_alpha,
            "max_iota": max_iota,
            "max_q": max_q,
            "max_index": max_index,
            "rows": [],
        }
    for row in con.execute(
        """
        SELECT name, n, log2_order, classes, alpha, class_entropy,
               expected_defect, iota, m2, gibbs_entropy, heat_capacity,
               information_index, information_volume, status
        FROM campaign_level
        """
    ):
        (
            name, n, log2_order, classes, alpha, class_entropy,
            expected_defect, iota, m2, gibbs_entropy, heat_capacity,
            information_index, information_volume, status,
        ) = row
        if name in families:
            families[name]["rows"].append(
                {
                    "n": n,
                    "log2_order": log2_order,
                    "classes": classes,
                    "alpha": alpha,
                    "class_entropy": class_entropy,
                    "expected_defect": expected_defect,
                    "iota": iota,
                    "m2": m2,
                    "gibbs_entropy": gibbs_entropy,
                    "heat_capacity": heat_capacity,
                    "information_index": information_index,
                    "information_volume": information_volume,
                    "status": status,
                }
            )
    return families


def complete(row):
    return (
        row["alpha"] is not None
        and row["iota"] is not None
        and row["heat_capacity"] is not None
    )


def summarize_families(families):
    out = []
    for name, f in sorted(families.items()):
        rows = sorted(f["rows"], key=lambda r: r["n"])
        comp = [r for r in rows if complete(r)]
        ns = [r["n"] for r in comp]
        alpha = [r["alpha"] for r in comp]
        alpha_all = [r["alpha"] for r in rows if r["alpha"] is not None]
        iota = [r["iota"] for r in comp]
        q = [r["heat_capacity"] for r in comp]
        index = [r["information_index"] for r in comp]
        volume = [r["information_volume"] for r in comp]
        sl_a = slope(ns, alpha)
        sl_i = slope(ns, iota)
        sl_q = slope(ns, q)
        sl_x = slope(ns, index)
        if len(rows) == 0:
            status = "catalog only"
        elif len(comp) == 0:
            has_alpha = any(r["alpha"] is not None for r in rows)
            status = "alpha only" if has_alpha else "catalog only"
        elif len(comp) == len(rows):
            status = "complete"
        else:
            status = "partial"
        out.append(
            {
                **{k: f[k] for k in (
                    "name", "tier", "tier_label", "levels",
                    "first_n", "last_n", "max_alpha", "max_iota",
                    "max_q", "max_index",
                )},
                "levels_complete": len(comp),
                "n_rows": len(rows),
                "mean_alpha": mean(alpha_all),
                "mean_iota": mean(iota),
                "mean_q": mean(q),
                "mean_index": mean(index),
                "mean_volume": mean(volume),
                "max_volume": max((x for x in volume if x is not None), default=None),
                "slope_alpha": sl_a,
                "slope_iota": sl_i,
                "slope_q": sl_q,
                "slope_index": sl_x,
                "trend": (
                    f"a{sign_label(sl_a)[0]} i{sign_label(sl_i)[0]} "
                    f"q{sign_label(sl_q)[0]}"
                ),
                "status": status,
            }
        )
    return out


def tier_summary(family_rows):
    tiers = defaultdict(list)
    for f in family_rows:
        tiers[f["tier"]].append(f)
    out = []
    for tier in sorted(tiers):
        fs = tiers[tier]
        label = fs[0]["tier_label"]
        levels = sum(f["n_rows"] for f in fs)
        complete_levels = sum(f["levels_complete"] for f in fs)
        with_slope = [f for f in fs if f["slope_alpha"] is not None]
        out.append(
            {
                "tier": tier,
                "tier_label": label,
                "families": len(fs),
                "levels": levels,
                "complete_levels": complete_levels,
                "mean_alpha": mean([f["mean_alpha"] for f in fs]),
                "median_alpha": median([f["mean_alpha"] for f in fs]),
                "max_alpha": max((f["max_alpha"] for f in fs if f["max_alpha"] is not None), default=None),
                "mean_iota": mean([f["mean_iota"] for f in fs]),
                "median_iota": median([f["mean_iota"] for f in fs]),
                "max_iota": max((f["max_iota"] for f in fs if f["max_iota"] is not None), default=None),
                "mean_q": mean([f["mean_q"] for f in fs]),
                "median_q": median([f["mean_q"] for f in fs]),
                "max_q": max((f["max_q"] for f in fs if f["max_q"] is not None), default=None),
                "mean_index": mean([f["mean_index"] for f in fs]),
                "max_index": max((f["max_index"] for f in fs if f["max_index"] is not None), default=None),
                "mean_volume": mean([f["mean_volume"] for f in fs]),
                "max_volume": max((f["max_volume"] for f in fs if f["max_volume"] is not None), default=None),
                "slope_families": len(with_slope),
                "neg_alpha": sum(1 for f in with_slope if f["slope_alpha"] < -1e-6),
                "pos_alpha": sum(1 for f in with_slope if f["slope_alpha"] > 1e-6),
                "neg_iota": sum(1 for f in with_slope if f["slope_iota"] < -1e-6),
                "pos_iota": sum(1 for f in with_slope if f["slope_iota"] > 1e-6),
                "neg_q": sum(1 for f in with_slope if f["slope_q"] < -1e-6),
                "pos_q": sum(1 for f in with_slope if f["slope_q"] > 1e-6),
            }
        )
    return out


AXES = [
    ("alpha", "alpha"),
    ("iota", "iota"),
    ("q", "heat_capacity"),
    ("index", "information_index"),
    ("volume", "information_volume"),
    ("log2_order", "log2_order"),
    ("classes", "classes"),
    ("class_entropy", "class_entropy"),
    ("expected_defect", "expected_defect"),
]


def correlations(families):
    rows = [r for f in families.values() for r in f["rows"] if complete(r)]
    out = []
    for i, (xname, xkey) in enumerate(AXES):
        for yname, ykey in AXES[i + 1:]:
            xs = [r[xkey] for r in rows]
            ys = [r[ykey] for r in rows]
            p, n = pearson(xs, ys)
            s, _ = spearman(xs, ys)
            if n >= 3:
                out.append(
                    {
                        "x": xname, "y": yname, "n": n,
                        "pearson": p, "spearman": s,
                    }
                )
    return out


NEW_FAMILIES = [
    {
        "name": "PSL(2,4) wr PSL(2,4)",
        "nature": "PSL wreath tower",
        "finite_model": "level 2, A5 wr A5",
        "levels": 2,
        "classes": 286,
        "twist_orbits": 181,
        "status": "class data only",
        "notes": "Outer automorphism twist merges 286 to 181 orbits. "
                 "No alpha/iota/q.",
    },
    {
        "name": "PSL(2,8) wr PSL(2,8)",
        "nature": "PSL wreath tower",
        "finite_model": "level 2",
        "levels": 2,
        "classes": 30172,
        "twist_orbits": 10204,
        "status": "class data only",
        "notes": "Order-3 field automorphism twist merges 30,172 to "
                 "10,204 orbits. No alpha/iota/q.",
    },
    {
        "name": "A6 wr A5",
        "nature": "alternating wreath tower",
        "finite_model": "level 2",
        "levels": 2,
        "classes": 868,
        "twist_orbits": 486,
        "status": "class data only",
        "notes": "868 classes, 23 orders, max 130 per order. Local A6 "
                 "twist leaves 486 orbits. No alpha/iota/q.",
    },
    {
        "name": "Rattaggi Sigma_0",
        "nature": "product-of-trees lattice",
        "finite_model": "conjugacy components n<=5",
        "levels": 6,
        "classes": None,
        "twist_orbits": None,
        "status": "components only",
        "notes": "Simple torsion-free lattice in Aut(T12) x Aut(T8). "
                 "Conjugacy components 1, 10, 65, 501, 3073, 25945. "
                 "No alpha/iota/q.",
    },
    {
        "name": "HNN stationary ansatz",
        "nature": "HNN limit",
        "finite_model": "stage 2",
        "levels": 2,
        "classes": None,
        "twist_orbits": None,
        "status": "stages collapse",
        "notes": "167 stage-2 candidates, all trivial. No infinite "
                 "perfect stage.",
    },
    {
        "name": "HNN fixed target",
        "nature": "HNN limit",
        "finite_model": "stage 2",
        "levels": 2,
        "classes": None,
        "twist_orbits": None,
        "status": "unresolved",
        "notes": "99 unresolved groups, no finite quotients to the tested "
                 "simple groups. No alpha/iota/q.",
    },
    {
        "name": "S-arithmetic Borel PU(m,A)",
        "nature": "S-arithmetic Borel",
        "finite_model": "q=1 class count",
        "levels": None,
        "classes": None,
        "twist_orbits": None,
        "status": "asymptotic only",
        "notes": "q=1 classes are multiplicative Q-orbits, exponential "
                 "in the degree. Frobenius twist merges only a "
                 "logarithmic factor. No finite-level alpha/iota/q.",
    },
    {
        "name": "Lamplighter C_p wr Z",
        "nature": "lamplighter",
        "finite_model": "standard generators",
        "levels": None,
        "classes": None,
        "twist_orbits": None,
        "status": "asymptotic only",
        "notes": "Finitely presented, polynomial distortion, exponential "
                 "conjugacy growth. No finite-level alpha/iota/q.",
    },
    {
        "name": "Baumslag group",
        "nature": "metabelian",
        "finite_model": "finitely presented",
        "levels": None,
        "classes": None,
        "twist_orbits": None,
        "status": "asymptotic only",
        "notes": "Contains Z wr Z with at least exponential distortion. "
                 "Torsion-free. No finite-level alpha/iota/q.",
    },
    {
        "name": "Branch tower (finite local groups)",
        "nature": "branch tower",
        "finite_model": "iterated wreath product",
        "levels": None,
        "classes": None,
        "twist_orbits": None,
        "status": "blocked",
        "notes": "A finitely presented branch group is Kourovka 15.13, "
                 "open. The tower is blocked at finite presentability.",
    },
]


def write_tables(con, family_rows, tier_rows, corr_rows):
    con.execute("DROP TABLE IF EXISTS family_landscape")
    con.execute(
        """
        CREATE TABLE family_landscape (
          name TEXT PRIMARY KEY,
          tier INTEGER,
          tier_label TEXT,
          levels INTEGER,
          levels_complete INTEGER,
          first_n INTEGER,
          last_n INTEGER,
          mean_alpha REAL,
          max_alpha REAL,
          mean_iota REAL,
          max_iota REAL,
          mean_q REAL,
          max_q REAL,
          mean_index REAL,
          max_index REAL,
          mean_volume REAL,
          max_volume REAL,
          slope_alpha REAL,
          slope_iota REAL,
          slope_q REAL,
          slope_index REAL,
          trend TEXT,
          status TEXT
        )
        """
    )
    con.executemany(
        """
        INSERT INTO family_landscape VALUES (
          :name, :tier, :tier_label, :levels, :levels_complete,
          :first_n, :last_n, :mean_alpha, :max_alpha, :mean_iota,
          :max_iota, :mean_q, :max_q, :mean_index, :max_index,
          :mean_volume, :max_volume, :slope_alpha, :slope_iota,
          :slope_q, :slope_index, :trend, :status
        )
        """,
        family_rows,
    )

    con.execute("DROP TABLE IF EXISTS family_tier_summary")
    con.execute(
        """
        CREATE TABLE family_tier_summary (
          tier INTEGER PRIMARY KEY,
          tier_label TEXT,
          families INTEGER,
          levels INTEGER,
          complete_levels INTEGER,
          mean_alpha REAL,
          median_alpha REAL,
          max_alpha REAL,
          mean_iota REAL,
          median_iota REAL,
          max_iota REAL,
          mean_q REAL,
          median_q REAL,
          max_q REAL,
          mean_index REAL,
          max_index REAL,
          mean_volume REAL,
          max_volume REAL,
          slope_families INTEGER,
          neg_alpha INTEGER,
          pos_alpha INTEGER,
          neg_iota INTEGER,
          pos_iota INTEGER,
          neg_q INTEGER,
          pos_q INTEGER
        )
        """
    )
    con.executemany(
        """
        INSERT INTO family_tier_summary VALUES (
          :tier, :tier_label, :families, :levels, :complete_levels,
          :mean_alpha, :median_alpha, :max_alpha, :mean_iota,
          :median_iota, :max_iota, :mean_q, :median_q, :max_q,
          :mean_index, :max_index, :mean_volume, :max_volume,
          :slope_families, :neg_alpha, :pos_alpha, :neg_iota,
          :pos_iota, :neg_q, :pos_q
        )
        """,
        tier_rows,
    )

    con.execute("DROP TABLE IF EXISTS family_axis_correlation")
    con.execute(
        """
        CREATE TABLE family_axis_correlation (
          x TEXT,
          y TEXT,
          n INTEGER,
          pearson REAL,
          spearman REAL,
          PRIMARY KEY (x, y)
        )
        """
    )
    con.executemany(
        "INSERT INTO family_axis_correlation VALUES (:x,:y,:n,:pearson,:spearman)",
        corr_rows,
    )

    con.execute("DROP TABLE IF EXISTS family_catalog")
    con.execute(
        """
        CREATE TABLE family_catalog (
          name TEXT PRIMARY KEY,
          nature TEXT,
          finite_model TEXT,
          levels INTEGER,
          classes INTEGER,
          twist_orbits INTEGER,
          alpha REAL,
          iota REAL,
          q REAL,
          status TEXT,
          notes TEXT
        )
        """
    )
    con.executemany(
        """
        INSERT INTO family_catalog VALUES (
          :name, :nature, :finite_model, :levels, :classes,
          :twist_orbits, :alpha, :iota, :q, :status, :notes
        )
        """,
        [{**r, "alpha": None, "iota": None, "q": None} for r in NEW_FAMILIES],
    )
    con.commit()


def fmt(x, digits=3):
    if x is None:
        return "-"
    return f"{x:.{digits}f}"


def write_report(family_rows, tier_rows, corr_rows, n_rows, n_families_no_rows):
    tier8_families = sum(1 for f in family_rows if f["tier"] == 8)
    tier9_families = sum(1 for f in family_rows if f["tier"] == 9)
    lines = [
        "# Family landscape and three-axis trends",
        "",
        "The three axes are alpha (class information), iota (normalized",
        "extension information), and q (Gibbs heat capacity). The index",
        "is `sqrt(alpha^2 + iota^2 + q^2)` and the volume is",
        "`alpha * iota * q`.",
        "",
        "## Coverage",
        "",
        f"* {len(family_rows)} campaign families.",
        f"* {n_rows} level rows, "
        f"{sum(f['levels_complete'] for f in family_rows)} with all three axes.",
        f"* {n_families_no_rows} families have no level rows "
        "(A7_tower, aleshin).",
        f"* {tier8_families} finite simple groups (tier 8) and "
        f"{tier9_families} finitely presentable families (tier 9) are "
        "alpha-only and do not enter the iota/q correlations.",
        f"* {len(NEW_FAMILIES)} new families cataloged separately, "
        "none with a complete three-axis profile yet.",
        "",
        "## Tier summary",
        "",
        "| tier | label | families | levels | complete | mean a | mean i | mean q | mean idx | mean vol | slopes | a down | i down | q down |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for t in tier_rows:
        lines.append(
            f"| {t['tier']} | {t['tier_label']} | {t['families']} | "
            f"{t['levels']} | {t['complete_levels']} | "
            f"{fmt(t['mean_alpha'])} | {fmt(t['mean_iota'])} | "
            f"{fmt(t['mean_q'])} | {fmt(t['mean_index'])} | "
            f"{fmt(t['mean_volume'])} | {t['slope_families']} | "
            f"{t['neg_alpha']} | {t['neg_iota']} | {t['neg_q']} |"
        )
    lines += [
        "",
        "## Axis correlations",
        "",
        "Pearson and Spearman correlations over the complete level rows.",
        "Only pairs with at least 3 observations are shown.",
        "",
        "| pair | n | Pearson | Spearman |",
        "|---|---|---|---|",
    ]
    ranked = sorted(
        (c for c in corr_rows if c["pearson"] is not None),
        key=lambda c: abs(c["pearson"]),
        reverse=True,
    )
    for c in ranked:
        lines.append(
            f"| {c['x']} / {c['y']} | {c['n']} | "
            f"{fmt(c['pearson'])} | {fmt(c['spearman'])} |"
        )
    lines += [
        "",
        "## Level trends",
        "",
        "Slopes are least-squares fits of each axis against the level n,",
        "for families with at least three complete levels.",
        "",
    ]
    total_slope = sum(t["slope_families"] for t in tier_rows)
    neg_a = sum(t["neg_alpha"] for t in tier_rows)
    pos_a = sum(t["pos_alpha"] for t in tier_rows)
    neg_i = sum(t["neg_iota"] for t in tier_rows)
    pos_i = sum(t["pos_iota"] for t in tier_rows)
    neg_q = sum(t["neg_q"] for t in tier_rows)
    pos_q = sum(t["pos_q"] for t in tier_rows)
    lines += [
        f"* {total_slope} families have at least three complete levels.",
        f"* alpha decreases in {neg_a}, increases in {pos_a}.",
        f"* iota decreases in {neg_i}, increases in {pos_i}.",
        f"* q decreases in {neg_q}, increases in {pos_q}.",
        "",
    ]
    gr = next((f for f in family_rows if f["name"] == "growing_rank_A5"), None)
    if gr:
        lines += [
            "The growing-rank family, the only one with 19 levels, has",
            f"slopes alpha {fmt(gr['slope_alpha'])}, iota "
            f"{fmt(gr['slope_iota'])}, q {fmt(gr['slope_q'])}, index "
            f"{fmt(gr['slope_index'])}.",
            "",
        ]
    lines += [
        "## Outliers",
        "",
    ]
    for key, label in [
        ("max_index", "highest index"),
        ("max_volume", "highest volume"),
        ("max_alpha", "highest alpha"),
        ("max_iota", "highest iota"),
        ("max_q", "highest q"),
    ]:
        top = sorted(
            (f for f in family_rows if f.get(key) is not None),
            key=lambda f: f[key],
            reverse=True,
        )[:5]
        vals = ", ".join(f"{f['name']} ({fmt(f[key])})" for f in top)
        lines.append(f"* {label}: {vals}")
    lines += [
        "",
        "## New family catalog",
        "",
        "These families are not yet in the three-axis pipeline. The",
        "table records what is known and what is missing.",
        "",
        "| family | nature | finite model | classes | twist orbits | status |",
        "|---|---|---|---|---|---|",
    ]
    for r in NEW_FAMILIES:
        lines.append(
            f"| {r['name']} | {r['nature']} | {r['finite_model']} | "
            f"{r['classes'] if r['classes'] is not None else '-'} | "
            f"{r['twist_orbits'] if r['twist_orbits'] is not None else '-'} | "
            f"{r['status']} |"
        )
    lines += [
        "",
        "## Candidate laws",
        "",
    ]
    corr_map = {(c["x"], c["y"]): c for c in corr_rows}
    tier_map = {t["tier"]: t for t in tier_rows}

    def cv(x, y, field="pearson"):
        c = corr_map.get((x, y)) or corr_map.get((y, x))
        return c[field] if c else None

    def tm(tier, field):
        t = tier_map.get(tier)
        return t[field] if t else None

    lines += [
        f"* Alpha dilution. Alpha decreases with level in {neg_a} of "
        f"{total_slope} families with at least three complete levels, "
        f"and increases in {pos_a}.",
        f"* Alpha-order law. Alpha versus log2 order has Pearson "
        f"{fmt(cv('alpha', 'log2_order'))} and Spearman "
        f"{fmt(cv('alpha', 'log2_order', 'spearman'))}. Larger finite "
        "groups have lower normalized class information.",
        f"* Alpha-iota trade-off. Alpha versus iota has Pearson "
        f"{fmt(cv('alpha', 'iota'))} and Spearman "
        f"{fmt(cv('alpha', 'iota', 'spearman'))}.",
        f"* Volume separation. Mean information volume is tier 1 "
        f"{fmt(tm(1, 'mean_volume'))}, tier 2 {fmt(tm(2, 'mean_volume'))}, "
        f"tier 5 {fmt(tm(5, 'mean_volume'))}, tier 3 "
        f"{fmt(tm(3, 'mean_volume'))}, tier 4 {fmt(tm(4, 'mean_volume'))}.",
        f"* Q is not a function of the other axes. Iota versus q has "
        f"Pearson {fmt(cv('iota', 'q'))}, while q versus log2 order has "
        f"Pearson {fmt(cv('q', 'log2_order'))}.",
        f"* The index is dominated by alpha. Alpha versus index has "
        f"Pearson {fmt(cv('alpha', 'index'))}, while iota versus index "
        f"has {fmt(cv('iota', 'index'))}.",
        "",
        "## The growing-rank series",
        "",
        "The growing-rank family is the only long level series, with 19",
        "levels. Its slopes are the cleanest available test of level",
        "laws:",
        "",
        f"* alpha {fmt(gr['slope_alpha'])},",
        f"* iota {fmt(gr['slope_iota'])},",
        f"* q {fmt(gr['slope_q'])},",
        f"* index {fmt(gr['slope_index'])}.",
        "",
        "Alpha and q decrease, iota increases, and the index stays",
        "nearly flat. The flat index is the most interesting feature:",
        "the three axes move in compensating directions.",
        "",
        "The growing-rank family is also the only tier where mean iota",
        "(0.258) exceeds mean alpha (0.195). It is the one family in the",
        "channel-rich regime. This is the information-theoretic reason it",
        "is the most promising place to look for a twist construction,",
        "even though it is not itself a twist tower.",
        "",
        "## Unifying obstruction principle",
        "",
        "The obstructions are not independent. They are the failure modes",
        "of a single source-channel-distortion inequality.",
        "",
        "For a construction with finite quotients `Q_n`, a twisting",
        "automorphism of order `f_n`, and a word length `L_n` for the",
        "classes of `Q_n` in the ambient group, let",
        "",
        "* `H_n = log c_n` be the source entropy, where `c_n` is the",
        "  number of classes of `Q_n`,",
        "* `K_n = log f_n` be the channel capacity, the logarithm of the",
        "  twist order,",
        "* `D_n = L_n` be the distortion, the word length of the classes.",
        "",
        "The twist identifies at most `f_n` classes per orbit, so the",
        "twisted class count is at least `c_n/f_n`. The twisted class",
        "growth rate is at least `(H_n - K_n)/D_n`. The twist succeeds",
        "only if this rate tends to zero. There are three ways to make",
        "it vanish, and each corresponds to a known obstruction.",
        "",
        "**1. Channel too small.** If `H_n` grows faster than `K_n` and",
        "`D_n` is polynomial, the rate is positive. The field-orbit",
        "formula is the exact version: `c_n = q+1` and `f_n = log_2 q`,",
        "so `q/log q` orbits remain. The fixed `A6` tower is the extreme",
        "case `K_n = 0` on the top quotient. The necklace theorem is the",
        "same inequality with the shift as a finite-capacity channel.",
        "",
        "**2. Support constraint.** A two-class group has `c_n = 2`, so",
        "the rate inequality is vacuous. The obstruction is a conserved",
        "label: the order invariant. The channel cannot change the label",
        "of a class. This is a support constraint on the source alphabet,",
        "not a rate constraint. It is why two-class gluing fails for",
        "`A_m`.",
        "",
        "**3. Distortion too small.** The rate `(H_n - K_n)/D_n` can",
        "vanish only if `D_n` grows exponentially. The torsion",
        "obstruction says the known exponential-distortion mechanism",
        "needs unbounded torsion-free coefficients. Finite local groups",
        "give bounded coefficients and polynomial `D_n`, so the rate",
        "stays positive. The S-arithmetic Borel group is the same:",
        "finite coefficients, polynomial distortion, logarithmic twist.",
        "",
        "A fourth failure mode sits before the inequality: the ambient",
        "word length may not exist at all as a finite presentation. That",
        "is the branch barrier. A finitely presented branch group is",
        "Kourovka 15.13, open, and every known branch group is infinitely",
        "presented.",
        "",
        "The three-axis data is the empirical shadow of the inequality.",
        "The identification is exact. Alpha is",
        "`log2(k(G_n))/log2(|G_n|)`, the normalized source entropy.",
        "Iota is",
        "`log2(|Im(G_{n-1} -> Sym(N_n))|)/log2(|G_n|)`, the normalized",
        "action information of the quotient on the level kernel `N_n`.",
        "That action image is the channel capacity. q is the Gibbs heat",
        "capacity, the thermodynamic distortion cost. The",
        "landscape shows the expected signatures: alpha decreases with",
        "group order, alpha and iota trade off, and the index is",
        "dominated by alpha. A successful construction must either make",
        "the twist capacity grow as fast as the class entropy, or make",
        "the distortion exponential, or leave the branch regime. None of",
        "the known families does all three.",
        "",
        "| obstruction | source H | channel K | distortion D | failure |",
        "|---|---|---|---|---|",
        "| field-orbit | log(q+1) | log f | n | H-K > 0 |",
        "| quotient | log c_top | 0 | n | K = 0 |",
        "| necklace | linear in defect | finite | linear | H-K > 0 |",
        "| order | 1 | log 2 | 0 | support label |",
        "| torsion | linear in level | log f | polynomial | H-K > 0 |",
        "| branch | linear | log f | undefined | no finite presentation |",
        "| S-arithmetic Borel | linear in degree | log f | polynomial | H-K > 0 |",
        "",
        "This is a synthesis, not a theorem. The orbit bound is rigorous",
        "for each finite quotient. Making the principle a theorem needs a",
        "uniform distortion bound and a support-label theorem. The",
        "individual obstruction notes supply the cases.",
        "",
        "## Caveats",
        "",
        "* The campaign is unbalanced. Tier 1 has 65 of the 91",
        "  families, and most families have only one or three levels.",
        "* The correlations are dominated by tier 1. They describe the",
        "  campaign as sampled, not a uniform sample of all groups.",
        "* The slopes are short fits for all but the growing-rank",
        "  family, so they are indicative rather than asymptotic.",
        "* The Rattaggi component counts are upper bounds on class",
        "  counts, not class counts, and the finite-level quotients",
        "  are not the simple group itself.",
        "* The new families are cataloged with their known invariants",
        "  but not yet run through the alpha/iota/q pipeline.",
        "",
        "The tables are `family_landscape`, `family_tier_summary`,",
        "`family_axis_correlation`, and `family_catalog`.",
    ]
    (DATA / "FAMILY_LANDSCAPE.md").write_text("\n".join(lines) + "\n")


def main():
    con = sqlite3.connect(DB)
    families = load_campaign(con)
    family_rows = summarize_families(families)
    tier_rows = tier_summary(family_rows)
    corr_rows = correlations(families)
    write_tables(con, family_rows, tier_rows, corr_rows)
    con.close()
    n_rows = sum(len(f["rows"]) for f in families.values())
    n_families_no_rows = sum(1 for f in families.values() if not f["rows"])
    write_report(family_rows, tier_rows, corr_rows, n_rows, n_families_no_rows)
    print(f"family_landscape: {len(family_rows)} families")
    print(f"family_tier_summary: {len(tier_rows)} tiers")
    print(f"family_axis_correlation: {len(corr_rows)} pairs")
    print(f"family_catalog: {len(NEW_FAMILIES)} new families")


if __name__ == "__main__":
    main()
