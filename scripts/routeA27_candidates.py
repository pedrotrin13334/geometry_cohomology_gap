#!/usr/bin/env python3
"""Route A27: binary slow-order candidates a3_b6433869c4 and a3_cc0577ec6c.

Light exact data:
  - element orders and orbits through level 8 (plain permutation tuples);
  - cycle counts of AB/AC (full-cycle evidence);
  - orders/sections of commutator words (G' and G'' elements);
  - finite-level section-image branching checks at levels 4-6 (small GAP
    permutation groups of degree <= 64);
  - inherited level-7 derived data from Route A26 plus D'-NF delta table.
Writes output/routeA27_candidates.json.
"""
import json
import math
import os
import subprocess
import tempfile
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA27_candidates.json")

RECS = {
    "a3_b6433869c4": [
        ((0, 1), (1, 0)),  # A = (B,A)
        ((1, 0), (2, 1)),  # B = (C,B) sigma
        ((1, 0), (0, 0)),  # C = (A,A) sigma
    ],
    "a3_cc0577ec6c": [
        ((0, 1), (2, 1)),  # A = (C,B)
        ((1, 0), (1, 0)),  # B = (B,A) sigma
        ((0, 1), (1, 0)),  # C = (B,A)
    ],
}
NAMES = ["A", "B", "C"]


def run_gap(script, timeout=180):
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as fh:
        fh.write(script)
        path = fh.name
    try:
        proc = subprocess.run(["gap", "-q", "-b", path], cwd=ROOT,
                              capture_output=True, text=True, timeout=timeout)
        if proc.returncode != 0:
            raise RuntimeError("GAP failed: " + proc.stderr[-1000:])
        return proc.stdout
    finally:
        os.unlink(path)


def extract_json_block(stdout, start="BEGINJSON", end="ENDJSON"):
    i = stdout.find(start)
    j = stdout.find(end)
    if i < 0 or j < 0:
        raise RuntimeError("JSON markers missing")
    return json.loads(stdout[i + len(start):j].strip())


# --------------------------------------------------- Python level perms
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


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def letter_perm(recs, l, lev, cache):
    if l > 0:
        return level_perm(recs, l - 1, lev, cache)
    base = level_perm(recs, -l - 1, lev, cache)
    q = [0] * len(base)
    for i, v in enumerate(base):
        q[v] = i
    return tuple(q)


def word_perm(w, lev, recs, cache):
    if lev == 0:
        return (0,)
    perm = None
    for l in reversed(w):
        q = letter_perm(recs, l, lev, cache)
        perm = q if perm is None else compose(q, perm)
    return perm if perm is not None else tuple(range(1 << lev))


def perm_order(p):
    seen = [False] * len(p)
    order = 1
    for i in range(len(p)):
        if not seen[i]:
            j = i
            c = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                c += 1
            order = math.lcm(order, c)
    return order


def num_cycles(p):
    seen = [False] * len(p)
    c = 0
    for i in range(len(p)):
        if not seen[i]:
            c += 1
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
    return c


# word helpers (word = tuple of signed state letters 1=A,2=B,3=C)
def red(w):
    st = []
    for l in w:
        if st and st[-1] == -l:
            st.pop()
        else:
            st.append(l)
    return tuple(st)


def inv_word(w):
    return tuple(-l for l in reversed(w))


def mul(*ws):
    r = []
    for w in ws:
        r.extend(w)
    return red(r)


def comm(u, v):
    return mul(inv_word(u), inv_word(v), u, v)


def decomp_word(word, recs):
    """Symbolic decomposition (root perm, two section words)."""
    recs_all = list(recs) + [((0, 1), (3, 3))]

    def inv_perm2(sig):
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
        invsig = inv_perm2(sig)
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


def wstr(w):
    return "".join(NAMES[l - 1] if l > 0 else NAMES[-l - 1].lower()
                   for l in w) or "1"


