#!/usr/bin/env python3
"""Route B6 shell/conjugacy diagnostics.

Exact, light computations:
  1. Free F_2 conjugacy-class counts through R=8 and free-shell increments.
  2. C2*C2*C2 shell increments from output/routeB5_short_conjugator.json.
  3. Actual W_3 and W_4 balls through R=8: exact recursive invariant vs
     free conjugacy, total ball mass in invariant classes containing more than
     one free class, and first radius where class counts diverge.
  4. Radius-1 generator class mergers in W_3/W_4.

Writes output/routeB6_shell_conjugacy.json.  No shared docs edited.
"""
from __future__ import annotations
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens, ExactInvariantEngine

INV2 = {0: 2, 2: 0, 1: 3, 3: 1}


def free_reduce(w):
    st = []
    for x in w:
        if st and INV2[st[-1]] == x:
            st.pop()
        else:
            st.append(x)
    return tuple(st)


def free2_canonical(w):
    w = list(free_reduce(w))
    while len(w) >= 2 and INV2[w[0]] == w[-1]:
        w = w[1:-1]
    if not w:
        return ()
    n = len(w)
    return min(tuple(w[i:] + w[:i]) for i in range(n))


def free2_rows(Rmax=8):
    shells = {0: 1}
    by_len = {0: [()]}
    cur = [()]
    for L in range(1, Rmax + 1):
        nxt = []
        for w in cur:
            for x in range(4):
                if w and INV2[w[-1]] == x:
                    continue
                nw = w + (x,)
                nxt.append(nw)
        shells[L] = len(nxt)
        by_len[L] = nxt
        cur = nxt
    canons = {w: free2_canonical(w) for L in by_len for w in by_len[L]}
    rows = []
    words_upto = []
    for R in range(Rmax + 1):
        words_upto.extend(by_len[R])
        cnt = Counter(canons[w] for w in words_upto)
        fibers = list(cnt.values())
        rows.append(dict(
            R=R, ball=len(words_upto), classes=len(cnt),
            max_fiber=max(fibers),
            mass_le_4R=(sum(c for c in fibers if c <= max(1, 4 * R)) /
                        len(words_upto)),
        ))
    shells_classes = {}
    for R in range(Rmax - 1):
        shells_classes[str(R)] = dict(
            R0=R, R1=R + 2,
            Delta_f=rows[R + 2]["classes"] - rows[R]["classes"],
            old_f=rows[R]["classes"], new_f=rows[R + 2]["classes"],
            ratio=(rows[R + 2]["classes"] / rows[R]["classes"]
                   if rows[R]["classes"] else None),
        )
    return rows, shells_classes


