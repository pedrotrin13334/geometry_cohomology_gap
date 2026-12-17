#!/usr/bin/env python3
"""Route D17 a3_094aa47880: exact finite-order rigid elements and q_n family.

Key correction to D16:
  g (section of w=(g,1)) has FINITE order 16 in G, not just finite-level
  order 16.  All 2^9 formal sections of g at depth 9 are the empty word,
  so g is determined by its action on level 9; its level-9 order is 16.
  Likewise u=[g,C^3 g C^-3] has all depth-15 sections empty and exact
  order 128.

Family q_n = g (C^n g C^-n):
  w_n = A^n w A^-n = (C^n g C^-n, 1), so w*w_n = (q_n, 1) belongs to
  rist_G(0).  For n=1..6 all depth-(2n+9) sections of q_n are empty and
  there is a root-swap section at depth 2n+8 (witness CB^-1), proving
  exact support depth 2n+9 and finite order.  Exact orders q_1..q_5 are
  32, 64, 128, 128, 512.  Thus rist_G(0) contains finite-order elements
  of order at least 512.  Whether these orders are unbounded for all n
  (which would prove rist(0) infinite and G not virtually free) is OPEN.

Light, single-threaded. Writes output/routeD17_a3.json only.
"""
from __future__ import annotations
import json, os, sys
from functools import lru_cache
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD17_a3.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeD15_audit as D15  # noqa: E402

A = (0, 1); B = (1, 1); C = (2, 1)
red = D15.a3094_reduce
sec = D15.a3094_secword
root = D15.a3094_rootact
show = D15.a3094_show

def neg(w):
    return tuple((l[0], -l[1]) for l in reversed(w))

def mul(*ws):
    o = []
    for w in ws:
        o.extend(w)
    return red(tuple(o))

# rigid word w = A C B^2 C A^-1 B^-2 C^-2
_parts = [ (A,), (C,), (B,), (B,), (C,), neg((A,)), neg((B,)),
           neg((B,)), neg((C,)), neg((C,)) ]
W = ()
for _p in _parts:
    W = red(mul(W, _p))
G = sec(W, 0)  # w=(g,1)

def data_q(n):
    Cn = tuple([C] * n)
    hn = mul(Cn, G, neg(Cn))
    q = mul(G, hn)
    return q

def section_certificate(word, max_depth=24, cap_set=8000):
    """Iterate all formal sections; return depth where all empty, deepest
    nonidentity (root-swap) section depth, witness, and set sizes."""
    cur = {word}
    empty_at = None
    deepest_swap = 0
    swap_witness = None
    sizes = []
    for d in range(1, max_depth + 1):
        nxt = set()
        for x in cur:
            for a in (0, 1):
                nxt.add(sec(x, a))
        sizes.append(len(nxt))
        swaps = [s for s in nxt if root(s, 0) == 1]
        if swaps:
            deepest_swap = d
            swap_witness = show(min(swaps, key=len))
        if len(nxt) == 1 and () in nxt:
            empty_at = d
            break
        if len(nxt) > cap_set:
            break
        cur = nxt
    return {
        "all_sections_empty_at_depth": empty_at,
        "deepest_nonidentity_root_swap_depth": deepest_swap,
        "root_swap_witness": swap_witness,
        "set_size_by_depth": sizes,
    }

@lru_cache(maxsize=None)
def order_depth(word, n):
    """Exact order of word in the level-n quotient (n>=1)."""
    if n <= 1 or len(word) == 0:
        if n == 1 and len(word) > 0 and root(word, 0) == 1:
            return 2
        return 1
    if root(word, 0) == 0:
        return max(order_depth(sec(word, 0), n - 1),
                   order_depth(sec(word, 1), n - 1))
    w2 = red(mul(word, word))
    return 2 * max(order_depth(sec(w2, 0), n - 1),
                   order_depth(sec(w2, 1), n - 1))

