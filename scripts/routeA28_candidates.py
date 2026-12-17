#!/usr/bin/env python3
"""Route A28: binary slow-order candidates a3_b6433869c4, a3_cc0577ec6c.

All-n structural result (PROVED) for a3_b6433869c4:
For any binary tree automorphism g with root swap and sections g_0,g_1,
g is a full 2^n-cycle on level n iff phi(g):=g_1 g_0 is a full
2^{n-1}-cycle on level n-1.  Moreover, modulo 2, the sum of the exponent
vectors of the two sections is an F2-linear function M of the exponent
vector of the word (swapping two sections does not affect their multiset
sum).  Hence g is a full cycle on every level iff epsilon(M^k v)=1 for all
k>=0, where v is the exponent vector mod 2 and epsilon is the root-swap
functional.  For a3_b6433869c4 one computes
    M columns: A -> (1,1,0), B -> (0,1,1), C -> (0,0,0),
    epsilon(x,y,z)=y+z.
The only v with epsilon(M^k v)=1 for all k are (1,1,0) and (1,0,1).
These are exactly exp(AB) and exp(AC) mod 2.  Therefore AB and AC act as
single 2^n-cycles on every level n, so they have infinite order (ord_n=2^n
for all n).  For a3_cc0577ec6c the corresponding M has no vector with
all iterates epsilon=1 (epsilon is the B-coordinate), so no element of
that group can act as a full cycle on every level.

Also records exact finite-level orders/cycles through level 12 (light
plain permutation tuples in Python; degree <= 4096) and symbolic section
recursions.  Classification (solvable, virtually free, all-n ell, all-n
branching) remains OPEN for both candidates.

Writes output/routeA28_candidates.json.
"""
import json
import math
import os
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA28_candidates.json")

RECS = {
    "a3_b6433869c4": [
        ((0, 1), (1, 0)),  # A=(B,A)
        ((1, 0), (2, 1)),  # B=(C,B) sigma
        ((1, 0), (0, 0)),  # C=(A,A) sigma
    ],
    "a3_cc0577ec6c": [
        ((0, 1), (2, 1)),  # A=(C,B)
        ((1, 0), (1, 0)),  # B=(B,A) sigma
        ((0, 1), (1, 0)),  # C=(B,A)
    ],
}
NAMES = ["A", "B", "C"]


def red(w):
    st = []
    for l in w:
        if st and st[-1] == -l:
            st.pop()
        else:
            st.append(l)
    return tuple(st)


def invw(w):
    return tuple(-l for l in reversed(w))


def mul(*ws):
    r = []
    for w in ws:
        r.extend(w)
    return red(r)


def wstr(w):
    return "".join(NAMES[l - 1] if l > 0 else NAMES[-l - 1].lower()
                   for l in w) or "1"


# ------------------------------------------------ exact level permutations
def level_perm(recs, s, lev, cache):
    key = (id(recs), s, lev)
    if key in cache:
        return cache[key]
    if lev == 0:
        r = (0,)
    else:
        sig, secs = recs[s]
        M = 1 << (lev - 1)
        subs = [level_perm(recs, t, lev - 1, cache) for t in secs]
        out = [0] * (2 * M)
        for a in range(2):
            b = sig[a]
            sp = subs[a]
            base = a * M
            obase = b * M
            for w in range(M):
                out[base + w] = obase + sp[w]
        r = tuple(out)
    cache[key] = r
    return r


def invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def word_perm(w, lev, recs, cache):
    if lev == 0:
        return (0,)
    perm = None
    for l in reversed(w):
        q = level_perm(recs, abs(l) - 1, lev, cache)
        if l < 0:
            q = invp(q)
        perm = q if perm is None else compose(q, perm)
    return perm if perm is not None else tuple(range(1 << lev))


def perm_order(p):
    seen = bytearray(len(p))
    order = 1
    for i in range(len(p)):
        if not seen[i]:
            j = i
            c = 0
            while not seen[j]:
                seen[j] = 1
                j = p[j]
                c += 1
            order = math.lcm(order, c)
    return order


def num_cycles(p):
    seen = bytearray(len(p))
    c = 0
    for i in range(len(p)):
        if not seen[i]:
            c += 1
            j = i
            while not seen[j]:
                seen[j] = 1
                j = p[j]
    return c