def tower_merge_stats(D, RMAX=8):
    ms = {d: d + 4 for d in range(1, D + 1)}
    build_dims = [ms[d] for d in range(1, D + 1)]
    dims = list(reversed(build_dims))
    N = 1
    for m in build_dims:
        N *= m
    gx, gy = build_gens(D, ms)
    dt = np.uint16 if N <= 65535 else np.uint32
    gens = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(dt))
    ident = np.arange(N, dtype=dt)
    eng = ExactInvariantEngine(dims)

    inv_id = {}
    inv_keys = []
    inv_of = {}
    parent = {}
    ball = {ident.tobytes(): ident}
    frontier = [ident]
    byR = {0: [ident.tobytes()]}
    inv_of[ident.tobytes()] = 0
    inv_keys.append(eng.invariant(ident, 0)[0])
    inv_id[inv_keys[0]] = 0

    def get_iid(inv):
        v = inv_id.get(inv)
        if v is None:
            v = len(inv_keys)
            inv_id[inv] = v
            inv_keys.append(inv)
        return v

    parent[ident.tobytes()] = None
    t0 = time.time()
    for R in range(1, RMAX + 1):
        nxt = []
        for x in frontier:
            kx = x.tobytes()
            for li, g in enumerate(gens):
                y = x[g]
                ky = y.tobytes()
                if ky not in ball:
                    ball[ky] = y
                    parent[ky] = (kx, li)
                    inv_of[ky] = get_iid(eng.invariant(y, 0)[0])
                    nxt.append(y)
        frontier = nxt
        byR[R] = [y.tobytes() for y in nxt]
        print(f"B6 tower D={D} R={R} ball={len(ball)} t={time.time()-t0:.1f}",
              flush=True)

    def word_of(k):
        out = []
        while parent[k] is not None:
            k, li = parent[k]
            out.append(li)
        out.reverse()
        return tuple(out)

    free_canon = {}
    for k in ball:
        free_canon[k] = free2_canonical(word_of(k))

    ever_words = set()
    radius_rows = {}
    first_diverge = None
    for R in range(0, RMAX + 1):
        ever_words.update(byR[R])
        invs = set(inv_of[k] for k in ever_words)
        fclasses = set(free_canon[k] for k in ever_words)
        if first_diverge is None and len(invs) != len(fclasses):
            first_diverge = R
        radius_rows[R] = dict(
            ball=len(ever_words), invariant_classes=len(invs),
            free_classes=len(fclasses), missing_invariant_vs_free=len(fclasses) - len(invs),
        )

    # At R=8, count ball mass in invariant classes containing >1 free class.
    by_inv = defaultdict(list)
    for k in ever_words:
        by_inv[inv_of[k]].append(k)
    merged_invs = 0
    merged_mass = 0
    merged_free_classes = 0
    merged_word_count_hist = Counter()
    for iid, ks in by_inv.items():
        cs = set(free_canon[k] for k in ks)
        if len(cs) > 1:
            merged_invs += 1
            merged_mass += len(ks)
            merged_free_classes += len(cs)
            merged_word_count_hist[len(ks)] += 1

    # Radius-1 generator partition by invariant id.
    gen_iids = {}
    names = ["X", "Y", "Xi", "Yi"]
    single = {}
    for li in range(4):
        k = gens[li].tobytes()
        single[names[li]] = inv_of[k]
        gen_iids.setdefault(inv_of[k], []).append(names[li])
    gen_groups = sorted([sorted(v) for v in gen_iids.values()])

    return dict(
        D=D, Rmax=RMAX, ball_at_Rmax=len(ever_words),
        exact_recursive_invariant_used=True,
        radius_rows={str(R): row for R, row in radius_rows.items()},
        first_radius_invariant_count_differs_from_free=first_diverge,
        merged_invariant_classes_at_Rmax=merged_invs,
        merged_ball_mass_at_Rmax=merged_mass,
        merged_ball_fraction_at_Rmax=merged_mass / len(ever_words),
        merged_free_classes_in_those_invariants=merged_free_classes,
        merged_invariant_fiber_size_histogram=dict(sorted(merged_word_count_hist.items())),
        radius1_generator_class_groups=gen_groups,
        radius1_num_generator_classes=len(gen_groups),
        seconds=round(time.time() - t0, 2),
    )


def main():
    out = {"source": "routeB6_shell_conjugacy"}
    free_rows, free_shells = free2_rows(8)
    out["free_F2_rows_to8"] = free_rows
    out["free_F2_shells_to8"] = free_shells

    b5short = json.loads((ROOT / "output/routeB5_short_conjugator.json").read_text())
    c2rows = b5short["free_product_C2_C2_C2"]["rows"]
    c2shells = {}
    for R in range(len(c2rows) - 2):
        r0 = c2rows[R]
        r2 = c2rows[R + 2]
        c2shells[str(R)] = dict(
            R0=R, R1=R + 2,
            old_f=r0["classes"], new_f=r2["classes"],
            Delta_f=r2["classes"] - r0["classes"],
            ratio=r2["classes"] / r0["classes"],
        )
    out["C2_C2_C2_shells_to12"] = c2shells

    out["towers"] = {}
    for D in (3, 4):
        out["towers"][str(D)] = tower_merge_stats(D, 8)

    p = ROOT / "output/routeB6_shell_conjugacy.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    print("free F2 shells", free_shells)
    print("C2*C2*C2 shells", {k: v for k, v in c2shells.items() if int(k) in (6, 8, 10)})
    print("tower W3", {k: v for k, v in out["towers"]["3"].items()
                       if k not in ("radius_rows", "merged_invariant_fiber_size_histogram")})
    print("tower W4", {k: v for k, v in out["towers"]["4"].items()
                       if k not in ("radius_rows", "merged_invariant_fiber_size_histogram")})


if __name__ == "__main__":
    main()
