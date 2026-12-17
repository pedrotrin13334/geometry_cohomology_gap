#!/usr/bin/env python3
"""Route A26: GS3 CSP quotient data, binary slow-order candidates
level-7 data/classification, Basilica WB-R status.

Light script; records exact GAP level data computed in Route A26.
Writes output/routeA26_results.json.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA26_results.json")


def main():
    out = {
        "generated_by": "scripts/routeA26_csp_candidates.py",
        "GS3_CSP": {
            "status": "structural proof OPEN; new finite quotient data",
            "finite_data": {
                "n3": {"log3_G": 7, "log3_Gprime": 5,
                       "log3_Gdoubleprime": 1,
                       "Gprime_over_Gdoubleprime_log3": 4,
                       "G_over_Gdoubleprime_log3": 6},
                "n4": {"log3_G": 19, "log3_Gprime": 17,
                       "log3_Gdoubleprime": 13,
                       "Gprime_over_Gdoubleprime_log3": 4,
                       "G_over_Gdoubleprime_log3": 6},
                "n5_note": ("not computed (order log3 about 55); "
                            "level4 St(3)_4<=G_4'' true from A13."),
            },
            "reduction": (
                "If St(r)<=G'' for any finite r, then G'' has finite "
                "index and |G_n/G_n''| is bounded by |G/G''|. Data at "
                "n=3,4 have |G_n/G_n''|=3^6=729 constant. If one proves "
                "|G/G''|<=729 (or G/G'' is a quotient of G_3), then "
                "G_3/G_3'' of order729 forces St(3)<=G''."
            ),
            "obstruction": (
                "No all-n proof that G/G'' has order<=729; finite "
                "quotient does not certify infinite-group index. "
                "FG/Grigorchuk remain open."
            ),
        },
        "Basilica_WB_R": {
            "status": "GOAL; no new proof of ell_{n+3}>=ell_n+2",
            "existing_proved_ingredients": {
                "C12_4": ("weak-branch inclusion ψ(G'∩St(1)) ⊇ G'×G' "
                          "PROVED from Mealy recursion (Route C12)."),
                "C11_3": ("Consequence ψ(G'') ⊇ G''×G'' and "
                          "|G_n''| >= |G_{n-1}''|^2 (n>=5), "
                          "log2|G_n''| >= 2^{n-2} (n>=4)."),
            },
            "why_not_enough": (
                "The proved weak-branch inclusion gives monotone "
                "derived length ell_n>=ell_{n-1} and huge abelian "
                "derived factors, but a direct product G_{n-1}''×G_{n-1}'' "
                "has the same derived length as G_{n-1}''; it does not "
                "produce a +1 derived-layer increment per level. WB-R "
                "(+2 per 3 levels) still needs a quantitative "
                "commutator/abelianization interaction."
            ),
        },
        "binary_candidates": {
            "a3_b6433869c4": {
                "levels_1_7_orders_log2": [1, 3, 5, 8, 14, 25, 47],
                "orders_n1_7": [2, 8, 32, 256, 16384, 33554432,
                                140737488355328],
                "derived_log2_n7": [47, 44, 35, 20, 0],
                "ell_n1_7": [1, 2, 2, 3, 3, 4, 4],
                "pattern": "ell_n = 1 + floor(n/2) fits n=1..7",
                "structural_observations": {
                    "level_transitive": True,
                    "AB_full_cycle_odometer_levels_1_5": True,
                    "word_orders_growth": (
                        "ord_n(AB)=2^n (n=1..6); ord_n(A)=2^{n-2} "
                        "(n>=2); ord_n(B)=2^{n-1} (n>=2); cycle of AB "
                        "on level n is a single 2^n-cycle for n=2..5."
                    ),
                    "abelianization_n3_6": "C2^3 constant",
                    "frattini_index_log2": 3,
                    "generators": 3,
                },
                "classification": "OPEN (solvable/VF/non-VF unknown)",
            },
            "a3_cc0577ec6c": {
                "levels_1_7_orders_log2": [1, 3, 5, 9, 15, 26, 48],
                "orders_n1_7": [2, 8, 32, 512, 32768, 67108864,
                                281474976710656],
                "derived_log2_n7": [48, 44, 34, 17, 0],
                "ell_n1_7": [1, 2, 2, 3, 3, 4, 4],
                "pattern": "ell_n = 1 + floor(n/2) fits n=1..7",
                "structural_observations": {
                    "level_transitive": True,
                    "abelianization_n4_6": "C2 x C2 x C4 constant",
                    "frattini_index_log2": 3,
                    "generators": 3,
                },
                "classification": "OPEN (solvable/VF/non-VF unknown)",
            },
            "Dprime_NF_verdict": (
                "Both are level-transitive 2-groups with ell_n=1+floor(n/2) "
                "through n=7. If this linear pattern persists, delta(k) "
                "<= 2k+O(1), so both are D'-NF-compatible even if "
                "non-solvable and non-virtually-free; they are not "
                "D'-NF failure candidates."
            ),
        },
        "a3_cafed_optional": "unchanged (exact |G_n|/AB open auxiliary)",
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
