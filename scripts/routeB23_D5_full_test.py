#!/usr/bin/env python3
"""Route B23 full D5 centralizer surjectivity test.

1. Extract 128 stored generators of C_{W3}(X).
2. Solve the A8 cycle coboundary to build centralizing lifts in W4.
3. Add explicit generators of K4^alpha = C_{A8}(a8) x A8^{109}.
4. Test every generator's base-identity lift into W5 for centralizing lift
   using exact A9 cycle coboundary test (efficient conjugacy criterion).

Writes output/routeB23_D5_full_test.json. Single-threaded, bounded GAP query.
"""
from __future__ import annotations
import json
import re
import subprocess
import sys
import time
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


def cycles_with_map(p):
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


def cycle_type(p):
    return tuple(sorted(len(c) for c in cycles_with_map(p)))


def parity(p):
    inv = 0
    n = len(p)
    for i in range(n):
        for j in range(i + 1, n):
            if p[i] > p[j]:
                inv ^= 1
    return inv


def find_even_conjugator(A, B):
    """Return s even with s B s^-1 = A, or None."""
    if cycle_type(A) != cycle_type(B):
        return None
    cA = cycles_with_map(A)
    cB = cycles_with_map(B)
    byA = {}
    byB = {}
    for c in cA:
        byA.setdefault(len(c), []).append(c)
    for c in cB:
        byB.setdefault(len(c), []).append(c)
    # initial mapping pairing cycles in order
    mapping = {}
    # also remember which B cycles mapped to which A cycles for parity flips
    assignments = {}
    for length in sorted(byA):
        la = byA[length]
        lb = byB[length]
        if len(la) != len(lb):
            return None
        for i, cb in enumerate(lb):
            ca = la[i]
            assignments[(length, i)] = ca
            for j, x in enumerate(cb):
                mapping[x] = ca[j % length]
    h = [mapping[i] for i in range(len(A))]
    if parity(h) == 0:
        return tuple(h)
    # Try to flip parity by an odd centralizer element of B.
    # 1) If an even-length cycle exists, rotate its image by 1 (changes
    # conjugator by an odd cycle rotation).
    for length in sorted(byA):
        if length % 2 == 0:
            la = byA[length]
            lb = byB[length]
            cb = lb[0]
            ca = la[0]
            # rotate target assignment
            for j, x in enumerate(cb):
                h[x] = ca[(j + 1) % length]
            # verify
            if parity(h) == 0 and compose(compose(tuple(h), B), perminv(tuple(h))) == A:
                return tuple(h)
            # revert
            for j, x in enumerate(cb):
                h[x] = ca[j]
    # 2) If some odd length occurs at least twice, swap their assignments
    for length in sorted(byA):
        if length % 2 == 1 and len(byA[length]) >= 2:
            la = byA[length]
            lb = byB[length]
            cb0, cb1 = lb[0], lb[1]
            ca0, ca1 = la[0], la[1]
            for j, x in enumerate(cb0):
                h[x] = ca1[j]
            for j, x in enumerate(cb1):
                h[x] = ca0[j]
            if parity(h) == 0 and compose(compose(tuple(h), B), perminv(tuple(h))) == A:
                return tuple(h)
            for j, x in enumerate(cb0):
                h[x] = ca0[j]
            for j, x in enumerate(cb1):
                h[x] = ca1[j]
    return None


