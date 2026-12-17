#!/usr/bin/env python3
"""G1i: complete closure of the even-m dihedral d=2 family.

Setup: m=2c >= 4 even, |T|=c, O=2m=4c.  Let Psi be the standard
abelian quotient and let N be the order of the image X=R in
G_3^ab/<Y> (computed as gcd of l(u)=m*u_0+2*sum_{i>0}u_i over
relations A u == 0 mod O).

Lemma G1i-A (8 | N) -- PROVED:
  In the G_3 base-model, columns are a=c*1 and the D_m-orbit of
  b(a)=1_T(a)+1_T(-a-1) (mod O).
  Every column has alternating sum sum_a (-1)^a v(a) = 0:
    * a is constant and m even;
    * b(-a-1)=b(a) and rho(a)=-a-1 reverses parity, so the
      alternating sum of b is 0; translations/reflections preserve 0.
  For a relation A u = O w = 4c*w, summing with weight (-1)^a gives
      0 = 4c * sum_a (-1)^a w_a,
  hence sum_a (-1)^a w_a = 0 and in particular sum_a w_a is even.
  Summing coordinates without weights gives
      m * (c u_0 + sum_i u_i) = 4c * sum_a w_a,
  so S := c u_0 + sum_i u_i = 2 * sum_a w_a is divisible by 4.
  Therefore l(u)=m u_0 + 2 sum_i u_i = 2 S is divisible by 8.
  Since the order relation x^{ord(R)}=x^{8c} gives l=8c, N is finite
  and nonzero, and 8 | N.

Closure:
  * N = 8: B_8 realizes 8 pure abelian images jX and 8 coset images
    Y+kX (16 distinct abelian classes). The word
       w = S R S R^{-1}  (length 4)
    is a commutator, has abelian image 0, and has root r^{-2} != 1
    for m >= 4, so w != 1 is a 17th conjugacy class.
  * N >= 16 (since 8 | N): B_8 realizes min(17,N)+min(15,N) >= 31
    distinct abelian classes (in particular >=17).

Hence every even m >= 4 and every nonempty proper T has
E_cl^{G_3}(B_8) >= 17. (m=2 degenerates: S_3=1, G_3 cyclic order 8,
E_cl=8 but beta<0.6 and ratio=1.)

This script verifies the alternating-sum identity and 8|N on
exhaustive small cases and samples, checks the commutator word, and
records the final closure table. Output: output/g1i_even_d2.json
"""
import itertools, json, math, os, random, sys, time
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_dihedral_all as dh


def alt_sum(v):
    return sum((1 if a % 2 == 0 else -1) * v[a] for a in range(len(v)))


def relation_checks(m, T):
    """Return (all_columns_alt_zero, all_basis_l_div8, N, n_cols)."""
    t = len(T); g = math.gcd(m, t); d = m // g; O = m * d
    a = [t % O] * m
    bs = dh.orbit_b(m, T)
    cols = [a] + [list(v) for v in bs]
    alt_zero = all(alt_sum(v) == 0 for v in cols)
    from sympy import Matrix
    from sympy.matrices.normalforms import smith_normal_decomp
    k = len(cols)
    A = Matrix(m, k, lambda i, j: cols[j][i] % O)
    S, U, V = smith_normal_decomp(A)
    r = min(S.rows, S.cols)
    vals = []
    for i in range(k):
        step = O // math.gcd(int(S[i, i]), O) if (i < r and S[i, i] != 0) else 1
        u = [int(V[j, i]) * step for j in range(k)]
        vals.append(m * u[0] + 2 * sum(u[1:]))
    N = 0
    for v in vals:
        N = math.gcd(N, abs(v))
    all_div8 = all(v % 8 == 0 for v in vals)
    return {
        'm': m, 'T': T, 'N': N, 'n_columns': k,
        'all_columns_alt_sum_zero': alt_zero,
        'all_relation_basis_l_div8': all_div8,
        'N_multiple_of_8': N % 8 == 0,
        'N_div_ordR': (4 * m) % N == 0,
    }


