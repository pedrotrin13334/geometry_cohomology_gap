#!/usr/bin/env python3
"""Gibbs relative entropy for the level actions exported by GAP.

Reads data/level_actions.txt (ACT lines) and computes, for each family,
level and weight:

  m2              the second moment tr(L^2)/N
  entropy_bits    (1/ln 2) D_rel(rho(theta) || rho(uniform))
  heat_capacity   F''(0) at uniform weights, in nats
  kubo_mori_bits  second derivative of the entropy in the direction
                  (e1 - e2)/sqrt(2), in bits
  kubo_mori_nats  the same in nats

The reference implementation is the Paper B script for the Grigorchuk and
Basilica towers.  This script generalizes it to any exported level action.
"""

from __future__ import annotations

import json
import math
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parent.parent / "data"
ACTIONS = DATA / "level_actions_all.txt"
OUT = DATA / "gibbs_entropy.tsv"
OUT_JSON = DATA / "gibbs_entropy.json"

MAX_VERTICES = 1024
KUBO_MAX_VERTICES = 256


def parse_actions(path):
    families = {}
    with path.open() as fh:
        for line in fh:
            if not line.startswith("ACT\t"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) != 6:
                continue
            _, name, degree, n, gen, images = parts
            degree = int(degree)
            n = int(n)
            gen = int(gen)
            perm = [int(x) - 1 for x in images.split(",")]
            key = (name, degree)
            families.setdefault(key, {"degree": degree, "levels": {}})
            fam = families[key]
            fam["levels"].setdefault(n, {})[gen] = perm
    # convert generator dicts to sorted lists
    for fam in families.values():
        for n in fam["levels"]:
            gens = fam["levels"][n]
            fam["levels"][n] = [gens[i] for i in sorted(gens)]
    return families


def laplacian(perms, theta, N):
    L = np.eye(N, dtype=np.float64)
    for p, t in zip(perms, theta):
        if t == 0.0:
            continue
        idx = np.arange(N)
        L[p, idx] -= 0.5 * t
        L[idx, p] -= 0.5 * t
    return L


def gibbs_data(L):
    vals, vecs = np.linalg.eigh(L)
    vals = np.clip(vals, 0.0, None)
    Z = np.exp(-vals).sum()
    rho_diag = np.exp(-vals) / Z
    tr_rho_L = float((rho_diag * vals).sum())
    m2 = float((vals**2).sum() / len(vals))
    tr_L = float(vals.sum())
    return vals, vecs, Z, rho_diag, tr_rho_L, m2, tr_L


def relative_entropy_bits(L, L0, vals, vecs, Z, vals0, vecs0, Z0):
    # tr(rho L0) = sum_i rho_diag_i * (Q^T L0 Q)_{ii}
    M = vecs.T @ L0 @ vecs
    rho_diag = np.exp(-vals) / Z
    tr_rho_L0 = float((rho_diag * np.diag(M)).sum())
    tr_rho_L = float((rho_diag * vals).sum())
    D = tr_rho_L0 - tr_rho_L + math.log(Z0 / Z)
    return D / math.log(2.0)


def curvature_bits(perms, theta0, direction, N, t=0.01):
    theta_p = [a + t * b for a, b in zip(theta0, direction)]
    theta_m = [a - t * b for a, b in zip(theta0, direction)]
    if min(theta_p) <= 0 or min(theta_m) <= 0:
        return None
    L0 = laplacian(perms, theta0, N)
    v0, q0, Z0, _, _, _, _ = gibbs_data(L0)
    vals0, vecs0 = v0, q0
    def h(theta):
        L = laplacian(perms, theta, N)
        vals, vecs, Z, _, _, _, _ = gibbs_data(L)
        return relative_entropy_bits(L, L0, vals, vecs, Z, vals0, vecs0, Z0)
    hp = h(theta_p)
    hm = h(theta_m)
    h0 = relative_entropy_bits(L0, L0, vals0, vecs0, Z0, vals0, vecs0, Z0)
    return (hp - 2 * h0 + hm) / (t * t)


