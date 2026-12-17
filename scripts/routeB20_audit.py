#!/usr/bin/env python3
"""Route B20 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    co = load("output/routeB20_commutator.json")
    b19 = load("output/routeB19_audit.json")
    checks = {}
    checks["B19_audit_ok"] = bool(b19.get("all_checks_ok"))
    checks["cycle_recurrence_verified_D1_4"] = bool(co["all_cycle_checks"])
    checks["surjectivity_D2_D3_verified"] = bool(co["all_surjectivity_checks"])
    rows = {r["D"]: r for r in co["formula_rows"]}
    checks["commutator_image_sizes"] = (
        rows[2]["commutator_image_size"] == 40
        and rows[3]["commutator_image_size"] == 70)
    checks["cycle_values"] = (
        [x["c"] for x in co["cycle_values_D1_6"]]
        == [3, 16, 110, 878, 7900, 78998])
    out = dict(
        source="routeB20_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        cycle_values_D1_6=co["cycle_values_D1_6"],
        formula_summary=[
            {k: r[k] for k in
             ("D", "m", "c_lower", "Ca", "K_fixed_size_digits",
              "commutator_image_size", "surjectivity_matches",
              "quotient_image_size") if k in r}
            for r in co["formula_rows"]
        ],
    )
    p = ROOT / "output/routeB20_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
