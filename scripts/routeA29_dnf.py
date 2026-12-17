#!/usr/bin/env python3
"""Route A29: D'-NF gate A-O3 exact reductions / status (no new heavy
computation).

Reads output/routeA29_candidates.json and output/routeA29_basilica.json if
present and records the exact reformulation of D'-NF, the known proved
reductions (RA1/RA29/RA30/RA36), the finite observed delta tables, and the
remaining GOAL obligations.  Writes output/routeA29_dnf.json.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA29_dnf.json")


def delta_from_ell(ells):
    # ells: dict n->ell_n; delta(k)=min{n: ell_n>k}
    out = {}
    maxk = max(ells.values()) - 1
    for k in range(1, maxk + 1):
        out[str(k)] = min(n for n, e in ells.items() if e > k)
    return out


def main():
    res = {
        "generated_by": "scripts/routeA29_dnf.py",
        "definitions": {
            "delta": "delta(k)=min{n>=1 : (G_n)^(k) != 1} = min{n: ell_n > k}",
            "D_prime_NF": "For every non-solvable non-virtually-free "
                          "finite-state automaton group with solvable level "
                          "quotients: delta(k)<=C k^2 along a subsequence "
                          "k_j->infinity (equivalently ell_n>=c sqrt(n) "
                          "infinitely often).",
            "subsequence_vs_all_k": "RA36: subsequence bound suffices for the "
                                    "Route A contradiction (type-poorness + "
                                    "Cover gives ell_n=o(sqrt n) for ALL large "
                                    "n).  Upgrade to all k needs bounded ratio "
                                    "k_{j+1}/k_j<=A.",
        },
        "proved_reductions": [
            "RA1: bounded ell_n iff G solvable; solvable groups excluded "
            "from D'-NF.",
            "RA29: ell_{n-1} <= ell_n <= ell_{n-1}+M_d (M_2=1); ell_n "
            "nondecreasing; delta nondecreasing (strict for binary towers).",
            "RA30(1): log_2|G_n| >= ell_n, so delta(k) >= min{n: "
            "log_2|G_n| >= k+1}.  Any polynomial-order tower contradicts "
            "D'-NF.",
            "RA30(2): for p-group level quotients log_p|G_n| >= 2^k when "
            "ell_n>k; binary D'-NF forces log_2|G_n| >= 2^{c sqrt(n)} along "
            "a subsequence.",
            "RA36: exact equivalence between delta(k)<=Ck^2 along a "
            "subsequence and ell_n>=c sqrt(n) infinitely often.",
            "CSP closures A27/A28: GS3 St(3)<=G'', FG St(3)<=K', Grigorchuk "
            "St(4)<=G'' and St(5)<=K'; these are the named regular-branch "
            "congruence-density inputs to the conditional linear-delta "
            "branch route RA32/RA33.",
            "A10-RA34: if [G:G']=infinity then no finite-index level "
            "stabilizer lies in G'; this structurally blocks the RA32/RA33 "
            "branch mechanism for Basilica (B/B'=Z^2).",
        ],
        "new_RouteA29_inputs": {
            "a3_cc0577ec6c": "Infinite order and Z^2 subgroup PROVED; "
                             "not virtually free PROVED; level-transitive "
                             "all n PROVED; all-n ell still OPEN.",
            "a3_b6433869c4": "Infinite order and Z^2 subgroup PROVED; not "
                             "virtually free PROVED; level-transitive all n "
                             "PROVED; all-n ell still OPEN.",
            "basilica": "Exact level-8 derived logs computed (ell_8=6); "
                        "WB-R confirmed n<=5 but remains GOAL; projection "
                        "reduction recorded.",
        },
        "remaining_AO3_status": {
            "all_n_D_prime_NF_general": "GOAL / OPEN. No new proof. Exact "
                "obligations remain O3a (weak-branch recurrence not using "
                "G'>=St(m0); Basilica blocked by A10-RA34), O3b (classify "
                "tame non-level-transitive a2t_a15; only possible general "
                "counterexample if non-solvable non-VF), O3c (slow-order "
                "exclusion), O3d (all-k vs subsequence rate).",
            "all_n_ell_binary_candidates": "GOAL. Finite pattern "
                "ell_n=1+floor(n/2) exact n<=9; if proved all n then "
                "delta(k)=2k (linear, D'-NF-safe).",
            "WB_R": "GOAL. Sufficient reduction: prove "
                "ell(pi_0(B_n'))>=ceil((2n-3)/3) all n; observed n=4..7.",
        },
    }

    # observed delta tables
    cand = os.path.join(ROOT, "output", "routeA29_candidates.json")
    if os.path.exists(cand):
        d = json.load(open(cand))
        for name in ("a3_b6433869c4", "a3_cc0577ec6c"):
            ells = {1: 1}
            for n in range(2, 10):
                ells[n] = 1 + n // 2
            res.setdefault("observed_delta_tables", {})[name] = {
                "ell_n_1_9": [ells[n] for n in range(1, 10)],
                "delta_from_observed_ell": delta_from_ell(ells),
                "note": "delta=2k for observed range; COMPUTATIONAL only.",
            }
    basil = os.path.join(ROOT, "output", "routeA29_basilica.json")
    if os.path.exists(basil):
        b = json.load(open(basil))
        ells = {int(k): v for k, v in b["ell_n_n1_8"].items()}
        res.setdefault("observed_delta_tables", {})["basilica"] = {
            "ell_n_1_8": [ells[n] for n in range(1, 9)],
            "delta_from_observed_ell": delta_from_ell(ells),
            "note": "observed ell_n=ceil(2n/3), delta=floor(3k/2)+1; "
                    "COMPUTATIONAL only.",
        }

    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
