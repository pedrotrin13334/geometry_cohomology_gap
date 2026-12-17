#!/usr/bin/env python3
"""Route B19 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    ke = load("output/routeB19_kernel_exact.json")
    b18 = load("output/routeB18_audit.json")
    checks = {}
    checks["B18_audit_ok"] = bool(b18.get("all_checks_ok"))
    checks["g2_exact_3"] = (
        ke["g2"] == 3
        and ke["g2_certificate"]["X3_nontrivial_W2"]
        and ke["g2_certificate"]["X3_trivial_W1"])
    checks["g3_exact_5"] = (
        ke["g3"] == 5
        and len(ke["W2_relators_broken_in_W3"]) == 2)
    checks["short_relators_Y5"] = (
        ke["W2_short_relators"] == [[1, 1, 1, 1, 1], [3, 3, 3, 3, 3]])
    checks["lift_cost_census"] = (
        ke["r14_total"] == 119
        and ke["r14_found_within_cost40"] == 23)
    out = dict(
        source="routeB19_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        kernel_summary=dict(g2=ke["g2"], g3=ke["g3"],
                            short_relators=ke["W2_short_relators"]),
        lift_cost_summary={
            "total": ke["r14_total"],
            "found_within_cost40": ke["r14_found_within_cost40"],
            "histogram": ke["r14_universal_weighted_cost_hist"],
        },
    )
    p = ROOT / "output/routeB19_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
