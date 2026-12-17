#!/usr/bin/env python3
"""Route B14 section verification for R13 commuter words.

Uses the four length-13 outside words from routeB14_search_R13.json and checks
their commutator-with-X special sections through Dmax=40, plus direct
commutation in W_1..W_6.

Writes output/routeB14_R13_sections.json.  Very light.
"""
from __future__ import annotations
import json
import sys
import time
from functools import lru_cache
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import alt_gens, build_gens

INV = {0: 2, 2: 0, 1: 3, 3: 1}


def inv_word(w):
    return [INV[x] for x in reversed(w)]


def free_red(seq):
    st = []
    for x in seq:
        if st and INV[st[-1]] == x:
            st.pop()
        else:
            st.append(x)
    return tuple(st)


def main():
    search = json.loads((ROOT / "output/routeB14_search_R13.json").read_text())
    words = search["commuters_outside_XWVZ"]
    Dmax = 40
    a = {}
    b = {}
    ai = {}
    bi = {}
    for d in range(1, Dmax + 1):
        m = d + 4
        ad, bd = alt_gens(m)
        a[d] = list(ad)
        b[d] = list(bd)
        ia = [0] * m
        ib = [0] * m
        for i, v in enumerate(ad):
            ia[v] = i
        for i, v in enumerate(bd):
            ib[v] = i
        ai[d] = ia
        bi[d] = ib

    @lru_cache(maxsize=None)
    def act(d, li, pt):
        if d == 1:
            arr = (a[1], b[1], ai[1], bi[1])[li]
            return (arr[pt[0]],)
        low = pt[:-1]
        k = pt[-1]
        if li == 0:
            nlow = act(d - 1, 0, low)
            nk = a[d][k] if all(x == 0 for x in low) else k
        elif li == 1:
            nlow = act(d - 1, 1, low)
            nk = b[d][k]
        elif li == 2:
            nlow = act(d - 1, 2, low)
            nk = ai[d][k] if all(x == 0 for x in nlow) else k
        else:
            nlow = act(d - 1, 3, low)
            nk = bi[d][k]
        return nlow + (nk,)

    def eval_word(d, seq, pt):
        for li in reversed(seq):
            pt = act(d, li, pt)
        return pt

    def section_tokens(D, U, u):
        cur = u
        base = (0,) * (D - 1)
        rev = []
        for li in reversed(U):
            if li == 0:
                tok = 0 if cur == base else None
            elif li == 1:
                tok = 1
            elif li == 2:
                tok = 2 if act(D - 1, 2, cur) == base else None
            else:
                tok = 3
            if tok is not None:
                rev.append(tok)
            cur = act(D - 1, li, cur)
        return tuple(reversed(rev))

    out = {"source": "routeB14_R13_sections", "Dmax": Dmax, "words": []}
    t0 = time.time()
    for wi, w in enumerate(words):
        U = [0] + w + [2] + inv_word(w)
        baseline = None
        all_free = True
        all_stable = True
        counts = []
        for D in range(2, Dmax + 1):
            ll = D - 1
            base = (0,) * ll
            xit = act(ll, 0, base)
            special = set()
            for i, li in enumerate(U):
                if li in (0, 2):
                    target = base if li == 0 else xit
                    invs = [INV[x] for x in reversed(U[i + 1:])]
                    special.add(eval_word(ll, invs, target))
            schedules = []
            free_ok = True
            for u in special:
                toks = section_tokens(D, U, u)
                schedules.append(toks)
                if free_red(toks):
                    free_ok = False
            sched = tuple(sorted(schedules))
            if D == 6:
                baseline = sched
            stable = (D < 6 or sched == baseline)
            all_free = all_free and free_ok
            all_stable = all_stable and stable
            counts.append(len(special))
        comm_by_D = {}
        for D in range(1, 7):
            ms = {d: d + 4 for d in range(1, D + 1)}
            gx, gy = build_gens(D, ms)
            N = len(gx)
            dt = np.uint16 if N <= 65535 else np.uint32
            gs = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
            for g in list(gs):
                gs.append(np.argsort(g).astype(dt))
            po = np.arange(N, dtype=dt)
            for li in w:
                po = po[gs[li]]
            X = gs[0]
            comm_by_D[str(D)] = bool(np.array_equal(po[X], X[po]))
        out["words"].append(dict(
            index=wi, word=w,
            direct_commutes_X_by_D=comm_by_D,
            special_counts_D2_12=counts[:11],
            special_count_final=counts[-1],
            all_sections_free_trivial=all_free,
            all_schedules_stable_vs_D6=all_stable,
        ))
        print(wi, "free", all_free, "stable", all_stable,
              "counts", counts[:11], "comm", comm_by_D, flush=True)
    out["wall_s"] = round(time.time() - t0, 3)
    p = ROOT / "output/routeB14_R13_sections.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)


if __name__ == "__main__":
    main()
