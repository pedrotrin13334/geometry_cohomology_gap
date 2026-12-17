#!/usr/bin/env python3
"""Route C4 metric-access diagnostics.

1. Exact lamplighter Q_10 layer balls up to R=12 (numpy BFS) and
   comparison with (a) RC3-6's 2^{R/6} word, (b) the sharpened
   one-sided telescoping construction 2^{R/4} (and its optimized p choice),
   (c) construction verification inside the actual ball.
2. Cyclotomic metabelian family access rate.
3. Regular-branch small-level layer-access ratios (loaded from the
   fusion-defect output when present).
4. Naive-addressing partition obstruction counts.

Writes only output/routeC4_metric_access.json.
"""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C
import routeC4_fusion_defect as FD

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC4_metric_access.json")
FUSION_OUT = os.path.join(ROOT, "output", "routeC4_fusion_defect.json")


def best_one_sided_subset_bound(R, pmax):
    """Max over p<=pmax of sum_{j<=floor((R-2p)/4)} C(p+1,j).

    This is the proved lower-bound count from sorted products of
    c_k = a^k c a^{-k}, k in {0,...,p}, using word cost 2 max(S)+4|S|.
    """
    best = {"p": 0, "s": 0, "count": 1, "bits": 0.0}
    for p in range(0, pmax + 1):
        s = (R - 2 * p) // 4
        if s < 0:
            continue
        s = min(s, p + 1)
        cnt = C.subset_leq_count(p + 1, s)
        bits = math.log2(cnt) if cnt > 0 else 0.0
        if bits > best["bits"]:
            best = {"p": p, "s": s, "count": cnt, "bits": bits}
    return best


def lamplighter_metric():
    res = FD.lamplighter_qn(10, Rmax=12)
    rows = []
    for r in res["rows"]:
        L = r["layer_mass"]
        R = r["R"]
        if L <= 1:
            continue
        p_lb = best_one_sided_subset_bound(R, min(9 - 1, R // 2))
        rows.append({
            "R": R,
            "layer_mass": L,
            "log2_layer": math.log2(L),
            "log2_over_R": math.log2(L) / R,
            "c3_analytic_lb": r["c3_analytic_lb"],
            "improved_construction_bits": p_lb["bits"],
            "improved_construction_p": p_lb["p"],
            "improved_construction_s": p_lb["s"],
            "improved_construction_count": p_lb["count"],
            "actual_over_C3": L / r["c3_analytic_lb"],
        })
    return {
        "n": res["n"], "N_rank": res["N_rank"],
        "o_N_action_image": res["o_N_action_image"],
        "action_companion_ok": res["action_companion_of_t_plus_1_pow_r"],
        "rows": rows,
        "construction_check": res["construction_check"],
        "seconds": res["seconds"],
    }


def cyclotomic_access():
    if not os.path.exists(FUSION_OUT):
        return None
    d = json.load(open(FUSION_OUT))
    out = []
    for x in d.get("metabelian_cyclotomic_counterexample", []):
        rows = []
        for r in x["rows"]:
            L = r["layer_mass"]
            if L <= 1:
                continue
            rows.append({
                "R": r["R"], "layer_mass": L,
                "log2_layer": math.log2(L),
                "log2_over_R": math.log2(L) / r["R"],
                "F_N": r["F_N"],
            })
        out.append({"d": x["d"], "group_order": x["group_order"],
                    "rows": rows})
    return out


def branch_layer_access():
    if not os.path.exists(FUSION_OUT):
        return None
    d = json.load(open(FUSION_OUT))
    out = []
    for e in d.get("regular_branch_levels", []):
        if "rows" not in e:
            continue
        rows = []
        for r in e["rows"]:
            if r["layer_mass"] > 1 and r["ball_size"] > 0:
                rows.append({
                    "R": r["R"],
                    "ball_size": r["ball_size"],
                    "layer_mass": r["layer_mass"],
                    "layer_over_ball": r["layer_mass"] / r["ball_size"],
                    "log2_layer": math.log2(r["layer_mass"]),
                    "d_N": r["d_N"], "c_N": r["c_N"], "F_N": r["F_N"],
                })
        out.append({
            "name": e["name"], "level": e["level"],
            "group_order": e.get("group_order"),
            "N_order": e.get("N_order"),
            "N_abelian": e.get("N_abelian"),
            "access_rows": rows,
        })
    return out


def naive_addressing_obstruction(Rmax=40):
    """Number of subsets of distinct depths j=1,2,... with sum j <= R
    (partitions into distinct parts), illustrating sqrt(R) growth of naive
    disjoint conjugate addressing."""
    # dp counts subsets by total depth
    dp = [0] * (Rmax + 1)
    dp[0] = 1
    for j in range(1, Rmax + 1):
        for s in range(Rmax, j - 1, -1):
            dp[s] += dp[s - j]
    # cumulative count of subsets with sum <= R
    cum = []
    total = 0
    for R in range(Rmax + 1):
        total += dp[R]
        if R in (4, 8, 12, 16, 20, 24, 28, 32, 40):
            cum.append({
                "R": R, "subset_count": total,
                "log2_count": math.log2(total) if total > 1 else 0.0,
                "log2_over_R": (math.log2(total) / R) if R else 0.0,
            })
    return {
        "comment": "distinct-depth disjoint conjugate addressing; partition growth",
        "rows": cum,
    }


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC4_metric_access",
    }
    print("[1] lamplighter Q_10 exact access to R=12 ...", flush=True)
    result["lamplighter_metric_access"] = lamplighter_metric()
    print("[2] cyclotomic access ...", flush=True)
    result["cyclotomic_metric_access"] = cyclotomic_access()
    print("[3] branch-layer access ratios ...", flush=True)
    result["branch_layer_access"] = branch_layer_access()
    print("[4] naive addressing obstruction ...", flush=True)
    result["naive_addressing_obstruction"] = naive_addressing_obstruction()
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
