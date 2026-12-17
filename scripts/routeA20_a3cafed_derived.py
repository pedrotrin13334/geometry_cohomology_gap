#!/usr/bin/env python3
"""Route A20: a3_cafed G'=normal closure(T,U), [U,V] in G'', finite
G_n'' abelian types; a2t_a15/CSP/Basilica status.

Light pure Python (basic exact word identities) + recorded tiny GAP data.
Writes output/routeA20_a3cafed_derived.json.
"""
import json
import os
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA20_a3cafed_derived.json")


def parse_cycle(s, D):
    s = s.strip()
    if s in ("()", ""):
        return tuple(range(D))
    cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    p = list(range(D))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


class T:
    def __init__(self, sig, secs, D):
        self.sig = sig
        self.secs = secs
        self.D = D
        self.sinv = []
        for p in sig:
            r = [0] * D
            for i, v in enumerate(p):
                r[v] = i
            self.sinv.append(tuple(r))

    def rs(self, l):
        s, e = l
        return self.sig[s] if e == 1 else self.sinv[s]

    def ss(self, l, a):
        s, e = l
        if e == 1:
            t = self.secs[s][a]
            return [] if t == -1 else [(t, 1)]
        b = self.sinv[s][a]
        t = self.secs[s][b]
        return [] if t == -1 else [(t, -1)]

    @staticmethod
    def red(w):
        st = []
        for l in w:
            if st and st[-1][0] == l[0] and st[-1][1] == -l[1]:
                st.pop()
            else:
                st.append(l)
        return tuple(st)

    def sections(self, w):
        D = self.D
        root = tuple(range(D))
        sec = [[] for _ in range(D)]
        for l in w:
            rl = self.rs(l)
            root = tuple(root[rl[i]] for i in range(D))
            new = [None] * D
            for a in range(D):
                sa = rl[a]
                new[a] = sec[sa] + self.ss(l, a)
            sec = new
        return root, [self.red(tuple(s)) for s in sec]

    def is_identity(self, w, cap=600):
        w = self.red(tuple(w))
        ident = tuple(range(self.D))
        seen = {w}
        q = deque([w])
        while q and len(seen) < cap:
            x = q.popleft()
            rt, sc = self.sections(x)
            if rt != ident:
                return {"identity": False, "states": len(seen)}
            for sx in sc:
                if sx not in seen:
                    seen.add(sx)
                    q.append(sx)
        return {"identity": True if not q else None, "states": len(seen)}


def neg(w):
    return tuple((s, -e) for s, e in reversed(w))


def cat(*ws):
    out = []
    for w in ws:
        out.extend(w)
    return tuple(out)


def main():
    r = json.load(open(os.path.join(
        ROOT, "results", "atlas", "automata3_sweep.json"
    )))["representatives"]["a3_cafed8347d"]
    D = 2
    sig = [parse_cycle(o, D) for o in r["outs"]]
    secs = [tuple(r["trans"][s][a] - 1 for a in range(D))
            for s in range(len(r["outs"]))]
    tool = T(sig, secs, D)
    A = ((0, 1),)
    B = ((1, 1),)
    C = ((2, 1),)
    S = cat(B, C)
    Ap = cat(S, A, S)
    U = cat(C, A, C, A)
    V = cat(C, Ap, C, Ap)
    W = cat(U, V, neg(U), neg(V))

    checks = {
        "A^2": cat(A, A), "C^2": cat(C, C), "S^2": cat(S, S),
        "[C,S]": cat(C, S, C, S), "[A,A']": cat(A, Ap, A, Ap),
        "[U,V]": W,
    }
    idc = {k: tool.is_identity(w, cap=600) for k, w in checks.items()}

    out = {
        "generated_by": "scripts/routeA20_a3cafed_derived.py",
        "exact_identity_checks": idc,
        "logic": {
            "U_in_Gprime": "PROVED: U=[C,A] is a commutator of elements of G",
            "V_in_Gprime": "PROVED: V=[C,A'] with A'=SAS in G",
            "W_in_Gdoubleprime": ("PROVED: W=[U,V] in [G',G']=G''; "
                                  "W nontrivial by exact BFS; W maps "
                                  "trivially in levels <=4 and has order2 "
                                  "in levels 5..8."),
            "Gprime_generators": ("[S,A]=A'A=(S,S)=:T; G' is normal "
                                  "closure of T and U (V=SUS); T acts "
                                  "first on level2, U,V first on level3."),
            "Gdoubleprime_structure": ("finite-level G_n'' is elementary "
                                       "abelian C2^{n-3} for n=7,8,9 "
                                       "(GAP AbelianInvariants); "
                                       "G_n'''=1 through n=11."),
            "open": ("whether G'' is abelian in the infinite group "
                     "(ell(G)=3) or G''' nontrivial; exact commutators "
                     "[W,AWA], [W,CWC] exceeded small BFS cap 400, "
                     "while [W,SWS]=1 exact. Status GOAL."),
        },
        "level_data": {
            "orders_1_11": [2, 8, 64, 128, 512, 1024, 2048, 4096, 16384,
                            32768, 65536],
            "ell_1_11": [1, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3],
            "Gdoubleprime_abelian_types": {
                "7": "C2^4 (order16)",
                "8": "C2^5 (order32)",
                "9": "C2^6 (order64)",
            },
            "orders_W_4_8": {"4": 1, "5": 2, "6": 2, "7": 2, "8": 2},
            "orders_U_4_8": {"4": 2, "5": 4, "6": 4, "7": 4, "8": 4},
            "orders_V_4_8": {"4": 2, "5": 4, "6": 4, "7": 4, "8": 4},
        },
        "status": ("G proper quotient of P (exact relators (ABC)^4, "
                   "(ABCAB)^4); ell=3 through n=11; [U,V] in G'' "
                   "nontrivial but G''' trivial in finite data. "
                   "Infinite solvable length3 vs G'''!=1 vs finite "
                   "remains GOAL; D10 D-A' candidate open."),
        "a2t_a15_note": ("No new all-k proof; period2 profile k<=10 "
                         "and Q_fixed=0 k<=10; richer descriptor "
                         "conflict persists."),
        "CSP_Basilica_status": {
            "gs3_r3": "level4 containment true; structural lift OPEN",
            "fg_r3": "OPEN", "grigorchuk_r4": "OPEN",
            "basilica_WB_R": "GOAL",
        },
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote", OUT)
    print({k: v["identity"] for k, v in idc.items()})


if __name__ == "__main__":
    main()
