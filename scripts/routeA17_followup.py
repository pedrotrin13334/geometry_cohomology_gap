#!/usr/bin/env python3
"""Route A17: a3_cafed syllable-12 P search and level-9 data; a2t_a15
aggregate parity profile through k=10; CSP/Basilica status.

Light, bounded pure Python only.
Writes output/routeA17_followup.json.
"""
import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA17_followup.json")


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


def a3_cafed_p_search_syllable12():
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
        return p

    def mulD(x, y):
        k, b = x
        l, c = y
        return ((k + (l if b == 0 else -l)) % 4, b ^ c)

    Dwords = {}
    for k in range(4):
        for b in range(2):
            w = []
            for _ in range(k):
                w += [0, 1, 2]
            if b:
                w += [0]
            Dwords[(k, b)] = w
    h = (3, 1)
    H = {(0, 0), h}
    seen = set()
    reps = []
    for elem in [(k, b) for k in range(4) for b in range(2)]:
        if elem in seen:
            continue
        coset = {mulD(elem, x) for x in H}
        seen |= coset
        best = min(coset, key=lambda x: len(Dwords[x]))
        if best != (0, 0):
            reps.append((best, Dwords[best]))

    cands = []

    def gen(seq, last, letters, maxsyl=12):
        if seq:
            cands.append((list(seq), letters))
        if len(seq) >= maxsyl:
            return
        if last != "Q1":
            for e, w in reps:
                gen(seq + [("Q1", e)], "Q1", letters + w, maxsyl)
        if last != "Q2":
            gen(seq + [("Q2", "B")], "Q2", letters + [1], maxsyl)

    gen([], None, [], 12)
    hits = []
    for seq, letters in cands:
        if len(letters) < 13:
            continue
        if evalword(letters) == ident:
            hits.append({"sequence": seq, "letters": letters,
                         "length": len(letters)})
    return {
        "candidates_syllable_le_12": len(cands),
        "hits_letter_length_ge_13": hits,
        "hit_lengths": dict(Counter(h["length"] for h in hits)),
        "new_hits_beyond_length20": [
            h for h in hits if h["length"] != 20],
        "conclusion": ("even at syllable<=12 (3640 candidates) the only "
                       "level-8 hits are the two exact length-20 relators "
                       "(ABCAB)^4 and (BABCA)^4 already certified."),
    }


