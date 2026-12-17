#!/usr/bin/env python3
"""G1g: shared G3e-O3 sparse large-orbit checks.

Light arithmetic/structural checks connecting the G1 splitting arguments to
G3e-O3 (unbounded alphabet / P-orbit size at bounded g_m):

  * cyclic C_m regular on m letters, m>=17: H^j, -8<=j<=8, give 17 distinct
    roots in abelian P=C_m (actually min(17,m) distinct);
  * affine rank-one AGL(1,p), p>=17: H^j multiplier classes plus the
    translation class give >=17 root P-classes (16+1 for p=17, 17+1 for
    p>=19);
  * monomial C_2^d semidirect C_d on 2d letters, d>=17: H^j give 17
    distinct rotation-conjugacy classes in P;
  * dihedral D_m on m letters, odd m: lifted homomorphism Phi_2 gives cyclic
    quotient order d^2 (d=m/gcd(m,|T|)) hence clears d>=5; residual d=3
    (m=3c, |T|=c or 2c) is listed explicitly;
  * abelian-root bounded-g observation: if P is abelian and
    E_cl^P(B_8(P))<=16, Lemma 7/Cou 69 forces every state root image to have
    order <=16, hence with g_m<=g0 bounded the group P (and a regular
    orbit size) is bounded by a function of g0; unbounded regular abelian
    orbits cannot stay under budget.

Output: output/g1g_g3e.json
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def primitive_root(p):
    def order(x):
        k = 1
        y = x
        while y != 1:
            y = (y * x) % p
            k += 1
        return k
    for a in range(2, p):
        if order(a) == p - 1:
            return a
    return None


def is_prime(n):
    if n < 2:
        return False
    for q in range(2, int(n ** 0.5) + 1):
        if n % q == 0:
            return False
    return True


def cyclic_checks(ms=range(17, 51)):
    return [{'m': m, 'distinct_roots_from_17_powers': len({j % m for j in range(-8, 9)}),
             'clears_17': len({j % m for j in range(-8, 9)}) >= 17} for m in ms]


def affine_checks(ps=(17, 19, 23, 29, 31, 37, 41, 43, 47)):
    out = []
    for p in ps:
        a = primitive_root(p)
        mult_classes = set()
        for j in range(-8, 9):
            u = pow(a, j, p)
            mult_classes.add(('mult', u if u != 1 else 1))
        # in AGL(1,p): identity separate; u!=1 per multiplier; nonzero
        # translations one extra class.
        total = len(mult_classes) + 1
        out.append({'p': p, 'primitive_a': a, 'multiplier_classes': len(mult_classes),
                    'plus_translation_class': total, 'clears_17': total >= 17})
    return out


def monomial_root_power_checks(ds=range(17, 61)):
    out = []
    for d in ds:
        hs = {j % d for j in range(-8, 9)}
        # rotation exponent h is invariant under B_d conjugation
        out.append({'d': d, 'distinct_rotation_classes': len(hs), 'clears_17': len(hs) >= 17})
    return out


def dihedral_lift_classification(max_m=201):
    odd = [m for m in range(3, max_m + 1, 2)]
    cleared = residual = 0
    residual_examples = []
    for m in odd:
        for t in range(1, m):
            g = math.gcd(m, t)
            d = m // g
            O = m * m // g
            order_phi_R = O // math.gcd(O, t)
            assert order_phi_R == d * d
            if d >= 5:
                cleared += 1
            else:
                residual += 1
                if len(residual_examples) < 10:
                    residual_examples.append({'m': m, '|T|': t, 'd': d, 'O': O,
                                              'phi_R_order': order_phi_R})
    return {'max_m': max_m, 'cleared_d_ge_5': cleared, 'residual_d_eq_3': residual,
            'residual_examples': residual_examples,
            'residual_form': 'm=3c, |T|=c or 2c (c odd), including m=3'}


def main():
    data = {
        'cyclic_large_orbit': cyclic_checks(),
        'affine_large_orbit': affine_checks(),
        'monomial_large_orbit': monomial_root_power_checks(),
        'dihedral_lift_classification': dihedral_lift_classification(),
        'abelian_root_bounded_g_note': {
            'statement': 'For abelian root P with E_cl^P(B_8)<=16, every state root image has order <=16 (L7/Cor69.2); if g_m<=g0 bounded then P is a quotient of a product of <=g0 cyclic groups of order <=16, hence |P|<=16^{g0} (sharper via lcm); regular orbit size |P| is bounded.',
            'status': 'PROVED (from L7/Cor69.2)',
        },
    }
    path = os.path.join(ROOT, 'output', 'g1g_g3e.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('cyclic all clear:', all(r['clears_17'] for r in data['cyclic_large_orbit']))
    print('affine all clear:', all(r['clears_17'] for r in data['affine_large_orbit']))
    print('monomial all clear:', all(r['clears_17'] for r in data['monomial_large_orbit']))
    print('dihedral:', {k: v for k, v in data['dihedral_lift_classification'].items() if k != 'residual_examples'})


if __name__ == '__main__':
    main()