# ------------------------------------------------ GAP branching section data
GAP_FUNCS = r'''
secpair := function(p, M)
  local im, q0, q1, i;
  im := ListPerm(p, 2*M);
  q0 := []; q1 := [];
  for i in [1..M] do
    Add(q0, im[i]);
    Add(q1, im[M+i]-M);
  od;
  return [q0, q1];
end;;
pairperm := function(q0, q1, M)
  local im, i;
  im := [];
  for i in [1..M] do Add(im, q0[i]); od;
  for i in [1..M] do Add(im, M + q1[i]); od;
  return PermList(im);
end;;
liftdir := function(K, M)
  local kg, gens2, g, idlist, gim;
  kg := GeneratorsOfGroup(K);
  idlist := List([1..M], i->i);
  gens2 := [];
  for g in kg do
    gim := ListPerm(g, M);
    Add(gens2, pairperm(gim, idlist, M));
    Add(gens2, pairperm(idlist, gim, M));
  od;
  if Length(gens2)=0 then return Group(()); fi;
  return Group(gens2);
end;;
secgroup := function(K, M)
  local kg, hgens, g, sp;
  kg := GeneratorsOfGroup(K);
  hgens := [];
  for g in kg do
    sp := secpair(g, M);
    Add(hgens, pairperm(sp[1], sp[2], M));
  od;
  if Length(hgens)=0 then return Group(()); fi;
  return Group(hgens);
end;;
'''


def gap_branch_data(recs):
    """Levels 4,5,6: derived logs and G'' section-image branching containment."""
    cache = {}
    lines = ["LoadPackage(\"fr\");;", "SizeScreen([100000,24]);;", GAP_FUNCS]
    for lev in [3, 4, 5, 6]:
        for i, name in enumerate(NAMES):
            p = level_perm(recs, i, lev, cache)
            lines.append(f"{name}{lev} := PermList({[x + 1 for x in p]});;")
    for n in [4, 5, 6]:
        M = 1 << (n - 1)
        lines.append(f"G{n} := Group(A{n},B{n},C{n});;")
        lines.append(f"P{n} := Group(A{n-1},B{n-1},C{n-1});;")
        lines.append(f"G{n}1 := DerivedSubgroup(G{n});; "
                     f"G{n}2 := DerivedSubgroup(G{n}1);; "
                     f"G{n}3 := DerivedSubgroup(G{n}2);;")
        lines.append(f"P{n}2 := DerivedSubgroup(DerivedSubgroup(P{n}));;")
        lines.append(
            f"S{n} := secgroup(G{n}2, {M});;"
            f"D{n} := liftdir(P{n}2, {M});;"
            f"b0 := [1..{M}];; b1 := [{M+1}..{2**n}];;"
            f"St{n} := Stabilizer(G{n}, [b0,b1], OnTuplesSets);;"
            f"SS{n} := secgroup(St{n}, {M});;")
        lines.append(
            f'Print("ROW {n} ", LogInt(Size(G{n}),2), " ", '
            f'LogInt(Size(G{n}1),2), " ", LogInt(Size(G{n}2),2), " ", '
            f'LogInt(Size(G{n}3),2), " ", LogInt(Size(S{n}),2), " ", '
            f'IsSubgroup(S{n},D{n}), " ", LogInt(Size(St{n}),2), " ", '
            f'IsSubgroup(SS{n},D{n}), " ", LogInt(Size(D{n}),2), "\\n");')
    lines.append("QUIT;")
    out = run_gap("\n".join(lines), timeout=180)
    rows = {}
    for line in out.splitlines():
        if line.startswith("ROW "):
            parts = line.split()
            n = int(parts[1])
            derived = [int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5])]
            rows[str(n)] = {
                "derived_log2_G_Gp_Gpp_Gppp": derived,
                "Gpp_section_image_log2": int(parts[6]),
                "Gpp_section_image_contains_Gpp_prev_x_Gpp_prev": parts[7] == "true",
                "St1_log2": int(parts[8]),
                "St1_section_image_contains_Gpp_prev_x_Gpp_prev": parts[9] == "true",
                "Gpp_prev_x_Gpp_prev_log2": int(parts[10]),
            }
    return rows


