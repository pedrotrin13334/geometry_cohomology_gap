#!/usr/bin/env python3
"""Write docs/cross_study_analysis.md and print the seed/analysis summary."""
import json
import os
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
DOCS = os.path.join(ROOT, "docs")


def load(p, default=None):
    try:
        with open(p) as fh:
            return json.load(fh)
    except Exception:
        return default


def main():
    reg = load(os.path.join(DATA, "seed_registry.json"), {"records": []})["records"]
    sc = load(os.path.join(DATA, "seed_cloud_summary_v2.json"), {})
    cs = load(os.path.join(DATA, "cross_study_summary.json"), {})
    val = load(os.path.join(OUT, "seed_validation_report.json"), {})
    wb = load(os.path.join(DATA, "writeback_seeds_summary.json"), {})
    exps = load(os.path.join(OUT, "extrapolation_directions.json"), {"records": []})["records"]
    ranking = load(os.path.join(OUT, "candidate_aim_ranking.json"), {"records": []})["records"]
    dir_ok = all(e.get("profile_preserved_tol_0.01") and e.get("image_outside_seed_and_pilots")
                 for e in exps)

    L = []
    L.append("# Cross-study analysis: profiles, class-rich/class-poor, type-poor, subexponential work\n")
    L.append(f"Generated: `{datetime.now(timezone.utc).isoformat()}`\n")
    L.append("## 1. Prior atlas bottleneck (read before building this layer)\n")
    L.append("The prior programme aimed at exponential-word-growth groups with subexponential "
             "conjugacy growth, via the class-poor / type-poor sieve (see `no_automaton_survives.md`, "
             "`counterexample_candidates.md`, `ATLAS_SYNTHESIS.md`, `GENERAL_PATH.md`, "
             "`GENERAL_PLAN.md`, `ball_fiber_census.md`, `automata_ball_census.md`):\n")
    L.append("- **Sieve stages:** exponential word growth (ball ratio > 1.5, beta > 0.6), "
             "type-poor ball (small h_type = log(types)/R, small margin beta-gamma_max), "
             "small/decaying level class budget (class_rate, alpha_trend), and exact ball classes.")
    L.append("- **Bottleneck findings:** all fully swept automata classes (3,2), (2,3), (2,4), "
             "(3,3), (4,2) have no class-poor fingerprint (minimum alpha 0.242-0.525, minimum "
             "class rate 0.223-0.545). The one sieve survivor `a3_cf9be944d3` is a 3-state "
             "duplicate of the 2-state binary lamplighter C2 wr Z: class-rich and exponential "
             "conjugacy growth (plateau artifact of quotient exact-class counting). The type-poor "
             "candidate `a2t_ef03468c01` was rejected at stage 4 (exact classes class-rich). "
             "The class-poor tower winners (`tw_3_2`, `tw_4_4`, `tw_5_2`, `tw_6_2`) are "
             "type-rich at ball level (margins 0.17-0.36). Engineered PSL/alternating simple-"
             "factor towers are both class-rich and type-rich (positive margins).")
    L.append("- **Open gap:** no uniform alpha-gap or type-poor structure theorem; the finite "
             "automaton universe is infinite; the profile tool cannot prove the conjecture, "
             "but can organize candidate search and extrapolation if candidate metrics are "
             "computed explicitly on new seeds.\n")

    L.append("## 2. Seed-ingestion layer\n")
    L.append("`scripts/seed_ingest.py` ingests explicit new automaton seeds (`kind=mealy` with "
             "`transitions`/`outputs`, or `kind=finite_group` with permutation generators as "
             "trivial-section automata), computes from scratch:\n")
    L.append("- v2 profile (`k1_v2`, `k2_v2_theta0/05/1`, `k3_level=0`, `k3=0`, `level_n`);")
    L.append("- GAP level quotients (order, classes, derived2, center, abelian invariants, "
             "simple/solvable flags, normal-maximal or simple-composition chain); bounds "
             "ORDER_BOUND/POINT_BOUND and p-group theorem fallback recorded, never dropped;")
    L.append("- structural label (simple/solvable/finite-other/other) and provenance;")
    L.append("- prior-atlas growth-prefilter metrics (`class_rate`, `class_rate_prev`, "
             "`order_rate`, `abelian_rate`, `alpha`, `alpha_g`, `alpha_trend`, `orbit_ratio`, "
             "`metabelian`, `finite`, `heuristic_label`, `excluded_reason`, "
             "`may_be_subexponential`, `class_regime`);")
    L.append("- optional ball census (`beta`, `gamma_max`, `gamma_mean`, `margin`, `h_type`, "
             "`ball`, `types`, `max_fiber`) for candidate screening;")
    L.append("- unified seed cloud update (atlas cloud + pilots + direction groups + seeds) "
             "with boxes, fibers, residuals; validation report; and additions-only atlas tables.\n")
    L.append("Schema and usage: `docs/seed_format.md`.\n")

    L.append("## 3. Initial ingested seed batch\n")
    L.append("| name | kind | k1_v2 | k2_v2^1/2 | structural | class_regime | class_rate | alpha_g | ball R | h_type | margin |")
    L.append("|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|")
    for r in reg:
        bc = r.get("ball_census") or {}
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            r["name"], r["kind"], r.get("k1_v2"),
            ("%.6f" % r["k2_v2_theta05"]) if r.get("k2_v2_theta05") is not None else "-",
            r.get("structural_label"), r.get("class_regime"),
            ("%.4f" % r["class_rate"]) if r.get("class_rate") is not None else "-",
            ("%.4f" % r["alpha_g"]) if r.get("alpha_g") is not None else "-",
            bc.get("ball_R", "-"),
            ("%.4f" % bc["h_type"]) if bc.get("h_type") is not None else "-",
            ("%.4f" % bc["margin"]) if bc.get("margin") is not None else "-"))
    L.append("")
    L.append("Notable controls: `seed_lamplighter_2state` reproduces the prior lamplighter level "
             "orders/classes exactly (2,8,32,64 / 2,5,11,13 at levels 1-4) as a 2-state minimal "
             "presentation, `class_rich` with ball h_type=0.243, margin=0.159; "
             "`seed_adding_machine_2state` has type-poor-ish ball (h_type=0.201, margin=0.094) "
             "but non-exponential word growth / cyclic class-rich levels (linear-growth "
             "boundary, not exponent 0); the finite seeds populate `simple` (A5,A6,A7), "
             "`solvable` (S3 minimal-reduction, C7) and `finite-other` (A5 x C2^3).")
    L.append("")
    L.append(f"Seed registry: {len(reg)} seeds; unified seed cloud: {sc.get('seed_cloud_rows')} rows, "
             f"{sc.get('seed_cloud_distinct_points')} distinct points, "
             f"{sc.get('seed_cloud_mixed_fibers')} mixed fibers; cohorts: {sc.get('seed_cloud_cohorts')}. "
             f"Direction validation after pipeline: {dir_ok}.\n")

    L.append("## 4. Cross-study join: what the profile tells us about the prior metrics\n")
    L.append(f"- Atlas automaton rows joined: {cs.get('atlas_automaton_rows')}; with sweep_fiber ball "
             f"metrics: {cs.get('with_sweep_fiber_atlas')}; seeds: {cs.get('ingested_seed_rows')}.")
    L.append(f"- Atlas class regimes: {cs.get('class_regime_counts_atlas')}; ingested seeds: "
             f"{cs.get('class_regime_counts_seeds')}.")
    L.append(f"- `may_be_subexponential` atlas automata: {len(cs.get('may_be_subexponential_atlas', []))} "
             "(none; the atlas prefilter has no automaton candidate). "
             f"Type-poor h_type<=0.35: {cs.get('type_poor_h_type_le_0_35_atlas')}; combined candidate "
             f"alerts (nonfinite, exponential level label, h_type<=0.35, margin<=0.05): "
             f"{cs.get('combined_candidate_alerts_atlas')}.")
    L.append("- Prior class-poor towers (tw_3_2 etc.) are presentation-only and have no v2 "
             "profile (excluded from the 2-axis cloud); their profile-space analogue cannot be "
             "read off directly without a finite-state datum.\n")
    L.append("### Key profile-vs-prior correlations (atlas automata)\n")
    L.append("| profile coord | prior metric | n | Pearson | Spearman |")
    L.append("|---|---|---:|---:|---:|")
    for c in cs.get("key_correlations", []):
        L.append("| %s | %s | %d | %s | %s |" % (
            c["profile_coord"], c["prior_metric"], c["n"],
            ("%.3f" % c["pearson"]) if c["pearson"] is not None else "-",
            ("%.3f" % c["spearman"]) if c["spearman"] is not None else "-"))
    L.append("")
    L.append("**Reading:** profile coordinates alone are weak predictors of candidate metrics: "
             "`k2_v2` has near-zero correlation with class_rate/h_type/margin; `k1_v2` correlates "
             "moderately with class_rate (+0.50) and alpha_g (-0.54), and strongly negatively "
             "with alpha_trend (-0.65) but that mixes order/degree effects; none of the profile "
             "coordinates shows a strong direct relation to type-poorness (margin/h_type) or "
             "the class-poor screen. The profile space alone does not separate class-rich from "
             "class-poor/type-poor within the existing data; candidate aiming requires "
             "explicitly computing the level-class and ball metrics on new seeds (now part of "
             "the seed record). This is a useful negative result for the cloud: profile and "
             "class/type-regime are distinct coordinates.\n")

    L.append("## 5. Prior shortlist in profile coordinates\n")
    L.append("| name | profile in v2? (k1,k2) | structural | class_regime | class_rate | h_type | margin | prior note |")
    L.append("|---|---|---|---|---:|---:|---:|---|")
    for r in cs.get("prior_shortlist_profiles", []):
        pr = "(%s, %.6f)" % (r["k1_v2"], r["k2_v2_theta05"]) if r.get("k1_v2") is not None else r.get("profile_status")
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            r["name"], pr, r.get("structural_label") or "-", r.get("class_regime"),
            ("%.3f" % r["class_rate"]) if r.get("class_rate") is not None else "-",
            ("%.3f" % r["h_type"]) if r.get("h_type") is not None else "-",
            ("%.3f" % r["margin"]) if r.get("margin") is not None else "-",
            (r.get("prior_note") or "")[:120]))
    L.append("")
    L.append("Top candidate-aim ranking (non-finite, exponential level label, ball census present; "
             "sorted by h_type then class_rate):\n")
    L.append("| rank | name | k1 | k2 | h_type | margin | class_rate | alpha_trend | alert |")
    L.append("|---:|---|---:|---:|---:|---:|---:|---:|---|")
    for r in ranking[:10]:
        L.append("| %d | %s | %s | %s | %.4f | %.4f | %s | %s | %s |" % (
            r.get("rank", 0), r["name"], r["k1_v2"], ("%.4f" % r["k2_v2_theta05"]),
            r["h_type"], r["margin"], ("%.3f" % r["class_rate"]),
            ("%.3f" % r["alpha_trend"]) if r.get("alpha_trend") is not None else "-",
            r.get("combined_candidate_alert", "")))
    # note top_candidate_aim lacks rank/alert in summary; use output json if needed
    L.append("")
    prop = cs.get("candidate_direction_proposal", {})
    if prop:
        L.append("Supplementary profile-space direction proposal (low-margin vs high-margin "
                 "ball regimes): high-margin centroid (k1=%.4f, k2=%.4f, margin=%.4f), "
                 "low-margin centroid (k1=%.4f, k2=%.4f, margin=%.4f), direction "
                 "(%.4f, %.4f), target p3=(%.4f, %.4f). This is a suggestion for seed "
                 "generation, not an extrapolated group; profile alone does not encode "
                 "class-poorness.\n" % (
                     prop["high_margin_group"]["centroid_k1"], prop["high_margin_group"]["centroid_k2"],
                     prop["high_margin_group"]["mean_margin"],
                     prop["low_margin_group"]["centroid_k1"], prop["low_margin_group"]["centroid_k2"],
                     prop["low_margin_group"]["mean_margin"],
                     prop["direction_dk1"], prop["direction_dk2"],
                     prop["target_p3_k1"], prop["target_p3_k2"]))

    L.append("## 6. How this helps aim for better candidates\n")
    L.append("1. **Separate coordinates:** maintain both the v2 profile point and the prior "
             "level/ball metrics (class_rate, alpha/alpha_g/alpha_trend, beta, margin, h_type) "
             "in every seed record; treat profile-similarity as a search coordinate, not a "
             "candidate verdict.")
    L.append("2. **Use seed registry as the candidate queue:** ingest explicit new automata "
             "with `ball_census` and level horizon; the ingestion computes profiles, GAP level "
             "class data, screening flags (`class_rich`/`class_poor_candidate`/`finite`), and "
             "ball candidate metrics automatically.")
    L.append("3. **Candidate-aim filter:** prioritize seeds with finite=0, exponential level "
             "label, and lowering/negative margin (currently 2 alerts: a3_af24d37a59 and the "
             "previously rejected a2t_ef03468c01), and separately look for decaying class_rate "
             "and/or small alpha_g. Because profile coordinates do not predict these well, "
             "sample new explicit automata across the profile cloud and evaluate metrics "
             "directly.")
    L.append("4. **Directions to explore next:** (a) mutate/extend the low-margin alert "
             "neighborhoods (`a3_af24d37a59`, `a2t_ef03468c01`, `a3t_cc348c382f`) and check "
             "whether type-poorness persists while class_rate/alpha decay; (b) try higher-degree "
             "or non-solvable level constructions (the PSL/Suzuki designs were class-rich and "
             "type-rich; the profile tool can track whether new datums move to the type-poor "
             "region while keeping class-poor screens); (c) include the class-poor tower "
             "families in a finite-state datum if possible so they gain profiles; (d) validate "
             "any alert with exact ball-class counts (stage 4) since the cycle-type proxy "
             "produced false positives (a2t_ef03468c01).")
    L.append("5. **Do not extrapolate profile alone to claim a candidate:** the pilot R(p,d) "
             "realizes profiles, but the realized automata must be screened with the same "
             "class/ball metrics; a group with a candidate-like profile is not thereby a "
             "candidate. The bottleneck remains open; this layer makes candidate search "
             "reproducible and comparable to the previous studies.\n")

    L.append("## 7. Files and write-back\n")
    L.append("- Ingestion: `scripts/seed_ingest.py`, batch `data/seed_batch_initial.json`; "
             "schema `docs/seed_format.md`.")
    L.append("- Outputs: `output/seed_registry_v2.{csv,json}`, `output/seed_cloud_v2.{csv,json}`, "
             "`output/seed_cloud_*_v2.{csv,json}`, `output/seed_validation_report.json`, "
             "`output/cross_study_profiles_metrics.{csv,json}`, "
             "`output/cross_study_correlations.{csv,json}`, "
             "`output/class_regime_profile_stats.{csv,json}`, "
             "`output/prior_candidates_profiles.{csv,json}`, "
             "`output/candidate_aim_ranking.{csv,json}`, "
             "`output/candidate_direction_proposal.json`.")
    L.append(f"- Atlas write-back: status **{wb.get('status')}**; tables "
             f"{', '.join(f'{k}={v}' for k, v in wb.get('tables_added', {}).items())}; "
             f"backup `{wb.get('backup_path')}` (sha256 `{wb.get('original_sha256')}`); "
             f"modified sha256 `{wb.get('modified_sha256')}`; existing tables verified "
             f"unchanged: {wb.get('existing_tables_verified_unchanged')}. Details: "
             "`docs/atlas_writeback_seeds.md`.")
    with open(os.path.join(DOCS, "cross_study_analysis.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")

    block = [
        "============= SEED INGESTION + CROSS-STUDY SUMMARY =============",
        f"Seed registry: {len(reg)} seeds from {len(sc.get('batch_files', []))} batch(es); "
        f"new batch profiles: {val.get('new_seed_profiles')}",
        f"Seed cloud: rows={sc.get('seed_cloud_rows')} distinct={sc.get('seed_cloud_distinct_points')} "
        f"mixed={sc.get('seed_cloud_mixed_fibers')} cohorts={sc.get('seed_cloud_cohorts')}",
        f"Seed regimes: atlas={cs.get('class_regime_counts_atlas')} seeds={cs.get('class_regime_counts_seeds')}",
        f"Cross-study: atlas_joined={cs.get('atlas_automaton_rows')} sweep_ball={cs.get('with_sweep_fiber_atlas')} "
        f"type_poor<=0.35={cs.get('type_poor_h_type_le_0_35_atlas')} "
        f"alerts={cs.get('combined_candidate_alerts_atlas')} "
        f"may_be_subexponential={cs.get('may_be_subexponential_atlas')}",
        f"Direction validation present/pass: {dir_ok}",
        f"Seed write-back: status={wb.get('status')} tables=" +
        ",".join(f"{k}={v}" for k, v in wb.get("tables_added", {}).items()) +
        f" modified_sha256={wb.get('modified_sha256')}",
        "=================================================================",
    ]
    text = "\n".join(block)
    with open(os.path.join(OUT, "summary_seeds.json"), "w") as fh:
        json.dump({"generated_at": datetime.now(timezone.utc).isoformat(),
                   "seed_registry_count": len(reg), "seed_cloud_summary": sc,
                   "cross_study_summary": cs, "validation": val,
                   "direction_validation_pass": dir_ok, "writeback": wb}, fh, indent=1)
    with open(os.path.join(DATA, "summary_block_seeds.txt"), "w") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
