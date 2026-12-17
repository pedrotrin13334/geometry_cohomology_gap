#!/usr/bin/env python3
"""Route B32: the universal length-18 relator r0=[X^3, Y X Y X Y^{-2}].

Exact finite checks (W1..W6 by permutations), single-point section scans to
level 60, coordinate hit-block identities, and the 18 length-18 relators of
W_3 (all cyclic conjugates/inverses of r0).  Writes
output/routeB32_law18.json.  Light, single-threaded.
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import alt_gens, build_gens

INV = {0: 2, 2: 0, 1: 3, 3: 1}
NAMES = {0: "X", 1: "Y", 2: "x", 3: "y"}

# r0 = [X^3, u], u = Y X Y X Y^{-2}
U_WORD = (1, 0, 1, 0, 3, 3)
R0 = (0, 0, 0, 1, 0, 1, 0, 3, 3, 2, 2, 2, 1, 1, 2, 3, 2, 3)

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
    """Exact action of X_d,Y_d,Xi_d,Yi_d on a single point of Omega_d."""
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


def tuple_to_idx(d: int, tup: tuple[int, ...]) -> int:
    idx = 0
    for i in range(1, d + 1):
        idx = idx * (i + 4) + tup[i - 1]
    return idx


def coords(d: int, idx: int) -> tuple[int, ...]:
    cs = []
    for dd in range(d, 1, -1):
        m = dd + 4
        idx, k = divmod(idx, m)
        cs.append(k)
    cs.append(idx)
    return tuple(reversed(cs))


def omega_size(d: int) -> int:
    n = 1
    for i in range(1, d + 1):
        n *= i + 4
    return n


def reduce_word(w):
    st = []
    for c in w:
        if st and INV[st[-1]] == c:
            st.pop()
        else:
            st.append(c)
    return tuple(st)


def local_word(mask: int, w) -> tuple[int, ...]:
    out = []
    xi = 0
    for c in w:
        if c in (0, 2):
            if (mask >> xi) & 1:
                out.append(c)
            xi += 1
        else:
            out.append(c)
    return tuple(out)


def eval_local(mask: int, w, m: int) -> list[int]:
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
    return p


def hit_blocks_and_masks(w, d: int):
    """Compute hit blocks in Omega_d for the X-type letters of w.

    Returns (hits, masks) where hits is a list of (bit, block) and masks
    maps block -> bitmask.  Assumes/uses only exact prefix point actions.
    """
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
    return hits, masks


def exact_perm_identity(D: int, w) -> bool:
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    X = np.array(gx, dtype=np.uint32)
    Y = np.array(gy, dtype=np.uint32)
    Xi = np.empty(N, dtype=np.uint32)
    Yi = np.empty(N, dtype=np.uint32)
    Xi[X] = np.arange(N, dtype=np.uint32)
    Yi[Y] = np.arange(N, dtype=np.uint32)
    g = [X, Y, Xi, Yi]
    p = np.arange(N, dtype=np.uint32)
    for c in w:
        p = g[c][p]
    return bool(np.array_equal(p, np.arange(N, dtype=np.uint32)))


def find_18_relators():
    """Find the 18 reduced relators of length 18 from W_3 R=9 collisions."""
    ms = {d: d + 4 for d in range(1, 4)}
    gx, gy = build_gens(3, ms)
    N = len(gx)
    X = np.array(gx, dtype=np.uint32)
    Y = np.array(gy, dtype=np.uint32)
    Xi = np.empty(N, dtype=np.uint32)
    Yi = np.empty(N, dtype=np.uint32)
    Xi[X] = np.arange(N, dtype=np.uint32)
    Yi[Y] = np.arange(N, dtype=np.uint32)
    G = [X, Y, Xi, Yi]
    words = {0: [()]}
    buckets: dict[bytes, list] = {}
    for L in range(0, 10):
        ws = [()] if L == 0 else [
            w + (c,) for w in words[L - 1] for c in range(4)
            if not (w and INV[w[-1]] == c)]
        words[L] = ws
        for w in ws:
            p = np.arange(N, dtype=np.uint32)
            for c in w:
                p = G[c][p]
            buckets.setdefault(p.tobytes(), []).append(w)
    rels = set()
    for ws in buckets.values():
        if len(ws) > 1:
            w0 = ws[0]
            for w in ws[1:]:
                if w != w0:
                    rels.add(reduce_word(
                        w0 + tuple(INV[c] for c in reversed(w))))
    return sorted(rels)


def cyclic_class(w):
    n = len(w)
    wi = tuple(INV[c] for c in reversed(w))
    out = set()
    for base in (w, wi):
        for s in range(n):
            out.add(base[s:] + base[:s])
    return out


def coordinate_identities(d: int):
    """Check the ten hit blocks against the five universal tuples at depth d."""
    Z = tuple_to_idx(d, tuple([0] * d))
    A1 = tuple_to_idx(d, (2,) + (0,) * (d - 1))
    A2 = tuple_to_idx(d, (1,) + (0,) * (d - 1))
    B0 = tuple_to_idx(d, tuple(i + 2 for i in range(1, d + 1)))
    B1 = tuple_to_idx(d, tuple(i + 3 for i in range(1, d + 1)))
    expected = [Z, A1, A2, B1, B0, Z, A1, A2, B0, B1]
    hits, masks = hit_blocks_and_masks(R0, d)
    hb = [v for _, v in hits]
    ok = (hb == expected)
    exp_masks = {
        33: Z, 66: A1, 132: A2, 520: B1, 272: B0,
    }
    got = {str(val): int(masks.get(block, -1))
           for val, block in exp_masks.items()}
    ok_masks = all(int(v) == int(k) for k, v in got.items())
    return dict(depth=d, hits_match=ok, masks_match=ok_masks, got=got)


def main():
    t0 = time.time()

    r0_reduced = reduce_word(R0)
    u_reduced = reduce_word(U_WORD)
    commutator = reduce_word(
        (0, 0, 0) + u_reduced + (2, 2, 2)
        + tuple(INV[c] for c in reversed(u_reduced)))

    # Free reductions of the observed local masks (including mask 0).
    mask_free_reduced = {}
    for mask in (0, 33, 66, 132, 272, 520):
        lw = local_word(mask, R0)
        red = reduce_word(lw)
        mask_free_reduced[str(mask)] = dict(
            raw="".join(NAMES[c] for c in lw),
            reduced="".join(NAMES[c] for c in red),
            freely_trivial=(len(red) == 0),
        )

    # Exact permutation checks W1..W6.
    exact = {}
    for D in range(1, 7):
        exact[str(D)] = exact_perm_identity(D, R0)

    # The 18 length-18 collisions of W_3, and cyclic-class check.
    rels = find_18_relators()
    cls = cyclic_class(R0)
    in_class = [w in cls for w in rels]
    rel_exact_checks = {}
    for D in range(2, 7):
        rel_exact_checks[str(D)] = sum(
            1 for w in rels if exact_perm_identity(D, w))

    # Coordinate hit-block identities for d=1..60.
    coord_checks = [coordinate_identities(d) for d in range(1, 61)]
    coord_all_ok = all(
        c["hits_match"] and c["masks_match"] for c in coord_checks)

    # Single-point section scan for r0 through j=60.
    r0_scan = []
    r0_ok = True
    for j in range(2, 61):
        d = j - 1
        hits, masks = hit_blocks_and_masks(R0, d)
        # add untouched mask 0 if not all Omega_d points are hit
        all_masks = dict(masks)
        if len(masks) < omega_size(d):
            all_masks[-1] = 0
        bad = []
        for _, mask in all_masks.items():
            m = j + 4
            if eval_local(mask, R0, m) != list(range(m)):
                bad.append(mask)
        if bad:
            r0_ok = False
        r0_scan.append(dict(
            j=j,
            num_hit_blocks=len(masks),
            mask_values=sorted(set(masks.values())),
            bad_masks=sorted(set(bad)),
        ))
    r0_mask_set_constant = all(
        row["mask_values"] == [33, 66, 132, 272, 520]
        for row in r0_scan)

    # Scan all 18 relators through j=20 (light) for mask/local identity.
    rel_scans = []
    all_rel_ok = True
    for ri, w in enumerate(rels):
        mask_sets = set()
        ok = True
        for j in range(2, 21):
            d = j - 1
            hits, masks = hit_blocks_and_masks(w, d)
            all_masks = dict(masks)
            if len(masks) < omega_size(d):
                all_masks[-1] = 0
            mask_sets.add(tuple(sorted(set(masks.values()))))
            m = j + 4
            if any(eval_local(mask, w, m) != list(range(m))
                   for mask in all_masks.values()):
                ok = False
                break
        all_rel_ok = all_rel_ok and ok
        rel_scans.append(dict(
            index=ri, ok=ok, mask_sets=sorted(list(s) for s in mask_sets)))

    out = dict(
        source="routeB32_law18",
        word_r0="".join(NAMES[c] for c in R0),
        word_u="".join(NAMES[c] for c in U_WORD),
        r0_length=len(R0),
        r0_reduced_length=len(r0_reduced),
        r0_equals_commutator=(r0_reduced == commutator),
        mask_free_reduced=mask_free_reduced,
        exact_permutation_identity_W1_W6=exact,
        w3_radius9_relators_count=len(rels),
        w3_relators_all_in_cyclic_class_of_r0=all(in_class),
        w3_relators_cyclic_class_size=len(cls),
        w3_relators_exact_identity_counts=rel_exact_checks,
        coordinate_identities_d1_60_all_ok=coord_all_ok,
        coordinate_first=coord_checks[0],
        coordinate_last=coord_checks[-1],
        r0_scan_j2_60_ok=r0_ok,
        r0_scan_mask_set_constant=r0_mask_set_constant,
        r0_scan=r0_scan,
        all_18_relators_scan_j2_20_ok=all_rel_ok,
        relator_scans=rel_scans,
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB32_law18.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "r0_length": out["r0_length"],
        "r0_reduced_length": out["r0_reduced_length"],
        "r0_equals_commutator": out["r0_equals_commutator"],
        "mask_free_reduced_all_trivial": all(
            v["freely_trivial"] for v in mask_free_reduced.values()),
        "exact_W1_W6": exact,
        "w3_relators_count": len(rels),
        "all_in_cyclic_class": all(in_class),
        "coordinate_identities_all_ok": coord_all_ok,
        "r0_scan_ok": r0_ok,
        "r0_mask_constant": r0_mask_set_constant,
        "all_18_scan_ok": all_rel_ok,
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
