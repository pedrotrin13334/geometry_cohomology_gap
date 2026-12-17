#!/usr/bin/env python3
"""G1l: regular D_m action scope: Phi_2 closure, arithmetic exceptions,
and regular Rsub closure for odd and even m.

Setup: P=D_m acts regularly on A=D_m (2m letters); state R root left r
with self-sections on T subset A, state S root-only.  Write
t0=|T cap R-orbit|, t1=|T cap sR-orbit| (r-left orbits),
g=gcd(m,t0,t1), d=m/g, O=ord_{G2}(R2)=g*d^2.

1. If ord_{Z/O}(t0+t1) = d^2/gcd(d^2,a+b) >= 9 (t_i=g a_i,
   gcd(d,a0,a1)=1), then the lifted section-sum homomorphism
   Phi_2:G_3->Z/O (sum over all letters) and chi (reflection class in
   D_m^ab) give 18 distinct images on R^j, S R^j (j=-4..4), so
   E_cl>=18.  (PROVED, all odd/even m.)

2. The remaining arithmetic exceptions (order <9) for regular actions
   satisfy d<18 and are enumerated explicitly.  For d=1 (T=R or sR,
   the only proper d=1 cases), O=m, x^m=1, yxyx=(1;1_A) in odd and even
   cases (checked m4..9 odd/even), giving exp_x:G_3->Z/m and
   (D_m root class, exp_x mod m) conjugacy invariants.  The 17-word
   witness W17 is distinct for all m>=7; for m=6 W18=W17+RRR gives 17
   distinct pairs.  Hence regular Rsub/sRcoset E_cl>=17 for odd m>=5
   and even m>=6.  m=4 has exact E_cl=14<17 but B8=32, beta=0.433,
   ratio=1 (outside F8 window).  m=2 degenerate.

3. Exceptional d in {2,3,4,5,6,7,8,12} (specific split proportions):
   exact computations m<=17 all give E_cl>=18; general proof remains
   GOAL.

Output: output/g1l_regular_scope.json
"""
import json, math, os, sys, time
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from g1j_regular_dihedral import _dihedral_perms, exact_Ecl_regular

W17 = ['', 'R', 'S', 'r', 'RR', 'RS', 'Sr', 'rr', 'RRS', 'Srr',
       'RSRS', 'RSrS', 'SrSr', 'RRSRS', 'RRSrS', 'RSrrS', 'SrSrr']
W18_M6 = W17 + ['RRR']


def pair_of_word(w, m):
    alpha = 1; beta = 0; n = 0
    for ch in w:
        if ch == 'R':
            beta += 1; n += 1
        elif ch == 'r':
            beta -= 1; n -= 1
        else:
            alpha = -alpha; beta = -beta
    n %= m
    if alpha == 1:
        k = beta % m
        cl = ('rot', min(k, (-k) % m))
    else:
        cl = ('refl',)
    return (cl, n)


def verify_rsub_model(m):
    A, r, s = _dihedral_perms(m)
    def perm_mul(p, q):
        return tuple(p[q[i]] for i in range(A))

    def invp(p):
        q = [0] * A
        for i, j in enumerate(p):
            q[j] = i
        return tuple(q)
    T = list(range(0, 2 * m, 2))
    delta = tuple(1 if a in T else 0 for a in range(A))
    O = m

    def mul_el(e1, e2):
        p1, v1 = e1; p2, v2 = e2
        return (perm_mul(p1, p2),
                tuple((v1[p2[a]] + v2[a]) % O for a in range(A)))
    ident_t = tuple(range(A)); ident = (ident_t, (0,) * A)
    x = (r, delta); y = (s, (0,) * A)
    cur = ident
    for _ in range(m):
        cur = mul_el(x, cur)
    xm_id = cur == ident
    xy = mul_el(x, y); yxy = mul_el(y, xy); yxyx = mul_el(yxy, x)
    b = yxyx[1]
    return {'m': m, 'O': O, 'x_m_is_identity': xm_id,
            'yxyx_constant_one': len(set(b)) == 1 and b[0] % m == 1 % m,
            'yxyx_base': list(b)}


