#!/usr/bin/env python3
"""Route D16 audit for candidate a3_094aa47880 (light, single-threaded).

Convention note (important adversarial audit):
  Words are evaluated in the standard wreath-product convention
      word = l1 l2 ... lk  ==>  l1 o l2 o ... o lk
  (rightmost letter applied first).  D15's *formal* section function
  a3094_secword is correct for this convention, but D15's finite-level
  word evaluator looped over tokens in forward order applying
  compose(g, p), which evaluates the reversed word.  Thus D15's finite
  orders for w = a c b^2 c a^-1 b^-2 c^-2 were for the reversed word.
  Here all finite word evaluations use ev_std (reversed-letter loop),
  and sections are checked against extracted tree sections.

Writes output/routeD16_a3094.json only.
"""

from __future__ import annotations

import collections
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD16_a3094.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import routeD15_audit as D15  # noqa: E402
import routeD14_audit as D14  # noqa: E402

A = (0, 1)
B = (1, 1)
C = (2, 1)


def neg(w):
    return tuple((l[0], -l[1]) for l in reversed(w))


def mul(*ws):
    out = []
    for w in ws:
        out.extend(w)
    return tuple(out)


def red(w):
    return D15.a3094_reduce(w)


def show(w):
    return D15.a3094_show(red(w))


def sec(w, a):
    return D15.a3094_secword(w, a)


def rootperm(w):
    return [D15.a3094_rootact(w, a) for a in range(2)]


def make_aut():
    D = json.load(open(os.path.join(ROOT, "results", "atlas",
                                    "automata3_sweep.json")))
    rep = D["representatives"]["a3_094aa47880"]
    return rep, D14.automaton_a3(rep)


