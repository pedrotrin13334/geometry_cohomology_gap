#!/usr/bin/env python3
"""Audit Route B30 structural checks against prior Route B outputs."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "output" / name).read_text())


def main():
    b29 = load("routeB29_audit.json")
    b30 = load("routeB30_structural_checks.json")
    b24 = load("routeB24_kernel_length_bounds.json")

    checks = {}
    checks["B29_audit_ok"] = bool(b29.get("all_checks_ok"))

    drows = b30["defect_rows_compared_B13"]
    checks["D_delta_lower_consistent_B13"] = all(
        r["consistent"] and r["D_delta_lower"] <= r["observed_D_delta"]
        for r in drows
    )
    # explicit formula checks
    checks["D_delta_lower_formula"] = all(
        b30["defect_lower_table_R1_50"][R - 1]["D_delta_lower"] ==
        (1 + int(__import__("math").floor(__import__("math").log(
            2 * R, 3))) if 2 * R >= 3 else 0)
        for R in range(1, 51)
    )

    ok_w = True
    for w in b30["witnesses"]:
        if not (w["proj_identity"] and w["commutes_X"]
                and w["nonidentity"]
                and w["token_length"] == w["expected_length"]):
            ok_w = False
    checks["explicit_witnesses_valid"] = ok_w

    rows = {r["j"]: r for r in b30["relator_split_rows"]}
    checks["j3_split_alpha_count"] = (
        rows[3]["alpha_fixed_count"] == 4
        and rows[3]["all_alpha_support_one"] is True
        and rows[3]["word_length"] == 12
    )
    checks["j4_split_trivial"] = (
        rows[4]["nontrivial_kernel_count"] == 0
        and rows[4]["alpha_fixed_count"] == 0
    )
    checks["j5_split_beats_M"] = (
        rows[5]["word_length"] == 72
        and rows[5]["base_M"] == 81
        and rows[5]["word_length"] < rows[5]["base_M"]
        and rows[5]["nontrivial_kernel_count"] == 70
        and rows[5]["alpha_fixed_count"] == 28
        and rows[5]["all_alpha_support_one"] is True
    )
    # B24 h5 upper was 81; B30 gives verified K5^alpha word length 72.
    h5_row = next(r for r in b24["rows"] if r["j"] == 5)
    checks["h5_upper_improved_from_81_to_72"] = (
        h5_row["upper"] == 81 and rows[5]["word_length"] == 72
    )

    arith = {r["j"]: r for r in b30["arithmetic_table"]}
    checks["arithmetic_ordY_and_M"] = (
        arith[3]["ord_Y_lower"] == 5
        and arith[4]["ord_Y_lower"] == 35
        and arith[5]["ord_Y_lower"] == 35
        and arith[5]["shorter_than_M"] is True
        and arith[7]["shorter_than_M"] is True
    )

    out = dict(
        source="routeB30_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
    )
    p = ROOT / "output" / "routeB30_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
