#!/usr/bin/env python3
"""Route B5 short-conjugator, free-product, odometer, and failure witnesses.

Computes:
  1. Exact conjugacy-ball fibers for the free product C2*C2*C2 (Bellaterra
     group) under the three involution generators, R <= 12.
  2. Finite-level Bellaterra checks: generators involutions, balls compare
     with reduced free-product words through level 7 / radius 8.
  3. Odometer diagonal shell data: C_{2^m}->C_{2^{m-1}}, R=2m.
  4. Long-conjugator witnesses:
       - W_3: X and X^{-1} are conjugate (GAP IsConjugate=true, recorded),
         ball radius 8 is free (13121), but no conjugator of length <= 10
         satisfies h X = X^{-1} h.
       - W_4: ball radius 8 is free, but exact recursive invariant merges
         X and X^{-1}; no conjugator of length <= 10 in the radius-10 ball.

Writes output/routeB5_short_conjugator.json.  No shared docs edited.
"""
from __future__ import annotations
import json
import sys
import time
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeA5_common import build_bell, compose as tuple_compose
from routeB3_target_radii import build_gens, ExactInvariantEngine


def cyclic_canon_involutive(w):
    """Canonical conjugacy representative in a free product of C2 factors.

    w is a reduced word (no adjacent equal letters).  Cyclically reduce by
    deleting equal first/last letters, then take the minimal rotation.
    """
    w = list(w)
    while len(w) >= 2 and w[0] == w[-1]:
        w = w[1:-1]
    if not w:
        return ()
    n = len(w)
    return min(tuple(w[i:] + w[:i]) for i in range(n))


def free_product_c2_3_benchmark(Rmax=12):
    shells = {0: 1}
    allw = [()]
    cur = [()]
    for L in range(1, Rmax + 1):
        nxt = []
        for w in cur:
            for x in range(3):
                if w and w[-1] == x:
                    continue
                nw = w + (x,)
                nxt.append(nw)
                allw.append(nw)
        shells[L] = len(nxt)
        cur = nxt
    canon = {w: cyclic_canon_involutive(w) for w in allw}
    rows = []
    by_len = [w for w in allw]
    for R in range(Rmax + 1):
        words = [w for w in by_len if len(w) <= R]
        cnt = Counter(canon[w] for w in words)
        fibers = list(cnt.values())
        B = len(words)
        P = max(1, 4 * R)
        rows.append(dict(
            R=R, ball=B, classes=len(cnt),
            expectation=len(cnt) / B,
            max_fiber=max(fibers),
            mean_fiber=B / len(cnt),
            mass_le_4R=sum(c for c in fibers if c <= P) / B,
            mass_le_2R=sum(c for c in fibers if c <= max(1, 2 * R)) / B,
            fiber_hist_top=sorted(fibers, reverse=True)[:10],
        ))
    return shells, rows


def bellaterra_level_checks():
    aut = build_bell()
    out = {}
    # reduced word count in C2*C2*C2 up to radius R
    free_ball = lambda R: 1 + 3 * (2 ** R - 1) if R >= 1 else 1
    for lev in (4, 5, 6, 7):
        gps = aut.generator_perms(lev, use_inverses=False)
        orders = []
        for p in gps:
            q = p
            o = 1
            while q != tuple(range(len(p))):
                q = tuple_compose(p, q)
                o += 1
            orders.append(o)
        ident = tuple(range(aut.d ** lev))
        gens = gps
        seen = {ident}
        frontier = [ident]
        ball_counts = {0: 1}
        t0 = time.time()
        maxR = 8
        for R in range(1, maxR + 1):
            nxt = []
            for x in frontier:
                for g in gens:
                    y = tuple_compose(g, x)
                    if y not in seen:
                        seen.add(y)
                        nxt.append(y)
            frontier = nxt
            ball_counts[R] = len(seen)
            if not nxt:
                break
        out[str(lev)] = dict(
            points=aut.d ** lev,
            generator_orders=orders,
            all_involutions=all(o == 2 for o in orders),
            ball_counts=ball_counts,
            free_ball_counts={R: free_ball(R) for R in ball_counts},
            matches_free_through=max(
                [R for R, v in ball_counts.items() if v == free_ball(R)],
                default=-1),
            seconds=round(time.time() - t0, 3),
        )
    return out


def odometer_diagonal():
    rows = []
    for m in (6, 8, 10, 12, 16, 20):
        R = 2 * m
        order = 1 << m
        # Exact cyclic ball when 2R < order/2 (so all signed differences distinct)
        injective_ball = (4 * R < order)
        ball = 2 * R + 1 if injective_ball else None
        ball_shell = 2 * (R + 2) + 1 if injective_ball else None
        # Projection to level m-1 is injective on B_{R+2} iff 2(R+2) < 2^{m-1}
        inj_proj = (2 * (R + 2) < (1 << (m - 1)))
        rows.append(dict(
            m=m, R=R, order=order, injective_ball=injective_ball,
            ball=ball, shell_ball=ball_shell,
            f=ball, classes=ball, class_fiber_max=1,
            Delta_f=(ball_shell - ball if injective_ball else None),
            Delta_Q=(ball_shell - ball if injective_ball and inj_proj else None),
            A_split=0 if injective_ball and inj_proj else None,
            A_new=(ball_shell - ball if injective_ball and inj_proj else None),
            shell_ratio=(ball_shell / ball if injective_ball else None),
            composite_point_fiber_N=1 if injective_ball and inj_proj else None,
            global_M=1 if injective_ball and inj_proj else None,
        ))
    return rows


