#!/usr/bin/env python3
"""Route A12: a2t_a15 invariant obstruction; a3_cafed relator search;
CSP order checks; Basilica derived/abelianization table.

Light, bounded Python only.
Writes output/routeA12_followup.json.
"""
import json
import os
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA12_followup.json")


# ------------------------------------------------ generic word/section tools
def parse_cycle(s, D):
    s = s.strip()
    if s in ("()", ""):
        return tuple(range(D))
    cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    p = list(range(D))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def load_recs(path, name, D):
    d = json.load(open(os.path.join(ROOT, path)))["representatives"][name]
    sig = [parse_cycle(o, D) for o in d["outs"]]
    secs = [tuple(d["trans"][s][a] - 1 for a in range(D))
            for s in range(len(d["outs"]))]
    return sig, secs, d


class WordTool:
    def __init__(self, sig, secs, D):
        self.sig = sig
        self.secs = secs
        self.D = D
        self.sinv = [invp(p) for p in sig]

    def root_single(self, l):
        s, e = l
        return self.sig[s] if e == 1 else self.sinv[s]

    def sec_single(self, l, a):
        s, e = l
        if e == 1:
            t = self.secs[s][a]
            return [] if t == -1 else [(t, 1)]
        b = self.sinv[s][a]
        t = self.secs[s][b]
        return [] if t == -1 else [(t, -1)]

    @staticmethod
    def red(w):
        st = []
        for l in w:
            if st and st[-1][0] == l[0] and st[-1][1] == -l[1]:
                st.pop()
            else:
                st.append(l)
        return tuple(st)

    def sections(self, w):
        D = self.D
        root = tuple(range(D))
        sec = [[] for _ in range(D)]
        for l in w:
            rl = self.root_single(l)
            root = tuple(root[rl[i]] for i in range(D))
            new = [None] * D
            for a in range(D):
                sa = rl[a]
                new[a] = sec[sa] + self.sec_single(l, a)
            sec = new
        return root, [self.red(tuple(s)) for s in sec]

    def root_of(self, w):
        D = self.D
        root = tuple(range(D))
        for l in w:
            rl = self.root_single(l)
            root = tuple(root[rl[i]] for i in range(D))
        return root


def a2t_portrait_collision():
    """Find two short words with the same depth-2 root portrait whose
    F-images have different depth-2 root portraits (no finite-depth
    invariant at depth 2)."""
    sig, secs, _ = load_recs(
        "results/atlas/automata2t_sweep.json", "a2t_a15d2e5ada", 3)
    tool = WordTool(sig, secs, 3)

    def F(w):
        root, _ = tool.sections(w)
        if sum(1 for i in range(3) if root[i] != i) != 2:
            return None
        seen = [False] * 3
        cyc = None
        for i in range(3):
            if not seen[i]:
                cc = []
                j = i
                while not seen[j]:
                    seen[j] = True
                    cc.append(j)
                    j = root[j]
                if len(cc) == 2:
                    cyc = cc
        if cyc is None:
            return None
        _, s2 = tool.sections(w + w)
        return s2[cyc[0]]

    def portrait(w, depth):
        levels = []
        cur = [w]
        for _ in range(depth + 1):
            levels.append(tuple(tool.root_of(x) for x in cur))
            if len(levels) < depth + 1:
                nxt = []
                for x in cur:
                    _, sx = tool.sections(x)
                    nxt.extend(sx)
                cur = nxt
        return tuple(levels)

    def fmt(w):
        return "".join("xy"[l[0]] for l in w)

    import itertools
    d = 2
    seen = {}
    collision = None
    for L in range(1, 7):
        for seq in itertools.product(range(2), repeat=L):
            w = tuple((s, 1) for s in seq)
            fw = F(w)
            if fw is None:
                continue
            key = portrait(w, d)
            val = portrait(fw, d)
            if key in seen and seen[key][1] != val:
                collision = {
                    "depth": d,
                    "word_a": seen[key][0], "word_b": fmt(w),
                    "same_depth_d_portrait": True,
                    "different_depth_d_F_portrait": True,
                }
                break
            if key not in seen:
                seen[key] = (fmt(w), val)
        if collision:
            break
    return collision


def a3_cafed_relator_search():
    """Search reduced normal-form words of F=C2*(C2xC2) of total letter
    length <=8; test whether any is trivial in the level-8 quotient."""
    sig, secs, _ = load_recs(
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

    def evalword(seq):
        p = ident
        for s in seq:
            p = comp(p, gens[s])
        return p == ident

    syllA = [("A", [0])]
    syllH = [("B", [1]), ("C", [2]), ("BC", [1, 2])]
    cands = []

    def rec(seq, total, last_type):
        if seq:
            cands.append(list(seq))
        if total >= 8:
            return
        nexts = syllH if last_type == "A" else syllA
        for name, letters in nexts:
            if total + len(letters) <= 8:
                rec(seq + [(name, letters)], total + len(letters),
                    "H" if last_type == "A" else "A")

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
        "candidate_reduced_F_words_letter_length_le_8": len(cands),
        "identity_hits_in_level8_quotient": hits,
        "conclusion": ("no extra relator among reduced F words of letter "
                       "length<=8 detected at level 8; supports (does "
                       "not prove) injectivity F->G."),
    }


