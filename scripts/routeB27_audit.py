#!/usr/bin/env python3
"""Route B27 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    cyc = load("output/routeB27_cycle_spectrum.json")
    b26 = load("output/routeB26_audit.json")
    checks = {}
    checks["B26_audit_ok"] = bool(b26.get("all_checks_ok"))
    checks["cycle_spectrum_D1_6_unique_max"] = bool(
        cyc["all_unique_max_and_zero"])
    rows = {r["D"]: r for r in cyc["rows"]}
    checks["D6_cycle_hist"] = (
        rows[6]["cycle_hist"] ==
        {"1": 60480, "3": 15120, "9": 2880, "27": 450,
         "81": 60, "243": 7, "729": 1})
    out = dict(
        source="routeB27_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        cycle_rows=[
            {k: r[k] for k in
             ("D", "degree", "max_cycle_length", "unique_max",
              "second_max", "cycle_hist")}
            for r in cyc["rows"]
        ],
    )
    p = ROOT / "output/routeB27_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