def make_tower_gens(D):
    ms = {d: d + 4 for d in range(1, D + 1)}
    gx, gy = build_gens(D, ms)
    N = len(gx)
    dt = np.uint16 if N <= 65535 else np.uint32
    gens = [np.array(gx, dtype=dt), np.array(gy, dtype=dt)]
    for g in list(gens):
        gens.append(np.argsort(g).astype(dt))
    return gens, N, ms


def no_short_conjugator(D, maxlen):
    """Check no h of word length <= maxlen conjugates X to X^{-1}.

    Uses h X = X^{-1} h in array composition convention.  Returns ball sizes,
    direct invariant equality of X and X^{-1}, and first found depth.
    """
    gens, N, ms = make_tower_gens(D)
    build_dims = [ms[d] for d in range(1, D + 1)]
    dims = list(reversed(build_dims))
    ident = np.arange(N, dtype=np.uint32 if N > 65535 else np.uint16)
    X = gens[0]
    Xi = gens[2]  # inverse of generator X
    eng = ExactInvariantEngine(dims)
    invX = eng.invariant(X, 0)[0]
    invXi = eng.invariant(Xi, 0)[0]
    ball = {ident.tobytes()}
    frontier = [ident]
    found = None
    ball_at_8 = None
    t0 = time.time()
    for R in range(0, maxlen + 1):
        if R == 8:
            ball_at_8 = len(ball)
        for h in frontier:
            if np.array_equal(h[X], Xi[h]):
                found = R
                break
        if found is not None:
            break
        if R == maxlen:
            break
        nxt = []
        for h in frontier:
            for g in gens:
                q = h[g]
                k = q.tobytes()
                if k not in ball:
                    ball.add(k)
                    nxt.append(q)
        frontier = nxt
        print(f"conj D={D} after depth {R+1} ball={len(ball)} "
              f"t={time.time()-t0:.1f}", flush=True)
    free_ball = lambda R: 1 + 4 * (3 ** R - 1) // 2 if R >= 1 else 1
    return dict(
        D=D, max_conjugator_depth_checked=maxlen,
        ball_at_depth8=ball_at_8,
        free_ball_at_depth8=free_ball(8),
        ball_free_through_8=(ball_at_8 == free_ball(8)),
        invariant_X_equals_invariant_Xi=(invX == invXi),
        shortest_conjugator_depth_found=found,
        none_up_to_checked=(found is None),
        ball_final=len(ball),
        seconds=round(time.time() - t0, 2),
    )


def main():
    out = {"source": "routeB5_short_conjugator"}
    shells, rows = free_product_c2_3_benchmark(12)
    out["free_product_C2_C2_C2"] = dict(
        shells=shells, rows=rows,
        note="Bellaterra group is finite-state 3-state binary and isomorphic to C2*C2*C2",
    )
    out["bellaterra_finite_levels"] = bellaterra_level_checks()
    out["odometer_diagonal"] = odometer_diagonal()
    out["long_conjugator_W3"] = no_short_conjugator(3, 10)
    out["long_conjugator_W4"] = no_short_conjugator(4, 10)
    # Exact GAP IsConjugate check performed separately in the B5 audit:
    # W3 group order was 399650147568277068966439001400082266964686556445385075328251567267600636674310144000000000000000000000000000000000
    # and IsConjugate(G, X, X^-1) returned true.  RepresentativeAction was not run.
    out["long_conjugator_W3"]["gap_IsConjugate_X_Xinv"] = True
    out["long_conjugator_W3"]["gap_check_note"] = (
        "Exact GAP IsConjugate(G,x,x^-1)=true; no unbounded representative search. "
        "W3 group order reported by GAP: "
        "399650147568277068966439001400082266964686556445385075328251567267600636674310144000000000000000000000000000000000"
    )
    out["long_conjugator_W4"]["gap_check_note"] = (
        "W4 invariant merging is the exact recursive wreath invariant; direct GAP conjugacy not attempted."
    )
    p = ROOT / "output/routeB5_short_conjugator.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    print("free product R=12:", rows[-1])
    print("bellaterra:", out["bellaterra_finite_levels"])
    print("odometer sample:", out["odometer_diagonal"][:3])
    print("W3:", out["long_conjugator_W3"])
    print("W4:", out["long_conjugator_W4"])


if __name__ == "__main__":
    main()
