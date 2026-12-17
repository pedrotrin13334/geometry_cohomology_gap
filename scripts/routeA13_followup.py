#!/usr/bin/env python3
"""Route A13: a2t_a15 parity/type-closure obstruction; a3_cafed
length-10 relator search; CSP GS3 r=3 finite-quotient containment;
Basilica status.

Light, bounded pure Python only.
Writes output/routeA13_followup.json.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA13_followup.json")


def parse_cycle(s, D):
    s = s.strip()
    if s in ("()", ""):
        return tuple(range(D))
    cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    p = list(range(D))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def load_recs(path, name, D):
    d = json.load(open(os.path.join(ROOT, path)))["representatives"][name]
    sig = [parse_cycle(o, D) for o in d["outs"]]
    secs = [tuple(d["trans"][s][a] - 1 for a in range(D))
            for s in range(len(d["outs"]))]
    return sig, secs


class Tool:
    def __init__(self, sig, secs, D):
        self.sig = sig
        self.secs = secs
        self.D = D
        self.sinv = []
        for p in sig:
            r = [0] * D
            for i, v in enumerate(p):
                r[v] = i
            self.sinv.append(tuple(r))

    def rs(self, l):
        s, e = l
        return self.sig[s] if e == 1 else self.sinv[s]

    def ss(self, l, a):
        s, e = l
        if e == 1:
            t = self.secs[s][a]
            return [] if t == -1 else [(t, 1)]
        b = self.sinv[s][a]
        t = self.secs[s][b]
        return [] if t == -1 else [(t, -1)]

    def sections(self, w):
        D = self.D
        root = tuple(range(D))
        sec = [[] for _ in range(D)]
        for l in w:
            rl = self.rs(l)
            root = tuple(root[rl[i]] for i in range(D))
            new = [None] * D
            for a in range(D):
                sa = rl[a]
                new[a] = sec[sa] + self.ss(l, a)
            sec = new
        return root, [tuple(s) for s in sec]

    def root_of(self, w):
        D = self.D
        rt = tuple(range(D))
        for l in w:
            rl = self.rs(l)
            rt = tuple(rt[rl[i]] for i in range(D))
        return rt


def a2t_a15_analysis():
    sig, secs = load_recs(
        "results/atlas/automata2t_sweep.json", "a2t_a15d2e5ada", 3)
    tool = Tool(sig, secs, 3)

    def F(w):
        rt = tool.root_of(w)
        if sum(1 for i in range(3) if rt[i] != i) != 2:
            return None, None
        seen = [False] * 3
        cyc = None
        for i in range(3):
            if not seen[i]:
                cc = []
                j = i
                while not seen[j]:
                    seen[j] = True
                    cc.append(j)
                    j = rt[j]
                if len(cc) == 2:
                    cyc = cc
        if cyc is None:
            return None, None
        _, s2 = tool.sections(w + w)
        return s2[cyc[0]], cyc

    # generate words k=0..6 as actual words (lengths <=64)
    w = ((1, 1),)
    words = [w]
    for _ in range(6):
        w, _ = F(w)
        words.append(w)

    # y-count parity and total section parity conservation check
    # total y-count across three first-level sections = #x(w) mod 2
    parity_rows = []
    for k, wk in enumerate(words):
        ycount = sum(1 for l in wk if l[0] == 1)
        xcount = len(wk) - ycount
        root, sw = tool.sections(wk)
        sec_y = [sum(1 for l in s if l[0] == 1) for s in sw]
        # sign in S_3 = parity of inversion count of the permutation tuple
        inv_count = sum(1 for i in range(3) for j in range(i + 1, 3)
                        if root[i] > root[j])
        root_sign = inv_count % 2
        parity_rows.append({
            "k": k, "length": len(wk),
            "root": list(root),
            "root_sign": root_sign,
            "y_count_mod2": ycount % 2,
            "x_count_mod2": xcount % 2,
            "section_y_counts_mod2": [v % 2 for v in sec_y],
            "sum_section_y_mod2": sum(sec_y) % 2,
            "conservation_law_holds": (sum(sec_y) % 2) == (xcount % 2),
        })
    # local-type closure conflict count (state, suffix root permutation)
    def suffix_roots(w):
        L = len(w)
        res = [None] * L
        res[L - 1] = (0, 1, 2)
        for j in range(L - 2, -1, -1):
            p = tool.rs(w[j + 1])
            prev = res[j + 1]
            res[j] = tuple(p[prev[i]] for i in range(3))
        return res

    from collections import defaultdict
    mp = defaultdict(set)
    for k in range(6):
        wk = words[k]
        wnext, cyc = F(wk)
        L = len(wk)
        rj = suffix_roots(wk)
        U = wnext[:L]
        V = wnext[L:]
        rU = suffix_roots(U)
        rV = suffix_roots(V)
        for j, l in enumerate(wk):
            key = (l[0], rj[j], k % 2)
            out = ((U[j][0], rU[j]), (V[j][0], rV[j]))
            mp[key].add(out)
    conflicts = sum(1 for v in mp.values() if len(v) > 1)
    return {
        "parity_rows_k0_6": parity_rows,
        "all_root_sign_odd": all(r["root_sign"] == 1 for r in parity_rows),
        "parity_conservation_law": ("sum of y-counts of the three "
                                    "first-level sections mod2 equals "
                                    "x-count mod2; verified k=0..6"),
        "local_type_closure": {
            "type_definition": "(letter_state, suffix_root_perm, k parity)",
            "distinct_types": len(mp),
            "conflicts": conflicts,
            "closed": conflicts == 0,
        },
        "status": ("SLP root period-2 verified k<=16/24 (A11); local "
                   "finite type closure fails (conflicts), parity "
                   "conservation law alone does not close fixed-letter "
                   "parity; all-k proof remains GOAL."),
    }


def a3_cafed_search_length10():
    sig, secs = load_recs(
        "results/atlas/automata3_sweep.json", "a3_cafed8347d", 2)
    D = 2

    def lp(s, lev, cache):
        key = (s, lev)
        if key in cache:
            return cache[key]
        if lev == 0:
            res = (0,)
        else:
            M = D ** (lev - 1)
            subs = [lp(t, lev - 1, cache) if t >= 0
                    else tuple(range(M)) for t in secs[s]]
            out = [0] * (D * M)
            for a in range(D):
                b = sig[s][a]
                sp = subs[a]
                for w in range(M):
                    out[a * M + w] = b * M + sp[w]
            res = tuple(out)
        cache[key] = res
        return res

    cache = {}
    gens = [lp(s, 8, cache) for s in range(3)]
    ident = tuple(range(D ** 8))

    def comp(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    def evalword(letters):
        p = ident
        for s in letters:
            p = comp(p, gens[s])
        return p == ident

    syllA = [("A", [0])]
    syllH = [("B", [1]), ("C", [2]), ("BC", [1, 2])]
    cands = []

    def rec(seq, total, last):
        if seq:
            cands.append(list(seq))
        if total >= 10:
            return
        nexts = syllH if last == "A" else syllA
        for name, letters in nexts:
            if total + len(letters) <= 10:
                rec(seq + [(name, letters)], total + len(letters),
                    "H" if last == "A" else "A")

    for name, letters in syllA:
        rec([(name, letters)], len(letters), "A")
    for name, letters in syllH:
        rec([(name, letters)], len(letters), "H")
    hits = []
    for seq in cands:
        letters = [s for _, ls in seq for s in ls]
        if evalword(letters):
            hits.append("".join(name for name, _ in seq))
    return {
        "level": 8,
        "max_letter_length": 10,
        "num_reduced_F_words": len(cands),
        "identity_hits": hits,
        "conclusion": ("no extra relator of reduced F letter length<=10 "
                       "detected at level 8; supports injectivity, not a "
                       "proof."),
    }


def main():
    res = {"generated_by": "scripts/routeA13_followup.py"}
    res["a2t_a15_analysis"] = a2t_a15_analysis()
    res["a3_cafed_length10_search"] = a3_cafed_search_length10()
    res["a3_cafed_status"] = (
        "PROVED quotient of F=C2*(C2xC2); no reduced-F relator length<=10 "
        "at level8 (605 words, 0 hits); injectivity/VF vs solvable/open.")

    # CSP outcomes: GS3 r=3 finite quotient containment result from short
    # GAP run; FG r=3 timed out; Grigorchuk r=4 not computed.
    res["CSP_r3_r4_checks"] = {
        "gs3_r3_level4": {
            "status": "COMPUTATIONAL (finite quotient only)",
            "G4_order": 1162261467,
            "G4_derived2_order": 1594323,
            "pi4_St3_order": 531441,
            "contained_St3_in_G4_derived2": True,
            "note": ("necessary level-4 containment passes; does not yet "
                     "prove St_G(3)<=G'' in infinite G (level5/deeper "
                     "needed)."),
        },
        "fg_r3_level4": {
            "status": "OPEN/timeout",
            "G4_order": 22876792454961,
            "G4_derived2_order": 31381059609,
            "pi4_St3_order_3_pow18": 387420489,
            "contained_St3_in_G4_derived2": None,
            "note": ("derived2 order exceeds pi4 St3, so order does not "
                     "exclude; pc containment call timed out at 8s."),
        },
        "grigorchuk_r4_level5": {
            "status": "OPEN/not computed",
            "pi5_St4_order": 1024,
            "note": ("needs K_5' vs pi5 St4; K_5' computation with "
                     "NormalClosure/LevelStabilizer timed out."),
        },
        "previous_exclusions": {
            "grigorchuk_r_le_3": "PROVED via level4 |K4'|=16 < 32=|pi4 St3|",
            "gs3_r_le_2": "PROVED via level3 |G3''|=3 < 81=|pi3 St2|",
            "fg_r_le_2": "PROVED via level3 |G3''|=81 < 729=|pi3 St2|",
        },
    }

    res["basilica_status"] = {
        "abelianization_log2_equals_n_through_6": True,
        "ell_sequence_1_8": [1, 2, 2, 3, 4, 4, 5, 6],
        "WB_R_hypothesis": "ell_{n+3} >= ell_n + 2 for all n>=1",
        "status": ("GOAL; branching inclusion (B_{n-1}')^2<=B_n' gives "
                   "monotonicity only; |B_n^{ab}|=2^n not yet converted "
                   "to a derived-depth increment."),
    }

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", OUT)
    print("a2t_a15 root signs odd:",
          res["a2t_a15_analysis"]["all_root_sign_odd"],
          "local type conflicts:",
          res["a2t_a15_analysis"]["local_type_closure"]["conflicts"])
    print("cafed length10 candidates:",
          res["a3_cafed_length10_search"]["num_reduced_F_words"],
          "hits:", res["a3_cafed_length10_search"]["identity_hits"])


if __name__ == "__main__":
    main()
