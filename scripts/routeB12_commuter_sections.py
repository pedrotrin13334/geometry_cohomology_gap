#!/usr/bin/env python3
"""Route B12 section verification for universal commuter candidates V, Z.

For each word w, form U=[X,w]=X w X^-1 w^-1 and compute suffix-preimage
special points and local section token words using recursive mixed-radix
point actions on W_D, for D up to Dmax.  Checks whether all special sections
freely reduce to empty and whether schedules stabilize with depth.

Words:
  W=[3,3,0,1,0,3,0,1,0,1]      (length 10, baseline)
  V=[1,1,0,3,3,2,3,3,2,1,1]    (length 11)
  Z=[1,1,0,0,3,3,2,3,3,0,1,1]  (length 12)
Also checks direct permutation commutation in W_1..W_6.

Writes output/routeB12_commuter_sections.json.  Very light.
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
WORDS = {
    "W": [3, 3, 0, 1, 0, 3, 0, 1, 0, 1],
    "V": [1, 1, 0, 3, 3, 2, 3, 3, 2, 1, 1],
    "Z": [1, 1, 0, 0, 3, 3, 2, 3, 3, 0, 1, 1],
}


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
    Dmax = 60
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
        return tuple(reversed(rev)), cur

    out = {"source": "routeB12_commuter_sections", "Dmax": Dmax, "words": {}}
    t0 = time.time()
    for name, w in WORDS.items():
        U = [0] + w + [2] + inv_word(w)
        rows = []
        baseline = None
        all_free = True
        all_stable = True
        counts_stable = True
        prev_count = None
        for D in range(2, Dmax + 1):
            ll = D - 1
            base = (0,) * ll
            xi_target = act(ll, 0, base)
            special = set()
            for i, li in enumerate(U):
                if li in (0, 2):
                    target = base if li == 0 else xi_target
                    invsuffix = [INV[x] for x in reversed(U[i + 1:])]
                    special.add(eval_word(ll, invsuffix, target))
            schedules = []
            free_ok = True
            for u in special:
                toks, _ = section_tokens(D, U, u)
                schedules.append(toks)
                if free_red(toks):
                    free_ok = False
            # Stabilization is expected once depth exceeds word interaction size.
            sched = tuple(sorted(schedules))
            if D == 5:
                baseline = sched
            stable = (D < 5 or sched == baseline)
            if prev_count is not None and D >= 4 and len(special) != prev_count:
                counts_stable = False
            prev_count = len(special)
            all_free = all_free and free_ok
            all_stable = all_stable and stable
            rows.append(dict(D=D, special_count=len(special),
                             free_ok=free_ok, stable_vs_D5=stable))
        # direct permutation commutation D=1..6
        comm_by_D = {}
        for D in range(1, 7):
            ms = {d: d + 4 for d in range(1, D + 1)}
            gx, gy = build_gens(D, ms)
            N = len(gx)
            dt = np.uint16 if N <= 65535 else np.uint32
            gens = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
            for g in list(gens):
                gens.append(np.argsort(g).astype(dt))
            ident = np.arange(N, dtype=dt)
            p = ident.copy()
            for li in w:
                p = p[gens[li]]
            X = gens[0]
            comm_by_D[str(D)] = bool(np.array_equal(p[X], X[p]))
        out["words"][name] = dict(
            word=w, length=len(w), commutator_word=U,
            direct_commutes_X_by_D=comm_by_D,
            special_counts_D2_10=[r["special_count"] for r in rows[:9]],
            special_count_final=rows[-1]["special_count"],
            all_sections_free_trivial=all_free,
            all_schedules_stable_vs_D5=all_stable,
            special_counts_stable_D4_on=counts_stable,
            selected_rows=[r for r in rows if r["D"] in (2, 3, 4, 5, 10, 30, 60)],
        )
        print(name, "free", all_free, "stable", all_stable,
              "counts_stable", counts_stable,
              "special", out["words"][name]["special_counts_D2_10"],
              "comm", comm_by_D, flush=True)

    out["wall_s"] = round(time.time() - t0, 3)
    p = ROOT / "output/routeB12_commuter_sections.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)


if __name__ == "__main__":
    main()
