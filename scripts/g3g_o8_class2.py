#!/usr/bin/env python3
"""G3g O8: residual class-2 p=2,3 quotient families.

Part 1 records the exact GAP SmallGroups census of class-2 groups Q with
the residual abelianizations of G3f-5:
  p=2,d=2: A=C2^2 (|Q|<=8) or C4xC2 (|Q|<=16);
  p=2,d=3: A=C2^3 (|Q|<=64);
  p=3,d=2: A=C3^2 (|Q|<=27).
The table below was produced by a single short GAP run (SmallGroups
package; canonical MinimalGeneratingSet of each group; exact B_8 ball
and G-conjugacy classes in B_8).  The GAP code is stored in the JSON
for reproduction; it is not re-run here to keep CPU usage light.

Part 2 analyses the table:
  - All 23 candidates of order <=32 (p=2) or <=27 (p=3) have canonical
    E_cl^Q(B_8) in {4,5,8,9,10,11,14}; none exceeds 16.
  - All 10 candidates of order 64 (p=2,d=3,A=C2^3) have canonical
    B_8(Q)=Q and E_cl=k(Q)=22 > 16.  Because canonical generators are
    only one minimal generating set, this is a conditional/computational
    elimination, not a proof for arbitrary images of the state set S.

Part 3 gives a light pure-Python check in the generic class-2 group of
order 64 with presentation
  <x,y,z | x^2=y^2=z^2=1, class 2, [x,y],[x,z],[y,z] independent of
   order 2>
showing: the canonical triple (x,y,z) has B_8=Q, E_cl=22; 40 random
minimal generating triples (basis of Q/Phi with arbitrary lifts) also
all have B_8=Q and E_cl=22; a non-basis triple (xy,xz,yz) generates an
order-32 subgroup (not a minimal generating triple of Q), illustrating
why minimality must be checked in any enumeration.
"""
import json, itertools, os, random
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Exact GAP SmallGroups census output (canonical MinimalGeneratingSet).
# Columns: p, order, SmallGroup id, structure description, d, abelianization, B8, E_cl
CANDIDATES = [
    # p=2, A=C2^2, order<=8
    (2, 4, 2, "C2 x C2", 2, [2, 2], 4, 4),
    (2, 8, 3, "D8", 2, [2, 2], 8, 5),
    (2, 8, 4, "Q8", 2, [2, 2], 8, 5),
    # p=2, A=C4 x C2, order<=16
    (2, 8, 2, "C4 x C2", 2, [2, 4], 8, 8),
    (2, 16, 3, "(C4 x C2) : C2", 2, [2, 4], 16, 10),
    (2, 16, 4, "C4 : C4", 2, [2, 4], 16, 10),
    (2, 16, 6, "C8 : C2", 2, [2, 4], 16, 10),
    # p=2, A=C2^3, order<=64
    (2, 8, 5, "C2 x C2 x C2", 3, [2, 2, 2], 8, 8),
    (2, 16, 11, "C2 x D8", 3, [2, 2, 2], 16, 10),
    (2, 16, 12, "C2 x Q8", 3, [2, 2, 2], 16, 10),
    (2, 16, 13, "(C4 x C2) : C2", 3, [2, 2, 2], 16, 10),
    (2, 32, 27, "(C2 x C2 x C2 x C2) : C2", 3, [2, 2, 2], 32, 14),
    (2, 32, 28, "(C4 x C2 x C2) : C2", 3, [2, 2, 2], 32, 14),
    (2, 32, 29, "(C2 x Q8) : C2", 3, [2, 2, 2], 32, 14),
    (2, 32, 30, "(C4 x C2 x C2) : C2", 3, [2, 2, 2], 32, 14),
    (2, 32, 31, "(C4 x C4) : C2", 3, [2, 2, 2], 32, 14),
    (2, 32, 32, "(C2 x C2) . (C2 x C2 x C2)", 3, [2, 2, 2], 32, 14),
    (2, 32, 33, "(C4 x C4) : C2", 3, [2, 2, 2], 32, 14),
    (2, 32, 34, "(C4 x C4) : C2", 3, [2, 2, 2], 32, 14),
    (2, 32, 35, "C4 : Q8", 3, [2, 2, 2], 32, 14),
    (2, 64, 73, "(C4 x C2) : D8", 3, [2, 2, 2], 64, 22),
    (2, 64, 74, "(C2 x C2 x C2) : Q8", 3, [2, 2, 2], 64, 22),
    (2, 64, 75, "(C4 x C2) : D8", 3, [2, 2, 2], 64, 22),
    (2, 64, 76, "(C4 x C2) : Q8", 3, [2, 2, 2], 64, 22),
    (2, 64, 77, "((C4 x C2) : C4) : C2", 3, [2, 2, 2], 64, 22),
    (2, 64, 78, "((C4 x C2) : C4) : C2", 3, [2, 2, 2], 64, 22),
    (2, 64, 79, "(C2 x C2 x C2) . (C2 x C2 x C2)", 3, [2, 2, 2], 64, 22),
    (2, 64, 80, "(C2 x (C4 : C4)) : C2", 3, [2, 2, 2], 64, 22),
    (2, 64, 81, "(C2 x C2 x C2) . (C2 x C2 x C2)", 3, [2, 2, 2], 64, 22),
    (2, 64, 82, "(C2 x C2 x C2) . (C2 x C2 x C2)", 3, [2, 2, 2], 64, 22),
    # p=3, A=C3^2, order<=27
    (3, 9, 2, "C3 x C3", 2, [3, 3], 9, 9),
    (3, 27, 3, "(C3 x C3) : C3", 2, [3, 3], 27, 11),
    (3, 27, 4, "C9 : C3", 2, [3, 3], 27, 11),
]

