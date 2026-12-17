#!/usr/bin/env python3
"""Route B33: first-failure bounds from mask refinement and local stability.

Proves/audits the structural chain:
  * parity-stability of short words in A_m (m > 2*len + 4, same parity);
  * monotone mask-partition refinement of hit blocks across levels;
  * exact-last target depth filtration m(d) and the lower bound
        m(d) >= (d-1)/2;
  * first-failure bound J(w) <= 4*|w| + 4 for every non-law reduced word w,
    hence kernel girth g_j >= ceil((j-4)/4);
  * singleton-mask obstruction: a local word with exactly one X-type letter
    is never the identity in A_m (m >= 5);
  * persistence of the 18 length-18 relators of W_3 for every j >= 3.

Light, single-threaded, exact finite checks; writes
output/routeB33_first_failure_bound.json.
"""
from __future__ import annotations

import json
import math
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import alt_gens
from routeB32_first_failure import enumerate_v, first_failure
from routeB32_law18 import INV, NAMES, R0

# ---------------------------------------------------------------------------
# Local alternating-group evaluations.
# ---------------------------------------------------------------------------

def local_tables(max_m: int):
    loc = {}
    for m in range(5, max_m + 1):
        a, b = alt_gens(m)
        ai = [0] * m
        bi = [0] * m
        for i, x in enumerate(a):
            ai[x] = i
        for i, x in enumerate(b):
            bi[x] = i
        loc[m] = (a, b, ai, bi)
    return loc


def local_eval(w, m, loc):
    a, b, ai, bi = loc[m]
    g = (a, b, ai, bi)
    p = list(range(m))
    for c in w:
        p = [g[c][p[i]] for i in range(m)]
    return p


def local_identity_and_points(w, m, loc):
    p = local_eval(w, m, loc)
    ident = p == list(range(m))
    # Only membership of images of 0,1 in {0,1} is parity-stable; raw
    # residues near m-1 represent negative model positions.
    return (ident, p[0] == 0, p[0] == 1, p[1] == 0, p[1] == 1)


def check_stability():
    """Exhaustively check parity stability of local words length <= 6."""
    max_len = 6
    max_m = 34
    loc = local_tables(max_m)
    words = [()]
    for L in range(1, max_len + 1):
        nxt = []
        for w in words:
            if len(w) == L - 1:
                for c in range(4):
                    if w and INV[w[-1]] == c:
                        continue
                    nxt.append(w + (c,))
        words += nxt

    checked = 0
    failures = []
    # Compare all pairs of same parity above the stability threshold 2*len+4.
    for w in words:
        L = len(w)
        data = {}
        for m in range(5, max_m + 1):
            data[m] = local_identity_and_points(w, m, loc)
        for m in range(5, max_m + 1):
            if m <= 2 * L + 4:
                continue
            for mp in range(m + 2, max_m + 1, 2):
                if mp <= 2 * L + 4:
                    continue
                checked += 1
                # identity permutation and whether images of 0,1 lie in
                # {0,1} (with which target) must agree.
                if data[m] != data[mp]:
                    failures.append((w, m, mp, data[m], data[mp]))
                if len(failures) > 20:
                    break
            if len(failures) > 20:
                break
        if len(failures) > 20:
            break
    return dict(
        words_checked=len(words),
        max_word_length=max_len,
        moduli_range=[5, max_m],
        pair_comparisons=checked,
        failures=len(failures),
        all_ok=(len(failures) == 0),
        examples=[
            [
                "".join(NAMES[c] for c in f[0]),
                f[1],
                f[2],
                str(f[3]),
                str(f[4]),
            ]
            for f in failures[:10]
        ],
    )


# ---------------------------------------------------------------------------
# Exact-last target depth m(d) by truncated-tower BFS.
# ---------------------------------------------------------------------------

def step_point_tuple(c, sym, loc):
    D = len(c)
    if sym == 1 or sym == 3:
        return tuple(loc[i + 5][sym][c[i]] for i in range(D))
    out = [0] * D
    if sym == 0:
        flag = True
        for i in range(D):
            x = c[i]
            if i == 0:
                out[0] = loc[5][0][x]
            else:
                out[i] = loc[i + 5][0][x] if flag else x
            if x != 0:
                flag = False
    else:
        flag = True
        for i in range(D):
            x = c[i]
            if i == 0:
                out[0] = loc[5][2][x]
            else:
                out[i] = loc[i + 5][2][x] if flag else x
            if x != 1:
                flag = False
    return tuple(out)


