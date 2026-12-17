#!/usr/bin/env python3
"""G1f: algebraic cycle-type-Pclass LB checks on larger structured supports
m = 19,23,29,31, using the exact depth-3 algebraic evaluator and the
canonical shortest B8 word list (all words length <=8).

Patterns include all cosingleton shifts, near-full complements of small
intervals/pairs, intervals, periodic patterns, and seeded random supports.
Output: output/g1f_structured_large_check.json
"""
import json, os, random, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1f_algebraic_cycle as ac


def mask_to_T(m, mask):
    return [i for i in range(m) if (mask >> i) & 1]


def pattern_masks(m):
    out = []
    # all cosingleton shifts (near-full, complement size 1)
    for t in range(m):
        out.append((f'cosingleton_missing_{t}', ((1 << m) - 1) ^ (1 << t)))
    # near-full complement intervals of lengths 2,3,4 starting at 0 and 1
    for k in (2, 3, 4):
        for start in (0, 1):
            missing = {(start + j) % m for j in range(k)}
            mask = ((1 << m) - 1)
            for t in missing:
                mask ^= (1 << t)
            out.append((f'nearfull_miss_interval_{k}_start{start}', mask))
    # near-full complement of pairs at distances 1,2,3 (start 0)
    for d in (1, 2, 3):
        missing = {0, d}
        mask = ((1 << m) - 1)
        for t in missing:
            mask ^= (1 << t)
        out.append((f'nearfull_miss_pair_0_{d}', mask))
    # intervals T = {0,...,k-1}
    for k in sorted(set([1, 2, 3, 5, m // 4, m // 2, 3 * m // 4, m - 3, m - 2, m - 1])):
        if 0 < k < m:
            out.append((f'interval_len_{k}', (1 << k) - 1))
    # periodic patterns mod 2,3 (intersect proper nonempty)
    for d in (2, 3):
        for r in range(d):
            mask = sum(1 << i for i in range(m) if i % d == r)
            if 0 < mask.bit_count() < m:
                out.append((f'periodic_mod{d}_res{r}', mask))
    # alternating parity complement etc
    mask_even = sum(1 << i for i in range(m) if i % 2 == 0)
    out.append(('parity_even', mask_even))
    # seeded random supports of several sizes
    rng = random.Random(12345 + m)
    for i in range(12):
        s = rng.randint(1, m - 1)
        bits = rng.sample(range(m), s)
        mask = sum(1 << b for b in bits)
        out.append((f'random_{i}_size{s}', mask))
    # dedup by mask, keep first label
    seen = set(); res = []
    for label, mask in out:
        if mask and mask != (1 << m) - 1 and mask not in seen:
            seen.add(mask); res.append((label, mask))
    return res


def main():
    words = [''] + [l.strip() for l in open(os.path.join(ROOT, 'output', 'g1f_canonical_B8_words.txt')) if l.strip()]
    results = []
    for m in (19, 23, 29, 31):
        syms = [(w, ac.sym_word(m, w)) for w in words]
        masks = pattern_masks(m)
        rows = []
        minlb = 999; minlabel = None
        t0 = time.time()
        for label, mask in masks:
            pairs = set()
            for w, sym in syms:
                pairs.add(ac.pair_of_word(m, mask, sym))
            lb = len(pairs)
            rows.append({'label': label, 'm': m, 'T_size': mask.bit_count(),
                         'mask': mask, 'lb': lb})
            if lb < minlb:
                minlb = lb; minlabel = label
        elapsed = time.time() - t0
        results.extend(rows)
        print(f'm={m}: patterns={len(rows)} min_lb={minlb} at {minlabel} elapsed={elapsed:.2f}s', flush=True)
    out = {
        'description': 'Algebraic pair-LB checks on structured supports for larger primes',
        'canonical_words_used': len(words),
        'results': results,
        'summary': {}
    }
    for m in (19, 23, 29, 31):
        sub = [r for r in results if r['m'] == m]
        out['summary'][str(m)] = {
            'n_patterns': len(sub),
            'min_lb': min(r['lb'] for r in sub),
            'max_lb': max(r['lb'] for r in sub),
            'below_17': sum(1 for r in sub if r['lb'] < 17),
        }
    path = os.path.join(ROOT, 'output', 'g1f_structured_large_check.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path)


if __name__ == '__main__':
    main()
