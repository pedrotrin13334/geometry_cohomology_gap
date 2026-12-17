#!/usr/bin/env python3
"""G1j: exact conjugacy-class analysis of regular dihedral actions.

This addresses item (2) (non-regular/general transitive actions of
nonabelian sparse P) for the regular action of D_m on A=D_m (2m
letters) with standard roots r,s (left multiplication), R self-sections
on T, S root-only.

For odd m the root action on A is transitive.  First-level sections of
G_3 lie in the cyclic subgroup <R_2> of order O; hence
    G_3 <= B semidirect P,  B=(Z/O)^A,
with kernel K <= B generated as a P-module by x^m and yxyx (where
x=R, y=S).  Conjugacy in this metabelian group can be decided exactly
by linear algebra over Z/O:

  * Fix a root P-conjugacy class representative sigma0.
  * An element (sigma,e) in B_8 with sigma P-conjugate to sigma0 is
    canonically moved to root sigma0 via a lift h=(tau,f_tau):
       c = (e + f_tau circ (sigma-1)) circ tau^{-1}.
  * Two canonical vectors c1,c2 over sigma0 are K-conjugate (root
    identity conjugator) iff c1-c2 in V_{sigma0} = (sigma0-1)K.
    The quotient B/V_{sigma0} has an exact invariant key from the
    Smith normal form of the generator matrix of V_{sigma0}.
  * The remaining conjugacy comes from the finite centralizer
    C_P(sigma0) acting affinely on B/V_{sigma0}; count orbits of the
    realized keys.

This script validates the counter against brute-force conjugacy for
regular D_3 (E_cl=66), computes exact E_cl for the low pair-LB regular
cases at m=5,7 (all are >=17!), records ratios/beta/group orders, and
shows that pair-LB/abelian-only screens can severely undercount E_cl
in non-regular actions (e.g. m=7, T={1,3,4,8,10,12,13}: pair-LB 13,
abelian classes 14, exact E_cl 90).

Output: output/g1j_regular_dihedral.json
"""
import json, math, os, sys, time
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_decomp


def _dihedral_perms(m):
    A = 2 * m
    r = [0] * A; s = [0] * A
    for k in range(m):
        for e in (0, 1):
            r[2 * k + e] = 2 * ((1 + k) % m) + e
            s[2 * k + e] = 2 * ((-k) % m) + (1 - e)
    return A, tuple(r), tuple(s)


def exact_Ecl_regular(m, T):
    A, r, s = _dihedral_perms(m)
    def perm_mul(p, q):
        return tuple(p[q[i]] for i in range(A))

    def invp(p):
        q = [0] * A
        for i, j in enumerate(p):
            q[j] = i
        return tuple(q)

    delta = tuple(1 if a in T else 0 for a in range(A))
    t0 = sum(delta[a] for a in range(A) if a % 2 == 0)
    t1 = sum(delta[a] for a in range(A) if a % 2 == 1)
    g = gcd(m, t0, t1)
    d = m // g
    O = m * d

    def mul_el(e1, e2):
        p1, v1 = e1; p2, v2 = e2
        return (perm_mul(p1, p2),
                tuple((v1[p2[a]] + v2[a]) % O for a in range(A)))

    def inv_el(e):
        p, v = e; ip = invp(p)
        return (ip, tuple((-v[ip[a]]) % O for a in range(A)))

    ident_t = tuple(range(A)); ident = (ident_t, (0,) * A)
    x = (r, delta); y = (s, (0,) * A); xi = inv_el(x)

    # B8 coordinate ball
    seen = {ident: 0}; front = [ident]; levels = [1]
    for depth in range(1, 9):
        nf = []
        for gg in front:
            for h in (x, xi, y):
                ng = mul_el(h, gg)
                if ng not in seen:
                    seen[ng] = depth; nf.append(ng)
        front = nf; levels.append(len(seen))

    # K generators: x^m and yxyx, orbit under P conjugation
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

    # lifts f_tau for tau = r^k and r^k s
    f_lift = {}; curp = ident_t; cure = ident
    for k in range(m):
        f_lift[curp] = cure
        ey = mul_el(cure, y); t = perm_mul(curp, s)
        f_lift.setdefault(t, ey)
        curp = perm_mul(r, curp); cure = mul_el(x, cure)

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

    total = 0; details = []; quotient_keys_total = 0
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
        quotient_keys_total += len(elems)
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

    b8 = len(seen); b7 = levels[-2] if len(levels) > 1 else b8
    return {
        'm': m, 'T': T, 't0': t0, 't1': t1, 'O': O,
        'B8': b8, 'ratio_8_7': b8 / b7 if b7 else 0.0,
        'beta': math.log(b8) / 8 if b8 else 0.0,
        'K_columns': k, 'E_cl': total,
        'class_counts_by_root_P_class': details,
        'quotient_keys': quotient_keys_total,
        'levels': levels,
    }