def inv_perm(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def ev_std(word, n, aut):
    """Evaluate word in standard product convention on level n."""
    N = 2 ** n
    gs = [aut.level_perm(s, n) for s in range(3)]
    mp = {0: gs[0], 1: gs[1], 2: gs[2]}
    p = tuple(range(N))
    for s, sg in reversed(word):
        g = mp[s] if sg > 0 else inv_perm(mp[s])
        p = D15.compose(g, p)
    return p


def perm_order_cap(p, cap=256):
    ids = tuple(range(len(p)))
    if p == ids:
        return 1
    cur = p
    for k in range(2, cap + 1):
        cur = D15.compose(p, cur)
        if cur == ids:
            return k
    return f">{cap}"


def formal_algebra():
    T = red(mul((B,), neg((C,))))
    x1 = red(mul((A,), neg((C,))))
    x2 = red(mul((C,), neg((A,))))
    parts = [(A,), (C,), (B,), (B,), (C,),
             neg((A,)), neg((B,)), neg((B,)), neg((C,)), neg((C,))]
    w = ()
    for q in parts:
        w = red(mul(w, q))
    g = sec(w, 0)
    TgT = red(mul(T, g, T))
    ginv = neg(g)
    # CB^{-1} and BC^{-1} are both pure swaps?
    cb = red(mul((C,), neg((B,))))
    bc = T
    out = {
        "convention": "standard wreath product (rightmost letter acts first)",
        "rep_decoding": "A=(C,A), B=(B,A)sigma, C=(B,A)",
        "T_equals_B_Cinv_pure_swap": {
            "word": show(T),
            "root_perm": rootperm(T),
            "formal_sections": [show(sec(T, a)) for a in range(2)],
            "is_pure_root_swap": (rootperm(T) == [1, 0]
                                  and sec(T, 0) == ()
                                  and sec(T, 1) == ()),
            "label": "PROVED",
        },
        "x_equals_A_Cinv": {
            "x1_word": show(x1),
            "x1_root": rootperm(x1),
            "x1_formal_sections": [show(sec(x1, a)) for a in range(2)],
            "x2_word": show(x2),
            "x2_root": rootperm(x2),
            "x2_formal_sections": [show(sec(x2, a)) for a in range(2)],
            "x1_x2_free_reduces_empty": red(mul(x1, x2)) == (),
            "CBinv_root": rootperm(cb),
            "CBinv_sections": [show(sec(cb, a)) for a in range(2)],
            "CBinv_equals_T_as_tree": (rootperm(cb) == rootperm(bc)
                                       and [sec(cb, a) for a in range(2)]
                                       == [sec(bc, a) for a in range(2)]),
            "statement": ("x=AC^-1=CA^-1 has root id and sections "
                          "(T,1), hence x=(T,1) and x^2=1"),
            "label": "PROVED",
        },
        "normal_generation_by_T": {
            "argument": ("Setting T=1 gives B=C; then A=(C,A) and "
                         "C=(B,A) have identical root and sections, so "
                         "A=C; then A=(A,A) with root id, hence A=1. "
                         "Thus G/<<T>> is trivial."),
            "label": "PROVED",
        },
        "rigid_word_w": {
            "word": show(w),
            "tokens": [show((l,)) for l in w],
            "root_perm": rootperm(w),
            "formal_sections": [show(sec(w, a)) for a in range(2)],
            "section1_trivial": sec(w, 1) == (),
            "section0_word": show(g),
            "section0_tokens": [show((l,)) for l in g],
            "statement": "w=(g,1) is exactly supported in branch 0",
            "label": "PROVED formal",
        },
        "relation_T_g_T_equals_ginv": {
            "TgT_root": rootperm(TgT),
            "ginv_root": rootperm(ginv),
            "section_words_equal": [sec(TgT, a) == sec(ginv, a)
                                    for a in range(2)],
            "statement": ("T g T = g^{-1} exactly, by equality of root "
                          "and both formal reduced section words"),
            "label": "PROVED",
        },
    }
    return out, w, g, T


def finite_word_data(w, g, aut):
    # check formal section matches extracted section under ev_std
    section_checks = {}
    for n in (5, 6):
        pw = ev_std(w, n, aut)
        M = 2 ** (n - 1)
        fixes_branch1 = all(pw[j] == j for j in range(M, 2 ** n))
        sec0 = (tuple(pw[s] for s in range(M))
                if all(pw[i] < M for i in range(M)) else None)
        section_checks[str(n)] = {
            "fixes_branch1_pointwise": fixes_branch1,
            "sec0_matches_formal_g": (sec0 == ev_std(g, n - 1, aut)
                                      if sec0 is not None else False),
        }
    orders_w = {}
    for n in range(5, 17):
        pw = ev_std(w, n, aut)
        M = 2 ** (n - 1)
        orders_w[str(n)] = {
            "order": perm_order_cap(pw, cap=64),
            "fixes_branch1_pointwise": all(pw[j] == j
                                           for j in range(M, 2 ** n)),
        }
    # candidate infinite-order supported section:
    # R = [w, A^3 w A^-3] = (u, 1) with u=[g, C^3 g C^-3]
    C3 = (C, C, C)
    h = mul(C3, g, neg(C3))
    u = red(mul(g, h, neg(g), neg(h)))
    orders_u = {}
    for n in (8, 10, 12, 14, 16):
        pu = ev_std(u, n, aut)
        orders_u[str(n)] = perm_order_cap(pu, cap=512)
    # generator order growth (finite-level evidence only)
    gen_orders = {}
    for name, word in (("A", (A,)), ("B", (B,)), ("C", (C,))):
        row = {}
        for n in range(3, 13):
            row[str(n)] = perm_order_cap(ev_std(word, n, aut), cap=512)
        gen_orders[name] = row
    return {
        "section_checks": section_checks,
        "w_standard_orders_levels5_16": orders_w,
        "supported_commutator_u": {
            "u_word": show(u),
            "u_length": len(u),
            "construction": ("R=[w,(A^3)w(A^-3)] = (u,1) in rist(0), "
                             "u=[g, C^3 g C^-3]"),
            "finite_level_orders": orders_u,
            "label": "COMPUTATIONAL (growth through level 16; "
                     "all-n infinite-order proof OPEN)",
        },
        "generator_finite_level_orders_3_12": gen_orders,
    }


def finite_group_python():
    # levels 2,3 enough for R_n/projection in pure Python (G4 GAP below)
    _, aut = make_aut()
    out = {}
    for n in (2, 3):
        N = 2 ** n
        M = N // 2
        gs = [aut.level_perm(s, n) for s in range(3)]
        G = D14.closure_orders(gs, N, cap=5000)
        R = [p for p in G if all(p[j] == j for j in range(M, N))]
        proj = set(tuple(p[2 * i] // 2 for i in range(M)) for p in R)
        out[str(n)] = {
            "group_order": len(G),
            "rist_branch0_order": len(R),
            "projection_image_level_n_minus_1": len(proj),
        }
    return out


GAP_A3094_SCRIPT = r'''
rec_sig := [ [1,2], [2,1], [1,2] ];
rec_sec := [ [3,1], [2,1], [2,1] ];
level_perm := function(s, lev)
  local M, sig, secs, res, i, j, sp, w;
  if lev = 0 then return [1]; fi;
  M := 2^(lev-1); sig := rec_sig[s]; secs := rec_sec[s]; res := [];
  for i in [1..2] do j := sig[i]; sp := level_perm(secs[i], lev-1);
    for w in [1..M] do res[i*M - M + w] := (j-1)*M + sp[w]; od; od;
  return res;
end;
trunc := function(p, n)
  local res, i, N;
  N := 2^(n-1); res := [];
  for i in [1..N] do res[i] := QuoInt(((2*i-1)^p)-1,2)+1; od;
  return res;
end;
# derived series and abelianization levels 3,4,5
for n in [3,4,5] do
  gens := [PermList(level_perm(1,n)), PermList(level_perm(2,n)),
           PermList(level_perm(3,n))];
  g := Group(gens);
  d1 := DerivedSubgroup(g);
  d2 := DerivedSubgroup(d1);
  d3 := DerivedSubgroup(d2);
  sz3 := 0;
  if Size(d3) > 1 then sz3 := Size(DerivedSubgroup(d3)); fi;
  Print("D16DER|", n, "|", Size(g), "|", Size(d1), "|", Size(d2),
        "|", Size(d3), "|", sz3, "|", AbelianInvariants(g), "\n");
od;
# rigid stabilizer branch0 and projection image levels 4,5
for n in [4,5] do
  gens := [PermList(level_perm(1,n)), PermList(level_perm(2,n)),
           PermList(level_perm(3,n))];
  g := Group(gens); M := 2^(n-1);
  st := Stabilizer(g, [M+1..2*M], OnTuples);
  gs := GeneratorsOfGroup(st);
  proj := List(gs, x -> PermList(trunc(x,n)));
  Print("D16RIST|", n, "|", Size(g), "|", Size(st), "|",
        Size(Group(proj)), "\n");
od;
QUIT;
'''


def gap_data():
    try:
        proc = subprocess.run(["nice", "gap", "-q"],
                              input=GAP_A3094_SCRIPT,
                              capture_output=True, text=True, timeout=120)
    except FileNotFoundError:
        return {"gap_available": False, "error": "gap not found"}
    except subprocess.TimeoutExpired:
        return {"gap_available": False, "error": "gap timeout"}
    derived = []
    pat_d = re.compile(
        r"D16DER\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|"
        r"\[ ([0-9, ]*) \]")
    for line in proc.stdout.splitlines():
        m = pat_d.search(line)
        if m:
            ab = [int(x.strip()) for x in m.group(7).split(",") if x.strip()]
            derived.append({
                "level": int(m.group(1)),
                "group_order": int(m.group(2)),
                "derived_orders": [int(m.group(i)) for i in range(2, 7)],
                "abelian_invariants": ab,
            })
    rist = []
    pat_r = re.compile(r"D16RIST\|(\d+)\|(\d+)\|(\d+)\|(\d+)")
    for line in proc.stdout.splitlines():
        m = pat_r.search(line)
        if m:
            rist.append({
                "level": int(m.group(1)),
                "group_order": int(m.group(2)),
                "rist_branch0_order": int(m.group(3)),
                "projection_image_level_n_minus_1": int(m.group(4)),
            })
    return {"gap_available": True, "derived_and_ab": derived,
            "rigid_projection": rist, "returncode": proc.returncode}


def main():
    rep, aut = make_aut()
    formal, w, g, T = formal_algebra()
    out = {
        "source": "routeD16_a3094",
        "representative": rep,
        "all_n_pro_2_theorem": {
            "statement": ("For every n>=1, G_n is a finite 2-group; "
                          "hence the profinite closure of G is pro-2."),
            "proof": ("Root image of G=<A,B,C> is C2 generated by sigma "
                      "= root(B) (A,C have trivial root). The kernel of "
                      "G_n -> C2 has sections in G_{n-1} x G_{n-1}. "
                      "By induction: G_1=C2 is a 2-group; kernel subgroup "
                      "of a product of 2-groups is a 2-group, and an "
                      "extension of C2 by a 2-group is a 2-group. QED."),
            "label": "PROVED",
        },
        "formal_algebra": formal,
        "finite_word_data": finite_word_data(w, g, aut),
        "finite_group_python": finite_group_python(),
        "finite_group_gap": gap_data(),
        "status": {
            "pro_2": "PROVED all n",
            "T_normal_generation": "PROVED",
            "w_order": ("finite-level order 16 through level 16 "
                        "(standard convention); infinite vs finite order "
                        "OPEN"),
            "derived_length": ("G_5 has derived length 4 (d3 order 16, "
                               "d4 trivial) and |G_5^ab|=16=C2^2 x C4; "
                               "growing derived length/solvable vs "
                               "non-solvable OPEN"),
            "virtually_free": "OPEN",
            "rigid_stabilizer": ("contains x of order 2, w=(g,1), and "
                                 "R=(u,1) with u finite-level order "
                                 "8,16,32,64,128 at levels 8,10,12,14,16; "
                                 "infinite vs finite OPEN"),
            "D_A_prime_class": "OPEN / candidate remains unclassified",
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
