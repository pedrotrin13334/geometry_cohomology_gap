#!/usr/bin/env python3
"""Route A29: binary candidate classification advances (a3_b6433869c4,
a3_cc0577ec6c).

PROVED all-n symbolic results:
  a3_cc0577ec6c:
    S = B C^{-1} is the pure root swap (sections 1,1), S^2=1.
    h = C A^{-1}, p = A B^{-1} satisfy
        h = (S, p)   (root trivial),
        p = root-swap with s1*s0 = h.
    Hence, writing E_n(x)=log2 ord_n(x),
        E_n(h) = max(E_{n-1}(S), E_{n-1}(p)) = E_{n-1}(p)  (n>=2),
        E_n(p) = 1 + E_{n-1}(h),
    with E_1(h)=0,E_2(h)=1, so
        ord_n(h) = 2^{floor(n/2)}, ord_n(p) = 2^{ceil(n/2)}  for all n>=1.
    Thus h and p have infinite order.  The element
        w = A S C^{-1} S = A B C^{-2} B C^{-1}
    has root trivial and sections (h,1), so w has infinite order and
    ord_n(w)=2^{floor((n-1)/2)}.  S w S has sections (1,h); <w,SwS> is
    isomorphic to Z^2, so a3_cc is NOT virtually free.
  a3_b6433869c4:
    A28's parity full-cycle theorem applies to every word whose mod-2
    exponent vector lies in {(1,1,0),(1,0,1)} (not only AB,AC).  In
    particular p=BA^{-1} (parity (1,1,0)) and q=CA^{-1} (parity (1,0,1))
    are full 2^n-cycles for all n.  The supported element
        w = A B^{-1} A C^{-1}
    has root trivial and sections (BC^{-1},1).  Since
        BC^{-1} = (BA^{-1}, CA^{-1})
    (root trivial), ord_n(BC^{-1}) = 2^{n-1} for n>=1 (n=1 order 1),
    and ord_n(w)=2^{max(n-2,0)}.  Thus w has infinite order; conjugating
    w by the root-swap generator B gives a second infinite-order element
    supported on the other subtree.  They generate Z^2, so a3_b is NOT
    virtually free.

Also proved symbolically: for both groups the projection of St(1) onto
branch 0 contains A,B,C (self-replicating), hence G acts level-transitively
on every level.

Exact GAP level 8 and 9 derival logs extend the finite ell_n table
(COMPUTATIONAL): ell_n = 1+floor(n/2) through n=9 for both groups.

Writes output/routeA29_candidates.json.  All computations single-threaded,
nice, short timeouts.
"""
import json
import math
import os
import subprocess
import tempfile
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA29_candidates.json")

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
A, B, C = (1,), (2,), (3,)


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


def parity(w):
    v = [0, 0, 0]
    for l in w:
        v[abs(l) - 1] ^= 1
    return tuple(v)


def decomp_word(word, recs):
    """Exact symbolic root permutation and section words for a binary word."""
    recs_all = list(recs) + [((0, 1), (3, 3))]

    def invperm2(sig):
        r = [0, 0]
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


def sections_str(name, w):
    root, ss = decomp_word(w, RECS[name])
    return {
        "word": wstr(w),
        "root_swap": root == (1, 0),
        "sections": [wstr(ss[0]), wstr(ss[1])],
    }


# ------------------------------------------------ exact finite perms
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


def perm_num_cycles(p):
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


# ------------------------------------------------ GAP derived logs
def run_gap(script, timeout=90):
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as fh:
        fh.write(script)
        path = fh.name
    try:
        proc = subprocess.run(["nice", "-n", "10", "gap", "-q", "-b", path],
                              cwd=ROOT, capture_output=True, text=True,
                              timeout=timeout)
        if proc.returncode != 0:
            raise RuntimeError("GAP failed: " + proc.stderr[-1000:])
        return proc.stdout
    finally:
        os.unlink(path)


def gap_derived_logs(name, levels, timeout=60):
    recs = RECS[name]
    cache = {}
    lines = ["SizeScreen([100000,24]);;"]
    for lev in levels:
        for i, nm in enumerate("ABC"):
            p = level_perm(recs, i, lev, cache)
            lines.append(f"{nm}{lev} := PermList({[x + 1 for x in p]});;")
        lines.append(f"G := Group(A{lev},B{lev},C{lev});;")
        lines.append(f'Print("LEV {lev} ", LogInt(Size(G),2));')
        lines.append("for k in [1..8] do G := DerivedSubgroup(G); "
                     'Print(" ", LogInt(Size(G),2)); od;')
        lines.append('Print("\\n");')
    lines.append("QUIT;")
    out = run_gap("\n".join(lines), timeout=timeout)
    res = {}
    for line in out.splitlines():
        if line.startswith("LEV "):
            parts = line.split()
            lev = int(parts[1])
            logs = [int(x) for x in parts[2:]]
            # trim trailing zero logs after first zero? keep through first 0
            ell = 0
            for i, x in enumerate(logs):
                if x == 0:
                    ell = i  # G^(ell)=1; derived length ell (if G0..G^{ell-1} nontriv)
                    break
            else:
                ell = len(logs)
            # corrected: indices: logs[0]=log|G|, logs[i]=log|G^(i)|
            # if logs[i]==0 then G^(i)=1, derived length = i (for nonabelian? abelian G: logs [b,0] -> i=1 -> ell=1 correct)
            res[str(lev)] = {"order_and_derived_logs": logs,
                             "derived_length_ell": ell}
    return res


