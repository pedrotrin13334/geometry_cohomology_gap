#!/usr/bin/env python3
"""Route B14 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    s13 = load("output/routeB14_search_R13.json")
    sec = load("output/routeB14_R13_sections.json")
    sub = load("output/routeB14_R13_subgroups.json")
    kg = load("output/routeB14_kernel_girth.json")
    b13 = load("output/routeB13_audit.json")
    checks = {}

    checks["R13_search_found_outside_commuters"] = (
        len(s13["commuters_outside_XWVZ"]) == 4)
    checks["R13_all_outside_commute_W1_6"] = all(
        all(w["direct_commutes_X_by_D"].values()) for w in sec["words"])
    checks["R13_sections_free_D2_40"] = all(
        w["all_sections_free_trivial"] for w in sec["words"])
    checks["R13_schedules_stable_D6_40"] = all(
        w["all_schedules_stable_vs_D6"] for w in sec["words"])
    checks["R13_subgroup_sizes"] = (
        sub["subgroup_sizes"].get("BASE") == 32400
        and sub["subgroup_sizes"].get("PLUS0") == 194400
        and sub["subgroup_sizes"].get("PLUSALL") == 1166400
        and sub["indices"].get("plusall") == 3)
    # Kernel girth data: D4,D5,D6 all observed >20; D2,D3 intervals.
    rows = {r["D"]: r for r in kg["rows"]}
    checks["kernel_girth_bounds"] = (
        rows[2].get("g_D_le") == 4
        and rows[3].get("g_D_le") == 6
        and all(rows[D].get("g_D_gt_observed") == 20 for D in (4, 5, 6)))
    checks["B13_audit_ok"] = b13["all_checks_ok"]

    out = dict(
        source="routeB14_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        R13_summary=dict(
            total_reduced_words=s13["total_reduced_words"],
            commuter_words_found=s13["commuter_words_found"],
            unique_commuter_perms_found=s13["unique_commuter_perms_found"],
            outside_words=len(s13["commuters_outside_XWVZ"]),
        ),
        centralizer_subgroup_sizes=sub["subgroup_sizes"],
        centralizer_indices=sub["indices"],
        kernel_girth_rows=[
            {k: r[k] for k in r if k != "ball_pairs_R4_R6_R8_R10"}
            for r in kg["rows"]
        ],
    )
    p = ROOT / "output/routeB14_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
