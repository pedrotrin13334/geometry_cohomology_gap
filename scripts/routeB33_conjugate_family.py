#!/usr/bin/env python3
"""Route B33: short conjugates of a fixed-point split generate large
commuting K_j^alpha families.

At a prime-power level j, RB108/RB110 give a single-block element
c in K_j^alpha supported at a fixed point u0 of X_{j-1}, of word length
L0 = 2*L_j + 2.  For any word g of length r, g c g^{-1} is represented by
a word of length <= 2r + L0, lies in K_j (K_j normal), has single-block
support at the fixed point g(u0), and therefore commutes with X_j
(any single-block kernel element supported at a fixed point does).
Distinct fixed supports give distinct elements, and all such elements
commute pairwise, so products of subsets of k of them give a binomial
lower bound on |K_j^alpha cap B_R|.

This script computes exact Schreier-graph distances on Omega_{j-1}
for j=3,5,7, extracts the counts N_j(r) of fixed points of X_{j-1}
reachable within word length r, evaluates the resulting lower bounds,
and exactly verifies one nontrivial conjugate at j=5 in W_5.

Writes output/routeB33_conjugate_family.json.  Light, single-threaded.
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
from routeB3_target_radii import alt_gens

INV = {0: 2, 2: 0, 1: 3, 3: 1}


def gens_direct(D: int):
    """Exact generators X_D,Y_D on Omega_D via mixed-radix coordinates.

    Index convention matches build_gens: idx = (((c1*m2+c2)*m3+...)*mD+cD),
    with level-1 coordinate c1 in {0,...,4}, ..., level-D in {0,...,D+3}.
    """
    a, b = alt_gens(5)
    px = np.array(a, dtype=np.int32)
    py = np.array(b, dtype=np.int32)
    for level in range(2, D + 1):
        m = level + 4
        a, b = alt_gens(m)
        a = np.array(a, dtype=np.int32)
        b = np.array(b, dtype=np.int32)
        Nsub = len(px)
        N = Nsub * m
        ui = np.repeat(np.arange(Nsub, dtype=np.int32), m)
        k = np.tile(np.arange(m, dtype=np.int32), Nsub)
        X = px[ui] * m + k
        z = ui == 0
        X[z] = px[ui[z]] * m + a[k[z]]
        Y = py[ui] * m + b[k]
        px, py = X, Y
    N = len(px)
    Xi = np.empty(N, dtype=np.int32)
    Yi = np.empty(N, dtype=np.int32)
    Xi[px] = np.arange(N, dtype=np.int32)
    Yi[py] = np.arange(N, dtype=np.int32)
    return [px, py, Xi, Yi], N


def apply_word(G, N, word):
    p = np.arange(N, dtype=np.int32)
    for c in word:
        p = G[c][p]
    return p


def bfs(G, N, start):
    dist = np.full(N, -1, dtype=np.int16)
    dist[start] = 0
    front = np.array([start], dtype=np.int32)
    d = 0
    while len(front):
        cand = np.concatenate([G[j][front] for j in range(4)])
        cand = cand[dist[cand] < 0]
        if len(cand) == 0:
            break
        cand = np.unique(cand)
        dist[cand] = d + 1
        front = cand
        d += 1
    return dist, d


def log_binomial_lower(N: int, k: int) -> float:
    """Lower bound for log(sum_{i=0}^k C(N,i)); for k>=N/2 use 2^(N-1)."""
    if k <= 0 or N <= 0:
        return 0.0
    if k >= N:
        return N * math.log(2)
    if k >= N // 2:
        return N * math.log(2) - math.log(2)
    return (math.lgamma(N + 1) - math.lgamma(k + 1)
            - math.lgamma(N - k + 1))


def fixed_mask(N: int):
    # First level coordinate is the most significant mixed-radix digit.
    prod_rest = N // 5
    return (np.arange(N, dtype=np.int64) // prod_rest) >= 3


def main():
    t0 = time.time()
    # j, block depth D = j-1, L_j = ord(Y_{j-1}), RB108 split length L0,
    # and the number of commuting RB108 splits from B31/B30 exact checks.
    configs = [
        dict(j=3, D=2, L=5, L0=12, old_commuting=4, base_M=9),
        dict(j=5, D=4, L=35, L0=72, old_commuting=28, base_M=81),
        dict(j=7, D=6, L=315, L0=632, old_commuting=252, base_M=729),
    ]
    R_samples = [100, 500, 1000, 5000, 10000, 50000, 100000, 1000000]
    level_results = {}
    exact_j5_checks = {}

    for cfg in configs:
        j, D, L0 = cfg["j"], cfg["D"], cfg["L0"]
        G, N = gens_direct(D)
        fixed = fixed_mask(N)
        # u0 = Y^3(0) has first coordinate 3 and is fixed by X_{j-1}.
        u0 = 0
        for _ in range(3):
            u0 = int(G[1][u0])
        assert bool(fixed[u0]), (j, "seed not fixed")
        dist, maxdist = bfs(G, N, u0)
        fixdist = dist[fixed]
        N_cum = []
        for r in range(maxdist + 1):
            N_cum.append(int(np.sum((fixdist >= 0) & (fixdist <= r))))
        # Sanity: all fixed points are reached (transitive action).
        total_fixed = int(fixed.sum())
        reached_fixed = N_cum[-1]

        # Sample radii table.
        radius_rows = []
        for r in [0, 3, 5, 10, 15, 20, 25, 30, 39, 50, 59]:
            if r <= maxdist:
                radius_rows.append(dict(
                    r=r, fixed_within_r=N_cum[r], cost=L0 + 2 * r))

        # Sample R lower bounds optimising over all radii.
        R_rows = []
        for R in R_samples:
            best = None
            for r in range(maxdist + 1):
                cost = L0 + 2 * r
                if cost > R:
                    continue
                k = min(N_cum[r], R // cost)
                if k < 1:
                    continue
                lnval = log_binomial_lower(N_cum[r], k)
                if best is None or lnval > best["log_lower_bound"]:
                    best = dict(
                        r=r, cost=cost, N_fixed=N_cum[r], k_products=k,
                        log_lower_bound=round(lnval, 6),
                        log2_lower_bound=round(lnval / math.log(2), 4),
                    )
            if best is None:
                best = dict(r=None, cost=None, N_fixed=None, k_products=0,
                            log_lower_bound=0.0, log2_lower_bound=0.0)
            # Old RB108 template baseline: commuting splits, same cost L0.
            k_old = min(cfg["old_commuting"], R // L0)
            old_ln = log_binomial_lower(cfg["old_commuting"], k_old)
            best.update(
                R=R,
                old_template_commuting=cfg["old_commuting"],
                old_template_k=k_old,
                old_template_log_lower_bound=round(old_ln, 6),
                improvement_log_factor=(
                    round(best["log_lower_bound"] / old_ln, 4)
                    if old_ln > 0 else None),
            )
            R_rows.append(best)
        level_results[str(j)] = dict(
            j=j, block_depth=D, Omega_block=N, total_fixed=total_fixed,
            reached_fixed=reached_fixed, max_distance=maxdist,
            seed_point=u0, L_j=cfg["L"], split_length=L0,
            base_cycle_M=cfg["base_M"],
            old_commuting_splits=cfg["old_commuting"],
            fixed_counts_by_radius=radius_rows,
            R_lower_bounds=R_rows,
            note=(
                "N_fixed(r) is the exact number of fixed points of X_{j-1} "
                "reachable by a word of length <=r from u0; each gives a "
                "single-block element of K_j^alpha of word length <=L0+2r; "
                "products of k distinct supports are distinct and commute."
            ),
        )

        # Exact verification of one conjugate at j=5 in W_5 (degree 15120).
        if j == 5:
            G5, N5 = gens_direct(5)  # N5 = 1680 * 9
            m_fiber = 9
            L = cfg["L"]
            a_param = 32  # support Y^3(0)=u0 in Omega_4
            wseq = ([1] * a_param + [0] + [3] * L + [2]
                    + [1] * (L - a_param))
            assert len(wseq) == L0
            Cperm = apply_word(G5, N5, wseq)
            X5 = G5[0]
            blocks_same = np.array_equal(Cperm // m_fiber,
                                         np.arange(N5, dtype=np.int32) // m_fiber)
            # find support blocks
            support_blocks = []
            for b in range(N5 // m_fiber):
                idxs = np.arange(b * m_fiber, (b + 1) * m_fiber,
                                 dtype=np.int32)
                if not np.array_equal(Cperm[idxs], idxs):
                    support_blocks.append(b)
            commutes = bool(np.array_equal(X5[Cperm], Cperm[X5]))
            fixed4 = fixed_mask(N // 1)  # fixed mask on Omega_4
            seed_ok = (
                blocks_same and len(support_blocks) == 1
                and bool(fixed4[support_blocks[0]]) and commutes)
            # choose a target fixed point at maximal distance
            targets = np.where(fixed)[0]
            far_target = int(targets[np.argmax(dist[targets])])
            # greedy shortest path from u0 to far_target in Omega_4
            v = far_target
            rev = []
            while int(dist[v]) > 0:
                r = int(dist[v])
                for sym in range(4):
                    u = int(G[INV[sym]][v])
                    if int(dist[u]) == r - 1:
                        rev.append(sym)
                        v = u
                        break
            path = tuple(reversed(rev))
            # verify path maps u0 -> far_target in Omega_4
            p = u0
            for sym in path:
                p = int(G[sym][p])
            path_ok = (p == far_target)
            inv_path = tuple(INV[c] for c in reversed(path))
            conj_seq = path + tuple(wseq) + inv_path
            conj_perm = apply_word(G5, N5, conj_seq)
            conj_blocks_same = np.array_equal(
                conj_perm // m_fiber,
                np.arange(N5, dtype=np.int32) // m_fiber)
            conj_support = []
            for b in range(N5 // m_fiber):
                idxs = np.arange(b * m_fiber, (b + 1) * m_fiber,
                                 dtype=np.int32)
                if not np.array_equal(conj_perm[idxs], idxs):
                    conj_support.append(b)
            conj_commutes = bool(
                np.array_equal(X5[conj_perm], conj_perm[X5]))
            conj_ok = (
                conj_blocks_same and len(conj_support) == 1
                and bool(fixed4[conj_support[0]])
                and conj_support[0] != support_blocks[0]
                and conj_commutes)
            exact_j5_checks = dict(
                word_length=len(wseq),
                seed_support_block=support_blocks[0],
                seed_support_fixed=bool(fixed4[support_blocks[0]]),
                seed_projection_identity=bool(blocks_same),
                seed_commutes_with_X5=commutes,
                seed_ok=seed_ok,
                far_target_block=far_target,
                far_target_distance=int(dist[far_target]),
                path_length=len(path),
                path_ok=path_ok,
                conjugate_word_length=len(conj_seq),
                conjugate_support_block=conj_support[0] if conj_support else None,
                conjugate_support_fixed=(
                    bool(fixed4[conj_support[0]]) if conj_support else False),
                conjugate_commutes_with_X5=conj_commutes,
                conjugate_ok=conj_ok,
                note=(
                    "Exact permutation check in W_5 on 15120 points; the "
                    "conjugate has word length <= L0+2r and support at a "
                    "different fixed point."
                ),
            )

    out = dict(
        source="routeB33_conjugate_family",
        statement=(
            "Conjugating one RB108/RB110 single-block split by short words "
            "moves its support to all fixed points of X_{j-1} reachable in "
            "the Schreier graph; products of distinct supports give distinct "
            "commuting elements of K_j^alpha with binomial ball growth."
        ),
        levels=level_results,
        exact_j5_verification=exact_j5_checks,
        seconds=round(time.time() - t0, 2),
    )
    (ROOT / "output" / "routeB33_conjugate_family.json").write_text(
        json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "levels": {
            k: {
                "Omega_block": v["Omega_block"],
                "reached_fixed": v["reached_fixed"],
                "total_fixed": v["total_fixed"],
                "max_distance": v["max_distance"],
                "sample_R_1000": [r for r in v["R_lower_bounds"]
                                  if r["R"] == 1000][0],
                "sample_R_10000": [r for r in v["R_lower_bounds"]
                                   if r["R"] == 10000][0],
            }
            for k, v in level_results.items()
        },
        "exact_j5_verification": exact_j5_checks,
        "seconds": out["seconds"],
    }, indent=1))


if __name__ == "__main__":
    main()
