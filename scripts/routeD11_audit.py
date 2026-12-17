#!/usr/bin/env python3
"""Route D11 audit (light, single-threaded).

Computes:
  1. exact symbolic identities/sections for a3_cafed8347d:
     A^2=B^2=C^2=(BC)^2=1 and the structural consequence S=BC is the
     pure root swap, C=(A,A), A=(C,SC), [C,S]=1;
  2. outside-block finite-level rigid kernels of a3_cafed at levels
     2..9;
  3. closure conflict counts for the depth-2 augmented descriptor of
     a2t_a15 return map F at word lengths <=6 and <=7.

Writes output/routeD11_audit.json only.
"""

from __future__ import annotations

import json
import os
import sys
from collections import defaultdict
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD11_audit.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeA14_followup as A  # noqa: E402
import routeD8_audit as R8  # noqa: E402


def fmtd(w):
    return "".join(("A" if s == 0 else "B" if s == 1 else "C") +
                   ("" if e == 1 else "^-1") for s, e in w) or "1"


def a3_cafed_symbolic():
    sig, secs = A.load_recs(
        "results/atlas/automata3_sweep.json", "a3_cafed8347d", 2)
    tool = A.Tool(sig, secs, 2)
    from collections import deque
    ident = (0, 1)

    def exact(w, cap=20000):
        w = tuple(w)
        seen = {w}
        q = deque([w])
        while q and len(seen) < cap:
            x = q.popleft()
            rt, sc = tool.sections(x)
            if rt != ident:
                return {"identity": False, "states": len(seen)}
            for sx in sc:
                if sx not in seen:
                    seen.add(sx)
                    q.append(sx)
        return {"identity": True if not q else None,
                "states": len(seen)}

    def W(seq):
        return tuple((s, 1) for s in seq)

    Aword = W([0])
    Bword = W([1])
    Cword = W([2])
    S = W([1, 2])
    tests = {
        "A^2": exact(Aword * 2),
        "B^2": exact(Bword * 2),
        "C^2": exact(Cword * 2),
        "(BC)^2": exact(S * 2),
        "[C,S]=(CS)^2": exact(Cword + S + Cword + S),
    }
    recs = [tool.sections(w) for w in [Aword, Bword, Cword, S]]
    out = {
        "exact_identities": tests,
        "sections": {
            "A": [fmtd(x) for x in recs[0][1]],
            "B": [fmtd(x) for x in recs[1][1]],
            "C": [fmtd(x) for x in recs[2][1]],
            "S=BC": [fmtd(x) for x in recs[3][1]],
        },
        "structural_consequence": {
            "A_recursion": "A=(C,B)=(C,SC)",
            "B_recursion": "B=(A,A)sigma",
            "C_recursion": "C=(A,A)",
            "S_recursion": "S=BC=(1,1)sigma (pure root swap, since sections are A^2=1)",
            "commutation": "[C,S]=1 and B=SC, so B,C,S generate C2 x C2",
        },
    }
    return out


def a3_cafed_kernels():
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
    aut = R8.Automaton(2, recs)
    rows = []
    for n in range(2, 10):
        npts = 2 ** n
        gens = aut.gens(n)
        G = R8.closure(gens, cap=20000)
        block = npts // 2
        ker0 = [p for p in G
                if all(p[i] == i for i in range(block, npts))]
        ker1 = [p for p in G
                if all(p[i] == i for i in range(0, block))]
        rows.append({
            "level": n, "degree": npts, "group_order": len(G),
            "outside_block_kernel_0": len(ker0),
            "outside_block_kernel_1": len(ker1),
        })
    return rows


def a2t_a15_depth2_descriptor():
    sig, secs = A.load_recs(
        "results/atlas/automata2t_sweep.json", "a2t_a15d2e5ada", 3)
    tool = A.Tool(sig, secs, 3)

    def Dfun(w):
        L = len(w)
        rt = tool.root_of(w)
        C = [0, 0, 0]
        r = (0, 1, 2)
        for j in range(L - 1, -1, -1):
            for a in range(3):
                if r[a] == 2:
                    C[a] ^= 1
            p = tool.rs(w[j])
            r = tuple(p[r[i]] for i in range(3))
        return (rt, tuple(C))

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

    def desc2(w):
        _, sw = tool.sections(w)
        arr = [Dfun(w)] + [Dfun(s) for s in sw]
        for s in sw:
            _, ss = tool.sections(s)
            for t in ss:
                arr.append(Dfun(t))
        return tuple(arr)

    out = {}
    for Lmax in [6, 7]:
        mp = defaultdict(set)
        words = 0
        for L in range(1, Lmax + 1):
            for bits in product([0, 1], repeat=L):
                w = tuple((s, 1) for s in bits)
                rt = tool.root_of(w)
                if sum(1 for i in range(3) if rt[i] != i) != 2:
                    continue
                w2 = F(w)
                if w2 is None:
                    continue
                words += 1
                mp[desc2(w)].add(desc2(w2))
        conflicts = sum(1 for v in mp.values() if len(v) > 1)
        out[str(Lmax)] = {
            "words_checked": words,
            "distinct_descriptors": len(mp),
            "conflicts": conflicts,
        }
    return out


def main():
    res = {
        "source": "routeD11_audit",
        "a3_cafed_symbolic": a3_cafed_symbolic(),
        "a3_cafed_kernels_levels_2_9": a3_cafed_kernels(),
        "a2t_a15_depth2_descriptor_closure": a2t_a15_depth2_descriptor(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
