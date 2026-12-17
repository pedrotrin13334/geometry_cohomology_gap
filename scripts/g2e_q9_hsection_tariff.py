#!/usr/bin/env python3
"""G2e: q=9 H-section binary model structural split.

In the q=9 H-section family (M root-only, H sections H on S or I),
all depth-2 sections are rotations in <r> isomorphic to C_9, so:
  * J_2 embeds in C_9^A (odd exponent dividing 9);
  * kappa(H^9) is constant on the two r-cycles b=0 and b=1 with values
    |S cap {even letters}| mod 9 and |S cap {odd letters}| mod 9;
  * because sections of H^9 are rotations, kappa(H^9)=0 iff H^9=1 iff
    both counts are 0 or 9 mod 9 (i.e. each in {0,9}).
Boundary cases:
  - S=empty or full: H^9=1 and G_2 = P_9 (root-only states), order 576,
    finite/saturated (B_8=342, E_cl(B_8)=13=E_P);
  - S=all even letters or all odd letters: H^9=1, B_8=430,
    cycle-type+root LB=26 >=17.
Abelianization-visible H^9: in any abelian quotient, chi(H)^9 has order
3 or 9 (J_2 odd exponent 9), so ord(chi(H)) is 27 or 81 >= 17 and the
17-power tariff (G2b-2) clears the quotient.

Output: output/g2e_q9_hsection_tariff.json
"""
import json
import os
import random
import sys
import time
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from g2c_derived_invisible_audit import (  # noqa: E402
    build_root, level_perm, power_perm, evaluate,
)


def h9_identity_check(S, q=9, mp=(0, 3)):
    A, r, m = build_root(q, mp)
    idp = list(range(A))
    Sset = set(S)
    trans = [[0] * A,
             [1 if a in Sset else 0 for a in range(A)],
             [0] * A]
    H = level_perm(trans, [idp, r, m], 1, 2, A)
    ident = np.arange(A * A, dtype=np.int32)
    return bool(np.array_equal(power_perm(H, q), ident))


def main():
    t0 = time.time()
    q, mp, A = 9, (0, 3), 18
    out = {'meta': {
        'script': 'scripts/g2e_q9_hsection_tariff.py',
        'date': '2026-12-17',
        'note': 'G2e q=9 H-section structural split; no shared docs edited.',
    }}
    # verify H^9 identity criterion on boundary + random masks
    boundary = {
        'empty': [], 'full': list(range(A)),
        'all_even': list(range(0, A, 2)),
        'all_odd': list(range(1, A, 2)),
    }
    rng = random.Random(20261217)
    checks = []
    for name, S in boundary.items():
        even = sum(1 for a in S if a % 2 == 0)
        odd = len(S) - even
        checks.append({
            'name': name, 'S': S, 'even_count': even, 'odd_count': odd,
            'H9_identity': h9_identity_check(S),
            'predicted_identity': (even % 9 == 0 and odd % 9 == 0),
        })
    rand_checked = 0
    rand_match = 0
    for _ in range(30):
        k = rng.randrange(A + 1)
        S = sorted(rng.sample(range(A), k))
        even = sum(1 for a in S if a % 2 == 0)
        odd = k - even
        hid = h9_identity_check(S)
        pred = (even % 9 == 0 and odd % 9 == 0)
        rand_checked += 1
        if hid == pred:
            rand_match += 1
        if hid != pred:
            checks.append({'random_exception': S, 'H9_identity': hid, 'predicted': pred})
    out['H9_identity_criterion_checks'] = {
        'boundary': checks,
        'random_checked': rand_checked,
        'random_matches': rand_match,
    }
    # exact ball data for boundary masks
    boundary_stats = {}
    for name, S in boundary.items():
        ev = evaluate(q, mp, S, do_gap=False)
        boundary_stats[name] = {
            'S_size': len(S),
            'B8': ev['B8'],
            'root_classes': ev['root_classes'],
            'distinct_cycle_types': ev['distinct_cycle_types'],
            'cycle_type_LB': ev['cycle_type_LB'],
            'H_order_depth2': ev['H_order_depth2'],
            'Hq_nontrivial': ev['Hq_nontrivial'],
        }
    out['boundary_mask_ball_stats'] = boundary_stats
    # visible H^9 consequence arithmetic certificate
    out['visible_H9_17power_consequence'] = {
        'J2_sections_subgroup': 'C_9^A, exponent 9',
        'callable_orders_of_chi_H9': [1, 3, 9],
        'if_nontrivial_order_chi_H9': [3, 9],
        'divides_81_possible_orders_chi_H_le_16_none': [
            n for n in range(1, 17)
            if n // __import__('math').gcd(n, 9) in (3, 9)
        ],
        'possible_orders_chi_H_when_H9_visible_within_81': [27, 81],
        '17_power_tariff_clears_orders_ge_17': True,
    }
    out['meta']['elapsed_seconds'] = round(time.time() - t0, 2)
    out_path = os.path.join(ROOT, 'output', 'g2e_q9_hsection_tariff.json')
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', out_path, 'elapsed', round(time.time() - t0, 2))


if __name__ == '__main__':
    main()
