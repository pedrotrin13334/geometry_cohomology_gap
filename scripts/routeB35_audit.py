#!/usr/bin/env python3
"""Independent checks over routeB35 outputs."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB35_small_h_sector import L_yminus1


def load(name):
    return json.loads((ROOT / "output" / name).read_text())


def main():
    ks = load("routeB35_kernel_structure.json")
    sh = load("routeB35_small_h_sector.json")
    sd = load("routeB35_shell_df.json")
    lx = load("routeB35_large_x_audit.json")
    b34 = load("routeB34_girth_structure.json")

    checks = {}
    c = ks["mod5_residue_census"]
    checks["h3_W2_zero"] = (c["3"]["W2_identity_given_W1"] == 0)
    checks["h5_W2_zero"] = (c["5"]["W2_identity_given_W1"] == 0)
    checks["h3_W1_count_80"] = (c["3"]["W1_identity"] == 80)
    checks["h5_W1_count_8320"] = (c["5"]["W1_identity"] == 8320)
    checks["h4_W2_count_190"] = (c["4"]["W2_identity_given_W1"] == 190)
    checks["h6_W2_count_4420"] = (c["6"]["W2_identity_given_W1"] == 4420)
    checks["h3_reduced_scan"] = (
        ks["h3_exhaustive_reduced_scan"]["reduced_h3_words"] == 4939666
        and ks["h3_exhaustive_reduced_scan"]["pass_W2"] == 0)
    h4m = ks["h4_W3_minimal"]
    checks["h4_min_len_39"] = (h4m["minimal_W3_trivial_length"] == 39)
    checks["h4_witness_ff5"] = (h4m["example_first_failure"] == 5)
    checks["h4_min_exceeds_g4_range"] = (
        h4m["minimal_W3_trivial_length"] > 26)
    checks["h4_min_exceeds_g5_range"] = (
        h4m["minimal_W3_trivial_length"] > 34)

    checks["local_h2_lemma_ok"] = bool(sh["local_h2_lemma_check"]["all_ok"])
    # Consistency of h=2 length bound with B34 witnesses:
    # level 3 witness length 7 >= L_2 + 2 = 7; level 5 length 37 >= L_4 + 2 = 37.
    checks["h2_witness_level3_bound"] = (7 >= L_yminus1(3) + 2)
    checks["h2_witness_level5_bound"] = (37 >= L_yminus1(5) + 2)
    rows = sh["sector_table"]["rows"]
    checks["sector_ratio_decays"] = all(
        rows[i]["total_over_T"] > rows[i + 1]["total_over_T"]
        for i in range(len(rows) - 1))
    checks["sector_bound_below_1"] = all(
        r["total_over_T"] < 1.0 for r in rows)
    checks["sector_bound_asymptotic"] = all(
        r["total_over_T"] <= max(1e-8, 10.0 * r["logT_sq_over_T"])
        for r in rows)

    diag = sd["diagnostics"]
    checks["class_split_R8"] = bool(
        diag["class_counts_R8"]["splitting_W3_to_W4"]
        and diag["class_counts_R8"]["f_W3"] == 913
        and diag["class_counts_R8"]["f_W4"] == 1107)
    checks["D_delta_R8_is_3"] = (diag["D_delta_R8"] == 3)
    checks["naive_girth_bound_false"] = bool(
        diag["naive_girth_bound_false"]["class_count_increases_at_depth_4"]
        and diag["naive_girth_bound_false"]["g4_exceeds_2R"])
    checks["conditional_label"] = (
        sd["conditional_short_conjugator"]["label"]
        == "PROVED UNDER HYPOTHESIS")
    checks["lamplighter_ratio_one"] = bool(
        sd["shell_diagnostics"]["lamplighter_all_diagonal_ratios_one"])

    s = lx["dp_summary"]
    checks["dp_total_14"] = (s["total_reduced"] == 6377292)
    checks["dp_h_le3_matches_b34"] = (
        s["by_h"]["0"] + s["by_h"]["1"] + s["by_h"]["2"] + s["by_h"]["3"]
        == 2 + 104 + 2216 + 25064)
    checks["dp_e0_matches_b34"] = (s["y_exp_zero_total"] == 667058)
    checks["large_x_dominance"] = (
        s["fraction_h_ge_4"] > 0.99
        and s["y_exp_zero_fraction_with_h_ge_4"] > 0.99)

    # B34 cross-check of h=2 witnesses existing in stored output
    h2best = b34["h2_search"]["shortest_by_level"]
    checks["b34_h2_level5_len37"] = (
        h2best["5"]["shortest_length"] == 37)
    checks["b34_no_h2_level4_le48"] = ("4" not in h2best)

    checks["all_checks_ok"] = all(bool(v) for v in checks.values())
    out = dict(source="routeB35_audit", checks=checks,
               all_checks_ok=checks["all_checks_ok"])
    (ROOT / "output" / "routeB35_audit.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
