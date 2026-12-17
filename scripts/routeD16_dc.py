#!/usr/bin/env python3
"""Route D16 D-C audit: infinite rigid stabilizers for GS3 and Basilica
from standard regular/weak branch inputs; exponential-family gate status.

Writes output/routeD16_dc.json only.  Pure bookkeeping/light check.
"""

from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD16_dc.json")


def main():
    # D15-1 rigid word h in GS3 (a,t generators; A=a^-1,T=t^-1)
    h = "tATATATAtAtA"
    sa = sum(1 if ch == "a" else -1 if ch == "A" else 0 for ch in h)
    st = sum(1 if ch == "t" else -1 if ch == "T" else 0 for ch in h)
    out = {
        "source": "routeD16_dc",
        "GS3": {
            "rigid_word_h": h,
            "abelianization_exponents_mod3": [sa % 3, st % 3],
            "infinite_rigid_stabilizer": {
                "statement": ("rist_GS3(v) is infinite for every vertex v; "
                              "in particular |rist_GS3(0)|=infinity."),
                "proof": ("GS3 is regular branch over K=G' (standard "
                          "literature input recorded in A8/A9 ledger): "
                          "K<=St_G(1), K finite index 9, and "
                          "K^3 <= psi(K). Since action is faithful and "
                          "psi injective on St_G(1), for every k in K "
                          "there is h_k in K<=G with sections (k,1,1). "
                          "Then h_k fixes branches 1 and 2 pointwise, "
                          "so h_k in rist_G(0); k -> h_k is injective. "
                          "K=G' is finite index in infinite G, hence "
                          "infinite. Conjugating by words moving the "
                          "root gives infinitely many elements in "
                          "rist(v) for every v. PROVED using standard "
                          "regular branch input."),
                "label": "PROVED (standard regular-branch input)",
            },
            "type_rich_gate": (
                "Still OPEN: infinite rigid stabilizer alone does not "
                "produce a realizable exponential new-sphere-type "
                "family; the D3-6/D15-2 multiset wall remains the "
                "obstruction to the naive rigid-decoration route."),
        },
        "Basilica": {
            "infinite_rigid_stabilizer": {
                "statement": "rist_B(v) is infinite for every vertex v.",
                "proof": ("By C12-4 (PROVED from Mealy recursion), "
                          "G' x G' <= psi(G' cap St(1)); in particular "
                          "for every g in G' the section tuple (g,1) "
                          "is realized by some h_g in G' cap St(1). "
                          "Then h_g fixes branch 1 pointwise, so "
                          "h_g in rist_B(0), and g -> h_g is injective. "
                          "B'=G' is infinite since B/B' ~ Z^2 (C12-4/D6-3). "
                          "Conjugates give infinite rist(v)."),
                "label": ("PROVED using C12-4 weak-branch identities "
                          "(with C12-4 PROVED in ledger)"),
            },
            "B_prime_localization": (
                "Still OPEN/GOAL: B/B' ~ Z^2 infinite index blocks "
                "finite-index depth-1 localization (D6-3/D7-2/D8-2/"
                "D9-2/A10-RA34); weak-branch only gives direct copies."
            ),
        },
        "D_C_gate": {
            "statement": "Infinite rigid stabilizers + not VS => type-rich.",
            "status": ("Infinite rigid stabilizers for GS3 and Basilica "
                       "are now proved (modulo the standard branch "
                       "literature inputs). The remaining gate is a "
                       "realizable exponential new-type family or a "
                       "rigorous type-poor obstruction; both OPEN/GOAL."),
            "label": "partial PROVED / GOAL",
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