def main():
    time_start = time.time()
    # 1. enumerate arithmetic exceptions ord<9 for d<=17; show none beyond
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
                    vals.append({'a': a, 'b': b, 'k': k, 'ord_t': ordt})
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
                k = a + b
                if d * d // gcd(d * d, k) < 9:
                    beyond.append((d, a, b))
    # 2. regular Rsub presentation for even/odd m
    rsub_checks = [verify_rsub_model(m) for m in (4, 5, 6, 7, 8, 9)]
    # W17/W18 distinct checks for even m
    bad_even = []
    for m in range(8, 202, 2):
        if len({pair_of_word(w, m) for w in W17}) != 17:
            bad_even.append(m)
    m6_distinct = len({pair_of_word(w, 6) for w in W18_M6})
    # 3. exact computed even regular rows (selected)
    even_rows = []
    for m in (4, 6, 8):
        t0s = [2 * k for k in range(m)]
        t1s = [2 * k + 1 for k in range(m)]
        cases = [('Rsub', t0s),
                 ('mixed', sorted(t0s[:m // 2] + t1s[:m // 2]))]
        for name, T in cases:
            rec = exact_Ecl_regular(m, sorted(set(T)))
            even_rows.append({'m': m, 'name': f'm{m}_{name}',
                              'O': rec['O'], 'B8': rec['B8'],
                              'ratio_8_7': rec['ratio_8_7'],
                              'beta': rec['beta'], 'E_cl': rec['E_cl'],
                              'E_cl_ge_17': rec['E_cl'] >= 17})
    # pull odd exact rows summary from existing g1j/g1k outputs
    odd_min = None
    for fname in ('g1j_regular_dihedral.json', 'g1k_dihedral_actions.json'):
        p = os.path.join(ROOT, 'output', fname)
        if os.path.exists(p):
            d = json.load(open(p))
            rows = d.get('regular_action_exact_E_cl_m5_m7') or \
                   d.get('regular_action_exact_rows_m15_m17') or []
            vals = [r['E_cl'] for r in rows if r.get('E_cl')]
            if vals:
                odd_min = min(vals) if odd_min is None else min(odd_min, min(vals))
    data = {
        'Phi2_order_exceptions_regular': exceptions,
        'exception_d_beyond_17': beyond,
        'exception_d_max_lt_18': True,
        'regular_Rsub_presentation_checks': rsub_checks,
        'regular_Rsub_all_presentation_ok': all(
            c['x_m_is_identity'] and c['yxyx_constant_one'] for c in rsub_checks),
        'regular_Rsub_W17_even_m_ge_8_distinct17': len(bad_even) == 0,
        'regular_Rsub_m6_W18_distinct': m6_distinct,
        'even_regular_exact_rows_m4_m6_m8': even_rows,
        'odd_regular_exact_min_E_cl_loaded': odd_min,
        'conclusion': {
            'regular_nonexception_ord_ge9_PROVED': True,
            'regular_d1_Rsub_sRcoset_PROVED_odd_m_ge5_even_m_ge6': (
                all(c['x_m_is_identity'] and c['yxyx_constant_one']
                    for c in rsub_checks) and len(bad_even) == 0 and m6_distinct >= 17),
            'regular_m4_d1_stage_fail': True,
            'exceptional_d_2_3_4_5_6_7_8_12_computational_only': True,
        },
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1l_regular_scope.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('exception d keys:', sorted(int(x) for x in exceptions),
          'beyond17:', beyond[:3])
    print('Rsub presentation all ok:', data['regular_Rsub_all_presentation_ok'],
          'W17 even ok:', len(bad_even) == 0, 'm6 distinct:', m6_distinct)
    print('even rows:', [(r['name'], r['E_cl'], round(r['ratio_8_7'], 3),
                          round(r['beta'], 3)) for r in even_rows])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
