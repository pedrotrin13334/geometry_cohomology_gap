#!/usr/bin/env python3
"""Route D14 audit (light, single-threaded).

Computes:
  1. finite-state D-A' candidate classification for a3_6ca04abc9f,
     a3_8217003050, and a4b_60262579db, including exact finite-level
     orders/derived layer orders and explicit infinite-order elements
     in rigid stabilizers;
  2. a GS3 exact rigid element h = (aaTAAt,1,1) and its finite-level
     support/order checks (D-C concrete building block);
  3. GAP checks (if available) of a2t_a15 finite-level branch-0 rigid
     stabilizers at levels 4-7 and their projection to level n-1.

Writes output/routeD14_audit.json only.
"""

from __future__ import annotations

import ast
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD14_audit.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeD8_audit as R8  # noqa: E402


# ----------------------------------------------------------------------
# permutation / group utilities
# ----------------------------------------------------------------------

def inv_perm(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def compose(p, q):
    return R8.compose(p, q)


def closure_orders(gens, N, cap=30000):
    ident = tuple(range(N))
    S = {ident}
    frontier = [ident]
    gs = []
    for g in gens:
        if g not in gs:
            gs.append(g)
        ig = inv_perm(g)
        if ig not in gs:
            gs.append(ig)
    while frontier:
        nf = []
        for x in frontier:
            for g in gs:
                y = compose(g, x)
                if y not in S:
                    S.add(y)
                    nf.append(y)
                    if len(S) > cap:
                        return S
        frontier = nf
    return S


def minimal_gens(H, N):
    elems = list(H)
    gens = []
    S = {tuple(range(N))}
    for g in elems:
        if g not in S:
            gens.append(g)
            S = closure_orders(gens, N, cap=len(H) + 10)
    return gens


def commutator(a, b):
    ia = inv_perm(a)
    ib = inv_perm(b)
    return compose(compose(a, b), compose(ia, ib))


def derived_subgroup(H, gens, N):
    comms = [commutator(gens[i], gens[j])
             for i in range(len(gens)) for j in range(i + 1, len(gens))]
    S = closure_orders(comms, N, cap=len(H) + 10)
    changed = True
    while changed:
        changed = False
        new = []
        for a in list(S):
            for g in gens:
                c = commutator(a, g)
                if c not in S:
                    new.append(c)
        if new:
            S = closure_orders(list(S) + new, N, cap=len(H) + 10)
            changed = True
    return S


def derived_series_orders(H, N, max_layers=6):
    gen = minimal_gens(H, N)
    out = []
    cur = H
    for _ in range(max_layers):
        out.append(len(cur))
        if len(cur) == 1:
            break
        nxt = derived_subgroup(cur, gen, N)
        if len(nxt) == len(cur):
            break
        gen = minimal_gens(nxt, N) if len(nxt) > 1 else []
        cur = nxt
    return out


def root_sections(p, n, d):
    M = d ** (n - 1)
    sigs = []
    secs = []
    for a in range(d):
        b = p[a * M] // M
        sigs.append(b)
        secs.append(tuple(p[a * M + w] - b * M for w in range(M)))
    return tuple(sigs), secs


def is_identity(p):
    return all(p[i] == i for i in range(len(p)))


def perm_order(p, cap=200000):
    N = len(p)
    ident = tuple(range(N))
    q = ident
    k = 0
    while True:
        q = compose(p, q)
        k += 1
        if q == ident:
            return k
        if k > cap:
            return None


# ----------------------------------------------------------------------
# sweep representative parsing
# ----------------------------------------------------------------------

def parse_cycle_obj(obj, d):
    if isinstance(obj, str):
        s = obj.strip()
        if s in ("()", ""):
            return tuple(range(d))
        cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    else:
        if obj in ((), []):
            return tuple(range(d))
        cyc = [int(x) - 1 for x in obj]
    p = list(range(d))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def automaton_from_rep(rep, d):
    trans = rep["trans"]
    outs = rep["outs"]
    if isinstance(trans, str):
        trans = ast.literal_eval(trans)
    if isinstance(outs, str):
        outs = ast.literal_eval(outs)
    recs = []
    for s in range(len(outs)):
        sig = parse_cycle_obj(outs[s], d)
        sec = tuple(v - 1 for v in trans[s])
        recs.append((sig, sec))
    return R8.Automaton(d, recs)


def automaton_a3(rep):
    return automaton_from_rep(rep, 2)


# ----------------------------------------------------------------------
# 1. candidate classification
# ----------------------------------------------------------------------

def basilica_pair_checks(aut, name, levels=(2, 3, 4, 5, 6, 8)):
    """a3_6ca / a4b_602: p=AB, q=CB; p=(q,1), q=(p,1)sigma."""
    out = {}
    p_power_nontriv = {}
    support_levels = {}
    for n in levels:
        A = aut.level_perm(0, n)
        B = aut.level_perm(1, n)
        C = aut.level_perm(2, n)
        p = compose(A, B)
        q = compose(C, B)
        sig, secs = root_sections(p, n, 2)
        half = 2 ** (n - 1)
        support_levels[str(n)] = {
            "p_root_sig": list(sig),
            "p_section1_identity": secs[1] == tuple(range(half)),
            "p_nontrivial": not is_identity(p),
        }
        if n >= 2:
            # p=(q,1), q=(p,1)sigma => p^2=((q_{n-1})^2,1) and
            # q^2=(p,p); hence p^2 = (((p_{n-2},p_{n-2})),1).
            p2 = compose(p, p)
            sig2, secs2 = root_sections(p2, n, 2)
            pprev2 = compose(aut.level_perm(0, n - 2),
                             aut.level_perm(1, n - 2))
            sec0 = secs2[0]
            ssig0, ssec0 = root_sections(sec0, n - 1, 2)
            pattern = (sig2 == (0, 1)
                       and secs2[1] == tuple(range(2 ** (n - 1)))
                       and ssig0 == (0, 1)
                       and ssec0[0] == pprev2 and ssec0[1] == pprev2)
            out.setdefault("p2_recursion_checks", {})[str(n)] = {
                "root_id": sig2 == (0, 1),
                "section1_id": secs2[1] == tuple(range(2 ** (n - 1))),
                "inner_sec0_root_id": ssig0 == (0, 1),
                "inner_sections_equal_p_level_n_minus_2": (
                    ssec0[0] == pprev2 and ssec0[1] == pprev2),
                "matches_p2_eq_(((p,p),1))": pattern,
            }
        if n in (2, 4, 6, 8):
            # p^{2^k} at level n for n=2k+2
            k = n // 2 - 1
            pp = p
            for _ in range(k):
                pp = compose(pp, pp)
            p_power_nontriv[str(n)] = {
                "k": k,
                "exponent": 2 ** k,
                "nontrivial": not is_identity(pp),
                "order_at_level": perm_order(pp),
            }
    out["p_support_checks"] = support_levels
    out["p_power_nontrivial_level_2k_plus_2"] = p_power_nontriv
    return out


def a3_821_checks(aut, levels=(2, 3, 4, 5, 6)):
    """a3_821: T=BC^-1 pure swap; u=AB^-1, w=BA^-1, y=CA^-1, a=Tu.

    Identities: u^2=w^2=T^2=1; u=(w,T), w=(u,T);
    y=(u,T)sigma=T w; a=(w,T)sigma=T u;
    y^2=(a,a^-1); a^2=(y,y^-1).
    x=(C,B)(A,B)^-1=(y,1) in rist(0) has infinite order.
    """
    out = {"identities": {}, "x_support": {}, "y_power_nontriv": {}}
    # base level-1 check for y (k=0): root 3? binary here; y has root sigma
    A1, B1, C1 = [aut.level_perm(s, 1) for s in range(3)]
    y1 = compose(C1, inv_perm(A1))
    out["y_power_nontriv"]["1"] = {
        "k": 0,
        "exponent": 1,
        "nontrivial": not is_identity(y1),
        "order": perm_order(y1),
    }
    for n in levels:
        N = 2 ** n
        ident = tuple(range(N))
        A, B, C = [aut.level_perm(s, n) for s in range(3)]
        T = compose(B, inv_perm(C))
        u = compose(A, inv_perm(B))
        w = compose(B, inv_perm(A))
        y = compose(C, inv_perm(A))
        a = compose(T, u)
        pure = tuple((1 - (i // (N // 2))) * (N // 2) + (i % (N // 2))
                     for i in range(N))
        entry = {
            "T_pure_root_swap": T == pure,
            "T2": compose(T, T) == ident,
            "u2": compose(u, u) == ident,
            "w2": compose(w, w) == ident,
            "y_eq_Tw": y == compose(T, w),
            "a_eq_Tu": a == compose(T, u),
            "y_eq_CAinv": y == compose(C, inv_perm(A)),
        }
        if n >= 2:
            Ah, Bh, Ch = [aut.level_perm(s, n - 1) for s in range(3)]
            Th = compose(Bh, inv_perm(Ch))
            uh = compose(Ah, inv_perm(Bh))
            wh = compose(Bh, inv_perm(Ah))
            yh = compose(Ch, inv_perm(Ah))
            ah = compose(Th, uh)
            sy, ssy = root_sections(y, n, 2)
            sa, ssa = root_sections(a, n, 2)
            su, ssu = root_sections(u, n, 2)
            sw, ssw = root_sections(w, n, 2)
            entry["u_eq_(w,T)"] = (su == (0, 1) and ssu[0] == wh
                                   and ssu[1] == Th)
            entry["w_eq_(u,T)"] = (sw == (0, 1) and ssw[0] == uh
                                   and ssw[1] == Th)
            entry["y_root_sigma_secs_(u,T)"] = (sy == (1, 0)
                                                and ssy[0] == uh
                                                and ssy[1] == Th)
            entry["a_root_sigma_secs_(w,T)"] = (sa == (1, 0)
                                                and ssa[0] == wh
                                                and ssa[1] == Th)
            y2 = compose(y, y)
            a2 = compose(a, a)
            sy2, ssy2 = root_sections(y2, n, 2)
            sa2, ssa2 = root_sections(a2, n, 2)
            entry["y2_secs_(a,ainv)"] = (sy2 == (0, 1)
                                         and ssy2[0] == ah
                                         and ssy2[1] == inv_perm(ah))
            entry["a2_secs_(y,yinv)"] = (sa2 == (0, 1)
                                         and ssa2[0] == yh
                                         and ssa2[1] == inv_perm(yh))
        # x=(C,B)(A,B)^-1 = (T A)*(T C T)^-1
        TB = compose(T, A)
        ABpair = compose(compose(T, C), T)
        x = compose(TB, inv_perm(ABpair))
        half = N // 2
        sigx, secsx = root_sections(x, n, 2)
        out["x_support"][str(n)] = {
            "fixes_branch1_pointwise": all(x[j] == j for j in range(half, N)),
            "nontrivial": not is_identity(x),
            "root_sig": list(sigx),
            "style_order": perm_order(x),
        }
        # y^{2^k} is nontrivial at level k+1 (k=0..4)
        if n <= 5:
            k = n - 1
            yp = y
            for _ in range(k):
                yp = compose(yp, yp)
            out["y_power_nontriv"][str(n)] = {
                "k": k,
                "exponent": 2 ** k,
                "nontrivial": not is_identity(yp),
                "order": perm_order(yp),
            }
        out["identities"][str(n)] = entry
    return out


def candidate_section():
    D3 = json.load(open(os.path.join(ROOT, "results", "atlas",
                                    "automata3_sweep.json")))
    D4 = json.load(open(os.path.join(ROOT, "results", "atlas",
                                    "automata4b_enriched.json")))
    reps3 = D3["representatives"]
    reps4 = D4["representatives"]
    aut6 = automaton_a3(reps3["a3_6ca04abc9f"])
    aut8 = automaton_a3(reps3["a3_8217003050"])
    aut4 = automaton_from_rep(reps4["a4b_60262579db"], 2)

    res = {}

    # finite-level orders for all three; derived layer orders at level 3
    for tag, aut in [("a3_6ca04abc9f", aut6),
                     ("a3_8217003050", aut8),
                     ("a4b_60262579db", aut4)]:
        ns = len(aut.recs)
        lev = {}
        for n in (2, 3, 4):
            N = 2 ** n
            gs = [aut.level_perm(s, n) for s in range(ns)]
            H = closure_orders(gs, N, cap=30000)
            d = {"order": len(H)}
            if n == 3:
                d["derived_layer_orders"] = derived_series_orders(H, N)
            lev[str(n)] = d
        res[tag] = {"finite_levels": lev}

    res["a3_6ca04abc9f"].update({
        "recursions": "A=(C,A), B=(B,A), C=(A,A)sigma",
        "basilica_pair": "p=AB=(q,1), q=CB=(p,1)sigma",
        "rigid_checks": basilica_pair_checks(aut6, "a3_6ca04abc9f"),
        "verdict": "p=AB is an infinite-order element of rist(0); "
                   "infinite rigid stabilizer; contains Basilica "
                   "H=<p,q>; not a finite-rigid D-A' counterexample.",
        "labels": "PROVED (infinite order via p^{2^{k+1}}=((p^{2^k},"
                  "p^{2^k}),1)), COMPUTATIONAL finite-level checks",
    })
    res["a4b_60262579db"].update({
        "decoded_states": (
            "A=(C,A), B=(B,A), C=(A,A)sigma, X3=(A,A) (root id)"),
        "finite_level3_note": "level3 subgroup equals a3_6ca (order 128); "
                              "level4 order 16384 (doubles at level4)",
        "basilica_pair": "same A,B,C states; p=AB=(q,1), q=CB=(p,1)sigma",
        "rigid_checks": basilica_pair_checks(aut4, "a4b_60262579db"),
        "verdict": "contains the a3_6ca subgroup and its infinite-order "
                   "p=AB in rist(0); infinite rigid stabilizer; not a "
                   "finite-rigid D-A' counterexample.",
        "labels": "PROVED (inherited rigid element), COMPUTATIONAL",
    })
    res["a3_8217003050"].update({
        "recursions": "A=(C,B)sigma, B=(B,A)sigma, C=(B,A)",
        "structural_relations": (
            "T=BC^-1 pure root swap; u=AB^-1, w=BA^-1 with u=(w,T), "
            "w=(u,T), u^2=w^2=T^2=1; y=CA^-1=T w=(u,T)sigma; "
            "a=T u=(w,T)sigma; y^2=(a,a^-1), a^2=(y,y^-1); "
            "x=(C,B)(A,B)^-1=(y,1) in rist(0)."),
        "checks": a3_821_checks(aut8),
        "verdict": "y has infinite order (y^{2^k} nontrivial at level "
                   "k+1 by the mutual recurrence with a); x=(y,1) is an "
                   "infinite-order element of rist(0). Infinite rigid "
                   "stabilizer; not a finite-rigid D-A' counterexample.",
        "labels": "PROVED (all-level recurrence), COMPUTATIONAL levels 2-6",
    })
    return res


# ----------------------------------------------------------------------
# 2. GS3 exact rigid element (D-C)
# ----------------------------------------------------------------------

# GS3 states in routeD8 convention: state0=a, state1=a^-1, state2=t,
# state3=t^-1.  Root perms and sections as used in build_gs3:
GS3_ROOT = {0: (1, 2, 0), 1: (2, 0, 1), 2: (0, 1, 2), 3: (0, 1, 2)}
GS3_SEC = {0: None, 1: None, 2: (0, 1, 2), 3: (1, 0, 3)}
GS3_INV = {0: 1, 1: 0, 2: 3, 3: 2}
GS3_CH = {"a": 0, "A": 1, "t": 2, "T": 3}
GS3_NAME = "aAtT"


def gs3_rootword(w):
    out = []
    for a in range(3):
        b = a
        for l in reversed(w):
            b = GS3_ROOT[l][b]
        out.append(b)
    return tuple(out)


def gs3_reduce(w):
    st = []
    for l in w:
        if st and st[-1] == GS3_INV[l]:
            st.pop()
        else:
            st.append(l)
    return tuple(st)


def gs3_secword(w, a):
    if not w:
        return ()
    if len(w) == 1:
        sec = GS3_SEC[w[0]]
        return () if sec is None else (sec[a],)
    g = w[0]
    rest = w[1:]
    ha = gs3_rootword(rest)[a]
    s1 = () if GS3_SEC[g] is None else (GS3_SEC[g][ha],)
    return gs3_reduce(s1 + gs3_secword(rest, a))


def gs3_show(w):
    return "".join(GS3_NAME[l] for l in w) or "1"


def eval_word_gs3(aut, n, w):
    gens = [aut.level_perm(s, n) for s in range(4)]
    mp = {"a": (0, 1), "A": (0, -1), "t": (2, 1), "T": (2, -1)}
    p = tuple(range(3 ** n))
    for ch in reversed(w):
        s, sg = mp[ch]
        g = gens[s] if sg > 0 else inv_perm(gens[s])
        p = compose(g, p)
    return p


def gs3_rigid_section():
    aut = R8.build_gs3()
    h = "tATATATAtAtA"   # root id; formal sections (aaTAAt,1,1)
    g0 = "aaTAAt"        # section of h at branch 0
    hword = tuple(GS3_CH[ch] for ch in h)
    sw = [gs3_secword(hword, a) for a in range(3)]
    formal = {
        "h_word": h,
        "h_root_perm": list(gs3_rootword(hword)),
        "section_words": [gs3_show(x) for x in sw],
        "sections_1_2_trivial": (len(sw[1]) == 0 and len(sw[2]) == 0),
        "section0_word": gs3_show(sw[0]),
    }
    finite = {}
    for n in range(3, 9):
        N = 3 ** n
        M = 3 ** (n - 1)
        p = eval_word_gs3(aut, n, h)
        sig, secs = root_sections(p, n, 3)
        non = [a for a in range(3) if secs[a] != tuple(range(M))]
        finite[str(n)] = {
            "root_sig": list(sig),
            "nontrivial_sections": non,
            "fixes_other_branches_pointwise": non == [0],
            "nontrivial": not is_identity(p),
            "order": perm_order(p),
        }
    g0_orders = {}
    for n in range(3, 9):
        p = eval_word_gs3(aut, n, g0)
        g0_orders[str(n)] = perm_order(p)
    return {
        "formal_sections": formal,
        "h_finite_levels": finite,
        "g0_order_by_level": g0_orders,
        "claim": "h=(g0,1,1) is an exact rigid element in rist_G(0) "
                 "(formal verification); finite-level order is 3 at "
                 "levels 3-4 and 9 at levels 5-8.",
        "labels": "PROVED (formal sections), COMPUTATIONAL finite levels",
    }


# ----------------------------------------------------------------------
# 3. a2t_a15 finite-level rigid stabilizers (GAP)
# ----------------------------------------------------------------------

GAP_RIGID_SCRIPT = r'''
rec_sig := [ [3,1,2], [1,3,2] ]; rec_sec := [ [1,1,2], [2,2,1] ];
level_perm := function(s, lev)
  local M, sig, secs, res, i, j, sp, w;
  if lev = 0 then return [1]; fi;
  M := 3^(lev-1); sig := rec_sig[s]; secs := rec_sec[s]; res := [];
  for i in [1..3] do j := sig[i]; sp := level_perm(secs[i], lev-1);
    for w in [1..M] do res[i*M - M + w] := (j-1)*M + sp[w]; od; od;
  return res;
end;
for n in [4,5,6,7] do
  gens := [PermList(level_perm(1,n)), PermList(level_perm(2,n))];
  g := Group(gens); M := 3^(n-1);
  st := Stabilizer(g, [M+1..3*M], OnTuples);
  gen := GeneratorsOfGroup(st)[1];
  nontriv_proj := false;
  for i in [1..3*M] do
    r1 := QuoInt(i-1,3)+1;
    r2 := QuoInt((i^gen)-1,3)+1;
    if r1 <> r2 then nontriv_proj := true; fi;
  od;
  Print("D14|PROJ2|", n, "|", Size(st), "|gen_order=", Order(gen),
        "|nontriv_proj_below=", nontriv_proj, "\n");
od;
QUIT;
'''


def a2t_a15_gap_rigid():
    try:
        proc = subprocess.run(["gap", "-q"], input=GAP_RIGID_SCRIPT,
                              capture_output=True, text=True, timeout=90)
    except FileNotFoundError:
        return {"gap_available": False, "error": "gap not found"}
    except subprocess.TimeoutExpired:
        return {"gap_available": False, "error": "gap timeout"}
    pat = re.compile(
        r"D14\|PROJ2\|(\d+)\|(\d+)\|gen_order=(\d+)"
        r"\|nontriv_proj_below=(true|false)")
    rows = []
    for line in proc.stdout.splitlines():
        m = pat.search(line)
        if m:
            rows.append({
                "level": int(m.group(1)),
                "rist_branch0_order": int(m.group(2)),
                "generator_order": int(m.group(3)),
                "nontrivial_projection_to_level_n_minus_1":
                    m.group(4) == "true",
            })
    return {
        "gap_available": True,
        "rows": rows,
        "returncode": proc.returncode,
        "note": "Each level-4..7 branch-0 rigid stabilizer has order 2 "
                "and its nontrivial element projects trivially to level "
                "n-1; the finite-level rigid stabilizers are transient "
                "kernels, not compatible non-Archimedean elements.",
        "labels": "COMPUTATIONAL (GAP levels 4-7)",
    }


def main():
    out = {
        "source": "routeD14_audit",
        "candidates_D_A_prime": candidate_section(),
        "GS3_D_C_rigid_section": gs3_rigid_section(),
        "a2t_a15_D_intrans_gap": a2t_a15_gap_rigid(),
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
