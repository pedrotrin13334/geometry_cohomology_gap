#!/usr/bin/env python3
"""Route B22 D5 lift obstruction probe for kernel powers X4^27, X4^54."""
from __future__ import annotations
import json
import sys
import time
from itertools import permutations
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def perminv(a):
    r = [0] * len(a)
    for i, v in enumerate(a):
        r[v] = i
    return tuple(r)


def cycles_of(p):
    n = len(p)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            cyc = []
            j = i
            while not seen[j]:
                seen[j] = True
                cyc.append(j)
                j = p[j]
            out.append(cyc)
    return out


def main():
    t0 = time.time()
    # Build X4 (degree1680) and X5 (degree15120).
    ms4 = {d: d + 4 for d in range(1, 5)}
    gx4, _ = build_gens(4, ms4)
    X4 = np.array(gx4, dtype=np.uint16)
    ms5 = {d: d + 4 for d in range(1, 6)}
    gx5, _ = build_gens(5, ms5)
    X5 = np.array(gx5, dtype=np.uint16)
    Nblock = 1680
    m = 9
    N5 = 15120

    def power_perm(p, e):
        # Composition convention p^e; here p array, compose p[q[i]]
        R = np.arange(len(p), dtype=np.uint16)
        B = p.copy()
        while e:
            if e & 1:
                R = R[B]
            B = B[B]
            e //= 2
        return R

    qX = tuple(int(v) for v in X4)
    cycles = cycles_of(qX)
    X5i = np.argsort(X5).astype(np.uint32)
    # Local sections of X5 relative top X4
    base_t = tuple(range(m))
    Xsec = []
    for u in range(Nblock):
        tb = qX[u]
        sec = tuple(int(X5[u * m + r]) - tb * m for r in range(m))
        Xsec.append(sec)
    nz = [u for u, s in enumerate(Xsec) if s != base_t]
    assert nz == [0], nz

    # A9 group list for brute base-cycle solve.
    A9 = []
    for p in permutations(range(9)):
        # parity
        inv = 0
        for i in range(9):
            for j in range(i + 1, 9):
                if p[i] > p[j]:
                    inv ^= 1
        if inv == 0:
            A9.append(tuple(p))

    def test_lift(q):
        # base-identity lift h into W5
        h = np.empty(N5, dtype=np.uint16)
        for u in range(Nblock):
            qu = int(q[u])
            h[u * m:(u + 1) * m] = qu * m + np.arange(m, dtype=np.uint16)
        hi = np.argsort(h).astype(np.uint16)
        c = h[X5]
        c = c[hi]
        c = c[X5i]
        ci = np.argsort(c).astype(np.uint16)
        t_arr = hi[ci]
        t_arr = t_arr[h]
        # extract sections
        tsec = []
        for u in range(Nblock):
            blk = t_arr[u * m:(u + 1) * m]
            if any(int(v) // m != u for v in blk):
                return False, "top_not_identity"
            tsec.append(tuple(int(v) - u * m for v in blk))

        bad = 0
        for cyc in cycles:
            if 0 not in cyc:
                # s_u = t_u s_v; start id at cyc0, propagate
                s = {cyc[0]: base_t}
                ok_cycle = True
                # propagate around cycle excluding final closure
                for i in range(len(cyc) - 1):
                    v = cyc[i]
                    u = cyc[i + 1]
                    s[u] = compose(tsec[u], s[v])
                # final edge v=last -> u=cyc0: s_first = t_first f_last s_last f_last^-1
                v = cyc[-1]
                u = cyc[0]
                fv = Xsec[v]
                fvi = perminv(fv)
                rhs = compose(compose(compose(tsec[u], fv), s[v]), fvi)
                if rhs != base_t:
                    bad += 1
            else:
                # base cycle; compute affine map s0 -> sL s0 sR by iterating all edges
                sL = base_t
                sR = base_t
                L = len(cyc)
                for i in range(L):
                    v = cyc[i]
                    u = cyc[(i + 1) % L]
                    fv = Xsec[v]
                    fvi = perminv(fv)
                    sL = compose(compose(tsec[u], fv), sL)
                    sR = compose(sR, fvi)
                # closure s0 = sL s0 sR; solve by brute A9
                found = False
                for s0 in A9:
                    if compose(compose(sL, s0), sR) == s0:
                        found = True
                        break
                if not found:
                    bad += 1
        return (bad == 0), f"bad_cycles={bad}"

    results = []
    for e in (27, 54):
        q = power_perm(X4, e)
        ok, msg = test_lift(q)
        results.append(dict(exponent=e, liftable=ok, message=msg,
                            seconds=round(time.time() - t0, 2)))
        print("exponent", e, "ok", ok, msg, flush=True)
    out = dict(
        source="routeB22_lift_D5_probe",
        tested=[r for r in results],
        all_tested_lift=(all(r["liftable"] for r in results)),
        seconds=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB22_lift_D5_probe.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
