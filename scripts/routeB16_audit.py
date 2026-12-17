#!/usr/bin/env python3
"""Route B16 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    dr = load("output/routeB16_R13_depth_rules.json")
    probe = load("output/routeB16_R15_probe.json")
    b15 = load("output/routeB15_audit.json")
    b15sub = load("output/routeB15_R14_subgroup.json")
    checks = {}

    checks["R13_explicit_depth_rules_D4_100"] = bool(dr.get("all_ok"))
    checks["B15_audit_ok"] = bool(b15.get("all_checks_ok"))
    checks["R14_index3_persists"] = (
        b15sub["final_subgroup_size"] == 1166400
        and len(b15sub["fills"]) == 0)
    checks["R15_probe_all_inside_subgroup"] = (
        probe["commuter_words_found"] == 185
        and probe["unique_new_commuter_perms"] == 185
        and len(probe["fills"]) == 0
        and probe["base_subgroup_size"] == 1166400
        and probe["final_subgroup_size"] == 1166400)

    out = dict(
        source="routeB16_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        R13_rules=[
            {k: w[k] for k in
             ("index", "rule", "all_points_match_D4_100",
              "all_sections_free_D4_100", "all_schedules_stable_vs_D6")}
            for w in dr["words"]
        ],
        R15_probe={
            k: probe[k] for k in
            ("r14_extensions_tested", "commuter_words_found",
             "unique_new_commuter_perms", "base_subgroup_size",
             "final_subgroup_size", "fills")
        },
    )
    p = ROOT / "output/routeB16_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
