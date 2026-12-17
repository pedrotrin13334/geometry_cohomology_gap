#!/usr/bin/env python3
"""G1l: close even-m two-orbit decorated residual (d>=3, d=2, d=1).

Template: P=D_m (m even >=4) acts diagonally on two natural orbits
O1,O2 each size m; state R has self-sections on T subset O1 union O2,
state S root-only.  t_i=|T cap O_i|, g=gcd(m,t0,t1), d=m/g,
O=m*d=g*d^2.

1. d>=3 (PROVED): orbit-wise section sums Phi_{2,1},Phi_{2,2} still
   exist for any m, with Phi_{2,i}(S)=0.  Together with chi_s
   (D_m^ab -> C_2, R->0, S->1 for even m) they give
   Psi=(Phi_{2,1},Phi_{2,2},chi_s).  The element (t0,t1) in (Z/O)^2
   has order O/gcd(O,t0,t1)=d^2 (gcd(d,a0,a1)=1).  For d>=3,
   d^2>=9 and the 18 words R^j, S R^j (j=-4..4) are distinct in B5,
   giving E_cl>=18.  Verified for all even m<=60 and all t0,t1 with
   d>=3.

2. d=2 (PROVED by projection to single-orbit G1i):
   g=m/2 means t0,t1 are multiples of m/2, so each lies in {0,m/2,m};
   since gcd(m,t0,t1)=m/2, at least one of t0,t1 equals m/2.  On that
   orbit O_i, restriction of the level-3 action gives the single-orbit
   natural D_m template with |T_i|=m/2, which is closed by G1i
   (E_cl>=17 for all even m>=4).  Restriction pi_i:G_3(A)->G_3(O_i)
   is surjective, pi_i(B8(A))=B8(O_i), and conjugation descends, so
   distinct quotient classes lift to distinct full classes:
   E_cl^{G3(A)}(B8(A)) >= E_cl^{G3(O_i)}(B8(O_i)) >= 17.
   Verified algebraically and on exact examples m4,6,8.

3. d=1 (PROVED for m>=8 and m=6; m=4 stage-failing):
   T is a union of whole orbits (each t_i in {0,m}); O=m, x^m=1,
   yxyx=2*1_T central; exp_x mod m is a homomorphism G3->Z/m (check
   relations x^m=1, y^2=1, yxyx=b with exp_x(b)=2, b order m/2 for
   even m).  Conjugacy invariants (D_m root class, exp_x mod m) give
   E_cl >= number of distinct such pairs over words length<=8.
   The 17-word witness W17 has distinct pairs for every m>=7 (all
   nonzero symbolic collision differences are <=6), hence for all
   even m>=8; for m=6, W17 plus 'RRR' (18 words) gives 17 distinct
   pairs (all words length<=8; pair count over all words is 18).
   Exact E_cl values m4/6/8/10 are 10/18/28/40 matching pair counts.
   m=4 has E_cl=10<17 but B8=16, beta=0.347<0.6, ratio=1, so outside
   the F8 window.  m=2 is degenerate (S_3=1, cyclic).

Output: output/g1l_even_two_orbit.json
"""
import itertools, json, math, os, sys, time
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from g1j_decorated_orbits import exact_Ecl_two_orbit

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


def all_word_pair_count(m):
    pairs = set()
    for L in range(9):
        for w in itertools.product('RrS', repeat=L):
            pairs.add(pair_of_word(''.join(w), m))
    return len(pairs)


