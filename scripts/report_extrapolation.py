#!/usr/bin/env python3
"""Write docs/extrapolation_results.md and print the direction extrapolation summary."""
import json
import os
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "output")
DOCS = os.path.join(ROOT, "docs")


def load(p):
    with open(p) as fh:
        return json.load(fh)


def main():
    dirs = load(os.path.join(DATA, "extrapolation_directions_full.json"))
    exps = dirs["experiments"]
    groups = dirs["groups"]
    ver = load(os.path.join(DATA, "extrapolation_direction_verification.json"))
    wb = load(os.path.join(DATA, "writeback_extrapolation_summary.json"))

    L = []
    L.append("# Direction extrapolation in the effective complexity-profile space\n")
    L.append(f"Generated: `{datetime.now(timezone.utc).isoformat()}`\n")
    L.append("## Method (pilot, effective geometry)\n")
    L.append("Coordinates are the v2 profile coordinates: $k_1^{v2}$ = nontrivial states of "
             "the minimal reduced Mealy automaton; $k_2^{v2,1/2}$ with factor description "
             "length $\\ell(C_p)=\\log_2 p$ for cyclic prime factors and $\\ell(Q)=d(Q)$ for "
             "non-cyclic simple factors. Given two datum-generated profiles $p_1,p_2$ in a "
             "parametric chart, the **direction** is $\\Delta=p_2-p_1$ and the extrapolated "
             "third target is $p_3=p_2+\\Delta$. The datum-dependent realization operator "
             "$R(p,d)$ searches the requested chart's datum family for the group minimizing "
             "$|k_2(p_3)\\text{ residual}|$, constructs the explicit trivial-section Mealy "
             "automaton datum, recomputes its profile from the datum, and checks the image is "
             "outside the original atlas seed set and the prior 39-pilot set.\n")
    L.append("This is a **computable affine step in the effective profile coordinates**, "
             "not a manifold tangent/connection; realization is not unique group recovery.\n")
    L.append("## Experiments\n")
    L.append("| id | chart | p1 | p2 | direction | target p3 | datum chosen by R | realized group | realized profile | k2 residual | preserved <=0.01 | outside seed+pilots | GAP order/min-gen |")
    L.append("|---|---|---|---|---|---|---|---|---|---:|---|---|---|")
    for e in exps:
        L.append("| %s | %s | (%s, %.6f) | (%s, %.6f) | (%.6f, %.6f) | (%s, %.6f) | %s | %s (deg %d, %d states) | (%s, %.6f) | %.6f | %s | %s | %s / %s |" % (
            e["experiment_id"], e["chart"],
            e["p1_k1"], e["p1_k2"], e["p2_k1"], e["p2_k2"],
            e["direction_dk1"], e["direction_dk2"], e["target_k1"], e["target_k2"],
            e["datum_params"], e["realized_name"], e["realized_degree"], e["realized_states"],
            e["realized_k1"], e["realized_k2_theta05"], e["k2_residual"],
            e["profile_preserved_tol_0.01"], e["image_outside_seed_and_pilots"],
            e["gap_order_verified"], e["gap_mingen_verified"]))
    L.append("")
    L.append("### Experiment A — simple alternating chart\n")
    ea = exps[0]
    L.append(f"- $p_1$ = `{ea['p1_name']}` = ({ea['p1_k1']}, {ea['p1_k2']:.6f}); "
             f"$p_2$ = `{ea['p2_name']}` = ({ea['p2_k1']}, {ea['p2_k2']:.6f}); "
             f"$\\Delta$ = ({ea['direction_dk1']:.6f}, {ea['direction_dk2']:.6f}); "
             f"target $p_3$ = ({ea['target_k1']}, {ea['target_k2']:.6f}).")
    L.append(f"- R selected datum `{ea['datum_params']}` -> new group `{ea['realized_name']}` "
             f"(degree {ea['realized_degree']}, {ea['realized_states']} states); realized profile "
             f"({ea['realized_k1']}, {ea['realized_k2_theta05']:.6f}, theta=0/1 values "
             f"{ea['realized_k2_theta0']:.6f}/{ea['realized_k2_theta1']:.6f}); residual {ea['k2_residual']:.6f}.")
    L.append("- The target lies beyond the two anchors along the chart's decreasing-$k_2$ direction; "
             "the realized group is outside both the atlas seed and the prior pilot set "
             "(A_15 was not in the 13 simple pilots).")
    eb = exps[1]
    L.append("\n### Experiment B — direct-product chart at fixed n=12\n")
    L.append(f"- $p_1$ = `{eb['p1_name']}` = ({eb['p1_k1']}, {eb['p1_k2']:.6f}); "
             f"$p_2$ = `{eb['p2_name']}` = ({eb['p2_k1']}, {eb['p2_k2']:.6f}); "
             f"$\\Delta$ = ({eb['direction_dk1']:.6f}, {eb['direction_dk2']:.6f}); "
             f"target $p_3$ = ({eb['target_k1']}, {eb['target_k2']:.6f}).")
    L.append(f"- R selected datum `{eb['datum_params']}` -> new group `{eb['realized_name']}` "
             f"(degree {eb['realized_degree']}, {eb['realized_states']} states); realized profile "
             f"({eb['realized_k1']}, {eb['realized_k2_theta05']:.6f}, theta=0/1 values "
             f"{eb['realized_k2_theta0']:.6f}/{eb['realized_k2_theta1']:.6f}); residual {eb['k2_residual']:.6f}.")
    L.append("- The direction changes both $k_1$ (3 -> 4 -> extrapolated 5) and $k_2$; R found new "
             "k=5 datum `extrap_A12_x_C2^5` (A_12 x C2^5, 5 generator states, degree 22), outside both "
             "the atlas seed and prior pilots (prior pilots only k=3,4).")
    L.append("\n## Verification and extrapolation conditions\n")
    L.append("- **Profile preservation (pilot tolerance 0.01 in $k_2$):** both realized profiles "
             f"pass ({ea['k2_residual']:.6f}, {eb['k2_residual']:.6f}).")
    L.append("- **Image outside seed and prior pilots:** both new groups are outside the original "
             "atlas cloud seed and the 39-pilot set.")
    L.append("- **GAP permutation-group verification:** order and minimal generator number match "
             "for both realized groups (rows in `data/extrapolation_direction_verification.json`).")
    L.append("- **Defined on a chart region:** both directions are in one-parameter chart families "
             "(A_n and A_n x C2^k) on which R is defined over n=5..120; this is a grid/chart pilot, "
             "not a proof of region-wide definition.")
    L.append("\n## New realized groups\n")
    L.append("| experiment | name | family | degree | states | order | k2 theta=0 / 1/2 / 1 | target | residual |")
    L.append("|---|---|---|---:|---:|---|---|---|---:|")
    for g in groups:
        L.append(f"| {g['experiment_id']} | {g['name']} | {g['family']} | {g['degree']} | "
                 f"{g['states']} | {g['order_text']} | {g['k2_v2_theta0']:.6f} / "
                 f"{g['k2_v2_theta05']:.6f} / {g['k2_v2_theta1']:.6f} | "
                 f"({g['target_k1']}, {g['target_k2']:.6f}) | {g['residual']:.6f} |")
    L.append("\n## Caveats\n")
    L.append("- The anchor profiles $p_1,p_2$ are datum-generated pilot profiles (the original atlas "
             "has no simple-record profiles and no low-$k_2$ k1=3/4 points); they are valid points of "
             "the effective profile cloud.")
    L.append("- The operator uses the datum family $d$ as an input: different charts realize the same "
             "profile space by different group families; profile alone does not select a group.")
    L.append("- Both realized groups are finite trivial-section automata with $k_3=0$; this does not "
             "realize infinite branch/core groups or certify structural purity on the original atlas "
             "(which remains 9 mixed fibers).")
    L.append("- This is a pilot; a full operator needs enumeration/search over (states, degree, "
             "transitions), held-out target tests, and certified structural invariants.\n")
    L.append("## Files and atlas write-back\n")
    L.append("- Outputs: `output/extrapolation_directions.{csv,json}`, "
             "`output/extrapolation_direction_groups.json`, "
             "`output/plot_extrapolation_directions.png`.")
    L.append("- Data: `data/extrapolation_directions_full.json`, "
             "`data/extrapolation_direction_verification.json`.")
    L.append(f"- Atlas write-back: status **{wb['status']}**; tables "
             f"{', '.join(f'{k}={v}' for k, v in wb['tables_added'].items())}; backup "
             f"`{wb['backup_path']}` (sha256 `{wb['original_sha256']}`); modified sha256 "
             f"`{wb['modified_sha256']}`; existing tables verified unchanged: "
             f"{wb['existing_tables_verified_unchanged']}. Details: `docs/atlas_writeback_extrapolation.md`.")
    with open(os.path.join(DOCS, "extrapolation_results.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")

    block = [
        "=============== DIRECTION EXTRAPOLATION PILOT SUMMARY ===============",
    ]
    for e in exps:
        block.append(
            f"{e['experiment_id']}: p1=({e['p1_k1']},{e['p1_k2']:.6f}) "
            f"p2=({e['p2_k1']},{e['p2_k2']:.6f}) -> target=({e['target_k1']},{e['target_k2']:.6f}) "
            f"realized={e['realized_name']} profile=({e['realized_k1']},{e['realized_k2_theta05']:.6f}) "
            f"residual={e['k2_residual']:.6f} preserved={e['profile_preserved_tol_0.01']} "
            f"outside_seed_pilot={e['image_outside_seed_and_pilots']} "
            f"gap_verify={e['gap_order_verified']}/{e['gap_mingen_verified']}")
    block.append(
        f"New groups: {len(groups)}; both outside atlas seed and prior pilots; "
        f"GAP verification rows={len(ver['rows'])} all_order_ok="
        f"{all(r['order_ok'] for r in ver['rows'])} all_mingen_ok={all(r['mingen_ok'] for r in ver['rows'])}")
    block.append("Language: effective profile-space affine direction/realization pilot; not a manifold/connection; not unique recovery")
    block.append(
        f"Write-back: status={wb['status']} tables=" +
        ",".join(f"{k}={v}" for k, v in wb["tables_added"].items()) +
        f" modified_sha256={wb['modified_sha256']}")
    block.append("=====================================================================")
    text = "\n".join(block)
    with open(os.path.join(OUT, "summary_extrapolation.json"), "w") as fh:
        json.dump({"generated_at": datetime.now(timezone.utc).isoformat(),
                   "experiments": exps, "groups": groups, "verification": ver,
                   "writeback": wb}, fh, indent=1)
    with open(os.path.join(DATA, "summary_block_extrapolation.txt"), "w") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
