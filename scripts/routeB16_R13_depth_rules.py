#!/usr/bin/env python3
"""Route B16 explicit depth rules for the four R13 commuter words.

Three rule sets cover u0, u1/u2, u3.  Verifies through D=100 that the
constructed special sets match actual suffix preimages, sections freely
cancel, and schedules stabilize.

Writes output/routeB16_R13_depth_rules.json.  Very light.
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


def set_A(n):
    def seq_pos(pos, p1, p2, odd_ge3, even_ge4):
        if pos == 1:
            return p1
        if pos == 2:
            return p2
        return odd_ge3 if pos % 2 == 1 else even_ge4
    return [
        tuple(0 if j == 0 else (1 if (j + 1) % 2 == 0 else 2) for j in range(n)),
        tuple([1] * n),
        tuple(2 if (j + 1) % 2 == 1 else 1 for j in range(n)),
        tuple(seq_pos(j + 1, 3, 3, 2, 3) for j in range(n)),
        tuple(seq_pos(j + 1, 3, 4, 2, 3) for j in range(n)),
        tuple(seq_pos(j + 1, 4, 2, 1, 2) for j in range(n)),
        tuple(seq_pos(j + 1, 4, 3, 2, 3) for j in range(n)),
        tuple(
            [4, 3, 4, 3][j] if j < 4 else (2 if (j + 1) % 2 == 1 else 3)
            for j in range(n)
        ),
    ]


def set_B(n):
    return [
        tuple([1] * n),
        tuple(1 if (j + 1) % 2 == 1 else 2 for j in range(n)),
        tuple(2 if j == 0 else (2 if j == 1 else (1 if (j + 1) % 2 == 1 else 2))
              for j in range(n)),
        tuple(3 if (j + 1) % 2 == 1 else 1 for j in range(n)),
        tuple(3 if j < 2 else (2 if j == 2 else (2 if (j + 1) % 2 == 1 else 1))
              for j in range(n)),
        tuple(3 if j == 0 else (4 if j == 1 else (3 if (j + 1) % 2 == 1 else 1))
              for j in range(n)),
        tuple(4 if j == 0 else (1 if j == 1 else (3 if (j + 1) % 2 == 1 else 1))
              for j in range(n)),
        tuple(4 if j < 2 else (3 if (j + 1) % 2 == 1 else 1) for j in range(n)),
    ]


def set_D(n):
    return [
        tuple(0 if j == 0 else (1 if (j + 1) % 2 == 0 else 2) for j in range(n)),
        tuple([1] * n),
        tuple(2 if (j + 1) % 2 == 1 else 1 for j in range(n)),
        tuple(3 if (j + 1) % 2 == 1 else 1 for j in range(n)),
        tuple(3 if j == 0 else (4 if j == 1 else (3 if (j + 1) % 2 == 1 else 1))
              for j in range(n)),
        tuple(4 if j == 0 else (1 if j == 1 else (3 if (j + 1) % 2 == 1 else 1))
              for j in range(n)),
        tuple(
            [4, 1, 4, 1][j] if j < 4 else (3 if (j + 1) % 2 == 1 else 1)
            for j in range(n)
        ),
        tuple(4 if j < 2 else (2 if j == 2 else (2 if (j + 1) % 2 == 1 else 1))
              for j in range(n)),
    ]


def set_C(n):
    return [
        tuple([1] * n),
        tuple(1 if (j + 1) % 2 == 1 else 2 for j in range(n)),
        tuple(2 if j < 2 else (1 if (j + 1) % 2 == 1 else 2) for j in range(n)),
        tuple(3 if j == 0 else (1 if j == 1 else (2 if (j + 1) % 2 == 1 else 3))
              for j in range(n)),
        tuple(3 if j == 0 else (2 if j == 1 else (1 if (j + 1) % 2 == 1 else 2))
              for j in range(n)),
        tuple(3 if j == 0 else (4 if j == 1 else (2 if (j + 1) % 2 == 1 else 3))
              for j in range(n)),
        tuple(4 if j == 0 else (3 if j == 1 else (2 if (j + 1) % 2 == 1 else 3))
              for j in range(n)),
        tuple(4 if j < 2 else (2 if (j + 1) % 2 == 1 else 3) for j in range(n)),
    ]


def main():
    ws = json.loads((ROOT / "output/routeB14_search_R13.json").read_text())[
        "commuters_outside_XWVZ"]
    # Distinct periodic rule sets for all four R13 words.
    rule_for_index = {0: set_A, 1: set_D, 2: set_B, 3: set_C}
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

    out = {"source": "routeB16_R13_depth_rules", "Dmax": Dmax, "words": []}
    t0 = time.time()
    for wi, w in enumerate(ws):
        U = [0] + w + [2] + inv_word(w)
        rule = rule_for_index[wi]
        all_match = True
        all_free = True
        all_stable = True
        baseline = None
        for D in range(4, Dmax + 1):
            n = D - 1
            base = (0,) * n
            xit = act(n, 0, base)
            actual = set()
            for i, li in enumerate(U):
                if li in (0, 2):
                    target = base if li == 0 else xit
                    invs = [INV[x] for x in reversed(U[i + 1:])]
                    actual.add(eval_word(n, invs, target))
            constructed = set(rule(n))
            all_match = all_match and (actual == constructed)
            schedules = []
            free_ok = True
            for u in constructed:
                toks = section_tokens(D, U, u)
                schedules.append(toks)
                if free_red(toks):
                    free_ok = False
            all_free = all_free and free_ok
            if D == 6:
                baseline = tuple(sorted(schedules))
            if D >= 6:
                all_stable = all_stable and (tuple(sorted(schedules)) == baseline)
        out["words"].append(dict(
            index=wi, word=w, rule=("A" if wi == 0 else
                                    ("D" if wi == 1 else
                                     ("B" if wi == 2 else "C"))),
            all_points_match_D4_100=all_match,
            all_sections_free_D4_100=all_free,
            all_schedules_stable_vs_D6=all_stable,
        ))
        print("word", wi, out["words"][-1], flush=True)
    out["all_ok"] = all(
        w["all_points_match_D4_100"]
        and w["all_sections_free_D4_100"]
        and w["all_schedules_stable_vs_D6"]
        for w in out["words"])
    out["wall_s"] = round(time.time() - t0, 3)
    p = ROOT / "output/routeB16_R13_depth_rules.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p, "all_ok", out["all_ok"])


if __name__ == "__main__":
    main()
