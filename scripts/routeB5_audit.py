#!/usr/bin/env python3
"""Route B5 adversarial audit checks over the exact B5 outputs and B4 rows.

Verifies:
  * M_global <= max quotient-class ball mass at every computed row/level;
  * composite point-fiber N_{D->1} <= product of per-step point-fiber maxima;
  * shell identities and RB29 bounds;
  * odometer/endpoint witness flags;
  * free-product fiber growth diagnostics.

Writes output/routeB5_audit.json.  Lightweight, no group enumeration.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    b5 = json.loads((ROOT / "output/routeB5_tower_metrics.json").read_text())
    b4 = {
        "alternating": json.loads((ROOT / "output/routeB4_tower_structure.json").read_text()),
        "fixed5": json.loads((ROOT / "output/routeB4_fixed_degree_tower.json").read_text()),
    }
    short = json.loads((ROOT / "output/routeB5_short_conjugator.json").read_text())

    checks = []
    all_ok = True

    # 1. M <= max class ball mass and internal consistency.
    for model in ("alternating", "fixed5"):
        for D in ("2", "3", "4"):
            rec = b5["models"][model][D]
            for row in rec["rows"]:
                for j, lev in row["levels"].items():
                    ok = lev["M_global"] <= lev["max_class_ball_mass"]
                    if not ok:
                        all_ok = False
                    checks.append(dict(
                        kind="M_le_class_mass", model=model, D=int(D), R=row["R"],
                        level=int(j), ok=ok, M=lev["M_global"],
                        class_mass=lev["max_class_ball_mass"],
                    ))

    # 2. Composite N_{D->1} <= product of immediate-step N_i from B4.
    comparisons = []
    for model in ("alternating", "fixed5"):
        depths = b4[model]["depths"]
        b5depths = b5["models"][model]
        for R in range(0, 11):
            prod = 1
            okrow = True
            for d in (2, 3, 4):
                rows = {r["R"]: r for r in depths[str(d)]["rows"]}
                if R not in rows:
                    okrow = False
                    break
                prod *= rows[R]["max_point_fiber_N"]
            if not okrow:
                continue
            # composite projection W_4 -> W_1 from the D=4 B5 row
            rows5 = {r["R"]: r for r in b5depths["4"]["rows"]}
            if R not in rows5:
                continue
            Ncomp = rows5[R]["levels"]["1"]["N_point_composite"]
            Mglobal = rows5[R]["levels"]["1"]["M_global"]
            ok = Ncomp <= prod
            if not ok:
                all_ok = False
            comparisons.append(dict(
                model=model, R=R, prod_step_N=prod,
                composite_N_W4_W1=Ncomp,
                overcount_factor=(prod / Ncomp if Ncomp else None),
                M_global_W4_W1=Mglobal, ok=ok,
            ))

    # 3. Shell checks.
    shell_checks = []
    for model in ("alternating", "fixed5"):
        for D in ("2", "3", "4"):
            for sh in b5["models"][model][D]["shells"]:
                ok = (sh["identity_checks"]["A_new_plus_A_split_eq_Delta_f"]
                      and sh["identity_checks"]["A_new_ge_Delta_Q"]
                      and sh["A_new"] <= sh["RB29_upper_A_new"]
                      and sh["A_split"] >= sh["RB29_lower_A_split"])
                if not ok:
                    all_ok = False
                shell_checks.append(dict(
                    model=model, D=int(D), R0=sh["R0"], ok=ok,
                    Delta_f=sh["old_f"] * 0 + (sh["new_f"]),
                    A_new=sh["A_new"], A_split=sh["A_split"],
                ))

    # 4. Odometer positive-density zero A_split check.
    odo_ok = all((r["A_split"] == 0 and r["Delta_Q"] == 4 and
                  r["Delta_f"] == 4 and r["global_M"] == 1 and
                  r["composite_point_fiber_N"] == 1)
                 for r in short["odometer_diagonal"] if r["A_split"] is not None)
    all_ok = all_ok and odo_ok

    # 5. Witness flags.
    wit_ok = (short["long_conjugator_W3"]["ball_free_through_8"]
              and short["long_conjugator_W3"]["gap_IsConjugate_X_Xinv"]
              and short["long_conjugator_W3"]["none_up_to_checked"]
              and short["long_conjugator_W4"]["ball_free_through_8"]
              and short["long_conjugator_W4"]["invariant_X_equals_invariant_Xi"]
              and short["long_conjugator_W4"]["none_up_to_checked"])
    all_ok = all_ok and wit_ok

    fp = short["free_product_C2_C2_C2"]["rows"]
    out = dict(
        source="routeB5_audit",
        all_checks_ok=all_ok,
        count_M_checks=len(checks),
        count_composite_N_checks=len(comparisons),
        count_shell_checks=len(shell_checks),
        composite_N_comparisons=comparisons,
        odometer_ok=odo_ok,
        witness_flags_ok=wit_ok,
        free_product_summary={
            str(r["R"]): {k: r[k] for k in
                          ("ball", "classes", "max_fiber", "mass_le_4R")}
            for r in fp if r["R"] in (8, 10, 12)
        },
    )
    p = ROOT / "output/routeB5_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not all_ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