def main():
    families = parse_actions(ACTIONS)
    print(f"families: {len(families)}")
    rows = []
    spectra = {}
    for (name, degree), fam in sorted(families.items()):
        for n in sorted(fam["levels"]):
            perms = fam["levels"][n]
            k = len(perms)
            N = len(perms[0])
            if N > MAX_VERTICES:
                continue
            if any(len(p) != N for p in perms):
                print(f"skip {name} n={n}: inconsistent permutation lengths")
                continue
            t0 = time.time()
            theta_unif = [1.0 / k] * k
            L0 = laplacian(perms, theta_unif, N)
            vals0, vecs0, Z0, _, _, m2, trL = gibbs_data(L0)
            heat = m2 - (trL / N) ** 2
            spectra[(name, n)] = {
                "degree": degree,
                "N": N,
                "generators": k,
                "m2": m2,
                "eigenvalues": [float(x) for x in vals0],
            }

            # paper weights where available, otherwise uniform and skew
            weights = {"uniform": theta_unif}
            if name == "grigorchuk" and k == 4:
                weights["paper"] = [0.4, 0.3, 0.2, 0.1]
            elif name == "basilica" and k == 2:
                weights["paper"] = [0.7, 0.3]
            if k == 2:
                weights["skew"] = [0.7, 0.3]
            elif k == 3:
                weights["skew"] = [0.5, 0.25, 0.25]
            elif k >= 4:
                weights["skew"] = [0.5] + [0.5 / (k - 1)] * (k - 1)

            for wname, theta in weights.items():
                L = laplacian(perms, theta, N)
                vals, vecs, Z, _, _, m2w, _ = gibbs_data(L)
                H = relative_entropy_bits(L, L0, vals, vecs, Z, vals0, vecs0, Z0)
                rows.append(
                    {
                        "name": name,
                        "degree": degree,
                        "n": n,
                        "N": N,
                        "generators": k,
                        "weight": wname,
                        "theta": ",".join(f"{x:.10g}" for x in theta),
                        "m2": m2w,
                        "entropy_bits": H,
                        "heat_capacity": heat if wname == "uniform" else None,
                        "seconds": time.time() - t0,
                    }
                )
                print(f"{name:20s} n={n:2d} {wname:8s} H={H:.8f} m2={m2w:.8f}")

            # Kubo-Mori curvature at uniform, direction (e1 - e2)/sqrt2
            if k >= 2 and N <= KUBO_MAX_VERTICES:
                direction = [0.0] * k
                direction[0] = 1.0 / math.sqrt(2.0)
                direction[1] = -1.0 / math.sqrt(2.0)
                km_bits = curvature_bits(perms, theta_unif, direction, N)
                km_nats = km_bits * math.log(2.0) if km_bits is not None else None
                rows.append(
                    {
                        "name": name,
                        "degree": degree,
                        "n": n,
                        "N": N,
                        "generators": k,
                        "weight": "kubo_mori_uniform",
                        "theta": "curvature",
                        "m2": m2,
                        "entropy_bits": None,
                        "heat_capacity": heat,
                        "kubo_mori_bits": km_bits,
                        "kubo_mori_nats": km_nats,
                        "seconds": time.time() - t0,
                    }
                )
                print(f"{name:20s} n={n:2d} kubo_mori {km_bits}")

    # TSV
    cols = [
        "name", "degree", "n", "N", "generators", "weight", "theta",
        "m2", "entropy_bits", "heat_capacity", "kubo_mori_bits",
        "kubo_mori_nats", "seconds",
    ]
    with OUT.open("w") as fh:
        fh.write("\t".join(cols) + "\n")
        for row in rows:
            fh.write(
                "\t".join("" if row.get(c) is None else str(row.get(c)) for c in cols)
                + "\n"
            )
    OUT_JSON.write_text(json.dumps({"rows": rows, "spectra": {f"{k[0]}|{k[1]}": v for k, v in spectra.items()}}, indent=2))
    print(f"wrote {OUT}")
    print(f"wrote {OUT_JSON}")


if __name__ == "__main__":
    main()