# ------------------------------------------------ symbolic section decomps
def parse(s):
    mp = {"A": 1, "B": 2, "C": 3, "a": -1, "b": -2, "c": -3}
    return tuple(mp[ch] for ch in s)


def decomp_word(word, recs):
    recs_all = list(recs) + [((0, 1), (3, 3))]

    def invperm2(sig):
        r = [0] * 2
        for a in range(2):
            r[sig[a]] = a
        return tuple(r)

    def letter_decomp(l):
        if l > 0:
            i = l - 1
            sig, secs = recs_all[i]
            return sig, tuple((() if secs[a] == 3 else (secs[a] + 1,))
                              for a in range(2))
        i = abs(l) - 1
        sig, secs = recs_all[i]
        invsig = invperm2(sig)
        out = []
        for b in range(2):
            a = invsig[b]
            s = secs[a]
            out.append(() if s == 3 else (-(s + 1),))
        return invsig, tuple(out)

    def comp_decomp(g, h):
        groot, gsecs = g
        hroot, hsecs = h
        nr = tuple(groot[hroot[a]] for a in range(2))
        secs = tuple(red(gsecs[hroot[a]] + hsecs[a]) for a in range(2))
        return nr, secs

    if not word:
        return ((0, 1), ((), ()))
    return comp_decomp(letter_decomp(word[0]), decomp_word(word[1:], recs))


# ------------------------------------------------ parity linear algebra
def parity_analysis(name, recs):
    # root-swap functional: sum of exponents of generators with sig=(1,0)
    swap_gens = [i for i in range(3) if recs[i][0] == (1, 0)]
    # columns of M: mod-2 exponent vector of sum of the two section words
    cols = []
    for s in range(3):
        sig, secs = recs[s]
        col = [0, 0, 0]
        for t in secs:
            col[t] ^= 1
        cols.append(tuple(col))
    # M as row-major; state v -> M v
    def Mv(v):
        return tuple(sum(cols[c][r] * v[c] for c in range(3)) % 2
                     for r in range(3))

    def eps(v):
        return sum(v[i] for i in swap_gens) % 2

    good = []
    for mask in range(8):
        v = tuple((mask >> i) & 1 for i in range(3))
        if eps(v) != 1:
            continue
        cur = v
        seen = set()
        ok = True
        orbit = []
        while cur not in seen:
            seen.add(cur)
            orbit.append(list(cur))
            if eps(cur) != 1:
                ok = False
                break
            cur = Mv(cur)
        if ok:
            good.append({"v_ABC": list(v), "orbit_under_M": orbit})
    return {
        "generators_with_root_swap": [NAMES[i] for i in swap_gens],
        "section_sum_M_columns": {NAMES[i]: list(cols[i]) for i in range(3)},
        "vectors_with_all_iterates_root_swap": good,
    }


