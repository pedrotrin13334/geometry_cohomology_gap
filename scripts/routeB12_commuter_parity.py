#!/usr/bin/env python3
"""Route B12 explicit depth-rule verification for V and Z commuters.

Constructs the special suffix-preimage point families for
  V=[1,1,0,3,3,2,3,3,2,1,1]  (length 11)
  Z=[1,1,0,0,3,3,2,3,3,0,1,1] (length 12)
explicitly for every depth D<=100 and compares with the actual suffix
preimages under [X,word].  Also checks all local token sections freely reduce
and schedules are stable.

Writes output/routeB12_commuter_parity.json.  Very light.
"""
from __future__ import annotations
import json
import sys
import time
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import alt_gens

INV = {0: 2, 2: 0, 1: 3, 3: 1}
WORDS = {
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


def v_families(D):
    n = D - 1
    if n == 1:
        return [(0,), (1,), (3,), (4,)]
    f0 = tuple([0] * n)
    f1 = tuple([1] * n)
    f2 = tuple(3 if j % 2 == 0 else 1 for j in range(n))  # 1-based odd ->3
    f3 = tuple([4, 4] + [j + 3 for j in range(2, n)])  # pos j+1>=3 -> (j+1)+2
    return [f0, f1, f2, f3]


def z_families(D):
    n = D - 1
    if n == 1:
        return [(0,), (1,), (3,), (4,)]
    f0 = tuple([0] * n)
    f1 = tuple([1] * n)
    f2 = tuple(3 if j % 2 == 0 else 1 for j in range(n))
    f4 = tuple(4 if j == 0 else (1 if j % 2 == 1 else 3) for j in range(n))
    arr3 = [3, 4]
    for j in range(2, n):  # 1-based position j+1>=3
        pos = j + 1
        arr3.append(1 if pos % 2 == 0 else pos + 3)
    f3 = tuple(arr3)
    return [f0, f1, f2, f3, f4]


def main():
    Dmax = 100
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

    out = {"source": "routeB12_commuter_parity", "Dmax": Dmax, "words": {}}
    t0 = time.time()
    for name, w in WORDS.items():
        U = [0] + w + [2] + inv_word(w)
        all_match = True
        all_free = True
        all_stable = True
        baseline = None
        selected = []
        for D in range(2, Dmax + 1):
            ll = D - 1
            base = (0,) * ll
            xit = act(ll, 0, base)
            actual = set()
            for i, li in enumerate(U):
                if li in (0, 2):
                    target = base if li == 0 else xit
                    invsuffix = [INV[x] for x in reversed(U[i + 1:])]
                    actual.add(eval_word(ll, invsuffix, target))
            constructed = set(v_families(D) if name == "V" else z_families(D))
            match = (actual == constructed)
            all_match = all_match and match
            schedules = []
            free_ok = True
            for u in constructed:
                toks = section_tokens(D, U, u)
                schedules.append(toks)
                if free_red(toks):
                    free_ok = False
            all_free = all_free and free_ok
            if D == 5:
                baseline = tuple(sorted(schedules))
            stable = (D < 5 or tuple(sorted(schedules)) == baseline)
            all_stable = all_stable and stable
            if D in (2, 3, 4, 5, 10, 30, 60, 100):
                selected.append(dict(
                    D=D, count=len(constructed), match=match,
                    free=free_ok, stable=stable,
                ))
        out["words"][name] = dict(
            word=w, length=len(w),
            all_points_match=all_match,
            all_sections_free_trivial=all_free,
            all_schedules_stable_vs_D5=all_stable,
            selected=selected,
        )
        print(name, "match", all_match, "free", all_free,
              "stable", all_stable, flush=True)
    out["wall_s"] = round(time.time() - t0, 3)
    p = ROOT / "output/routeB12_commuter_parity.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)


if __name__ == "__main__":
    main()
