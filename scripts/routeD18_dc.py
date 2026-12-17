#!/usr/bin/env python3
"""Route D18 D-C gate audit: honest status update (GOAL / OPEN).

No new realizable exponential sphere-type family and no new locality
obstruction beyond the known multiset wall and Basilica B/B' infinite-index
obstruction were found.  This script records the gate state, the two proved
obstructions, toy multiset counts, and the new D-C candidate supplied by
Route D18's a3_094aa47880 result (infinite rigid stabilizers all-n).

Light, single-threaded. Writes output/routeD18_dc.json only.
"""
from __future__ import annotations
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD18_dc.json")


def main():
    q = 4
    toy = {}
    for R in (8, 16, 32):
        toy[str(R)] = {
            "ordered_free_assignments_q_pow_R": q ** R,
            "multiset_types_binom_R_plus_q_minus_1_R": math.comb(R + q - 1, R),
        }
    out = {
        "source": "routeD18_dc",
        "D_C_statement": (
            "Infinite rigid stabilizers and not virtually solvable => "
            "exponential/type-rich sphere-type variety."),
        "known_proved_obstructions": {
            "multiset_wall": {
                "statement": (
                    "Independent rigid decorations on disjoint branches "
                    "commute and produce only the disjoint-union multiset of "
                    "local cycle types.  Under type-poorness the number of "
                    "such multisets with total cost <= R is exp(o(R)); free "
                    "ordered assignments are not realizable."),
                "reference": "D3-6 / D6-2 / D15-2 / D17-6",
                "toy_counts": toy,
                "label": "PROVED OBSTRUCTION to the independent-decoration route",
            },
            "basilica_Bprime_localization": {
                "statement": (
                    "Basilica B/B' ~= Z^2 is infinite while level stabilizers "
                    "have finite index, so no level stabilizer lies in B'.  "
                    "The D3-5 finite-index depth-1 localization hypothesis for "
                    "K=B' fails."),
                "weak_branch_positive": (
                    "C12-4 gives G' x G' <= psi(G' cap St(1)), hence infinite "
                    "rigid stabilizers (D16-10; C12-4 identities rechecked D17-6)."),
                "label": "PROVED OBSTRUCTION",
            },
        },
        "new_D_C_candidate_from_D18": {
            "group": "a3_094aa47880",
            "facts": [
                "all-n pro-2 (D16-1)",
                "infinite torsion rigid stabilizer rist_G(0), with exact "
                "support depths 2n+9 for q_n lifts (PROVED D18; see "
                "output/routeD18_a3.json)",
            ],
            "consequence": (
                "If a3_094aa47880 is not virtually solvable, D-C predicts it "
                "is type-rich; conversely a type-poor non-VS quotient would "
                "refute D-C.  Its solvability/virtual freeness is OPEN."),
            "label": "NEW CANDIDATE / OPEN",
        },
        "status": {
            "realizable_exponential_sphere_type_family": "GOAL / OPEN",
            "locality_obstruction_beyond_known": (
                "None found; multiset wall and B/B' infinite index remain the "
                "only proved obstructions."),
            "D_C": "GOAL / OPEN",
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
