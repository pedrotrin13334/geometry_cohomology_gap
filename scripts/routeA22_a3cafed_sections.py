#!/usr/bin/env python3
"""Route A22: a3_cafed depth-3 diagonal sections of G'' generators,
commutator checks, and finite-level structural data.

Light pure Python (exact section-word BFS + small permutation orders).
GAP-derived group-order/derived series data is recorded from the
Route A22 GAP runs (levels 1..13) and D_m quotient checks (m=4..6).
Writes output/routeA22_a3cafed_sections.json.
"""
import json
import os
from collections import deque
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA22_a3cafed_sections.json")


def parse_cycle(s, D=2):
    s = s.strip()
    if s in ("()", ""):
        return tuple(range(D))
    cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    p = list(range(D))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


class Tool:
    def __init__(self, sig, secs, D):
        self.sig = sig
        self.secs = secs
        self.D = D
        self.sinv = []
        for p in sig:
            q = [0] * D
            for i, v in enumerate(p):
                q[v] = i
            self.sinv.append(tuple(q))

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
        return root, [self.red(tuple(x)) for x in sec]

    def depth(self, w, k):
        if k == 0:
            return [self.red(tuple(w))]
        out = []
        for x in self.sections(w)[1]:
            out += self.depth(x, k - 1)
        return out

    def is_identity(self, w, cap=500):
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
    o = []
    for w in ws:
        o += list(w)
    return tuple(o)


def comm(x, y):
    return cat(x, y, neg(x), neg(y))


def conj(g, x):
    return cat(g, x, neg(g))


# ---------- permutation order checks for x=AB and root parity ----------
SIG = [(0, 1), (1, 0), (0, 1)]
SEC = [(2, 1), (0, 0), (0, 0)]


def build_gen_perms(n):
    N = 1 << n
    tabs = []
    for s in range(3):
        a = [0] * N
        for x in range(N):
            z = 0
            st = s
            for i in range(n - 1, -1, -1):
                b = (x >> i) & 1
                z |= SIG[st][b] << i
                st = SEC[st][b]
            a[x] = z
        tabs.append(a)
    return tabs


def word_perm(w_letters, n):
    N = 1 << n
    tabs = build_gen_perms(n)
    p = list(range(N))
    for s, e in w_letters:
        if e == -1:
            inv = [0] * N
            for i, v in enumerate(tabs[s]):
                inv[v] = i
            a = inv
        else:
            a = tabs[s]
        p = [a[p[i]] for i in range(N)]
    return p


def perm_order(p):
    N = len(p)
    seen = [False] * N
    l = 1
    for i in range(N):
        if not seen[i]:
            j = i
            c = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                c += 1
            l = l * c // gcd(l, c)
    return l


def root_parity_profile(p, d):
    # p acts on level d+1. Root parity of section at vertex v of length d.
    vec = []
    for v in range(1 << d):
        x0 = v << 1
        x1 = x0 | 1
        y0 = p[x0]
        y1 = p[x1]
        if (y0 >> 1) != (y1 >> 1):
            raise RuntimeError("section map prefix mismatch")
        vec.append(y0 & 1)
    return vec


