#!/usr/bin/env python3
"""Route B11 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    ti = load("output/routeB11_TI_proof.json")
    cen = load("output/routeB11_centralizer_extras.json")
    rec = load("output/routeB10_shell_recurrence.json")
    check10 = load("output/routeB10_audit.json")

    checks = {}
    checks["TI_constructed_points_match_actual_D3_100"] = ti[
        "all_constructed_points_match_actual_suffix_preimages"]
    checks["TI_sections_free_D3_100"] = ti["all_sections_free_trivial"]
    checks["TI_schedules_stable_D4_100"] = ti["all_token_schedules_stable_vs_D4"]

    checks["V_commutes_X_W3_6"] = all(cen["V_commutes_X_by_D"].values())
    checks["W_commutes_X_D3_6"] = all(cen["W_commutes_X_by_D"].values())
    checks["W_V_noncommute_W2"] = not cen["W_and_V_commute_in_W2"]
    checks["XW_not_exhaust_R12"] = (
        cen["W2_commuters_R12_in_X_W"] < cen["W2_commuters_R12"])
    checks["XWV_covers_25_of_27_R12"] = (
        cen["W2_commuters_R12_in_X_W_V"] == 25
        and cen["W2_commuters_R12"] == 27)
    checks["B10_shell_recurrence_still_checked"] = all(
        r["check"] for r in rec["rows"])
    checks["B10_audit_all_ok"] = check10["all_checks_ok"]

    out = dict(
        source="routeB11_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        TI_selected=ti["selected_rows"],
        centralizer={
            "W2_commuter_counts_by_R": cen["W2_commuter_counts_by_R"],
            "subgroup_size_X_W": cen["subgroup_size_X_W"],
            "subgroup_size_X_W_V": cen["subgroup_size_X_W_V"],
            "W2_commuters_R12": cen["W2_commuters_R12"],
            "inside_X_W": cen["W2_commuters_R12_in_X_W"],
            "inside_X_W_V": cen["W2_commuters_R12_in_X_W_V"],
            "outside_X_W_V": cen["outside_X_W_V_R12"],
        },
        shell_recurrence_rows=[
            {k: r[k] for k in
             ("D", "R0", "Delta_f_D", "Delta_f_Q", "E_lift", "M1", "M2", "S_D")}
            for r in rec["rows"]
        ],
    )
    p = ROOT / "output/routeB11_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
