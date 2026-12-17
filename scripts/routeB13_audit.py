#!/usr/bin/env python3
"""Route B13 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    gap = load("output/routeB13_centralizer_gap.json")
    fd = load("output/routeB13_free_deficit.json")
    b12audit = load("output/routeB12_audit.json")
    b12par = load("output/routeB12_commuter_parity.json")

    checks = {}
    p = gap["parsed"]
    checks["GAP_W2_group_order"] = (
        p.get("GORDER") == 362797056000000)
    checks["GAP_W2_centralizer_order"] = (
        p.get("CORDER") == 3499200)
    checks["GAP_centralizer_structure"] = (
        p.get("DERC") == 129600
        and p.get("ABINV") == "[ 3, 9 ]"
        and p.get("EXPC") == 180
        and p.get("NILP") is False
        and p.get("SOLV") is False
        and p.get("DGEN") == 2)
    checks["XWVZ_index_108"] = (
        gap["index_full_centralizer_over_XWVZ"] == 108)
    checks["B12_audit_ok"] = b12audit["all_checks_ok"]
    checks["V_Z_parity_D100_ok"] = all(
        b12par["words"][k]["all_points_match"]
        and b12par["words"][k]["all_sections_free_trivial"]
        and b12par["words"][k]["all_schedules_stable_vs_D5"]
        for k in ("V", "Z"))
    checks["free_deficits_monotone"] = fd["all_deficits_monotone"]
    checks["stabilization_depth_3_R_le_10"] = all(
        r["observed_stabilization_depth"] == 3 for r in fd["rows"])
    checks["class_counts_monotone"] = all(
        r["monotone_nondecreasing"] for r in fd["class_count_rows"])

    out = dict(
        source="routeB13_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        centralizer_gap=p,
        deficit_summary=[
            {k: r[k] for k in ("R", "free_ball", "deficits",
                                "observed_stabilization_depth")}
            for r in fd["rows"]
        ],
    )
    pth = ROOT / "output/routeB13_audit.json"
    pth.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