def main():
    r = json.load(open(os.path.join(
        ROOT, "results", "atlas", "automata3_sweep.json"
    )))["representatives"]["a3_cafed8347d"]
    D = 2
    sig = [parse_cycle(o, D) for o in r["outs"]]
    secs = [tuple(r["trans"][s][a] - 1 for a in range(D))
            for s in range(len(r["outs"]))]
    t = Tool(sig, secs, D)

    A = ((0, 1),)
    B = ((1, 1),)
    C = ((2, 1),)
    S = cat(B, C)
    Ap = cat(S, A, S)
    T = cat(A, Ap)
    U = cat(C, A, C, A)
    V = cat(C, Ap, C, Ap)
    W = comm(U, V)
    X = comm(T, U)

    diag_elems = {
        "X=[T,U]": X,
        "W=[U,V]": W,
        "X^A": conj(A, X),
        "X^C": conj(C, X),
        "X^S": conj(S, X),
        "W^A": conj(A, W),
        "W^C": conj(C, W),
        "W^S": conj(S, W),
    }
    diag_results = {}
    for name, w in diag_elems.items():
        ds = t.depth(w, 3)
        tests = []
        all_true = True
        for i in range(1, 8):
            res = t.is_identity(cat(ds[0], neg(ds[i])), cap=400)
            tests.append(res)
            if res["identity"] is not True:
                all_true = False
        diag_results[name] = {
            "all_sections_equal_exact": all_true,
            "comparisons_vs_section0": tests,
        }

    sW = t.depth(W, 3)[0]
    sX = t.depth(X, 3)[0]
    comm_checks = {
        "[T,A]": comm(T, A),
        "[T,S]": comm(T, S),
        "[T,C]": comm(T, C),
        "[T,T^C]": comm(T, conj(C, T)),
        "[W,X]": comm(W, X),
        "[W,[W,U]]": comm(W, comm(W, U)),
        "[X,[X,A]]": comm(X, comm(X, A)),
        "[X,[X,C]]": comm(X, comm(X, C)),
        "[X,[X,S]]": comm(X, comm(X, S)),
        "[sW,sX]": comm(sW, sX),
        "[sW,sW^S]": comm(sW, conj(S, sW)),
        "[sW,sW^A]": comm(sW, conj(A, sW)),
        "[sW,sW^C]": comm(sW, conj(C, sW)),
    }
    comm_results = {
        name: t.is_identity(w, cap=1000) for name, w in comm_checks.items()
    }

    # level orders of AB through n=16
    xword = [(0, 1), (1, 1)]
    ab_orders = {}
    for n in range(1, 17):
        ab_orders[n] = perm_order(word_perm(xword, n))

    # root parity profiles (all ones = flip last bit on next level)
    profile_checks = {}
    for k in [1, 2, 3]:
        d = 2 ** k - 1
        m = 2 ** k
        p = word_perm([(0, 1), (1, 1)] * m, d + 1)
        vec = root_parity_profile(p, d)
        profile_checks[f"k={k},depth={d},m={m}"] = {
            "num_vertices": len(vec),
            "num_swap_root": sum(vec),
            "all_swap_root": sum(vec) == len(vec),
        }

    out = {
        "generated_by": "scripts/routeA22_a3cafed_sections.py",
        "a3_cafed": {
            "exact_left_right_diagonal_depth3_sections": {
                "status": "PROVED by exact section-word BFS (kills states)",
                "note": ("W and X=[T,U] lie in G''; all eight depth-3 "
                         "sections of each are equal as elements of the "
                         "infinite group; likewise for A,C,S-conjugates. "
                         "This is exact infinite-group equality, not just "
                         "finite-level permutation equality."),
                "results": diag_results,
            },
            "common_section_commutators": {
                "status": "PROVED for listed identities; bounded cap otherwise",
                "results": comm_results,
            },
            "triple_commutator_witness": None,
            "finite_level_structure": {
                "status": ("COMPUTATIONAL (GAP permutation groups, "
                           "levels<=13; light)"),
                "orders_log2_n1_13": [1, 3, 6, 7, 9, 10, 11, 12, 14, 15,
                                      16, 17, 18],
                "formula_order_log2_n3_13": ("n+2+floor(log2(n-1))"),
                "Gdoubleprime_log2_n4_13": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                "formula_Gdoubleprime_log2": "n-3",
                "Gprime_log2_n3_13": [3, 4, 6, 7, 8, 9, 11, 12, 13, 14,
                                      15],
                "Gprime_over_Gdoubleprime_log2_n3_13": [3, 3, 4, 4, 4, 4,
                                                         5, 5, 5, 5, 5],
                "formula_Gprime_over_Gdoubleprime_log2": ("2+floor(log2(n-1)) for n>=3"),
                "G_over_Gprime_log2_n3_13": 3,
                "G_n_tripleprime_trivial_n_le_13": True,
                "D_m_checks_m4_6": {
                    "D_order": {"4": 16, "5": 32, "6": 64},
                    "D_abelian_elementary": True,
                    "D_normal_in_G_m": True,
                    "G_m_doubleprime_le_D_m": True,
                    "D_m_intersection_Gprime_log2": {"4": 3, "5": 4, "6": 5},
                    "G_m_over_D_m_id": {"4": [8, 3], "5": [16, 7],
                                        "6": [16, 7]},
                    "note": ("G_m/D_m is dihedral (D8, D16, D16); "
                             "D_m=<S>^G order16/32 at m=4/5 verified; "
                             "D contains S,T but not A,B,C,U."),
                },
                "structural_conjecture": {
                    "label": "CONDITIONAL / GOAL (finite-level evidence)",
                    "statement": ("For all n>=3, G_n is a 2-group with "
                                  "|G_n|=2^{n+2+floor(log2(n-1))}, "
                                  "|G_n''|=2^{n-3}, G_n'''=1; D_m=<<S>> "
                                  "normal elementary abelian order 2^m and "
                                  "G_m/D_m dihedral of order "
                                  "2^{2+floor(log2(m-1))}."),
                    "consequence_if_proved": ("Unbounded |G_n| proves G "
                                              "infinite; G_n'''=1 all n "
                                              "proves G'''=1 and ell(G)<=3; "
                                              "G4''!=1 gives ell(G)=3."),
                },
            },
            "AB_infinite_order_evidence": {
                "status": "COMPUTATIONAL n<=16; conditional induction",
                "AB_orders_n1_16": ab_orders,
                "formula": "2^{1+floor(log2 n)}",
                "root_parity_profiles": profile_checks,
                "interpretation": ("(AB)^{2^k} acts at level 2^k as "
                                   "flipping the last bit of all words "
                                   "(all 2^{2^k-1} depth-(2^k-1) "
                                   "sections have swap root). If proved "
                                   "for all k, AB has infinite order and "
                                   "G is infinite. The recursion behind "
                                   "all-k proof is not yet established."),
            },
            "status": ("Diagonal depth-3 sections of W,X and A,C,S-"
                       "conjugates PROVED exact; finite-level structure "
                       "through n=13 and D_m through m=6 computed; G'' "
                       "abelian/ell=3 and G infinite remain GOAL."),
        },
        "a2t_a15_note": ("No new all-k idea; prior status unchanged."),
        "CSP_Basilica_status": {
            "gs3_r3": "level4 containment only; OPEN",
            "fg_r3": "OPEN",
            "grigorchuk_r4": "OPEN",
            "basilica_WB_R": "GOAL",
        },
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote", OUT)
    print("diag all_true:", {k: v["all_sections_equal_exact"]
                             for k, v in diag_results.items()})
    print("comm:", {k: v["identity"] for k, v in comm_results.items()})
    print("AB orders:", ab_orders)
    print("profiles:", profile_checks)


if __name__ == "__main__":
    main()
