#!/usr/bin/env python3
"""Route B34 audit: reload all B34 outputs and verify consistency flags."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"


def main():
    ps = json.loads((OUT / "routeB34_rb118_product_sum.json").read_text())
    gs = json.loads((OUT / "routeB34_girth_structure.json").read_text())
    ak = json.loads((OUT / "routeB34_arbitrary_k_audit.json").read_text())

    checks = {}

    # --- Priority 1 ---
    cc = ps["b33_cross_checks"]
    checks["rb118_b33_cross_checks_all"] = all(
        all(bool(v[k]) for k in
            ("total_match", "reached_match", "maxdist_match",
             "radius_samples_match"))
        for v in cc.values())
    checks["rb118_geometry_formula_all"] = all(
        row["formula_match"] for row in ps["geometry_formula_rows"])
    samples = ps["sample_product_sums"]
    checks["rb118_upper_dominates_lower"] = all(
        row["upper_expression_sum"] >= row["lb_sum"] for row in samples)
    checks["rb118_upper_over_R_decreasing"] = all(
        samples[i]["upper_over_R"] >= samples[i + 1]["upper_over_R"]
        for i in range(len(samples) - 1))
    checks["rb118_lower_over_R_decreasing"] = all(
        samples[i]["lb_sum_over_R"] >= samples[i + 1]["lb_sum_over_R"]
        for i in range(len(samples) - 1))
    checks["rb118_asymptotic_ratio_small"] = (
        samples[-1]["upper_over_R"] < 0.01
        and samples[-1]["lb_sum_over_R"] < 0.01)
    checks["rb118_below_beta_half"] = all(
        row["upper_over_R"] < row["beta_over_2_free_upper"]
        for row in samples)
    checks["rb118_far_below_rb114_packing"] = all(
        row["upper_expression_sum"] < row["rb114_packing_log"]
        for row in samples)

    # --- Priority 2 ---
    checks["improved_stability_all_ok"] = bool(
        gs["improved_stability"]["all_ok"])
    checks["improved_stability_pairs_positive"] = (
        gs["improved_stability"]["pair_comparisons"] > 100000)
    cross_rows = gs["cross_parity"]["by_length"]
    checks["cross_parity_absent_le_7"] = all(
        cross_rows[str(L)]["count"] == 0 for L in range(1, 8))
    checks["cross_parity_first_at_8"] = (
        cross_rows["8"]["count"] > 0)
    bfs = gs["exact_depth_bfs"]
    checks["exact_depth_old_bound_ok"] = bool(bfs["old_bound_ok"])
    checks["exact_depth_values_unchanged"] = (
        bfs["min_length_by_exact_last_depth"] == {
            "0": 1, "1": 1, "2": 2, "3": 4, "4": 7, "5": 14,
            "6": 12, "8": 26})
    checks["exact_depth_7_absent_le_30"] = not bfs["depth7_attained"]
    h2 = gs["h2_search"]
    checks["h2_level5_length37"] = (
        h2["shortest_by_level"].get("5", {}).get("shortest_length") == 37)
    checks["h2_no_level4_or6_le_48"] = not h2["level4_or6_within_max_len"]
    wit = gs["h2_witness"]
    checks["h2_witness_checks"] = bool(
        wit["first_failure_through_10"] == 5
        and wit["length"] == 37
        and wit["identity_in_A5_A6_A7_A8"])

    # --- Priority 3 ---
    dpc = ak["dp_checks"]
    checks["dp_total_formula_ok"] = bool(
        dpc["expected_total_formula_match"])
    checks["dp_rb100_ratio_matches"] = abs(
        dpc["y_exp_zero_fraction_at_14"] - 0.10459894) < 1e-6
    bounds = ak["small_x_bound_rows"]
    checks["small_x_log_over_R_decreasing"] = all(
        bounds[i]["log_bound_over_R"] >= bounds[i + 1]["log_bound_over_R"]
        for i in range(len(bounds) - 1))
    checks["small_x_asymptotic_ratio_small"] = (
        bounds[-1]["log_bound_over_R"] < 0.02)
    checks["lamplighter_ratio_one"] = bool(
        ak["lamplighter_ratio_one"])

    ok = all(checks.values())
    out = dict(
        source="routeB34_audit",
        checks=checks,
        all_checks_ok=ok,
    )
    (OUT / "routeB34_audit.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
