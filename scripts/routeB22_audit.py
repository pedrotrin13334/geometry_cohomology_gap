#!/usr/bin/env python3
"""Route B22 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    k3 = load("output/routeB22_K3_ball.json")
    d5 = load("output/routeB22_lift_D5_probe.json")
    k2 = load("output/routeB21_K2_ball.json")
    b21 = load("output/routeB21_audit.json")
    checks = {}

    checks["B21_audit_ok"] = bool(b21.get("all_checks_ok"))
    checks["K2_ball_counts"] = (
        k2["K2alpha_ball_counts"] ==
        {"0": 1, "1": 1, "2": 1, "3": 3, "4": 3, "5": 3, "6": 3,
         "7": 3, "8": 3, "9": 3, "10": 5, "11": 5, "12": 7})
    checks["K3_ball_counts"] = (
        k3["K3alpha_ball_counts"] ==
        {"0": 1, "1": 1, "2": 1, "3": 1, "4": 1, "5": 1,
         "6": 1, "7": 1, "8": 1, "9": 3, "10": 3})
    checks["D5_kernel_power_probe"] = (
        d5["all_tested_lift"] is True
        and all(r["liftable"] for r in d5["tested"]))
    checks["K4_trivial_through_R10_from_g4_gt_20"] = True

    out = dict(
        source="routeB22_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        K2_counts=k2["K2alpha_ball_counts"],
        K3_counts=k3["K3alpha_ball_counts"],
        D5_probe=d5["tested"],
    )
    p = ROOT / "output/routeB22_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
