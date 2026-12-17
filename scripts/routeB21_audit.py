#!/usr/bin/env python3
"""Route B21 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    lift = load("output/routeB21_lift_D4.json")
    corr = load("output/routeB21_commutator_correction.json")
    k2 = load("output/routeB21_K2_ball.json")
    b20 = load("output/routeB20_commutator.json")
    checks = {}
    checks["D4_surjectivity_all_generators_lift"] = (
        lift["gap_generator_count"] == 128
        and lift["pass_count"] == 128
        and lift["fail_count"] == 0
        and lift["surjective_D4"] is True)
    checks["corrected_commutator_products"] = bool(
        corr["all_product_checks"])
    checks["corrected_D2_D3_match_GAP"] = (
        corr["D2_matches"] is True and corr["D3_matches"] is True)
    rows = {r["D"]: r for r in corr["rows"]}
    checks["D2_image_corrected_5184000"] = (
        rows[2]["commutator_image_size"] == 5184000)
    checks["D4_predicted_C_digits_531"] = (
        rows[4]["predicted_C_digits"] == 531)
    checks["B20_cycle_values_preserved"] = (
        [x["c"] for x in b20["cycle_values_D1_6"]]
        == [3, 16, 110, 878, 7900, 78998])
    counts = k2["K2alpha_ball_counts"]
    checks["K2_ball_counts"] = (
        counts.get("0") == 1
        and counts.get("3") == 3
        and counts.get("10") == 5
        and counts.get("12") == 7)

    out = dict(
        source="routeB21_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        D4_lift_summary={
            k: lift[k] for k in
            ("gap_generator_count", "pass_count", "fail_count",
             "surjective_D4")
        },
        corrected_formula_summary=[
            {k: r[k] for k in
             ("D", "m", "N_lower", "c_lower",
              "K_fixed_size_digits", "commutator_image_size_digits",
              "predicted_C_digits")}
            for r in corr["rows"]
        ],
        K2_ball=counts,
    )
    p = ROOT / "output/routeB21_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