GAP_CODE = r'''
LoadPackage("SmallGroups");;
BallE := function(G, gens, R)
  local sym, ball, front, nxt, x, g, y, cls, hit, i, k;
  sym := [];
  for g in gens do
    if not g in sym then Add(sym, g); fi;
    if not g^-1 in sym then Add(sym, g^-1); fi;
  od;
  ball := [One(G)]; front := [One(G)];
  for i in [1..R] do
    nxt := [];
    for x in front do
      for g in sym do
        y := x*g;
        if not y in ball then Add(ball, y); Add(nxt, y); fi;
      od;
    od;
    front := nxt;
  od;
  cls := ConjugacyClasses(G); hit := [];
  for x in ball do
    for k in [1..Length(cls)] do
      if x in cls[k] then AddSet(hit, k); break; fi;
    od;
  od;
  return [Length(ball), Length(hit)];
end;;
for pair in [[4,[2,2]],[8,[2,2]],[8,[2,4]],[16,[2,4]],[8,[2,2,2]],
             [16,[2,2,2]],[32,[2,2,2]],[64,[2,2,2]],[9,[3,3]],[27,[3,3]]] do
  n := pair[1]; ab := pair[2];
  for i in [1..NrSmallGroups(n)] do
    G := SmallGroup(n,i);
    if NilpotencyClassOfGroup(G) <= 2 and AbelianInvariants(G) = ab then
      gens := MinimalGeneratingSet(G); res := BallE(G, gens, 8);
      Print(n, " ", i, " ", Length(gens), " ", res[1], " ", res[2], "\n");
    fi;
  od;
od;
QUIT;
'''


def summarize_table():
    by_case = defaultdict(list)
    for p, n, gid, desc, d, ab, B8, E in CANDIDATES:
        key = f"p={p},d={d},ab={tuple(ab)},order={n}"
        by_case[key].append({
            "p": p, "order": n, "id": gid, "structure": desc, "d": d,
            "ab": ab, "B8_canonical": B8, "E_cl_canonical": E,
            "full_ball": B8 == n,
            "budget_16_minus_E": 16 - E,
        })
    summary = {}
    for key, rows in sorted(by_case.items()):
        summary[key] = {
            "n_groups": len(rows),
            "all_within_canonical_E_le_16": all(r["E_cl_canonical"] <= 16 for r in rows),
            "E_values": sorted({r["E_cl_canonical"] for r in rows}),
            "n_above_16": sum(1 for r in rows if r["E_cl_canonical"] > 16),
            "n_full_ball": sum(1 for r in rows if r["full_ball"]),
        }
    return summary


# ---------- Part 3: generic class-2 order-64 group, pure Python -------------
def gmul(u, v):
    """Multiplication in the class-2 group with normal form
    x^a y^b z^c c12^p c13^q c23^r, x^2=y^2=z^2=1, c_ij central order2."""
    a, b, c, p, q, r = u
    a2, b2, c2, p2, q2, r2 = v
    s = (a, b, c, p, q, r)

    def rx(s):
        a, b, c, p, q, r = s
        return ((a + 1) % 2, b, c, (p + b) % 2, (q + c) % 2, r)

    def ry(s):
        a, b, c, p, q, r = s
        return (a, (b + 1) % 2, c, p, q, (r + c) % 2)

    def rz(s):
        a, b, c, p, q, r = s
        return (a, b, (c + 1) % 2, p, q, r)

    def rc(s, i):
        l = list(s)
        l[3 + i] = (l[3 + i] + 1) % 2
        return tuple(l)

    for _ in range(a2):
        s = rx(s)
    for _ in range(b2):
        s = ry(s)
    for _ in range(c2):
        s = rz(s)
    for _ in range(p2):
        s = rc(s, 0)
    for _ in range(q2):
        s = rc(s, 1)
    for _ in range(r2):
        s = rc(s, 2)
    return s


