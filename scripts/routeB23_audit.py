#!/usr/bin/env python3
"""Route B23 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    d5 = load("output/routeB23_D5_full_test.json")
    b22 = load("output/routeB22_audit.json")
    checks = {}
    checks["B22_audit_ok"] = bool(b22.get("all_checks_ok"))
    checks["D5_generator_counts"] = (
        d5["C3_generators"] == 128
        and d5["gens4_count"] == 349
        and d5["gens4_quotient_lifts"] == 128
        and d5["gens4_kernel_generators"] == 221)
    checks["D5_all_349_lift"] = (
        d5["D5_pass_count"] == 349
        and d5["D5_fail_count"] == 0
        and d5["surjective_D5"] is True)
    out = dict(
        source="routeB23_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        D5_summary={
            k: d5[k] for k in
            ("C3_generators", "gens4_count", "gens4_kernel_generators",
             "D5_pass_count", "D5_fail_count", "surjective_D5")
        },
    )
    p = ROOT / "output/routeB23_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
