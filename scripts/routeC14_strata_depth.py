#!/usr/bin/env python3
"""Route C14: lower-central depth/stratum count bookkeeping.

Reads C12/C13 outputs and records lower-central class c(Q), the trivial
bound c(Q)<=log_p|Q|, and the maximum per-stratum contribution to the
stratified d_N lower bound at small levels.

Writes only output/routeC14_strata_depth.json.
"""
import json
import math
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC14_strata_depth.json")


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC14_strata_depth",
        "observation": (
            "For finite p-group Q, class c(Q) <= log_p|Q|; for p-group "
            "level quotients Q<=W_n(a) at critical depth a^n<=CR, "
            "log_p|Q|<=log_p|W_n(a)|=O(a^n)=O(R). Thus the number of "
            "nontrivial lower-central strata is at most O(R), which is "
            "subexponential in R. Any exponential stratified d_N lower "
            "bound must therefore come from at least one stratum with "
            "exponentially large mass/class-bound ratio (not just from "
            "polynomially many fixed-strata contributions)."),
    }
    c12 = os.path.join(ROOT, "output", "routeC12_lower_central.json")
    c13 = os.path.join(ROOT, "output", "routeC13_strata_masses.json")
    groups = {}
    if os.path.exists(c12):
        d = json.load(open(c12))
        for g in d.get("groups", []):
            ordv = g["group_order"]
            orders = g.get("lower_central_orders", {})
            # class = largest index before trivial-1; use keys with size>1
            nontriv = [int(k) for k, v in orders.items() if int(v) > 1]
            c = max(nontriv) if nontriv else 0
            groups[g["label"]] = {
                "group_order": ordv,
                "lower_central_nontrivial_max_index": c,
                "log2_order": math.log2(ordv),
                "class_le_log2_order": c <= math.log2(ordv) + 1e-9,
                "orders": orders,
            }
    if os.path.exists(c13):
        d = json.load(open(c13))
        for g in d.get("groups", []):
            label = g["label"]
            rec = groups.setdefault(label, {})
            per_rows = []
            for r in g.get("rows", []):
                vals = [v["weighted_contribution"]
                        for v in r.get("strata", {}).values()]
                per_rows.append({
                    "R": r["R"], "L_size": r["L_size"],
                    "num_strata_meeting_L": len(vals),
                    "max_stratum_contribution": max(vals) if vals else 0.0,
                    "sum_stratum_contributions":
                        sum(vals),
                })
            rec["strata_rows"] = per_rows
    result["groups"] = groups
    result["seconds"] = round(time.time() - t0, 3)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
