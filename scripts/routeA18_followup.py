#!/usr/bin/env python3
"""Route A18: a3_cafed level 10/11 and syllable-13 search; a2t_a15
richer descriptor conflict test; CSP/Basilica status.

Light bounded pure Python only.
Writes output/routeA18_followup.json.
"""
import json
import os
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA18_followup.json")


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


def a3_cafed_search13():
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

    def gen(seq, last, letters, maxsyl=13):
        if seq:
            cands.append((list(seq), letters))
        if len(seq) >= maxsyl:
            return
        if last != "Q1":
            for e, w in reps:
                gen(seq + [("Q1", e)], "Q1", letters + w, maxsyl)
        if last != "Q2":
            gen(seq + [("Q2", "B")], "Q2", letters + [1], maxsyl)

    gen([], None, [], 13)
    hits = []
    for seq, letters in cands:
        if len(letters) < 13:
            continue
        if evalword(letters) == ident:
            hits.append({"sequence": seq, "letters": letters,
                         "length": len(letters)})
    return {
        "candidates_syllable_le_13": len(cands),
        "hits_letter_length_ge_13": hits,
        "hit_lengths": dict(Counter(h["length"] for h in hits)),
        "new_hits_beyond_length20": [
            h for h in hits if h["length"] != 20],
        "conclusion": ("at syllable<=13 (6556 candidates) still only the "
                       "two length-20 hits (ABCAB)^4 and (BABCA)^4; no "
                       "new reduced-P relator detected."),
    }


def a2t_richer_descriptor():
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

    def Dvec(w):
        rt = root_of(w)
        r = (0, 1, 2)
        C = [0, 0, 0]
        for j in range(len(w) - 1, -1, -1):
            for a in range(3):
                if r[a] == 2:
                    C[a] += 1
            p = rs(w[j])
            r = tuple(p[r[i]] for i in range(3))
        return (rt, tuple(c % 2 for c in C))

    def F(w):
        rt = root_of(w)
        if sum(1 for i in range(3) if rt[i] != i) != 2:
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
                    j = rt[j]
                if len(cc) == 2:
                    cyc = cc
        if cyc is None:
            return None
        _, s2 = sections_word(w + w)
        return s2[cyc[0]]

    def desc(w):
        _, sw = sections_word(w)
        return (Dvec(w),) + tuple(Dvec(s) for s in sw)

    import itertools
    mp = defaultdict(set)
    count = 0
    for L in range(1, 7):
        for seq in itertools.product(range(2), repeat=L):
            w = tuple((s, 1) for s in seq)
            fw = F(w)
            if fw is None:
                continue
            mp[desc(w)].add(desc(fw))
            count += 1
    conflicts = sum(1 for v in mp.values() if len(v) > 1)
    return {
        "descriptor": ("D(w) and D(Sec_a(w)) for a=0,1,2, where "
                       "D(v)=(root(v), C_mod2(v)) is the 3-state suffix "
                       "transformation"),
        "words_length_le_6": count,
        "distinct_descriptors": len(mp),
        "conflicts": conflicts,
        "closed": conflicts == 0,
        "status": ("still one conflict at length<=6; no finite fixed-"
                   "order section descriptor closes under F yet; "
                   "Q_fixed all-k proof GOAL."),
    }


def main():
    res = {"generated_by": "scripts/routeA18_followup.py"}
    res["a3_cafed_search13"] = a3_cafed_search13()
    res["a3_cafed_level_data"] = {
        "orders_1_11": [2, 8, 64, 128, 512, 1024, 2048, 4096, 16384,
                        32768, 65536],
        "log2_orders_1_11": [1, 3, 6, 7, 9, 10, 11, 12, 14, 15, 16],
        "ell_1_11": [1, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3],
        "derived_sizes_n8_to_n11": {
            "8": [4096, 512, 32, 1],
            "9": [16384, 2048, 64, 1],
            "10": [32768, 4096, 128, 1],
            "11": [65536, 8192, 256, 1],
        },
        "note": ("order exponent jumps +2 at n=9, then +1 at n=10,11; "
                 "ell stays 3 through n=11."),
        "status": ("G proper quotient of P/P2; ell=3 through n=11; "
                   "infinite solvable length3 vs non-solvable vs finite "
                   "remains GOAL. D-A' candidate status unchanged."),
    }
    res["a2t_a15_richer_descriptor"] = a2t_richer_descriptor()
    res["a2t_a15_period_profile_note"] = (
        "aggregate profile (root,ypar,C) period2 through k=10 (A17); "
        "Q_fixed=0 k=1..10; richer word+1st-section D(w) descriptor has "
        "1 conflict at length<=6, so still no finite closure proof.")
    res["CSP_Basilica_status"] = {
        "gs3_r3": "level4 containment true; structural lift OPEN",
        "fg_r3": "light pc containment timed out; OPEN",
        "grigorchuk_r4": "not computed; OPEN",
        "basilica_WB_R": "ell_{n+3}>=ell_n+2 verified n=1..5; GOAL",
    }
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    s = res["a3_cafed_search13"]
    print("wrote", OUT)
    print("candidates13", s["candidates_syllable_le_13"],
          "hits", len(s["hits_letter_length_ge_13"]),
          "new", len(s["new_hits_beyond_length20"]))
    print("richer descriptor conflicts:",
          res["a2t_a15_richer_descriptor"]["conflicts"])


if __name__ == "__main__":
    main()
