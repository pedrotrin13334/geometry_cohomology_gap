#!/usr/bin/env python3
"""Route D17 D-C: audit of the remaining exponential-family / localization gate.

This script records:
  * an exact formal-section re-verification of the six Basilica identities
    used in C12-4 (PROVED weak branch over B');
  * the multiset wall obstruction: independent rigid decorations on
    disjoint branches produce only unions (multisets) of local cycle
    types; under type-poorness these contribute exp(o(R)) types, not an
    exponential family;
  * the Basilica B' localization obstruction: B/B' ~= Z^2 is infinite,
    so no level stabilizer (finite index) lies in B' (RA34); D3-5 linear
    localization for B' is therefore impossible.

No new exponential family or type-poorness theorem is proved; D-C stays
GOAL.  Light, single-threaded. Writes output/routeD17_dc.json only.
"""
from __future__ import annotations
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD17_dc.json")

# Basilica generators a,b: root perms a=swap, b=id; sections:
# a_0=1, a_1=b; b_0=1, b_1=a.
# Signed letter (state, sign): 0=a, 1=b.
ROOT_PERM = {0: (1, 0), 1: (0, 1)}

def invl(l):
    return (l[0], -l[1])

def red(w):
    st = []
    for l in w:
        if st and st[-1] == invl(l):
            st.pop()
        else:
            st.append(l)
    return tuple(st)

def root_letter(l, x):
    return ROOT_PERM[l[0]][x]

def sec_letter(l, x):
    s, sg = l
    # positive sections
    if s == 0:  # a
        base = {0: (), 1: ((1, 1),)}[x]
    else:       # b
        base = {0: (), 1: ((0, 1),)}[x]
    if sg == 1:
        return base
    # inverse section at x = inverse of positive section at sigma^{-1}(x)
    # root perms are involutions here
    x2 = ROOT_PERM[s][x]
    if s == 0:
        base2 = {0: (), 1: ((1, 1),)}[x2]
    else:
        base2 = {0: (), 1: ((0, 1),)}[x2]
    return tuple((t[0], -t[1]) for t in reversed(base2))

def rootact(w, x):
    y = x
    for l in reversed(w):
        y = root_letter(l, y)
    return y

def secword(w, x):
    if not w:
        return ()
    if len(w) == 1:
        return red(sec_letter(w[0], x))
    l = w[0]
    rest = w[1:]
    hx = rootact(rest, x)
    return red(secword((l,), hx) + secword(rest, x))

def mul(*ws):
    o = []
    for w in ws:
        o.extend(w)
    return red(tuple(o))

def neg(w):
    return tuple(invl(l) for l in reversed(w))

def show(w):
    return ''.join(('a' if s == 0 else 'b') + ('-' if e < 0 else '')
                   for s, e in w) or '1'

def main():
    a = ((0, 1),); b = ((1, 1),)
    c = mul(a, b, neg(a), neg(b))
    d = mul(a, a, b, neg(a), neg(a), neg(b))
    ident = {}
    ident["c_sections_eq_(bab^-1,a^-1)"] = (
        show(secword(c, 0)) == show(mul(b, a, neg(b))),
        show(secword(c, 1)) == show(neg(a)))
    ident["d_sections_eq_(1,c^-1)"] = (
        secword(d, 0) == () and show(secword(d, 1)) == show(neg(c)))
    # a^-1 d a sections
    ada = mul(neg(a), d, a)
    ident["a^-1_d_a_eq_(c^-1,1)"] = (
        show(secword(ada, 0)) == show(neg(c)) and secword(ada, 1) == ())
    aca = mul(neg(a), c, a)
    ident["a^-1_c_a_eq_(a^-1,a)"] = (
        show(secword(aca, 0)) == show(neg(a)) and
        show(secword(aca, 1)) == show(a))
    a2 = mul(a, a)
    ident["a2_eq_(b,b)"] = (
        show(secword(a2, 0)) == show(b) and show(secword(a2, 1)) == show(b))
    ident["b_eq_(1,a)"] = (
        secword(b, 0) == () and show(secword(b, 1)) == show(a))
    all_ok = all(ident.values())

    # Toy illustration of multiset vs ordered decorations:
    # q local types with cost 1, total budget R: ordered words q^R versus
    # multisets binom(R+q-1,R).  Fixed q is polynomial, not exponential.
    toy = {}
    q = 4
    for R in (8, 16, 32):
        import math
        toy[str(R)] = {
            "ordered_free_assignments": q ** R,
            "realized_multiset_types": math.comb(R + q - 1, R),
        }

    out = {
        "source": "routeD17_dc",
        "basilica_C12_identities": {
            "checks": {k: {"ok": bool(v)} for k, v in ident.items()},
            "all_ok": all_ok,
            "label": "PROVED formal-section certificate (re-verifies C12-4 input)",
        },
        "multiset_wall": {
            "statement": (
                "For independent rigid decorations on disjoint branches, "
                "the cycle type is the disjoint union (multiset) of local "
                "cycle types.  If local types of word length r are <= "
                "exp(o(r)), the number of multisets with total cost <=R is "
                "exp(o(R)), not exponential.  Free ordered assignments are "
                "not realizable."),
            "reference": "D3-6 / D6-2 / D15-2",
            "toy_counts": toy,
            "label": "PROVED OBSTRUCTION (to independent-decoration route)",
        },
        "basilica_Bprime_localization": {
            "obstruction": (
                "B/B' ~= Z^2 is infinite (C12-4/D6-3/A10-RA34).  Every "
                "level stabilizer has finite index in B, so no level "
                "stabilizer lies in B' (or any subgroup of B').  Hence the "
                "D3-5 finite-index depth-1 localization hypothesis for K=B' "
                "fails; B' cannot be localized by containing a stabilizer."),
            "weak_branch_gives": "G' x G' <= psi(G' cap St(1)) (C12-4), so infinite rigid stabilizers (D16-10)",
            "label": "PROVED OBSTRUCTION; exponential family remains GOAL",
        },
        "status": {
            "realizable_exponential_family": "GOAL / OPEN",
            "rigorous_type_poor_obstruction": (
                "Only the multiset wall for independent rigid decorations "
                "is proved; no general type-poorness obstruction obtained."),
            "D_C": "GOAL / OPEN",
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)

if __name__ == "__main__":
    main()
