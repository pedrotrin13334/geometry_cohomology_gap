#!/usr/bin/env python3
"""Route B24 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    d6 = load("output/routeB24_lift_D6_probe.json")
    kl = load("output/routeB24_kernel_length_bounds.json")
    b23 = load("output/routeB23_audit.json")
    checks = {}
    checks["B23_audit_ok"] = bool(b23.get("all_checks_ok"))
    checks["D6_kernel_power_probe"] = (
        d6["all_tested_lift"] is True
        and [r["exponent"] for r in d6["tested"]] == [81, 162]
        and all(r["liftable"] for r in d6["tested"]))
    rows = {r["j"]: r for r in kl["rows"]}
    checks["kernel_length_bounds"] = (
        rows[2]["exact"] == 3 and rows[3]["exact"] == 9
        and rows[4]["lower"] == 21 and rows[4]["upper"] == 27
        and rows[5]["lower"] == 21 and rows[5]["upper"] == 81
        and rows[6]["lower"] == 21 and rows[6]["upper"] == 243)
    out = dict(
        source="routeB24_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        D6_probe=d6["tested"],
        kernel_length_rows=kl["rows"],
    )
    p = ROOT / "output/routeB24_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
