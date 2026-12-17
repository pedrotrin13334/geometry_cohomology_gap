#!/usr/bin/env python3
"""Route C11: Basilica all-n second-derived lower bound from weak branch.

Uses the standard weak-branch inclusion psi(G') >= G' x G' for Basilica
and the exact base |G_4''|=16 (C10 GAP data) to record the recurrence
|G_n''| >= |G_{n-1}''|^2, hence log2|G_n''| >= 2^{n-2} for n>=4 and
log2|G_n''|/2^n >= 1/4 for all n>=4.

Writes only output/routeC11_basilica_bound.json.
"""
import json
import math
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C10 = os.path.join(ROOT, "output", "routeC10_next_level.json")
OUT = os.path.join(ROOT, "output", "routeC11_basilica_bound.json")


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC11_basilica_bound",
        "assumption": (
            "Standard weak-branch property of the Basilica group: "
            "psi(G' cap St_G(1)) contains G' x G'."),
        "deduction": (
            "If psi(G') contains G' x G', lifting coordinatewise pairs "
            "of commutator factors shows psi(G'' cap St(1)) contains "
            "G'' x G''; hence |G_n''| >= |G_{n-1}''|^2 for n>=5. With "
            "|G_4''|=16=2^4, log2|G_n''| >= 2^{n-2} for all n>=4 and "
            "log2|G_n''|/2^n >= 1/4."),
    }
    rows = []
    actual = {4: 16, 5: 4096}
    for n in range(3, 13):
        lower_log2 = 0 if n < 4 else 2 ** (n - 2)
        # avoid huge integer print for n>10? keep integer up to n=12 okay
        rec = {
            "n": n,
            "a_pow_n": 2 ** n,
            "actual_Gpp_order_known": actual.get(n),
            "lower_log2_Gpp": lower_log2,
            "lower_log2_over_2_pow_n":
                lower_log2 / (2 ** n) if n > 0 else None,
        }
        if n in actual:
            rec["actual_log2_Gpp"] = math.log2(actual[n])
            rec["actual_log2_over_2_pow_n"] = (
                math.log2(actual[n]) / (2 ** n))
        rows.append(rec)
    result["rows"] = rows
    result["level6_note"] = (
        "Basilica level 6 has order 2^45 ~ 3.5e13; not computed "
        "(heavier than the light budget). The weak-branch recurrence "
        "already gives log2|G_6''|>=16 and log2|G_n''|/2^n>=1/4 for all "
        "n>=4.")
    result["seconds"] = round(time.time() - t0, 3)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
