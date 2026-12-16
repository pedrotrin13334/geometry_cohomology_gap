#!/usr/bin/env python3
"""Write docs/v2_results.md and print the v2 summary block."""
import json
import os
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "output")
DOCS = os.path.join(ROOT, "docs")


def load(path):
    with open(path) as fh:
        return json.load(fh)


def main():
    v2s = load(os.path.join(DATA, "cloud_summary_v2.json"))
    exts = load(os.path.join(DATA, "cloud_summary_extended_v2.json"))
    v2full = load(os.path.join(DATA, "profiles_v2_full.json"))["records"]
    mina = load(os.path.join(DATA, "minimal_automata.json"))
    pver = load(os.path.join(DATA, "pilot_generator_verification.json"))
    branch = load(os.path.join(DATA, "branch_subgroup_probe.json"))
    wb2 = load(os.path.join(DATA, "writeback_v2_summary.json"))
    gp2 = load(os.path.join(OUT, "generative_parameters_v2.json"))["records"]
    pilots = load(os.path.join(OUT, "extrapolation_pilots.json"))["records"]
    rp = load(os.path.join(OUT, "realization_operator_pilot.json"))
    sens = load(os.path.join(OUT, "projection_sensitivity_v2.json"))["records"]
    res = v2s["projection_residuals"]
    k1vals = sorted({r["k1_v2"] for r in v2full if r["k1_v2"] is not None})
    simple_box = [b for b in exts["extended_region_boxes"] if b["label"] == "simple"][0]

    L = []
    L.append("# Results: complexity-profile framework v2.0\n")
    L.append(f"Generated: `{datetime.now(timezone.utc).isoformat()}`\n")
    L.append("## 1. What v2 changed (versioned revision; additions only)\n")
    L.append("1. **$k_1^{v2}$ = minimal reduced Mealy-automaton state count.** "
             "Explicit sweep/champion transducers are minimized by partition "
             "refinement in Python; generalized Grigorchuk words and named FR "
             "groups use `FR.Minimized` in GAP; one trivial identity fixed-state "
             "class is removed (replaced by the identity word in $F(S)$). "
             f"Distribution over 518 automaton records: `{k1vals}` "
             f"(symmetry-class consistency: {mina['symmetry_class_k1_consistency']['classes_checked']} classes checked, "
             f"{len(mina['symmetry_class_k1_consistency']['inconsistent'])} inconsistent). "
             "Champion `champ_m4` reduces from 16 raw to 8 states, matching "
             "`champ_m3` (both 8), removing the v1 residual outlier.")
    L.append("2. **$k_2^{v2,\\theta}$ = prime-dependent factor description length.** "
             "For cyclic prime factors use $\\ell(C_p)=\\log_2 p$; for non-cyclic "
             "simple factors use $\\ell(Q)=d(Q)$ (minimal generator number). For "
             "solvable quotients with normal maximal cyclic-prime chains, "
             "$k_2^{v2,\\theta}=(1-\\theta)\\,\\Omega/\\log_2|G_n|+\\theta$. "
             f"Results: **{v2s['k2_theta_nondegenerate_rows']}** original automaton "
             "records now have $k_2^{v2,0}\\ne k_2^{v2,1/2}$ (non-degenerate theta "
             "on mixed-prime quotients); pure 2-groups remain at $k_2=1$ inherently.")
    L.append("3. **Extrapolation pilots + pilot operator** (new groups, not original "
             "atlas records) and **projection sensitivity** added; nothing existing "
             "was overwritten.\n")

    L.append("## 2. v2 atlas cloud results\n")
    L.append(f"- Cloud rows: **{v2s['cloud_rows']}** (518 automaton records; 4 trivial "
             "order-1 records remain `AMBIGUOUS` 0/0).")
    L.append(f"- Distinct profile points (6-decimal rounding): **{v2s['distinct_profile_points']}**; "
             f"fibers: **{v2s['fibers_total']}**; mixed fibers: **{v2s['mixed_fiber_count']}** "
             "(v1 was 41 points / 8 mixed).")
    L.append(f"- Projection residual (leave-one-out, $w_1=1/16$, $w_2=1$): median **{res['median']:.6f}**, "
             f"mean **{res['mean']:.6f}**, p95 **{res['p95']:.6f}**, p99 **{res['p99']:.6f}**, "
             f"max **{res['max']:.6f}**, zero fraction **{res['zero_fraction']:.3f}** "
             "(v1 max was 2.0; v2 max is a >100x reduction).")
    L.append("- Region boxes v2:\n")
    L.append("| label | count | min k1 | max k1 | min k2 | max k2 | centroid (k1,k2) |")
    L.append("|---|---:|---:|---:|---:|---:|---|")
    for b in v2s["region_boxes"]:
        L.append(f"| {b['label']} | {b['count']} | {b['min_k1']:.4g} | {b['max_k1']:.4g} | "
                 f"{b['min_k2']:.6f} | {b['max_k2']:.6f} | ({b['centroid_k1']:.4f}, {b['centroid_k2']:.6f}) |")
    L.append("\nRegion-box overlap still fails on v2: all present boxes overlap "
             "(minimum pairwise distance 0). Mixed fibers v2:\n")
    L.append("| profile (k1_v2, k2_v2^1/2) | size | labels | group ids (first 20) |")
    L.append("|---|---:|---|---|")
    for f in v2s["mixed_fibers"]:
        ids = f["group_ids"]
        idshort = ",".join(str(x) for x in ids[:20]) + (",..." if len(ids) > 20 else "")
        L.append(f"| ({f['profile_k1']}, {f['profile_k2']:.6f}) | {f['fiber_size']} | "
                 f"{', '.join(f['structural_labels'])} | {idshort} |")
    L.append("\n### Why purity still fails on the original atlas\n")
    L.append("- 391 cloud records remain labelled `other` (no per-record structural "
             "column in the atlas; evidence-only policy), and they share profiles with "
             "finite-other/solvable/branch records.")
    L.append("- All original finite records in the atlas are still labelled "
             "`finite-other` (precedence rule from v1); `simple` is absent in the "
             "original atlas. v2 did not change the evidence-only label rules for "
             "original records, only the coordinates. The pilots below show that once "
             "simple/solvable finite groups are included, the low-k2 region separates "
             "cleanly at the point/fiber level.\n")

    L.append("## 3. Projection-metric sensitivity (v2 cloud)\n")
    L.append("| variant | x | y | w1 | w2 | median | mean | p95 | max | zero fraction |")
    L.append("|---|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for r in sens:
        L.append(f"| {r['variant']} | {r['x']} | {r['y']} | {r['w1']:.6g} | {r['w2']:.6g} | "
                 f"{r['median']:.6f} | {r['mean']:.6f} | {r['p95']:.6f} | {r['max']:.6f} | "
                 f"{r['zero_fraction']:.3f} |")
    L.append("\nThe raw weighted metric is dominated by k2 differences; the `k1_norm` "
             "variant raises the max residual to 0.267 because normalization removes "
             "the duplicate-block coincidence. Median stays 0 under all variants because "
             "~95% of records are exact duplicate profile points.\n")

    L.append("## 4. Extrapolation pilots (new automaton groups)\n")
    L.append(f"- Pilots generated: **{exts['pilot_count']}**, all trivial-section finite-state "
             f"automata ($k_3=0$), **{exts['pilots_in_seed_set']} in the original atlas seed set**; "
             f"k1_v2 values {exts['pilot_k1_values']}; structural regions: "
             f"{exts['pilot_structural_counts']}; k2_v2^1/2 range "
             f"[{exts['pilot_k2_theta05_min']:.4f}, {exts['pilot_k2_theta05_max']:.4f}].")
    L.append("- Families: simple alternating $A_n$ (n=5..30, 13 pilots, k1=2, "
             "k2=1.5/log2(n!/2) from 0.254 down to 0.014); finite direct products "
             "$A_n\\times C_2^k$ (k=3,4, 18 pilots, k1=k, k2=(k+1.5)/(log2(n!/2)+k)); "
             "cyclic $C_p$ (8 pilots, k1=1, k2=0.5+0.5/log2 p).")
    L.append(f"- GAP verification of permutation generator groups (degree <= 20): "
             f"order matches **{exts['gap_verification']['order_ok']}/{exts['gap_verification']['checked']}**, "
             f"minimal generator number matches **{exts['gap_verification']['mingen_ok']}/{exts['gap_verification']['checked']}**.")
    L.append(f"- Extended cloud (original v2 + pilots): **{exts['extended_cloud_rows']} rows**, "
             f"**{exts['extended_distinct_points']} distinct profile points** (from 49), "
             f"mixed fibers **{exts['extended_mixed_fibers']}**. Pilots introduce no new mixed "
             f"fibers: every pilot profile point is pure. Simple region box is k1=2, "
             f"k2 in [{simple_box['min_k2']:.4f}, {simple_box['max_k2']:.4f}], disjoint in k2 from "
             "solvable/branch/other/nonbranch boxes (all k2>=0.815); its bounding box "
             "touches only finite-other because the finite-other bbox spans both high-k2 "
             "original points and low-k2 k1=3,4 pilots (a bounding-box hull artifact; no "
             "actual finite-other points lie in the simple box).\n")
    L.append("Sample pilots:\n")
    L.append("| name | degree | k1_v2 | k2_v2^1/2 theta=0.5 | structural_label | in_seed_set |")
    L.append("|---|---:|---:|---:|---|---|")
    sample_names = {"pilot_A5", "pilot_A9", "pilot_A12", "pilot_A25", "pilot_A30",
                    "pilot_A5_x_C2^3", "pilot_A12_x_C2^3", "pilot_A5_x_C2^4",
                    "pilot_A12_x_C2^4", "pilot_C5", "pilot_C31", "pilot_C1009"}
    for p in pilots:
        if p["name"] in sample_names:
            L.append(f"| {p['name']} | {p['degree']} | {p['k1_v2']} | "
                     f"{p['k2_v2_theta05']:.6f} | {p['structural_label']} | {p['in_seed_set']} |")
    L.append("\n### Pilot realization operator R(p,d)\n")
    rs = rp["summary"]
    L.append(f"- Target grid points: **{rs['targets']}**; profile preserved within 0.01 in k2: "
             f"**{rs['profile_preserved_within_0.01']}/{rs['targets']}**; outputs outside seed set: "
             f"**{rs['outside_seed_set']}/{rs['targets']}**; median absolute residual "
             f"**{rs['median_abs_residual']:.6f}**.")
    L.append("- This is a pilot, not the full operator R(p,d): feasibility holds on the "
             "tested grid; larger residuals occur where the finite pilot grid is sparse "
             "(e.g., k1=4, k2 near 0.5). All 23 selected pilots are outside the atlas "
             "seed set, satisfying the non-seed image condition on the grid.\n")

    L.append("## 5. Generative-parameter seed validation (measured)\n")
    L.append("| region | parameter | range / measurement | profile_changes |")
    L.append("|---|---|---|---|")
    for g in gp2:
        L.append(f"| {g['region']} | {g['parameter_name']} | "
                 f"{g['parameter_range'].replace('|', chr(92) + '|')} | "
                 f"{g['profile_changes'].replace('|', chr(92) + '|')} |")
    L.append("")

    L.append("## 6. Branch-recursion layer probe (still null where not supplied)\n")
    L.append("The atlas schema still has no branch subgroup K column. FR "
             "`BranchingSubgroup` availability probe:\n")
    L.append("| construction | branching subgroup in FR | index in group | generators |")
    L.append("|---|---|---:|---:|")
    for r in branch["rows"]:
        idx = r["index_in_group"] if r["index_in_group"] is not None else "-"
        gen = r["generator_count"] if r["generator_count"] is not None else "-"
        L.append(f"| {r['construction']} | {r['branching_subgroup_in_FR']} | {idx} | {gen} |")
    L.append("\nOnly `GuptaSidkiGroups(3)` and the global standard `GrigorchukGroup` expose "
             "K in FR; the generalized Grigorchuk/Basilica/Hanoi/FG constructors do not. "
             "`branch_depth` and `extension_index` therefore remain null in both v1 and v2 "
             "complexity tables; no branching depth/extension index was guessed.\n")

    L.append("## 7. Decision evidence after v2\n")
    L.append("- **Residual issue fixed**: v2 max residual 0.0178 (from 2.0); median 0; "
             "p99 0.0114. The champion state-count artifact is gone because minimal "
             "state counts of champ_m3/champ_m4 both equal 8.")
    L.append("- **Theta degeneracy partially fixed**: 61 mixed-prime atlas records now "
             "have distinct theta endpoints; pure 2-groups remain degenerate at k2=1 by "
             "definition (not adjustable within [0,1] without changing cost scale).")
    L.append("- **Simple/low-k2 stratum populated**: 13 simple pilots give k1=2 at k2 "
             "from 0.254 to 0.014, separated in k2 from all original strata; k1=3,4 "
             "low-k2 finite-other and k1=1 solvable points also added; all pilot points "
             "pure and outside seed set.")
    L.append("- **Purity still fails on the original atlas cloud** (9 mixed fibers): "
             "this is a labelling/stratification failure (`other` unlabelled 391 records "
             "+ missing structural column), not a coordinate failure alone. Effective "
             "remedy: either populate certified strata (finite simple/solvable tests + "
             "branch/contracting where decidable) or introduce a certified structural "
             "coordinate; until then the purity claim is explicitly reported false on "
             "the atlas cloud.")
    L.append("- **Region boxes still overlap** on the original atlas (all present "
             "regions share k1 values and k2 near 1). Pilot simple region is separated "
             "in k2 from high-k2 regions, showing the directions that work when empty "
             "strata are populated.\n")

    L.append("## 8. Files and write-back\n")
    L.append("- v2 outputs: `output/profiles_v2_3axis.{csv,json}`, "
             "`profiles_v2_2axis.{csv,json}`, `region_boxes_v2.{csv,json}`, "
             "`region_separation_v2.{csv,json}`, `fibers_v2.{csv,json}`, "
             "`projection_residuals_v2.{csv,json}`, `generative_parameters_v2.{csv,json}`, "
             "`projection_sensitivity_v2.{csv,json}`, `extrapolation_pilots.{csv,json}`, "
             "`realization_operator_pilot.{csv,json}`, "
             "`region_boxes_extended_v2.{csv,json}`, "
             "`region_separation_extended_v2.{csv,json}`, `fibers_extended_v2.{csv,json}`, "
             "`plot_2axis_v2.png`, `plot_2axis_extended_v2.png`, `summary_v2.json`.")
    L.append("- v2 data: `data/minimal_automata.json`, `data/profiles_v2_full.json`, "
             "`data/cloud_summary_v2.json`, `data/pilots_full.json`, "
             "`data/pilot_generator_verification.json`, "
             "`data/cloud_summary_extended_v2.json`, `data/branch_subgroup_probe.json`, "
             "`data/writeback_v2_summary.json`.")
    L.append(f"- Atlas write-back v2: status **{wb2['status']}**; {len(wb2['tables_added'])} new tables; "
             f"backup `{wb2['backup_path']}` (sha256 `{wb2['original_sha256']}`); modified db "
             f"sha256 `{wb2['modified_sha256']}`; existing tables verified unchanged: "
             f"{wb2['existing_tables_verified_unchanged']}. Details in `docs/atlas_writeback_v2.md`.")
    with open(os.path.join(DOCS, "v2_results.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")

    B = [
        "=============== COMPLEXITY-PROFILE FRAMEWORK v2 SUMMARY ===============",
        f"v2 cloud: rows={v2s['cloud_rows']} points={v2s['distinct_profile_points']} "
        f"fibers={v2s['fibers_total']} mixed={v2s['mixed_fiber_count']} "
        "(purity still fails on original atlas)",
        f"v2 residual: median={res['median']:.6f} mean={res['mean']:.6f} "
        f"p95={res['p95']:.6f} p99={res['p99']:.6f} max={res['max']:.6f} (v1 max 2.0)",
        f"v2 theta non-degenerate records: {v2s['k2_theta_nondegenerate_rows']}; "
        f"k1_v2 values: {k1vals}",
        f"Pilots: {exts['pilot_count']} (in seed set={exts['pilots_in_seed_set']}); "
        f"k1={exts['pilot_k1_values']}; regions={exts['pilot_structural_counts']}; "
        f"k2_v2 range [{exts['pilot_k2_theta05_min']:.4f}, {exts['pilot_k2_theta05_max']:.4f}]",
        f"Extended cloud: rows={exts['extended_cloud_rows']} points={exts['extended_distinct_points']} "
        f"mixed={exts['extended_mixed_fibers']}; simple box k1=2 "
        f"k2=[{simple_box['min_k2']:.4f},{simple_box['max_k2']:.4f}]",
        f"Pilot R(p,d): targets={rs['targets']} within_0.01={rs['profile_preserved_within_0.01']} "
        f"outside_seed={rs['outside_seed_set']} median_abs_k2_residual={rs['median_abs_residual']:.6f}",
        f"Pilot GAP verify: order_ok={exts['gap_verification']['order_ok']}/{exts['gap_verification']['checked']} "
        f"mingen_ok={exts['gap_verification']['mingen_ok']}/{exts['gap_verification']['checked']}",
        "Branch K probe: available only for " +
        ", ".join(r["construction"] for r in branch["rows"] if r["branching_subgroup_in_FR"] == "available") +
        "; branch_depth/extension_index remain null",
        f"Write-back v2: status={wb2['status']} tables=" +
        ", ".join(f"{k}={v}" for k, v in wb2["tables_added"].items()) +
        f" backup={wb2['backup_path']} original_sha256={wb2['original_sha256']} "
        f"modified_sha256={wb2['modified_sha256']}",
        "=========================================================================",
    ]
    text = "\n".join(B)
    with open(os.path.join(DATA, "summary_block_v2.txt"), "w") as fh:
        fh.write(text + "\n")
    with open(os.path.join(OUT, "summary_v2.json"), "w") as fh:
        json.dump({
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "v2_cloud": v2s, "extended_cloud": exts,
            "realization_operator_pilot": rs,
            "pilot_gap_verification": exts["gap_verification"],
            "branch_probe": branch, "writeback": wb2,
        }, fh, indent=1)
    print(text)


if __name__ == "__main__":
    main()