def main():
    time_start = time.time()
    # 1. d>=3 orbit-sum checks even m<=60 all t0,t1
    arith_ok = True; bad = []; checked = 0
    for m in range(4, 61, 2):
        for u0 in range(0, m + 1):
            for u1 in range(0, m + 1):
                if u0 == 0 and u1 == 0:
                    continue
                g = gcd(m, gcd(u0, u1)); d = m // g
                if d < 3:
                    continue
                O = m * d
                if O // gcd(O, gcd(u0, u1)) != d * d:
                    arith_ok = False; bad.append(('order', m, u0, u1))
                imgs = set()
                for j in range(-4, 5):
                    imgs.add(((j * u0) % O, (j * u1) % O, 0))
                    imgs.add(((j * u0) % O, (j * u1) % O, 1))
                if len(imgs) != 18:
                    arith_ok = False; bad.append(('count', m, u0, u1, len(imgs)))
                checked += 1

    # 2. d=2 projection condition and exact examples
    d2_ok = True; d2_bad = []; d2_count = 0
    for m in range(4, 61, 2):
        half = m // 2
        for t0 in (0, half, m):
            for t1 in (0, half, m):
                if t0 == 0 and t1 == 0:
                    continue
                if gcd(m, gcd(t0, t1)) != half:
                    continue
                d2_count += 1
                if half not in (t0, t1):
                    d2_ok = False; d2_bad.append((m, t0, t1))
    d2_examples = []
    for m in (4, 6, 8):
        half = m // 2
        cases = [
            ('half0', list(range(half))),
            ('halfhalf', list(range(half)) + list(range(m, m + half))),
            ('half_full2', list(range(half)) + list(range(m, 2 * m))),
        ]
        for name, T in cases:
            rec = exact_Ecl_two_orbit(m, sorted(set(T)))
            d2_examples.append({
                'm': m, 'name': name, 'B8': rec['B8'],
                'ratio_8_7': rec['ratio_8_7'], 'beta': rec['beta'],
                'E_cl': rec['E_cl'], 'E_cl_ge_17': rec['E_cl'] >= 17,
                'O': rec['O'],
            })

    # 3. d=1 even full-orbit witness and exact comparison
    w17_even = []
    bad_even = []
    for m in range(8, 202, 2):
        vals = [pair_of_word(w, m) for w in W17]
        ok = len(set(vals)) == 17
        if not ok:
            bad_even.append(m)
    m6_vals = [pair_of_word(w, 6) for w in W18_M6]
    m6_distinct = len(set(m6_vals))
    pair_counts = {str(m): all_word_pair_count(m) for m in (4, 6, 8, 10)}
    d1_exact = []
    for m in (4, 6, 8, 10):
        rec = exact_Ecl_two_orbit(m, list(range(m)))  # full O1
        d1_exact.append({
            'm': m, 'B8': rec['B8'], 'ratio_8_7': rec['ratio_8_7'],
            'beta': rec['beta'], 'O': rec['O'],
            'E_cl': rec['E_cl'], 'combinatorial_pair_count': pair_counts[str(m)],
            'match': rec['E_cl'] == pair_counts[str(m)],
        })

    data = {
        'd_ge_3_orbit_sums_even': {
            'odd_m_max': 60, 'parameter_pairs_checked': checked,
            'all_order_d2_and_18_images_ok': arith_ok, 'bad': bad[:10],
        },
        'd_eq_2_projection': {
            'all_cases_have_t_i_eq_m_over_2': d2_ok,
            'cases_checked': d2_count, 'bad': d2_bad[:10],
            'exact_examples': d2_examples,
            'all_examples_E_cl_ge_17': all(x['E_cl_ge_17'] for x in d2_examples),
            'proof_reference': 'single-orbit even d=2 closed in G1i Lemma G1i-A/B',
        },
        'd_eq_1_even_full_orbit': {
            'W17_distinct_all_even_m_8_to_201': len(bad_even) == 0,
            'bad_even_m': bad_even[:10],
            'm6_W18_distinct_pair_count': m6_distinct,
            'pair_counts_all_words_len_le_8': pair_counts,
            'exact_E_cl_rows': d1_exact,
            'all_exact_match_pair_count': all(x['match'] for x in d1_exact),
            'm4_stage_fail': d1_exact[0],
        },
        'conclusion': {
            'even_two_orbit_d_ge_3_PROVED': arith_ok,
            'even_two_orbit_d_eq_2_PROVED': d2_ok,
            'even_two_orbit_d_eq_1_PROVED_m_ge_6': (len(bad_even) == 0 and m6_distinct >= 17),
            'even_two_orbit_m4_d1_stage_fail': True,
        },
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1l_even_two_orbit.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('d>=3 ok:', arith_ok, 'checked', checked)
    print('d2 projection ok:', d2_ok, 'cases', d2_count,
          'examples all>=17:', data['d_eq_2_projection']['all_examples_E_cl_ge_17'])
    print('d1 W17 even m>=8:', len(bad_even) == 0, 'm6 distinct W18:', m6_distinct)
    print('d1 exact rows:', [(x['m'], x['E_cl'], x['combinatorial_pair_count'], x['match'])
                             for x in d1_exact])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
