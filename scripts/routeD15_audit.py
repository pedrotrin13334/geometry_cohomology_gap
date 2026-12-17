#!/usr/bin/env python3
"""Route D15 audit (light, single-threaded).

Computes:
  1. a new candidate a3_094aa47880: finite-level orders/rigid sizes,
     formal sections of an exact rigid-supported word, finite-level
     order history, derived layers at levels 3-4;
  2. GS3 rigid-element power-decoration collision test at level 6;
  3. a2t_a15 A24-transducer consequence checks (fixing one branch
     pointwise forces trivial action two levels below), kernel block
     decomposition at levels 4-5, and GAP rigid-stabilizer/projection
     data through level 8.

Writes output/routeD15_audit.json only.
"""

from __future__ import annotations

import ast
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD15_audit.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeD8_audit as R8  # noqa: E402
import routeD14_audit as D14  # noqa: E402


def compose(p, q):
    return R8.compose(p, q)


def inv_perm(p):
    return D14.inv_perm(p)


def closure(gens, N, cap=40000):
    return D14.closure_orders(gens, N, cap=cap)


def perm_order(p, cap=100000):
    return D14.perm_order(p, cap=cap)


def root_sections(p, n, d):
    return D14.root_sections(p, n, d)


# ----------------------------------------------------------------------
# 1. a3_094aa47880
# ----------------------------------------------------------------------

# states 0=A, 1=B, 2=C; signed letters (state,sign)
A3094_ROOT = {(0, 1): 0, (0, -1): 0, (1, 1): 1, (1, -1): 1,
              (2, 1): 0, (2, -1): 0}
A3094_SEC = {
    (0, 1): ((2, 1), (0, 1)),
    (0, -1): ((2, -1), (0, -1)),
    (1, 1): ((1, 1), (0, 1)),
    (1, -1): ((0, -1), (1, -1)),
    (2, 1): ((1, 1), (0, 1)),
    (2, -1): ((1, -1), (0, -1)),
}


def a3094_invletter(l):
    return (l[0], -l[1])


def a3094_reduce(w):
    st = []
    for l in w:
        if st and st[-1] == a3094_invletter(l):
            st.pop()
        else:
            st.append(l)
    return tuple(st)


def a3094_rootact(w, a):
    b = a
    for l in reversed(w):
        if A3094_ROOT[l] == 1:
            b = 1 - b
    return b


def a3094_secword(w, a):
    if not w:
        return ()
    if len(w) == 1:
        return (A3094_SEC[w[0]][a],)
    g = w[0]
    rest = w[1:]
    ha = a3094_rootact(rest, a)
    return a3094_reduce(a3094_secword((g,), ha) + a3094_secword(rest, a))


def a3094_show(w):
    return "".join("ABC"[s] + ("-" if sg < 0 else "")
                   for s, sg in w) or "1"


