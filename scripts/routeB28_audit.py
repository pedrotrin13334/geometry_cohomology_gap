#!/usr/bin/env python3
"""Route B28 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    obs = load("output/routeB28_obstructions.json")
    b27 = load("output/routeB27_audit.json")
    checks = {}
    checks["B27_audit_ok"] = bool(b27.get("all_checks_ok"))
    rows = {r["L"]: r for r in obs["exponent_zero_counting"]}
    checks["counting_total_L14"] = rows[14]["reduced_words"] == 4 * (3 ** 13)
    checks["counting_frac_still_linear_exponential"] = (
        rows[12]["exponent_zero"] > 0 and rows[14]["exponent_zero"] > 0)
    g = {r["n"]: r for r in obs["lamplighter_immediate_girths"]}
    checks["lamp_immediate_girths"] = (
        g[7]["first_increase_R"] == 4
        and g[8]["first_increase_R"] == 4
        and g[9]["first_increase_R"] == 4
        and g[10]["first_increase_R"] == 8)
    out = dict(
        source="routeB28_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        counting_selected={
            str(L): {k: rows[L][k] for k in
                     ("reduced_words", "exponent_zero", "fraction_zero")}
            for L in (0, 4, 8, 12, 14)
        },
        lamplighter_girths=obs["lamplighter_immediate_girths"],
    )
    p = ROOT / "output/routeB28_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
