#!/usr/bin/env python3
"""Route B24 light D6 lift probe for kernel powers X5^81, X5^162."""
from __future__ import annotations
import json
import sys
import time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens
from routeB23_D5_full_test import (
    cycles_with_map, build_Xsec, solve_sections, extract_sections,
)


def power_perm(p, e):
    R = np.arange(len(p), dtype=np.uint16)
    B = p.copy()
    while e:
        if e & 1:
            R = R[B]
        B = B[B]
        e //= 2
    return R


def obstruction_target_sections32(q, Xarr, m):
    Nblock = len(q)
    N = Nblock * m
    h = np.empty(N, dtype=np.uint32)
    for u in range(Nblock):
        qu = int(q[u])
        h[u * m:(u + 1) * m] = qu * m + np.arange(m, dtype=np.uint32)
    hi = np.argsort(h).astype(np.uint32)
    X = Xarr.astype(np.uint32, copy=False)
    Xi = np.argsort(X).astype(np.uint32)
    c = h[X]
    c = c[hi]
    c = c[Xi]
    ci = np.argsort(c).astype(np.uint32)
    t_arr = hi[ci]
    t_arr = t_arr[h]
    return extract_sections(t_arr, Nblock, m)


def main():
    t0 = time.time()
    ms5 = {d: d + 4 for d in range(1, 6)}
    gx5, _ = build_gens(5, ms5)
    X5 = np.array(gx5, dtype=np.uint16)
    ms6 = {d: d + 4 for d in range(1, 7)}
    gx6, _ = build_gens(6, ms6)
    X6 = np.array(gx6, dtype=np.uint32)

    qX5 = tuple(int(v) for v in X5)
    cycles5 = cycles_with_map(qX5)
    Xsec6 = build_Xsec(X6, qX5, 10)

    results = []
    for e in (81, 162):
        q = power_perm(X5, e).astype(np.uint16)
        tsec = obstruction_target_sections32(q, X6, 10)
        if tsec is None:
            results.append(dict(exponent=e, liftable=False, reason="top_not_identity"))
        else:
            sol = solve_sections(tsec, cycles5, Xsec6, 10)
            results.append(dict(
                exponent=e, liftable=(sol is not None),
                reason=("ok" if sol is not None else "not_coboundary"),
                elapsed=round(time.time() - t0, 2),
            ))
        print(results[-1], flush=True)
    out = dict(
        source="routeB24_lift_D6_probe",
        tested=results,
        all_tested_lift=all(r["liftable"] for r in results),
        seconds=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB24_lift_D6_probe.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
