#!/usr/bin/env python3
"""Route B25 consolidated audit (lightweight)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    proof = load("output/routeB25_surjectivity_proof_check.json")
    b24 = load("output/routeB24_audit.json")
    checks = {}
    checks["B24_audit_ok"] = bool(b24.get("all_checks_ok"))
    checks["unique_max_cycle_D1_4"] = bool(proof["all_cycle_checks"])
    checks["base_cycle_lemma_all_placements"] = bool(proof["all_lemma_checks"])
    checks["cycle_lengths_powers3_D1_4"] = [
        r["max_cycle_length"] for r in proof["cycle_rows"]
    ] == [3, 9, 27, 81]
    out = dict(
        source="routeB25_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        cycle_rows=proof["cycle_rows"],
        lemma_rows=proof["lemma_rows"],
    )
    p = ROOT / "output/routeB25_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
