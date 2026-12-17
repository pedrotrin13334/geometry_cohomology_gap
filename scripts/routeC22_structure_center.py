#!/usr/bin/env python3
"""Route C22: all-n Basilica section structure proof certificates and level-4
base checks for the all-n center recursion.

Verifies computationally (light, exact permutations):
  * level orders/abelianizations n=2,3,4 match Q_n = Z_{2^ceil(n/2)} x
    Z_{2^floor(n/2)}, and predicted order bits for n=5,6;
  * finite-level section identities b=(1,a), a^{-1}ba=(a,1), a^2=(b,b),
    c=[a,b]=(b a b^{-1}, a^{-1});
  * conjugation section formulas for root-fixing z: a^{-1} z a has sections
    (z1, b^{-1} z0 b), b^{-1} z b has sections (z0, a^{-1} z1 a);
  * exact level-4 center data used as induction base:
    |N4|=256, |Z(N4)|=4, C_{G4}(N4)=Z(N4),
    |H4|=|{z in Z(N4):[z,a]=1}|=2, |Z(G4)|=2 and Z(G4)=H4 subset N4.

Writes only output/routeC22_structure_center.json.
"""
import collections
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
from routeC21_basilica_structure import (
    analyze_level,
    coset_orders_and_labels,
    sections_at_root,
)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC22_structure_center.json")


def minimal_gens(H):
    e = C.identity(len(H[0]))
    chosen = []
    cur = {e}
    Hset = set(H)
    for x in H:
        if x in cur:
            continue
        chosen.append(x)
        el, _ = C.group_closure(chosen, cap=100000)
        cur = set(el)
        if len(cur) == len(Hset):
            break
    return chosen


def main():
    t0 = time.time()
    res = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC22_structure_center",
    }

    # S1 small-level checks and predicted order bits
    s1_rows = []
    for lev in [2, 3, 4]:
        auto, gens, G, N = analyze_level(lev)
        oa, ob, cosets, elem_label = coset_orders_and_labels(gens, G, N)
        p = 2 ** ((lev + 1) // 2)  # ceil(n/2)
        q = 2 ** (lev // 2)
        s1_rows.append({
            "level": lev,
            "G_order": len(G),
            "N_order": len(N),
            "Q_order": len(G) // len(N),
            "coset_order_a": oa,
            "coset_order_b": ob,
            "matches_S1": (oa == p and ob == q
                           and len(G) // len(N) == p * q),
        })
    # Predicted L_n = 2 L_{n-1} + floor(n/2), L_1=0, L_2=1
    L = {1: 0}
    for n in range(2, 8):
        L[n] = 2 * L[n - 1] + n // 2
    known_G_bits = {2: 3, 3: 6, 4: 12, 5: 23, 6: 45}
    rec_rows = []
    for n in range(2, 7):
        rec_rows.append({
            "n": n,
            "pred_log2_N": L[n],
            "pred_log2_G": L[n] + n,
            "known_log2_G": known_G_bits[n],
            "matches": L[n] + n == known_G_bits[n],
            "pred_coset_orders": [
                2 ** ((n + 1) // 2), 2 ** (n // 2)
            ],
        })
    res["S1_small_levels"] = s1_rows
    res["order_recurrence"] = rec_rows

    # Section identities at level 4 and section conjugation formulas
    auto, gens, G, N = analyze_level(4)
    a4, b4 = gens[0], gens[1]
    A4, B4 = C.inv(a4), C.inv(b4)
    gens3 = auto.level_gens(3, unique=True)
    a3, b3 = gens3[0], gens3[1]
    A3, B3 = C.inv(a3), C.inv(b3)
    e3 = C.identity(len(a3))

    def lsections(p, lev=4):
        return sections_at_root(p, 2, lev)[1]

    def prod(ps, lev=4):
        e = C.identity(2 ** lev)
        out = e
        for p in ps:
            out = C.compose(out, p)
        return out

    # word convention: product = compose left to right
    x1 = lsections(prod([A4, b4, a4]))                       # a^-1 b a
    x2 = lsections(prod([a4, a4]))                           # a^2
    cword = prod([a4, b4, A4, B4])                           # a b a^-1 b^-1
    xc = lsections(cword)
    ident_checks = {
        "b_sections": [lsections(b4)[0] == e3,
                       lsections(b4)[1] == a3],
        "a_inv_b_a_sections": [x1[0] == a3, x1[1] == e3],
        "a2_sections": [x2[0] == b3, x2[1] == b3],
        "commutator_c_sections": [
            xc[0] == C.compose(b3, C.compose(a3, C.inv(b3))),
            xc[1] == A3,
        ],
    }
    res["section_identity_checks"] = {
        k: all(v) for k, v in ident_checks.items()
    }

    # conjugation formulas on a nontrivial root-fixing sample
    conj_checks = {"tested": False}
    for z in G:
        root, secs = sections_at_root(z, 2, 4)
        if root == (0, 1) and secs[0] != e3 and secs[1] != e3:
            z0, z1 = secs
            w_a = prod([A4, z, a4])           # a^{-1} z a
            w_b = prod([B4, z, b4])           # b^{-1} z b
            sa = lsections(w_a)
            sb = lsections(w_b)
            pred_a0 = z1
            pred_a1 = C.compose(B3, C.compose(z0, b3))
            pred_b0 = z0
            pred_b1 = C.compose(A3, C.compose(z1, a3))
            conj_checks = {
                "tested": True,
                "a_conj_formula": (sa[0] == pred_a0
                                   and sa[1] == pred_a1),
                "b_conj_formula": (sb[0] == pred_b0
                                   and sb[1] == pred_b1),
            }
            break
    res["conjugation_formula_checks"] = conj_checks

    # Level-4 center base data
    N4, _, _, _ = C.derived_subgroup(G, gens, cap=100000)
    e4 = C.identity(2 ** 4)
    Ng = minimal_gens(N4)
    # Z(N4) = N4 ∩ C_G4(N4) = elements of G commuting with N4 generators
    CG_N = [g for g in G if all(C.commutator(g, x) == e4 for x in Ng)]
    Nset = set(N4)
    ZN = [x for x in N4 if all(C.commutator(x, g) == e4 for g in Ng)]
    ZG = [g for g in G if all(C.commutator(g, g0) == e4 for g0 in gens)]
    H4 = [z for z in ZN if C.commutator(z, a4) == e4]
    res["level4_center_base"] = {
        "G4_order": len(G),
        "N4_order": len(N4),
        "N4_min_gens": len(Ng),
        "CG_N_order": len(CG_N),
        "Z_N_order": len(ZN),
        "CG_N_equals_Z_N": sorted(CG_N) == sorted(ZN),
        "H4_order": len(H4),
        "Z_G_order": len(ZG),
        "Z_G_equals_H4": sorted(ZG) == sorted(H4),
        "Z_G_subset_N4": all(g in Nset for g in ZG),
        "Z_N_subset_N4_prime": None,
    }
    # optional N4' membership
    N4p, _, _, _ = C.derived_subgroup(N4, Ng, cap=100000)
    N4pset = set(N4p)
    res["level4_center_base"]["Z_N_subset_N4_prime"] = all(
        z in N4pset for z in ZN
    )
    res["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT, "in", res["seconds"], "s")


if __name__ == "__main__":
    main()
