#!/usr/bin/env python3
"""G2e: root-class tariff for arbitrary extra-state roots, q=5,9,11.

Computes for each standard seed:
  |P_q|, P_q-conjugacy classes, standard B_8(P_q) size and P-classes E_P,
  slack = 16 - E_P (maximum number of P-classes outside the standard
  B_8 classes that can be met by B_8(G_2) under E_cl(B_8)<=16),
  number of excluded P-classes and elements (P classes not met by B_8),
  rotation/translation breakdown of excluded classes.

Output: output/g2e_root_class_tariff.json
"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from g2c_derived_invisible_audit import build_root  # noqa: E402


def analyze(q, maskpair):
    A, r, m = build_root(q, maskpair)

    def inv(p):
        z = [0] * A
        for i, x in enumerate(p):
            z[x] = i
        return z
    ri, mi = inv(r), inv(m)
    gens = [(r, ri), (ri, r), (m, mi), (mi, m)]
    ident = tuple(range(A))
    # BFS all P and distances from standard ball
    dist = {ident: 0}
    front = [ident]
    elems = [ident]
    while front:
        nxt = []
        for x in front:
            for g, _gi in gens:
                y = tuple(g[a] for a in x)
                if y not in dist:
                    dist[y] = dist[x] + 1
                    nxt.append(y)
                    elems.append(y)
        front = nxt
    # conjugacy classes
    gens_inv = gens
    orbcache = {}

    def conj_class(x):
        if x in orbcache:
            return orbcache[x]
        orb = {x}
        st = [x]
        while st:
            z = st.pop()
            for g, gi in gens_inv:
                w = tuple(g[z[gi[a]]] for a in range(A))
                if w not in orb:
                    orb.add(w)
                    st.append(w)
        fr = frozenset(orb)
        for y in orb:
            orbcache[y] = fr
        return fr

    for x in elems:
        conj_class(x)
    all_classes = {orbcache[x] for x in elems}
    B8 = {x for x, d in dist.items() if d <= 8}
    B8_classes = {orbcache[x] for x in B8}
    excluded = all_classes - B8_classes

    def rotpart(p):
        return (p[0] // 2) % q

    def class_rot_type(c):
        # all elements of a P-class have the same rotation-part conjugacy
        # type: either rotation part 0 (translation class) or nonzero d.
        ds = sorted({rotpart(x) for x in c})
        return {'0_translation': True} if ds == [0] else {'nonzero_rotation': True}
    exc_breakdown = Counter()
    exc_elem = 0
    for c in excluded:
        exc_elem += len(c)
        if all(rotpart(x) == 0 for x in c):
            exc_breakdown['translation'] += 1
        else:
            exc_breakdown['nonzero_rotation'] += 1
    return {
        'q': q, 'maskpair': list(maskpair), 'A': A,
        'P_order': len(elems),
        'diameter_standard_h_m': max(dist.values()),
        'P_conjugacy_classes': len(all_classes),
        'B8_size': len(B8),
        'E_P_B8_exact': len(B8_classes),
        'slack_16_minus_E_P': 16 - len(B8_classes),
        'B8_class_size_distribution': dict(sorted(Counter(len(c) for c in B8_classes).items())),
        'all_class_size_distribution': dict(sorted(Counter(len(c) for c in all_classes).items())),
        'excluded_P_classes': len(excluded),
        'excluded_elements': exc_elem,
        'excluded_class_types': dict(exc_breakdown),
        'all_P_classes_met_by_B8': len(excluded) == 0,
        'note': (
            'Every element of B_8(G_2), in particular every state '
            'generator (length 1), projects into B_8(P_q) under the '
            'standard h,m word metric only if its root word uses h,m; '
            'for general extra roots the valid statement is: B_8(G_2) '
            'meets at most 16 P_q-classes in total, and the standard '
            'h,m lifts already meet E_P distinct ones, so at most '
            '16-E_P additional P_q-classes can occur. For q=11 the '
            'slack is 0, forcing absorption into the 16 standard classes.'),
    }


def main():
    out = {'meta': {
        'script': 'scripts/g2e_root_class_tariff.py',
        'date': '2026-12-17',
        'note': 'Root-class tariff certificate; no shared docs edited.',
    }}
    seeds = [(5, (0, 1)), (9, (0, 3)), (11, (0, 1))]
    out['root_class_tariff'] = {str(q): analyze(q, mp) for q, mp in seeds}
    out_path = os.path.join(ROOT, 'output', 'g2e_root_class_tariff.json')
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', out_path)


if __name__ == '__main__':
    main()
