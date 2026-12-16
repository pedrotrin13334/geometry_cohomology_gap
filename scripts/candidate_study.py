#!/usr/bin/env python3
"""Cross-study analysis: connect v2 profiles to prior class-rich/class-poor/
subexponential/type-poor studies and produce candidate-aiming tables.

Outputs:
  output/cross_study_profiles_metrics.{csv,json}
  output/cross_study_correlations.{csv,json}
  output/class_regime_profile_stats.{csv,json}
  output/prior_candidates_profiles.{csv,json}
  output/candidate_aim_ranking.{csv,json}
  output/candidate_direction_proposal.json
  data/cross_study_summary.json
"""
import csv
import json
import math
import os
import re
import sqlite3
from collections import defaultdict
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
SCRIPT_VERSION = "candidate-study-v1.0"

PRIOR_CANDIDATES = {
    "a2t_ef03468c01": "prior strongest type-poor case (h_type 0.224 per note); rejected at stage 4: exact classes class-rich (metabelian level groups)",
    "a3_cf9be944d3": "sieve survivor decoded as 3-state duplicate of 2-state binary lamplighter C2 wr Z; exponential conjugacy growth (class-rich)",
    "a2t_79bbe62a34": "counterexample shortlist, h_type 0.260, class_rate 1.147 trend +0.034",
    "a3_cafed8347d": "counterexample shortlist, h_type 0.275, class_rate 0.807",
    "a4b_3d21cab95a": "counterexample shortlist, h_type 0.275, class_rate 0.640",
    "a2t_78170470ab": "counterexample shortlist, h_type 0.311, class_rate 1.748",
    "a3t_f8b0e37818": "counterexample shortlist, h_type 0.311, class_rate 1.151, decaying trend -0.381",
    "a3t_cc348c382f": "strongest combination in prior shortlist: type-poor h_type 0.339, low class_rate 0.733, decaying trend -0.416",
    "a3_51cf03e065": "counterexample shortlist, h_type 0.354, class_rate 1.022",
    "a3t_4065336a61": "counterexample shortlist, h_type 0.354, class_rate 0.996, decaying trend -0.323",
}
CLASS_POOR_TOWERS = {
    "tw_3_2": "class-poor level tower winner (base S3); ball census margin +0.182 (type-rich) in prior note",
    "tw_4_4": "class-poor level tower winner (base A4); ball census margin +0.280 (type-rich) in prior note",
    "tw_5_2": "class-poor level tower winner (base D5); ball census margin +0.173 (type-rich) in prior note",
    "tw_6_2": "class-poor level tower winner (order 6); ball census margin +0.358 (type-rich) in prior note",
}


def log_val(x):
    try:
        return math.log(x) if x is not None and x > 0 else None
    except Exception:
        return None


def pearson(xs, ys):
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    if len(pairs) < 3:
        return None, len(pairs)
    xs = [p[0] for p in pairs]; ys = [p[1] for p in pairs]
    mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in pairs)
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if dx == 0 or dy == 0:
        return None, len(pairs)
    return num / (dx * dy), len(pairs)


