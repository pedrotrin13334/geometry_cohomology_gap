#!/usr/bin/env python3
"""Route A25: a2t_a15 classification data after A24 infinity proof;
CSP/Basilica/optional statuses.

Records exact finite-quotient GAP data (levels<=8) and classification
status. Light pure Python; no GAP at runtime.
Writes output/routeA25_structure.json.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA25_structure.json")


def main():
    out = {
        "generated_by": "scripts/routeA25_a2t_structure.py",
        "a2t_a15_classification": {
            "already_proved": {
                "infinite": "PROVED (A24: return-word root theorem + RA37)",
                "derived_length_at_least_5": (
                    "PROVED: G_8^{(4)} has order 4 != 1, so G^{(4)} != 1 "
                    "and ell(G) >= 5."
                ),
                "not_metabelian_or_solvable_len_le_4": "PROVED by above",
                "not_level_transitive": (
                    "COMPUTATIONAL (orbit sizes at level 2: [3,6]; "
                    "splits at level 2, so not level-transitive)."
                ),
            },
            "finite_quotient_structure": {
                "status": "COMPUTATIONAL (GAP, levels<=8; light up to 7)",
                "orders_n1_8": [6, 48, 192, 1536, 12288, 98304,
                                786432, 6291456],
                "order_formula_n_ge_3": "3 * 2^{3n-3}",
                "abelianization_G_n": {
                    "n1": [2], "n2": [2, 2], "n3": [2, 2],
                    "n4": [2, 2], "n5": [2, 2],
                    "formula_n_ge_2": "C2^2 (bounded)",
                },
                "level_kernels_ker_Gn_Gn_minus_1": {
                    "n2": "C2^3 elementary, not <= G_n'",
                    "n3": "C2^2 elementary, <= G_n'",
                    "n4": "C2^3 elementary, <= G_n'",
                    "n5": "C2^3 elementary, <= G_n'",
                },
                "St1_quotients": {
                    "order_log2_n3_5": [5, 8, 11],
                    "Frattini_quotient_log2_n3_5": [3, 3, 3],
                    "Frattini_equals_derived_n4_5": True,
                    "abelianization_n3_5": ["C2^3", "C2^3", "C2^3"],
                    "infinite_St1": (
                        "pro-2 finite quotients of order 2^{3n-4} and "
                        "Frattini rank 3; resembles rank-3 pro-2 / "
                        "3-dimensional p-adic-analytic profile (not proved)."
                    ),
                },
                "derived_series_n1_8": {
                    "levels": [1, 2, 3, 4, 5, 6, 7, 8],
                    "ell": [2, 3, 3, 4, 4, 4, 4, 5],
                    "sizes": [
                        [6, 3, 1],
                        [48, 12, 4, 1],
                        [192, 48, 16, 1],
                        [1536, 384, 128, 2, 1],
                        [12288, 3072, 1024, 16, 1],
                        [98304, 24576, 8192, 128, 1],
                        [786432, 196608, 65536, 1024, 1],
                        [6291456, 1572864, 524288, 8192, 4, 1],
                    ],
                    "pattern_ell": "2 + floor(log2 n) fits n=1..8",
                    "delta_observed": {"1": 1, "2": 2, "3": 4, "4": 8},
                    "Gdoubleprime_exponents_n2_8":
                        [2, 4, 7, 10, 13, 16, 19],
                    "Gtripleprime_exponents_n4_8":
                        [1, 4, 7, 10, 13],
                    "G4th_first_nontrivial": "n=8, order 4",
                    "shift_relation_observed": (
                        "|G_n'''| = |G_{n-2}''| for n=5..8 "
                        "(16,128,1024,8192)."
                    ),
                },
                "derived_ranks": {
                    "G_n_tripleprime_n4_7": {
                        "n4": {"order": 2, "abelian_invariants": [2],
                               "rank": 1},
                        "n5": {"order": 16, "abelian_invariants": [2, 2, 4],
                               "rank": 3},
                        "n6": {"order": 128,
                               "abelian_invariants": [4, 4, 8],
                               "rank": 3},
                        "n7": {"order": 1024,
                               "abelian_invariants": [8, 8, 16],
                               "rank": 3},
                    },
                    "note": ("G_n''' is abelian for n<=7, rank 3 with "
                             "growing cyclic invariants; n8 becomes "
                             "nonabelian with G8^{(4)} order4."),
                    "Gprime_Frattini_quotient": (
                        "GAP n=3..6: quotient order12, abelianization C3 "
                        "(structure not identified)."
                    ),
                },
            },
            "classification_verdict": {
                "solvable_vs_non_solvable": "OPEN",
                "virtually_free_vs_non_vf": "OPEN",
                "type_richness": "OPEN",
                "evidence_summary": (
                    "Finite quotients are solvable (orders 3*2^m), so "
                    "non-solvability cannot be seen at a finite level. "
                    "ell_n=2+floor(log2 n) through n=8 predicts "
                    "unbounded derived length (hence non-solvable) and "
                    "exponential delta; G^{(4)}!=1 already proves "
                    "ell(G)>=5. Constant Frattini/derived rank-3 profile "
                    "through n<=7 suggests finite-rank/pro-2-analytic "
                    "behaviour rather than free-group behaviour, but no "
                    "proof of non-virtual-freeness or non-solvability."
                ),
                "Dprime_NF_threat": (
                    "Since G is not level-transitive, it does not "
                    "threaten D'-NF-LT. If it is non-solvable and not "
                    "virtually free and ell_n=2+floorlog2 n persists, it "
                    "would refute D'-NF-general (exponential delta). "
                    "That conditional threat remains OPEN."
                ),
            },
        },
        "CSP_Basilica_optional": {
            "GS3_r3": ("level-4 containment St(3)_4<=G_4'' true; "
                       "structural lift OPEN"),
            "FG_r3": "OPEN",
            "Grigorchuk_r4": "OPEN",
            "Basilica_WB_R": "GOAL (unchanged)",
            "a3_exact_Gn_AB": "optional auxiliary unchanged",
        },
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
