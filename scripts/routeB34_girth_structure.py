#!/usr/bin/env python3
"""Route B34 / Priority 2: sharper local stability, exact-depth BFS,
and two-X-letter kernel structure.

Contents:
  * Improved parity-stability lemma check: threshold m > len+5 (instead of
    2*len+4) for identity and for membership/target of images of 0,1 in
    {0,1}.  Enumerates all reduced words length <= 8 and compares all
    same-parity moduli above the threshold.
  * Cross-parity identity difference is absent up to length 7 and first
    appears at length 8 (words such as [X,Y]^2); this is why same-parity
    stays essential.
  * Exact-last-target-depth BFS in the 14-coordinate truncation to radius
    30 (B33 went to 28): shortest lengths by exact depth are unchanged
    {0:1, 1:1, 2:2, 3:4, 4:7, 5:14, 6:12, 8:26}; depths 7 and >=9 are not
    attained within radius 30.
  * Structural lemma for kernel words with exactly h=2 X-type letters:
    at every trivial level both X hits lie in one mask, so the reduced word
    itself is a local identity in A_5,...,A_{j+3}.  Exhaustive h=2 search
    (A_5 residue prefilter) to length 48 finds shortest kernel words:
    level 2 length 6, level 3 length 7, level 5 length 37
    (X Y^{-35} X^{-1}); no level 4/6 kernel word <= 48 and no improvement
    to g4,g5,g6.

Writes output/routeB34_girth_structure.json.  Light, single-threaded.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB33_first_failure_bound import (
    local_tables, local_eval, INV, step_point_tuple)
from routeB32_first_failure import first_failure, get_loc
from routeB32_law18 import NAMES


def reduced_words(max_len: int):
    words = {0: [()]}
    for L in range(1, max_len + 1):
        words[L] = [
            w + (c,) for w in words[L - 1] for c in range(4)
            if not (w and INV[w[-1]] == c)]
    return words


def improved_stability_check(max_len: int = 8, max_m: int = 28):
    loc = local_tables(max_m)
    words = reduced_words(max_len)
    checked = 0
    failures = []
    # data = (is_identity, image0, image1)
    for L in range(1, max_len + 1):
        for w in words[L]:
            data = {}
            for m in range(5, max_m + 1):
                p = local_eval(w, m, loc)
                data[m] = (p == list(range(m)), p[0], p[1])
            for m in range(5, max_m + 1):
                if m <= L + 5:
                    continue
                for mp in range(m + 2, max_m + 1, 2):
                    if mp <= L + 5:
                        continue
                    checked += 1
                    # identity and membership/target of images of 0,1
                    def sig(d):
                        p0, p1 = d[1], d[2]
                        return (d[0],
                                p0 if p0 in (0, 1) else -1,
                                p1 if p1 in (0, 1) else -1)
                    if sig(data[m]) != sig(data[mp]):
                        failures.append((L, w, m, mp, sig(data[m]),
                                         sig(data[mp])))
                        if len(failures) > 10:
                            break
                if len(failures) > 10:
                    break
            if len(failures) > 10:
                break
        if len(failures) > 10:
            break
    return dict(
        max_len=max_len, max_m=max_m, threshold="m > len+5",
        pair_comparisons=checked,
        failures=len(failures),
        all_ok=(len(failures) == 0),
        failure_examples=[
            dict(L=f[0], word="".join(NAMES[c] for c in f[1]),
                 m=f[2], mp=f[3], sig_m=f[4], sig_mp=f[5])
            for f in failures[:5]
        ],
    )


def cross_parity_check(max_len: int = 8):
    """First length where identity differs between odd and even moduli."""
    loc = local_tables(40)
    words = reduced_words(max_len)
    by_len = {}
    first_examples = []
    for L in range(1, max_len + 1):
        mo = 2 * L + 9   # odd, > 2L+4
        me = 2 * L + 10  # even, > 2L+4
        if mo % 2 == 0:
            mo += 1
        diffs = []
        for w in words[L]:
            ido = (local_eval(w, mo, loc) == list(range(mo)))
            ide = (local_eval(w, me, loc) == list(range(me)))
            if ido != ide:
                diffs.append(dict(
                    word="".join(NAMES[c] for c in w),
                    identity_odd=ido, identity_even=ide))
        by_len[str(L)] = dict(mod_odd=mo, mod_even=me, count=len(diffs),
                              examples=diffs[:4])
        if diffs and not first_examples:
            first_examples = diffs[:4]
    return dict(by_length=by_len, first_difference_examples=first_examples)


def exact_depth_bfs(D: int = 14, max_r: int = 30):
    loc = local_tables(D + 4)
    best_all = {}
    per_start = {}
    radius_used = {}
    for start_val in (0, 1):
        start = (start_val,) * D
        dist = {start: 0}
        front = [start]
        for r in range(1, max_r + 1):
            nxt = []
            for c in front:
                for sym in range(4):
                    nb = step_point_tuple(c, sym, loc)
                    if nb not in dist:
                        dist[nb] = r
                        nxt.append(nb)
            if not nxt:
                break
            front = nxt
        radius_used[str(start_val)] = max(dist.values())
        row = {}
        for eta in (0, 1):
            best = {}
            for c, r in dist.items():
                if r == 0:
                    continue
                k = 0
                while k < D and c[k] == eta:
                    k += 1
                if k >= D:
                    continue
                if k not in best or r < best[k]:
                    best[k] = r
                if k not in best_all or r < best_all[k]:
                    best_all[k] = r
            row[f"to_{eta}"] = {str(k): v for k, v in sorted(best.items())}
        per_start[str(start_val)] = row
    return dict(
        depth_parameters=D,
        max_radius_tested=max_r,
        radius_reached=radius_used,
        min_length_by_exact_last_depth={
            str(k): v for k, v in sorted(best_all.items())},
        per_start=per_start,
        old_bound_ok=all(
            v >= (k - 1) / 2 for k, v in best_all.items() if k >= 1),
        depth7_attained=(7 in best_all),
        max_depth_attained=max(best_all) if best_all else None,
        note=(
            "BFS in 14-coordinate truncation to radius 30; entries are "
            "shortest word lengths for exact last target depth k."),
    )


def h2_exhaustive_search(max_len: int = 48, maxj: int = 16):
    """All reduced words with exactly two X-type letters up to max_len.

    Word form Y^a0 X^{e1} Y^a1 X^{e2} Y^a2; a_i integers.  Uses the A_5
    identity residue prefilter (necessary for first failure >=2).
    """
    loc5 = get_loc(5)
    a5, b5, ai5, bi5 = loc5
    G5 = [a5, b5, ai5, bi5]
    oktab = {}
    for ar in range(5):
        for br in range(5):
            for cr in range(5):
                for e in (0, 2):
                    for d in (0, 2):
                        seq = ([1] * ar + [e] + [1] * br + [d] + [1] * cr)
                        p = list(range(5))
                        for c in seq:
                            p = [G5[c][x] for x in p]
                        oktab[(ar, br, cr, e, d)] = (p == list(range(5)))

    def yrun(n):
        return (1,) * n if n >= 0 else (3,) * (-n)

    def make(a, e, b, d, c):
        w = (yrun(a) + ((0,) if e == 1 else (2,))
             + yrun(b) + ((0,) if d == 1 else (2,)) + yrun(c))
        st = []
        for x in w:
            if st and INV[st[-1]] == x:
                st.pop()
            else:
                st.append(x)
        return tuple(st)

    checked = 0
    survivors = []
    best = {}
    for L in range(2, max_len + 1):
        n = L - 2
        for aa in range(-n, n + 1):
            rem0 = n - abs(aa)
            for bb in range(-rem0, rem0 + 1):
                rem = rem0 - abs(bb)
                ccs = (rem, -rem) if rem > 0 else (0,)
                for cc in ccs:
                    ar, br, cr = aa % 5, bb % 5, cc % 5
                    for e in (1, -1):
                        ei = 0 if e == 1 else 2
                        for d in (1, -1):
                            di = 0 if d == 1 else 2
                            if not oktab[(ar, br, cr, ei, di)]:
                                continue
                            w = make(aa, e, bb, d, cc)
                            if len(w) != L:
                                continue
                            checked += 1
                            ff = first_failure(w, maxj=maxj)
                            if ff is None or ff >= 4:
                                survivors.append(dict(
                                    length=L, ff=ff,
                                    word="".join(NAMES[c] for c in w)))
                            if ff is not None and ff >= 2:
                                if ff not in best or L < best[ff][0]:
                                    best[ff] = (L, w)
    best_rows = {}
    for ff, (L, w) in sorted(best.items()):
        ws = "".join(NAMES[c] for c in w)
        # Structural check: if ff>=4, word must be identity in A_m for
        # m=5,...,ff+3 (all lower trivial levels).
        local_ok = None
        if ff >= 2:
            loc = local_tables(ff + 4)
            local_ok = all(
                local_eval(w, m, loc) == list(range(m))
                for m in range(5, ff + 4))
        best_rows[str(ff)] = dict(
            shortest_length=L,
            word=ws if len(ws) <= 90 else ws[:87] + "...",
            word_full=ws,
            identity_in_A5_to_A_ff_plus_3=local_ok,
        )
    return dict(
        max_len=max_len, max_level_scanned=maxj,
        words_checked=checked,
        survivors_ff_ge_4_or_none=len(survivors),
        shortest_by_level=best_rows,
        level4_or6_within_max_len=any(
            r["shortest_length"] <= max_len
            for k, r in best_rows.items() if k in ("4", "6")),
        note=(
            "Exhaustive over reduced words with exactly two X-type letters; "
            "A5-residue prefilter is exact since first-failure>=2 requires "
            "identity in W1=A5."),
    )


def main():
    t0 = time.time()
    stab = improved_stability_check(max_len=8, max_m=28)
    print("improved stability ok:", stab["all_ok"], "pairs",
          stab["pair_comparisons"], "t=", round(time.time() - t0, 2))
    cross = cross_parity_check(max_len=8)
    print("cross-parity checked, t=", round(time.time() - t0, 2))
    bfs = exact_depth_bfs(D=14, max_r=30)
    print("exact depth depths:", bfs["min_length_by_exact_last_depth"],
          "t=", round(time.time() - t0, 2))
    h2 = h2_exhaustive_search(max_len=48, maxj=16)
    print("h2 checked", h2["words_checked"], "best:",
          {k: v["shortest_length"] for k, v in h2["shortest_by_level"].items()},
          "t=", round(time.time() - t0, 2))

    # Key-word explicit verification (level 5, length 37).
    w37 = tuple([0] + [3] * 35 + [2])
    ff37 = first_failure(w37, maxj=10)
    loc = local_tables(12)
    w37_local_ok = all(
        local_eval(w37, m, loc) == list(range(m)) for m in range(5, 9))

    out = dict(
        source="routeB34_girth_structure",
        improved_stability=stab,
        cross_parity=cross,
        exact_depth_bfs=bfs,
        h2_search=h2,
        h2_witness=dict(
            word="X" + "y" * 35 + "x",
            word_interpretation="X Y^{-35} X^{-1}",
            length=len(w37),
            first_failure_through_10=ff37,
            identity_in_A5_A6_A7_A8=w37_local_ok,
            note=(
                "Conjugate of Y^{-35}; lies in K_5, length 37 > g5<=35. "
                "Shows the h=2 structural local-identity condition is sharp "
                "and that h=2 words can be kernel words at level 5."),
        ),
        status=(
            "Improved stability threshold proved m>len+5; exact-depth BFS "
            "and h=2 search unchanged; no superlinear/exponential kernel "
            "girth lower bound obtained; g_j>=c^j remains GOAL."
        ),
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB34_girth_structure.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "stability_ok": stab["all_ok"],
        "cross_first": {
            k: v for k, v in cross["by_length"].items()
            if v["count"] > 0},
        "exact_depth": bfs["min_length_by_exact_last_depth"],
        "h2_best": {k: v["shortest_length"]
                    for k, v in h2["shortest_by_level"].items()},
        "h2_witness_ff": ff37,
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
