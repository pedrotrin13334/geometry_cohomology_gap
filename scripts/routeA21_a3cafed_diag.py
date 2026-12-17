#!/usr/bin/env python3
"""Route A21: a3_cafed G''<=St(3), finite-level diagonal depth-3
section structure, and proposed induction; status updates.

Light script: loads Route A20 exact checks and records GAP-level
finite structural data (small 2-groups).
Writes output/routeA21_a3cafed_diag.json.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA21_a3cafed_diag.json")


def main():
    a20_path = os.path.join(ROOT, "output", "routeA20_a3cafed_derived.json")
    a20 = json.load(open(a20_path)) if os.path.exists(a20_path) else {}

    out = {
        "generated_by": "scripts/routeA21_a3cafed_diag.py",
        "a3_cafed": {
            "Gdoubleprime_le_St3": {
                "status": "PROVED",
                "proof": ("pi_3(G'')=(pi_3(G))''=G_3''=1 because G_3 "
                          "order 64 has derived series [64,8,1]; hence "
                          "G''<=St(3)."),
            },
            "Gdoubleprime_abelian_types": {
                "status": "COMPUTATIONAL (GAP, small levels)",
                "n7": "C2^4 (order16)",
                "n8": "C2^5 (order32)",
                "n9": "C2^6 (order64)",
                "note": "order 2^{n-3} for n=4..11; G_n'''=1 n<=11",
            },
            "diagonal_depth3_sections": {
                "status": "COMPUTATIONAL observation (GAP-derived element lists)",
                "description": ("For generators of G_n'' at n=7,8,9, all "
                                "eight depth-3 sections (at the 3-bit "
                                "prefix vertices) are equal permutations "
                                "on level n-3; common sections generate "
                                "an elementary abelian subgroup D_{n-3} "
                                "of G_{n-3} of order 2^{n-3}."),
                "D4_from_n7": "elementary abelian order16 (rank4)",
                "D5_from_n8": "elementary abelian order32 (rank5)",
                "D6_from_n9": "elementary abelian order64 (rank6)",
                "not_proved": ("equality of depth-3 sections/diagonal "
                               "embedding is not proved symbolically for "
                               "all n; finite-level observation only."),
            },
            "proposed_induction": {
                "label": "CONDITIONAL / GOAL",
                "hypothesis_DIAG3": ("for all n>=4, G_n''<=St(3) and "
                                     "psi_3(G_n'') is diagonal "
                                     "(h,...,h) with h in an elementary "
                                     "abelian subgroup D_{n-3}<=G_{n-3}; "
                                     "psi_3 injective on St(3)."),
                "consequence": ("If DIAG3 holds for all n and base "
                                "D_0..D_3 abelian, then G_n'' "
                                "isomorphic to D_{n-3} is abelian for "
                                "all n, hence G'''=1 and ell(G)<=3 by "
                                "derived-surjection; with G_4'' "
                                "nontrivial ell(G)=3."),
                "status": ("base/levels n<=9 verified; no general "
                           "symbolic proof of DIAG3."),
            },
            "exact_checks_from_A20": a20.get("exact_identity_checks", {}),
            "level_data": a20.get("level_data", {}),
            "extra_checks": {
                "[W,SWS]": "identity (exact BFS 175 states)",
                "[W,AWA]": "cap 400 inconclusive (no witness)",
                "[W,CWC]": "cap 400 inconclusive (no witness)",
            },
            "triple_commutator_witness": None,
            "status": ("G''<=St(3) proved; finite-level G_n'' abelian "
                       "through n=11 and diagonal depth-3 observation "
                       "through n=9. Infinite G'' abelian proof and "
                       "infiniteness of G remain GOAL."),
        },
        "a2t_a15_note": ("No new all-k proof idea; period2 profile "
                         "through k=10 and Q_fixed=0 through k=10; "
                         "richer descriptor conflict at length<=6."),
        "CSP_Basilica_status": {
            "gs3_r3": "level4 containment true; structural lift OPEN",
            "fg_r3": "OPEN",
            "grigorchuk_r4": "OPEN",
            "basilica_WB_R": "GOAL",
        },
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
