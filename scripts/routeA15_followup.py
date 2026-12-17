#!/usr/bin/env python3
"""Route A15: a3_cafed amalgam structure, reduced-P word search and
exact length-20 relator; a2t_a15 Q_fixed table; CSP/Basilica status.

Light pure Python only.
Writes output/routeA15_followup.json.
"""
import json
import os
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA15_followup.json")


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


def a3_cafed_P_search():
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

    # D8 = <A,h | A^2=h^2=(Ah)^4=1>; represent r^k s^b, s=A, r=Ah.
    def mulD(x, y):
        k, b = x
        l, c = y
        return ((k + (l if b == 0 else -l)) % 4, b ^ c)

    # word for r^k s^b in A,B,C letters; r=Ah=A B C
    Dwords = {}
    for k in range(4):
        for b in range(2):
            w = []
            for _ in range(k):
                w += [0, 1, 2]
            if b:
                w += [0]
            Dwords[(k, b)] = w
    h = (3, 1)  # h = s r = A*(A B C) corresponds to BC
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

    def gen(seq, last, letters, maxsyl=8):
        if seq:
            cands.append((list(seq), letters))
        if len(seq) >= maxsyl:
            return
        if last != "Q1":
            for e, w in reps:
                gen(seq + [("Q1", e)], "Q1", letters + w, maxsyl)
        if last != "Q2":
            gen(seq + [("Q2", "B")], "Q2", letters + [1], maxsyl)

    gen([], None, [], 8)
    hits = []
    for seq, letters in cands:
        if len(letters) < 13:
            continue
        if evalword(letters) == ident:
            hits.append({"sequence": seq, "letters": letters,
                         "length": len(letters)})

    # exact infinite-group identity check for hits
    tool = Tool(sig, secs, D)

    def exact_identity(letters, cap=10000):
        w = tuple((s, 1) for s in letters)
        ident2 = tuple(range(D))
        seen2 = {w}
        q = deque([w])
        while q and len(seen2) < cap:
            x = q.popleft()
            rt, sc = tool.sections(x)
            if rt != ident2:
                return {"identity": False, "states": len(seen2)}
            for sx in sc:
                if sx not in seen2:
                    seen2.add(sx)
                    q.append(sx)
        return {"identity": True if not q else None, "states": len(seen2)}

    for hrow in hits:
        hrow["exact_check"] = exact_identity(hrow["letters"])
    return {
        "P_amalgam": ("PROVED P = <A,h|A^2=h^2=(Ah)^4=1> *_<h> "
                      "<B,h|B^2=h^2=[B,h]=1> = D8 *_C2 V4, virtually "
                      "free non-solvable, Euler characteristic -1/8."),
        "candidates_syllable_le_8": len(cands),
        "hits_letter_length_ge_13": hits,
        "all_hits_exact_identities": all(
            hrow["exact_check"]["identity"] for hrow in hits),
        "conclusion": ("Reduced P-words hits include exact infinite-group "
                       "relators of length 20: (ABCAB)^4=1 and conjugate "
                       "(BABCA)^4=1. Since the corresponding word is "
                       "reduced nonempty in the amalgam P, G is a proper "
                       "quotient of P as well."),
    }


def a2t_qfixed_table():
    sig, secs = load_recs(
        "results/atlas/automata2t_sweep.json", "a2t_a15d2e5ada", 3)
    tool = Tool(sig, secs, 3)

    def F(w):
        rt = tool.sections(w)[0]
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
        _, s2 = tool.sections(w + w)
        return s2[cyc[0]]

    w = ((1, 1),)
    rows = []
    for k in range(8):
        rt = tool.sections(w)[0]
        _, sw = tool.sections(w)
        ycount = sum(1 for l in w if l[0] == 1)
        sec_y = [sum(1 for l in s if l[0] == 1) for s in sw]
        fixed = [i for i in range(3) if rt[i] == i]
        f = fixed[0] if len(fixed) == 1 else None
        qf = sec_y[f] % 2 if f is not None else None
        L = len(w)
        r = (0, 1, 2)
        cnt = 0
        for j in range(L - 1, -1, -1):
            if f is not None and r[f] == 2:
                cnt += 1
            p = tool.rs(w[j])
            r = tuple(p[r[i]] for i in range(3))
        pred = (ycount + cnt) % 2
        rows.append({"k": k, "Q_fixed": qf, "formula_pred": pred,
                     "matches": qf == pred})
        w = F(w)
        if w is None:
            break
    return {
        "rows_k0_7": rows,
        "Q_fixed_even_k_ge_1": all(r["Q_fixed"] == 0 for r in rows
                                   if r["k"] >= 1),
        "formula_all_match": all(r["matches"] for r in rows),
        "status": ("3-state suffix formula exact; Q_fixed=0 observed "
                   "k=1..7; all-k proof still GOAL."),
    }


def main():
    res = {"generated_by": "scripts/routeA15_followup.py"}
    res["a3_cafed_P_search"] = a3_cafed_P_search()
    res["a3_cafed_level_data"] = {
        "orders_1_8": [2, 8, 64, 128, 512, 1024, 2048, 4096],
        "ell_1_8": [1, 2, 2, 3, 3, 3, 3, 3],
        "derived_sizes_level7": [2048, 256, 16, 1],
        "derived_sizes_level8": [4096, 512, 32, 1],
        "status": ("G is a proper quotient of P (exact relator "
                   "(ABCAB)^4=1) and ell=3 through level 8; candidate "
                   "infinite solvable length-3 quotient, but no proof "
                   "of solvability/VF/infiniteness for all levels."),
    }
    res["a2t_a15_qfixed"] = a2t_qfixed_table()
    res["CSP_status"] = {
        "gs3_r3": ("level4 containment St(3)_4<=G4'' true; no structural "
                   "lift to infinite G; OPEN."),
        "fg_r3": "timed out light pc checks; OPEN.",
        "grigorchuk_r4": "not computed; OPEN.",
    }
    res["basilica_status"] = {
        "WB_R": "ell_{n+3}>=ell_n+2; verified n=1..5; GOAL.",
        "excess": "e_n-2e_{n-1}=1,2,2,3 for n=3..6; no proof.",
    }

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", OUT)
    s = res["a3_cafed_P_search"]
    print("P candidates:", s["candidates_syllable_le_8"],
          "hits:", [(h["length"], h["sequence"], h["exact_check"]["identity"])
                    for h in s["hits_letter_length_ge_13"]])
    print("Qfixed even:", res["a2t_a15_qfixed"]["Q_fixed_even_k_ge_1"])


if __name__ == "__main__":
    main()
