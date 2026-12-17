#!/usr/bin/env python3
"""G1f: summarize exhaustive algebraic census TSVs (m=11,13,17), list all
LB<17 supports, and verify that every such support has a GAP abelianization
certificate in output/g1f_low_cases_maq.json.

Output: output/g1f_census_summary.json
"""
import json, os, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_tsv(path):
    hist = Counter(); rows = []
    with open(path) as f:
        header = f.readline()
        for line in f:
            mask, lb = map(int, line.split())
            rows.append((mask, lb)); hist[lb] += 1
    return rows, hist


def main():
    low_maq = json.load(open(os.path.join(ROOT, 'output', 'g1f_low_cases_maq.json')))
    low_by_key = {(r['m'], r['mask']): r for r in low_maq}
    summary = {
        'description': 'Exhaustive algebraic depth-3 pair-LB census over all nonempty proper supports',
        'method': 'scripts/g1f_census_core.c with canonical 730 nonempty B8 words + identity pair; exact algebraic cycle-type/Pclass formula',
        'canonical_words_file': 'output/g1f_canonical_B8_words.txt',
        'm': {}
    }
    for m in (11, 13, 17):
        rows, hist = load_tsv(os.path.join(ROOT, 'output', f'g1f_census_m{m}.tsv'))
        lows = [(mask, lb) for mask, lb in rows if lb < 17]
        rec = {
            'n_supports': len(rows),
            'min_lb': min(lb for _, lb in rows),
            'max_lb': max(lb for _, lb in rows),
            'below_17_count': len(lows),
            'lb_histogram': {str(k): hist[k] for k in sorted(hist)},
        }
        if lows:
            cases = []
            bad_cert = 0
            ordR_hist = Counter(); invs_hist = Counter()
            for mask, lb in lows:
                T = [i for i in range(m) if (mask >> i) & 1]
                cases.append({'mask': mask, 'lb': lb, 'T_size': len(T), 'T': T})
                r = low_by_key.get((m, mask))
                if not r or not r.get('certifies_17_by_ordR'):
                    bad_cert += 1
                else:
                    ordR_hist[str(r.get('ord_R'))] += 1
                    invs_hist[str(r.get('invs'))] += 1
            rec['below_17_cases'] = cases
            rec['below_17_cleared_by_gap_maq'] = len(lows) - bad_cert
            rec['below_17_uncleared'] = bad_cert
            rec['clearing_ord_R_hist'] = dict(ordR_hist)
            rec['clearing_invs_hist'] = dict(invs_hist)
        else:
            rec['below_17_cases'] = []
            rec['below_17_cleared_by_gap_maq'] = 0
            rec['below_17_uncleared'] = 0
        summary['m'][str(m)] = rec
    summary['low_cases_gap_file'] = 'output/g1f_low_cases_maq.json'
    summary['structured_large_check_file'] = 'output/g1f_structured_large_check.json'
    path = os.path.join(ROOT, 'output', 'g1f_census_summary.json')
    with open(path, 'w') as f:
        json.dump(summary, f, indent=1)
    print('wrote', path)
    for m in (11, 13, 17):
        r = summary['m'][str(m)]
        print(f"m={m}: n={r['n_supports']} min={r['min_lb']} max={r['max_lb']} "
              f"below17={r['below_17_count']} cleared={r['below_17_cleared_by_gap_maq']} "
              f"uncleared={r['below_17_uncleared']}")


if __name__ == '__main__':
    main()
