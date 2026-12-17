#!/usr/bin/env python3
"""Route D12 audit (light, single-threaded).

Computes:
  1. GS3 alternating a^± t^± word family cycle-type counts at level 6
     for R=4,6,8,10 (testing a candidate exponential family);
  2. a3_cafed normal closure N of d=[A,S]: exact commutation checks for
     d0,d1,d2,d3 and finite-level N_n orders / abelianness / quotient
     orders at levels 4-7;
  3. a2t_a15 return-word cycle-type period-2 test at levels 4-6.

Writes output/routeD12_audit.json only.
"""

from __future__ import annotations

import json
import math
import os
import sys
from collections import deque
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD12_audit.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeA14_followup as A  # noqa: E402
import routeD8_audit as R8  # noqa: E402


def gs3_alternating_family():
    aut = R8.build_gs3()
    n = 6
    perms = [aut.level_perm(s, n) for s in range(4)]
    pa, pa1, pt, pt1 = perms
    out = {}
    for R in [4, 6, 8, 10]:
        types = set()
        count = 0
        for choices in product([0, 1], repeat=R):
            p = tuple(range(3 ** n))
            for idx, e in enumerate(choices):
                g = (pa if e == 0 else pa1) if idx % 2 == 0 \
                    else (pt if e == 0 else pt1)
                p = R8.compose(g, p)
            types.add(R8.cycle_type(p))
            count += 1
        out[str(R)] = {
            "words": count,
            "distinct_types": len(types),
            "log_types_over_R": round(math.log(len(types)) / R, 3),
        }
    return out


def a3_cafed_N_evidence():
    sig, secs = A.load_recs(
        "results/atlas/automata3_sweep.json", "a3_cafed8347d", 2)
    tool = A.Tool(sig, secs, 2)
    ident = (0, 1)

    def exact(w, cap=120000):
        w = tuple(w)
        seen = {w}
        q = deque([w])
        while q:
            x = q.popleft()
            rt, sc = tool.sections(x)
            if rt != ident:
                return False
            for s in sc:
                if s not in seen:
                    seen.add(s)
                    q.append(s)
                    if len(seen) > cap:
                        return None
        return True

    def red(w):
        st = []
        for s, e in w:
            if st and st[-1][0] == s and st[-1][1] == -e:
                st.pop()
            else:
                st.append((s, e))
        return tuple(st)

    A_ = ((0, 1),)
    C_ = ((2, 1),)
    S_ = ((1, 1), (2, 1))
    d0 = red(A_ + S_ + A_ + S_)

    def conj(x, g):
        return red(g + x + g)

    ds = [d0]
    for k in range(1, 4):
        g = C_ if k % 2 == 1 else A_
        ds.append(conj(ds[-1], g))
    exact_checks = {}
    for i in range(len(ds)):
        exact_checks[f"d{i}^2"] = exact(ds[i] + ds[i])
        for j in range(i + 1, len(ds)):
            exact_checks[f"[d{i},d{j}]"] = exact(
                ds[i] + ds[j] + ds[i] + ds[j])

    # finite level N_n data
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
        ss = [rep["trans"][s][a] - 1 for a in range(2)]
        recs.append((parse(rep["outs"][s]), ss))
    aut = R8.Automaton(2, recs)

    def invp(p):
        r = [0] * len(p)
        for i, v in enumerate(p):
            r[v] = i
        return tuple(r)

    finite = {}
    for n in [4, 5, 6, 7]:
        npts = 2 ** n
        gens = [aut.level_perm(s, n) for s in range(3)]
        G = R8.closure(gens, cap=10000)
        Aa, Bb, Cc = gens
        S = R8.compose(Bb, Cc)
        d = R8.compose(R8.compose(R8.compose(Aa, S), Aa), S)
        conj = set()
        for h in G:
            conj.add(R8.compose(R8.compose(h, d), invp(h)))
        N = R8.closure(list(conj) + [d], cap=10000)
        Nlist = list(N)
        if len(N) <= 512:
            comms = set()
            for x in Nlist:
                xi = invp(x)
                for y in Nlist:
                    yi = invp(y)
                    comms.add(R8.compose(
                        R8.compose(R8.compose(x, y), xi), yi))
            ab = len(comms) == 1
        else:
            ab = None
        finite[str(n)] = {
            "G_order": len(G), "N_order": len(N),
            "N_abelian": ab,
            "N_is_power_of_2": (len(N) & (len(N) - 1)) == 0,
            "quotient_order": len(G) // len(N),
        }
    return {
        "exact_d0_d1_d2_d3_checks": exact_checks,
        "finite_level_N": finite,
        "note": "d_k = alternating conjugates of d=[A,S] by C,A; "
                "N is the normal closure of d in G",
    }


def a2t_a15_cycle_type_period():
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

    w = ((1, 1),)
    ws = []
    for _ in range(6):
        ws.append(w)
        w = F(w)

    def state_perm(s, lev):
        if lev == 0:
            return (0,)
        M = 3 ** (lev - 1)
        subs = []
        for t in secs[s]:
            subs.append(tuple(range(M)) if t < 0
                        else state_perm(t, lev - 1))
        out = [0] * (3 * M)
        for a in range(3):
            b = sig[s][a]
            sub = subs[a]
            for u in range(M):
                out[a * M + u] = b * M + sub[u]
        return tuple(out)

    def word_perm(word, lev):
        cache = {s: state_perm(s, lev) for s in range(len(sig))}
        p = tuple(range(3 ** lev))
        for s, e in word:
            q = cache[s]
            if e == -1:
                r = invp(q)
                q = r
            p = R8.compose(q, p)
        return p

    def invp(p):
        r = [0] * len(p)
        for i, v in enumerate(p):
            r[v] = i
        return tuple(r)

    res = {}
    for lev in [4, 5, 6]:
        cts = [R8.cycle_type(word_perm(z, lev)) for z in ws]
        res[str(lev)] = {
            "w4_eq_w2": cts[4] == cts[2],
            "w5_eq_w3": cts[5] == cts[3],
            "equal_pairs": [[i, j] for i in range(6)
                            for j in range(i + 1, 6)
                            if cts[i] == cts[j]],
        }
    return res


def main():
    res = {
        "source": "routeD12_audit",
        "gs3_alternating_family": gs3_alternating_family(),
        "a3_cafed_N_evidence": a3_cafed_N_evidence(),
        "a2t_a15_cycle_type_period": a2t_a15_cycle_type_period(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