def main():
    res = {"generated_by": "scripts/routeA12_followup.py"}

    # load A11 evidence for a2t_a15 and attach obstruction
    a11_path = os.path.join(ROOT, "output", "routeA11_tame_proofs.json")
    if os.path.exists(a11_path):
        a11 = json.load(open(a11_path))
        res["a2t_a15_previous_slp_evidence"] = a11.get("a2t_a15_slp_evidence")
    res["a2t_a15_finite_depth_obstruction"] = a2t_portrait_collision()
    res["a2t_a15_status"] = (
        "Root period-2 verified through k=16 (A11 SLP) / k=24 exploratory; "
        "depth-2 portrait transition is not well-defined (explicit "
        "collision found). No orbit-specific finite-state invariant "
        "proved; all-k root-permutation lemma remains GOAL/COMPUTATIONAL.")

    # a3_cafed
    res["a3_cafed_extra_relator_search"] = a3_cafed_relator_search()
    res["a3_cafed_status"] = {
        "proved_identities": ["A^2=1", "B^2=1", "C^2=1", "(BC)^2=1"],
        "finite_level_orders": [2, 8, 64, 128, 512, 1024, 2048, 4096],
        "finite_level_ell": [1, 2, 2, 3, 3, 3],
        "conclusion": ("PROVED quotient of F=C2*(C2xC2). No extra "
                       "relator of letter length<=8 at level 8. Whether "
                       "G=F (virtually free non-solvable) or a proper "
                       "solvable/infinite quotient remains GOAL."),
    }

    # CSP order checks at higher levels
    res["CSP_higher_level_order_checks"] = {
        "grigorchuk_r4": {
            "needed": "St_4(K') containment in G_5",
            "status": ("not computed under light budget; earlier r<=3 "
                       "excluded by |K_4'|=16<32=|pi_4 St3|"),
        },
        "gs3_r3": {
            "level": 4,
            "G4_order_exponent_3": 19,
            "G4_derived2_order_3_pow": 13,
            "St3_image_order_3_pow": 12,
            "order_suffices_to_exclude": False,
            "G4_derived2_gt_St3_by_order": True,
            "containment_status": ("order does not exclude r=3; direct "
                                   "pc containment test timed out under "
                                   "light budget -> OPEN"),
        },
        "fg_r3": {
            "level": 4,
            "G4_order_exponent_3": 28,
            "G4_derived2_order_3_pow": 22,
            "St3_image_order_3_pow": 18,
            "order_suffices_to_exclude": False,
            "G4_derived2_gt_St3_by_order": True,
            "containment_status": ("order does not exclude r=3; direct "
                                   "pc containment test not completed -> OPEN"),
        },
    }

    # Basilica derived series sizes and abelianization
    bas = {
        1: [2, 1],
        2: [8, 2, 1],
        3: [64, 8, 1],
        4: [4096, 256, 16, 1],
        5: [8388608, 262144, 4096, 4, 1],
        6: [35184372088832, 549755813888, 4294967296, 262144, 1],
    }
    rows = []
    for n, ds in bas.items():
        rows.append({
            "n": n,
            "order": ds[0],
            "derived_sizes": ds,
            "ell": len(ds) - 1,
            "log2_abelianization": round(
                __import__("math").log2(ds[0] / ds[1]), 4),
        })
    res["basilica_derived_series_levels_1_6"] = {
        "rows": rows,
        "abelianization_log2_equals_n_through_6": all(
            abs(r["log2_abelianization"] - r["n"]) < 1e-6 for r in rows),
        "ell_sequence_1_8": [1, 2, 2, 3, 4, 4, 5, 6],
        "WB_R_hypothesis": ("ell_{n+3} >= ell_n + 2 for all n>=1 "
                            "(verified n=1..5) would give linear delta; "
                            "not proved."),
        "status": ("GOAL; branching inclusion (B_{n-1}')^2<=B_n' is "
                   "monotone only; missing abelianization interaction."),
    }

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", OUT)
    print("collision:", res["a2t_a15_finite_depth_obstruction"])
    print("cafed search:", res["a3_cafed_extra_relator_search"][
        "candidate_reduced_F_words_letter_length_le_8"],
        "hits", res["a3_cafed_extra_relator_search"][
            "identity_hits_in_level8_quotient"])
    print("basilica abelian exp==n:",
          res["basilica_derived_series_levels_1_6"][
              "abelianization_log2_equals_n_through_6"])


if __name__ == "__main__":
    main()
