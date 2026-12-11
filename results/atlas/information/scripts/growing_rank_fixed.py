#!/usr/bin/env python3
"""Three-axis data for the growing-rank family A5 wr S_n.

The generating set is fixed for every n:
  base1  (0,1,2) in the first block
  base2  (0,1,2,3,4) in the first block
  top_t  swap block 0 and block 1
  top_c  cycle the n blocks

This avoids the generating-set change that the generic WreathProduct
generators introduce.

The cloud coordinate is the exact class exponent
  alpha_n = log p_5(n) / log(60^n n!),
where p_5(n) is the number of 5-coloured partitions of n.

The extension coordinate is the action defect of
  1 -> A5^n -> A5 wr S_n -> S_n -> 1,
which is log2(n!) because the action on the base is the defining action of S_n.
"""

from __future__ import annotations

import csv
import importlib.util
import math
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"

spec = importlib.util.spec_from_file_location(
    "gibbs", Path(__file__).parent / "gibbs_entropy.py"
)
gibbs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gibbs)


def block_perm(n, block, perm):
    """Apply perm (0-based local positions) to one block, identity elsewhere."""
    p = list(range(5 * n))
    base = 5 * block
    for i, j in enumerate(perm):
        p[base + i] = base + j
    return p


def top_transposition(n):
    p = list(range(5 * n))
    for i in range(5):
        p[i], p[5 + i] = 5 + i, i
    return p


def top_cycle(n):
    p = list(range(5 * n))
    for b in range(n):
        target = (b + 1) % n
        for i in range(5):
            p[5 * b + i] = 5 * target + i
    return p


def generators(n):
    return [
        block_perm(n, 0, [1, 2, 0, 3, 4]),
        block_perm(n, 0, [1, 2, 3, 4, 0]),
        top_transposition(n),
        top_cycle(n),
    ]


def coloured_partitions(c, nmax):
    """Number of c-coloured partitions of n, for n up to nmax."""
    # product_l (1 - x^l)^(-c), recurrence
    p = [0] * (nmax + 1)
    p[0] = 1
    sigma = [0] * (nmax + 1)
    for n in range(1, nmax + 1):
        sigma[n] = sum(d for d in range(1, n + 1) if n % d == 0)
    for n in range(1, nmax + 1):
        p[n] = sum(c * sigma[k] * p[n - k] for k in range(1, n + 1)) // n
    return p


def main():
    nmax = 20
    p5 = coloured_partitions(5, nmax)
    rows = []
    for n in range(2, nmax + 1):
        perms = generators(n)
        N = 5 * n
        k = len(perms)
        theta_u = [1.0 / k] * k
        theta_skew = [0.5] + [0.5 / (k - 1)] * (k - 1)
        L0 = gibbs.laplacian(perms, theta_u, N)
        v0, q0, Z0, _, _, m2, trL = gibbs.gibbs_data(L0)
        heat = m2 - (trL / N) ** 2
        Ls = gibbs.laplacian(perms, theta_skew, N)
        vs, qs, Zs, _, _, m2s, _ = gibbs.gibbs_data(Ls)
        H = gibbs.relative_entropy_bits(Ls, L0, vs, qs, Zs, v0, q0, Z0)
        # Kubo-Mori in direction (e1 - e2)/sqrt2
        direction = [0.0] * k
        direction[0] = 1.0 / math.sqrt(2.0)
        direction[1] = -1.0 / math.sqrt(2.0)
        km = gibbs.curvature_bits(perms, theta_u, direction, N)
        order_log2 = n * math.log2(60) + math.log2(math.factorial(n))
        alpha = math.log(p5[n]) / (order_log2 * math.log(2.0)) if p5[n] > 0 else None
        rows.append(
            {
                "name": "growing_rank_A5",
                "n": n,
                "N": N,
                "generators": k,
                "m2": m2,
                "entropy_bits": H,
                "heat_capacity": heat,
                "kubo_mori_bits": km,
                "class_number": p5[n],
                "order_log2": order_log2,
                "alpha": alpha,
                "extension_Ialpha": math.log2(math.factorial(n)),
                "extension_split": 1,
            }
        )
        print(
            f"n={n:2d} N={N:3d} H={H:.6f} q={heat:.6f} "
            f"k={p5[n]} alpha={alpha:.6f} Ia={math.log2(math.factorial(n)):.3f}"
        )

    out = DATA / "growing_rank_axis.tsv"
    cols = list(rows[0].keys())
    with out.open("w") as fh:
        fh.write("\t".join(cols) + "\n")
        for r in rows:
            fh.write("\t".join(str(r[c]) for c in cols) + "\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
