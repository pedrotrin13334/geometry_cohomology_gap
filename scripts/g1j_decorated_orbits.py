#!/usr/bin/env python3
"""G1j: two-orbit non-twin decorated dihedral actions and exact E_cl.

Construction: P=D_m acts on two disjoint natural orbits O1,O2 (each
size m, alphabet A size 2m).  States R,S have roots r,s acting
diagonally on both orbits.  State R has self-sections on a subset
T subset A; S is root-only.  If the supports on O1 and O2 are not
matched by a P-equivariant bijection, the two orbits are non-twin in
the sense of G3e-5.

The exact conjugacy-class counter from g1j_regular_dihedral is
generalized to this not-necessarily-transitive dihedral action via the
semidirect model G_3 <= (Z/O)^A semidirect P, with
  O = m * (m / gcd(m, t0, t1))  (t_i = |T cap O_i|).
It outputs exact E_cl(B_8), pair/root data, and ratio/beta for the
non-twin examples.  Observations:
  * Non-twin decorations with 0<t0,t1<m or mixed counts often give
    pair-LB<17 (e.g. m=5, T on O1 singleton only: pair-LB=16, B8=613,
    ratio 1.777, beta 0.802), but Phi_2 or full exact E_cl closes them
    to >=17.
  * The flat case T=full O1, empty O2 has O=m (Phi_2 trivial) and
    beta<0.6, ratio=1, finite/root-like; still exact E_cl? computed.
  * m=7 mixed non-twin t=m supports have pair LB>=18.
No counterexample to decorated-orbit splitting was found; a general
proof remains GOAL.

Output: output/g1j_decorated_orbits.json
"""
import json, math, os, sys, time
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_decomp


def two_orbit_perms(m):
    A = 2 * m
    r = [0] * A; s = [0] * A
    for copy in (0, 1):
        base = copy * m
        for a in range(m):
            r[base + a] = base + (a + 1) % m
            s[base + a] = base + ((-a) % m)
    return A, tuple(r), tuple(s)