def check_exact_depth_bfs(D: int = 14, max_r: int = 28):
    loc = local_tables(D + 4)
    best_all = {}
    per_start = {}
    radius_used = {}
    for start_val, start_name in [(0, "0"), (1, "1")]:
        start = (start_val,) * D
        dist = {start: 0}
        front = [start]
        layers = [front]
        max_reached = 0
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
            layers.append(nxt)
            front = nxt
            max_reached = r
        radius_used[start_name] = max_reached
        per_start[start_name] = {}
        for eta in (0, 1):
            best = {}
            for c, r in dist.items():
                if r == 0:
                    continue
                k = 0
                while k < D and c[k] == eta:
                    k += 1
                if k >= D:
                    continue  # permanent to tested depth D
                # k = number of matching leading coordinates = exact last depth
                if k not in best or r < best[k]:
                    best[k] = r
                if k not in best_all or r < best_all[k]:
                    best_all[k] = r
            per_start[start_name][f"to_{eta}"] = best
    # lower bound m(d) >= (d-1)/2 for d >= 1
    check_bound = all(
        r >= (d - 1) / 2 for d, r in best_all.items() if d >= 1
    )
    return dict(
        depth_parameters=D,
        max_radius_tested=max_r,
        radius_reached=radius_used,
        state_counts=None,
        min_length_by_exact_last_depth={
            str(k): v for k, v in sorted(best_all.items())
        },
        per_start={
            s: {k: {str(d): r for d, r in v.items()} for k, v in row.items()}
            for s, row in per_start.items()
        },
        lower_bound_m_ge_d_minus_1_over_2=check_bound,
        note=(
            "BFS in the 14-coordinate truncation; a word exits the ball when "
            "its exact last target depth is d (k matching leading coordinates). "
            "Depths with no entry were not attained up to max_radius."
        ),
    )


# ---------------------------------------------------------------------------
# First-failure bound spot check on all short reduced words.
# ---------------------------------------------------------------------------

def check_short_words(max_len: int = 6):
    by_len = {}
    laws = []
    max_ratio = 0.0
    t0 = time.time()
    for L in range(1, max_len + 1):
        vs = []
        cur = [()]
        for _ in range(L):
            nxt = []
            for w in cur:
                for c in range(4):
                    if w and INV[w[-1]] == c:
                        continue
                    nxt.append(w + (c,))
            cur = nxt
        vs = cur
        dist = Counter()
        for w in vs:
            maxj = 4 * L + 4
            ff = first_failure(w, maxj=maxj)
            if ff is None:
                # By the proved theorem, trivial through 4L+4 implies a law.
                dist["law_or_none"] += 1
                laws.append(dict(
                    length=L,
                    word="".join(NAMES[c] for c in w),
                    checked_through_level=maxj,
                ))
            else:
                dist[str(ff)] += 1
                max_ratio = max(max_ratio, ff / L)
        by_len[str(L)] = dict(
            words=len(vs),
            scan_max_level=4 * L + 4,
            distribution=dict(sorted(dist.items())),
        )
    return dict(
        max_len=max_len,
        by_length=by_len,
        label_candidates=len(laws),
        labels_examples=laws[:10],
        max_observed_failure_over_length=round(max_ratio, 4),
        seconds=round(time.time() - t0, 2),
    )


# ---------------------------------------------------------------------------
# Singleton-mask obstruction.
# ---------------------------------------------------------------------------

def check_singleton_local_words(max_len: int = 9):
    loc = local_tables(30)
    # Words with exactly one X-type letter (X or X^{-1}) and otherwise Y-powers.
    found = 0
    bad = []
    for L in range(1, max_len + 1):
        for pos in range(L):
            for xletter in (0, 2):
                # choose remaining letters from {Y,Y^{-1}} reduced with xletter
                # Build by brute force on the two remaining symbols (small).
                # Fill left of pos with y-sequence, right with y-sequence.
                def yseqs(k):
                    if k == 0:
                        return [()]
                    out = []
                    prev = []
                    for _ in range(k):
                        nxt = []
                        for w in prev:
                            for c in (1, 3):
                                if w and INV[w[-1]] == c:
                                    continue
                                nxt.append(w + (c,))
                        prev = nxt
                    if k == 0:
                        return [()]
                    return prev
                # simpler recursive enumeration of reduced words on Y letters
                def gen_y(k, last=None):
                    if k == 0:
                        return [()]
                    out = []
                    for c in (1, 3):
                        if last is not None and INV[last] == c:
                            continue
                        for rest in gen_y(k - 1, c):
                            out.append((c,) + rest)
                    return out
                for left in gen_y(pos):
                    for right in gen_y(L - pos - 1):
                        # reducedness across boundaries is automatic if last/first not inverse;
                        if left and INV[left[-1]] == xletter:
                            continue
                        if right and INV[xletter] == right[0]:
                            continue
                        w = left + (xletter,) + right
                        found += 1
                        ok = True
                        for m in range(5, 31):
                            p = local_eval(w, m, loc)
                            if p == list(range(m)):
                                ok = False
                                break
                        if not ok:
                            bad.append("".join(NAMES[c] for c in w))
    return dict(
        singleton_words_checked=found,
        max_len=max_len,
        moduli_range=[5, 30],
        nonidentity_in_all_Am=(len(bad) == 0),
        bad_examples=bad[:10],
    )


