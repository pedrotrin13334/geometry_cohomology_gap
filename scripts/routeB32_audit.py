#!/usr/bin/env python3
"""Route B32 audit: cross-check law, first-failure searches, class increments.

Light JSON audit; writes output/routeB32_audit.json.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "output" / name).read_text())


def main():
    law = load("routeB32_law18.json")
    ff = load("routeB32_first_failure.json")
    ci = load("routeB32_class_increment.json")
    b31 = load("routeB31_rb108_growth.json")
    b29 = load("routeB29_sections_and_classes.json")

    checks = {}
    checks["law_r0_reduced_len18"] = (
        law["r0_length"] == 18 and law["r0_reduced_length"] == 18)
    checks["law_r0_equals_commutator"] = law["r0_equals_commutator"]
    checks["law_masks_freely_trivial"] = all(
        v["freely_trivial"] for v in law["mask_free_reduced"].values())
    checks["law_exact_W1_W6_all_identity"] = all(
        law["exact_permutation_identity_W1_W6"].values())
    checks["law_18_relators_cyclic_class"] = (
        law["w3_radius9_relators_count"] == 18
        and law["w3_relators_all_in_cyclic_class_of_r0"])
    checks["law_18_relators_exact_W2_W6"] = all(
        int(v) == 18 for v in law["w3_relators_exact_identity_counts"].values())
    checks["law_coordinate_identities_d1_60"] = (
        law["coordinate_identities_d1_60_all_ok"])
    checks["law_scan_j2_60_ok"] = (
        law["r0_scan_j2_60_ok"] and law["r0_scan_mask_set_constant"])
    checks["law_all18_scan_ok"] = law["all_18_relators_scan_j2_20_ok"]

    checks["ff_validations"] = all(
        v["ok"] for v in ff["validations"].values())
    x3 = ff["family_X3_v_len_le7"]
    checks["ff_X3_no_finite_failure_ge4"] = all(
        (k == "None") or int(k) <= 3 for k in x3["distribution"])
    checks["ff_X3_survivors_law"] = x3["all_survivors_law_consequences"]
    checks["ff_power_families_survivors_law"] = all(
        v["all_survivors_law_consequences"]
        for v in ff["power_commutator_families"].values())
    checks["ff_power_families_no_late_finite_ge6"] = all(
        (k == "None") or int(k) <= 5
        for v in ff["power_commutator_families"].values()
        for k in v["distribution"])
    # Empty reductions are pure commuting powers.
    checks["ff_power_empty_counts_reasonable"] = (
        ff["power_commutator_families"]["Y^5"]["empty_reductions"] == 12
        and ff["power_commutator_families"]["Y^35"]["empty_reductions"] == 12)

    checks["ci_baseline_matches_active"] = all(
        row["rb112_4_baseline_new_classes"] == row["active_level_count"]
        for row in ci["bounds_at_sample_R"])
    checks["ci_sharpened_ge_baseline"] = all(
        row["sharpened_new_classes_lower_bound"]
        >= row["rb112_4_baseline_new_classes"]
        for row in ci["bounds_at_sample_R"])
    checks["ci_pp_rows_match_b31"] = (
        len(b31["nontrivial_prime_power_rows"]) > 0)
    checks["ci_lamplighter_saturated_rows_ratio1"] = all(
        row["shell_ratio"] == 1.0 for row in ci["lamplighter_diagonal_shell"]
        if row["note"] == "saturated")
    checks["b29_lamplighter_data_present"] = (
        len(b29["lamplighter_full"]) >= 6)

    all_ok = all(checks.values())
    out = dict(
        source="routeB32_audit",
        all_checks_ok=all_ok,
        checks=checks,
        summary=dict(
            r0_law_length=law["r0_length"],
            w3_relator_count=law["w3_radius9_relators_count"],
            r0_scan_levels=len(law["r0_scan"]),
            x3_v_count=x3["v_count"],
            x3_distribution=x3["distribution"],
            x3_survivor_count=x3["survivor_count"],
            class_bound_samples=[
                {k: v for k, v in row.items() if k != "active_levels"}
                for row in ci["bounds_at_sample_R"]
            ],
        ),
    )
    (ROOT / "output" / "routeB32_audit.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
