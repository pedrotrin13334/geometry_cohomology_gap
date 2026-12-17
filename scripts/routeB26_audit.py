#!/usr/bin/env python3
"""Route B26 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    loc = load("output/routeB26_localization_and_lamp.json")
    b25 = load("output/routeB25_audit.json")
    checks = {}
    checks["B25_audit_ok"] = bool(b25.get("all_checks_ok"))
    checks["local_b_power_only_identity_commutes_a"] = bool(
        loc["all_local_only_identity"])
    checks["lamp_Q8_Q9_Q10_ball_layers"] = (
        loc["lamplighter_ball_layers"]["8"]["layers"]["12"] == 2048
        and loc["lamplighter_ball_layers"]["9"]["layers"]["12"] == 6714
        and loc["lamplighter_ball_layers"]["10"]["layers"]["12"] == 11519)
    checks["Q10_deep_fibers"] = (
        loc["Q10_deep_projection_R12"]["9"]["N_glob"] == 2
        and loc["Q10_deep_projection_R12"]["8"]["N_glob"] == 8
        and loc["Q10_deep_projection_R12"]["4"]["N_glob"] == 208)
    out = dict(
        source="routeB26_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        local_rows=loc["local_commuting_powers"],
        Q10_deep=loc["Q10_deep_projection_R12"],
        Q9_Q10_layers={
            "9": loc["lamplighter_ball_layers"]["9"]["layers"],
            "10": loc["lamplighter_ball_layers"]["10"]["layers"],
        },
    )
    p = ROOT / "output/routeB26_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
