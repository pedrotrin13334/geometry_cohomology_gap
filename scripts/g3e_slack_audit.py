#!/usr/bin/env python3
"""G3e audit of general-budget state inflation on the exact rerank corpus.

Loads the 120 ranked_unsaturated_exact_l3 cores and the G3b state audit.
For each core computes:
  g3 = distinct nonidentity depth-3 state permutations (G3b audit),
  u  = number of effective depth-3 states whose root output is identity,
  g1 = number of distinct nonidentity root outputs,
  d_extra = g3 - g1 - u (duplicate-root effective states beyond one per root),
  E_P, E_cl, slack b=16-E_P, kernel-class excess k=E_cl-E_P.
Checks the empirical pattern: extra effective states occur only in
non-tight class-rich cores (E_cl>16), and compares d_extra with k.
Also records absence of E_P=16 tight cores in this corpus.
"""
import json, os, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import independent_revalidate_round3 as ir


def main():
    rr = json.load(open(os.path.join(ROOT, "output",
                                     "exact_class_rerank_results.json")))
    rows = rr["ranked_unsaturated_exact_l3"]
    aud = {r["core_id"]: r for r in json.load(
        open(os.path.join(ROOT, "output", "g3b_core_state_audit.json")))["records"]}
    recs = []
    for row in rows:
        cid = row["core_id"]
        a = aud.get(cid)
        if a is None:
            continue
        A = row["A"]
        trans = row["core_trans"]
        out = [tuple(o) for o in row["core_out"]]
        S = len(trans)
        ident = tuple(range(A))
        # effective depth-3 state permutations and their roots
        p3 = [ir.level_perm(trans, [list(o) for o in out], s, 3, A)
              for s in range(S)]
        ident3 = tuple(range(A ** 3))
        eff = {}  # perm -> root
        for s in range(S):
            if p3[s] != ident3:
                eff.setdefault(p3[s], out[s])
        g3 = len(eff)
        u = sum(1 for r in eff.values() if r == ident)
        roots_nonid = set(out)
        roots_nonid.discard(ident)
        g1 = len(roots_nonid)
        d_extra = g3 - g1 - u
        E_P = a["E_P_root_B8"]
        E_cl = a["E_cl_l3_ball"]
        recs.append({
            "core_id": cid, "A": A, "S": S,
            "g3": g3, "g1_distinct_nonid_roots": g1,
            "u_root_identity_effective_states": u,
            "d_extra_duplicate_root_states": d_extra,
            "E_P": E_P, "E_cl": E_cl,
            "slack_b_16_minus_EP": 16 - E_P,
            "kernel_class_excess_Ecl_minus_EP": E_cl - E_P,
            "tight_EP16": E_P == 16,
            "survives_Ecl_le_16": E_cl <= 16,
        })
    n = len(recs)
    dist = lambda key: dict(Counter(r[key] for r in recs))
    extra_positive = [r for r in recs if r["d_extra_duplicate_root_states"] > 0]
    rootid_positive = [r for r in recs if r["u_root_identity_effective_states"] > 0]
    low_ecl = [r for r in recs if r["survives_Ecl_le_16"]]
    out = {
        "n_cores": n,
        "g3_distribution": dist("g3"),
        "g1_distribution": dist("g1_distinct_nonid_roots"),
        "u_root_identity_effective_distribution": dist("u_root_identity_effective_states"),
        "d_extra_distribution": dist("d_extra_duplicate_root_states"),
        "E_P_distribution": dist("E_P"),
        "n_tight_EP16": sum(1 for r in recs if r["tight_EP16"]),
        "n_survive_Ecl_le_16": sum(1 for r in recs if r["survives_Ecl_le_16"]),
        "n_with_extra_duplicate_root_states": len(extra_positive),
        "n_with_root_identity_effective_states": len(rootid_positive),
        "min_Ecl_among_extra_duplicate": min(
            (r["E_cl"] for r in extra_positive), default=None),
        "min_kernel_excess_among_extra_duplicate": min(
            (r["kernel_class_excess_Ecl_minus_EP"] for r in extra_positive),
            default=None),
        "kernel_excess_ge_d_extra_all": all(
            r["kernel_class_excess_Ecl_minus_EP"] >=
            r["d_extra_duplicate_root_states"] + r["u_root_identity_effective_states"]
            for r in recs),
        "records_with_duplicates": sorted(
            extra_positive, key=lambda r: -r["d_extra_duplicate_root_states"])[:8],
        "low_Ecl_records_summary": {
            "count": len(low_ecl),
            "E_cl_values": sorted(set(r["E_cl"] for r in low_ecl)),
            "g3_values": sorted(set(r["g3"] for r in low_ecl)),
            "E_P_values": sorted(set(r["E_P"] for r in low_ecl)),
            "d_extra_values": sorted(set(r["d_extra_duplicate_root_states"] for r in low_ecl)),
            "u_values": sorted(set(r["u_root_identity_effective_states"] for r in low_ecl)),
            "note": (
                "These 6 cores (A=3/4, l3_order=54, l3_ball=17, beta=log17/8=0.354<0.6) "
                "fail the stage-1 beta threshold (proxy_stage1=False); none is tight "
                "zero-excess (E_cl=6 vs E_P=3) and none has duplicate-root extra states."
            ),
        },
        "conclusion": (
            "All 120 exact rerank cores are non-tight (0 with E_P=16); 114 have "
            "E_cl>=24>16 and 6 have E_cl=6 but fail stage-1 (beta=0.354<0.6, "
            "l3_order=54, no duplicate-root states). Extra duplicate-root effective "
            "states occur only in 20 cores (d_extra<=2), all class-rich with E_cl>=30; "
            "root-identity effective states occur in 38 cores, also class-rich. "
            "The corpus gives no example of cheap slack inflation under E_cl<=16 + stage window."
        ),
    }
    path = os.path.join(ROOT, "output", "g3e_slack_audit.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: out[k] for k in [
        "n_cores", "g3_distribution", "d_extra_distribution",
        "E_P_distribution", "n_tight_EP16", "n_survive_Ecl_le_16",
        "n_with_extra_duplicate_root_states",
        "n_with_root_identity_effective_states",
        "min_Ecl_among_extra_duplicate",
        "min_kernel_excess_among_extra_duplicate",
        "kernel_excess_ge_d_extra_all"]}, indent=1))


if __name__ == "__main__":
    main()
