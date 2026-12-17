#!/usr/bin/env python3
"""Route B31: strengthened D_delta and D_f lower bounds from RB108 levels.

Uses the growth JSON produced by routeB31_rb108_growth.py.  Light integer work.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    growth = json.loads(
        (ROOT / "output" / "routeB31_rb108_growth.json").read_text())
    b13 = json.loads(
        (ROOT / "output" / "routeB13_free_deficit.json").read_text())

    pp_rows = growth["nontrivial_prime_power_rows"]

    def lower_D_delta(R: int) -> int:
        # Base-cycle RB107 term.
        base = 1 + int(math.floor(math.log(2 * R, 3))) \
            if 2 * R >= 3 else 0
        # Prime-power RB108 term: g_j <= L <= 2R.
        pp = max([r["j"] for r in pp_rows if r["L"] <= 2 * R], default=0)
        return max(base, pp)

    def lower_D_f(R: int) -> int:
        base = 1 + int(math.floor(math.log(R, 3))) if R >= 3 else 0
        pp = max([r["j"] for r in pp_rows if r["L"] <= R], default=0)
        return max(base, pp)

    # Consistency with exact B13 stabilization depths.
    b13_rows = []
    for row in b13["rows"]:
        R = row["R"]
        ld = lower_D_delta(R)
        obs = row["observed_stabilization_depth"]
        b13_rows.append(dict(
            R=R,
            strengthened_D_delta_lower=ld,
            observed_D_delta=obs,
            consistent=(ld <= obs),
        ))

    # B23 D_f lower diagnostics: known D_f(8)>4 and D_f(10)>4.
    d_f_small = [
        dict(R=R, strengthened_D_f_lower=lower_D_f(R))
        for R in range(1, 51)
    ]
    d_f_consistency = dict(
        D_f_8_lower=lower_D_f(8),
        D_f_10_lower=lower_D_f(10),
        consistent_with_known_gt4=(lower_D_f(8) <= 4 and lower_D_f(10) <= 4),
    )

    # Root/saturation table on nontrivial levels up to j=61.
    root_rows = []
    for r in pp_rows:
        j, L = r["j"], r["L"]
        root_rows.append(dict(
            j=j, m=r["m"], L=L,
            L_root=round(L ** (1.0 / j), 6),
            split_root=round((2 * L + 2) ** (1.0 / j), 6),
            alpha_shorter_than_M=r["alpha_shorter_than_M"],
        ))

    # Trigger points illustrating coefficient improvement over log_3.
    trigger_rows = []
    for r in pp_rows:
        if r["j"] > 31:
            continue
        j, L = r["j"], r["L"]
        Rd = (L + 1) // 2
        Rf = L
        base_d = 1 + int(math.floor(math.log(2 * Rd, 3)))
        base_f = 1 + int(math.floor(math.log(Rf, 3)))
        trigger_rows.append(dict(
            j=j, L=L,
            R_delta_trigger=Rd,
            base_D_delta_lower=base_d,
            strengthened_D_delta_lower=max(base_d, j),
            R_f_trigger=Rf,
            base_D_f_lower=base_f,
            strengthened_D_f_lower=max(base_f, j),
        ))

    out = dict(
        source="routeB31_bounds",
        definitions=(
            "strengthened_D_delta_lower(R)=max(1+floor(log_3(2R)), "
            "max{j: j+4 odd prime power, L_{j-1}<=2R}); "
            "strengthened_D_f_lower similarly with R in place of 2R."
        ),
        B13_consistency=b13_rows,
        D_f_lower_R1_50=d_f_small,
        D_f_known_check=d_f_consistency,
        root_table=root_rows,
        trigger_rows=trigger_rows,
    )
    (ROOT / "output" / "routeB31_bounds.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "B13_consistency": b13_rows,
        "D_f_known_check": d_f_consistency,
        "root_first_last": [root_rows[0], root_rows[-1]],
        "sample_triggers": trigger_rows[:8],
    }, indent=1))


if __name__ == "__main__":
    main()
