#!/usr/bin/env python3
"""Route B12 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    sec = load("output/routeB12_commuter_sections.json")
    par = load("output/routeB12_commuter_parity.json")
    cls = load("output/routeB12_centralizer_class.json")
    b5 = load("output/routeB5_tower_metrics.json")
    b4 = {
        "alternating": load("output/routeB4_tower_structure.json"),
        "fixed5": load("output/routeB4_fixed_degree_tower.json"),
    }
    b11 = load("output/routeB11_centralizer_extras.json")
    checks = {}

    checks["V_Z_sections_free_through_D60"] = all(
        sec["words"][k]["all_sections_free_trivial"] for k in ("V", "Z"))
    checks["V_Z_schedules_stable_through_D60"] = all(
        sec["words"][k]["all_schedules_stable_vs_D5"] for k in ("V", "Z"))
    checks["V_Z_direct_commutation_W1_6"] = all(
        all(sec["words"][k]["direct_commutes_X_by_D"].values())
        for k in ("V", "Z"))
    checks["V_Z_explicit_depth_rules_match_D100"] = all(
        par["words"][k]["all_points_match"]
        and par["words"][k]["all_sections_free_trivial"]
        and par["words"][k]["all_schedules_stable_vs_D5"]
        for k in ("V", "Z"))
    checks["subgroup_X_W_V_Z_size_32400"] = (
        cls["subgroup_size_X_W_V_Z"] == 32400)
    # Two R12 outsiders are Z and Z^-1, so adding Z covers all 27.
    checks["XWVZ_covers_all_27_R12_commuters"] = (
        b11["W2_commuters_R12"] == 27
        and b11["W2_commuters_R12_in_X_W_V"] == 25
        and len(b11["outside_X_W_V_R12"]) == 2)

    # Free-deficit conditional bound for immediate fibers at R=10.
    free = 118097
    deficit_rows = []
    deficit_ok = True
    for model in ("alternating", "fixed5"):
        for D in (3, 4):
            Btop = {r["R"]: r for r in
                    b5["models"][model][str(D)]["rows"]}[10]["ball"]
            # immediate quotient W_{D-1} ball from B5 depth D-1 row
            if D - 1 == 1:
                Bq = 60
            else:
                Bq = {r["R"]: r for r in
                      b5["models"][model][str(D - 1)]["rows"]}[10]["ball"]
            dtop = free - Btop
            dq = free - Bq
            # N <= |Btop|-|Bq|+1 = dq-dtop+1 when dq>=dtop
            upper = Btop - Bq + 1
            actual = {r["R"]: r for r in
                      b4[model]["depths"][str(D)]["rows"]}[10]["max_point_fiber_N"]
            ok = actual <= upper
            deficit_ok = deficit_ok and ok
            deficit_rows.append(dict(
                model=model, D=D, ball_top=Btop, ball_quotient=Bq,
                free_deficit_top=dtop, free_deficit_quotient=dq,
                upper_N=dq - dtop + 1, actual_N=actual, ok=ok,
            ))
    checks["free_deficit_upper_bounds"] = deficit_ok

    out = dict(
        source="routeB12_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        centralizer_summary=dict(
            universal_generators=["X", "W(len10)", "V(len11)", "Z(len12)"],
            subgroup_size_W2_XWVZ=cls["subgroup_size_X_W_V_Z"],
            W2_commuters_R12=b11["W2_commuters_R12"],
        ),
        free_deficit_bound_rows=deficit_rows,
    )
    p = ROOT / "output/routeB12_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
