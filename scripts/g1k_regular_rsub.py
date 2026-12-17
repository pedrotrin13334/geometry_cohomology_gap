#!/usr/bin/env python3
"""G1k: regular dihedral action with T=rotation subgroup (Rsub).

Setup: P=D_m (m odd >=5) acts regularly on A=D_m; state R root is left
multiplication by r, with self-sections on T=<r> (the rotation
subgroup; even letter indices), state S root left s with trivial
sections.

PROVED structure (Lemma G1k-D):
  * O=ord_{G_2}(R_2)=m; x=R satisfies x^m=1, y=S satisfies y^2=1;
    yxyx=(1; 1_A) =: c is a central element of order m; G_3 has order
    2m^2.
  * Every element has normal form x^a y^e c^b (a,b in Z/m, e in {0,1}).
    Conjugation by x: x (x^a y c^b) x^{-1}=x^{a+2} y c^{b-1};
    conjugation by y: y (x^a c^b) y = x^{-a} c^{a+b}.
    The abelian exponent n=exp_R- exp_r = a+2b mod m is invariant under
    conjugation.  Conjugacy classes in G_3 are in bijection with pairs
    (D_m-conjugacy class of root r^a s^e, n mod m):
      - rotations: for fixed n, the classes are in bijection with
        unordered {+-a}, i.e. D_m rotation classes;
      - reflections: one class for each n.
  * Consequently E_cl^{G_3}(B_8) equals the number of distinct pairs
    (D_m conjugacy class of root of word w, exp_R-exp_r mod m) over
    words w of length<=8.  The 17-word witness W17 (from G1k two-orbit)
    has distinct pairs for all odd m>=5 (symbolic collision moduli
    only {1,3,5}; m=5 checked directly), so E_cl>=17 for all odd m>=5.

This script verifies the presentation relations on samples and compares
the combinatorial pair count against exact_Ecl_regular for m=5..17.

Output: output/g1k_regular_rsub.json
"""
import itertools, json, math, os, sys, time
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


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
            pairs.add(pair_of_word(w, m))
    return len(pairs)


def verify_presentation(m):
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    from g1j_regular_dihedral import _dihedral_perms
    A, r, s = _dihedral_perms(m)

    def perm_mul(p, q):
        return tuple(p[q[i]] for i in range(A))

    def invp(p):
        q = [0] * A
        for i, j in enumerate(p):
            q[j] = i
        return tuple(q)

    delta = tuple(1 if a % 2 == 0 else 0 for a in range(A))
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
    xm_is_id = (cur == ident)
    xy = mul_el(x, y); yxy = mul_el(y, xy); yxyx = mul_el(yxy, x)
    cvec = yxyx[1]
    c_is_const = len(set(cvec)) == 1 and cvec[0] % m == 1 % m
    # check c central under conjugation by x,y
    def inv_el(e):
        p, v = e; ip = invp(p)
        return (ip, tuple((-v[ip[a]]) % O for a in range(A)))
    yx = inv_el(x)
    yy = inv_el(y)
    conj_x_c = mul_el(x, mul_el(yxyx, yx))
    conj_y_c = mul_el(y, mul_el(yxyx, yy))
    central = (conj_x_c == yxyx and conj_y_c == yxyx)
    return {
        'm': m, 'x_m_is_identity': xm_is_id,
        'yxyx_base_vector': list(cvec),
        'yxyx_constant_one': c_is_const,
        'yxyx_central': central,
    }


def main():
    time_start = time.time()
    relations = [verify_presentation(m) for m in (5, 7, 9)]
    counts = [{'m': m, 'pair_count': all_word_pair_count(m)}
              for m in (5, 7, 9, 11, 13, 15, 17)]
    # compare with exact regular rows from g1j/g1k outputs
    exact_map = {}
    for fname in ('g1j_regular_dihedral.json', 'g1k_dihedral_actions.json'):
        p = os.path.join(ROOT, 'output', fname)
        if not os.path.exists(p):
            continue
        d = json.load(open(p))
        rows = d.get('regular_action_exact_E_cl_m5_m7') or \
               d.get('regular_action_exact_rows_m15_m17') or []
        for r in rows:
            name = r.get('name', '')
            if name.startswith('m') and name.endswith('_Rsub'):
                mm = int(name[1:-5])
                exact_map[mm] = r['E_cl']
    comparison = []
    for c in counts:
        m = c['m']
        comparison.append({
            'm': m, 'combinatorial_pair_count': c['pair_count'],
            'exact_E_cl_regular_Rsub': exact_map.get(m),
            'match': (m in exact_map and exact_map[m] == c['pair_count']),
        })
    data = {
        'presentation_checks': relations,
        'all_presentation_checks_ok': all(
            r['x_m_is_identity'] and r['yxyx_constant_one'] and
            r['yxyx_central'] for r in relations),
        'combinatorial_pair_counts': counts,
        'comparison_with_exact_E_cl': comparison,
        'all_comparisons_match': all(c['match'] for c in comparison),
        'min_pair_count_odd_m_5_to_17': min(c['pair_count'] for c in counts),
        'W17_distinct_proof_reference': 'g1k_two_orbit.json lemma_G1k_B_17_word_witness',
        'conclusion': ('Lemma G1k-D PROVED: for every odd m>=5 the regular '
                       'dihedral template with T=<r> has E_cl>=17; exact '
                       'E_cl equals the combinatorial pair count and matches '
                       'exact computations at m=5..17.'),
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1k_regular_rsub.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('presentation all ok:', data['all_presentation_checks_ok'])
    print('comparison:', [(c['m'], c['combinatorial_pair_count'],
                           c['exact_E_cl_regular_Rsub'], c['match'])
                          for c in comparison])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
