#!/usr/bin/env python3
"""Route B32: sharpened class-increment lower bound and shell diagnostics.

RB112.4 counts at most one new W_j class from a short kernel word.  Using
the RB108 commuting single-block splits, products on k distinct fixed
points have support size k and length <= k(2L_j+2); wreath conjugation
(coordinate permutation and local conjugation) preserves support size, so k=1..k_max
give k_max pairwise non-conjugate new classes.  This is a PROVED
strengthening conditional only on the already proved RB108/RB110 facts.

Also reads B29 lamplighter finite-quotient class data to report diagonal
shell ratios (diagnostic only).  Light integer work; writes
output/routeB32_class_increment.json.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    b31 = json.loads(
        (ROOT / "output" / "routeB31_rb108_growth.json").read_text())
    b29 = json.loads(
        (ROOT / "output" / "routeB29_sections_and_classes.json").read_text())
    pp_rows = b31["nontrivial_prime_power_rows"]

    samples = []
    for R in [100, 1000, 10000, 100000]:
        active = []
        sum_new = 0
        for r in pp_rows:
            j, L = r["j"], r["L"]
            G = 2 * L + 2
            if G > R:
                continue
            C = (2 * L) // 5
            k = min(C, R // G)
            if k >= 1:
                sum_new += k
                active.append(dict(
                    j=j, m=r["m"], L=L, split_word_length=G,
                    one_orbit_fixed_points=C,
                    max_products_by_radius=R // G,
                    new_classes_lower_bound=k,
                ))
        samples.append(dict(
            R=R,
            active_level_count=len(active),
            rb112_4_baseline_new_classes=len(active),
            sharpened_new_classes_lower_bound=sum_new,
            ratio_over_baseline=(sum_new / len(active) if active else None),
            active_levels=active,
        ))

    # Exact strength of the multi-level statement at small R.
    small = []
    for R in [12, 20, 50, 72, 100, 200]:
        sum_new = 0
        active_count = 0
        for r in pp_rows:
            L = r["L"]
            G = 2 * L + 2
            if G > R:
                continue
            C = (2 * L) // 5
            k = min(C, R // G)
            if k >= 1:
                sum_new += k
                active_count += 1
        small.append(dict(
            R=R,
            active_levels=active_count,
            sharpened_new_classes_lower_bound=sum_new,
            f_WD_lower_bound_at_D_ge_61=1 + sum_new,
        ))

    # Lamplighter diagonal shell diagnostic from B29 data.
    lampl = b29["lamplighter_full"]
    lamp_rows = []
    for n in sorted(lampl, key=int):
        fb = lampl[n]["f_ball_r"]
        R0, R1 = 2 * int(n), 2 * int(n) + 2
        f0 = fb.get(str(R0))
        f1 = fb.get(str(R1))
        lamp_rows.append(dict(
            n=int(n),
            order=lampl[n]["order"],
            saturation_radius=lampl[n]["dmax"],
            R_diag=R0,
            R_diag_next=R1,
            f_at_R0=f0,
            f_at_R1=f1,
            shell_increment=(f1 - f0) if (f0 is not None and f1 is not None) else None,
            shell_ratio=(f1 / f0) if (f0 and f1 is not None) else None,
            note=("saturated" if (f0 is not None and f1 is not None and f1 == f0)
                  else "data_missing_or_not_saturated"),
        ))

    out = dict(
        source="routeB32_class_increment",
        statement=(
            "For R>=G_j=2L_j+2 at a prime-power level j, "
            "f_{W_j}(R)-f_{W_{j-1}}(R) >= min(2L_j/5, floor(R/G_j)), "
            "improving RB112.4's +1 to one new class per support size k."
        ),
        bounds_at_sample_R=samples,
        small_R_table=small,
        lamplighter_diagonal_shell=lamp_rows,
        caveat=(
            "Sharpened class increments are at most Theta(sqrt R) summed "
            "over levels near L_j~sqrt R, far below the exponential free "
            "shell count; this does not prove D_f(R)=o(R) or RB53.2 and "
            "is not a finite-state shell counterexample."
        ),
    )
    (ROOT / "output" / "routeB32_class_increment.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "samples": [
            {k: v for k, v in row.items() if k != "active_levels"}
            for row in samples
        ],
        "small_R": small,
        "lamplighter": lamp_rows,
    }, indent=1))


if __name__ == "__main__":
    main()