def solve_sections(tsec, qcycles, Xsec, m):
    """Solve recurrence s_u=t_u f_v s_v f_v^-1 along q-cycles.

    qcycles: cycles of q, with q(cyc[i])=cyc[(i+1)%L].
    Returns dict u->s_u or None.
    """
    ident = tuple(range(m))
    sol = {}
    for cyc in qcycles:
        L = len(cyc)
        if 0 not in cyc:
            s = ident
            sol[cyc[0]] = s
            for i in range(L - 1):
                u = cyc[i + 1]
                v = cyc[i]
                fv = Xsec[v]
                sv = sol[v]
                # s_u = t_u f_v s_v f_v^-1
                sol[u] = compose(compose(compose(tsec[u], fv), sv), perminv(fv))
            # final closure
            v = cyc[-1]
            u = cyc[0]
            fv = Xsec[v]
            rhs = compose(compose(compose(tsec[u], fv), sol[v]), perminv(fv))
            if rhs != ident:
                return None
        else:
            # rotate cycle so block0 first
            k0 = cyc.index(0)
            cyc = cyc[k0:] + cyc[:k0]
            sL = ident
            sR = ident
            for i in range(L):
                v = cyc[i]
                u = cyc[(i + 1) % L]
                fv = Xsec[v]
                fvi = perminv(fv)
                sL = compose(compose(tsec[u], fv), sL)
                sR = compose(sR, fvi)
            # closure s0 = sL s0 sR  <=> sL = s0 sR^-1 s0^-1
            s0 = find_even_conjugator(sL, perminv(sR))
            if s0 is None:
                return None
            # fill forward from s0
            sol[cyc[0]] = s0
            for i in range(L - 1):
                v = cyc[i]
                u = cyc[i + 1]
                fv = Xsec[v]
                sol[u] = compose(compose(compose(tsec[u], fv), sol[v]), perminv(fv))
    return sol


def build_Xsec(Xarr, qX, m):
    Nblock = len(qX)
    secs = []
    for u in range(Nblock):
        tb = qX[u]
        sec = tuple(int(Xarr[u * m + r]) - tb * m for r in range(m))
        assert all(0 <= x < m for x in sec)
        secs.append(sec)
    return secs


def base_perm_from_sections(sol, Nblock, m):
    arr = np.empty(Nblock * m, dtype=np.uint16)
    for u in range(Nblock):
        s = sol.get(u, tuple(range(m)))
        arr[u * m:(u + 1) * m] = u * m + np.array(s, dtype=np.uint16)
    return arr


def lift_base_identity(q, m):
    Nblock = len(q)
    arr = np.empty(Nblock * m, dtype=np.uint16)
    for u in range(Nblock):
        qu = int(q[u])
        arr[u * m:(u + 1) * m] = qu * m + np.arange(m, dtype=np.uint16)
    return arr