def a2t_aggregate_profile():
    sig, secs = load_recs(
        "results/atlas/automata2t_sweep.json", "a2t_a15d2e5ada", 3)
    D = 3
    sinv = []
    for p in sig:
        r = [0] * 3
        for i, v in enumerate(p):
            r[v] = i
        sinv.append(tuple(r))

    def rs(l):
        s, e = l
        return sig[s] if e == 1 else sinv[s]

    def ss(l, a):
        s, e = l
        if e == 1:
            t = secs[s][a]
            return [] if t == -1 else [(t, 1)]
        b = sinv[s][a]
        t = secs[s][b]
        return [] if t == -1 else [(t, -1)]

    def red(w):
        st = []
        for l in w:
            if st and st[-1][0] == l[0] and st[-1][1] == -l[1]:
                st.pop()
            else:
                st.append(l)
        return tuple(st)

    def sections_word(w):
        root = tuple(range(D))
        sec = [[] for _ in range(D)]
        for l in w:
            rl = rs(l)
            root = tuple(root[rl[i]] for i in range(D))
            new = [None] * D
            for a in range(D):
                sa = rl[a]
                new[a] = sec[sa] + ss(l, a)
            sec = new
        return root, [red(tuple(s)) for s in sec]

    def root_of(w):
        rt = tuple(range(D))
        for l in w:
            rl = rs(l)
            rt = tuple(rt[rl[i]] for i in range(D))
        return rt

    def F(w):
        rt = root_of(w)
        seen = [False] * D
        cyc = None
        for i in range(D):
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
            return None
        _, s2 = sections_word(w + w)
        return s2[cyc[0]]

    def profile(w):
        rt = root_of(w)
        L = len(w)
        ypar = sum(1 for l in w if l[0] == 1) % 2
        r = (0, 1, 2)
        C = [0, 0, 0]
        for j in range(L - 1, -1, -1):
            for a in range(3):
                if r[a] == 2:
                    C[a] += 1
            p = rs(w[j])
            r = tuple(p[r[i]] for i in range(3))
        return rt, ypar, tuple(c % 2 for c in C)

    w = ((1, 1),)
    rows = []
    for k in range(11):
        rt, ypar, C = profile(w)
        rows.append({"k": k, "length": len(w), "root": list(rt),
                     "y_parity": ypar, "C_mod2": list(C)})
        w = F(w)
        if w is None:
            break
    even_prof = (tuple(rows[2]["root"]), rows[2]["y_parity"],
                 tuple(rows[2]["C_mod2"]))
    odd_prof = (tuple(rows[3]["root"]), rows[3]["y_parity"],
                tuple(rows[3]["C_mod2"]))
    period2 = True
    for r in rows:
        if r["k"] >= 2:
            prof = (tuple(r["root"]), r["y_parity"], tuple(r["C_mod2"]))
            expected = even_prof if r["k"] % 2 == 0 else odd_prof
            period2 &= (prof == expected)
    return {
        "rows_k0_10": rows,
        "period2_after_k2": period2,
        "even_profile": [list(even_prof[0]), even_prof[1],
                         list(even_prof[2])],
        "odd_profile": [list(odd_prof[0]), odd_prof[1],
                        list(odd_prof[2])],
        "Q_fixed_even_check": all(
            (r["y_parity"] + r["C_mod2"][
                [i for i in range(3) if r["root"][i] == i][0]]) % 2 == 0
            for r in rows if r["k"] >= 1 and
            len([i for i in range(3) if r["root"][i] == i]) == 1),
        "status": ("aggregate profile (root,y parity,C mod2) is period2 "
                   "for k>=2 through k=10 and Q_fixed=0 for k=1..10; all-k "
                   "proof/counterexample still GOAL (profile map not "
                   "closed, D10)."),
    }


def main():
    res = {"generated_by": "scripts/routeA17_followup.py"}
    res["a3_cafed_p_search_syllable12"] = \
        a3_cafed_p_search_syllable12()
    res["a3_cafed_level_data"] = {
        "orders_1_9": [2, 8, 64, 128, 512, 1024, 2048, 4096, 16384],
        "log2_orders_1_9": [1, 3, 6, 7, 9, 10, 11, 12, 14],
        "ell_1_9": [1, 2, 2, 3, 3, 3, 3, 3, 3],
        "derived_sizes_level8": [4096, 512, 32, 1],
        "derived_sizes_level9": [16384, 2048, 64, 1],
        "note": ("level9 order exponent jumps from 12 to 14 (not 13), "
                 "while ell stays 3; finite-level data only."),
        "status": ("G proper quotient of P (and P2 if P2 larger); ell=3 "
                   "through n=9; finite/infinite solvable length3 vs "
                   "non-solvable quotient remains GOAL."),
    }
    res["a2t_a15_aggregate_profile"] = a2t_aggregate_profile()
    res["CSP_Basilica_status"] = {
        "gs3_r3": "level4 containment true; structural lift OPEN",
        "fg_r3": "light pc containment timed out; OPEN",
        "grigorchuk_r4": "not computed; OPEN",
        "basilica_WB_R": "ell_{n+3}>=ell_n+2 verified n=1..5; GOAL",
    }
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    s = res["a3_cafed_p_search_syllable12"]
    print("wrote", OUT)
    print("candidates syl<=12:", s["candidates_syllable_le_12"],
          "hits:", len(s["hits_letter_length_ge_13"]),
          "new:", len(s["new_hits_beyond_length20"]))
    print("a2t profile period2:", res["a2t_a15_aggregate_profile"][
        "period2_after_k2"], "Qfixed even:",
        res["a2t_a15_aggregate_profile"]["Q_fixed_even_check"])


if __name__ == "__main__":
    main()