def ranks(vs):
    order = sorted(range(len(vs)), key=lambda i: vs[i])
    r = [0.0] * len(vs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and vs[order[j + 1]] == vs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def spearman(xs, ys):
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    if len(pairs) < 3:
        return None, len(pairs)
    xs = [p[0] for p in pairs]; ys = [p[1] for p in pairs]
    r, n = pearson(ranks(xs), ranks(ys))
    return r, n


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    pres = {r["id"]: dict(r) for r in con.execute("SELECT * FROM presentation")}
    growth = {r["presentation_id"]: dict(r) for r in con.execute("SELECT * FROM growth")}
    # aggregate sweep_fiber by presentation base name, choose max (level, R)
    sweep_by_name = defaultdict(list)
    for r in con.execute("SELECT * FROM sweep_fiber"):
        nm = r["name"]
        base = re.sub(r"_L\d+_R\d+$", "", nm)
        sweep_by_name[base].append(dict(r))
    sweep_best = {}
    for base, rows in sweep_by_name.items():
        best = max(rows, key=lambda r: ((r["level"] or 0), (r["R"] or 0)))
        sweep_best[base] = best
    con.close()

    with open(os.path.join(DATA, "profiles_v2_full.json")) as fh:
        v2 = json.load(fh)["records"]
    with open(os.path.join(DATA, "seed_registry.json")) as fh:
        seeds = json.load(fh)["records"]

    rows = []
    for r in v2:
        if r["datum_kind"] != "finite_state_automaton":
            continue
        pid = r["group_id"]
        p = pres.get(pid, {})
        g = growth.get(pid, {})
        sf = sweep_best.get(r["name"])
        finite = g.get("finite")
        may = g.get("may_be_subexponential")
        if finite == 1:
            regime = "finite"
        elif may == 1:
            regime = "class_poor_candidate"
        elif g.get("heuristic_label") == "exponential":
            regime = "class_rich"
        else:
            regime = "insufficient"
        h_type = None
        margin = None
        beta = None
        gamma_max = None
        if sf:
            R = sf.get("R") or 0
            beta = sf.get("beta")
            gamma_max = sf.get("gamma_max")
            margin = beta - gamma_max if (beta is not None and gamma_max is not None) else sf.get("margin")
            types = sf.get("types")
            h_type = math.log(types) / R if (types and R) else None
        rows.append({
            "cohort": "atlas_automaton",
            "group_id": pid, "name": r["name"], "family": p.get("family"),
            "structural_label": r["structural_label"],
            "k1_v2": r["k1_v2"], "k1_norm_v2": r["k1_norm_v2"],
            "k2_v2_theta0": r["k2_v2_theta0"], "k2_v2_theta05": r["k2_v2_theta05"],
            "k2_v2_theta1": r["k2_v2_theta1"], "k3_level": r["k3_level"],
            "level_n": r["level_n"],
            "class_regime": regime,
            "finite": finite, "metabelian": g.get("metabelian"),
            "heuristic_label": g.get("heuristic_label"),
            "excluded_reason": g.get("excluded_reason"),
            "may_be_subexponential": may,
            "order_rate": g.get("order_rate"), "class_rate": g.get("class_rate"),
            "class_rate_prev": g.get("class_rate_prev"),
            "abelian_rate": g.get("abelian_rate"), "alpha": g.get("alpha"),
            "alpha_g": g.get("alpha_g"), "alpha_trend": g.get("alpha_trend"),
            "orbit_ratio": g.get("orbit_ratio"),
            "sweep_level": sf.get("level") if sf else None,
            "sweep_R": sf.get("R") if sf else None,
            "sweep_ball": sf.get("ball") if sf else None,
            "sweep_types": sf.get("types") if sf else None,
            "sweep_max_fiber": sf.get("max_fiber") if sf else None,
            "sweep_mean_fiber": sf.get("mean_fiber") if sf else None,
            "beta": beta, "gamma_max": gamma_max, "margin": margin, "h_type": h_type,
            "last_ratio": sf.get("last_ratio") if sf else None,
            "capped": sf.get("capped") if sf else None,
            "faithful": sf.get("faithful") if sf else None,
            "type_poor_h_type_flag": (h_type is not None and h_type <= 0.35),
            "margin_nonpositive_flag": (margin is not None and margin <= 0.0),
            "margin_alert_flag": (margin is not None and margin <= 0.05),
            "combined_candidate_alert": bool(
                finite == 0 and g.get("heuristic_label") == "exponential"
                and h_type is not None and h_type <= 0.35
                and margin is not None and margin <= 0.05),
            "prior_candidate_note": PRIOR_CANDIDATES.get(r["name"], ""),
        })
    # ingested seeds
    for s in seeds:
        bc = s.get("ball_census") or {}
        margin = bc.get("margin")
        h_type = bc.get("h_type")
        rows.append({
            "cohort": "ingested_seed",
            "group_id": None, "name": s["name"], "family": s.get("family"),
            "structural_label": s.get("structural_label"),
            "k1_v2": s.get("k1_v2"), "k1_norm_v2": s.get("k1_norm_v2"),
            "k2_v2_theta0": s.get("k2_v2_theta0"), "k2_v2_theta05": s.get("k2_v2_theta05"),
            "k2_v2_theta1": s.get("k2_v2_theta1"), "k3_level": s.get("k3_level"),
            "level_n": s.get("level_n"),
            "class_regime": s.get("class_regime"),
            "finite": 1 if s.get("finite") else 0 if s.get("finite") is not None else None,
            "metabelian": s.get("metabelian"),
            "heuristic_label": s.get("heuristic_label"),
            "excluded_reason": s.get("excluded_reason"),
            "may_be_subexponential": s.get("may_be_subexponential"),
            "order_rate": s.get("order_rate"), "class_rate": s.get("class_rate"),
            "class_rate_prev": s.get("class_rate_prev"),
            "abelian_rate": s.get("abelian_rate"), "alpha": s.get("alpha"),
            "alpha_g": s.get("alpha_g"), "alpha_trend": s.get("alpha_trend"),
            "orbit_ratio": s.get("orbit_ratio"),
            "sweep_level": bc.get("ball_level"), "sweep_R": bc.get("ball_R"),
            "sweep_ball": bc.get("ball"), "sweep_types": bc.get("types"),
            "sweep_max_fiber": bc.get("max_fiber"), "sweep_mean_fiber": bc.get("mean_fiber"),
            "beta": bc.get("beta"), "gamma_max": bc.get("gamma_max"), "margin": margin,
            "h_type": h_type, "last_ratio": bc.get("ball_last_ratio"),
            "capped": bc.get("ball_capped"), "faithful": None,
            "type_poor_h_type_flag": (h_type is not None and h_type <= 0.35),
            "margin_nonpositive_flag": (margin is not None and margin <= 0.0),
            "margin_alert_flag": (margin is not None and margin <= 0.05),
            "combined_candidate_alert": bool(
                s.get("finite") is False and s.get("heuristic_label") == "exponential"
                and h_type is not None and h_type <= 0.35
                and margin is not None and margin <= 0.05),
            "prior_candidate_note": "",
        })

    cols = [
        "cohort", "group_id", "name", "family", "structural_label",
        "k1_v2", "k1_norm_v2", "k2_v2_theta0", "k2_v2_theta05", "k2_v2_theta1",
        "k3_level", "level_n", "class_regime", "finite", "metabelian",
        "heuristic_label", "excluded_reason", "may_be_subexponential",
        "order_rate", "class_rate", "class_rate_prev", "abelian_rate",
        "alpha", "alpha_g", "alpha_trend", "orbit_ratio",
        "sweep_level", "sweep_R", "sweep_ball", "sweep_types", "sweep_max_fiber",
        "sweep_mean_fiber", "beta", "gamma_max", "margin", "h_type",
        "last_ratio", "capped", "faithful",
        "type_poor_h_type_flag", "margin_nonpositive_flag", "margin_alert_flag",
        "combined_candidate_alert", "prior_candidate_note",
    ]
    with open(os.path.join(OUT, "cross_study_profiles_metrics.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    with open(os.path.join(OUT, "cross_study_profiles_metrics.json"), "w") as fh:
        json.dump({"schema": cols, "records": rows}, fh, indent=1)

    # correlations profile coords vs prior metrics (atlas automata with profile)
    prof_cols = ["k1_v2", "k1_norm_v2", "k2_v2_theta0", "k2_v2_theta05", "k2_v2_theta1"]
    metric_cols = ["class_rate", "class_rate_prev", "alpha", "alpha_g", "alpha_trend",
                   "order_rate", "orbit_ratio", "beta", "gamma_max", "margin", "h_type",
                   "sweep_ball", "sweep_types"]
    atlas_rows = [r for r in rows if r["cohort"] == "atlas_automaton"]
    corr_rows = []
    for pc in prof_cols:
        for mc in metric_cols:
            xs = [float(r[pc]) if r[pc] is not None else None for r in atlas_rows]
            ys = [float(r[mc]) if r[mc] is not None else None for r in atlas_rows]
            pr, n = pearson(xs, ys)
            sr, _ = spearman(xs, ys)
            if n >= 5:
                corr_rows.append({"profile_coord": pc, "prior_metric": mc,
                                  "n": n, "pearson": pr, "spearman": sr})
    ccols = ["profile_coord", "prior_metric", "n", "pearson", "spearman"]
    with open(os.path.join(OUT, "cross_study_correlations.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=ccols); w.writeheader(); w.writerows(corr_rows)
    with open(os.path.join(OUT, "cross_study_correlations.json"), "w") as fh:
        json.dump({"schema": ccols, "records": corr_rows}, fh, indent=1)

    # class regime / structural label profile stats
    stats_groups = defaultdict(list)
    for r in rows:
        if r["k1_v2"] is not None and r["k2_v2_theta05"] is not None:
            stats_groups[(r["cohort"], r["class_regime"], r["structural_label"])].append(r)
    stat_rows = []
    for (coh, reg, lab), rs in sorted(stats_groups.items(), key=lambda x: str(x[0])):
        k1s = sorted(float(r["k1_v2"]) for r in rs)
        k2s = sorted(float(r["k2_v2_theta05"]) for r in rs)
        def med(v):
            return v[len(v) // 2] if v else None
        stat_rows.append({"cohort": coh, "class_regime": reg, "structural_label": lab,
                          "count": len(rs),
                          "mean_k1": sum(k1s) / len(k1s), "median_k1": med(k1s),
                          "mean_k2": sum(k2s) / len(k2s), "median_k2": med(k2s),
                          "min_k2": min(k2s), "max_k2": max(k2s)})
    with open(os.path.join(OUT, "class_regime_profile_stats.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(stat_rows[0].keys()) if stat_rows else [])
        w.writeheader(); w.writerows(stat_rows)
    with open(os.path.join(OUT, "class_regime_profile_stats.json"), "w") as fh:
        json.dump({"records": stat_rows}, fh, indent=1)

    # prior shortlist table (candidates + class-poor towers)
    by_name = {r["name"]: r for r in rows}
    pc_rows = []
    for nm, note in list(PRIOR_CANDIDATES.items()) + list(CLASS_POOR_TOWERS.items()):
        r = by_name.get(nm)
        if r is None:
            # non-automaton tower presentation (no v2 profile)
            pid = next((pid for pid, p in pres.items() if p["name"] == nm), None)
            g = growth.get(pid, {}) if pid else {}
            pc_rows.append({
                "name": nm, "cohort": "atlas_presentation_only",
                "structural_label": None, "k1_v2": None, "k2_v2_theta05": None,
                "profile_status": "not in 2-axis cloud (presentation-only non-automaton)" if pid else "not found",
                "class_regime": "class_poor_tower_candidate" if nm in CLASS_POOR_TOWERS else "insufficient",
                "order_rate": g.get("order_rate"), "class_rate": g.get("class_rate"),
                "alpha": g.get("alpha"), "alpha_g": g.get("alpha_g"),
                "alpha_trend": g.get("alpha_trend"), "heuristic_label": g.get("heuristic_label"),
                "excluded_reason": g.get("excluded_reason"),
                "margin": None, "h_type": None, "prior_note": note,
            })
        else:
            pc_rows.append({
                "name": nm, "cohort": r["cohort"],
                "structural_label": r["structural_label"],
                "k1_v2": r["k1_v2"], "k2_v2_theta05": r["k2_v2_theta05"],
                "profile_status": "present in v2 cloud",
                "class_regime": r["class_regime"],
                "order_rate": r["order_rate"], "class_rate": r["class_rate"],
                "alpha": r["alpha"], "alpha_g": r["alpha_g"],
                "alpha_trend": r["alpha_trend"], "heuristic_label": r["heuristic_label"],
                "excluded_reason": r["excluded_reason"],
                "margin": r["margin"], "h_type": r["h_type"],
                "prior_note": note,
            })
    pcols = ["name", "cohort", "structural_label", "k1_v2", "k2_v2_theta05",
             "profile_status", "class_regime", "order_rate", "class_rate", "alpha",
             "alpha_g", "alpha_trend", "heuristic_label", "excluded_reason",
             "margin", "h_type", "prior_note"]
    with open(os.path.join(OUT, "prior_candidates_profiles.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=pcols, extrasaction="ignore"); w.writeheader(); w.writerows(pc_rows)
    with open(os.path.join(OUT, "prior_candidates_profiles.json"), "w") as fh:
        json.dump({"schema": pcols, "records": pc_rows}, fh, indent=1)

    # candidate-aim ranking: nonfinite, with sweep ball, sorted by h_type then class_rate
    cand = [r for r in atlas_rows if r["finite"] == 0 and r["h_type"] is not None
            and r["heuristic_label"] == "exponential"]
    cand.sort(key=lambda r: (r["h_type"], (r["class_rate"] if r["class_rate"] is not None else 9),
                             (r["margin"] if r["margin"] is not None else 9)))
    rank_cols = ["rank", "name", "family", "structural_label", "k1_v2", "k2_v2_theta05",
                 "class_rate", "alpha_g", "alpha_trend", "h_type", "margin", "beta",
                 "gamma_max", "type_poor_h_type_flag", "margin_alert_flag",
                 "combined_candidate_alert", "prior_candidate_note"]
    rank_rows = []
    for i, r in enumerate(cand, 1):
        d = dict(r); d["rank"] = i
        rank_rows.append(d)
    with open(os.path.join(OUT, "candidate_aim_ranking.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=rank_cols, extrasaction="ignore"); w.writeheader(); w.writerows(rank_rows)
    with open(os.path.join(OUT, "candidate_aim_ranking.json"), "w") as fh:
        json.dump({"schema": rank_cols, "records": rank_rows}, fh, indent=1)

    # profile-space direction proposal: low-margin (type-poor) vs high-margin centroids
    with_ball = [r for r in atlas_rows if r["margin"] is not None and r["k1_v2"] is not None]
    proposal = {"note": "supplementary profile-space direction from high-margin to low-margin ball regimes; profile alone does not encode class-poorness"}
    if len(with_ball) >= 6:
        with_ball.sort(key=lambda r: r["margin"])
        n = len(with_ball)
        low = with_ball[:max(1, n // 4)]
        high = with_ball[-max(1, n // 4):]
        def cent(g):
            return (sum(float(r["k1_v2"]) for r in g) / len(g),
                    sum(float(r["k2_v2_theta05"]) for r in g) / len(g))
        c_low = cent(low); c_high = cent(high)
        direction = (c_low[0] - c_high[0], c_low[1] - c_high[1])
        target = (c_low[0] + direction[0], c_low[1] + direction[1])
        proposal.update({
            "n_with_ball": len(with_ball),
            "high_margin_group": {"n": len(high), "centroid_k1": c_high[0],
                                  "centroid_k2": c_high[1],
                                  "mean_margin": sum(r["margin"] for r in high) / len(high)},
            "low_margin_group": {"n": len(low), "centroid_k1": c_low[0],
                                 "centroid_k2": c_low[1],
                                 "mean_margin": sum(r["margin"] for r in low) / len(low)},
            "direction_dk1": direction[0], "direction_dk2": direction[1],
            "target_p3_k1": target[0], "target_p3_k2": target[1],
            "interpretation": "type-poor/low-margin ball regimes sit at larger profile displacement; target is a candidate-aiming suggestion to test with seed ingestion, not an extrapolated group.",
        })
    with open(os.path.join(OUT, "candidate_direction_proposal.json"), "w") as fh:
        json.dump(proposal, fh, indent=1)

    # summary
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "script_version": SCRIPT_VERSION,
        "atlas_automaton_rows": len(atlas_rows),
        "ingested_seed_rows": sum(1 for r in rows if r["cohort"] == "ingested_seed"),
        "class_regime_counts_atlas": {k: sum(1 for r in atlas_rows if r["class_regime"] == k)
                                      for k in sorted(set(r["class_regime"] for r in atlas_rows))},
        "class_regime_counts_seeds": {k: sum(1 for r in rows if r["cohort"] == "ingested_seed" and r["class_regime"] == k)
                                      for k in sorted(set(r["class_regime"] for r in rows if r["cohort"] == "ingested_seed"))},
        "with_sweep_fiber_atlas": sum(1 for r in atlas_rows if r["h_type"] is not None),
        "type_poor_h_type_le_0_35_atlas": sum(1 for r in atlas_rows if r["type_poor_h_type_flag"]),
        "combined_candidate_alerts_atlas": [r["name"] for r in atlas_rows if r["combined_candidate_alert"]],
        "may_be_subexponential_atlas": [r["name"] for r in atlas_rows if r["may_be_subexponential"] == 1],
        "class_poor_tower_presentations": list(CLASS_POOR_TOWERS),
        "top_candidate_aim": [{"name": r["name"], "h_type": r["h_type"], "margin": r["margin"],
                               "class_rate": r["class_rate"], "k1_v2": r["k1_v2"],
                               "k2_v2_theta05": r["k2_v2_theta05"]} for r in rank_rows[:10]],
        "key_correlations": sorted(
            [c for c in corr_rows if c["profile_coord"] in ("k1_v2", "k2_v2_theta05")
             and c["prior_metric"] in ("class_rate", "alpha_g", "alpha_trend", "margin", "h_type")],
            key=lambda c: -abs(c["spearman"] if c["spearman"] is not None else 0))[:12],
        "prior_shortlist_profiles": pc_rows,
        "candidate_direction_proposal": proposal,
        "seed_registry_regimes": {s["name"]: s.get("class_regime") for s in seeds},
        "seed_registry_ball": {s["name"]: {k: (s.get("ball_census") or {}).get(k)
                                           for k in ("ball", "types", "margin", "h_type")}
                               for s in seeds if s.get("ball_census")},
    }
    with open(os.path.join(DATA, "cross_study_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    print("candidate_study: rows atlas=%d seeds=%d; sweep joined=%d; type_poor<=0.35=%d; candidate_alerts=%d; class_poor_candidates=%d" % (
        len(atlas_rows), summary["ingested_seed_rows"], summary["with_sweep_fiber_atlas"],
        summary["type_poor_h_type_le_0_35_atlas"], len(summary["combined_candidate_alerts_atlas"]),
        len(summary["may_be_subexponential_atlas"])))


if __name__ == "__main__":
    main()
