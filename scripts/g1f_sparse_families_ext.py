#!/usr/bin/env python3
"""G1f: extended sparse-template checks and verifications.

1) Monomial/hyperoctahedral sparse templates d=3..8, several nonempty
   proper pair supports (using g1e_sparse_families_check.run).
2) Arithmetic verification of the cyclic-template root-class lemma for
   m>=17 (17 distinct roots r^j, j=-8..8).
3) Arithmetic verification of the affine rank-one root-class lemma for
   primes p>=17 (17 distinct AGL(1,p) root conjugacy classes from
   multiplications a^j, j=-8..8, and one translation class).

Output: output/g1f_sparse_families_ext.json
"""
import json, os, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1e_sparse_families_check as sf


def monomial_ext():
    out = []
    for d in (3, 4, 5, 6, 7, 8):
        A = 2 * d
        idp = list(range(A))
        rot = [2 * ((a // 2 + 1) % d) + (a % 2) for a in range(A)]
        flip = [a ^ 1 if a // 2 == 0 else a for a in range(A)]
        supports = [
            ('singleton_pair0', {0}),
            ('singleton_pair1', {1 % d}),
            ('half_pairs', set(range((d + 1) // 2))),
            ('all_but0', set(range(1, d))),
            ('all_but1', {i for i in range(d) if i != 1}),
            ('pair0_pair1', {0, 1} if d > 2 else {0}),
        ]
        seen = set()
        for name, pset in supports:
            key = tuple(sorted(pset))
            if key in seen or not pset or len(pset) == d:
                continue
            seen.add(key)
            Tletters = {2 * i + b for i in pset for b in (0, 1)}
            trans = [[0] * A, [1 if a in Tletters else 0 for a in range(A)], [0] * A]
            outs = [idp, rot, flip]
            rec = sf.run(A, trans, outs, f'monomial_d{d}_{name}', cap=4000)
            out.append(rec)
            print(rec.get('label'), 'B8', rec.get('B8'), 'P_classes', rec.get('P_classes'),
                  'LB', rec.get('LB'), 'capped', rec.get('capped'), flush=True)
    return out


def cyclic_root_lemma_check(ms=(17, 19, 23, 29, 31)):
    out = []
    for m in ms:
        roots = {(j % m) for j in range(-8, 9)}
        # root group C_m conjugacy classes are singletons; distinct roots => distinct classes
        out.append({
            'm': m, 'j_range': '-8..8', 'n_words': 17,
            'distinct_root_rotations': len(roots),
            'root_P_classes_distinct': len(roots) >= 17,
            'certifies_17': len(roots) >= 17,
        })
    return out


def primitive_root(p):
    def order(x):
        k = 1; y = x
        while y != 1:
            y = y * x % p; k += 1
        return k
    for a in range(2, p):
        if order(a) == p - 1:
            return a
    return None


def affine_root_lemma_check(primes=(17, 19, 23, 29, 31)):
    out = []
    for p in primes:
        a = primitive_root(p)
        classes = []
        for j in range(-8, 9):
            u = pow(a, j, p)
            if u == 1:
                classes.append(('id_multiplier_1', 1))
            else:
                # in AGL(1,p), maps with multiplier u != 1 form one class
                classes.append(('multiplier', u))
        # translation state (root +1) is another conjugacy class
        classes.append(('nonzero_translation', 1))
        out.append({
            'p': p, 'primitive_a': a,
            'n_multiplier_words': 17,
            'n_multiplier_classes': len(set(c for c in classes if c[0] != 'nonzero_translation')),
            'plural_translation_class_added': True,
            'total_distinct_root_P_classes': len(set(classes)),
            'certifies_17': len(set(classes)) >= 17,
        })
    return out


def main():
    data = {'monomial': monomial_ext()}
    data['cyclic_root_class_lemma_check'] = cyclic_root_lemma_check()
    data['affine_root_class_lemma_check'] = affine_root_lemma_check()
    path = os.path.join(ROOT, 'output', 'g1f_sparse_families_ext.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    for rec in data['cyclic_root_class_lemma_check']:
        print('cyclic', rec)
    for rec in data['affine_root_class_lemma_check']:
        print('affine', rec)


if __name__ == '__main__':
    main()