def a3094_finite():
    D = json.load(open(os.path.join(ROOT, "results", "atlas",
                                    "automata3_sweep.json")))
    rep = D["representatives"]["a3_094aa47880"]
    aut = D14.automaton_a3(rep)
    out = {
        "representative": rep,
        "recursions": "A=(C,A), B=(B,A)sigma, C=(B,A); T=BC^-1 is pure "
                      "root swap; G level quotients are 2-groups",
    }

    # derived layers at levels 3,4 (exact closures)
    lev = {}
    for n in (3, 4):
        N = 2 ** n
        gs = [aut.level_perm(s, n) for s in range(3)]
        H = closure(gs, N, cap=40000)
        d = {"order": len(H)}
        if n <= 4:
            d["derived_layer_orders"] = D14.derived_series_orders(H, N)
        lev[str(n)] = d
    out["finite_levels_python"] = lev

    # exact rigid-supported word w = a c b^2 c a^-1 b^-2 c^-2
    # signed letters: A,C,B,B,C,A^-1,B^-1,B^-1,C^-1,C^-1
    w = ((0, 1), (2, 1), (1, 1), (1, 1), (2, 1),
         (0, -1), (1, -1), (1, -1), (2, -1), (2, -1))
    sw = [a3094_secword(w, a) for a in range(2)]
    g = sw[0]
    out["rigid_word_w"] = {
        "word": "a c b^2 c a^-1 b^-2 c^-2",
        "formal_root_perm": a3094_rootact(w, 0),
        "formal_sections": [a3094_show(x) for x in sw],
        "section1_is_trivial": len(sw[1]) == 0,
        "section0_word": a3094_show(g),
        "section0_root_perm": [a3094_rootact(g, 0),
                               a3094_rootact(g, 1)],
        "finite_support_and_order": {},
    }

    # finite-level support/order history through level 14
    tokens = [("a", 1), ("c", 1), ("b", 2), ("c", 1),
              ("a", -1), ("b", -2), ("c", -2)]
    for n in range(5, 15):
        gs = [aut.level_perm(s, n) for s in range(3)]
        mp = {"a": gs[0], "b": gs[1], "c": gs[2]}
        p = tuple(range(2 ** n))
        for ch, e in tokens:
            gg = mp[ch] if e > 0 else inv_perm(mp[ch])
            for _ in range(abs(e)):
                p = compose(gg, p)
        M = 2 ** (n - 1)
        out["rigid_word_w"]["finite_support_and_order"][str(n)] = {
            "fixes_branch1_pointwise": all(p[j] == j
                                           for j in range(M, 2 ** n)),
            "nontrivial": p != tuple(range(2 ** n)),
            "order": perm_order(p),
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
for n in [4,5,6] do
  gens := [PermList(level_perm(1,n)), PermList(level_perm(2,n)),
           PermList(level_perm(3,n))];
  g := Group(gens); M := 2^(n-1);
  st := Stabilizer(g, [M+1..2*M], OnTuples);
  Print("D15|A3094|", n, "|", Size(g), "|rist_branch0=", Size(st), "\n");
od;
QUIT;
'''


def gap_a3094():
    try:
        proc = subprocess.run(["gap", "-q"], input=GAP_A3094_SCRIPT,
                              capture_output=True, text=True, timeout=90)
    except FileNotFoundError:
        return {"gap_available": False, "error": "gap not found"}
    except subprocess.TimeoutExpired:
        return {"gap_available": False, "error": "gap timeout"}
    pat = re.compile(r"D15\|A3094\|(\d+)\|(\d+)\|rist_branch0=(\d+)")
    rows = []
    for line in proc.stdout.splitlines():
        m = pat.search(line)
        if m:
            rows.append({
                "level": int(m.group(1)),
                "group_order": int(m.group(2)),
                "rist_branch0_order": int(m.group(3)),
            })
    return {"gap_available": True, "rows": rows,
            "returncode": proc.returncode}


# ----------------------------------------------------------------------
# 2. GS3 decoration collision test
# ----------------------------------------------------------------------

def compact_cycle_type(p):
    n = len(p)
    seen = bytearray(n)
    cnt = {}
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = 1
                j = p[j]
                l += 1
            cnt[l] = cnt.get(l, 0) + 1
    return tuple(sorted(cnt.items()))


def gs3_evalword(aut, n, w):
    gens = [aut.level_perm(s, n) for s in range(4)]
    mp = {"a": (0, 1), "A": (0, -1), "t": (2, 1), "T": (2, -1)}
    p = tuple(range(3 ** n))
    for ch in reversed(w):
        s, sg = mp[ch]
        g = gens[s] if sg > 0 else inv_perm(gens[s])
        p = compose(g, p)
    return p


def gs3_decoration_test():
    aut = R8.build_gs3()
    h = "tATATATAtAtA"
    n = 6
    N = 3 ** n
    hperm = gs3_evalword(aut, n, h)
    # order of h at level 6
    p = hperm
    q = tuple(range(N))
    k = 0
    while True:
        q = compose(p, q)
        k += 1
        if q == tuple(range(N)):
            break
    order_h = k
    aperm = gs3_evalword(aut, n, "a")
    # conjugates by powers of a
    powers = []
    pts = []
    for i in range(3):
        ai = tuple(range(N))
        for _ in range(i):
            ai = compose(aperm, ai)
        conj = compose(compose(ai, hperm), inv_perm(ai))
        arr = []
        cur = tuple(range(N))
        for _ in range(order_h):
            arr.append(cur)
            cur = compose(conj, cur)
        powers.append(arr)
        pts.append([compact_cycle_type(x) for x in arr])
    types = set()
    combos = 0
    for e0 in range(order_h):
        for e1 in range(order_h):
            p01 = compose(powers[0][e0], powers[1][e1])
            for e2 in range(order_h):
                p012 = compose(p01, powers[2][e2])
                types.add(compact_cycle_type(p012))
                combos += 1
    # abelianization exponent sums of h in C3xC3 (generated by a,t)
    sa = sum(1 if ch == "a" else -1 if ch == "A" else 0 for ch in h)
    st = sum(1 if ch == "t" else -1 if ch == "T" else 0 for ch in h)
    return {
        "level": n,
        "h_word": h,
        "h_order_at_level6": order_h,
        "h_abelianization_exponents_mod3": [sa % 3, st % 3],
        "distinct_power_cycle_types_per_branch":
            len(set(pts[0])),
        "combinations_of_top_branch_powers": combos,
        "distinct_combination_cycle_types": len(types),
        "labels": "PROVED (h in G'), COMPUTATIONAL (level-6 collision)",
    }


# ----------------------------------------------------------------------
# 3. a2t_a15 checks
# ----------------------------------------------------------------------

def a2t_aut():
    sig0 = D14.parse_cycle_obj("(1,3,2)", 3)
    sig1 = D14.parse_cycle_obj("(2,3)", 3)
    return R8.Automaton(3, [(sig0, (0, 0, 1)), (sig1, (1, 1, 0))])


def a2t_T_letter(word, a):
    sig0 = (2, 0, 1)
    sig1 = (0, 2, 1)
    sec0 = (0, 0, 1)
    sec1 = (1, 1, 0)
    out = []
    q = a
    for s in reversed(word):
        v = sec0[q] if s == 0 else sec1[q]
        out.append(v)
        q = sig0[q] if s == 0 else sig1[q]
    out.reverse()
    return tuple(out)


def a2t_finite_checks():
    aut = a2t_aut()
    # A24 Lemma1 verification for all positive words length <= 5
    failures = 0
    tested = 0
    import itertools
    for L in range(0, 6):
        for w in itertools.product([0, 1], repeat=L):
            tested += 1
            for a in range(3):
                if a2t_T_letter(a2t_T_letter(w, a), a) != w:
                    failures += 1
    res = {
        "transducer_T_a_squared_id": {
            "words_tested_length_le_5": tested,
            "failures": failures,
        },
        "finite_level_branch_fixity": {},
        "kernel_block_decomposition": {},
    }
    for n in (4, 5):
        N = 3 ** n
        gs = [aut.level_perm(s, n) for s in range(2)]
        G = closure(gs, N, cap=20000)
        M = 3 ** (n - 1)
        branch_fix = {}
        for a in range(3):
            fixset = list(range(a * M, (a + 1) * M))
            cnt = 0
            viol_n2 = 0
            for p in G:
                if all(p[j] == j for j in fixset):
                    cnt += 1
                    if any(p[i] // 9 != i // 9 for i in range(N)):
                        viol_n2 += 1
            branch_fix[str(a)] = {
                "fixpointwise_order": cnt,
                "violations_trivial_on_level_n_minus_2": viol_n2,
            }
        res["finite_level_branch_fixity"][str(n)] = branch_fix
        # kernel K_n=ker(G_n->G_{n-1})
        K = [p for p in G if all(p[i] // 3 == i // 3 for i in range(N))]
        blocks = {}
        for a in range(3):
            bl = []
            for p in K:
                if p == tuple(range(N)):
                    continue
                supp = []
                for v in range(N // 3):
                    arr = [p[3 * v + j] - 3 * v for j in range(3)]
                    if arr != [0, 1, 2]:
                        supp.append(v)
                if supp and all(v // (3 ** (n - 2)) == a for v in supp):
                    bl.append(len(supp))
            blocks[str(a)] = sorted(bl)
        res["kernel_block_decomposition"][str(n)] = {
            "kernel_order": len(K),
            "nonzero_support_sizes_by_branch": blocks,
        }
    return res


GAP_A2T_SCRIPT = r'''
rec_sig := [ [3,1,2], [1,3,2] ]; rec_sec := [ [1,1,2], [2,2,1] ];
level_perm := function(s, lev)
  local M, sig, secs, res, i, j, sp, w;
  if lev = 0 then return [1]; fi;
  M := 3^(lev-1); sig := rec_sig[s]; secs := rec_sec[s]; res := [];
  for i in [1..3] do j := sig[i]; sp := level_perm(secs[i], lev-1);
    for w in [1..M] do res[i*M - M + w] := (j-1)*M + sp[w]; od; od;
  return res;
end;
for n in [4,5,6,7,8] do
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
  Print("D15|A2T|", n, "|", Size(g), "|", Size(st),
        "|gen_order=", Order(gen), "|nontriv_proj_below=",
        nontriv_proj, "\n");
od;
QUIT;
'''


def gap_a2t():
    try:
        proc = subprocess.run(["gap", "-q"], input=GAP_A2T_SCRIPT,
                              capture_output=True, text=True, timeout=120)
    except FileNotFoundError:
        return {"gap_available": False, "error": "gap not found"}
    except subprocess.TimeoutExpired:
        return {"gap_available": False, "error": "gap timeout"}
    pat = re.compile(
        r"D15\|A2T\|(\d+)\|(\d+)\|(\d+)\|gen_order=(\d+)"
        r"\|nontriv_proj_below=(true|false)")
    rows = []
    for line in proc.stdout.splitlines():
        m = pat.search(line)
        if m:
            rows.append({
                "level": int(m.group(1)),
                "group_order": int(m.group(2)),
                "rist_branch0_order": int(m.group(3)),
                "generator_order": int(m.group(4)),
                "nontrivial_projection_below": m.group(5) == "true",
            })
    return {"gap_available": True, "rows": rows,
            "returncode": proc.returncode}


def main():
    out = {
        "source": "routeD15_audit",
        "a3_094aa47880_candidate": a3094_finite(),
        "a3_094aa47880_gap": gap_a3094(),
        "GS3_D_C_decoration_collision": gs3_decoration_test(),
        "a2t_a15_finite_checks": a2t_finite_checks(),
        "a2t_a15_gap": gap_a2t(),
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
