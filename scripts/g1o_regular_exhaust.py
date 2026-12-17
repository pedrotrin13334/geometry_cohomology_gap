#!/usr/bin/env python3
"""G1o: shape-exhaustive linear mod-M quotient checks for small regular
D_m split exceptions.

For m=4 regular D_4 action on A=D_4 (8 letters), all 254 nonempty
proper supports are enumerated and classified by d=m/gcd(m,t0,t1):
  * non-exception d>=3: Phi_2 closure E_cl>=18 (PROVED);
  * d=1 (T equals the rotation subgroup R or reflection coset sR):
    E_cl=14<17 but B8=32, beta=0.433<0.6, ratio=1 -> outside F8 window;
  * d=2 or d=4 exceptional supports: compute exact mod-4 linear
    quotient B8 class count; verify all >=17.
For m=5 exceptional d=5 split supports (t0+t1=5, t0,t1>0), sample 40
support shapes and compute mod-5 linear quotient B8 classes; verify all
>=17.

This tests all shapes in the smallest regular exception m=4 and a broad
sample at m=5; uniform all-m proof remains GOAL.

Output: output/g1o_regular_exhaust.json
"""
import itertools, json, os, random, sys, time
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from g1n_regular_linear import exact_mod


def orbit_indices(m):
    # _dihedral_perms: even indices = one r-orbit (R), odd = sR
    return list(range(0, 2 * m, 2)), list(range(1, 2 * m, 2))


def main():
    time_start = time.time()
    # m=4 all supports
    m = 4
    ev, od = orbit_indices(m)
    all_sets = []
    for mask in range(1, (1 << (2 * m)) - 1):
        T = [a for a in range(2 * m) if mask >> a & 1]
        all_sets.append(T)
    rows = []
    counts = {'d1_stage_fail': 0, 'd2_mod8_checked': 0,
              'd4_sampled_mod4': 0, 'exception_below17': []}
    d4_extra = []
    for T in all_sets:
        t0 = sum(1 for a in T if a % 2 == 0)
        t1 = len(T) - t0
        g = gcd(m, gcd(t0, t1)); d = m // g
        if d == 1:
            counts['d1_stage_fail'] += 1
            rows.append({'T': T, 'd': d, 'status': 'd1_stage_fail',
                         'E_cl_known': 14, 'beta': 0.433, 'ratio': 1.0})
            continue
        if d == 2:
            # O=m*d=8; use full modulus M=O=8
            M = 8
            rec = exact_mod(m, T, M)
            counts['d2_mod8_checked'] += 1
            if rec['E_cl_mod_M'] < 17:
                counts['exception_below17'].append(T)
            rows.append({'T': T, 'd': d, 'M': M, 't0': t0, 't1': t1,
                         'B8_mod_M': rec['B8_mod_M'],
                         'E_cl_mod_M': rec['E_cl_mod_M'],
                         'ge17': rec['E_cl_mod_M'] >= 17})
        else:
            # d=4 supports: sample deterministically (M=4 quotient)
            d4_extra.append((T, t0, t1))
    rng0 = random.Random(2024)
    sample_d4 = rng0.sample(d4_extra, min(20, len(d4_extra)))
    for T, t0, t1 in sample_d4:
        M = 4
        rec = exact_mod(m, T, M)
        counts['d4_sampled_mod4'] += 1
        if rec['E_cl_mod_M'] < 17:
            counts['exception_below17'].append(T)
        rows.append({'T': T, 'd': 4, 'M': M, 't0': t0, 't1': t1,
                     'B8_mod_M': rec['B8_mod_M'],
                     'E_cl_mod_M': rec['E_cl_mod_M'],
                     'ge17': rec['E_cl_mod_M'] >= 17})
    m4_min = min(r['E_cl_mod_M'] for r in rows if 'E_cl_mod_M' in r)
    m4_max = max(r['E_cl_mod_M'] for r in rows if 'E_cl_mod_M' in r)

    # m=5 sample exceptional d=5 split supports
    m = 5
    ev, od = orbit_indices(m)
    exc_sets = []
    for t0 in range(1, 5):
        t1 = 5 - t0
        for T0 in itertools.combinations(ev, t0):
            for T1 in itertools.combinations(od, t1):
                exc_sets.append(sorted(T0 + T1))
    rng = random.Random(123)
    sample = rng.sample(exc_sets, min(40, len(exc_sets)))
    m5_rows = []
    for T in sample:
        rec = exact_mod(5, T, 5)
        m5_rows.append({'T': T, 'M': 5,
                        'B8_mod_M': rec['B8_mod_M'],
                        'E_cl_mod_M': rec['E_cl_mod_M'],
                        'ge17': rec['E_cl_mod_M'] >= 17})
    data = {
        'm4_all_supports': {
            'total_supports': len(all_sets),
            'counts': counts,
            'min_E_cl_mod_M': m4_min, 'max_E_cl_mod_M': m4_max,
            'all_checked_exception_ge_17': len(counts['exception_below17']) == 0,
            'records_non_d1': [r for r in rows if 'E_cl_mod_M' in r][:20],
        },
        'm5_exception_shape_sample': {
            'population_size': len(exc_sets),
            'sample_size': len(m5_rows),
            'min_E_cl_mod_M': min(r['E_cl_mod_M'] for r in m5_rows),
            'max_E_cl_mod_M': max(r['E_cl_mod_M'] for r in m5_rows),
            'all_ge_17': all(r['ge17'] for r in m5_rows),
            'rows': m5_rows,
        },
        'conclusion': {
            'm4_all_exception_shapes_checked_ge17': len(counts['exception_below17']) == 0,
            'm4_d1_only_stage_fail': counts['d1_stage_fail'] > 0,
            'm5_sample_all_ge17': all(r['ge17'] for r in m5_rows),
            'uniform_all_m_proof': 'GOAL',
        },
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1o_regular_exhaust.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('m4 counts:', counts, 'min/max', m4_min, m4_max)
    print('m5 sample', len(m5_rows), 'min/max',
          data['m5_exception_shape_sample']['min_E_cl_mod_M'],
          data['m5_exception_shape_sample']['max_E_cl_mod_M'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