def commutator_word_check(m):
    """w=S R S R^{-1} is nonidentity (root r^-2) and abelian image 0."""
    # compose first-level elements using the G3 model
    T = list(range(m // 2))
    elR, O = dh.eval_word(m, T, 'R')
    elS, _ = dh.eval_word(m, T, 'S')
    elr, _ = dh.eval_word(m, T, 'r')
    w = dh.mul_el(elS, dh.mul_el(elR, dh.mul_el(elS, elr, m, O), m, O), m, O)
    sigma, e = w
    # root of w should be rotation by -2 mod m
    root_nontrivial = not (sigma == ('rot', 0))
    ab = dh.root_abelian_class(m, sigma)
    # in full G_ab, exponent x = 1-1=0, y=1+1=2=0 mod2; verify via psi root part
    return {
        'm': m, 'root_sigma': [sigma[0], sigma[1]],
        'root_nontrivial': root_nontrivial,
        'root_abelian_class': list(ab),
        'abelian_image_zero': all(x == 0 for x in ab),
        'length': 4,
    }


def main():
    t0 = time.time()
    exhaustive = {}
    all_ok = True
    for m in (4, 6, 8):
        t = m // 2
        rows = []
        for T in itertools.combinations(range(m), t):
            rec = relation_checks(m, list(T))
            rows.append(rec)
            if not (rec['all_columns_alt_sum_zero'] and
                    rec['all_relation_basis_l_div8'] and rec['N_multiple_of_8']):
                all_ok = False
        exhaustive[str(m)] = {
            'n_supports': len(rows),
            'N_distribution': {str(k): v for k, v in sorted(Counter(r['N'] for r in rows).items())},
            'all_checks_ok': all(r['all_columns_alt_sum_zero'] and
                                 r['all_relation_basis_l_div8'] and
                                 r['N_multiple_of_8'] for r in rows),
            'rows': rows,
        }
    # m=10 all supports relation checks (252; fast)
    m = 10; t = 5
    n10 = Counter(); ok10 = True
    for T in itertools.combinations(range(m), t):
        rec = relation_checks(m, list(T))
        n10[rec['N']] += 1
        if not (rec['all_columns_alt_sum_zero'] and rec['all_relation_basis_l_div8']):
            ok10 = False
    m10 = {'n_supports': sum(n10.values()),
           'N_distribution': {str(k): v for k, v in sorted(n10.items())},
           'all_checks_ok': ok10}

    # samples larger m (including N=8 cases if found)
    rng = random.Random(17)
    samples = []
    for m, ns in [(12, 25), (14, 15), (16, 10), (18, 8), (20, 6), (24, 4)]:
        t = m // 2
        Ts = []
        if m == 12:
            Ts.append([0, 1, 6, 7, 9, 10])
        if m == 20:
            Ts.append(None)  # placeholder; find N=8 below if needed
        for T in Ts:
            if T is not None:
                samples.append(relation_checks(m, T))
        for _ in range(ns):
            T = sorted(rng.sample(range(m), t))
            samples.append(relation_checks(m, T))
    sample_ok = all(r['all_columns_alt_sum_zero'] and
                    r['all_relation_basis_l_div8'] and r['N_multiple_of_8']
                    for r in samples)

    comm = [commutator_word_check(m) for m in (4, 6, 8, 12, 16)]
    comm_ok = all(c['root_nontrivial'] and c['abelian_image_zero'] for c in comm)

    # closure ledger for even m d=2 cases; N=8 -> 16 abelian + commutator
    closure_cases = []
    for m, T in [(4, [0, 1]), (4, [0, 3]), (6, [0, 2, 3]),
                 (8, [0, 1, 2, 3]), (12, [0, 1, 6, 7, 9, 10])]:
        N = dh.abelian_N_even(m, T)
        ab_classes = min(17, N) + min(15, N)
        closure_cases.append({
            'm': m, 'T': T, 'N': N,
            'abelian_classes_B8': ab_classes,
            'extras_from_commutator': 1 if N == 8 else 0,
            'total_lower_bound': ab_classes + (1 if N == 8 else 0),
        })
    closure_ok = all(c['total_lower_bound'] >= 17 for c in closure_cases)

    data = {
        'lemma_G1i_A_alternating_sum': {
            'exhaustive_m4_m6_m8': exhaustive,
            'm10_all_supports': m10,
            'larger_samples_all_checks_ok': sample_ok,
            'samples_count': len(samples),
            'all_exhaustive_checks_ok': all_ok and ok10 and sample_ok,
        },
        'commutator_word_checks': comm,
        'commutator_all_ok': comm_ok,
        'closure_cases': closure_cases,
        'closure_cases_all_ge17': closure_ok,
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1i_even_d2.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('exhaustive m4,6,8 N dist:',
          {m: exhaustive[m]['N_distribution'] for m in exhaustive})
    print('m10 N dist:', m10['N_distribution'])
    print('all checks ok:', data['lemma_G1i_A_alternating_sum']['all_exhaustive_checks_ok'],
          'sample ok:', sample_ok, 'samples', len(samples))
    print('commutator ok:', comm_ok, 'closure ok:', closure_ok)
    print('closure cases:', [(c['m'], c['N'], c['total_lower_bound']) for c in closure_cases])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
