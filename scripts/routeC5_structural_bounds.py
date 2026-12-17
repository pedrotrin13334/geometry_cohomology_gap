#!/usr/bin/env python3
"""Route C5 structural fusion-defect and double-defect audit.

1. Verifies the wreath-product exponent bound E_n <= L_d^n and computes the
   critical-depth polynomial bound F_N(R) <= L_d^{n r} = O(R^{r log_d L_d}).
2. Checks it against exact small branch/a2t data from Route C4.
3. Computes the inner N-class-size defect M_N(R) = max_{x in L_R} |x^N cap L_R|
   and the exact double-defect identity
       |L_R| <= M_N(R) * d_N(L_R) = M_N(R) * F_N(R) * c_N(L_R)
   on small branch groups.

Writes only output/routeC5_structural_bounds.json.
"""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC5_structural_bounds.json")
FUSION_OUT = os.path.join(ROOT, "output", "routeC4_fusion_defect.json")


def lcm_upto(d):
    x = 1
    for k in range(1, d + 1):
        x = x * k // math.gcd(x, k)
    return x


def perm_cycle_order(p):
    seen = [False] * len(p)
    order = 1
    for i in range(len(p)):
        if seen[i]:
            continue
        j = i
        l = 0
        while not seen[j]:
            seen[j] = True
            j = p[j]
            l += 1
        order = order * l // math.gcd(order, l)
    return order


def group_exponent(G):
    exp = 1
    for g in G:
        o = perm_cycle_order(g)
        exp = exp * o // math.gcd(exp, o)
    return exp


def inner_defect_rows(name, lev, Rmax=8):
    auto = C.build_named_automaton(name)
    gens = auto.level_gens(lev, unique=True)
    G, ok = C.group_closure(gens, cap=6000)
    if not ok:
        return None
    N_list, N_gens, N_set, N_ok = C.derived_subgroup(G, gens, cap=6000)
    dist, comp = C.ball_distances(gens, Rmax, cap=6000)
    # N-conjugacy classes inside N
    gen_pairs = [(g, C.inv(g)) for g in N_gens]
    cls_of = {}
    classes = []
    for x in N_list:
        if x in cls_of:
            continue
        cid = len(classes)
        orb = {x}
        cls_of[x] = cid
        q = [x]
        while q:
            z = q.pop()
            for g, gi in gen_pairs:
                y = C.compose(C.compose(g, z), gi)
                if y not in orb:
                    orb.add(y)
                    cls_of[y] = cid
                    q.append(y)
        classes.append(orb)
    # also Q-orbits on N for outer defect
    rows = []
    for R in range(Rmax + 1):
        L = [x for x, d in dist.items() if d <= R and x in N_set]
        if not L:
            continue
        counts = {}
        for x in L:
            cid = cls_of[x]
            counts[cid] = counts.get(cid, 0) + 1
        dN = len(counts)
        maxM = max(counts.values())
        avgM = len(L) / dN
        Qorbs = C.action_orbits(L, N_set, gens)
        cN = len(Qorbs)
        FN = dN / cN if cN else None
        rows.append({
            "R": R,
            "layer_mass": len(L),
            "d_N": dN,
            "avg_N_class_size_in_L": avgM,
            "max_N_class_size_in_L": maxM,
            "c_N": cN,
            "F_N": FN,
            "M_avg_times_F": avgM * FN if FN else None,
            "L_over_cN": (len(L) / cN) if cN else None,
        })
    return {
        "name": name, "level": lev,
        "group_order": len(G), "exponent": group_exponent(G),
        "N_order": len(N_list), "N_abelian": all(
            C.compose(x, y) == C.compose(y, x)
            for x in N_gens for y in N_gens) if N_gens else True,
        "rows": rows,
    }


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC5_structural_bounds",
    }
    # 1. L_d and critical-depth exponents.
    table = []
    for d in range(2, 9):
        Ld = lcm_upto(d)
        alpha = math.log(Ld) / math.log(d)
        table.append({
            "d": d, "L_d_lcm_1_to_d": Ld,
            "log_d_L_d": alpha,
            "critical_depth_exponent_degree_r": alpha,
        })
    result["wreath_exponent_bounds"] = table

    # 2. Check small existing groups against exponent and C5-1 bound.
    checks = []
    fusion = json.load(open(FUSION_OUT)) if os.path.exists(FUSION_OUT) else None
    branch_f = {}
    if fusion:
        for e in fusion.get("regular_branch_levels", []):
            branch_f[(e["name"], e["level"])] = e
    specs = [("basilica", 3, 2), ("basilica", 4, 2),
             ("grig012", 3, 4), ("grig012", 4, 4),
             ("gs3", 2, 2), ("gs3", 3, 2)]
    for name, lev, r_states in specs:
        auto = C.build_named_automaton(name)
        gens = auto.level_gens(lev, unique=True)
        G, ok = C.group_closure(gens, cap=6000)
        if not ok:
            continue
        exp_act = group_exponent(G)
        Ld = lcm_upto(auto.A)
        E_n = Ld ** lev
        bound = E_n ** r_states
        fe = branch_f.get((name, lev))
        actual_maxF = None
        if fe:
            vals = [r["F_N"] for r in fe.get("rows", [])
                    if r["F_N"] is not None]
            actual_maxF = max(vals) if vals else None
        checks.append({
            "name": name, "level": lev, "d": auto.A,
            "r_states_used": r_states,
            "group_order": len(G),
            "actual_exponent": exp_act,
            "L_d_pow_n_bound_on_exponent": E_n,
            "exponent_bound_ok": exp_act <= E_n,
            "F_N_bound_Ld_nr": bound,
            "actual_max_F_N_Rmax": actual_maxF,
            "F_N_bound_ok": (actual_maxF is None or actual_maxF <= bound),
        })
    result["small_group_bound_checks"] = checks

    # 3. Double-defect (inner N-class size) tables on branch groups.
    inner = []
    for name, lev in [("basilica", 3), ("basilica", 4),
                      ("grig012", 3), ("grig012", 4),
                      ("gs3", 2), ("gs3", 3)]:
        row = inner_defect_rows(name, lev, Rmax=8)
        if row:
            inner.append(row)
    result["inner_class_defect_tables"] = inner

    # 4. Summary of max inner defect and double product.
    summary = []
    for rec in inner:
        rows = [r for r in rec["rows"] if r["R"] >= 1]
        if not rows:
            continue
        last = rows[-1]
        summary.append({
            "name": rec["name"], "level": rec["level"],
            "N_order": rec["N_order"], "N_abelian": rec["N_abelian"],
            "R_last": last["R"],
            "layer_mass_last": last["layer_mass"],
            "d_N_last": last["d_N"],
            "c_N_last": last["c_N"],
            "F_N_last": last["F_N"],
            "avg_M_last": last["avg_N_class_size_in_L"],
            "max_M_last": last["max_N_class_size_in_L"],
            "L_over_cN_last": last["L_over_cN"],
        })
    result["inner_defect_summary"] = summary
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
