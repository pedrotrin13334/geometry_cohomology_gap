#!/usr/bin/env python3
"""G1f: finite verification of Lemma G1f-B (root-id geometric witness lemma).

Checks on all nonempty proper supports for m=11,13 (and seeded random
supports for m=17) that for words A=RSRS, B=RSRSrSrS, C=RRSRRS:
  z_A >= z_C, equality iff z_A=z_C=0, 0 < z_B < m,
and that {identity, A, B, C} yields at least 3 distinct root-id cycle
types (encoded by zero counts).

Output: output/g1f_rootid_lemma_check.json
"""
import json, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1f_algebraic_cycle as ac

WORDS = {'A': 'RSRS', 'B': 'RSRSrSrS', 'C': 'RRSRRS'}


def zero_counts(m, mask):
    z = {}
    for k, w in WORDS.items():
        al, be, terms = ac.sym_word(m, w)
        e = ac.eval_e(m, mask, terms)
        z[k] = sum(1 for x in e if x == 0)
    return z


def main():
    out = {'m': {}}
    for m in (11, 13):
        rec = {'n_checked': 0, 'fail_ge': 0, 'fail_eqpos': 0,
               'fail_B_zero_or_m': 0, 'fail_distinct_lt3': 0}
        for mask in range(1, (1 << m) - 1):
            rec['n_checked'] += 1
            z = zero_counts(m, mask)
            if z['A'] < z['C']:
                rec['fail_ge'] += 1
            if z['A'] == z['C'] and z['A'] > 0:
                rec['fail_eqpos'] += 1
            if not (0 < z['B'] < m):
                rec['fail_B_zero_or_m'] += 1
            if len({m, z['A'], z['B'], z['C']}) < 3:
                rec['fail_distinct_lt3'] += 1
        out['m'][str(m)] = rec
        print('m', m, rec)
    m = 17
    rng = random.Random(20261217)
    rec = {'n_checked': 5000, 'fail_ge': 0, 'fail_eqpos': 0,
           'fail_B_zero_or_m': 0, 'fail_distinct_lt3': 0}
    for _ in range(rec['n_checked']):
        s = rng.randint(1, m - 1)
        bits = rng.sample(range(m), s)
        mask = sum(1 << b for b in bits)
        z = zero_counts(m, mask)
        if z['A'] < z['C']:
            rec['fail_ge'] += 1
        if z['A'] == z['C'] and z['A'] > 0:
            rec['fail_eqpos'] += 1
        if not (0 < z['B'] < m):
            rec['fail_B_zero_or_m'] += 1
        if len({m, z['A'], z['B'], z['C']}) < 3:
            rec['fail_distinct_lt3'] += 1
    out['m']['17_random5000'] = rec
    print('m17 random', rec)
    path = os.path.join(ROOT, 'output', 'g1f_rootid_lemma_check.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path)


if __name__ == '__main__':
    main()
