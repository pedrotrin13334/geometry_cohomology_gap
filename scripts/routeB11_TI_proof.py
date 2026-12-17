#!/usr/bin/env python3
"""Route B11 TI parity-induction verification through D=100.

Explicit five-family special-point construction:
  base at D=3: (1,1),(3,0),(3,1),(4,1),(4,5).
  At depth D>=4 append the coordinate at local degree m=D+3:
    m even: append 1 to all five families;
    m odd : append (1, m-1, 0, m-1, 0) to families 0..4.
Verifies this equals the suffix-preimage special set and that all token
schedules freely cancel and stabilize against D=4, through D=100.

Writes output/routeB11_TI_proof.json.  Very light.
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

W = [3, 3, 0, 1, 0, 3, 0, 1, 0, 1]
INV = {0: 2, 2: 0, 1: 3, 3: 1}
U = [0] + W + [2] + [INV[x] for x in reversed(W)]


def free_red(seq):
    st = []
    for x in seq:
        if st and INV[st[-1]] == x:
            st.pop()
        else:
            st.append(x)
    return tuple(st)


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

    def section_tokens(D, u):
        cur = u
        base = (0,) * (D - 1)
        rev_tokens = []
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
                rev_tokens.append(tok)
            cur = act(D - 1, li, cur)
        return tuple(reversed(rev_tokens)), cur

    # Explicit five families.
    families = [(1, 1), (3, 0), (3, 1), (4, 1), (4, 5)]
    constructed = {3: list(families)}
    for D in range(4, Dmax + 1):
        m = D + 3  # local degree of the newly appended coordinate (level D-1)
        if m % 2 == 0:
            digits = [1, 1, 1, 1, 1]
        else:
            digits = [1, m - 1, 0, m - 1, 0]
        families = [p + (digits[i],) for i, p in enumerate(families)]
        constructed[D] = list(families)

    rows = []
    baseline_sched = None
    all_match = True
    all_free = True
    all_stable = True
    t0 = time.time()
    for D in range(3, Dmax + 1):
        ll = D - 1
        base = (0,) * ll
        xi_target = act(ll, 0, base)
        actual = set()
        for i, li in enumerate(U):
            if li not in (0, 2):
                continue
            target = base if li == 0 else xi_target
            inv_suffix = [INV[x] for x in reversed(U[i + 1:])]
            actual.add(eval_word(ll, inv_suffix, target))
        con = set(constructed[D])
        match = (actual == con)
        all_match = all_match and match
        schedules = []
        free_ok = True
        for u in con:
            toks, end = section_tokens(D, u)
            schedules.append(toks)
            if free_red(toks):
                free_ok = False
        if D == 4:
            baseline_sched = tuple(sorted(schedules))
        stable = (D < 4 or tuple(sorted(schedules)) == baseline_sched)
        all_free = all_free and free_ok
        all_stable = all_stable and stable
        rows.append(dict(
            D=D, local_degree_appended=(D + 3 if D >= 4 else None),
            actual_special_count=len(actual),
            constructed_matches_actual=match,
            sections_free_trivial=free_ok,
            schedule_stable_vs_D4=stable,
        ))
        if D <= 10 or D in (20, 50, 100):
            print("D", D, rows[-1], flush=True)

    out = dict(
        source="routeB11_TI_proof",
        Dmax=Dmax,
        parity_rule=(
            "m even -> append 1 to all five families; "
            "m odd -> append (1,m-1,0,m-1,0)"),
        all_constructed_points_match_actual_suffix_preimages=all_match,
        all_sections_free_trivial=all_free,
        all_token_schedules_stable_vs_D4=all_stable,
        selected_rows=[r for r in rows if r["D"] in (3, 4, 5, 6, 10, 20, 50, 100)],
        wall_s=round(time.time() - t0, 3),
    )
    p = ROOT / "output/routeB11_TI_proof.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p, "all_match", all_match, "free", all_free,
          "stable", all_stable, "wall", out["wall_s"])


if __name__ == "__main__":
    main()
