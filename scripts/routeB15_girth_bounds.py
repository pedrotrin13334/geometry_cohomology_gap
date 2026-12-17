#!/usr/bin/env python3
"""Route B15 relator-girth bounds from free deficits and kernel-girth comparison."""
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
        rr = {r["R"]: r["ball"] for r in
              b5["models"]["alternating"][str(D)]["rows"]}
        balls[D] = {R: rr[R] for R in range(0, Rmax + 1) if R in rr}
    if (ks.get("W5_injective_on_radius10_ball")
            and ks.get("W6_injective_on_radius10_ball")):
        balls[5] = dict(balls[4])
        balls[6] = dict(balls[4])
    rows = []
    for D in range(1, 7):
        Rdef = None
        for R in range(1, Rmax + 1):
            free = 2 * (3 ** R) - 1
            if R in balls[D] and balls[D][R] < free:
                Rdef = R
                break
        rows.append(dict(
            D=D, first_deficit_radius=Rdef,
            girth_lower_ge=Rdef,
            girth_upper_le=(2 * Rdef if Rdef else None),
            ball_Rdef=(balls[D].get(Rdef) if Rdef else None),
            free_Rdef=(2 * (3 ** Rdef) - 1 if Rdef else None),
        ))
    out = dict(
        source="routeB15_girth_bounds",
        note=("If first free deficit occurs at radius Rdef, then shortest "
              "nontrivial relator length r_g satisfies Rdef <= r_g <= 2*Rdef; "
              "and kernel girth g_D >= r_g(W_{D-1})."),
        rows=rows,
    )
    p = ROOT / "output/routeB15_girth_bounds.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
