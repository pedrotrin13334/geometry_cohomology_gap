#!/usr/bin/env python3
"""Route B17 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    g = load("output/routeB17_commuter_growth.json")
    b16 = load("output/routeB16_audit.json")
    r14u = load("output/routeB17_R14_universal.json")
    checks = {}

    checks["B16_audit_ok"] = bool(b16.get("all_checks_ok"))
    checks["growth_not_capped"] = (not g["capped"])
    checks["growth_total_6448"] = (g["total_distinct_within_Rmax"] == 6448)
    cum = g["cumulative_counts"]
    checks["growth_selected_counts"] = (
        cum.get("13") == 11
        and cum.get("26") == 99
        and cum.get("39") == 843
        and cum.get("50") == 6448)
    checks["R14_universal_census"] = (
        r14u["total_R14_commuters"] == 119
        and r14u["commute_in_W3_and_W6"] == 74
        and r14u["bad_by_D"] == {"3": 45, "4": 45, "5": 45, "6": 45})
    checks["growth_monotone"] = all(
        cum[str(a)] <= cum[str(b)]
        for a, b in zip(
            ["0", "10", "11", "12", "13", "20", "23", "24", "25", "26",
             "30", "33", "36", "39", "40", "46", "50"],
            ["10", "11", "12", "13", "20", "23", "24", "25", "26",
             "30", "33", "36", "39", "40", "46", "50", "50"]))
    out = dict(
        source="routeB17_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        growth_summary={
            k: g[k] for k in
            ("generator_costs", "Rmax", "total_distinct_within_Rmax",
             "capped", "cumulative_counts")
        },
    )
    p = ROOT / "output/routeB17_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
