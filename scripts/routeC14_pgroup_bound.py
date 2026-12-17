#!/usr/bin/env python3
"""Route C14: check the proved p-group lower bound o_{Q'} >= p^2.

Consistency checks against existing small branch/scan data; no new heavy
group enumeration.  Also records the structural theorem (cyclic outer
action impossible) and the C12-3 non-p-group o_N=2 family.

Writes only output/routeC14_pgroup_bound.json.
"""
import json
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC14_pgroup_bound.json")


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC14_pgroup_bound",
        "theorem": (
            "Let Q be a finite p-group and N=Q' nonabelian. Then H=Q/(N "
            "C_Q(N)) is not cyclic, hence o_N=|H| >= p^2. Proof summary: "
            "if H cyclic pick t with Q=NC<t>. Mod Phi(N), V=N/Phi(N) is "
            "F_p-vector space; N'<=Phi(N), [C,C],[C,t] lie in Z(N), so "
            "V=(alpha-1)V+W with alpha=conj(t) and W=image(Z(N)). alpha "
            "is p-power order unipotent on V; W is alpha-invariant; on "
            "V/W, alpha-1 is surjective and nilpotent, forcing V=W; then "
            "N=Z(N)Phi(N), so N/Z(N)=Phi(N/Z(N)), impossible for "
            "nontrivial finite p-group; hence N abelian contradiction."),
    }
    checks = []
    c8 = os.path.join(ROOT, "output", "routeC8_abelian_layers.json")
    if os.path.exists(c8):
        d = json.load(open(c8))
        for r in d.get("branch_layers", []) + [d.get("a2t_e18bc378b8_L2", {})]:
            if not r or "label" not in r or r.get("N_abelian"):
                continue
            label = r["label"]
            # only p-group cases in binary/ternary branch families
            p = 2 if (label.startswith("basilica") or label.startswith("grig")) else (
                3 if label.startswith("gs3") else None)
            if p is None:
                continue
            checks.append({
                "label": label, "p": p, "o_N": r["o_N"],
                "lower_bound_p_sq": p * p,
                "ok": r["o_N"] >= p * p,
            })
    result["branch_checks"] = checks
    c13 = os.path.join(ROOT, "output", "routeC13_pgroup_search.json")
    if os.path.exists(c13):
        d = json.load(open(c13))
        scan = []
        for h in d.get("hits", []):
            ordv = h["order"]
            p = 2 if ordv % 2 == 0 else 3
            scan.append({"order": ordv, "id": h["id"], "p": p,
                         "o_N": h["o_N"], "p_sq": p * p,
                         "ok": h["o_N"] >= p * p})
        result["small_group_scan_checks"] = {
            "count": len(scan),
            "all_ok": all(x["ok"] for x in scan),
            "min_o_N_by_p": {
                "2": min([x["o_N"] for x in scan if x["p"] == 2], default=None),
                "3": min([x["o_N"] for x in scan if x["p"] == 3], default=None),
            },
        }
    result["c12_3_scope"] = (
        "C12-3 Q=W rtimes_alpha C_2 has order 2 p^m m, not a p-group, so "
        "o_N=2 does not contradict the p-group bound p^2; it cannot be a "
        "binary/ternary p-group level quotient with N=Q' nonabelian.")
    result["open"] = (
        "Whether o_N>=p^3 (p=2 suggests min 8 in order<=128 scan) or "
        "whether o_N=p^2 is attainable in some p-group remains GOAL.")
    result["seconds"] = round(time.time() - t0, 3)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
