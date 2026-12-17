#!/usr/bin/env python3
"""Route B15 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    r14 = load("output/routeB15_search_R14.json")
    sub = load("output/routeB15_R14_subgroup.json")
    gb = load("output/routeB15_girth_bounds.json")
    b14 = load("output/routeB14_audit.json")
    b14sec = load("output/routeB14_R13_sections.json")
    checks = {}

    checks["R14_exhaustive_word_count"] = (
        r14["total_reduced_words"] == 6377292)
    checks["R14_found_commuters"] = (
        r14["unique_commuter_perms_found"] == 119
        and r14["commuter_words_found"] == 1676)
    checks["R14_no_subgroup_fill"] = (
        sub["base_subgroup_size"] == 1166400
        and sub["final_subgroup_size"] == 1166400
        and len(sub["fills"]) == 0)
    checks["index3_still_open_after_R14"] = (
        sub["final_subgroup_size"] * 3 == sub["full_centralizer_order"])
    checks["B14_audit_ok"] = b14["all_checks_ok"]
    checks["R13_sections_ok"] = all(
        w["all_sections_free_trivial"] and w["all_schedules_stable_vs_D6"]
        for w in b14sec["words"])
    rows = {r["D"]: r for r in gb["rows"]}
    checks["girth_bounds_consistent"] = (
        rows[1]["girth_lower_ge"] == 2
        and rows[2]["girth_lower_ge"] == 3
        and rows[3]["girth_lower_ge"] == 9
        and rows[3]["girth_upper_le"] == 18)

    out = dict(
        source="routeB15_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        R14_summary={
            k: r14[k] for k in
            ("length", "total_reduced_words", "commuter_words_found",
             "unique_commuter_perms_found")
        },
        R14_subgroup={
            "base": sub["base_subgroup_size"],
            "final": sub["final_subgroup_size"],
            "fills": sub["fills"],
            "full_centralizer_order": sub["full_centralizer_order"],
        },
        girth_rows=gb["rows"],
    )
    p = ROOT / "output/routeB15_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
