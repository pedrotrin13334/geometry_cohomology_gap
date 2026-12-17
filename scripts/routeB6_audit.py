#!/usr/bin/env python3
"""Route B6 consolidated audit checks (lightweight; reads B6 outputs)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    sc = load("output/routeB6_shell_conjugacy.json")
    gb = load("output/routeB6_global_bounds.json")
    b5 = load("output/routeB5_tower_metrics.json")

    checks = []

    # Free and free-product shells must all grow in the computed window.
    free_shells = sc["free_F2_shells_to8"]
    free_ok = all(v["ratio"] > 1 for v in free_shells.values())
    c2_shells = sc["C2_C2_C2_shells_to12"]
    c2_ok = all(v["ratio"] > 1 for v in c2_shells.values())
    checks.append(("free_F2_shells_increase", free_ok))
    checks.append(("C2_C2_C2_shells_increase", c2_ok))

    # Actual tower free-conjugacy failure from radius 1.
    tower_ok = True
    for D in ("3", "4"):
        rec = sc["towers"][D]
        ok = (rec["first_radius_invariant_count_differs_from_free"] == 1
              and rec["radius1_generator_class_groups"] == [["X", "Xi"], ["Y"], ["Yi"]]
              and rec["merged_ball_mass_at_Rmax"] > 0)
        tower_ok = tower_ok and ok
    checks.append(("tower_free_conjugacy_fails_R1_and_merges_mass", tower_ok))

    # Global M / class mass bounds.
    checks.append(("global_bound_checks", gb["all_bound_checks_pass"]))

    # Odometer from B5 must have A_split=0 at diagonal shells.
    sh = load("output/routeB5_short_conjugator.json")
    odo_ok = all(r["A_split"] == 0 for r in sh["odometer_diagonal"] if r["A_split"] is not None)
    checks.append(("odometer_A_split_zero", odo_ok))

    # B5 shell identities still available.
    all_shells = []
    for model in ("alternating", "fixed5"):
        for D in ("2", "3", "4"):
            all_shells.extend(b5["models"][model][D]["shells"])
    shell_ok = all(s["identity_checks"]["A_new_plus_A_split_eq_Delta_f"]
                   and s["identity_checks"]["A_new_ge_Delta_Q"] for s in all_shells)
    checks.append(("b5_shell_identities", shell_ok))

    out = dict(
        source="routeB6_audit",
        all_checks_ok=all(ok for _, ok in checks),
        checks=dict(checks),
        tower_merge_summary={
            D: {
                "first_diverge_R": sc["towers"][D]["first_radius_invariant_count_differs_from_free"],
                "merged_fraction_R8": sc["towers"][D]["merged_ball_fraction_at_Rmax"],
                "radius1_groups": sc["towers"][D]["radius1_generator_class_groups"],
            } for D in ("3", "4")
        },
        free_shell_ratios={k: v["ratio"] for k, v in free_shells.items()},
        c2_shell_ratios={k: v["ratio"] for k, v in c2_shells.items()},
    )
    p = ROOT / "output/routeB6_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
