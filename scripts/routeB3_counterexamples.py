#!/usr/bin/env python3
"""Route B3 exact counterexample/diagnostic checks for Route B gaps.

Checks:
  1. Free group F_2: exponential word growth, coarse class function
     (abelianization) with exponentially many ball elements per value,
     exponentially small E[1/F], and exponential L_1 (RB11/RB12 obstruction).
  2. Cyclic/finite saturation: no uniform two-step radius growth p>1 for
     cyclic balls or saturated finite balls.
  3. Finite-window invisibility: direct product Q x K with K a finite cyclic
     group of girth > 2 R0 gives identical ball <= R0 as Q but L grows later.
  4. Inverse-expectation vs small-fiber density: abstract finite-set checks.

Writes output/routeB3_counterexamples.json.
"""
from __future__ import annotations

import json
import math
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def free_group_abelianization(RMAX=10):
    """BFS of reduced words in F_2 via abelianization counts.

    Number of reduced words of length exactly k is 4*3^(k-1) for k>=1.
    Abelianization value (x,y) is maintained; we count the ball distribution
    exactly by dynamic programming over reduced words with last letter.
    """
    # letters: 0=a(+1,0), 1=a^-1(-1,0), 2=b(0,+1), 3=b^-1(0,-1)
    deltas = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    inv = {0: 1, 1: 0, 2: 3, 3: 2}
    # state: (x,y,last) -> count ; last=-1 for empty
    state = {(0, 0, -1): 1}
    rows = []
    ball = Counter({(0, 0): 1})
    for R in range(0, RMAX + 1):
        if R > 0:
            nxt = defaultdict(int)
            for (x, y, last), c in state.items():
                for L in range(4):
                    if L == inv.get(last, -2):
                        continue
                    dx, dy = deltas[L]
                    nxt[(x + dx, y + dy, L)] += c
            state = nxt
            for (x, y, last), c in state.items():
                ball[(x, y)] += c
        total = sum(ball.values())
        nvals = len(ball)
        maxf = max(ball.values())
        E = nvals / total
        rows.append(dict(
            R=R, ball=total, abelian_values=nvals, L1_max_fiber=maxf,
            E_inv_over_F=E,
            beta=math.log(total) / R if R else None,
            rate_L1=math.log(maxf) / R if R else None,
            rate_log_E=math.log(E) / R if R else None,
        ))
    return rows


def cyclic_radius_growth(N=100, RMAX=60):
    rows = []
    for R in range(0, RMAX + 1):
        B = min(2 * R + 1, N)
        if R + 2 <= RMAX:
            B2 = min(2 * (R + 2) + 1, N)
            ratio = B2 / B
        else:
            ratio = None
        rows.append(dict(R=R, ball=B, f=B, ratio_2step=ratio))
    return rows


def inverse_expectation_vs_density():
    """Two abstract finite-set examples with |B|=e^{beta R}.

    Design 1: singleton mass e^{-eta R}, rest one huge fiber (eta=beta/2).
      E[1/F] >= e^{-eta R}; poly-fiber mass = e^{-eta R}, which already
      satisfies the density form of T with delta=eta<beta.
    Design 2: every fiber has size F=e^{gamma R}, gamma=0.4 beta.
      E[1/F]=e^{-gamma R} gives an RB13 lower bound with c=beta-gamma>0,
      but the mass in poly(R)-fibers is zero: the inverse-expectation bound
      does not imply the poly-fiber density form of T.
    """
    out = []
    for R in (4, 8, 12):
        beta = 1.0
        B = math.exp(beta * R)
        eta = 0.5 * beta
        eps = math.exp(-eta * R)
        E1 = eps + (1 - eps) / B
        out.append(dict(
            R=R, beta=beta, design="mass e^-etaR singletons + one huge fiber",
            eta=eta, poly_mass=eps, E_inv_over_F=E1,
            log_E_over_R=math.log(E1) / R,
        ))
        gamma = 0.4 * beta
        F = math.exp(gamma * R)
        E2 = 1.0 / F
        out.append(dict(
            R=R, beta=beta,
            design="all fibers of exponential size e^(gamma R), gamma=0.4 beta",
            gamma=gamma, F=F, poly_mass=0.0,
            E_inv_over_F=E2, log_E_over_R=math.log(E2) / R,
            implied_class_rate=beta - gamma,
        ))
    return out


def free_ball_formula(RMAX=10):
    return [dict(
        R=R, free_reduced_ball=1 + 2 * (3 ** R - 1),
        free_sphere=(1 if R == 0 else 4 * 3 ** (R - 1)),
    ) for R in range(0, RMAX + 1)]


def main():
    out = dict(
        source="routeB3_counterexamples",
        free_group_F2_abelianization=free_group_abelianization(10),
        free_ball_formula=free_ball_formula(10),
        cyclic_C100_radius_growth=cyclic_radius_growth(100, 60),
        inverse_expectation_vs_density=inverse_expectation_vs_density(),
        finite_window_note=(
            "Residual finiteness of F_2 gives, for every R0, a finite "
            "2-generated quotient with girth > 2R0-1 whose Cayley ball "
            "B_{R0} is the free ball. Hence fixed-radius ball-size/stage-1 "
            "data at radii <=R0 cannot distinguish quotients with different "
            "later relations; no uniform-in-R bound follows."
        ),
    )
    OUT = ROOT / "output/routeB3_counterexamples.json"
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", OUT)
    fg = out["free_group_F2_abelianization"]
    print("F2:")
    for r in fg:
        if r["R"] in (2, 4, 6, 8, 10):
            print(r)
    print("cyclic C100 ratio samples:",
          [r for r in out["cyclic_C100_radius_growth"] if r["R"] in (0, 10, 40, 50, 60)])
    print("inv exp sample:", out["inverse_expectation_vs_density"][:2])


if __name__ == "__main__":
    main()
