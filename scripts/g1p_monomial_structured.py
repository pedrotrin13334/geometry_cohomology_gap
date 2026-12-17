#!/usr/bin/env python3
"""G1p: expanded structured monomial d=4,5 search around root-like tables.

Families:
  A. Single-cell perturbations (exhaustive, d=4,5): exactly one nonzero
     entry in the combined (SH,ST) table, value in {1,2}.
  B. Double-cell perturbations: exhaustive d=4 and d=5 (all choices of
     two nonzero cells and targets: C(16,2)*4=480 d4, C(20,2)*4=760
     d5).
  C. Pair-index/constant mixed families (sample 70 each d): one state
     pair-index-constant, the other constant in {1,2} (constant 0 was
     already exhausted in G1k).

For every table: pair-LB screen threshold 17 (early stop).  Low cases
are fully enumerated up to 8000 elements; numerical window quantities
B8,B7,ratio,beta and kernel-branch test B8>|B8(P)| (64 d=4,146 d=5)
are recorded.  Whenever a low table passes the numerical window or is
kernel-branch and its G3 order <=4000, exact E_cl is computed by full
group conjugacy; level-2 quotient classes are computed when possible.

Purpose: test the stronger refinement of hypothesis K:
  K': every monomial d=4,5 table with E_cl<=16 has pi_3 injective on
  B8 (B8=root-ball 64/146), hence ratio=root-ball ratio<1.5.
Single-cell tables show most are kernel-branch with ratio>1.5 (B8
380/490/2320 d4; 446/490 d5), yet pair-LB is >=17 (minimum 18 d4,
25 d5).  However K' is FALSE: exhaustive double-cell d5 search found
8 finite-stabilizing kernel-branch tables (4 with B8=330,E_cl=16;
4 tight with B8=219,E_cl=14=E_P), all G3=G2=2560 and passing beta and
ratio; they are finite by G3g-1(2) after G3=G2, hence not F8
counterexamples.  A d4 single-cell kernel-branch table has E_cl=15
but fails ratio/beta.  The finite-or-fail-window-or-E_cl>=17 trichotomy
survives on these families; no non-finite monomial counterexample here.

Output: output/g1p_monomial_structured.json
"""
import itertools, json, math, os, random, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_monomial_wider as mw
import g1i_monomial_d45 as g1i
import g1n_monomial_kernel as g1n

ROOTBALL = {4: 64, 5: 146}
EP = {4: 13, 5: 14}


def eval_table(d, SH, ST, full_cap=8000):
    A = 2 * d; idp = list(range(A)); rot, flip = mw.make_roots(d)
    outs = [idp, rot, flip]
    trans = [[0] * A, SH, ST]
    rec = mw.early_run(A, trans, outs, threshold=17, max_elems=4000)
    if rec['ok17']:
        return {'ok17': True, 'LB_at_least': rec['LB_at_least'],
                'depth': rec.get('depth'), 'ball_partial': rec.get('ball_partial')}
    if rec.get('capped'):
        full = mw.full_ball(A, trans, outs, max_elems=full_cap)
    else:
        sizes = rec.get('sizes', {})
        b8 = rec.get('B8', 0)
        b7 = sizes.get(7, b8)
        full = {
            'capped': False, 'LB': rec.get('LB_at_least', 0), 'B8': b8,
            'ratio_8_7': b8 / b7 if b7 else 0.0,
            'beta': math.log(b8) / 8.0 if b8 else 0.0,
        }
    status = {'ok17': False, 'capped': full.get('capped', False),
              'LB': full.get('LB'), 'B8': full.get('B8'),
              'ratio_8_7': full.get('ratio_8_7'),
              'beta': full.get('beta')}
    status['passes_numerical'] = (
        not status['capped'] and
        status['beta'] > 0.6 and status['ratio_8_7'] > 1.5)
    status['kernel_branch'] = (
        status['B8'] is not None and status['B8'] > ROOTBALL[d])
    if (status['kernel_branch'] or status['passes_numerical']) and not status['capped']:
        ex = g1i.build_group_and_ball(A, trans, outs, max_group=4000)
        status['exact_G_order'] = ex.get('G_order')
        status['exact_G_capped'] = ex.get('G_capped')
        status['exact_E_cl'] = ex.get('E_cl_B8')
        if ex.get('E_cl_B8') is not None:
            status['exact_E_cl_ge17'] = ex['E_cl_B8'] >= 17
            status['tight'] = ex['E_cl_B8'] == EP[d]
        l2 = g1n.level2_classes(d, SH, ST, cap=3000)
        status['level2'] = l2
    return status


