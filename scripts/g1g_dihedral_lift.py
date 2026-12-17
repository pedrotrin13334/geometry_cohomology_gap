#!/usr/bin/env python3
"""G1g: dihedral lifted section-sum homomorphism and residual classification.

Proves/verifies:
  Lemma G1g-A (lifted section-sum). For the {I,R,S} dihedral template on
  A=Z/m with R root r(a)=a+1 and sections R on T, S root s(a)=-a root-only,
  let g=gcd(m,|T|), d=m/g, O=ord_{G_2}(R)=m*d=m^2/g. Then
      Phi_2 : G_3 -> Z/O,  Phi_2(w)=sum_a e_w(a) mod O,
  where the first-level section at a is R^{e_w(a)} in G_2, is a group
  homomorphism with Phi_2(R)=|T| mod O. The image of R has additive order
  d^2. Hence if d^2>16 (i.e. d>=5), the 17 words R^j, -8<=j<=8, lie in B_8
  and have pairwise distinct abelian images, so E_cl^{G_3}(B_8)>=17.
  For odd m, the only proper supports not cleared by this are d=3, i.e.
  m=3c and |T|=c or 2c (including m=3).

Also records light exact window statistics for small m (m<=15 samples).
Output: output/g1g_dihedral.json
"""
import json, math, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))


def dihedral_level1_mul(a, b, m, O):
    """Multiply elements (sigma, e) of level-3 group at first-level section
    data. sigma is affine permutation of Z/m encoded ('rot',h) or
    ('refl',c) meaning a->a+h or a->-a+c. e is list length m mod O.
    Product g*h uses e_{gh}(a)=e_g(sigma_h(a))+e_h(a) mod O."""
    sa, ea = a
    sb, eb = b
    # compose sigma_a o sigma_b
    def apply(sig, x):
        if sig[0] == 'rot':
            return (x + sig[1]) % m
        return (-x + sig[1]) % m
    # output affine map via images of 0,1
    img0 = apply(sa, apply(sb, 0))
    img1 = apply(sa, apply(sb, 1))
    if (img1 - img0) % m == 1:
        sigma = ('rot', img0)
    else:
        assert (img1 - img0) % m == (-1) % m
        sigma = ('refl', img0)
    e = [(ea[apply(sb, x) % m] + eb[x]) % O for x in range(m)]
    return (sigma, e)


def gen_elements(m, T, O):
    Tset = set(T)
    R = (('rot', 1 % m), [1 if a in Tset else 0 for a in range(m)])
    S = (('refl', 0), [0] * m)
    # inverses
    def inv(el):
        sig, e = el
        # find permutation inverse map; sigma inverse: if rot h -> rot -h; if refl c -> refl c
        if sig[0] == 'rot':
            isig = ('rot', (-sig[1]) % m)
        else:
            isig = sig
        # e_{g^{-1}}(a) = -e_g(sigma_{g^{-1}}(a))
        def apply(s, x):
            return (x + s[1]) % m if s[0] == 'rot' else (-x + s[1]) % m
        einv = [(-e[apply(isig, a)]) % O for a in range(m)]
        return (isig, einv)
    return {'R': R, 'r': inv(R), 'S': S}


def phi_sum(el, O):
    return sum(el[1]) % O


def check_homomorphism_small(m, T, trials=200):
    g = math.gcd(m, len(T))
    d = m // g
    O = m * m // g
    gens = gen_elements(m, T, O)
    # random words, check Phi(gh)=Phi(g)+Phi(h), Phi(R^j) order d^2
    import random
    rng = random.Random(1000 + m * 37 + len(T))
    ident = (('rot', 0), [0] * m)
    letters = ['R', 'r', 'S']

    def word_el(w):
        el = ident
        for ch in w:
            el = dihedral_level1_mul(gens[ch], el, m, O)
        return el

    def rand_word(L):
        return ''.join(rng.choice(letters) for _ in range(L))

    fails = 0
    for _ in range(trials):
        a = rand_word(rng.randint(0, 8))
        b = rand_word(rng.randint(0, 8))
        ab = dihedral_level1_mul(word_el(a), word_el(b), m, O)
        if phi_sum(ab, O) != (phi_sum(word_el(a), O) + phi_sum(word_el(b), O)) % O:
            fails += 1
    # order of Phi(R^j) for j=-8..8
    vals = set()
    for j in range(-8, 9):
        w = ('R' * j) if j >= 0 else ('r' * (-j))
        vals.add(phi_sum(word_el(w), O))
    order_t = O // math.gcd(O, len(T))
    return {
        'm': m, 'T': sorted(T), 'g': g, 'd': d, 'O': O,
        'hom_failures': fails,
        'phi_R_value': len(T) % O,
        'phi_R_image_order': order_t,
        'd_squared': d * d,
        'image_order_equals_d2': order_t == d * d,
        'distinct_17_power_images': len(vals),
        'clears_17': len(vals) >= 17,
    }


