#!/usr/bin/env python3
"""Route B10 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    sec = load("output/routeB10_section_induction.json")
    rec = load("output/routeB10_shell_recurrence.json")
    cen = load("output/routeB9_centralizer_structure.json")
    b5 = load("output/routeB5_tower_metrics.json")
    b4 = {
        "alternating": load("output/routeB4_tower_structure.json"),
        "fixed5": load("output/routeB4_fixed_degree_tower.json"),
    }
    checks = {}

    checks["section_induction_D2_30_all_free_trivial"] = sec[
        "all_sections_free_trivial_to_Dmax"]
    checks["section_special_points_stabilize_5_from_D3"] = all(
        r["num_special_points"] == 5 for r in sec["depths"] if r["D"] >= 3)
    checks["section_token_schedules_stable_D4_D30"] = sec[
        "all_token_schedules_stable_from_D4_to_Dmax"]

    checks["centralizer_W_checks_D1_6"] = all(
        cen["depths"][str(D)]["commutes_with_X"] for D in range(1, 7))
    checks["centralizer_truncated_equality_W2_W3"] = all(
        cen["depths"][str(D)]["commuter_set_equals_truncated"]
        for D in (2, 3))

    checks["shell_recurrence_checks"] = rec["all_checks_pass"]

    # Corrected composite point-fiber sandwich:
    # N_{D-1,D-2} <= N_{D,D-2} <= N_{D,D-1} * N_{D-1,D-2}.
    sandwich_rows = []
    sandwich_ok = True
    for model in ("alternating", "fixed5"):
        for D in (3, 4):
            rows5 = {r["R"]: r for r in b5["models"][model][str(D)]["rows"]}
            for R in (4, 6, 8, 10):
                if R not in rows5:
                    continue
                row = rows5[R]
                # composite N_{D,D-2}: quotient level j=D-2
                comp = row["levels"][str(D - 2)]["N_point_composite"]
                # immediate N_{D,D-1}: level D-1 from B4 depth D
                n_first = {r["R"]: r for r in b4[model]["depths"][str(D)]["rows"]}[R]["max_point_fiber_N"]
                # immediate N_{D-1,D-2}: B4 depth D-1 at same R
                n_second = {r["R"]: r for r in b4[model]["depths"][str(D - 1)]["rows"]}[R]["max_point_fiber_N"]
                ok = (n_second <= comp <= n_first * n_second)
                sandwich_ok = sandwich_ok and ok
                sandwich_rows.append(dict(
                    model=model, D=D, R=R,
                    N_Dplus1_Dminus2=n_second, N_composite=comp,
                    N_first=n_first, product=n_first * n_second,
                    min_bound=n_first * 0 + n_second, ok=ok,
                ))
    checks["corrected_composite_sandwich"] = sandwich_ok

    # Record explicit refutation of the B9 min claim: alt D=3, j=1, R=10.
    r3 = {r["R"]: r for r in b5["models"]["alternating"]["3"]["rows"]}[10]
    comp_W3_W1 = r3["levels"]["1"]["N_point_composite"]
    n31 = {r["R"]: r for r in b4["alternating"]["depths"]["3"]["rows"]}[10]["max_point_fiber_N"]
    n21 = {r["R"]: r for r in b4["alternating"]["depths"]["2"]["rows"]}[10]["max_point_fiber_N"]
    checks["B9_min_claim_explicitly_false"] = (
        comp_W3_W1 > min(n31, n21) and n21 <= comp_W3_W1 <= n31 * n21)

    out = dict(
        source="routeB10_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        min_claim_witness=dict(
            model="alternating", D=3, quotient_level=1, R=10,
            N_first_step=n31, N_second_step=n21,
            min_of_steps=min(n31, n21), composite_N=comp_W3_W1,
            product_upper=n31 * n21,
        ),
        corrected_sandwich_rows=sandwich_rows,
        section_summary=dict(
            Dmax=sec["Dmax"],
            num_depths=len(sec["depths"]),
            special_counts={str(r["D"]): r["num_special_points"]
                            for r in sec["depths"] if r["D"] in (2, 3, 4, 5, 30)},
        ),
        shell_recurrence=[
            {k: r[k] for k in ("D", "Delta_f_D", "Delta_f_Q", "E_lift", "M1", "M2", "S_D")}
            for r in rec["rows"]
        ],
    )
    p = ROOT / "output/routeB10_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
