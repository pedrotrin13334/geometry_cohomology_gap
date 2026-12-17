#!/usr/bin/env python3
"""Route D9 audit (light, single-threaded).

Computes:
  1. explicit witness words for the faithful level-6 new-sphere cycle
     types of GS3 and Hanoi3 at R<=8 (D8-1 follow-up);
  2. Q_fixed distribution over short a2t_a15 words with root
     transposition, testing whether Q_fixed=0 is a generic global
     property (it is not);
  3. aggregate parity rows for return words w_k through k=7.

Writes output/routeD9_audit.json only.
"""

from __future__ import annotations

import json
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD9_audit.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeD8_audit as R8  # noqa: E402


def extract_witnesses(aut, n, rmax=8, cap=3000):
    d = aut.d
    npts = d ** n
    gens = aut.gens(n)
    ident = tuple(range(npts))
    dist = {ident: 0}
    parent = {ident: None}
    frontier = [ident]
    cum = set()
    out = []
    for Rr in range(1, rmax + 1):
        nxt = []
        capped = False
        for x in frontier:
            for gi, g in enumerate(gens):
                y = R8.compose(g, x)
                if y not in dist:
                    dist[y] = Rr
                    parent[y] = (x, gi)
                    nxt.append(y)
                    if len(dist) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        for y in frontier:
            ct = R8.cycle_type(y)
            if ct not in cum:
                cum.add(ct)
                w = []
                z = y
                while parent[z] is not None:
                    z0, gi = parent[z]
                    w.append(gi)
                    z = z0
                w = w[::-1]
                cnt = Counter(ct)
                out.append({
                    "R": Rr, "word_indices": w,
                    "word": "".join(str(i) for i in w),
                    "cycle_type_counts": {str(k): v
                                          for k, v in sorted(cnt.items())},
                })
        if capped:
            break
    return out


def qfixed_short_distribution():
    import routeA14_followup as A
    sig, secs = A.load_recs(
        "results/atlas/automata2t_sweep.json", "a2t_a15d2e5ada", 3)
    tool = A.Tool(sig, secs, 3)
    import itertools
    counts = Counter()
    examples_q1 = []
    for L in range(1, 8):
        for bits in itertools.product([0, 1], repeat=L):
            w = tuple((s, 1) for s in bits)
            rt = tool.root_of(w)
            fixed = [i for i in range(3) if rt[i] == i]
            if len(fixed) != 1:
                continue
            f = fixed[0]
            ypar = sum(bits) % 2
            C = [0, 0, 0]
            r = (0, 1, 2)
            for j in range(L - 1, -1, -1):
                for a in range(3):
                    if r[a] == 2:
                        C[a] ^= 1
                p = tool.rs(w[j])
                r = tuple(p[r[i]] for i in range(3))
            qf = (ypar + C[f]) % 2
            counts[(ypar, qf)] += 1
            if qf == 1 and len(examples_q1) < 8:
                examples_q1.append(
                    "".join("y" if s else "x" for s in bits))
    return {
        "counts_by_(y_parity,Q_fixed)": {
            str(k): v for k, v in sorted(counts.items())},
        "examples_Q_fixed_1": examples_q1,
        "conclusion": "Q_fixed is balanced among short transposition-root "
                      "words with y-parity 1; Q_fixed=0 is not a generic "
                      "global property and needs return-word structure.",
    }


def parity_rows_k0_7():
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
            "Q_fixed": Q[fl] if fl is not None else None,
        }

    w = ((1, 1),)
    rows = []
    for k in range(8):
        row = stats(w)
        row["k"] = k
        rows.append(row)
        w = F(w)
        if w is None:
            break
    return rows


def main():
    gs3 = R8.build_gs3()
    hanoi = R8.build_hanoi3()
    res = {
        "source": "routeD9_audit",
        "level6_new_type_witnesses": {
            "gs3": extract_witnesses(gs3, 6, rmax=8, cap=3000),
            "hanoi3": extract_witnesses(hanoi, 6, rmax=8, cap=3000),
        },
        "a2t_a15_short_Qfixed_distribution": qfixed_short_distribution(),
        "a2t_a15_parity_rows_k0_7": parity_rows_k0_7(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