def classify_supports(max_m=201):
    odd_m = [m for m in range(3, max_m + 1, 2)]
    total = works = residual = 0
    residual_examples = []
    residual_m = []
    for m in odd_m:
        any_res = False
        for t in range(1, m):
            total += 1
            g = math.gcd(m, t)
            d = m // g
            O = m * m // g
            assert O // math.gcd(O, t) == d * d
            if d >= 5:
                works += 1
            else:
                residual += 1
                any_res = True
                if len(residual_examples) < 12:
                    residual_examples.append({'m': m, '|T|': t, 'g': g, 'd': d,
                                              'O': O, 'phi_R_order': d * d})
        if any_res:
            residual_m.append(m)
    # verify residual structure: m=3c, t=c or 2c
    bad = []
    for m in residual_m:
        c = m // 3
        for t in range(1, m):
            d = m // math.gcd(m, t)
            if d < 5 and t not in (c, 2 * c):
                bad.append((m, t))
    return {
        'max_m': max_m,
        'odd_m_checked': len(odd_m),
        'supports_total': total,
        'supports_d_ge_5_cleared': works,
        'supports_d_lt_5': residual,
        'residual_d_values': sorted({e['d'] for e in residual_examples}),
        'residual_examples': residual_examples,
        'residual_m_first': residual_m[:20],
        'residual_structure_all_m_eq_3c_t_c_or_2c': len(bad) == 0,
        'bad_structure': bad[:5],
    }


def stage_window_small():
    """Light exact B8/B7/LB checks for small m using g1 sparse-orbit helper."""
    import g1_sparse_orbit_splitting_check as g1
    records = []
    cases = []
    # all m=3 supports, all m=5 supports
    for m in (3, 5):
        for mask in range(1, (1 << m) - 1):
            T = {i for i in range(m) if mask >> i & 1}
            cases.append((m, T, f'all_mask_{mask}'))
    # small samples for m=7,9,15
    samples = {
        7: [{0}, {1, 2}, {0, 1, 2}, {0, 1, 2, 3, 4, 5}],
        9: [{0, 1, 2}, {0, 3, 6}, {0, 1, 3}, {0, 1, 4},
            {3, 4, 5, 6, 7, 8}, {0, 3, 6, 7, 8} & set(range(9))],
        15: [{0, 1, 2, 3, 4}, {0, 3, 6, 9, 12}],
    }
    # clean invalid samples (must be proper nonempty)
    for m, pats in samples.items():
        for T in pats:
            if 0 < len(T) < m:
                cases.append((m, set(T), 'sample'))
    for m, T, tag in cases:
        rec = g1.run_case(m, T, cap=20000)
        out = {
            'm': m, 'T': sorted(T), 'tag': tag,
            'B8': rec.get('B8'), 'ratio_8_7': rec.get('last_ratio'),
            'beta': rec.get('beta'), 'P_classes': rec.get('P_classes'),
            'cycle_type_Pclass_LB': rec.get('cycle_type_Pclass_LB'),
            'capped': rec.get('capped'),
        }
        records.append(out)
    # summaries
    m3 = [r for r in records if r['m'] == 3 and not r['capped']]
    m5 = [r for r in records if r['m'] == 5 and not r['capped']]
    def summ(rs):
        if not rs:
            return {}
        return {
            'n': len(rs),
            'B8_values': sorted({r['B8'] for r in rs}),
            'ratio_min': min(r['ratio_8_7'] for r in rs),
            'ratio_max': max(r['ratio_8_7'] for r in rs),
            'beta_min': min(r['beta'] for r in rs),
            'LB_min': min(r['cycle_type_Pclass_LB'] for r in rs),
            'LB_values': sorted({r['cycle_type_Pclass_LB'] for r in rs}),
        }
    return {'records': records, 'm3_summary': summ(m3), 'm5_summary': summ(m5)}


def main():
    # homomorphism checks on small m
    hom = []
    for m, T in [(3, [0]), (3, [0, 1]), (5, [0]), (5, [1, 2]), (7, [1, 2]), (9, [0, 3, 6])]:
        hom.append(check_homomorphism_small(m, T, trials=120))
    cls = classify_supports(max_m=201)
    t0 = time.time()
    win = stage_window_small()
    data = {
        'lemma_G1g_A_checks': hom,
        'support_classification_odd_up_to_201': cls,
        'small_window_checks': win,
        'small_window_seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1g_dihedral.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('hom checks all pass:', all(h['hom_failures'] == 0 and h['image_order_equals_d2'] for h in hom))
    print('classification:', {k: cls[k] for k in ('supports_total', 'supports_d_ge_5_cleared', 'supports_d_lt_5', 'residual_structure_all_m_eq_3c_t_c_or_2c')})
    print('m3 summary:', win['m3_summary'])
    print('m5 summary:', win['m5_summary'])


if __name__ == '__main__':
    main()