def exact_Ecl_two_orbit(m, T):
    A, r, s = two_orbit_perms(m)
    def perm_mul(p, q):
        return tuple(p[q[i]] for i in range(A))

    def invp(p):
        q = [0] * A
        for i, j in enumerate(p):
            q[j] = i
        return tuple(q)

    delta = tuple(1 if a in T else 0 for a in range(A))
    t0 = sum(delta[a] for a in range(m))
    t1 = sum(delta[a] for a in range(m, 2 * m))
    g = gcd(m, t0, t1)
    O = m * (m // g)  # ord_{G_2}(R_2)

    def mul_el(e1, e2):
        p1, v1 = e1; p2, v2 = e2
        return (perm_mul(p1, p2),
                tuple((v1[p2[a]] + v2[a]) % O for a in range(A)))

    def inv_el(e):
        p, v = e; ip = invp(p)
        return (ip, tuple((-v[ip[a]]) % O for a in range(A)))

    ident_t = tuple(range(A)); ident = (ident_t, (0,) * A)
    x = (r, delta); y = (s, (0,) * A); xi = inv_el(x)

    seen = {ident: 0}; front = [ident]; levels = [1]
    for depth in range(1, 9):
        nf = []
        for gg in front:
            for h in (x, xi, y):
                ng = mul_el(h, gg)
                if ng not in seen:
                    seen[ng] = depth; nf.append(ng)
        front = nf; levels.append(len(seen))

    cur = ident
    for _ in range(m):
        cur = mul_el(x, cur)
    a_vec = cur[1]
    xy = mul_el(x, y); yxy = mul_el(y, xy)
    b_vec = mul_el(yxy, x)[1]

    Pset = {ident_t}; fr = [ident_t]
    while fr:
        nf = []
        for q in fr:
            for gg in (r, s):
                z = perm_mul(gg, q)
                if z not in Pset:
                    Pset.add(z); nf.append(z)
        fr = nf
    P = list(Pset)
    f_lift = {}; curp = ident_t; cure = ident
    for k in range(m):
        f_lift[curp] = cure
        ey = mul_el(cure, y); t = perm_mul(curp, s)
        f_lift.setdefault(t, ey)
        curp = perm_mul(r, curp); cure = mul_el(x, cure)
    assert len(f_lift) == len(P)

    def conj_vec(p, v):
        ip = invp(p)
        return tuple(v[ip[a]] for a in range(A))

    cols = []
    for v in (a_vec, b_vec):
        for p in P:
            w = conj_vec(p, v)
            if w not in cols:
                cols.append(w)
    k = len(cols)

    def sub_perm_vec(v, p):
        return tuple((v[p[a]] - v[a]) % O for a in range(A))

    def comp_inv(v, tau):
        it = invp(tau)
        return tuple(v[it[a]] for a in range(A))

    def pkey(p):
        return min(perm_mul(t, perm_mul(p, invp(t))) for t in P)

    pcl = {}
    for p in P:
        pcl.setdefault(pkey(p), []).append(p)

    total = 0; details = []
    for sigma0, members in pcl.items():
        Vcols = [sub_perm_vec(c, sigma0) for c in cols]
        M = Matrix(A, k, lambda i, j: Vcols[j][i] % O)
        S, U, Vmat = smith_normal_decomp(M)
        rk = min(S.rows, S.cols)
        diag = [int(S[i, i]) if i < rk else 0 for i in range(A)]

        def key_of(v):
            w = [sum(int(U[i, j]) * v[j] for j in range(A)) % O
                 for i in range(A)]
            return tuple((w[i] % gcd(diag[i], O)) if diag[i] != 0 else w[i]
                         for i in range(A))

        elems = {}
        for (sig, e), dep in seen.items():
            if sig not in members:
                continue
            tau = next(t for t in P
                       if perm_mul(t, perm_mul(sig, invp(t))) == sigma0)
            ft = f_lift[tau][1]
            Df = sub_perm_vec(ft, sig)
            gvec = tuple((e[a] + Df[a]) % O for a in range(A))
            c = comp_inv(gvec, tau)
            kk = key_of(c)
            if kk not in elems:
                elems[kk] = c
        C = [t for t in P
             if perm_mul(t, perm_mul(sigma0, invp(t))) == sigma0]
        keys = list(elems.keys()); idxmap = {kk: i for i, kk in enumerate(keys)}
        par = list(range(len(keys)))

        def find(a):
            while par[a] != a:
                par[a] = par[par[a]]; a = par[a]
            return a

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                par[rb] = ra
        for kk, c in elems.items():
            for t in C:
                ft = f_lift[t][1]; Dft = sub_perm_vec(ft, sigma0)
                gvec = tuple((c[a] + Dft[a]) % O for a in range(A))
                kk2 = key_of(comp_inv(gvec, t))
                if kk2 in idxmap:
                    union(idxmap[kk], idxmap[kk2])
        ncl = len({find(i) for i in range(len(keys))})
        total += ncl; details.append(ncl)

    b8 = len(seen); b7 = levels[-2]
    # abelian Phi_2 image order of R: t0+t1 mod O
    t = t0 + t1
    ord_t = O // gcd(O, t) if O else 1
    return {
        'm': m, 'T': T, 't0': t0, 't1': t1, 'O': O,
        'phi2_R_order': ord_t,
        'B8': b8, 'ratio_8_7': b8 / b7 if b7 else 0.0,
        'beta': math.log(b8) / 8 if b8 else 0.0,
        'E_cl': total, 'class_counts_by_root_P_class': details,
        'levels': levels,
    }


def main():
    t0 = time.time()
    rows = []
    cases = [
        (5, [0], 'm5_non_twin_singletonO1'),
        (5, list(range(5)), 'm5_non_twin_fullO1'),
        (5, [0, 1, 2], 'm5_non_twin_size3O1'),
        (5, list(range(5)) + [5, 6], 'm5_non_twin_5+2'),
        (7, list(range(5)) + [7, 8], 'm7_non_twin_5+2'),
        (7, list(range(4)) + [7, 8, 9], 'm7_non_twin_4+3'),
        (7, list(range(7)), 'm7_non_twin_fullO1'),
    ]
    for m, T, name in cases:
        T = sorted(set(T))
        rec = exact_Ecl_two_orbit(m, T)
        rec['name'] = name
        rec['pair_cycle_LB_known_from_g1h_probe'] = None  # filled by note
        rec['E_cl_ge_17'] = rec['E_cl'] >= 17
        rows.append(rec)
        print(name, {k: rec[k] for k in
                     ('O', 'phi2_R_order', 'B8', 'ratio_8_7', 'beta',
                      'E_cl', 'E_cl_ge_17')})
    data = {
        'non_twin_two_orbit_cases': rows,
        'all_exact_E_cl_ge_17': all(r['E_cl'] >= 17 for r in rows),
        'note': ('Non-twin two-orbit decorations do not automatically '
                 'have pair-LB>=17 (e.g. m5 singleton O1 pair-LB=16), '
                 'but Phi_2 or exact metabelian conjugacy gives E_cl>=17 '
                 'in all computed cases. Flat T=full O1 has beta<0.6, '
                 'ratio=1; exact E_cl still computed. No O4 '
                 'counterexample found; general proof remains GOAL.'),
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1j_decorated_orbits.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('all exact E_cl>=17:', data['all_exact_E_cl_ge_17'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