def main():
    res = {
        "generated_by": "scripts/routeA28_candidates.py",
        "automata": {
            "a3_b6433869c4": ("A=(B,A), B=(C,B)sigma, C=(A,A)sigma"),
            "a3_cc0577ec6c": ("A=(C,B), B=(B,A)sigma, C=(B,A)"),
        },
        "candidates": {},
    }
    A, B, C = (1,), (2,), (3,)

    for name, recs in RECS.items():
        cache = {}
        # exact element orders/cycles through level 12 (light)
        table = {}
        for lev in range(1, 13):
            A4 = word_perm(A, lev, recs, cache)
            B4 = word_perm(B, lev, recs, cache)
            C4 = word_perm(C, lev, recs, cache)
            AB = compose(A4, B4)
            AC = compose(A4, C4)
            BC = compose(B4, C4)
            table[str(lev)] = {
                "ord": {
                    "A": perm_order(A4), "B": perm_order(B4),
                    "C": perm_order(C4), "AB": perm_order(AB),
                    "AC": perm_order(AC), "BC": perm_order(BC),
                },
                "AB_cycles": num_cycles(AB),
                "AC_cycles": num_cycles(AC),
            }
        # symbolic sections of generators/products (exact recursion data)
        secs = {}
        for w in [A, B, C, mul(A, B), mul(A, C), mul(B, C),
                  mul(B, B), mul(A, A), mul(C, C)]:
            root, ss = decomp_word(w, recs)
            secs[wstr(w)] = {
                "root_swap": root == (1, 0),
                "sections": [wstr(s) for s in ss],
            }
        par = parity_analysis(name, recs)
        res["candidates"][name] = {
            "orders_and_cycles_levels_1_12": table,
            "symbolic_sections": secs,
            "parity_full_cycle_analysis": par,
        }

    # conclusions
    b = res["candidates"]["a3_b6433869c4"]["parity_full_cycle_analysis"]
    cc = res["candidates"]["a3_cc0577ec6c"]["parity_full_cycle_analysis"]
    b_vecs = [tuple(x["v_ABC"]) for x in
              b["vectors_with_all_iterates_root_swap"]]
    cc_vecs = [tuple(x["v_ABC"]) for x in
               cc["vectors_with_all_iterates_root_swap"]]
    assert (1, 1, 0) in b_vecs and (1, 0, 1) in b_vecs
    assert len(cc_vecs) == 0

    res["all_n_results"] = {
        "a3_b6433869c4": {
            "status": "PROVED: AB and AC are full 2^n-cycles for all n, "
                      "hence infinite order (ord_n=2^n for all n)",
            "proof": (
                "For a root-swap binary tree automorphism g with sections "
                "s0,s1, g is a full 2^n-cycle on level n iff "
                "phi(g)=s1*s0 is a full 2^{n-1}-cycle on level n-1.  The "
                "mod-2 exponent vector of phi(w) equals M*(exp(w) mod 2), "
                "where M is linear because summing the exponent vectors of "
                "the two sections is unaffected by swapping sections.  For "
                "a3_b6433869c4, M columns are A->(1,1,0),B->(0,1,1),"
                "C->(0,0,0) and the root-swap functional is eps(x,y,z)=y+z. "
                "The vectors (1,1,0)=exp(AB), (1,0,1)=exp(AC) map to each "
                "other under M and both have eps=1; hence phi^k(AB) and "
                "phi^k(AC) have root swap for all k>=0.  By induction on n "
                "using the criterion, AB and AC are single 2^n-cycles for "
                "every level n.  In particular they have infinite order."),
            "infinite_order_elements": ["AB", "AC"],
            "orders_all_n": "ord_n(AB)=ord_n(AC)=2^n for all n>=1",
        },
        "a3_cc0577ec6c": {
            "status": "PROVED negative full-cycle statement; infinite "
                      "order/classification otherwise OPEN",
            "proof": (
                "For a3_cc0577ec6c the mod-2 section-sum map M has columns "
                "A->(0,1,1),B->(1,1,0),C->(1,1,0) and the root-swap "
                "functional is eps(x,y,z)=y.  Exhausting the 8 vectors in "
                "F2^3 shows no vector has eps(M^k v)=1 for all k>=0.  By "
                "the same full-cycle criterion, no element of the group "
                "acts as a single 2^n-cycle on every level n."),
        },
        "finite_patterns_computational": {
            "a3_b6433869c4": (
                "Levels 1..12 exact orders continue log2 ord_n(A)=n-2, "
                "ord_n(B)=n-1, ord_n(C)=n-3, ord_n(AB)=ord_n(AC)=n, "
                "ord_n(BC)=n-1 (n sufficiently large; see table); AB and "
                "AC are single 2^n-cycles through n=12 (the all-n proof "
                "above covers AB, AC)."),
            "a3_cc0577ec6c": (
                "Levels 1..12 exact orders: at even n=2m, all six tested "
                "orders equal 2^m; at odd n=2m+1, A,C,AB,AC have order "
                "2^m and B,BC have order 2^{m+1} (verified n<=12, "
                "COMPUTATIONAL pattern only, not proved all-n)."),
        },
        "classification_open": (
            "Solvability, virtual freeness, all-n derived length "
            "ell_n=1+floor(n/2), and all-n branching remain OPEN for both "
            "candidates.  Algebraic recursions above settle full-cycle "
            "infinite order for a3_b's AB/AC only.  D'-NF compatibility "
            "remains conditional on the linear ell pattern (n<=7 exact, "
            "A26/A27)."),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