# Brute-force validation on regular D_3
def brute_regular(m, T):
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
    import automata_c
    from g1e_sparse_families_check import comp, invp
    A, r, s = _dihedral_perms(m)
    idp = list(range(A))
    SH = [1 if a in T else 0 for a in range(A)]
    pl = automata_c.level_perms(A, 3, [[0] * A, SH, [0] * A],
                                [idp, list(r), list(s)], 3)
    perms = [tuple(int(x) for x in p) for p in pl]
    ident = tuple(range(A ** 3))
    gens = []
    for p in perms:
        if p != ident:
            gens.append(p); gens.append(invp(p))
    gens = list(dict.fromkeys(gens))
    G = {ident}; fr = [ident]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in G:
                    G.add(y); nf.append(y)
        fr = nf
    ball = {ident}; fr = [ident]
    for _ in range(8):
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in ball:
                    ball.add(y); nf.append(y)
        fr = nf
    gl = list(G); idx = {g: i for i, g in enumerate(gl)}
    par = list(range(len(gl)))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            par[rb] = ra
    # conjugacy classes of the whole group G generated by conjugation
    # by the (symmetric) generating set
    conj_by = [(s, invp(s)) for s in gens]
    for g in gl:
        ig = invp(g)
        for s, si in conj_by:
            h = comp(s, comp(g, si))
            union(idx[g], idx[h])
    return {
        'm': m, 'T': T, 'G3_order': len(G), 'B8': len(ball),
        'E_cl': len({find(idx[x]) for x in ball}),
    }


def main():
    t0 = time.time()
    validation = brute_regular(3, [0, 1, 2])
    exact3 = exact_Ecl_regular(3, [0, 1, 2])
    validation['exact_method_E_cl'] = exact3['E_cl']
    validation['match'] = validation['E_cl'] == exact3['E_cl']

    cases = [
        (5, [0, 2, 4, 6, 8], 'm5_Rsub'),
        (5, [0, 2, 4, 1, 3], 'm5_mixed3_2'),
        (7, [0, 1, 2, 3, 4, 5, 6], 'm7_initial'),
        (7, [1, 3, 4, 6, 8, 10, 13], 'm7_N49'),
        (7, [1, 3, 4, 8, 10, 12, 13], 'm7_N7_pairLB13'),
        (7, [0, 2, 4, 6, 8, 10, 12], 'm7_Rsub'),
    ]
    for m in (9, 11, 13):
        t0s = [2 * k for k in range(m)]
        t1s = [2 * k + 1 for k in range(m)]
        cases.append((m, [2 * k for k in range(m)], f'm{m}_Rsub'))
        a = (m + 1) // 2; b = m - a
        cases.append((m, sorted(t0s[:a] + t1s[:b]), f'm{m}_mixed'))
    rows = []
    for m, T, name in cases:
        rec = exact_Ecl_regular(m, T)
        rec['name'] = name
        rec['E_cl_ge_17'] = rec['E_cl'] >= 17
        rows.append(rec)
    data = {
        'validation_m3_regular': validation,
        'regular_action_exact_E_cl_m5_m7': rows,
        'min_exact_E_cl': min(r['E_cl'] for r in rows),
        'all_regular_cases_E_cl_ge_17': all(r['E_cl'] >= 17 for r in rows),
        'note': ('Pair-LB and abelian classes can be far below exact E_cl '
                 'for regular actions (e.g. m7 T={1,3,4,8,10,12,13}: '
                 'pair-LB=13, abelian classes=14, exact E_cl=90). '
                 'No regular-action counterexample found; non-regular '
                 'general actions still need a structural theorem.'),
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1j_regular_dihedral.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('validation m3:', validation)
    print('regular exact rows:')
    for r in rows:
        print(' ', r['name'], 'B8', r['B8'], 'ratio', round(r['ratio_8_7'], 3),
              'beta', round(r['beta'], 3), 'E_cl', r['E_cl'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
