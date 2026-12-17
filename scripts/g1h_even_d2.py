#!/usr/bin/env python3
"""G1h: even-m dihedral d=2 residual (m=2c, |T|=c).

For even m>=4 and d=2:
  * the fixed quotient Psi=(Phi_2, chi_r, chi_s) has image order 8;
  * the full abelianization image of R has order N = gcd of relation
    values l(u)=m*u_0+2*sum_{i>0}u_i (computed by Smith normal form);
    G_3^ab = <X> x C_2 with X order N, so B_8 realizes
      min(17,N) + min(15,N)
    distinct abelian images (pure R^j, |j|<=8, and S R^k, |k|<=7).
    In particular every N>=9 gives at least 18 classes.
  * only N<=8 is not closed by abelianization alone.

This script:
  - exhaustively computes, for m=4,6,8 and all |T|=m/2 supports, the
    exact cycle-type/root-P-class lower bound LB and N;
  - verifies that every support is closed either by N>=9 (abelian) or
    by LB>=17 (cycle type);
  - computes the N distribution for all 252 supports at m=10;
  - records N samples for m=12,14,16,18.
Output: output/g1h_even_d2.json
"""
import itertools, json, math, os, random, sys, time
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_dihedral_all as dh
import g1e_sparse_families_check as sf


def pair_lb(m, T, cap=4000):
    A = m
    idp = list(range(A))
    rot = [(a + 1) % A for a in range(A)]
    refl = [(-a) % A for a in range(A)]
    trans = [[0] * A, [1 if a in T else 0 for a in range(A)], [0] * A]
    rec = sf.run(A, trans, [idp, rot, refl], 'd2', cap=cap)
    return {
        'B8': rec.get('B8'), 'ratio': rec.get('ratio'),
        'beta': rec.get('beta'), 'LB': rec.get('LB'),
        'P_classes': rec.get('P_classes'), 'capped': rec.get('capped'),
    }


def main():
    t0 = time.time()
    exhaustive = {}
    failures = []
    for m in (4, 6, 8):
        t = m // 2
        rows = []
        dist = Counter()
        for T in itertools.combinations(range(m), t):
            T = list(T)
            N = dh.abelian_N_even(m, T)
            rec = pair_lb(m, T)
            ab_classes = min(17, N) + min(15, N)
            closed_ab = N >= 9
            closed_cycle = rec['LB'] is not None and rec['LB'] >= 17
            closure = 'abelian' if closed_ab else ('cycle' if closed_cycle else 'OPEN')
            if closure == 'OPEN':
                failures.append({'m': m, 'T': T, 'N': N, 'LB': rec['LB'],
                                 'B8': rec['B8']})
            dist[(N, rec['LB'], closure)] += 1
            rows.append({
                'T': T, 'N_abelian': N, 'abelian_classes_B8': ab_classes,
                'LB_cycle': rec['LB'], 'P_classes': rec['P_classes'],
                'B8': rec['B8'], 'ratio_8_7': rec['ratio'],
                'beta': rec['beta'], 'closure': closure,
            })
        exhaustive[str(m)] = {
            'n_supports': len(rows),
            'N_distribution': {str(k): v for k, v in sorted(Counter(r['N_abelian'] for r in rows).items())},
            'all_closed': all(r['closure'] != 'OPEN' for r in rows),
            'low_cycle_LB_cases': [r for r in rows if r['LB_cycle'] is not None and r['LB_cycle'] < 17],
            'N8_cases_cycle_LB_min': min((r['LB_cycle'] for r in rows if r['N_abelian'] == 8), default=None),
            'records': rows,
        }
        print('m', m, 'supports', len(rows), 'dist', dict(sorted(dist.items(), key=str)))

    # m=10 all supports N distribution (SNF only, fast)
    m = 10
    t = 5
    n_dist = Counter()
    for T in itertools.combinations(range(m), t):
        n_dist[dh.abelian_N_even(m, list(T))] += 1
    m10 = {
        'n_supports': sum(n_dist.values()),
        'N_distribution': {str(k): v for k, v in sorted(n_dist.items())},
        'all_N_ge_9': all(k >= 9 for k in n_dist),
    }

    # samples for larger even m
    rng = random.Random(11)
    samples = []
    fixed = {
        12: [[0, 1, 6, 7, 9, 10], list(range(6))],
        14: [list(range(7))],
        16: [list(range(8))],
        18: [list(range(9))],
    }
    for m in (12, 14, 16, 18):
        t = m // 2
        Ts = list(fixed.get(m, [])) + [sorted(rng.sample(range(m), t)) for _ in range(3)]
        for T in Ts:
            N = dh.abelian_N_even(m, T)
            samples.append({
                'm': m, 'T': T, 'N_abelian': N,
                'closed_by_abelian': N >= 9,
                'abelian_classes_B8': min(17, N) + min(15, N),
            })

    data = {
        'exhaustive_m4_m6_m8': exhaustive,
        'm10_all_supports_N': m10,
        'samples_m12_18': samples,
        'open_failures': failures,
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1h_even_d2.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('open failures:', failures)
    print('m10 all N>=9:', m10['all_N_ge_9'], m10['N_distribution'])
    print('samples N:', [(r['m'], r['N_abelian']) for r in samples])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
