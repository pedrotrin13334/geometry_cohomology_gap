#!/usr/bin/env python3
"""Route B10 shell-increment recurrence from B5/B7/B9 exact data.

For target alternating shells R0=2D -> R0+2:
    Delta f_D = Delta f_{D-1} + E_lift + M1 + M2,
where E_lift = M3 - Delta f_{D-1} >= 0 (extra top classes over new quotient
classes), M1 = new lifts over old quotient points, M2 = quotient-class
enlargement.  For D=2 the quotient A5 is class-saturated so Delta f_1=0.
Also records W4 absorption decomposition from B9.

Writes output/routeB10_shell_recurrence.json.  Lightweight.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    b5 = load("output/routeB5_tower_metrics.json")
    b7 = load("output/routeB7_shell_mechanisms.json")
    absorp = load("output/routeB9_m2_absorption.json")

    def b5_shell(D, R0):
        for s in b5["models"]["alternating"][str(D)]["shells"]:
            if s["R0"] == R0:
                return s
        return None

    rows = []
    for D in (2, 3, 4):
        R0 = 2 * D
        sh = b7["depths"][str(D)]["shells"][-1]
        assert sh["R0"] == R0
        delta_D = sh["Delta_f"]
        delta_Q = 0 if D == 2 else b5_shell(D - 1, R0)["new_f"]
        # For D-1 shell at the same R0, new_f is the quotient increment.
        E_lift = sh["M3_new_quotient_class"] - delta_Q
        M1 = sh["M1_new_lift_over_old_quotient_point"]
        M2 = sh["M2_quotient_class_enlargement"]
        S = delta_D - delta_Q
        rows.append(dict(
            D=D, R0=R0, R1=R0 + 2,
            Delta_f_D=delta_D,
            Delta_f_Q=delta_Q,
            E_lift=E_lift,
            M1=M1,
            M2=M2,
            S_D=delta_D - delta_Q,
            check=(delta_Q + E_lift + M1 + M2 == delta_D),
            f_old=sh["old_f"],
            S_over_f_old=S / sh["old_f"],
        ))

    # Absorption fractions at W4.
    r_old = absorp["r_old_new_quotient_points_in_old_classes"]
    U = absorp["U_absorbed_into_old_top_classes"]
    surv = absorp["sum_M2_fiber_sizes"]
    rows[-1]["absorption_W4"] = dict(
        r_old=r_old, U=U, surviving=surv,
        absorbed_fraction=U / r_old,
        survival_fraction=surv / r_old,
        refinement_factor_M2=absorp["M2"] / surv,
        average_M2_fiber=absorp["M2_average_fiber"],
        average_M3_fiber=absorp["r_new_new_quotient_points_in_new_classes"]
                           / absorp["M3"],
    )

    out = dict(
        source="routeB10_shell_recurrence",
        recurrence="Delta_f_D = Delta_f_{D-1} + (M3-Delta_f_Q) + M1 + M2",
        rows=rows,
        all_checks_pass=all(r["check"] for r in rows),
    )
    p = ROOT / "output/routeB10_shell_recurrence.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
