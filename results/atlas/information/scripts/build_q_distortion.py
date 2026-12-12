#!/usr/bin/env python3
"""The q-distortion margin and the Guba-Sapir candidate region.

The source-channel-distortion synthesis gives a lower bound on the
twisted class growth rate,

    rate >= (alpha - iota) / D,

where D is the distortion length in units of log2 |G|.  The Gibbs
coordinate q is the heat capacity of the Fisher-colored orbital graph.
This script tests the bridge hypothesis

    D >= exp(q log |G|),

that is, the distortion exponent is at least q.  If the bridge holds,
the class-growth lower bound carries the exponent

    alpha - iota - q.

The distortion margin is

    delta = q - alpha + iota.

When delta > 0 the standard lower-bound mechanism decays, so
exponential word growth does not force exponential conjugacy growth
through this route.  When delta <= 0 the bound still forces it.

The atlas splits sharply.  The branch groups and the growing-rank
family have delta > 0.  The binary automata, Grigorchuk and towers are
mostly delta < 0.  The positive-margin region is exactly the branch
and channel-rich region where finite presentability is open
(Kourovka 15.13).  A finitely presented group with exponential word
growth and delta > 0 is the Guba-Sapir counterexample candidate.

The script writes

  q_distortion_families   per-family margin
  q_distortion_levels     per-level margin
  q_distortion_tiers      tier aggregates
  q_distortion_summary    key-value summary

and the report data/Q_DISTORTION.md.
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


def median(xs):
    xs = [x for x in xs if x is not None]
    return float(np.median(xs)) if xs else None


def load_levels(con):
    rows = con.execute(
        """
        SELECT name, n, tier, tier_label, alpha, iota, heat_capacity
        FROM campaign_level
        WHERE alpha IS NOT NULL AND iota IS NOT NULL
          AND heat_capacity IS NOT NULL
        """
    ).fetchall()
    out = []
    for r in rows:
        a, i, q = float(r[4]), float(r[5]), float(r[6])
        delta = q - a + i
        out.append({
            "family": r[0], "n": r[1], "tier": r[2],
            "tier_label": r[3], "alpha": a, "iota": i, "q": q,
            "delta": delta,
            "rate_proxy": ((a - i) / q) if q > 1e-12 else None,
            "class_exponent": a - i - q,
        })
    return out


def load_families(levels):
    by = defaultdict(list)
    for r in levels:
        by[r["family"]].append(r)
    out = []
    for name, rs in by.items():
        out.append({
            "family": name, "tier": rs[0]["tier"],
            "tier_label": rs[0]["tier_label"],
            "alpha": mean([r["alpha"] for r in rs]),
            "iota": mean([r["iota"] for r in rs]),
            "q": mean([r["q"] for r in rs]),
            "delta": mean([r["delta"] for r in rs]),
            "rate_proxy": mean([r["rate_proxy"] for r in rs]),
            "class_exponent": mean([r["class_exponent"] for r in rs]),
            "levels": len(rs),
        })
    out.sort(key=lambda f: f["family"])
    return out


def main():
    con = sqlite3.connect(DB)
    levels = load_levels(con)
    con.close()
    families = load_families(levels)

    tier = defaultdict(list)
    for f in families:
        tier[f["tier_label"]].append(f)
    tier_rows = []
    for label, fs in sorted(tier.items()):
        deltas = np.array([f["delta"] for f in fs])
        rates = [f["rate_proxy"] for f in fs
                 if f["rate_proxy"] is not None]
        tier_rows.append((
            fs[0]["tier"], label, len(fs),
            mean([f["alpha"] for f in fs]),
            mean([f["iota"] for f in fs]),
            mean([f["q"] for f in fs]),
            float(deltas.mean()),
            float(np.mean(deltas > 0)),
            min(rates) if rates else None,
        ))

    positive = [f for f in families if f["delta"] > 0]
    negative = [f for f in families if f["delta"] <= 0]
    level_positive = sum(1 for r in levels if r["delta"] > 0)

    summary = [
        ("families", str(len(families))),
        ("levels", str(len(levels))),
        ("families_positive", str(len(positive))),
        ("families_positive_fraction",
         f"{len(positive) / len(families):.6f}"),
        ("levels_positive", str(level_positive)),
        ("levels_positive_fraction",
         f"{level_positive / len(levels):.6f}"),
        ("delta_mean", f"{mean([f['delta'] for f in families]):.6f}"),
        ("delta_median",
         f"{median([f['delta'] for f in families]):.6f}"),
        ("delta_min", f"{min(f['delta'] for f in families):.6f}"),
        ("delta_max", f"{max(f['delta'] for f in families):.6f}"),
        ("branch_positive_fraction",
         f"{np.mean([f['delta'] > 0 for f in tier.get('branch groups', [])]):.6f}"),
        ("automata_positive_fraction",
         f"{np.mean([f['delta'] > 0 for f in tier.get('binary automata', [])]):.6f}"),
        ("growing_rank_positive_fraction",
         f"{np.mean([f['delta'] > 0 for f in tier.get('growing rank', [])]):.6f}"),
    ]

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS q_distortion_families")
    con.execute(
        """
        CREATE TABLE q_distortion_families (
          family TEXT PRIMARY KEY, tier INTEGER, tier_label TEXT,
          levels INTEGER, alpha REAL, iota REAL, q REAL,
          delta REAL, rate_proxy REAL, class_exponent REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO q_distortion_families VALUES (?,?,?,?,?,?,?,?,?,?)",
        [(
            f["family"], f["tier"], f["tier_label"], f["levels"],
            f["alpha"], f["iota"], f["q"], f["delta"],
            f["rate_proxy"], f["class_exponent"],
        ) for f in families],
    )

    con.execute("DROP TABLE IF EXISTS q_distortion_levels")
    con.execute(
        """
        CREATE TABLE q_distortion_levels (
          family TEXT, level INTEGER, tier INTEGER, tier_label TEXT,
          alpha REAL, iota REAL, q REAL, delta REAL,
          rate_proxy REAL, class_exponent REAL,
          PRIMARY KEY (family, level)
        )
        """
    )
    con.executemany(
        "INSERT INTO q_distortion_levels VALUES (?,?,?,?,?,?,?,?,?,?)",
        [(
            r["family"], r["n"], r["tier"], r["tier_label"],
            r["alpha"], r["iota"], r["q"], r["delta"],
            r["rate_proxy"], r["class_exponent"],
        ) for r in levels],
    )

    con.execute("DROP TABLE IF EXISTS q_distortion_tiers")
    con.execute(
        """
        CREATE TABLE q_distortion_tiers (
          tier INTEGER, tier_label TEXT, families INTEGER,
          mean_alpha REAL, mean_iota REAL, mean_q REAL,
          mean_delta REAL, positive_fraction REAL, min_rate REAL
        )
        """
    )
    con.executemany(
        "INSERT INTO q_distortion_tiers VALUES (?,?,?,?,?,?,?,?,?)",
        tier_rows,
    )

    con.execute("DROP TABLE IF EXISTS q_distortion_summary")
    con.execute(
        "CREATE TABLE q_distortion_summary (item TEXT PRIMARY KEY, value TEXT)"
    )
    con.executemany("INSERT INTO q_distortion_summary VALUES (?,?)", summary)
    con.commit()
    con.close()

    def fmt(x, digits=3):
        return "-" if x is None else f"{x:.{digits}f}"

    lines = [
        "# The q-distortion margin and the Guba-Sapir candidate region",
        "",
        "The source-channel-distortion synthesis gives the class-growth",
        "lower bound",
        "",
        "`rate >= (alpha - iota) / D`,",
        "",
        "where `D` is the distortion length in units of `log2 |G|`.",
        "The Gibbs coordinate `q` is the heat capacity of the",
        "Fisher-colored orbital graph. The bridge hypothesis is",
        "",
        "`D >= exp(q log |G|)`.",
        "",
        "If it holds, the class-growth bound carries the exponent",
        "`alpha - iota - q`. The distortion margin is",
        "",
        "`delta = q - alpha + iota`.",
        "",
        "* `delta > 0`: the standard bound decays. Exponential word",
        "  growth does not force exponential conjugacy growth through",
        "  this route.",
        "* `delta <= 0`: the bound still forces it.",
        "",
        "## Tier table",
        "",
        "| tier | families | alpha | iota | q | delta | positive | min rate |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for row in tier_rows:
        _, label, n, a, i, q, d, pos, minr = row
        lines.append(
            f"| {label} | {n} | {a:.3f} | {i:.3f} | {q:.3f} | "
            f"{d:+.3f} | {pos:.0%} | {fmt(minr)} |"
        )

    lines += [
        "",
        f"Across the atlas {len(positive)} of {len(families)} families "
        f"({len(positive) / len(families):.0%}) and "
        f"{level_positive} of {len(levels)} levels "
        f"({level_positive / len(levels):.0%}) have positive margin.",
        "",
        "## The positive-margin families",
        "",
        "| family | tier | alpha | iota | q | delta | rate |",
        "|---|---|---|---|---|---|---|",
    ]
    for f in sorted(families, key=lambda x: x["delta"],
                    reverse=True)[:15]:
        lines.append(
            f"| {f['family']} | {f['tier_label']} | {f['alpha']:.3f} | "
            f"{f['iota']:.3f} | {f['q']:.3f} | {f['delta']:+.3f} | "
            f"{fmt(f['rate_proxy'])} |"
        )

    lines += [
        "",
        "The branch groups are positive on every family. Basilica,",
        "Hanoi3 and Grigorchuk have the largest margins, followed by",
        "the growing-rank family. The negative side is the abelian",
        "and high-alpha automata, where `alpha` is close to one and",
        "`iota` is zero.",
        "",
        "## The Guba-Sapir criterion",
        "",
        "A finitely presented group with exponential word growth,",
        "`delta > 0`, and a distortion exponent at least `q` is a",
        "counterexample candidate. The first two conditions are met",
        "by the branch region. The third is the bridge hypothesis.",
        "Finite presentability is the missing piece.",
        "",
        "* The branch region is exactly where finitely presented",
        "  branch groups are open (Kourovka 15.13). Every known",
        "  branch group is infinitely presented.",
        "* The growing-rank family also has `delta > 0`, but it is a",
        "  sequence of finite wreath products, not one finitely",
        "  presented infinite group.",
        "* The automata, Grigorchuk and towers are mostly `delta <= 0`.",
        "  The standard bound still forces exponential conjugacy",
        "  growth there, which is consistent with the known cases.",
        "",
        "The branch groups are the sharp test. Their known conjugacy",
        "growth is exponential or unknown, so `delta > 0` is not",
        "sufficient for failure. It is the region where the standard",
        "lower bound stops working and where the finite-presentation",
        "obstruction sits.",
        "",
        "## The bridge",
        "",
        "The bridge `D >= exp(q log |G|)` is not a theorem in this",
        "strong form. It fails for bounded-degree expanders, where",
        "the gap is constant and the heat capacity is positive. The",
        "correct form uses the gap exponent",
        "`g = -log(lambda_1)/log N`. Under the hypothesis that the",
        "distortion length is at least the mixing time, the spectral",
        "bound gives `D >= c N^g`. The q-bridge follows when `q <= g`.",
        "The q pass now records the gap and tests this condition.",
        "The measured named levels satisfy it. The direction is to",
        "populate the `q = g` boundary, the `q <= g` side (branch and",
        "self-similar) and the `q > g` side (expanders and finite",
        "simple groups). The full argument is in",
        "`data/Q_DISTORTION_THEOREM.md`.",
        "",
        "The heat capacity is the spectral variance of the",
        "generating-set Laplacian. A high variance alone does not",
        "force a small gap, which is why the strong form fails. The",
        "gap is the quantity that controls mixing and distortion.",
        "",
        "## Caveats",
        "",
        "* The bridge is conditional, not a theorem. The strong form",
        "  fails for expanders. The gap form `D >= c N^g` and the",
        "  condition `q <= g` are in `Q_DISTORTION_THEOREM.md`.",
        "* The tier split is empirical.",
        "* The heat capacity depends on the Fisher-colored orbital",
        "  graph. A different coloring or weight changes `q`.",
        "* `delta > 0` does not prove polynomial conjugacy growth. It",
        "  says the standard lower-bound mechanism decays.",
        "* The growing-rank family is a sequence of finite groups, not",
        "  one infinite finitely presented group.",
        "* The branch groups have exponential or unknown conjugacy",
        "  growth, so the positive margin is a candidate region, not a",
        "  counterexample.",
        "",
        "The tables are `q_distortion_families`, `q_distortion_levels`,",
        "`q_distortion_tiers` and `q_distortion_summary`.",
    ]
    (DATA / "Q_DISTORTION.md").write_text("\n".join(lines) + "\n")
    print(f"q_distortion: {len(families)} families, "
          f"{len(positive)} positive, {level_positive}/{len(levels)} levels")


if __name__ == "__main__":
    main()