def extract_sections(arr, Nblock, m):
    secs = []
    for u in range(Nblock):
        blk = arr[u * m:(u + 1) * m]
        if any(int(v) // m != u for v in blk):
            return None
        secs.append(tuple(int(v) - u * m for v in blk))
    return secs


def obstruction_target_sections(q, Xtop, Xarr, m, cycles, Xsec):
    Nblock = len(q)
    N = Nblock * m
    h = lift_base_identity(q, m)
    hi = np.argsort(h).astype(np.uint16)
    X = Xarr
    Xi = np.argsort(X).astype(np.uint16)
    c = h[X]
    c = c[hi]
    c = c[Xi]
    ci = np.argsort(c).astype(np.uint16)
    t_arr = hi[ci]
    t_arr = t_arr[h]
    return extract_sections(t_arr, Nblock, m)


def main():
    t0 = time.time()
    # GAP generators of C_W3(X)
    ms3 = {d: d + 4 for d in range(1, 4)}
    gx3, gy3 = build_gens(3, ms3)

    def gl(p):
        return "PermList([" + ",".join(str(int(x) + 1) for x in p) + "])"

    script = "\n".join([
        "SizeScreen([1000000,24]);;",
        "x:=" + gl(gx3) + ";;",
        "y:=" + gl(gy3) + ";;",
        "G:=Group(x,y);;",
        "C:=Centralizer(G,x);;",
        "ugs:=GeneratorsOfGroup(C);;",
        'Print("NUG=",Length(ugs),"\\n");',
        'for i in [1..Length(ugs)] do Print("UG",i,"=",ListPerm(ugs[i],210),"\\n"); od;',
        "QUIT;",
    ])
    proc = subprocess.run(["gap", "-q"], input=script, text=True,
                          capture_output=True, timeout=40)
    gens3 = []
    for mre in re.finditer(r"UG(\d+)=\[(.*?)\]", proc.stdout, re.S):
        body = mre.group(2).replace("\n", " ").strip()
        nums = []
        for tok in body.split(","):
            tok = tok.strip()
            if not tok:
                continue
            if ".." in tok:
                a, b = [int(x.strip()) for x in tok.split("..")]
                nums.extend(range(a, b + 1))
            else:
                nums.append(int(tok))
        gens3.append(tuple(x - 1 for x in nums))
    assert len(gens3) == 128 and all(len(p) == 210 for p in gens3)

    # Build X4, X5 arrays
    ms4 = {d: d + 4 for d in range(1, 5)}
    gx4, _ = build_gens(4, ms4)
    X4 = np.array(gx4, dtype=np.uint16)
    ms5 = {d: d + 4 for d in range(1, 6)}
    gx5, _ = build_gens(5, ms5)
    X5 = np.array(gx5, dtype=np.uint16)

    qX3 = tuple(int(v) for v in np.array(gx3, dtype=np.uint16))
    cycles3 = cycles_with_map(qX3)
    Xsec4 = build_Xsec(X4, qX3, 8)
    qX4 = tuple(int(v) for v in X4)
    cycles4 = cycles_with_map(qX4)
    Xsec5 = build_Xsec(X5, qX4, 9)

    # Lift 128 C3 generators to C4
    gens4 = []
    lift_fail = 0
    for q in gens3:
        tsec = obstruction_target_sections(q, qX3, X4, 8, cycles3, Xsec4)
        if tsec is None:
            lift_fail += 1
            continue
        sol = solve_sections(tsec, cycles3, Xsec4, 8)
        if sol is None:
            lift_fail += 1
            continue
        kperm = base_perm_from_sections(sol, 210, 8)
        hbase = lift_base_identity(q, 8)
        hprime = hbase[kperm]
        # verify top projection q and commutation with X4
        # (projection not needed; check commutation)
        X4i = np.argsort(X4).astype(np.uint16)
        hp_i = np.argsort(hprime).astype(np.uint16)
        if not np.array_equal(hprime[X4], X4[hprime]):
            lift_fail += 1
            continue
        gens4.append(hprime)

    # Construct K4^alpha generators
    ident8 = tuple(range(8))
    gA8_1 = list(ident8)
    for i, v in enumerate([0, 1, 2]):
        pass
    # (0 1 2)
    def cyc_perm(n, cyc):
        p = list(range(n))
        for i in range(len(cyc)):
            p[cyc[i]] = cyc[(i + 1) % len(cyc)]
        return tuple(p)
    a8gen = cyc_perm(8, [0, 1, 2])
    b8gen = cyc_perm(8, [0, 2, 3, 4, 5, 6, 7])
    a5_1 = cyc_perm(8, [3, 4, 5])
    a5_2 = cyc_perm(8, [3, 4, 5, 6, 7])
    # base cycle (contains0) generators
    base_cycle = next(c for c in cycles3 if 0 in c)
    for g in (a8gen, a5_1, a5_2):
        sol = {u: g for u in base_cycle}
        kperm = base_perm_from_sections(sol, 210, 8)
        assert np.array_equal(kperm[X4], X4[kperm])
        gens4.append(kperm)
    # nonbase cycles: two A8 generators constant on cycle
    for cyc in cycles3:
        if 0 in cyc:
            continue
        for g in (a8gen, b8gen):
            sol = {u: g for u in cyc}
            kperm = base_perm_from_sections(sol, 210, 8)
            assert np.array_equal(kperm[X4], X4[kperm])
            gens4.append(kperm)

    # Test each gens4 element as base-identity lift into W5
    pass_count = 0
    fail_list = []
    X5i = np.argsort(X5).astype(np.uint16)
    for gi, q4 in enumerate(gens4):
        tsec = obstruction_target_sections(q4, qX4, X5, 9, cycles4, Xsec5)
        if tsec is None:
            fail_list.append((gi, "top_not_identity"))
            continue
        sol = solve_sections(tsec, cycles4, Xsec5, 9)
        if sol is None:
            fail_list.append((gi, "obstruction_not_coboundary"))
            continue
        pass_count += 1
    out = dict(
        source="routeB23_D5_full_test",
        C3_generators=128,
        C3_lift_failures=lift_fail,
        gens4_count=len(gens4),
        gens4_quotient_lifts=len(gens3) - lift_fail,
        gens4_kernel_generators=len(gens4) - (len(gens3) - lift_fail),
        D5_pass_count=pass_count,
        D5_fail_count=len(fail_list),
        D5_fail_examples=fail_list[:10],
        surjective_D5=(pass_count == len(gens4) and lift_fail == 0),
        seconds=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB23_D5_full_test.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