def main():
    res = {
        "generated_by": "scripts/routeA29_candidates.py",
        "automata": {
            "a3_b6433869c4": "A=(B,A), B=(C,B)sigma, C=(A,A)sigma",
            "a3_cc0577ec6c": "A=(C,B), B=(B,A)sigma, C=(B,A)",
        },
        "symbolic_identities": {},
        "all_n_proofs": {},
        "finite_order_checks": {},
        "gap_level_8_9": {},
        "classification": {},
    }

    # ---------------- a3_cc symbolic proof components
    rec_cc = RECS["a3_cc0577ec6c"]
    S = mul(B, invw(C))
    h = mul(C, invw(A))
    p = mul(A, invw(B))
    w = mul(A, S, invw(C), S)
    w2 = mul(S, w, S)
    assert S == mul(B, invw(C))
    assert S == red(B + invw(C))
    # S pure root swap
    rootS, ssS = decomp_word(S, rec_cc)
    assert rootS == (1, 0) and ssS == ((), ())
    # S^2 trivial symbolically
    rootS2, ssS2 = decomp_word(mul(S, S), rec_cc)
    assert rootS2 == (0, 1) and ssS2 == ((), ())
    # h sections (S,p), p root swap with s1*s0=h
    rooth, ssh = decomp_word(h, rec_cc)
    assert rooth == (0, 1) and ssh == (S, p)
    rootp, ssp = decomp_word(p, rec_cc)
    assert rootp == (1, 0) and mul(ssp[1], ssp[0]) == h
    # w sections (h,1), S w S sections (1,h)
    rootw, ssw = decomp_word(w, rec_cc)
    assert rootw == (0, 1) and ssw == (h, ())
    rootw2, ssw2 = decomp_word(w2, rec_cc)
    assert rootw2 == (0, 1) and ssw2 == ((), h)
    # self-replicating: sec0(A)=C, sec0(C)=B, sec0(B^2)=AB -> A in projection
    secs_cc = {
        "S=Bc": sections_str("a3_cc0577ec6c", S),
        "h=CA^-1": sections_str("a3_cc0577ec6c", h),
        "p=AB^-1": sections_str("a3_cc0577ec6c", p),
        "w=A S C^-1 S": sections_str("a3_cc0577ec6c", w),
        "S w S": sections_str("a3_cc0577ec6c", w2),
    }
    # section0 data for self-replicating certificate
    sec0_data = {}
    for lab, wd in [("A", A), ("C", C), ("B^2", mul(B, B))]:
        root, ss = decomp_word(wd, rec_cc)
        assert root == (0, 1)
        sec0_data[lab] = wstr(ss[0])
    assert sec0_data["A"] == "C"
    assert sec0_data["C"] == "B"
    assert sec0_data["B^2"] == "AB"
    # B^2 C^{-1} in St1 with section0 A
    root_b2c, ss_b2c = decomp_word(mul(B, B, invw(C)), rec_cc)
    assert root_b2c == (0, 1) and wstr(ss_b2c[0]) == "A"

    # ---------------- a3_b symbolic proof components
    rec_b = RECS["a3_b6433869c4"]
    wb = mul(A, invw(B), A, invw(C))
    hb = mul(B, invw(C))
    pb = mul(B, invw(A))
    qb = mul(C, invw(A))
    # broad parity theorem (A28 M map)
    cols = []
    for s in range(3):
        sig, secs = rec_b[s]
        col = [0, 0, 0]
        for t in secs:
            col[t] ^= 1
        cols.append(tuple(col))

    def Mv(v):
        return tuple(sum(cols[c][r] * v[c] for c in range(3)) % 2
                     for r in range(3))

    def eps(v):
        return (v[1] + v[2]) % 2

    admissible = []
    for mask in range(8):
        v = tuple((mask >> i) & 1 for i in range(3))
        cur = v
        seen = set()
        ok = True
        orb = []
        while cur not in seen:
            seen.add(cur)
            orb.append(list(cur))
            if eps(cur) != 1:
                ok = False
                break
            cur = Mv(cur)
        if ok:
            admissible.append({"v_ABC": list(v), "orbit": orb})
    adm_set = {tuple(x["v_ABC"]) for x in admissible}
    assert adm_set == {(1, 1, 0), (1, 0, 1)}
    assert parity(pb) == (1, 1, 0)
    assert parity(qb) == (1, 0, 1)
    # wb sections (hb,1); hb sections (pb,qb)
    rootwb, sswb = decomp_word(wb, rec_b)
    assert rootwb == (0, 1) and sswb == (hb, ())
    roothb, sshb = decomp_word(hb, rec_b)
    assert roothb == (0, 1) and sshb == (pb, qb)
    # conjugate by B has support branch 1
    conj = mul(B, wb, invw(B))
    rootc, ssc = decomp_word(conj, rec_b)
    assert rootc == (0, 1) and ssc[0] == () and ssc[1] != ()
    # self replicating: sec0(A)=B; sec0(wb)=BC^-1; sec0(BC)=BA -> all gens
    rootA, ssA = decomp_word(A, rec_b)
    assert rootA == (0, 1) and wstr(ssA[0]) == "B"
    rootBC, ssBC = decomp_word(mul(B, C), rec_b)
    assert rootBC == (0, 1) and wstr(ssBC[0]) == "BA"
    assert wstr(sswb[0]) == "Bc"  # BC^{-1}

    res["symbolic_identities"] = {
        "a3_cc0577ec6c": {
            "sections": secs_cc,
            "S_pure_root_swap_S2_trivial": True,
            "p_root_swap_dep_is_h": True,
            "section0_self_replicating": sec0_data,
            "sec0_B2_Cinv_is_A": sections_str(
                "a3_cc0577ec6c", mul(B, B, invw(C))),
        },
        "a3_b6433869c4": {
            "secs_wb": sections_str("a3_b6433869c4", wb),
            "secs_hb": sections_str("a3_b6433869c4", hb),
            "secs_pb": sections_str("a3_b6433869c4", pb),
            "secs_qb": sections_str("a3_b6433869c4", qb),
            "secs_B_wb_Binv": sections_str("a3_b6433869c4", conj),
            "admissible_parity_vectors": sorted(list(adm_set)),
            "section0_A": wstr(ssA[0]),
            "section0_BC": wstr(ssBC[0]),
            "section0_wb": wstr(sswb[0]),
        },
    }

    res["all_n_proofs"] = {
        "a3_cc0577ec6c": {
            "status": "PROVED",
            "statements": [
                "S=BC^{-1} is the pure root swap; S^2=1.",
                "h=CA^{-1} has sections (S,p) and p=AB^{-1} is root-swap "
                "with s1*s0=h.",
                "Order recurrence E_n(h)=E_{n-1}(p)=1+E_{n-2}(h) for n>=3, "
                "E_1(h)=0,E_2(h)=1, giving ord_n(h)=2^{floor(n/2)} and "
                "ord_n(p)=2^{ceil(n/2)} for all n>=1. Hence h,p have "
                "infinite order.",
                "w=A B C^{-2} B C^{-1} has sections (h,1) and S w S has "
                "sections (1,h); ord_n(w)=2^{floor((n-1)/2)}. Thus w and "
                "S w S generate Z^2 inside G; a3_cc is NOT virtually free.",
                "Self-replicating: section0(St(1)) contains C (from A), B "
                "(from C) and A=(AB)B^{-1} (from B^2 C^{-1}), hence equals G. "
                "Therefore G acts level-transitively on every level.",
            ],
            "infinite_order_elements": {
                "h=CA^-1": "ord_n=2^{floor(n/2)} all n",
                "p=AB^-1": "ord_n=2^{ceil(n/2)} all n",
                "w=AB C^{-2} B C^{-1}": "ord_n=2^{floor((n-1)/2)} all n",
            },
            "Z2_subgroup": "<w, S w S>",
            "not_virtually_free": True,
            "level_transitive_all_n": True,
        },
        "a3_b6433869c4": {
            "status": "PROVED",
            "statements": [
                "Generalised full-cycle theorem: any word with mod-2 "
                "exponent parity in {(1,1,0),(1,0,1)} is a single 2^n-cycle "
                "on every level. In particular p=BA^{-1} and q=CA^{-1} are "
                "full cycles, ord_n(p)=ord_n(q)=2^n.",
                "wb=A B^{-1} A C^{-1} has sections (hb,1) and hb=BC^{-1} "
                "has sections (p,q), so ord_n(hb)=2^{n-1} (n>=1, order 1 at "
                "n=1) and ord_n(wb)=2^{max(n-2,0)}; both have infinite order.",
                "Conjugating wb by the root-swap generator B gives an "
                "infinite-order element supported on subtree 1; it commutes "
                "with wb, and <wb, B wb B^{-1}> is isomorphic to Z^2. "
                "Hence a3_b is NOT virtually free.",
                "Self-replicating: section0(St(1)) contains B (from A), "
                "BC^{-1} (from wb) and BA (from BC), hence C and A, so it "
                "equals G. Therefore G acts level-transitively on every level.",
            ],
            "infinite_order_elements": {
                "p=BA^-1": "ord_n=2^n all n (full cycle)",
                "q=CA^-1": "ord_n=2^n all n (full cycle)",
                "hb=BC^-1": "ord_n=2^{n-1} all n (n>=2; order 1 at n=1)",
                "wb=A B^{-1} A C^{-1}": "ord_n=2^{max(n-2,0)} all n",
            },
            "Z2_subgroup": "<wb, B wb B^{-1}>",
            "not_virtually_free": True,
            "level_transitive_all_n": True,
        },
    }

    # ---------------- finite order checks (COMPUTATIONAL, independent check)
    formulas = {
        "a3_cc0577ec6c": [
            ("h=CA^-1", h, lambda n: 1 << (n // 2)),
            ("p=AB^-1", p, lambda n: 1 << ((n + 1) // 2)),
            ("w", w, lambda n: 1 << ((n - 1) // 2)),
            ("S w S", w2, lambda n: 1 << ((n - 1) // 2)),
        ],
        "a3_b6433869c4": [
            ("hb=BC^-1", hb, lambda n: 1 if n == 1 else 1 << (n - 1)),
            ("pb=BA^-1", pb, lambda n: 1 << n),
            ("qb=CA^-1", qb, lambda n: 1 << n),
            ("wb", wb, lambda n: 1 if n <= 2 else 1 << (n - 2)),
            ("B wb B^-1", conj, lambda n: 1 if n <= 2 else 1 << (n - 2)),
        ],
    }
    for name in RECS:
        cache = {}
        tbl = {}
        for lev in range(1, 11):
            row = {}
            recs = RECS[name]
            for lab, wd, form in formulas[name]:
                o = perm_order(word_perm(wd, lev, recs, cache))
                assert o == form(lev), (name, lab, lev, o, form(lev))
                row[lab] = o
            # also check broad parity full cycles for b at this level
            if name == "a3_b6433869c4":
                for lab, wd in [("BA^-1", pb), ("CA^-1", qb),
                                ("AB^3", mul(A, B, B, B))]:
                    pp = word_perm(wd, lev, recs, cache)
                    assert perm_order(pp) == (1 << lev)
                    assert perm_num_cycles(pp) == 1
            tbl[str(lev)] = row
        res["finite_order_checks"][name] = {
            "levels_checked": "1..10",
            "formula_check_all_true": True,
            "orders": tbl,
        }

    # ---------------- GAP level 8 when only one? compute n8,n9 with nice
    # n9 is ~30s per group; keep timeout 70s per GAP call and nice priority.
    for name in RECS:
        res["gap_level_8_9"][name] = gap_derived_logs(name, [8, 9],
                                                      timeout=75)

    # ---------------- classification / open items
    res["classification"] = {
        "a3_b6433869c4": {
            "infinite_order": "PROVED (AB/AC A28; p,q,hb,wb here)",
            "not_virtually_free": "PROVED (Z^2 subgroup)",
            "level_transitive_all_n": "PROVED",
            "solvability": "OPEN (finite ell_n=1+floor(n/2) n<=9 COMPUTATIONAL)",
            "all_n_ell": "OPEN",
            "all_n_branching": "OPEN beyond first-level Z^2/two-section copies",
        },
        "a3_cc0577ec6c": {
            "infinite_order": "PROVED (h=CA^-1,p=AB^-1,w have exact orders)",
            "not_virtually_free": "PROVED (Z^2 subgroup)",
            "level_transitive_all_n": "PROVED",
            "all_n_full_cycle_element": "PROVED NEGATIVE (A28)",
            "solvability": "OPEN (finite ell_n=1+floor(n/2) n<=9 COMPUTATIONAL)",
            "all_n_ell": "OPEN",
            "all_n_branching": "OPEN beyond first-level Z^2/two-section copies",
        },
        "finite_ell_pattern": "1+floor(n/2) exact n<=9 (GAP); "
                              "labelled COMPUTATIONAL, not proved all n.",
        "D_prime_NF": "Both are now proved non-virtually-free. If linear "
                      "ell pattern persisted they satisfy delta(k)=2k; "
                      "all-n ell remains OPEN.",
    }

    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
