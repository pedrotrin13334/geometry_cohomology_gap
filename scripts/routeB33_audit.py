#!/usr/bin/env python3
"""Route B33 audit: reload all B33 outputs and verify consistency flags."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"


def main():
    ff = json.loads((OUT / "routeB33_first_failure_bound.json").read_text())
    cj = json.loads((OUT / "routeB33_conjugate_family.json").read_text())
    sh = json.loads((OUT / "routeB33_shell.json").read_text())

    checks = {}

    checks["stability_all_ok"] = bool(ff["stability"]["all_ok"])
    checks["stability_pairs_positive"] = (
        ff["stability"]["pair_comparisons"] > 1000)

    exact = ff["exact_depth_bfs"]
    checks["exact_depth_bound_ok"] = bool(
        exact["lower_bound_m_ge_d_minus_1_over_2"])
    obs = {int(k): v for k, v in
           exact["min_length_by_exact_last_depth"].items()}
    checks["exact_depth_recompute_bound"] = all(
        r >= (d - 1) / 2 for d, r in obs.items() if d >= 1)
    checks["exact_depth_has_expected_small_values"] = all(
        obs.get(d) is not None for d in [1, 2, 3, 4, 5, 6])

    checks["singleton_ok"] = bool(
        ff["singleton_mask"]["computational_check"]["nonidentity_in_all_Am"])
    checks["short_word_laws_zero_len_le_6"] = (
        ff["short_word_first_failure_scan"]["label_candidates"] == 0)
    checks["r0_trivial_through_76"] = (
        ff["r0_first_failure_through_76"] is None)
    checks["b32_flags_all"] = all(
        ff["b32_relator_certificate"].values())

    # conjugate family checks
    levels = cj["levels"]
    checks["conjugate_levels_present"] = all(
        str(j) in levels for j in [3, 5, 7])
    checks["conjugate_all_fixed_reached"] = all(
        v["reached_fixed"] == v["total_fixed"] for v in levels.values())
    checks["conjugate_counts_monotone"] = True
    for v in levels.values():
        rows = v["fixed_counts_by_radius"]
        vals = [r["fixed_within_r"] for r in rows]
        if any(vals[i] > vals[i + 1] for i in range(len(vals) - 1)):
            checks["conjugate_counts_monotone"] = False
    checks["j7_fixed_counts_large"] = (
        levels["7"]["reached_fixed"] >= 60000
        and levels["7"]["total_fixed"] == 60480)
    checks["j5_exact_conjugate_ok"] = bool(
        cj["exact_j5_verification"].get("seed_ok")
        and cj["exact_j5_verification"].get("conjugate_ok")
        and cj["exact_j5_verification"].get("path_ok"))
    checks["j5_exact_support_distinct"] = bool(
        cj["exact_j5_verification"]["seed_support_block"]
        != cj["exact_j5_verification"]["conjugate_support_block"])

    checks["lamplighter_all_saturated_ratio_one"] = bool(
        sh["all_lamplighter_diagonals_saturated_ratio_one"])

    ok = all(checks.values())
    out = dict(
        source="routeB33_audit",
        checks=checks,
        all_checks_ok=ok,
    )
    (OUT / "routeB33_audit.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
