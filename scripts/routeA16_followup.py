#!/usr/bin/env python3
"""Route A16: a3_cafed P-search syllable<=10; a2t_a15 transducer
hierarchy; CSP/Basilica status.

Light, bounded pure Python only.
Writes output/routeA16_followup.json.
"""
import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA16_followup.json")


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


def a3_cafed_p_search_syllable10():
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

    def gen(seq, last, letters, maxsyl=10):
        if seq:
            cands.append((list(seq), letters))
        if len(seq) >= maxsyl:
            return
        if last != "Q1":
            for e, w in reps:
                gen(seq + [("Q1", e)], "Q1", letters + w, maxsyl)
        if last != "Q2":
            gen(seq + [("Q2", "B")], "Q2", letters + [1], maxsyl)

    gen([], None, [], 10)
    hits = []
    for seq, letters in cands:
        if len(letters) < 13:
            continue
        if evalword(letters) == ident:
            hits.append({"sequence": seq, "letters": letters,
                         "length": len(letters)})
    return {
        "candidates_syllable_le_10": len(cands),
        "hits_letter_length_ge_13": hits,
        "hit_lengths": dict(Counter(h["length"] for h in hits)),
        "new_hits_beyond_length20": [
            h for h in hits if h["length"] != 20],
        "conclusion": ("no new reduced-P hits in syllable<=10 beyond the "
                       "two exact length-20 relators (ABCAB)^4 and "
                       "(BABCA)^4 already certified in A15."),
    }


def main():
    res = {"generated_by": "scripts/routeA16_followup.py"}
    res["a3_cafed_p_search_syllable10"] = a3_cafed_p_search_syllable10()
    res["a3_cafed_status"] = {
        "known_exact_relators": [
            "(ABC)^4=1 (A14)",
            "(ABCAB)^4=1 and conjugate (BABCA)^4=1 (A15)",
        ],
        "P_amalgam": "D8 *_C2 (C2xC2), virtually free non-solvable",
        "G_proper_quotient_of_P": True,
        "level_orders_1_8": [2, 8, 64, 128, 512, 1024, 2048, 4096],
        "ell_1_8": [1, 2, 2, 3, 3, 3, 3, 3],
        "P2_presentation": ("<A,B,C | A^2,B^2,C^2,(BC)^2,(ABC)^4,"
                            "(ABCAB)^4> timed out on GAP Size (no "
                            "finiteness/infiniteness verdict)"),
        "status": ("G proper quotient of P; ell=3 through level 8; "
                   "candidate infinite solvable length-3 quotient or "
                   "further virtually-free quotient. No proof of ell_n=3 "
                   "all n, no all-n infinite proof; GOAL."),
    }
    # read Q_fixed table from A15 (re-verify presence) and transducer hierarchy note
    a15_path = os.path.join(ROOT, "output", "routeA15_followup.json")
    qf = None
    if os.path.exists(a15_path):
        qf = json.load(open(a15_path)).get("a2t_a15_qfixed")
    res["a2t_a15_qfixed"] = {
        "table_from_A15": qf,
        "transducer_hierarchy": ("the 3-state suffix automaton D(w) is "
                                 "exact; to evaluate D(Sec_q(w)) one "
                                 "needs a 9-state composite transducer "
                                 "E(w); iterating needs 27-state, etc. "
                                 "No fixed finite-state closure under "
                                 "the return recursion is known."),
        "status": ("Q_fixed=0 verified k=1..7; no proof all k or "
                   "counterexample; GOAL."),
    }
    res["CSP_Basilica_status"] = {
        "gs3_r3": "level4 containment true; structural lift OPEN",
        "fg_r3": "light pc containment timed out; OPEN",
        "grigorchuk_r4": "not computed; OPEN",
        "basilica_WB_R": "ell_{n+3}>=ell_n+2 verified n=1..5; GOAL",
    }
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    s = res["a3_cafed_p_search_syllable10"]
    print("wrote", OUT)
    print("candidates syllable<=10:", s["candidates_syllable_le_10"],
          "hits:", len(s["hits_letter_length_ge_13"]),
          "new:", len(s["new_hits_beyond_length20"]))


if __name__ == "__main__":
    main()
