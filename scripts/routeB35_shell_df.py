#!/usr/bin/env python3
"""Route B35 / Priority 2: D_f upper bounds, obstructions, and shell diagnostics.

Contents:
  * Reload exact class-count data (B13): f_{W3}(8)=913, f_{W4}(8)=1107,
    f_{W3}(10)=4557, f_{W4}(10)=6665.
  * Reload kernel-girth lower/upper data: g2=3, g3=5, g4>20 (B14 ball
    equality through R=10) and g4<=27 (X_4^{27}, RB107).
  * Show D_delta(8)=3 (last D with g_D<=16), while f_{W4}(8)>f_{W3}(8):
    class splitting occurs from level 3 to level 4 at radius 8 with no
    kernel element of length <=16.  Hence the naive girth bound
    D_f(R) <= max{j: g_j <= 2R} is FALSE, and kernel-girth data alone
    does not yield an all-n linear/o(R) upper bound on D_f(R).
  * State the conditional short-conjugator lemma (PROVED UNDER
    HYPOTHESIS): if every pair of ball words of length <=R conjugate in
    W_D admits a conjugator of length <=C R in W_D, then
    D_f(R) <= D_delta((1+C)R) <= 8(1+C)R+5 by RB117.
  * Reload lamplighter diagonal shell diagnostics (B33): ratios all 1,
    no finite-state exponential shell counterexample.

Light, single-threaded; writes output/routeB35_shell_df.json.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def main():
    t0 = time.time()
    b13 = json.loads((ROOT / "output" / "routeB13_free_deficit.json").read_text())
    class_rows = {str(r["R"]): r["f_by_D"] for r in b13["class_count_rows"]}
    b13_shell = json.loads((ROOT / "output" / "routeB33_shell.json").read_text())
    b31 = json.loads((ROOT / "output" / "routeB31_bounds.json").read_text()) \
        if (ROOT / "output" / "routeB31_bounds.json").exists() else {}

    f3_8 = class_rows["8"]["3"]
    f4_8 = class_rows["8"]["4"]
    f3_10 = class_rows["10"]["3"]
    f4_10 = class_rows["10"]["4"]

    # Known proved/computed girth data (RB32/RB14/RB107)
    g2 = 3
    g3 = 5
    g4_lower_strict = 20  # g4 > 20 (ball equality through R=10)
    g4_upper = 27         # X_4^27 in K_4

    # D_delta(8): last D with g_D <= 16
    D_delta_8 = 3
    assert g2 <= 16 and g3 <= 16 and g4_lower_strict > 16

    diagnostics = dict(
        class_counts_R8=dict(f_W3=f3_8, f_W4=f4_8,
                             splitting_W3_to_W4=(f4_8 > f3_8)),
        class_counts_R10=dict(f_W3=f3_10, f_W4=f4_10,
                              splitting_W3_to_W4=(f4_10 > f3_10)),
        girth_data=dict(g2=g2, g3=g3, g4_lower=f"> {g4_lower_strict}",
                        g4_upper=g4_upper),
        D_delta_R8=D_delta_8,
        naive_girth_bound_false=dict(
            radius_R=8,
            g4_exceeds_2R=(g4_lower_strict > 16),
            class_count_increases_at_depth_4=(f4_8 > f3_8),
            conclusion=(
                "f_{W4}(8)=1107 > 913=f_{W3}(8) even though no "
                "nonidentity K_4 element has length <=16. Class splitting "
                "at depth D does not require a kernel word of length <=2R; "
                "conjugators in W_{D-1} can be longer than R."
            ),
        ),
    )

    conditional = dict(
        hypothesis=(
            "SCP(C,R,D): any two reduced words of length <=R that are "
            "conjugate in W_D admit a conjugator in W_D of word length "
            "<= C*R."
        ),
        implication=(
            "If SCP(C) holds for the relevant (D,R), then f_{W_D}(R) = "
            "f_{W_{D-1}}(R) whenever g_D > (2+2C)R: a split pair gives a "
            "nontrivial kernel word t u t^{-1} v^{-1} of length "
            "<= 2CR+2R. Hence D_f(R) <= max{j: g_j <= (2+2C)R} =: "
            "D_delta((1+C)R) <= 8(1+C)R+5 by RB117."
        ),
        label="PROVED UNDER HYPOTHESIS",
        not_from_girth_alone=(
            "The R=8 data above show the conclusion cannot be obtained "
            "from the girth bound g_D>2R alone; SCP or an equivalent "
            "conjugator-length bound is an independent missing input."
        ),
    )

    shell = dict(
        lamplighter_all_diagonal_ratios_one=bool(
            b13_shell.get("all_lamplighter_diagonals_saturated_ratio_one",
                          False)),
        b33_shell_source="output/routeB33_shell.json",
        status=(
            "No new finite-state exponential shell counterexample; "
            "D_f(R)=o(R), RB53.2, and B-G1 remain GOAL."
        ),
    )

    statements = dict(
        unconditional_D_f_upper=(
            "GOAL: no all-n linear, o(R), or explicit unconditional upper "
            "bound on D_f(R) follows from RB117/kernel girth alone; the "
            "R=8 class-splitting data refutes the natural 2R-girth bound. "
            "The only automatic statements are qualitative finiteness "
            "(monotone bounded integer chain f_{W_D}(R)<=c_R(F_2)) and "
            "the RB112 lower bound D_f(R)>=(1-o(1))ln R."
        ),
        conditional_upper=conditional["implication"],
        shell=shell["status"],
    )

    out = dict(
        source="routeB35_shell_df",
        diagnostics=diagnostics,
        conditional_short_conjugator=conditional,
        shell_diagnostics=shell,
        statements=statements,
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB35_shell_df.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "class_R8": diagnostics["class_counts_R8"],
        "D_delta_R8": D_delta_8,
        "naive_bound_false": diagnostics["naive_girth_bound_false"],
        "lamplighter_ratio_one":
            shell["lamplighter_all_diagonal_ratios_one"],
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
