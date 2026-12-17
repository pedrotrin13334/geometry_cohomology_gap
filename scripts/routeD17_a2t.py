#!/usr/bin/env python3
"""Route D17 a2t_a15: exact all-n relation [z,y]^3=1 and HNN quotient.

All-n proof (formal sections, no finite truncation):
  c=[z,y]=z y z y^-1.  In the y,z recursion
      z=(z,z,z)tau_z, tau_z=(0 2),
      y=(y,y,zy)tau_y, tau_y=(1 2),
  the formal sections of c^3 are (c^3, z c^3 z, c^3).
  If c^3 were nontrivial, let n be the first level at which it acts
  nontrivially. Since its root permutation is trivial, its sections at
  level n act on level n-1; each section is a conjugate of c^3 and hence
  acts trivially on level n-1 by minimality. Thus c^3 acts trivially on
  level n, contradiction. Faithfulness gives c^3=1.

Consequences:
  s=y z y^-1 is an involution and c=z s has order 3, so <z,s> ~= S3.
  G=<z,y> is a quotient of the HNN extension H=<S3,y | y z y^-1=s>.
  H is an HNN extension of a finite group along a finite subgroup, hence
  virtually free.  Whether the map H -> G is injective is OPEN.

Light, single-threaded. Writes output/routeD17_a2t.json only.
"""
from __future__ import annotations
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD17_a2t.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeD15_audit as D15  # noqa: E402

TAUZ = (2, 1, 0)   # swaps 0,2
TAUY = (0, 2, 1)   # swaps 1,2

def inv_letter(l):
    s, e = l
    return l if s == 'z' else (s, -e)

def red(w):
    """Free-product reduction in C2 * <y> (z^2=1, y y^-1=1)."""
    st = []
    for l in w:
        if st and st[-1] == inv_letter(l):
            st.pop()
        else:
            st.append(l)
    return tuple(st)

def root_letter(l, a):
    return TAUZ[a] if l[0] == 'z' else TAUY[a]

def sec_letter(l, a):
    s, e = l
    if s == 'z':
        return (('z', 0),)
    if e == 1:
        return {0: (('y', 1),), 1: (('y', 1),),
                2: (('z', 0), ('y', 1))}[a]
    return {0: (('y', -1),), 1: (('y', -1), ('z', 0)),
            2: (('y', -1),)}[a]

def rootact(w, a):
    b = a
    for l in reversed(w):
        b = root_letter(l, b)
    return b

def secword(w, a):
    if not w:
        return ()
    if len(w) == 1:
        return sec_letter(w[0], a)
    l = w[0]
    rest = w[1:]
    ha = rootact(rest, a)
    return red(secword((l,), ha) + secword(rest, a))

def fmt(w):
    return ''.join(('z' if s == 'z' else ('y' if e > 0 else 'Y'))
                   for s, e in w) or '1'

def mul(*ws):
    o = []
    for w in ws:
        o.extend(w)
    return red(tuple(o))

def invw(w):
    return tuple(inv_letter(l) for l in reversed(w))

def finite_checks():
    aut = D15.a2t_aut()
    # convert a y,z word into original x,y signed word (z = x y^-1)
    def to_xy(w):
        out = []
        for s, e in w:
            if s == 'y':
                out.append((1, e))
            else:
                # z = (0,1),(1,-1)
                out.extend([(0, 1), (1, -1)])
        return tuple(out)
    def inv_perm(p):
        r = [0] * len(p)
        for i, v in enumerate(p):
            r[v] = i
        return tuple(r)
    def comp(p, q):
        return tuple(p[q[i]] for i in range(len(p)))
    def ev_xy(word, n):
        N = 3 ** n
        gs = [aut.level_perm(s, n) for s in range(2)]
        p = tuple(range(N))
        for s, sg in reversed(word):
            g = gs[s] if sg > 0 else inv_perm(gs[s])
            p = comp(g, p)
        return p
    def order(p, cap=200):
        idp = tuple(range(len(p)))
        if p == idp:
            return 1
        q = p
        for k in range(2, cap + 1):
            q = comp(p, q)
            if q == idp:
                return k
        return f">{cap}"
    y = (('y', 1),); z = (('z', 0),); Y = (('y', -1),)
    c = mul(z, y, z, Y)
    c3 = mul(c, c, c)
    rows = {}
    for n in range(3, 10):
        rows[str(n)] = order(ev_xy(to_xy(c3), n))
    return {
        "c_equals_zyzY": fmt(c),
        "c3_finite_level_orders_n3_9": rows,
        "z_order_n3_9": {str(n): order(ev_xy(to_xy(z), n)) for n in range(3, 10)},
    }

def main():
    y = (('y', 1),); z = (('z', 0),); Y = (('y', -1),)
    c = mul(z, y, z, Y)
    c3 = mul(c, c, c)
    secs = [secword(c3, a) for a in range(3)]
    zc3z = mul(z, c3, z)
    all_n_proof = {
        "statement": "c=[z,y]=z y z y^{-1} satisfies c^3=1 in G for all n.",
        "c_word": fmt(c),
        "c3_word": fmt(c3),
        "root_perm_c3": [rootact(c3, a) for a in range(3)],
        "formal_sections_c3": [fmt(s) for s in secs],
        "section0_equals_c3": secs[0] == c3,
        "section1_equals_z_c3_z": secs[1] == zc3z,
        "section2_equals_c3": secs[2] == c3,
        "minimal_level_argument": (
            "If c^3 were nontrivial, let n>=2 be minimal with nontrivial "
            "action on level n. Root(c^3)=id and sections at all three "
            "branches are conjugates of c^3, hence act trivially on level "
            "n-1 by minimality. Therefore c^3 fixes level n, contradiction. "
            "Faithfulness of the tree action gives c^3=1 in the infinite group."),
        "label": "PROVED",
    }
    hnn = {
        "s_definition": "s = y z y^{-1}",
        "facts": ["z^2=1", "s^2=1 (conjugate of involution z)",
                  "c=z s has order 3 (proved above)", "<z,s> ~= S3"],
        "presentation_quotient": (
            "G=<z,y> is a quotient of H=<S3,y | y z y^{-1}=s>, an HNN "
            "extension of the finite group S3 along the C2 subgroup <z> "
            "identified with <s>.  H is virtually free (HNN extension of "
            "finite groups along finite subgroups; Bass-Serre tree has "
            "finite stabilizers and finite quotient graph)."),
        "consequence_if_injective": (
            "If H -> G is faithful, then G ~= H is virtually free (and "
            "non-elementary, hence non-solvable), so a2t_a15 satisfies D-A'."),
        "injectivity": "OPEN (no extra relation found in small tests; no all-n proof)",
        "label": "PROVED QUOTIENT / CONDITIONAL VF",
    }
    out = {
        "source": "routeD17_a2t",
        "all_n_commutator_order3": all_n_proof,
        "finite_checks": finite_checks(),
        "hnn_quotient_structure": hnn,
        "status": {
            "solvable": "OPEN",
            "virtually_free": "OPEN, conditional on faithfulness of HNN H -> G",
            "virtually_solvable": ("excluded if faithfulness holds; otherwise OPEN; "
                                   "ell(G)>=5 from A25 excludes bounded length<=4 only"),
            "type_richness": "OPEN",
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)

if __name__ == "__main__":
    main()
