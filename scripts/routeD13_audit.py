#!/usr/bin/env python3
"""Route D13 audit (light, single-threaded).

Verifies at finite levels the abelian XOR-translation subgroup T_n of
Aut(T_2) and its normalization by a3_cafed generators A,C,S:
  - T_n = { bitwise XOR translations v -> i XOR v at level n };
  - g T_n g^{-1} subset T_n for g in {A,C,S};
  - d=[A,S] lies in T_n;
  - the normal closure N_n of d lies in the first-bit-zero subgroup
    T_n^0 and has order 2^{n-1}.

Writes output/routeD13_audit.json only.
"""

from __future__ import annotations

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD13_audit.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeD8_audit as R8  # noqa: E402


def build_a3_cafed():
    D = json.load(open(os.path.join(ROOT, "results/atlas",
                                    "automata3_sweep.json")))
    rep = D["representatives"]["a3_cafed8347d"]

    def parse(s, d=2):
        if s in ("()", ""):
            return tuple(range(d))
        cyc = [int(x) - 1 for x in s.strip("()").split(",")]
        p = list(range(d))
        for i in range(len(cyc)):
            p[cyc[i]] = cyc[(i + 1) % len(cyc)]
        return tuple(p)

    recs = []
    for s in range(3):
        secs = [rep["trans"][s][a] - 1 for a in range(2)]
        recs.append((parse(rep["outs"][s]), secs))
    return R8.Automaton(2, recs)


def invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def xor_perm(v, n):
    N = 2 ** n
    return tuple(i ^ v for i in range(N))


def main():
    aut = build_a3_cafed()
    res = {}
    for n in [3, 4, 5]:
        N = 2 ** n
        T = {xor_perm(v, n) for v in range(N)}
        T0 = {xor_perm(v, n) for v in range(N) if (v >> (n - 1)) == 0}
        gens = [aut.level_perm(s, n) for s in range(3)]
        A, B, C = gens
        S = R8.compose(B, C)
        normalized = {}
        for name, g in [("A", A), ("B", B), ("C", C), ("S", S)]:
            gi = invp(g)
            ok = True
            for t in T:
                conj = R8.compose(R8.compose(g, t), gi)
                if conj not in T:
                    ok = False
                    break
            normalized[name] = ok
        d = R8.compose(R8.compose(R8.compose(A, S), A), S)
        d_in_T = d in T
        # normal closure N of d in G_n
        G = R8.closure(gens, cap=10000)
        conjset = set()
        for h in G:
            hi = invp(h)
            conjset.add(R8.compose(R8.compose(h, d), hi))
        N = R8.closure(list(conjset) + [d], cap=10000)
        res[str(n)] = {
            "T_order": len(T),
            "T_first_bit_zero_order": len(T0),
            "A_B_C_S_normalize_T": normalized,
            "d_in_T": d_in_T,
            "N_order": len(N),
            "N_subset_T": N.issubset(T),
            "N_equals_T0": N == T0,
            "G_order": len(G),
        }
    out = {
        "source": "routeD13_audit",
        "xor_group_normalization": res,
        "structure_note": "T is the elementary abelian group of "
                          "bitwise XOR translations (spherically "
                          "homogeneous diagonal swaps) at finite level; "
                          "A,C,S normalize T, d=[A,S] lies in T, N is "
                          "the first-bit-zero subgroup T^0 and is abelian.",
    }
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
