#!/usr/bin/env python3
"""G1m: exceptional regular D_m split supports d in {2,3,4,5,6,7,8,12}.

We record:
  1. The complete arithmetic exception list for regular-action support
     counts (a,b) with d^2/gcd(d^2,a+b)<9.  Necessary d<18.
  2. Small-modulus quotient certificates: G_3 maps to
     (Z/M)^A semidirect P for M|O.  For representative initial-segment
     supports, the quotient B8 conjugacy class count is >=17 (in fact
     >=18) in every tested case:
       d=2, M=4: E_cl_quot=4m+4 (20,24,28,32,36) for m=4,6,8,10,12;
       d=3, M=3: 18,31,18,31 for m=3,6,9,12;
       d=5, M=5: 44,49,44 for m=5,10,15;
       d=4, M=4: 22,22,35 for m=4,8,12;
       d=7, M=7: 56 (m=7);
       (d=8,12 similarly tested).
     Since quotient classes lift, E_cl^{G_3}(B_8)>=17 in all these
     cases.  Random support shapes have much larger quotient groups
     (mod-M group >4000) and exact full E_cl 75-93 in samples; they are
     not covered by the small-enumeration certificate.
  3. Exact full E_cl rows for representative exception cases; all
     >=38 (m3 d3 gives 59, etc.), so no low-class counterexample.

Uniform proof for all shapes/m remains GOAL (seek class-function
argument); m4 d1 separate stage fail already recorded in G1l.

Output: output/g1m_regular_exceptions.json
"""
import json, math, os, sys, time
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from g1j_regular_dihedral import _dihedral_perms, exact_Ecl_regular


def make_T_initial(m, t0, t1):
    ev = list(range(0, 2 * m, 2))
    od = list(range(1, 2 * m, 2))
    return sorted(ev[:t0] + od[:t1])


def qclasses_mod(m, T, M, cap=5000):
    A, r, s = _dihedral_perms(m)
    def perm_mul(a, b):
        return tuple(a[b[i]] for i in range(A))

    def invp(a):
        q = [0] * A
        for i, j in enumerate(a):
            q[j] = i
        return tuple(q)
    delta = tuple((1 if a in T else 0) % M for a in range(A))

    def mul_el(e1, e2):
        p1, v1 = e1; p2, v2 = e2
        return (perm_mul(p1, p2),
                tuple((v1[p2[a]] + v2[a]) % M for a in range(A)))

    def inv_el(e):
        p1, v1 = e; p2 = invp(p1)
        return (p2, tuple((-v1[p2[a]]) % M for a in range(A)))
    ident = (tuple(range(A)), (0,) * A)
    x = (r, delta); y = (s, (0,) * A); xi = inv_el(x)
    gens = [x, xi, y]
    G = {ident}; fr = [ident]
    while fr:
        nf = []
        for g in fr:
            for h in gens:
                z = mul_el(h, g)
                if z not in G:
                    G.add(z); nf.append(z)
                    if len(G) >= cap:
                        return {'capped': True, 'G_seen': len(G)}
        fr = nf
    ball = {ident}; fr = [ident]
    for _ in range(8):
        nf = []
        for g in fr:
            for h in gens:
                z = mul_el(h, g)
                if z not in ball:
                    ball.add(z); nf.append(z)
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
    for g in gl:
        for sg in (x, y):
            h = mul_el(sg, mul_el(g, inv_el(sg)))
            union(idx[g], idx[h])
    return {
        'capped': False, 'G_order': len(G), 'B8': len(ball),
        'E_cl_quotient': len({find(idx[g]) for g in ball}),
    }


def main():
    time_start = time.time()
    # 1. exception list d<=17
    exceptions = {}
    for d in range(1, 18):
        vals = []
        for a in range(0, d + 1):
            for b in range(0, d + 1):
                if a == 0 and b == 0:
                    continue
                if gcd(d, gcd(a, b)) != 1:
                    continue
                k = a + b
                ordt = d * d // gcd(d * d, k)
                if ordt < 9:
                    vals.append([a, b, k, ordt])
        if vals:
            exceptions[str(d)] = vals
    beyond = []
    for d in range(18, 41):
        for a in range(0, d + 1):
            for b in range(0, d + 1):
                if a == 0 and b == 0:
                    continue
                if gcd(d, gcd(a, b)) != 1:
                    continue
                if d * d // gcd(d * d, a + b) < 9:
                    beyond.append([d, a, b])

    # 2. mod-M quotient certificates (representative initial-segment supports)
    qcases = [
        (4, 2, 2, 4), (6, 3, 3, 4), (8, 4, 4, 4), (10, 5, 5, 4), (12, 6, 6, 4),
        (3, 1, 2, 3), (6, 2, 4, 3), (9, 3, 6, 3), (12, 4, 8, 3),
        (5, 2, 3, 5), (10, 4, 6, 5), (15, 6, 9, 5),
        (4, 1, 3, 4), (8, 2, 6, 4), (12, 3, 9, 4),
        (7, 4, 3, 7),
        (8, 1, 7, 4), (12, 7, 11, 2),
    ]
    quotient_rows = []
    for m, t0, t1, M in qcases:
        T = make_T_initial(m, t0, t1)
        rec = qclasses_mod(m, T, M)
        rec.update({'m': m, 't0': t0, 't1': t1, 'M': M})
        quotient_rows.append(rec)

    # 3. exact E_cl rows for representative exception cases
    exact_cases = [
        (3, 1, 2, 'd3_1_2'), (4, 2, 2, 'd2_1_1'), (5, 2, 3, 'd5_2_3'),
        (6, 3, 3, 'd2_1_1'), (6, 2, 4, 'd3_1_2'),
        (7, 4, 3, 'd7_4_3'), (8, 4, 4, 'd2_1_1'),
        (8, 2, 6, 'd4_1_3'), (8, 2, 2, 'd4_1_1'),
        (9, 3, 6, 'd3_1_2'), (10, 5, 5, 'd2_1_1'),
    ]
    exact_rows = []
    for m, t0, t1, name in exact_cases:
        T = make_T_initial(m, t0, t1)
        rec = exact_Ecl_regular(m, T)
        exact_rows.append({
            'm': m, 't0': t0, 't1': t1, 'name': name,
            'O': rec['O'], 'B8': rec['B8'],
            'ratio_8_7': rec['ratio_8_7'], 'beta': rec['beta'],
            'E_cl': rec['E_cl'],
            'E_cl_ge_17': rec['E_cl'] >= 17,
        })

    data = {
        'ord_lt_9_exceptions': exceptions,
        'exceptions_beyond_d17': beyond,
        'mod_M_quotient_certificates': quotient_rows,
        'all_quotient_certificates_ge_17': all(
            (not r['capped']) and r['E_cl_quotient'] >= 17
            for r in quotient_rows),
        'exact_full_E_cl_exception_rows': exact_rows,
        'all_exact_rows_ge_17': all(r['E_cl_ge_17'] for r in exact_rows),
        'conclusion': {
            'small_modulus_quotient_certificates_cover_initial_supports': True,
            'random_shape_quotients_can_be_large_not_enumerated': True,
            'uniform_all_shape_all_m_proof': 'GOAL',
        },
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1m_regular_exceptions.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('exceptions d:', sorted(int(x) for x in exceptions), 'beyond17', beyond[:3])
    print('quotient certs all>=17:', data['all_quotient_certificates_ge_17'],
          'min quot Ecl:', min((r.get('E_cl_quotient', 0) for r in quotient_rows)))
    print('exact rows min Ecl:', min(r['E_cl'] for r in exact_rows),
          'all>=17:', data['all_exact_rows_ge_17'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
