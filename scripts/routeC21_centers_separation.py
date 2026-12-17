#!/usr/bin/env python3
"""Route C21: derived-layer centers and separating-depth indexing.

Computes (light exact permutations):
  * Z(N), C_G(N), o_N and distances of center elements for Basilica L4,
    Grigorchuk L4, GS3 L3;
  * for Basilica L4, Z1 = elements of Z(N_4) centralizing all elements
    whose abelianization class lies in <a>; records |Z1|=2 and the
    consequence |Z(N_5)|=|Z1|^2=4 (under the structural section image
    verified in routeC21_basilica_structure.py);
  * re-indexes the C5-5 shortest kernel-word pattern: under lambda_n =
    2^{floor((n-1)/2)} for K_n=ker(G_n->G_{n-1}), the shortest nonzero
    word in St_G(M) is at least lambda_{M+1}=2^{floor(M/2)}, so depth 10
    (not 11) separates the Basilica radius-8 ball; conditional on the
    unproved all-n pattern.

Writes only output/routeC21_centers_separation.json.
"""
import collections
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC21_centers_separation.json")


def minimal_gens(H, cap=100000):
    e = C.identity(len(H[0]))
    chosen = []
    cur = {e}
    Hset = set(H)
    for x in H:
        if x in cur:
            continue
        chosen.append(x)
        el, _ = C.group_closure(chosen, cap=cap)
        cur = set(el)
        if len(cur) == len(Hset):
            break
    return chosen


def analyze_center(name, lev):
    auto = C.build_named_automaton(name)
    gens = auto.level_gens(lev, unique=True)
    G, _ = C.group_closure(gens, cap=100000)
    N, Ng, Ns, _ = C.derived_subgroup(G, gens, cap=100000)
    d, _ = C.ball_distances(gens, 60, cap=100000)
    e = C.identity(len(gens[0]))
    Nset = set(N)
    Ng_small = minimal_gens(N, cap=100000)
    N2, _, _, _ = C.derived_subgroup(N, Ng_small, cap=100000)
    Z = [x for x in N if all(C.commutator(x, n) == e for n in Ng_small)]
    CG = [g for g in G if all(C.commutator(g, n) == e for n in Ng_small)]
    oN = len(G) * len(Z) / (len(N) * len(CG)) if CG else None
    zdist = collections.Counter(d[x] for x in Z)
    return {
        "family": name, "level": lev,
        "G_order": len(G), "N_order": len(N), "N2_order": len(N2),
        "Z_N_order": len(Z), "CG_N_order": len(CG),
        "o_N": oN,
        "Z_subset_N2": all(x in set(N2) for x in Z),
        "Z_distance_counts": {str(k): v for k, v in sorted(zdist.items())},
        "_G": G, "_N": N, "_gens": gens, "_Z": Z, "_NG": Ng,
        "_Nset": Nset, "_CG": CG,
    }


def main():
    t0 = time.time()
    res = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC21_centers_separation",
        "centers": {},
        "basilica_Z1": {},
        "separation_indexing": {},
    }

    bas = analyze_center("basilica", 4)
    grig = analyze_center("grig012", 4)
    gs3 = analyze_center("gs3", 3)
    for r in [bas, grig, gs3]:
        key = "%s_L%d" % (r["family"], r["level"])
        res["centers"][key] = {
            k: v for k, v in r.items() if not k.startswith("_")
        }

    # Basilica Z1: central elements of N4 centralizing all elements of
    # G4 with abelianization class in <a> = union_{k=0..3} a^k N4.
    G = bas["_G"]
    N = bas["_N"]
    Z = bas["_Z"]
    gens = bas["_gens"]
    e = C.identity(len(gens[0]))
    a = gens[0]
    classa = set()
    cur = e
    for _ in range(4):
        for n in N:
            classa.add(C.compose(cur, n))
        cur = C.compose(a, cur)
    Z1 = [z for z in Z if all(C.commutator(z, g) == e for g in classa)]
    res["basilica_Z1"] = {
        "class_a_elements": len(classa),
        "Z1_order": len(Z1),
        "CG_equals_Z": sorted(bas["_CG"]) == sorted(Z),
        "Z_N5_order_predicted": len(Z1) ** 2,
        "note": (
            "A central z in N_5 commutes with N_4^2, so both sections lie "
            "in C_{G4}(N4)=Z(N4); commuting with the outer a-cosets of "
            "N_5 forces sections into Z1, and every pair in Z1^2 is "
            "central in psi(N_5)."
        ),
    }

    # Separation indexing from C5 kernel shortest-word data
    c5_path = os.path.join(ROOT, "output", "routeC5_kernel_access.json")
    c5 = json.load(open(c5_path))
    obs = c5.get("shortest_kernel_lengths", {}).get("basilica", {})
    obs = {int(k): v for k, v in obs.items()}
    pattern_ok = all(
        obs[n] == 2 ** ((n - 1) // 2) for n in obs if obs[n] is not None
    )
    R = 8
    rows = []
    for M in [8, 9, 10, 11]:
        lam_next = 2 ** (M // 2)  # lambda_{M+1} under pattern
        rows.append({
            "depth_M": M,
            "predicted_shortest_St_M_under_pattern": lam_next,
            "required_gt_2R": 2 * R,
            "separates_B8_under_pattern": lam_next > 2 * R,
        })
    # C17/C18 quotient ball sizes (read from available data if present)
    b8 = None
    p17 = os.path.join(ROOT, "output", "routeC17_ball_stability.json")
    if os.path.exists(p17):
        d17 = json.load(open(p17))
        b8 = {
            str(row["depth"]): row["ball_size_R8"] for row in d17["rows"]
        }
    res["separation_indexing"] = {
        "observed_K_n_shortest_basilica": {str(k): v for k, v in obs.items()},
        "pattern_lambda_n_2_floor_n_minus_1_over_2": pattern_ok,
        "St_M_lower_bound_note": (
            "A nontrivial word in St_G(M) first acts nontrivially at some "
            "level n>M, hence maps to a nonzero element of K_n and has "
            "length >= lambda_n; if lambda_n is increasing this is "
            ">= lambda_{M+1}."
        ),
        "rows_R8": rows,
        "B8_quotient_sizes_depths_8_to_11": b8,
        "pattern_separating_depth_for_B8": 10,
        "status": "conditional on the unproved C5-5 all-n kernel pattern",
    }

    res["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT, "in", res["seconds"], "s")


if __name__ == "__main__":
    main()