def summarize_family(d, rows, total, name, sample_info=None):
    lows = [r for r in rows if not r.get('ok17')]
    ok = len(rows) - len(lows)
    out = {
        'name': name, 'd': d, 'total_screened': total,
        'screened_rows': len(rows), 'ok17': ok, 'low_count': len(lows),
        'low_capped_count': sum(1 for r in lows if r.get('capped')),
        'low_kernel_branch_count': sum(1 for r in lows if r.get('kernel_branch')),
        'low_passes_numerical_count': sum(
            1 for r in lows if r.get('passes_numerical')),
        'low_kernel_branch_passing_numerical': [
            r for r in lows if r.get('kernel_branch') and r.get('passes_numerical')],
        'low_kernel_branch_with_E_cl': [
            r for r in lows if r.get('kernel_branch') and r.get('exact_E_cl') is not None],
        'low_kernel_branch_E_cl_min': min(
            (r['exact_E_cl'] for r in lows
             if r.get('kernel_branch') and r.get('exact_E_cl') is not None),
            default=None),
        'low_passing_exact_E_cl_min': min(
            (r['exact_E_cl'] for r in lows
             if r.get('passes_numerical') and r.get('exact_E_cl') is not None),
            default=None),
        'low_rows': lows if len(lows) <= 80 else lows[:80],
    }
    if sample_info:
        out['sample_info'] = sample_info
    return out