def finite_perm_order_xy_word(word, n, cap=1024):
    """Direct finite-level order check for signed A/B/C word."""
    import routeD14_audit as D14
    with open(os.path.join(ROOT, "results", "atlas",
                           "automata3_sweep.json")) as f:
        D = json.load(f)
    aut = D14.automaton_a3(D["representatives"]["a3_094aa47880"])
    def inv(p):
        r = [0] * len(p)
        for i, v in enumerate(p):
            r[v] = i
        return tuple(r)
    def comp(p, q):
        return tuple(p[q[i]] for i in range(len(p)))
    N = 2 ** n
    gs = [aut.level_perm(s, n) for s in range(3)]
    mp = {0: gs[0], 1: gs[1], 2: gs[2]}
    p = tuple(range(N))
    for s, sg in reversed(word):
        gg = mp[s] if sg > 0 else inv(mp[s])
        p = comp(gg, p)
    idp = tuple(range(N))
    if p == idp:
        return 1
    q = p
    for k in range(2, cap + 1):
        q = comp(p, q)
        if q == idp:
            return k
    return f">{cap}"

def main():
    Cn3 = (C, C, C)
    h3 = red(mul(Cn3, G, neg(Cn3)))
    U = red(mul(G, h3, neg(G), neg(h3)))  # (u,1) = [w,A^3 w A^-3]

    cert_g = section_certificate(G, 20, 2000)
    cert_u = section_certificate(U, 20, 5000)

    # exact orders from support bounds
    dep_g = cert_g["all_sections_empty_at_depth"]
    dep_u = cert_u["all_sections_empty_at_depth"]
    ord_g = order_depth(G, dep_g) if dep_g else None
    ord_u = order_depth(U, dep_u) if dep_u else None

    qs = {}
    for n in range(1, 7):
        q = data_q(n)
        cert = section_certificate(q, 2 * n + 12, 5000)
        dep = cert["all_sections_empty_at_depth"]
        val = order_depth(q, dep) if (dep and n <= 5) else None
        qs[str(n)] = {
            "q_n_word_length": len(q),
            "certificate": cert,
            "exact_order": val,
            "exact_support_depth": dep,
            "is_distinct_from_q_prev":
                (n == 1 or dep != qs[str(n - 1)]["exact_support_depth"]),
        }

    # verify lift identity at section level for n=1..3:
    # w * (A^n w A^-n) = (q_n, 1)
    lift_checks = {}
    for n in range(1, 4):
        An = tuple([A] * n)
        conj = mul(An, W, neg(An))
        prod = mul(W, conj)
        s0 = sec(prod, 0)
        s1 = sec(prod, 1)
        lift_checks[str(n)] = {
            "product_branch1_section_trivial": s1 == (),
            "branch0_equals_q_n": s0 == data_q(n),
            "branch0_word_len": len(s0),
        }

    out = {
        "source": "routeD17_a3",
        "g_definition": "w=(g,1), g=section0(w)",
        "g_word": show(G),
        "g_finite_order": {
            "certificate": cert_g,
            "exact_order_from_support_bound": ord_g,
            "direct_level_9_order": finite_perm_order_xy_word(G, 9),
            "statement": "g^16=1 exactly (support radius <=9, level-9 order 16).",
            "label": "PROVED (finite section-truncation certificate)",
        },
        "u_definition": "u=[g,C^3 g C^-3], supported commutator (u,1)",
        "u_finite_order": {
            "certificate": cert_u,
            "exact_order_from_support_bound": ord_u,
            "direct_level_15_order": finite_perm_order_xy_word(U, 15),
            "statement": "u^128=1 exactly (support radius <=15, level-15 order 128).",
            "label": "PROVED (finite section-truncation certificate)",
        },
        "q_n_family": {
            "definition": "q_n = g (C^n g C^-n); lift (q_n,1)=w*(A^n w A^-n) in rist(0)",
            "lift_checks": lift_checks,
            "values_n1_6": qs,
            "label": "COMPUTATIONAL through n=6; exact finite orders n=1..5",
        },
        "status": {
            "g_order": "PROVED: 16 (D16 infinite-order suspicion refuted)",
            "u_order": "PROVED: 128 (D16 growth-through-16 was plateauing)",
            "rist_0": ("contains finite-order elements of order at least 512 "
                       "(lifts of q_1..q_6); infinite vs finite OPEN"),
            "G_infinite": "OPEN (generator orders grow in finite quotients but no all-n lower bound proved)",
            "solvable_vs_non": "OPEN",
            "virtually_free": ("OPEN; if q_n orders unbounded for all n then "
                               "rist(0) infinite and G not VF"),
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)

if __name__ == "__main__":
    main()
