#!/usr/bin/env python3
"""Adversarial audit for Route B31 outputs."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "output" / name).read_text())


def main():
    b29 = load("routeB29_audit.json")
    b30a = load("routeB30_audit.json")
    b30 = load("routeB30_structural_checks.json")
    g = load("routeB31_rb108_growth.json")
    b = load("routeB31_bounds.json")

    checks = {}
    checks["prior_B29_audit_ok"] = bool(b29.get("all_checks_ok"))
    checks["prior_B30_audit_ok"] = bool(b30a.get("all_checks_ok"))

    # Small levels agree with B30's recorded RB108 rows.
    b30rows = {r["j"]: r for r in b30["relator_split_rows"]}
    small = {r["j"]: r for r in g["direct_small_levels"]}
    checks["small_levels_match_B30"] = all(
        small[j]["L"] == b30rows[j]["ord_Y_lower"]
        and small[j]["nontrivial_kernel_count"]
        == b30rows[j]["nontrivial_kernel_count"]
        and small[j]["alpha_commuting_count"]
        == b30rows[j]["alpha_fixed_count"]
        and small[j]["word_length"] == b30rows[j]["word_length"]
        for j in (3, 4, 5)
    )
    checks["small_distinct_elements"] = (
        small[3]["distinct_element_count"] == 10
        and small[5]["distinct_element_count"] == 70
        and small[3]["collision_count"] == 0
        and small[5]["collision_count"] == 0
    )
    checks["small_alpha_support_one"] = (
        small[3]["alpha_all_support_one"] is True
        and small[5]["alpha_all_support_one"] is True
    )
    checks["Y_power_nontrivial_matches_condition"] = (
        small[3]["Y_j_power_L_nontrivial"] is True
        and small[4]["Y_j_power_L_nontrivial"] is False
        and small[5]["Y_j_power_L_nontrivial"] is True
    )

    # j=7 orbit check consistency
    o7 = g["j7_orbit_check"]
    checks["j7_orbit_structure"] = (
        o7["L"] == 315
        and o7["orbit_lengths"] == [315, 315]
        and o7["orbit_returns"] == [o7["v_plus_X_of_zero"], 0]
        and o7["orbit_intersection"] == 0
        and o7["fixed_points_in_orbit1"] == 126
        and o7["fixed_points_in_orbit2"] == 126
        and o7["predicted_commuting_alpha_count"] == 252
        and o7["predicted_distinct_supports"] == 252
    )
    loc = {r["j"]: r for r in g["local_commutator_table"]}
    checks["j7_local_commutator_order3"] = (
        loc[7]["order"] == 3 and loc[7]["cycle_type"] == [1, 1, 1, 1, 1, 3, 3]
    )
    checks["j5_local_commutator_order_cycle"] = (
        loc[5]["order"] == 3
        and loc[5]["cycle_type"] == [1, 1, 1, 1, 1, 1, 3]
    )
    checks["j3_local_commutator_order5"] = (
        loc[3]["order"] == 5 and loc[3]["cycle_type"] == [1, 1, 5]
    )

    # Nontrivial Y^L condition exactly odd prime powers (tested j<=61).
    ar = [r for r in g["arithmetic_table_j2_61"] if r["j"] <= 61]
    checks["nontriv_iff_odd_prime_power"] = all(
        r["Y_split_nontrivial"] == (r["prime_power"] is True)
        for r in ar
    )
    checks["L_formula_matches_B30_j2_8"] = all(
        {r["j"]: r["L"] for r in ar}[j] == row["ord_Y_lower"]
        for row in b30["arithmetic_table"]
        for j in [row["j"]]
    )
    checks["j7_alpha_beats_base_M"] = (
        next(r for r in ar if r["j"] == 7)["split_word_length"] == 632
        and 632 < 729
        and next(r for r in ar if r["j"] == 7)["alpha_shorter_than_M"]
    )
    checks["Y_power_improves_full_kernel_upper"] = (
        small[3]["L"] == 5
        and small[5]["L"] == 35
        and next(r for r in ar if r["j"] == 7)["L"] == 315
        and all(r["g_upper"] == r["L"] for r in ar
                if r["Y_split_nontrivial"])
    )

    # Template product contribution sums at sample radii are o(R) empirically.
    tb = g["template_product_bounds"]
    checks["template_upper_ratios_decreasing"] = all(
        tb[i]["sum_upper_over_R"] <= tb[i - 1]["sum_upper_over_R"]
        for i in range(1, len(tb))
    )
    checks["template_upper_below_R_at_samples"] = all(
        row["sum_upper_log"] < row["R"] for row in tb
    )
    # Lower count never exceeds the template upper bound.
    checks["template_lower_le_upper"] = all(
        row["sum_lower_log"] <= row["sum_upper_log"] + 1e-9 for row in tb
    )

    # Bounds consistency
    checks["B13_consistency"] = all(
        r["consistent"] for r in b["B13_consistency"]
    )
    checks["D_f_known_consistency"] = bool(
        b["D_f_known_check"]["consistent_with_known_gt4"])
    root_rows = b["root_table"]
    checks["prime_power_root_below_3"] = all(
        r["L_root"] < 3.0 for r in root_rows
    )
    checks["prime_power_root_trend_to_e"] = (
        root_rows[-1]["L_root"] > root_rows[0]["L_root"]
        and root_rows[-1]["L_root"] < 2.65
    )

    out = dict(
        source="routeB31_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
    )
    (ROOT / "output" / "routeB31_audit.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
