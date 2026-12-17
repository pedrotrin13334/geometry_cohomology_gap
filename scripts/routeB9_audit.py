#!/usr/bin/env python3
"""Route B9 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    cen = load("output/routeB9_centralizer_structure.json")
    absorp = load("output/routeB9_m2_absorption.json")
    lamp = load("output/routeB9_lamplighter_fibers.json")
    b7 = load("output/routeB7_shell_mechanisms.json")

    checks = {}
    cen_ok = True
    for D in range(1, 7):
        rec = cen["depths"][str(D)]
        cen_ok = cen_ok and rec["commutes_with_X"]
        if D >= 2:
            cen_ok = cen_ok and (not rec["is_identity"])
            cen_ok = cen_ok and (rec["W_equals_X_power"] is None)
    checks["centralizer_W_universal_checks_D1_6"] = cen_ok

    trunc_ok = all(
        cen["depths"][str(D)]["commuter_set_equals_truncated"]
        for D in (2, 3)
    )
    checks["centralizer_ball_equals_truncated_X_W_at_R10"] = trunc_ok

    checks["absorption_identities"] = all(absorp["identities"].values())
    # Match B7 D4 target shell numbers.
    b7d4 = b7["depths"]["4"]["shells"][-1]
    match_ok = (
        absorp["M1"] == b7d4["M1_new_lift_over_old_quotient_point"]
        and absorp["M2"] == b7d4["M2_quotient_class_enlargement"]
        and absorp["M3"] == b7d4["M3_new_quotient_class"]
        and absorp["r_old_new_quotient_points_in_old_classes"]
        == b7d4["new_quotient_points_old_class"]
    )
    checks["absorption_matches_B7_W4_target"] = match_ok

    lamp_ok = all(rec["rows"][-1]["N_glob"] <= 8 for rec in lamp["runs"])
    checks["lamplighter_two_level_fibers_small_in_window"] = lamp_ok

    out = dict(
        source="routeB9_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        absorption_summary={
            k: absorp[k] for k in
            ("r_old_new_quotient_points_in_old_classes",
             "sum_M2_fiber_sizes", "U_absorbed_into_old_top_classes",
             "M2", "M2_average_fiber", "M2_max_fiber")
        },
        centralizer_summary={
            D: {k: cen["depths"][D][k] for k in
                ("commutes_with_X", "is_identity",
                 "centralizer_set_count_ball10",
                 "truncated_XaWb_count") if k in cen["depths"][D]}
            for D in ("2", "3", "4", "5", "6")
        },
        lamplighter_final_N={
            str(rec["n"]): rec["rows"][-1]["N_glob"] for rec in lamp["runs"]
        },
    )
    p = ROOT / "output/routeB9_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
