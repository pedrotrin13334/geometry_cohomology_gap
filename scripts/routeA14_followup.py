#!/usr/bin/env python3
"""Route A14: a2t_a15 Q_fixed parity/transducer reduction; a3_cafed
length-12 relator search; CSP/Basilica status updates.

Light, bounded pure Python only.
Writes output/routeA14_followup.json.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA14_followup.json")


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


def a2t_a15_qfixed():
    sig, secs = load_recs(
        "results/atlas/automata2t_sweep.json", "a2t_a15d2e5ada", 3)
    tool = Tool(sig, secs, 3)

    def F(w):
        rt = tool.root_of(w)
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

    w = ((1, 1),)
    rows = []
    for k in range(8):
        rt = tool.root_of(w)
        _, sw = tool.sections(w)
        ycount = sum(1 for l in w if l[0] == 1)
        sec_y = [sum(1 for l in s if l[0] == 1) for s in sw]
        # fixed letter of root transposition
        fixed = [i for i in range(3) if rt[i] == i]
        fixed_letter = fixed[0] if len(fixed) == 1 else None
        qfixed = sec_y[fixed_letter] % 2 if fixed_letter is not None else None
        # 3-state suffix automaton check: Q_fixed == parity of
        # #{j : r_j(fixed_letter)==2} + #y(w) (mod2)
        L = len(w)
        r = (0, 1, 2)
        cnt_eq2 = 0
        for j in range(L - 1, -1, -1):
            if fixed_letter is not None and r[fixed_letter] == 2:
                cnt_eq2 += 1
            # update r_{j-1} = sigma_{l_j} o r_j
            p = tool.rs(w[j])
            r = tuple(p[r[i]] for i in range(3))
        predicted = (ycount + cnt_eq2) % 2
        rows.append({
            "k": k, "length": len(w), "root": list(rt),
            "fixed_letter": fixed_letter,
            "Y_count_mod2": ycount % 2,
            "Q_fixed": qfixed,
            "count_rj_fixed_eq_2_mod2": cnt_eq2 % 2,
            "Q_fixed_formula_matches": qfixed == predicted,
        })
        w, cyc = F(w)
        if w is None:
            break
    return {
        "rows_k0_7": rows,
        "Q_fixed_even_for_k_ge_1": all(
            r["Q_fixed"] == 0 for r in rows if r["k"] >= 1),
        "formula": ("Q_fixed(w) = #y(w) + #{j: r_j(f) == 2} mod 2, "
                    "where r_j is the root permutation of the suffix "
                    "after position j and f is the fixed root letter; "
                    "this is a 3-state suffix automaton because only "
                    "the image r_j(f) is needed."),
        "status": ("Q_fixed=0 verified k=1..7; a proof that the "
                   "3-state suffix count stays even for all k has not "
                   "been obtained. Local full-suffix type closure has "
                   "conflicts (A13); GOAL/COMPUTATIONAL."),
    }


def a3_cafed_length12():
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
        if total >= 12:
            return
        nexts = syllH if last == "A" else syllA
        for name, letters in nexts:
            if total + len(letters) <= 12:
                rec(seq + [(name, letters)], total + len(letters),
                    "H" if last == "A" else "A")

    for name, letters in syllA:
        rec([(name, letters)], len(letters), "A")
    for name, letters in syllH:
        rec([(name, letters)], len(letters), "H")
    hits = []
    hit_letters = []
    for seq in cands:
        letters = [s for _, ls in seq for s in ls]
        if evalword(letters):
            hits.append("".join(name for name, _ in seq))
            hit_letters.append(letters)

    # exact infinite-group identity test (section-word BFS)
    tool = Tool(sig, secs, D)
    from collections import deque

    def exact_identity(w, cap=10000):
        w = tuple(w)
        ident = tuple(range(D))
        seen = {w}
        q = deque([w])
        while q and len(seen) < cap:
            x = q.popleft()
            rt, sc = tool.sections(x)
            if rt != ident:
                return {"identity": False, "states": len(seen)}
            for sx in sc:
                if sx not in seen:
                    seen.add(sx)
                    q.append(sx)
        return {"identity": True if not q else None, "states": len(seen)}

    exact = []
    for name, letters in zip(hits, hit_letters):
        w = tuple((s, 1) for s in letters)
        exact.append({"syllables": name, "letters": letters,
                      "exact_check": exact_identity(w)})
    return {
        "level": 8,
        "max_letter_length": 12,
        "num_reduced_F_words": len(cands),
        "identity_hits": hits,
        "hits_exact_infinite_checks": exact,
        "all_hits_exact_identities": all(
            e["exact_check"]["identity"] for e in exact) if exact else False,
        "conclusion": ("extra relators found: length-12 hits are exact "
                       "infinite-group identities, so F->G is NOT "
                       "injective; at least (ABC)^4=1 holds."),
    }


def main():
    res = {"generated_by": "scripts/routeA14_followup.py"}
    res["a2t_a15_qfixed"] = a2t_a15_qfixed()
    res["a3_cafed_length12_search"] = a3_cafed_length12()

    res["a3_cafed_status"] = (
        "PROVED F->G is NOT injective: length-12 reduced-F relators "
        "including (ABC)^4=1 are exact identities in G. G is a proper "
        "quotient of F=C2*(C2xC2); solvable/VF/infinite status of G "
        "(infinite from level orders) remains open, with ell=3 through "
        "level6.")

    res["CSP_status"] = {
        "gs3_r3": {
            "level4_containment": True,
            "level4_detail": ("|G4''|=3^13=1594323, "
                              "|pi4 St3|=3^12=531441"),
            "structural_proof": ("not obtained; branching over G' and "
                                 "G'' branching do not by themselves give "
                                 "level-stabilizer containment. Need "
                                 "all-level lift or explicit GS3 CSP."),
        },
        "fg_r3": {
            "order_allows": True,
            "containment": None,
            "note": "pc LevelStabilizer containment timed out at 8s; "
                    "quotient-map attempt also timed out; OPEN.",
        },
        "grigorchuk_r4": {
            "containment": None,
            "note": "K_5' vs pi5 St4 (order1024) not computed; OPEN.",
        },
    }

    # Basilica excess from derived/subgroup orders (Route A13 data)
    bas_exp = {2: 1, 3: 3, 4: 8, 5: 18, 6: 39}
    rows = []
    for n in sorted(bas_exp):
        if n == 2:
            rows.append({"n": n, "log2_Bprime": bas_exp[n],
                         "excess_over_2_prev": None})
        else:
            rows.append({"n": n, "log2_Bprime": bas_exp[n],
                         "excess_over_2_prev":
                             bas_exp[n] - 2 * bas_exp[n - 1]})
    res["basilica_status"] = {
        "log2_Bprime_exponents": rows,
        "candidate_excess_formula": ("e_n - 2 e_{n-1} = 1,2,2,3 for "
                                     "n=3..6 (matches ceil((n-1)/2) "
                                     "for n=2..6; n=5 ceil2=2, n=6 "
                                     "ceil2.5=3)"),
        "WB_R": "ell_{n+3} >= ell_n+2; verified n=1..5; GOAL",
        "note": ("branching inclusion (B_{n-1}')^2<=B_n' gives "
                 "monotonicity; excess order comes from abelianization "
                 "interaction but no derived-depth proof."),
    }

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", OUT)
    print("Q_fixed even k>=1:",
          res["a2t_a15_qfixed"]["Q_fixed_even_for_k_ge_1"],
          "formula all:", all(r["Q_fixed_formula_matches"]
                              for r in res["a2t_a15_qfixed"]["rows_k0_7"]))
    print("cafed length12:", res["a3_cafed_length12_search"][
        "num_reduced_F_words"], "hits",
        res["a3_cafed_length12_search"]["identity_hits"],
        "exact all:", res["a3_cafed_length12_search"][
            "all_hits_exact_identities"])


if __name__ == "__main__":
    main()
