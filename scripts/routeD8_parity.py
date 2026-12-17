#!/usr/bin/env python3
"""Route D8 a2t_a15 aggregate parity profile check (light).

Computes for the return words w_k (k=0..6) of the a2t_a15 automaton:
root permutation, y-count parity, suffix-image count vector
C_a = #{j : r_j(a)=2} mod 2, and first-level section y-count parity
vector Q_a.  Tests the proposed aggregate period-2 profile.

Writes output/routeD8_parity.json only.
"""

from __future__ import annotations

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD8_parity.json")


def main():
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import routeA14_followup as A
    sig, secs = A.load_recs(
        "results/atlas/automata2t_sweep.json", "a2t_a15d2e5ada", 3)
    tool = A.Tool(sig, secs, 3)

    def F(w):
        rt = tool.root_of(w)
        seen = [False] * 3
        cyc = None
        for i in range(3):
            if not seen[i]:
                cc = []
                j = i
                while not seen[j]:
                    seen[j] = True
                    cc.append(j)
                    j = rt[j]
                if len(cc) == 2:
                    cyc = cc
        if cyc is None:
            return None
        _, s2 = tool.sections(w + w)
        return s2[cyc[0]]

    def stats(w):
        L = len(w)
        y = sum(1 for s, e in w if s == 1) % 2
        C = [0, 0, 0]
        r = (0, 1, 2)
        for j in range(L - 1, -1, -1):
            for a in range(3):
                if r[a] == 2:
                    C[a] ^= 1
            p = tool.rs(w[j])
            r = tuple(p[r[i]] for i in range(3))
        root, sw = tool.sections(w)
        Q = [sum(1 for s, e in sec if s == 1) % 2 for sec in sw]
        fixed = [i for i in range(3) if root[i] == i]
        fl = fixed[0] if len(fixed) == 1 else None
        return {
            "length": L, "root": list(root), "fixed_letter": fl,
            "y_parity": y, "C_mod2": C, "Q_mod2": Q,
            "C_fixed": C[fl] if fl is not None else None,
            "Q_fixed": Q[fl] if fl is not None else None,
            "Q_fixed_formula": (y + C[fl]) % 2
            if fl is not None else None,
        }

    w = ((1, 1),)
    rows = []
    for k in range(7):
        row = stats(w)
        row["k"] = k
        rows.append(row)
        w = F(w)
        if w is None:
            break
    two_state = {
        "even_k_ge2": [r for r in rows if r["k"] >= 2 and r["k"] % 2 == 0],
        "odd_k": [r for r in rows if r["k"] % 2 == 1],
    }
    period2 = all([
        all(r["C_mod2"] == [1, 1, 0] and r["Q_mod2"] == [0, 0, 1]
            for r in two_state["even_k_ge2"]),
        all(r["C_mod2"] == [0, 1, 1] and r["Q_mod2"] == [1, 0, 0]
            for r in two_state["odd_k"]),
    ])
    res = {
        "source": "routeD8_parity",
        "rows_k0_6": rows,
        "period2_profile_observed": period2,
        "Q_fixed_zero_k1_6": all(r["Q_fixed"] == 0 for r in rows if r["k"] >= 1),
        "status": "computational; all-k proof of period-2 aggregate "
                  "profile remains GOAL",
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