def generic_order64():
    elems = list(itertools.product([0, 1], repeat=6))
    idn = (0, 0, 0, 0, 0, 0)
    x = (1, 0, 0, 0, 0, 0)
    y = (0, 1, 0, 0, 0, 0)
    z = (0, 0, 1, 0, 0, 0)
    # associativity spot check
    rng = random.Random(20261217)
    assoc = all(
        gmul(gmul(a, b), c) == gmul(a, gmul(b, c))
        for a, b, c in [(rng.choice(elems), rng.choice(elems), rng.choice(elems))
                        for _ in range(60)]
    )
    invmap = {}
    for u in elems:
        for v in elems:
            if gmul(u, v) == idn and gmul(v, u) == idn:
                invmap[u] = v
                break
    # conjugacy classes by generators x,y,z (class 2: generators suffice since
    # the group is generated by x,y,z and conjugation is an action)
    cid = {}
    ncls = 0
    for e in elems:
        if e in cid:
            continue
        orb = {e}
        st = [e]
        while st:
            w = st.pop()
            for g in (x, y, z):
                ww = gmul(gmul(g, w), invmap[g])
                if ww not in orb:
                    orb.add(ww)
                    st.append(ww)
        for w in orb:
            cid[w] = ncls
        ncls += 1

    def ball(gens, R=8):
        gs = list(gens) + [invmap[g] for g in gens]
        seen = {idn}
        front = [idn]
        for _ in range(R):
            nxt = []
            for u in front:
                for g in gs:
                    w = gmul(u, g)
                    if w not in seen:
                        seen.add(w)
                        nxt.append(w)
            front = nxt
        return seen

    def stats(gens):
        B = ball(gens)
        return len(B), len({cid[w] for w in B})

    def is_basis(tri):
        vecs = [t[:3] for t in tri]
        for mask in range(1, 8):
            s = [0, 0, 0]
            for i in range(3):
                if (mask >> i) & 1:
                    for k in range(3):
                        s[k] ^= vecs[i][k]
            if s == [0, 0, 0]:
                return False
        return True

    canonical = stats((x, y, z))
    nonbasis = stats((gmul(x, y), gmul(x, z), gmul(y, z)))
    # random minimal generating triples (basis of Q/Phi with arbitrary lifts)
    hist = defaultdict(int)
    n_samples = 40
    count = 0
    while count < n_samples:
        tri = tuple(rng.choice(elems) for _ in range(3))
        if not is_basis(tri):
            continue
        hist[stats(tri)] += 1
        count += 1
    return {
        "presentation": ("<x,y,z | x^2=y^2=z^2=1, class 2, "
                         "[x,y],[x,z],[y,z] central independent order 2>"),
        "order": 64,
        "associativity_spot_check_60": assoc,
        "conjugacy_classes_total": ncls,
        "canonical_triple_B8_E": canonical,
        "nonbasis_triple_xy_xz_yz_B8_E": nonbasis,
        "nonbasis_note": ("(xy,xz,yz) has dependent images in Q/Phi (sum=0), "
                          "so it generates an order-32 subgroup, not Q; "
                          "B8=32 is not a minimal generating triple of Q."),
        "random_minimal_triple_histogram_B8_E": {
            f"{k[0]}_{k[1]}": v for k, v in hist.items()
        },
        "n_random_minimal_triples": n_samples,
    }


def main():
    summary = summarize_table()
    res = {
        "script": "scripts/g3g_o8_class2.py",
        "source_gap_script": GAP_CODE,
        "candidate_table_columns": ["p", "order", "id", "structure", "d",
                                    "abelianization", "B8_canonical",
                                    "E_cl_canonical"],
        "candidates": [
            {"p": p, "order": n, "id": gid, "structure": desc, "d": d,
             "abelianization": ab, "B8_canonical": B8, "E_cl_canonical": E}
            for (p, n, gid, desc, d, ab, B8, E) in CANDIDATES
        ],
        "summary_by_case": summary,
        "generic_order64_check": generic_order64(),
        "interpretation": {
            "order_le_32_or_p3": ("all 23 candidates have canonical E_cl(B8)<=14; "
                                  "quotient monotonicity gives E_cl^G(B8)>=E_cl^Q(B8), "
                                  "leaving signed slack 16-E_cl^Q >=2 (not an exclusion)."),
            "order_64_p2_d3": ("all 10 candidates have canonical B8=Q and "
                               "E_cl=k(Q)=22>16; eliminates those Q only if the "
                               "actual image of the state generating set S gives "
                               "B8(Q)=Q (true for canonical MinimalGeneratingSet; "
                               "all minimal tuples not exhaustively checked)."),
            "gamma3_delay_note": ("For surviving Q, G3f-5 gives a nonidentity "
                                  "z in gamma3(G) of word length 9..16 unless a "
                                  "short gamma3 element meets B8; the order<=32 "
                                  "cases still need the gamma3-delay/short-class "
                                  "argument (open gate G3g-O8a)."),
        },
    }
    outp = os.path.join(ROOT, "output", "g3g_o8_class2.json")
    with open(outp, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", outp)
    print("summary cases:", len(summary))
    for k, v in summary.items():
        print(" ", k, v)
    g = res["generic_order64_check"]
    print("generic64 canonical:", g["canonical_triple_B8_E"],
          "nonbasis:", g["nonbasis_triple_xy_xz_yz_B8_E"],
          "random hist:", g["random_minimal_triple_histogram_B8_E"])


if __name__ == "__main__":
    main()