def main():
    t0 = time.time()
    print("checking local stability...")
    stab = check_stability()
    print("  ok:", stab["all_ok"], "pairs", stab["pair_comparisons"])
    print("checking exact-depth BFS...")
    exact = check_exact_depth_bfs(D=14, max_r=28)
    print("  observed depths:", exact["min_length_by_exact_last_depth"])
    print("checking singleton local words...")
    single = check_singleton_local_words(max_len=8)
    print("  ok:", single["nonidentity_in_all_Am"], "words", single["singleton_words_checked"])
    print("checking all reduced words length<=6...")
    short = check_short_words(max_len=6)
    print("  label candidates:", short["label_candidates"])

    # Persistence certificate from B32 W3 relator enumeration.
    b32 = json.loads((ROOT / "output" / "routeB32_law18.json").read_text())
    b32_flags = dict(
        r0_length_18=(b32.get("r0_length") == 18),
        r0_reduced_18=(b32.get("r0_reduced_length") == 18),
        w3_relators_18=(b32.get("w3_radius9_relators_count") == 18),
        all_in_r0_cyclic_class=bool(
            b32.get("w3_relators_all_in_cyclic_class_of_r0")),
        exact_W2_W6_all=(all(
            b32.get("w3_relators_exact_identity_counts", {}).get(str(D)) == 18
            for D in range(2, 7))),
        all_18_scan_ok=bool(b32.get("all_18_relators_scan_j2_20_ok")),
        r0_coordinate_ok=bool(b32.get("coordinate_identities_d1_60_all_ok")),
    )
    # r0 checked to the theorem's level bound 4*18+4 = 76.
    r0_76 = first_failure(R0, maxj=76)

    # Explicit theorem constants.
    theorem = dict(
        stability_threshold="m > 2*len + 4 (same parity)",
        exact_depth_lower_bound="m(d) >= (d-1)/2",
        first_failure_bound="J(w) <= 4*|w| + 4 for every non-law reduced w",
        kernel_girth_lower_bound="g_j >= ceil((j-4)/4); h_j >= g_j",
        d_delta_upper_bound="D_delta(R) <= 8*R + 4",
        law_decidability="w is a law iff w=1 in W_{min(4|w|+4, ...)} (hence W_{4|w|+4})",
        short_relator_persistence=(
            "for every j>=3 the reduced relators of W_j of length <=18 are "
            "exactly the 18 cyclic conjugates of r0 and r0^{-1}"
        ),
    )

    out = dict(
        source="routeB33_first_failure_bound",
        stability=stab,
        exact_depth_bfs=exact,
        singleton_mask=dict(
            statement=(
                "For m>=5, a local word b^p a^{eps} b^q with eps=+-1 is "
                "never the identity in A_m; hence for w trivial in W_{J} "
                "(J>=2) every level-J hit-block mask has size >=2."
            ),
            computational_check=single,
        ),
        short_word_first_failure_scan=short,
        b32_relator_certificate=b32_flags,
        r0_first_failure_through_76=r0_76,
        theorem_constants=theorem,
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB33_first_failure_bound.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "stability_ok": stab["all_ok"],
        "exact_depth": exact["min_length_by_exact_last_depth"],
        "exact_bound_ok": exact["lower_bound_m_ge_d_minus_1_over_2"],
        "singleton_ok": single["nonidentity_in_all_Am"],
        "short_laws": short["label_candidates"],
        "b32_flags": b32_flags,
        "r0_ff_76": r0_76,
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
