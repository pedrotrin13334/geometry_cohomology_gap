#!/usr/bin/env python3
"""Route B14 kernel-girth bounds from ball-size increases.

For pi_D: W_D -> W_{D-1}, let g_D be the minimal word length of a nonidentity
element of ker(pi_D) (or infinity).  Then for any R>=1:
    |B_R(W_D)| > |B_R(W_{D-1})|  <=>  g_D <= 2R.
We read exact ball sizes for R=1..10, compute the first increase radius and
record intervals/lower bounds for g_D.  W5/W6 equality from B4 flags.

Writes output/routeB14_kernel_girth.json.  Lightweight.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import alt_gens


def a5_balls(Rmax=10):
    m = 5
    a = list(range(m))
    a[0], a[1], a[2] = 1, 2, 0
    b = [(i + 1) % m for i in range(m)]
    gens = [tuple(a), tuple(b)]
    invs = []
    for g in gens:
        inv = [0] * m
        for i, v in enumerate(g):
            inv[v] = i
        invs.append(tuple(inv))
    gens += invs

    def comp(p, q):
        return tuple(p[q[i]] for i in range(m))

    ident = tuple(range(m))
    seen = {ident}
    frontier = {ident}
    out = {0: 1}
    for R in range(1, Rmax + 1):
        nxt = set()
        for x in frontier:
            for g in gens:
                y = comp(x, g)
                if y not in seen:
                    seen.add(y)
                    nxt.add(y)
        frontier = nxt
        out[R] = len(seen)
    return out


def main():
    b5 = json.loads((ROOT / "output/routeB5_tower_metrics.json").read_text())
    ks = json.loads((ROOT / "output/routeB4_kernel_splitting.json").read_text())
    w1 = a5_balls(10)
    Rmax = 10
    balls = {1: w1}
    for D in (2, 3, 4):
        rows = {r["R"]: r["ball"] for r in
                b5["models"]["alternating"][str(D)]["rows"]}
        balls[D] = {R: rows[R] for R in range(0, Rmax + 1) if R in rows}
    if (ks.get("W5_injective_on_radius10_ball")
            and ks.get("W6_injective_on_radius10_ball")):
        balls[5] = dict(balls[4])
        balls[6] = dict(balls[4])

    rows_out = []
    for D in range(2, 7):
        first_R = None
        for R in range(1, Rmax + 1):
            if D not in balls or D - 1 not in balls or R not in balls[D]:
                continue
            if balls[D][R] > balls[D - 1][R]:
                first_R = R
                break
        rec = dict(
            D=D,
            first_radius_ball_increase=first_R,
            difference_is_nonzero_at_R=first_R is not None,
        )
        if first_R is not None:
            rec["g_D_le"] = 2 * first_R
            rec["g_D_gt"] = 2 * (first_R - 1) if first_R > 0 else 0
        else:
            rec["g_D_gt_observed"] = 2 * Rmax
        # Provide balls at selected radii
        rec["ball_pairs_R4_R6_R8_R10"] = {
            str(R): (balls[D].get(R), balls[D - 1].get(R))
            for R in (4, 6, 8, 10)
            if D in balls and D - 1 in balls
        }
        rows_out.append(rec)

    out = dict(
        source="routeB14_kernel_girth",
        equivalence="|B_R(W_D)|>|B_R(W_{D-1})| iff g_D<=2R",
        rows=rows_out,
    )
    p = ROOT / "output/routeB14_kernel_girth.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
