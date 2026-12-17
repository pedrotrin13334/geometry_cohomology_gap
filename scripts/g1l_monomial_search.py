#!/usr/bin/env python3
"""G1l: adversarial monomial d=4,5 dichotomy search.

Searches for a table with pair-LB<17 and beta>0.6, ratio>1.5 (a
dichotomy counterexample) using:
  * 100 random mixed tables per d (sections chosen randomly from
    bit-constant, pair-constant, or arbitrary patterns);
  * 120 single/double mutations around every degenerate low seed
    (root-only, full/bit-constant invariant, full pair-constant).
All low cases found are fully enumerated for ratio/beta.  No
counterexample was found in prior G1h/G1j/G1k screens or here.

Output: output/g1l_monomial.json
"""
import json, math, os, random, sys, time
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_monomial_wider as mw


def main():
    time_start = time.time()
    rng = random.Random(7001)
    results = {}
    overall_lows = []
    for d in (4, 5):
        A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d)
        outs = [idp, rot, flip]
        lows = []
        ok = 0; capped = 0

        def test(SH, ST, tag):
            nonlocal ok, capped
            rec = mw.early_run(A, [[0] * A, SH, ST], outs,
                               threshold=17, max_elems=4000)
            if rec['ok17']:
                ok += 1
            elif rec['capped']:
                capped += 1
            else:
                full = mw.full_ball(A, [[0] * A, SH, ST], outs,
                                    max_elems=4000)
                row = {'tag': tag, 'SH': SH[:], 'ST': ST[:],
                       'LB': full['LB'], 'B8': full['B8'],
                       'ratio_8_7': full['ratio_8_7'],
                       'beta': full['beta'],
                       'passes_numerical_stage':
                           (full['beta'] > 0.6 and full['ratio_8_7'] > 1.5)}
                lows.append(row)

        # random mixed patterns
        for i in range(100):
            mode = rng.choice(['arbitrary', 'bitconstant', 'pairconstant'])
            if mode == 'arbitrary':
                SH = [rng.randint(0, 2) for _ in range(A)]
                ST = [rng.randint(0, 2) for _ in range(A)]
            elif mode == 'bitconstant':
                pH = [rng.randint(0, 2) for _ in range(2)]
                pT = [rng.randint(0, 2) for _ in range(2)]
                SH = [pH[a % 2] for a in range(A)]
                ST = [pT[a % 2] for a in range(A)]
            else:
                pH = [rng.randint(0, 2) for _ in range(d)]
                pT = [rng.randint(0, 2) for _ in range(d)]
                SH = [pH[a // 2] for a in range(A)]
                ST = [pT[a // 2] for a in range(A)]
            test(SH, ST, f'random_{mode}_{i}')

        # mutations around degenerate seeds
        seeds = [
            ([0] * A, [0] * A),
            ([1] * A, [0] * A),
            ([1 if a % 2 == 0 else 0 for a in range(A)], [0] * A),
            ([1 if a % 2 == 1 else 0 for a in range(A)], [0] * A),
            ([0] * A, [2] * A),
            ([0] * A, [2 if a % 2 == 0 else 0 for a in range(A)]),
        ]
        for si, (SH0, ST0) in enumerate(seeds):
            SH = SH0[:]; ST = ST0[:]
            for it in range(20):
                for _ in range(rng.randint(1, 2)):
                    val = rng.choice([0, 1, 2])
                    if rng.random() < 0.5:
                        SH[rng.randrange(A)] = val
                    else:
                        ST[rng.randrange(A)] = val
                test(SH, ST, f'mut_seed{si}_{it}')

        results[str(d)] = {
            'n_tested': ok + capped + len(lows),
            'ok17': ok, 'capped': capped, 'low_count': len(lows),
            'low_ratio_max': max((x['ratio_8_7'] for x in lows), default=None),
            'any_low_passes_numerical_stage':
                any(x['passes_numerical_stage'] for x in lows),
            'lows': lows[:10],
        }
        overall_lows.extend(lows)

    data = {
        'adversarial_search': results,
        'overall': {
            'any_counterexample_with_ratio_gt_1_5_beta_gt_0_6': any(
                x['passes_numerical_stage'] for x in overall_lows),
            'low_ratio_max': max((x['ratio_8_7'] for x in overall_lows),
                                 default=None),
        },
        'status': 'COMPUTATIONAL/GOAL (uniform all-table proof still open)',
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1l_monomial.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    for d in (4, 5):
        r = results[str(d)]
        print('d', d, {k: r[k] for k in ('n_tested', 'ok17', 'capped',
                                         'low_count', 'low_ratio_max',
                                         'any_low_passes_numerical_stage')})
    print('overall:', data['overall'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
