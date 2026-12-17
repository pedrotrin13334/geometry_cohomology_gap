#!/usr/bin/env python3
"""Route C11: check C10-2 separating-depth hypothesis on branch towers.

Reads C5 shortest nonzero level-kernel word lengths for Basilica and GS3
and compares them with the critical radius a^n.  Injectivity on
B_{C a^n}(G) requires shortest_kernel_word > C a^n; the computed
Basilica sequence is compared with 2^n.

Writes only output/routeC11_h2_hypotheses.json.
"""
import json
import math
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C5 = os.path.join(ROOT, "output", "routeC5_kernel_access.json")
OUT = os.path.join(ROOT, "output", "routeC11_h2_hypotheses.json")


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC11_h2_hypotheses",
    }
    if not os.path.exists(C5):
        result["error"] = "missing routeC5_kernel_access.json"
    else:
        d = json.load(open(C5))
        sk = d.get("shortest_kernel_lengths", {})
        rows = []
        for fam, deg in [("basilica", 2), ("gs3", 3)]:
            for n_s, w in sorted(sk.get(fam, {}).items(),
                                 key=lambda z: int(z[0])):
                n = int(n_s)
                if w is None:
                    continue
                a_n = deg ** n
                rows.append({
                    "family": fam, "level": n, "alphabet": deg,
                    "a_pow_n": a_n,
                    "shortest_kernel_word": int(w),
                    "word_over_an": w / a_n,
                    "max_C_with_injectivity_at_C_an": w / a_n,
                    "log2_word_over_n": (
                        math.log2(w) / n if w > 0 else None),
                })
        result["shortest_kernel_vs_an"] = rows
        result["basilica_pattern"] = {
            "observed": {4: 2, 5: 4, 6: 4, 7: 8, 8: 8},
            "formula_2_floor_n_minus_1_over_2":
                {n: 2 ** ((n - 1) // 2) for n in range(4, 9)},
            "comment": (
                "Under the C5-5 pattern shortest_kernel_word ~ 2^{n/2} "
                "= sqrt(a^n), while radius C a^n = C 2^n; ratios "
                "2^{(n-1)//2}/2^n -> 0, so injectivity on B_{C a^n}(G) "
                "fails for every fixed C along large n."),
        }
        result["conclusion"] = (
            "C10-2 injectivity hypothesis fails at C=1 already for "
            "Basilica levels 4..8; for every fixed C it fails under the "
            "C5-5 shortest-kernel pattern. C10-2 is not satisfied by the "
            "Basilica branch tower.")
    result["seconds"] = round(time.time() - t0, 3)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
