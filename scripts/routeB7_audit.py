#!/usr/bin/env python3
"""Route B7 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    sm = load("output/routeB7_shell_mechanisms.json")
    bd = load("output/routeB7_bounds.json")

    checks = {}
    # Shell mechanism identities across all computed shells.
    sm_ok = True
    target_summary = {}
    for D in ("2", "3", "4"):
        rec = sm["depths"][D]
        for sh in rec["shells"]:
            ok = all(sh["identity_checks"].values())
            sm_ok = sm_ok and ok
        target_summary[D] = rec["shells"][-1]
    checks["shell_mechanism_identities"] = sm_ok

    # A5 full ball is reached by R=6 (one conjugacy class is already hit by R=3).
    checks["a5_ball_saturated_R6"] = (bd["a5_ball_sizes"]["6"] == 60)

    # Fiber and class bounds.
    checks["fiber_and_class_bounds"] = bd["all_checks_pass"]

    # Structural consistency: at D=4 target projection injective so M1 must be 0.
    checks["D4_injective_implies_M1_zero"] = (
        target_summary["4"]["M1_new_lift_over_old_quotient_point"] == 0)
    # At D=2 target A5 ball already old points so all new classes are M1.
    checks["D2_saturated_implies_M1_all"] = (
        target_summary["2"]["M1_new_lift_over_old_quotient_point"]
        == target_summary["2"]["Delta_f"])

    out = dict(
        source="routeB7_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        target_shell_summary={
            D: {k: v for k, v in target_summary[D].items()
                if k != "identity_checks"}
            for D in ("2", "3", "4")
        },
        a5_ball_sizes=bd["a5_ball_sizes"],
    )
    p = ROOT / "output/routeB7_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