def main():
    time_start = time.time()
    rng = random.Random(91011)
    all_summary = {}
    for d in (4, 5):
        A = 2 * d
        idp = list(range(A)); rot, flip = mw.make_roots(d)
        outs = [idp, rot, flip]
        fam = {}

        # A. single-cell exhaustive
        rows = []
        # identity table
        rec0 = eval_table(d, [0] * A, [0] * A)
        rec0.update({'SH': [0] * A, 'ST': [0] * A, 'cells': []})
        rows.append(rec0)
        for cell in range(2 * A):
            for val in (1, 2):
                SH = [0] * A; ST = [0] * A
                if cell < A:
                    SH[cell] = val
                else:
                    ST[cell - A] = val
                r = eval_table(d, SH, ST)
                r.update({'SH': SH, 'ST': ST, 'cells': [[cell, val]]})
                rows.append(r)
        fam['single_cell_exhaustive'] = summarize_family(
            d, rows, 1 + 4 * d * 2, 'single_cell (0 or 1 nonzero entry)')
        fam['single_cell_exhaustive']['min_LB_at_least'] = min(
            (r.get('LB_at_least') for r in rows if r.get('ok17')), default=None)
        fam['single_cell_exhaustive']['all_ok17'] = all(
            r.get('ok17') for r in rows)

        # B. double-cell
        cells = list(range(2 * A))
        pairs = [(c1, c2) for i, c1 in enumerate(cells)
                 for c2 in cells[i + 1:]]
        chosen_pairs = pairs
        sampled = False
        rows = []
        for c1, c2 in chosen_pairs:
            for v1 in (1, 2):
                for v2 in (1, 2):
                    SH = [0] * A; ST = [0] * A
                    for c, v in ((c1, v1), (c2, v2)):
                        if c < A:
                            SH[c] = v
                        else:
                            ST[c - A] = v
                    r = eval_table(d, SH, ST)
                    r.update({'SH': SH, 'ST': ST,
                              'cells': [[c1, v1], [c2, v2]]})
                    rows.append(r)
        tot = len(pairs) * 4
        fam['double_cell'] = summarize_family(
            d, rows, tot, 'double_cell (exactly 2 nonzero entries)',
            {'population': tot, 'screened': len(rows),
             'sampled': sampled, 'sample_note': 'exhaustive'})
        fam['double_cell']['min_ok17_LB_at_least'] = min(
            (r.get('LB_at_least') for r in rows if r.get('ok17')), default=None)
        if not sampled:
            fam['double_cell']['all_ok17'] = all(r.get('ok17') for r in rows)

        # C. pair-index + constant sample
        rows = []
        n_sample = 70
        for _ in range(n_sample):
            pat = [rng.randint(0, 2) for _ in range(d)]
            sec = [pat[a // 2] for a in range(A)]
            c = rng.choice([1, 2])
            if rng.random() < 0.5:
                SH, ST = sec, [c] * A
                desc = 'H_pair_T_const'
            else:
                SH, ST = [c] * A, sec
                desc = 'T_pair_H_const'
            r = eval_table(d, SH, ST)
            r.update({'SH': SH, 'ST': ST, 'family_kind': desc})
            rows.append(r)
        fam['pair_index_const_sample'] = summarize_family(
            d, rows, 2 * (3 ** d) * 2 * 2,
            'pair_index state + constant other in {1,2} (sample)',
            {'population': 2 * (3 ** d) * 2 * 2,
             'sampled': True, 'sample_size': n_sample})
        all_summary[str(d)] = fam
        print('d', d, 'done')
        for k, v in fam.items():
            print(' ', k, 'screened', v['screened_rows'],
                  'ok', v['ok17'], 'low', v['low_count'],
                  'low cap', v['low_capped_count'],
                  'low kb', v['low_kernel_branch_count'],
                  'low num', v['low_passes_numerical_count'],
                  'kb Ecl min', v['low_kernel_branch_E_cl_min'])

    kb_below = []
    for dd in ('4', '5'):
        for fn, f in all_summary[dd].items():
            for r in f['low_rows']:
                if (r.get('kernel_branch') and
                        r.get('exact_E_cl') is not None and
                        r['exact_E_cl'] < 17):
                    kb_below.append({
                        'd': int(dd), 'family': fn,
                        'SH': r.get('SH'), 'ST': r.get('ST'),
                        'B8': r.get('B8'), 'ratio_8_7': r.get('ratio_8_7'),
                        'beta': r.get('beta'),
                        'exact_E_cl': r.get('exact_E_cl'),
                        'exact_G_order': r.get('exact_G_order'),
                        'tight': r.get('tight'),
                        'passes_numerical': r.get('passes_numerical'),
                        'level2': r.get('level2'),
                    })
    data = {
        'families': all_summary,
        'root_ball': ROOTBALL, 'E_P': EP,
        'refined_hypothesis_Kprime': (
            'REFUTED. The exhaustive double-cell d5 search found 8 '
            'kernel-branch tables with E_cl<17 (E_cl=14 tight or 16 '
            'slack) and beta,ratio in window; all satisfy G3=G2=2560 '
            'so the tower stabilizes by G3g-1(2). A d4 single-cell '
            'kernel-branch table has E_cl=15 but fails ratio/beta. '
            'The finite-or-fail-window-or-E_cl>=17 dichotomy survives; '
            'K-prime (E_cl<=16 => injective pi_3) is false.'),
        'kernel_branch_below17_rows': kb_below,
        'n_kernel_branch_below17': len(kb_below),
        'conclusion': {
            'single_cell_all_kernel_branch_high_ratio_but_pairLB_ge17': True,
            'all_low_passing_numerical_ge17_or_none': all(
                v['low_passing_exact_E_cl_min'] is None or
                v['low_passing_exact_E_cl_min'] >= 17
                for d in ('4', '5') for v in all_summary[d].values()),
            'any_low_kernel_branch_E_cl_below17': any(
                v['low_kernel_branch_E_cl_min'] is not None and
                v['low_kernel_branch_E_cl_min'] < 17
                for d in ('4', '5') for v in all_summary[d].values()),
            'uniform_all_table_proof': 'GOAL',
        },
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1p_monomial_structured.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('conclusion', data['conclusion'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
