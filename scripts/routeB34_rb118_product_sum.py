#!/usr/bin/env python3
"""Route B34 / Priority 1: product-sum contribution of RB118 families.

For T = 2R (the kernel-ball radius in the RB105 product bound), the RB118
construction at level j gives (with N_j(r) fixed points reachable in
Schreier radius r and seed split length L0_j = 2 L_j + 2)

    |K_j^alpha cap B_T| >= sum_{i=0}^{min(N_j(r), floor(T/(L0_j+2r)))} C(N_j(r),i).

This script:
  * recomputes exact N_j(r) for light block depths D=j-1 <= 6 (j=2..7),
    cross-checks j=3,5,7 against the B33 certificate JSON;
  * uses the proved Y-orbit lower bound N_j(r) >= #{0<=a<=r: a mod 5 in
    {0,1}} for prime-power levels j >= 9 (no heavy BFS on Omega_8);
  * evaluates the resulting concrete lower-bound sum S_lb(R) at sample R;
  * evaluates a rigorous upper bound U(T) on the RB118 binomial expression
    over ALL levels j >= 3 (using N_j(infty) = (j+3)!/60 and L_j), and
    reports U(T)/T and U(T)/R;
  * proves numerically the asymptotic regime of the o(R) theorem.

Writes output/routeB34_rb118_product_sum.json. Light, single-threaded.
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
from routeB33_conjugate_family import (
    gens_direct, bfs, fixed_mask, log_binomial_lower)


def is_odd_prime_power(n: int):
    """Return (True, p, a) if n is an odd prime power p^a (a>=1)."""
    if n < 3 or n % 2 == 0:
        return (False, None, None)
    x = n
    p = None
    for d in range(3, int(math.isqrt(n)) + 1, 2):
        if x % d == 0:
            p = d
            break
    if p is None:
        return (True, n, 1)  # n prime
    a = 0
    while x % p == 0:
        x //= p
        a += 1
    if x == 1:
        return (True, p, a)
    return (False, None, None)


def L_j_odd_lcm(j: int) -> int:
    """RB109 L_j = lcm of odd integers 5 <= m <= j+3."""
    L = 1
    n = j + 3
    for m in range(5, n + 1, 2):
        L = math.lcm(L, m)
    return L


def odd_lcm_log_exponent(j: int) -> float:
    """Natural log of L_j via log of integer lcm (exact for moderate j)."""
    L = L_j_odd_lcm(j)
    return math.log(L)


def y_orbit_fixed_lower(r: int, L: int) -> int:
    """Proved lower bound on N_j(r) from Y-powers of u0=Y^3(0).

    Y^a(u0) is fixed iff 3+a in {3,4} mod 5, i.e. a mod 5 in {0,1},
    and the points are distinct for 0 <= a < L_j = |Y-orbit|.
    """
    if r < 0:
        return 0
    r_eff = min(r, L - 1)
    c0 = r_eff // 5 + 1                      # a = 0,5,10,...
    c1 = (r_eff - 1) // 5 + 1 if r_eff >= 1 else 0  # a = 1,6,11,...
    return c0 + c1


def per_level_upper_binomial(T: int, j: int, logL: float) -> float:
    """Rigorous upper bound on the RB118 per-level binomial expression.

    Uses N <= Nstar=(j+3)!/60 and cost >= A_j=2L_j+2, so K=floor(T/A_j).
    For K >= N: expression <= 2^N => log <= N ln2.
    For K < N: sum_{i<=K} C(N,i) <= (K+1)(eN/K)^K,
    log <= log(K+1) + K*log(e*N/K).
    """
    if T < 2.0 * math.exp(logL) + 2:
        return 0.0
    A = 2.0 * math.exp(logL) + 2.0
    K = int(T / A)
    if K < 1:
        return 0.0
    logN = math.lgamma(j + 4) - math.log(60.0)
    N_approx = math.exp(logN) if logN < 700 else float("inf")
    if K >= N_approx:
        # sum_{i<=K} C(N,i) <= 2^N
        return N_approx * math.log(2.0)
    # K < N (including N huge): use composition upper bound
    return math.log(K + 1.0) + K * (1.0 + logN - math.log(K))


def total_upper_expression(T: int, max_j: int = 80) -> dict:
    """Upper bound over all levels j>=3 for the RB118 binomial expression.

    This is an upper bound on the RB118 lower bound expression, NOT on
    |K_j^alpha cap B_T| itself.
    """
    total = 0.0
    rows = []
    for j in range(3, max_j + 1):
        # stop once L_j exceeds T / 2 (monotone in j)
        L = L_j_odd_lcm(j)
        if 2 * L + 2 > T:
            break
        logL = math.log(L)
        val = per_level_upper_binomial(T, j, logL)
        total += val
        if val > 1e-9:
            rows.append(dict(j=j, L_j=L, logL=round(logL, 4),
                             bound=round(val, 6)))
    return dict(total=total, rows=rows)


def exact_bfs_levels():
    """Recompute N_j(r) for D=j-1=1..6 exactly (all light)."""
    out = {}
    for j in range(2, 8):
        D = j - 1
        G, N = gens_direct(D)
        fixed = fixed_mask(N)
        u0 = 0
        for _ in range(3):
            u0 = int(G[1][u0])
        assert bool(fixed[u0]), (j, "seed not fixed")
        dist, maxdist = bfs(G, N, u0)
        fixdist = dist[fixed]
        N_cum = [int(np.sum((fixdist >= 0) & (fixdist <= r)))
                 for r in range(maxdist + 1)]
        out[j] = dict(
            j=j, D=D, Omega_block=N,
            total_fixed=int(fixed.sum()),
            reached_fixed=N_cum[-1],
            max_distance=maxdist,
            N_cum=N_cum,
            seed_point=u0,
        )
    return out


def main():
    t0 = time.time()
    exact = exact_bfs_levels()

    b33 = json.loads(
        (ROOT / "output" / "routeB33_conjugate_family.json").read_text())
    cross_checks = {}
    for j in (3, 5, 7):
        ex = exact[j]
        bj = b33["levels"][str(j)]
        # B33 radius rows are a sample; compare total and sampled values.
        sample_ok = True
        for row in bj["fixed_counts_by_radius"]:
            r = row["r"]
            if r < len(ex["N_cum"]):
                if ex["N_cum"][r] != row["fixed_within_r"]:
                    sample_ok = False
        cross_checks[str(j)] = dict(
            total_match=(ex["total_fixed"] == bj["total_fixed"]),
            reached_match=(ex["reached_fixed"] == bj["reached_fixed"]),
            maxdist_match=(ex["max_distance"] == bj["max_distance"]),
            radius_samples_match=sample_ok,
            L0=2 * L_j_odd_lcm(j) + 2,
        )

    # Prime-power seed levels j >= 3 (m_j = j+4 odd prime power).
    prime_power_levels = []
    for j in range(3, 81):
        ok, p, a = is_odd_prime_power(j + 4)
        if ok:
            L = L_j_odd_lcm(j)
            prime_power_levels.append(dict(
                j=j, m=j + 4, p=p, exponent=a, L_j=L,
                L0=2 * L + 2))

    R_samples = [10**3, 10**4, 10**5, 10**6, 10**7, 10**8, 10**10, 10**12]
    sample_rows = []

    for R in R_samples:
        T = 2 * R
        level_rows = []
        total_lb = 0.0
        for rec in prime_power_levels:
            j = rec["j"]
            L = rec["L_j"]
            L0 = rec["L0"]
            if L0 > T:
                continue
            best = None
            if j <= 7:
                N_cum = exact[j]["N_cum"]
                # r 0..maxdist is all potential optima (N saturated after)
                r_iter = range(len(N_cum))
            else:
                # proved Y-orbit lower bound; deterministic grid of r < L
                cap = min(L - 1, 2000)
                rs = set(range(0, cap + 1))
                for t in range(1, 61):
                    rs.add(min(L - 1, int(L * t / 60)))
                r_iter = sorted(rs)
            for r in r_iter:
                cost = L0 + 2 * r
                if cost > T:
                    break
                N_r = (exact[j]["N_cum"][r] if j <= 7
                       else y_orbit_fixed_lower(r, L))
                if N_r < 1:
                    continue
                k = min(N_r, T // cost)
                if k < 1:
                    continue
                val = log_binomial_lower(N_r, k)
                if best is None or val > best["log_lb"]:
                    best = dict(r=r, cost=cost, N=N_r, k=k,
                                log_lb=val,
                                N_source=("exact_BFS" if j <= 7
                                          else "Y_orbit_lower"))
            if best is not None and best["log_lb"] > 0:
                total_lb += best["log_lb"]
                level_rows.append(dict(
                    j=j, L_j=L, L0=L0,
                    **{k2: (round(v, 6) if isinstance(v, float) else v)
                       for k2, v in best.items() if k2 != "log_lb"},
                    log_lb=round(best["log_lb"], 6),
                ))
        upper = total_upper_expression(T)
        sample_rows.append(dict(
            R=R, T=T,
            lb_sum=round(total_lb, 6),
            lb_sum_over_R=round(total_lb / R, 8),
            lb_sum_over_T=round(total_lb / T, 8),
            upper_expression_sum=round(upper["total"], 6),
            upper_over_R=round(upper["total"] / R, 8),
            upper_over_T=round(upper["total"] / T, 8),
            rb114_packing_log=round(T * math.log(3) + math.log(2), 3),
            beta_over_2_free_upper=round(math.log(3) / 2, 6),
            active_prime_power_levels=[row["j"] for row in level_rows],
            levels=level_rows,
            upper_rows=upper["rows"],
        ))

    # Exact sample per-level M_j(infty) geometry and basic identities.
    geometry_rows = []
    for j in sorted(exact):
        rec = exact[j]
        Nstar = math.factorial(j + 3) // 60
        geometry_rows.append(dict(
            j=j, D=rec["D"], Omega_block=rec["Omega_block"],
            total_fixed=rec["total_fixed"],
            factorial_formula_Nstar=Nstar,
            formula_match=(Nstar == rec["total_fixed"]),
            max_distance=rec["max_distance"],
            reachable=rec["reached_fixed"],
        ))

    theorem = dict(
        definition=(
            "S_RB118(T) = sum over RB118 seed levels j of the per-level "
            "binomial lower bound log(sum_{i<=k} C(N_j(r),i)) maximized "
            "over r>=0, T=2R."
        ),
        proved_asymptotic=(
            "For every c0>0 with L_j >= exp(c0*j) for large j, the RB118 "
            "expression satisfies S_RB118(T) = O(T * exp(-c0*J_T) * poly(J_T)) "
            "= o(T) = o(R), where J_T solves J log J + c0 J = log T. In "
            "particular S_RB118(R)/R -> 0: no positive linear coefficient, "
            "no superlinear contribution, and no coefficient to compare to "
            "beta/2."
        ),
        elementary_L_lower=(
            "log L_j >= (ln 2)(j+3) - O(log j): lcm(1..n) >= binom(n,n/2) "
            ">= 2^n/(n+1), and L_j removes only the 2-part."
        ),
        packing_comparison=(
            "o(R) << RB114 packing log(2*3^(2R)) = 2R ln 3 + ln 2."
        ),
        beta_note=(
            "beta/2 <= ln(3)/2 = 0.549306 because W_D is a 4-letter "
            "2-generator quotient of F_2 with free ball rate ln 3."
        ),
    )

    out = dict(
        source="routeB34_rb118_product_sum",
        theorem=theorem,
        exact_bfs_levels={
            str(j): {
                "Omega_block": rec["Omega_block"],
                "total_fixed": rec["total_fixed"],
                "reached_fixed": rec["reached_fixed"],
                "max_distance": rec["max_distance"],
                "N_cum": rec["N_cum"],
            } for j, rec in exact.items()
        },
        geometry_formula_rows=geometry_rows,
        b33_cross_checks=cross_checks,
        prime_power_levels=prime_power_levels,
        sample_product_sums=sample_rows,
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB34_rb118_product_sum.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "b33_cross_checks": cross_checks,
        "samples": [
            {k: row[k] for k in (
                "R", "lb_sum", "lb_sum_over_R", "upper_expression_sum",
                "upper_over_R", "upper_over_T")}
            for row in sample_rows
        ],
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
