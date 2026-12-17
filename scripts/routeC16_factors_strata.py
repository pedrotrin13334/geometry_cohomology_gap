#!/usr/bin/env python3
"""Route C16: lower-central factor-size obstruction for stratified d_N.

If all lower central factors |gamma_j/gamma_{j+1}| are subexponential in
R uniformly (in particular bounded), then in a just-infinite branch
tower the C12-1 stratified d_N lower bound is subexponential in R:
for each stratum, either B_j=|gamma_{j+2}| gives ratio <=
|gamma_j/gamma_{j+2}| <= M^2 = exp(o(R)), or B_j=|N'| gives ratio
<= |Q|/|N'| <= C'' (constant); and there are at most c(Q)=O(R)
strata.  Exponential stratified d_N therefore requires some lower
central factor to be exponentially large in R.

Computes factor sizes for the small branch groups (reading C12 output)
and small lower-central class data.

Writes only output/routeC16_factors_strata.json.
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC16_factors_strata.json")


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC16_factors_strata",
        "theorem": (
            "Let Q=G_n be a p-group level quotient with exponent "
            "E<=poly(R) at critical depth. Let M=sup_j "
            "|gamma_j(Q)/gamma_{j+1}(Q)|. If log M=o(R), then in a "
            "just-infinite branch tower (|Q|/|N'|=O(1)) the C12-1 "
            "stratified d_N lower bound is at most O(R)*max(O(1),M^2) = "
            "exp(o(R)), so it cannot yield exponential d_N. Hence "
            "exponential d_N via lower-central stratification requires "
            "some lower central factor of exponential size exp(Theta(R))."),
    }
    rows = []
    c12 = os.path.join(ROOT, "output", "routeC12_lower_central.json")
    if os.path.exists(c12):
        d = json.load(open(c12))
        for g in d.get("groups", []):
            orders = {int(k): int(v)
                      for k, v in g.get("lower_central_orders", {}).items()}
            maxk = max(orders) if orders else 0
            factors = {}
            for k in range(1, maxk + 1):
                if k in orders and (k + 1) in orders:
                    factors[str(k)] = orders[k] // max(1, orders[k + 1])
            maxfac = max(factors.values()) if factors else None
            rows.append({
                "label": g["label"],
                "orders": orders,
                "factor_sizes_gamma_j_over_j_plus_1": factors,
                "max_factor": maxfac,
                "num_nontrivial_strata":
                    max([k for k, v in orders.items() if v > 1],
                        default=0),
            })
    result["small_level_factor_sizes"] = rows
    result["small_level_note"] = (
        "For basilica/grig L4 the factor sizes after gamma_2 are all 2 "
        "(max factor 16 including gamma_1/gamma_2), bounded; deep strata "
        "carry O(1) contributions and sum to O(class)=O(R) subexponential. "
        "No all-n upper bound on factor sizes is proved.")
    result["seconds"] = round(time.time() - t0, 3)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
