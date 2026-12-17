#!/usr/bin/env python3
"""Route B32: exact first-failure-level test and short commutator searches.

For a reduced word w, first_failure(w) finds the least j such that
w != 1 in W_j (or None if w is a relation through maxj).  If the first
failure is j>=2, then w = 1 in W_{j-1} and w != 1 in W_j, so w is a kernel
word in K_j and g_j <= |w|.

The tester uses only exact single-point actions and local alternating-group
evaluations, never constructing Omega_j for large j.  It validates known
girth witnesses and searches the families [X^3,v] (v reduced length <=7)
and [P,v] for P=Y^5, X^9, Y^35, X^27 (v reduced length <=6).  Writes
output/routeB32_first_failure.json.  Light, single-threaded.
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import alt_gens
from routeB32_law18 import INV, NAMES, R0, U_WORD, cyclic_class, local_word, reduce_word

_loc_cache: dict[int, tuple] = {}


def get_loc(m: int):
    if m not in _loc_cache:
        a, b = alt_gens(m)
        ai = [0] * m
        bi = [0] * m
        for i, x in enumerate(a):
            ai[x] = i
        for i, x in enumerate(b):
            bi[x] = i
        _loc_cache[m] = (a, b, ai, bi)
    return _loc_cache[m]


def point_action(d: int, sym: int, idx: int) -> int:
    if d == 1:
        return get_loc(5)[sym][idx]
    m = d + 4
    ui, k = divmod(idx, m)
    a, b, ai, bi = get_loc(m)
    if sym == 0:
        ui2 = point_action(d - 1, 0, ui)
        k2 = a[k] if ui == 0 else k
        return ui2 * m + k2
    if sym == 1:
        ui2 = point_action(d - 1, 1, ui)
        return ui2 * m + b[k]
    if sym == 2:
        uo = point_action(d - 1, 2, ui)
        k2 = ai[k] if uo == 0 else k
        return uo * m + k2
    ui2 = point_action(d - 1, 3, ui)
    return ui2 * m + bi[k]


def omega_size(d: int) -> int:
    n = 1
    for i in range(1, d + 1):
        n *= i + 4
    return n


def eval_local(mask: int, w, m: int) -> bool:
    a, b, ai, bi = get_loc(m)
    g = [a, b, ai, bi]
    p = list(range(m))
    xi = 0
    for c in w:
        if c in (0, 2):
            if (mask >> xi) & 1:
                p = [g[c][p[i]] for i in range(m)]
            xi += 1
        else:
            p = [g[c][p[i]] for i in range(m)]
    return p == list(range(m))


def test_identity_at_level(w, j: int) -> bool:
    """Assuming w=1 in W_{j-1}, test whether w=1 in W_j."""
    d = j - 1
    prefix = []
    hits = []
    xc = 0
    for c in w:
        if c in (0, 2):
            target = 0 if c == 0 else point_action(d, 0, 0)
            v = target
            for cc in reversed(prefix):
                v = point_action(d, INV[cc], v)
            hits.append((xc, v))
            xc += 1
        prefix.append(c)
    masks: dict[int, int] = {}
    for bit, v in hits:
        masks[v] = masks.get(v, 0) | (1 << bit)
    if len(masks) < omega_size(d):
        masks[-1] = 0
    m = j + 4
    return all(eval_local(mask, w, m) for mask in masks.values())


def first_failure(w, maxj: int = 20):
    """Return least j>=1 with w != 1 in W_j, or None through maxj."""
    # W_1 = A_5 exact permutation test
    a, b = alt_gens(5)
    ai = [0] * 5
    bi = [0] * 5
    for i, x in enumerate(a):
        ai[x] = i
    for i, x in enumerate(b):
        bi[x] = i
    g = [a, b, ai, bi]
    p = list(range(5))
    for c in w:
        p = [g[c][p[i]] for i in range(5)]
    if p != list(range(5)):
        return 1
    for j in range(2, maxj + 1):
        if not test_identity_at_level(w, j):
            return j
    return None


def enumerate_v(max_len: int):
    words = {0: [()]}
    for L in range(1, max_len + 1):
        words[L] = [
            w + (c,) for w in words[L - 1] for c in range(4)
            if not (w and INV[w[-1]] == c)]
    return [w for L in range(1, max_len + 1) for w in words[L]]


def comm_word(base, v):
    return reduce_word(
        base + v + tuple(INV[c] for c in reversed(base))
        + tuple(INV[c] for c in reversed(v)))


def make_law_power_word(k: int, v):
    """[X^{3k}, v]."""
    base = (0,) * (3 * k)
    return comm_word(base, v)


def main():
    t0 = time.time()

    # Validations.
    validations = {}
    for name, w, expect in [
        ("X^3", (0, 0, 0), 2),
        ("Y^5", (1,) * 5, 3),
        ("X^9", (0,) * 9, 3),
        ("Y^35", (1,) * 35, 5),
        ("r0_law", R0, None),
    ]:
        ff = first_failure(w, maxj=15)
        validations[name] = dict(first_failure=ff, expected=expect,
                                 ok=(ff == expect))

    u = reduce_word(U_WORD)
    # Family [X^3, v], v reduced length <= 7.
    vs = enumerate_v(7)
    dist_x3 = Counter()
    survivors_x3 = []
    empty_x3 = 0
    for v in vs:
        w = comm_word((0, 0, 0), v)
        if not w:
            empty_x3 += 1
            continue
        ff = first_failure(w, maxj=30)
        dist_x3[str(ff)] += 1
        if ff is None or ff >= 4:
            survivors_x3.append(w)

    r0_class = cyclic_class(R0)
    r0_conj_classes = set(r0_class)
    for base_w in list(r0_class):
        for pre, post in [((0,), (2,)), ((2,), (0,)),
                          ((1,), (3,)), ((3,), (1,))]:
            z = reduce_word(pre + base_w + post)
            r0_conj_classes.update(cyclic_class(z))
    survivors_x3_detail = []
    survivors_x3_all_law = True
    for w in sorted(set(survivors_x3)):
        is_law = w in r0_conj_classes
        survivors_x3_all_law = survivors_x3_all_law and is_law
        survivors_x3_detail.append(dict(
            length=len(w),
            word="".join(NAMES[c] for c in w),
            in_law_consequence_class=is_law,
        ))

    # Power commutator families [P, v], v length <= 6.
    vs6 = enumerate_v(6)
    family_results = {}
    for name, base, maxj in [
        ("Y^5", (1,) * 5, 12),
        ("X^9", (0,) * 9, 12),
        ("Y^35", (1,) * 35, 12),
        ("X^27", (0,) * 27, 12),
    ]:
        dist = Counter()
        empty = 0
        survivors = []
        for v in vs6:
            w = comm_word(base, v)
            if not w:
                empty += 1
                continue
            ff = first_failure(w, maxj=maxj)
            dist[str(ff)] += 1
            if ff is None or ff >= 6:
                survivors.append((w, ff))
        # classify survivors against cyclic classes of [X^{3k},u] and [X^{3k},u^{-1}]
        kpow = {"X^9": 3, "X^27": 9}.get(name)
        sur_detail = []
        all_conseq = True
        for w, ff in sorted(set(survivors), key=lambda x: x[0]):
            is_conseq = False
            if name in ("X^9", "X^27"):
                base_u = (0,) * (3 * kpow)
                law1 = comm_word(base_u, u)
                law2 = comm_word(
                    base_u, tuple(INV[c] for c in reversed(u)))
                is_conseq = w in cyclic_class(law1) or w in cyclic_class(law2)
            else:
                is_conseq = (w in cyclic_class(R0))
            all_conseq = all_conseq and is_conseq
            sur_detail.append(dict(
                length=len(w),
                first_failure_through_maxj=ff,
                word="".join(NAMES[c] for c in w),
                law_consequence_of_r0=is_conseq,
            ))
        family_results[name] = dict(
            v_count=len(vs6),
            empty_reductions=empty,
            distribution=dict(sorted(dist.items())),
            survivors=sur_detail,
            all_survivors_law_consequences=all_conseq,
        )

    out = dict(
        source="routeB32_first_failure",
        validations=validations,
        family_X3_v_len_le7=dict(
            v_count=len(vs),
            empty_reductions=empty_x3,
            distribution=dict(sorted(dist_x3.items())),
            survivor_count=len(survivors_x3_detail),
            survivors=survivors_x3_detail,
            all_survivors_law_consequences=survivors_x3_all_law,
        ),
        power_commutator_families=family_results,
        maxj_notes=(
            "X^3 family scanned to j=30; power families to j=12; r0 is "
            "proved a law at all levels in RB113 and scanned to j=60 in "
            "routeB32_law18."
        ),
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB32_first_failure.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "validations": validations,
        "X3_distribution": out["family_X3_v_len_le7"]["distribution"],
        "X3_survivors": len(survivors_x3_detail),
        "X3_all_law": survivors_x3_all_law,
        "power_families": {
            k: dict(distribution=v["distribution"],
                     survivors=len(v["survivors"]),
                     all_law=v["all_survivors_law_consequences"])
            for k, v in family_results.items()
        },
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
