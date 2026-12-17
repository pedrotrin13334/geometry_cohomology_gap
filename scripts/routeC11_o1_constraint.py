#!/usr/bin/env python3
"""Route C11: record the solvable/p-group constraint o_{Q'}=1 => Q' abelian.

Reads C8 branch layer data (where N=G_n') and tabulates the outer index
o_N for nonabelian derived layers; all observed values are >1, consistent
with the algebraic constraint.  Also records the C8 wreath counterexample
fact that its trivial-outer N is not Q' (Q'=N' is abelian).

Writes only output/routeC11_o1_constraint.json.
"""
import json
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C8 = os.path.join(ROOT, "output", "routeC8_abelian_layers.json")
OUT = os.path.join(ROOT, "output", "routeC11_o1_constraint.json")


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC11_o1_constraint",
        "theorem": (
            "Let Q be a finite solvable group and N=Q' nonabelian. Then "
            "o_N=[Q:N C_Q(N)] > 1. Proof: if o_N=1 then Q=N C_Q(N)=N C; "
            "N and C commute, so N=Q'=N'[C,C] and [C,C]<=N cap C=Z(N); "
            "hence N=N' Z(N), so N/Z(N) equals its own derived subgroup "
            "and is a finite solvable perfect group, hence trivial; then "
            "N=Z(N) is abelian, contradiction."),
    }
    rows = []
    if os.path.exists(C8):
        d = json.load(open(C8))
        recs = d.get("branch_layers", []) + [d.get("a2t_e18bc378b8_L2", {})]
        for r in recs:
            if not r or "label" not in r:
                continue
            rows.append({
                "label": r["label"],
                "N_order": r["layer_order_N"],
                "N2_order": r["second_derived_order"],
                "N_abelian": r["N_abelian"],
                "o_N": r["o_N"],
                "H_V": r["H_V"],
                "o_N_gt_1_when_N_nonabelian": (
                    r["N_abelian"] or (r["o_N"] is not None and r["o_N"] > 1)),
            })
    result["branch_rows"] = rows
    result["wreath_note"] = (
        "In C8-6 Q=N x C_p with N=C_p wr C_{p^e} (nonabelian): Q'=N' is "
        "abelian, so N is NOT Q'. The trivial outer index o_N=1 occurs "
        "for a non-derived normal subgroup, not for the derived subgroup "
        "used in Route C C-MH2.")
    result["seconds"] = round(time.time() - t0, 3)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