def main():
    res = {"generated_by": "scripts/routeA27_candidates.py",
           "automata": {
               "a3_b6433869c4": {
                   "A": "(B,A)", "B": "(C,B)sigma", "C": "(A,A)sigma"},
               "a3_cc0577ec6c": {
                   "A": "(C,B)", "B": "(B,A)sigma", "C": "(B,A)"},
           },
           "candidates": {}}

    # inherited A26 level-7 derived data (read if available)
    a26 = {}
    p26 = os.path.join(ROOT, "output", "routeA26_results.json")
    if os.path.exists(p26):
        with open(p26) as fh:
            a26 = json.load(fh).get("binary_candidates", {})

    for name, recs in RECS.items():
        cache = {}
        orders = {}
        for lev in range(1, 9):
            A = word_perm((1,), lev, recs, cache)
            B = word_perm((2,), lev, recs, cache)
            C = word_perm((3,), lev, recs, cache)
            AB = compose(A, B)
            AC = compose(A, C)
            BC = compose(B, C)
            orders[str(lev)] = {
                "A": perm_order(A), "B": perm_order(B), "C": perm_order(C),
                "AB": perm_order(AB), "AC": perm_order(AC),
                "BC": perm_order(BC),
                "AB_cycles": num_cycles(AB), "AC_cycles": num_cycles(AC),
            }
        # orbits level 3,4,5
        orbit_sizes = {}
        for lev in [3, 4, 5]:
            gens = [word_perm((i,), lev, recs, cache) for i in [1, 2, 3]]
            seen = {0}
            q = deque([0])
            while q:
                x = q.popleft()
                for g in gens:
                    y = g[x]
                    if y not in seen:
                        seen.add(y)
                        q.append(y)
            orbit_sizes[str(lev)] = len(seen)

        # commutator word orders and G'' element
        A, B, C = (1,), (2,), (3,)
        uAB = comm(A, B)
        uAC = comm(A, C)
        uBC = comm(B, C)
        wpp = comm(uAB, uAC)  # in G''
        comm_orders = {}
        for label, w in [("uAB=[A,B]", uAB), ("uAC=[A,C]", uAC),
                         ("uBC=[B,C]", uBC),
                         ("wpp=[[A,B],[A,C]]", wpp)]:
            comm_orders[label] = [perm_order(word_perm(w, lev, recs, cache))
                                  for lev in range(3, 9)]
        root, secs = decomp_word(wpp, recs)
        wpp_sections = [wstr(s) for s in secs]

        branch = gap_branch_data(recs)
        cand = {
            "orders_by_level_1_8": orders,
            "orbit_sizes_level_3_5": orbit_sizes,
            "commutator_orders_levels_3_8": comm_orders,
            "wpp_sections": wpp_sections,
            "branching_section_data_levels_4_6": branch,
            "classification": "OPEN (solvable / virtually free / non-VF unknown)",
        }
        if name in a26:
            cand["A26_recorded"] = {
                "derived_log2_n7": a26[name]["derived_log2_n7"],
                "ell_n1_7": a26[name]["ell_n1_7"],
                "levels_1_7_orders_log2":
                    a26[name]["levels_1_7_orders_log2"],
                "abelianization": ("C2^3" if "b643" in name
                                   else "C2 x C2 x C4"),
            }
        res["candidates"][name] = cand

    res["Dprime_NF_conditional"] = {
        "ell_pattern_through_n7": "ell_n = 1 + floor(n/2)",
        "observed_delta_k_for_k_le_3": {"1": 2, "2": 4, "3": 6},
        "if_pattern_persists": (
            "delta(k)=min{n: ell_n>k}=2k exactly, hence delta(k)=O(k), "
            "so both groups are D'-NF-compatible with a linear bound. "
            "They are not D'-NF failure candidates. Classification "
            "(solvability, virtual freeness) remains open; D'-NF-general "
            "exclusion applies only if one is non-solvable and not "
            "virtually free, which is unproved."),
        "status": "CONDITIONAL on all-n ell pattern; finite evidence n<=7",
    }
    res["level8_new_finite_data"] = (
        "Orders of generators/AB/AC/BC through level8 are exact "
        "permutation computations; see candidates.*.orders_by_level_1_8. "
        "Derived length/solvability at level8 not computed.")

    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
