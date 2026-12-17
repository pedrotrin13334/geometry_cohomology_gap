#!/usr/bin/env python3
"""Route B18 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    g3 = load("output/routeB18_gap_W3.json")
    b17 = load("output/routeB17_audit.json")
    checks = {}

    checks["W3_orders_returned"] = (
        g3["gap_returncode"] == 0
        and g3["digits_G3"] == 117
        and g3["digits_C3"] == 60)
    checks["W3_centralizer_divides_group_orders"] = (
        g3["GORDER3"] % g3["CORDER3"] == 0)
    checks["B17_audit_ok"] = bool(b17.get("all_checks_ok"))

    out = dict(
        source="routeB18_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        W3_summary={
            k: g3[k] for k in
            ("digits_G3", "digits_C3", "log_G3", "log_C3", "log_index3",
             "W2_log_C", "W2_log_index")
        },
    )
    p = ROOT / "output/routeB18_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
