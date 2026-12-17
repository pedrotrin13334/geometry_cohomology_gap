#!/usr/bin/env python3
"""Route B10 section-level verification of [X,W]=1 in W_D.

Uses recursive mixed-radix point actions on the alternating tower (no full
permutation arrays) to compute the local A_m,B_m section word of
U=[X,W]=X W X^-1 W^-1 at every potentially nonzero special input point.
If all section words freely reduce to empty and the top projection is
identity, then U is identity in W_D.

Writes output/routeB10_section_induction.json.  Very light.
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


def build_local(Dmax):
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
    return a, b, ai, bi


def main():
    Dmax = 30
    a, b, ai, bi = build_local(Dmax)

    @lru_cache(maxsize=None)
    def act(d, li, pt):
        """Apply generator letter li at tower level d to tuple pt."""
        if d == 1:
            arr = (a[1], b[1], ai[1], bi[1])[li]
            return (arr[pt[0]],)
        low = pt[:-1]
        k = pt[-1]
        if li == 0:  # X
            nlow = act(d - 1, 0, low)
            nk = a[d][k] if all(x == 0 for x in low) else k
        elif li == 1:  # Y
            nlow = act(d - 1, 1, low)
            nk = b[d][k]
        elif li == 2:  # Xi
            nlow = act(d - 1, 2, low)
            nk = ai[d][k] if all(x == 0 for x in nlow) else k
        else:  # Yi
            nlow = act(d - 1, 3, low)
            nk = bi[d][k]
        return nlow + (nk,)

    def eval_word(d, seq, pt):
        # Word g1...gL composes as g1 o ... o gL; point application is
        # rightmost first.
        for li in reversed(seq):
            pt = act(d, li, pt)
        return pt

    def local_token(d, li, cur, base):
        """Token (0=A,1=B,2=Ai,3=Bi) of generator li at input cur."""
        if li == 0:
            return 0 if cur == base else None
        if li == 1:
            return 1
        if li == 2:
            nxt = act(d - 1, 2, cur)
            return 2 if nxt == base else None
        return 3

    def section_tokens(d, seq, u):
        # d is full level; lower action level is d-1; u length d-1.
        cur = u
        rev_tokens = []
        for li in reversed(seq):
            tok = local_token(d, li, cur, (0,) * (d - 1))
            if tok is not None:
                rev_tokens.append(tok)
            cur = act(d - 1, li, cur)
        return tuple(reversed(rev_tokens)), cur

    out = {"source": "routeB10_section_induction", "U_word": U, "Dmax": Dmax,
           "depths": []}
    t0 = time.time()
    for D in range(2, Dmax + 1):
        lower_level = D - 1
        base = (0,) * lower_level
        # target for Xi nontrivial section is X_lower(base).
        xi_target = act(lower_level, 0, base)
        special = set()
        for i, li in enumerate(U):
            if li not in (0, 2):
                continue
            target = base if li == 0 else xi_target
            # preimage under suffix U[i+1:] (composition q); inverse word is
            # reverse-inverse sequence in composition order.
            inv_suffix = [INV[x] for x in reversed(U[i + 1:])]
            cand = eval_word(lower_level, inv_suffix, target)
            special.add(cand)
        # Evaluate sections at all special points.
        bad = []
        schedules = []
        for u in special:
            toks, end = section_tokens(D, U, u)
            schedules.append(toks)
            red = free_red(toks)
            if red:
                bad.append((u, red))
        schedule_multiset = tuple(sorted(schedules))
        # Generic point (not in special) has only B tokens; verify.
        generic = tuple([1] * lower_level)
        if generic in special:
            generic = tuple([2] * lower_level)
        toks_g, _ = section_tokens(D, U, generic)
        red_g = free_red(toks_g)
        # Top projection identity in lower group: evaluate U on several points?
        # In fact U commutes in lower by induction; verify top action on base
        # and a few points only as a diagnostic (full top identity follows by
        # prior depth check in exact permutations for D<=6; for larger D we
        # record endpoint checks on special/generic points).
        top_ok_samples = all(
            section_tokens(D, U, u)[1] == u
            for u in list(special)[:8] + [generic]
            if isinstance(u, tuple) and len(u) == lower_level
        )
        if D == 4:
            baseline_schedule = schedule_multiset
        stable = (D < 4 or schedule_multiset == baseline_schedule)
        out["depths"].append(dict(
            D=D, num_special_points=len(special),
            all_special_sections_free_trivial=(len(bad) == 0),
            generic_section_free_trivial=(len(red_g) == 0),
            top_endpoint_samples_ok=top_ok_samples,
            bad_count=len(bad),
            bad_sample=bad[:3],
            schedule_stable_vs_D4=stable,
            schedules=[list(s) for s in schedule_multiset] if D in (3, 4, 5) else None,
        ))
        print("D", D, "special", len(special), "bad", len(bad),
              "topok", top_ok_samples, flush=True)

    out["all_sections_free_trivial_to_Dmax"] = all(
        rec["all_special_sections_free_trivial"]
        and rec["generic_section_free_trivial"]
        and rec["top_endpoint_samples_ok"]
        for rec in out["depths"]
    )
    out["all_token_schedules_stable_from_D4_to_Dmax"] = all(
        rec["schedule_stable_vs_D4"] for rec in out["depths"] if rec["D"] >= 4
    )
    out["wall_s"] = round(time.time() - t0, 3)
    p = ROOT / "output/routeB10_section_induction.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("all ok", out["all_sections_free_trivial_to_Dmax"],
          "wrote", p, "wall", out["wall_s"])


if __name__ == "__main__":
    main()
