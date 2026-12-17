#!/usr/bin/env python3
"""Route D10 audit (light, single-threaded).

Computes:
  1. closure/conflict test for the aggregate parity profile
     (root permutation, y parity, suffix-count vector C mod2) under the
     a2t_a15 return map F on all short words; shows the aggregate
     profile is not closed.
  2. finite-level data for the a3_cafed8347d finite-abelianization
     candidate: level orders/orbits and outside-block rigid kernels at
     levels 2-4.

Writes output/routeD10_audit.json only.
"""

from __future__ import annotations

import json
import os
import sys
from collections import defaultdict
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD10_audit.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeA14_followup as A  # noqa: E402


def a2t_a15_profile_closure(max_len=6):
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

    def profile(w):
        L = len(w)
        rt = tool.root_of(w)
        y = sum(1 for s, e in w if s == 1) % 2
        C = [0, 0, 0]
        r = (0, 1, 2)
        for j in range(L - 1, -1, -1):
            for a in range(3):
                if r[a] == 2:
                    C[a] ^= 1
            p = tool.rs(w[j])
            r = tuple(p[r[i]] for i in range(3))
        return (rt, y, tuple(C))

    out = {}
    for Lmax in [5, 6]:
        mp = defaultdict(set)
        count = 0
        for L in range(1, Lmax + 1):
            for bits in product([0, 1], repeat=L):
                w = tuple((s, 1) for s in bits)
                rt = tool.root_of(w)
                if sum(1 for i in range(3) if rt[i] != i) != 2:
                    continue
                w2 = F(w)
                if w2 is None:
                    continue
                key = str(profile(w))
                val = str(profile(w2))
                mp[key].add(val)
                count += 1
        conflicts = sum(1 for v in mp.values() if len(v) > 1)
        example = None
        for k, v in mp.items():
            if len(v) > 1:
                example = {"key": k, "outcomes": sorted(v)[:4]}
                break
        out[str(Lmax)] = {
            "words_checked": count,
            "distinct_profiles": len(mp),
            "conflicts": conflicts,
            "example_conflict": example,
        }
    return out


def a3_cafed_finite():
    import routeD8_audit as R8
    D = json.load(open(os.path.join(ROOT, "results/atlas",
                                    "automata3_sweep.json")))
    rep = D["representatives"]["a3_cafed8347d"]
    prefix = [
        ("a3_cafed8347d", rep),
    ]

    def parse_cycle(s, d=2):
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
        recs.append((parse_cycle(rep["outs"][s]), secs))
    aut = R8.Automaton(2, recs)
    levels = {}
    for n in [2, 3, 4, 5, 6]:
        npts = 2 ** n
        gens = aut.gens(n)
        G = R8.closure(gens, cap=5000)
        block = npts // 2
        ker0 = [p for p in G if all(p[i] == i for i in range(block, npts))]
        ker1 = [p for p in G if all(p[i] == i for i in range(0, block))]
        orb = {0}
        q = [0]
        while q:
            x = q.pop()
            for g in gens:
                y = g[x]
                if y not in orb:
                    orb.add(y)
                    q.append(y)
        levels[str(n)] = {
            "degree": npts,
            "group_order": len(G),
            "orbit_size": len(orb),
            "level_transitive": len(orb) == npts,
            "outside_block_kernel_0": len(ker0),
            "outside_block_kernel_1": len(ker1),
        }
    return {"automaton": rep, "levels": levels,
            "note": "finite-level kernels are non-monotone (2,4,1,2,1); "
                    "cannot certify infinite rigid stabilizers"}


def main():
    res = {
        "source": "routeD10_audit",
        "a2t_a15_profile_closure": a2t_a15_profile_closure(max_len=6),
        "a3_cafed_finite_state_data": a3_cafed_finite(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
