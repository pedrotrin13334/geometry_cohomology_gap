#!/usr/bin/env python3
"""Compare the level Gibbs state with the Bernoulli KMS state.

The Laplacian Gibbs state is a state on the matrix algebra of the level.
The KMS/Bernoulli state restricts to a probability measure on the level.
The relevant comparison is therefore the position diagonal of the Gibbs
state, not the density-matrix relative entropy between two Gibbs states.

For the Grigorchuk group and levels 1 to 10 this script computes:

  D(p0 || u)   relative entropy of the uniform-weight diagonal to uniform
  D(p  || u)   the same for the skew weights
  D(p  || p0)  the two diagonals against each other
  q            heat capacity at uniform weights

and reads the density-matrix Gibbs information from `gibbs_entropy`.
"""

from __future__ import annotations

import csv
import math
import sqlite3
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
ACTIONS = DATA / "level_actions_all.txt"
TSV = DATA / "kms_comparison.tsv"


def parse_actions(name):
    fam = {}
    for line in ACTIONS.read_text().splitlines():
        if not line.startswith("ACT\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 6 or parts[1] != name:
            continue
        _, _, _, n, gen, images = parts
        perm = [int(x) - 1 for x in images.split(",")]
        fam.setdefault(int(n), {})[int(gen)] = perm
    return {n: [fam[n][i] for i in sorted(fam[n])] for n in fam}


def laplacian(perms, theta, N):
    L = np.eye(N, dtype=np.float64)
    idx = np.arange(N)
    for p, t in zip(perms, theta):
        L[p, idx] -= 0.5 * t
        L[idx, p] -= 0.5 * t
    return L


def diagonal(L):
    vals, vecs = np.linalg.eigh(L)
    vals = np.clip(vals, 0.0, None)
    Z = np.exp(-vals).sum()
    rho = vecs @ np.diag(np.exp(-vals) / Z) @ vecs.T
    return np.diag(rho).real


def kl(p, q):
    val = float(np.sum(p * np.log2(p / q)))
    return max(0.0, val)


def main():
    acts = parse_actions("grigorchuk")
    con = sqlite3.connect(DB)
    rows = []
    for n, perms in sorted(acts.items()):
        N = len(perms[0])
        k = len(perms)
        if N > 1024:
            continue
        th0 = [1.0 / k] * k
        th = [0.5] + [0.5 / (k - 1)] * (k - 1)
        p0 = diagonal(laplacian(perms, th0, N))
        p = diagonal(laplacian(perms, th, N))
        u = np.ones(N) / N
        q = con.execute(
            "SELECT entropy_bits FROM gibbs_entropy "
            "WHERE name='grigorchuk' AND n=? AND weight='skew'", (n,)
        ).fetchone()
        gibbs_info = q[0] if q else None
        rows.append({
            "name": "grigorchuk",
            "n": n,
            "n_vertices": N,
            "generators": k,
            "diag_uniform_bernoulli_bits": kl(p0, u),
            "diag_skew_bernoulli_bits": kl(p, u),
            "diag_skew_uniform_bits": kl(p, p0),
            "diag_uniform_range": float(p0.max() - p0.min()),
            "gibbs_information_bits": gibbs_info,
        })
    con.close()

    with TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    print("n  D(p0||u)     D(p||u)      D(p||p0)     Gibbs bits")
    for r in rows:
        print(f"{r['n']:2d} {r['diag_uniform_bernoulli_bits']:.8f} "
              f"{r['diag_skew_bernoulli_bits']:.8f} "
              f"{r['diag_skew_uniform_bits']:.8f} "
              f"{r['gibbs_information_bits']:.6f}")
    print("kms_comparison:", len(rows), "rows")


if __name__ == "__main__":
    main()
