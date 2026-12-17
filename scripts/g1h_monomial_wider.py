#!/usr/bin/env python3
"""G1h: wider monomial d=4,5 variant screens (COMPUTATIONAL).

Screens:
  A. Standard root pair (pair rotation r, pair-0 flip f):
     - d=4: exhaustive over all 256 letter-level H-self supports
       (sections state H on letters with bit 1, T root-only).
     - d=5: structured + random letter-level H-self supports.
     - structured T-section target grid (sections of H/T target states
       0=I,1=H,2=T on structured letter masks) for d=4,5.
     - random arbitrary section tables (entries in {0,1,2}) for d=4,5.
  B. Alternative generating pairs of P=C_2^d semidirect C_d:
     - sample 20 generating pairs per d; test root-only, H-self-pair0,
       T-self-pair0, and random section tables.
A variant is certified closed when the partial BFS ball already yields
>=17 distinct (root P-class, depth-3 cycle-type) pairs (early stop).
Variants with LB<17 are fully enumerated and their B_k sizes, ratio
B8/B7 and beta=log(B8)/8 recorded.

Current findings:
  * All nondegenerate structured/random/alternative variants reach LB>=17
    early (exact small-ball LB values for low cases are 13,14,16).
  * All low-LB variants found are degenerate root-only-like or small-ball
    cases with B8/B7 < 1.5 (and often beta<0.6), hence outside the F8
    last-ratio (or beta) stage window.
  * The exhaustive 256-mask d=4 H-letter family has exactly 4 low masks
    (empty, full, even-letter, odd-letter), all B8=64, beta<0.6.
A complete structural proof for all 3^{4d} arbitrary tables is still GOAL.

Output: output/g1h_monomial.json
"""
import itertools, json, math, os, random, sys, time
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
import automata_c
from g1e_sparse_families_check import comp, invp, cycle_type, root_pclass_setup


def make_roots(d):
    A = 2 * d
    rot = [2 * ((a // 2 + 1) % d) + (a % 2) for a in range(A)]
    flip = [a ^ 1 if a // 2 == 0 else a for a in range(A)]
    return rot, flip


def early_run(A, trans, outs, threshold=17, max_elems=8000):
    ordP, cls = root_pclass_setup(outs, A)
    pl = automata_c.level_perms(A, 3, trans, outs, len(trans))
    perms = [tuple(int(x) for x in p) for p in pl]
    ident = tuple(range(A ** 3))
    gens = []
    for p in perms:
        if p != ident:
            gens.append(p); gens.append(invp(p))
    gens = list(dict.fromkeys(gens))
    m2 = A * A
    pairs = set()

    def root_class_of(p):
        rp = tuple(p[a * m2] // m2 for a in range(A))
        return cls.get(rp)

    def add_pairs(p):
        pairs.add((root_class_of(p), cycle_type(p)))

    add_pairs(ident)
    seen = {ident}; fr = [ident]; sizes = {0: 1}
    for r in range(1, 9):
        nxt = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in seen:
                    seen.add(y); nxt.append(y); add_pairs(y)
                    if len(pairs) >= threshold:
                        return {
                            'ok17': True, 'LB_at_least': len(pairs),
                            'ball_partial': len(seen), 'depth': r,
                            'P_classes': ordP, 'capped': False,
                        }
                    if len(seen) >= max_elems:
                        return {
                            'ok17': False, 'LB_at_least': len(pairs),
                            'ball_partial': len(seen), 'depth': r,
                            'P_classes': ordP, 'capped': True,
                        }
        fr = nxt; sizes[r] = len(seen)
        if not fr:
            break
    return {
        'ok17': len(pairs) >= threshold, 'LB_at_least': len(pairs),
        'B8': len(seen), 'ball_partial': len(seen),
        'depth': len(sizes) - 1, 'sizes': sizes,
        'P_classes': ordP, 'capped': False,
    }


def full_ball(A, trans, outs, max_elems=8000):
    """Full BFS to depth 8 returning sizes, pair LB and stage quantities."""
    ordP, cls = root_pclass_setup(outs, A)
    pl = automata_c.level_perms(A, 3, trans, outs, len(trans))
    perms = [tuple(int(x) for x in p) for p in pl]
    ident = tuple(range(A ** 3))
    gens = []
    for p in perms:
        if p != ident:
            gens.append(p); gens.append(invp(p))
    gens = list(dict.fromkeys(gens))
    m2 = A * A
    pairs = set(); rootclasses = set()

    def add_pairs(p):
        rp = tuple(p[a * m2] // m2 for a in range(A))
        pc = cls.get(rp)
        rootclasses.add(pc)
        pairs.add((pc, cycle_type(p)))

    seen = {ident}; fr = [ident]; sizes = {0: 1}; add_pairs(ident)
    capped = False
    for r in range(1, 9):
        nxt = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in seen:
                    seen.add(y); nxt.append(y); add_pairs(y)
                    if len(seen) >= max_elems:
                        capped = True; break
            if capped:
                break
        if capped:
            break
        fr = nxt; sizes[r] = len(seen)
        if not fr:
            break
    b8 = len(seen); b7 = sizes.get(7, b8)
    return {
        'capped': capped, 'B8': b8, 'sizes': sizes,
        'ratio_8_7': b8 / b7 if b7 else 0.0,
        'beta': math.log(b8) / 8.0 if b8 else 0.0,
        'LB': len(pairs), 'P_classes': len(rootclasses),
    }


def mask_sec(A, target, mask):
    return [target if (mask >> a) & 1 else 0 for a in range(A)]


def build_masks(d, rng=None):
    A = 2 * d
    m = {
        'empty': 0, 'full': (1 << A) - 1,
        'even': sum(1 << a for a in range(0, A, 2)),
        'odd': sum(1 << a for a in range(1, A, 2)),
        'pair0': 3, 'single0': 1, 'allbut0': ((1 << A) - 1) ^ 1,
        'half': (1 << (A // 2)) - 1,
    }
    if rng is not None:
        m['rand0'] = rng.randrange(1 << A)
    return m


def low_record(d, name, SH, ST, extra=None):
    A = 2 * d; idp = list(range(A)); rot, flip = make_roots(d)
    trans = [[0] * A, SH, ST]
    rec = full_ball(A, trans, [idp, rot, flip])
    out = {
        'name': name, 'secH': SH, 'secT': ST,
        'LB': rec['LB'], 'B8': rec['B8'], 'P_classes': rec['P_classes'],
        'sizes': rec['sizes'], 'ratio_8_7': rec['ratio_8_7'],
        'beta': rec['beta'], 'capped': rec['capped'],
        'passes_numerical_stage': (rec['beta'] > 0.6 and rec['ratio_8_7'] > 1.5),
    }
    if extra:
        out.update(extra)
    return out


def screen_H_letter_exhaustive_d4(rng):
    d = 4; A = 8; idp = list(range(A)); rot, flip = make_roots(d)
    low = []; ok = 0; total = 1 << A
    for mask in range(total):
        SH = mask_sec(A, 1, mask); ST = [0] * A
        rec = early_run(A, [[0] * A, SH, ST], [idp, rot, flip])
        if rec['ok17']:
            ok += 1
        else:
            low.append(low_record(d, f'mask{mask}', SH, ST,
                                  {'mask': mask, 'weight': bin(mask).count('1')}))
    return {'d': d, 'total_masks': total, 'ok17': ok,
            'low_count': len(low), 'low': low}


def screen_H_letter_d5(rng):
    d = 5; A = 10; idp = list(range(A)); rot, flip = make_roots(d)
    base = build_masks(d, rng)
    masks = list(base.items())
    for i in range(60):
        masks.append((f'rand{i+1}', rng.randrange(1 << A)))
    low = []; ok = 0
    for name, mask in masks:
        SH = mask_sec(A, 1, mask); ST = [0] * A
        rec = early_run(A, [[0] * A, SH, ST], [idp, rot, flip])
        if rec['ok17']:
            ok += 1
        else:
            low.append(low_record(d, name, SH, ST, {'mask': mask}))
    return {'d': d, 'total_tested': len(masks), 'ok17': ok,
            'low_count': len(low), 'low': low}


def screen_section_table_grid(d, rng):
    A = 2 * d; idp = list(range(A)); rot, flip = make_roots(d)
    base = build_masks(d, rng)
    base['rand0'] = rng.randrange(1 << A)
    grid_masks = ['empty', 'full', 'even', 'odd', 'pair0', 'rand0']
    low = []; ok = 0; capped = 0; total = 0
    for sH in (0, 1, 2):
        for sT in (0, 1, 2):
            mH_list = ['empty'] if sH == 0 else grid_masks
            mT_list = ['empty'] if sT == 0 else grid_masks
            for mH in mH_list:
                for mT in mT_list:
                    SH = mask_sec(A, sH, base[mH])
                    ST = mask_sec(A, sT, base[mT])
                    total += 1
                    rec = early_run(A, [[0] * A, SH, ST], [idp, rot, flip])
                    if rec['ok17']:
                        ok += 1
                    elif rec['capped']:
                        capped += 1
                    else:
                        low.append(low_record(d, f'H{sH}_{mH}__T{sT}_{mT}',
                                              SH, ST, {'sH': sH, 'mH': mH,
                                                       'sT': sT, 'mT': mT}))
    return {'d': d, 'total': total, 'ok17': ok, 'capped': capped,
            'low_count': len(low), 'low': low}


def screen_random_tables(d, rng, n=120):
    A = 2 * d; idp = list(range(A)); rot, flip = make_roots(d)
    low = []; capped = 0; ok = 0
    for i in range(n):
        SH = [rng.randint(0, 2) for _ in range(A)]
        ST = [rng.randint(0, 2) for _ in range(A)]
        rec = early_run(A, [[0] * A, SH, ST], [idp, rot, flip])
        if rec['ok17']:
            ok += 1
        elif rec['capped']:
            capped += 1
        else:
            low.append(low_record(d, f'rand{i}', SH, ST))
    return {'d': d, 'n': n, 'ok17': ok, 'capped': capped,
            'low_count': len(low), 'low': low}


def group_data(d):
    els = [(h, tuple((f >> i) & 1 for i in range(d)))
           for h in range(d) for f in range(1 << d)]
    def mul(a, b):
        ha, fa = a; hb, fb = b
        return ((ha + hb) % d,
                tuple(fb[i] ^ fa[(i + hb) % d] for i in range(d)))
    ident = (0, (0,) * d)
    inv = {}
    for a in els:
        for g in els:
            if mul(g, a) == ident and mul(a, g) == ident:
                inv[a] = g; break
    def perm(a):
        h, f = a
        return [2 * ((i + h) % d) + (bit ^ f[i])
                for i in range(d) for bit in (0, 1)]
    return els, mul, inv, ident, perm


def generates_full(d, g1, g2, mul, inv, ident):
    seen = {ident}; fr = [ident]
    gens = [g1, inv[g1], g2, inv[g2]]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = mul(g, x)
                if y not in seen:
                    seen.add(y); nf.append(y)
        fr = nf
    return len(seen) == d * (1 << d)


def screen_alt_pairs(d, rng, n_pairs=20):
    els, mul, inv, ident, perm = group_data(d)
    A = 2 * d; idp = list(range(A))
    pairs = []
    while len(pairs) < n_pairs:
        g1, g2 = rng.sample(els, 2)
        if g1 == ident or g2 == ident:
            continue
        if generates_full(d, g1, g2, mul, inv, ident):
            pairs.append((g1, g2))
    Hself = [1 if a // 2 == 0 else 0 for a in range(A)]
    Tself = [2 if a // 2 == 0 else 0 for a in range(A)]
    rootonly = ([0] * A, [0] * A)
    hself_sec = (Hself, [0] * A)
    tself_sec = ([0] * A, Tself)
    stats = Counter(); low = []
    for idx, (g1, g2) in enumerate(pairs):
        r1, r2 = perm(g1), perm(g2)
        variants = [
            ('rootonly', rootonly),
            ('Hself_pair0', hself_sec),
            ('Tself_pair0', tself_sec),
            ('random', ([rng.randint(0, 2) for _ in range(A)],
                        [rng.randint(0, 2) for _ in range(A)])),
        ]
        for name, (SH, ST) in variants:
            rec = early_run(A, [[0] * A, SH, ST], [idp, r1, r2])
            if rec['ok17']:
                stats[(name, 'ok17')] += 1
            elif rec['capped']:
                stats[(name, 'capped')] += 1
            else:
                stats[(name, 'low')] += 1
                full = full_ball(A, [[0] * A, SH, ST], [idp, r1, r2])
                low.append({
                    'pair_idx': idx, 'name': name,
                    'g1': [g1[0], list(g1[1])], 'g2': [g2[0], list(g2[1])],
                    'LB': full['LB'], 'B8': full['B8'],
                    'P_classes': full['P_classes'],
                    'ratio_8_7': full['ratio_8_7'],
                    'beta': full['beta'],
                    'passes_numerical_stage': (full['beta'] > 0.6 and full['ratio_8_7'] > 1.5),
                })
    return {
        'd': d, 'n_pairs': n_pairs,
        'stats': {f'{k[0]}:{k[1]}': v for k, v in sorted(stats.items())},
        'low_count': len(low), 'low': low,
    }


def main():
    t0 = time.time()
    rng = random.Random(2026)
    out = {}
    out['H_letter_exhaustive_d4'] = screen_H_letter_exhaustive_d4(rng)
    out['H_letter_d5_structured_random'] = screen_H_letter_d5(rng)
    for d in (4, 5):
        out[f'structured_section_grid_d{d}'] = screen_section_table_grid(d, rng)
        out[f'random_arbitrary_tables_d{d}'] = screen_random_tables(d, rng, 120)
        out[f'alt_root_pairs_d{d}'] = screen_alt_pairs(d, rng, 20)
    # aggregate low cases
    lows = []
    for key in ('H_letter_exhaustive_d4', 'H_letter_d5_structured_random'):
        lows.extend(out[key]['low'])
    for d in (4, 5):
        lows.extend(out[f'structured_section_grid_d{d}']['low'])
        lows.extend(out[f'random_arbitrary_tables_d{d}']['low'])
        lows.extend(out[f'alt_root_pairs_d{d}']['low'])
    out['low_summary'] = {
        'count': len(lows),
        'LB_values': sorted({x['LB'] for x in lows}),
        'B8_values': sorted({x['B8'] for x in lows}),
        'ratio_max': max((x['ratio_8_7'] for x in lows), default=None),
        'beta_max': max((x['beta'] for x in lows), default=None),
        'any_low_passes_numerical_stage': any(
            x.get('passes_numerical_stage', False) for x in lows),
        'all_low_fail_ratio_lt_1_5': all(x['ratio_8_7'] < 1.5 for x in lows),
    }
    out['seconds'] = time.time() - t0
    path = os.path.join(ROOT, 'output', 'g1h_monomial.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print('wrote', path)
    print('d4 H-letter exhaustive:', {k: out['H_letter_exhaustive_d4'][k]
          for k in ('total_masks', 'ok17', 'low_count')},
          'low masks:', [(x['mask'], x['LB'], x['B8']) for x in out['H_letter_exhaustive_d4']['low']])
    print('d5 H-letter:', {k: out['H_letter_d5_structured_random'][k]
          for k in ('total_tested', 'ok17', 'low_count')},
          'low names:', [(x['name'], x['LB'], x['B8']) for x in out['H_letter_d5_structured_random']['low']])
    for d in (4, 5):
        g = out[f'structured_section_grid_d{d}']
        r = out[f'random_arbitrary_tables_d{d}']
        a = out[f'alt_root_pairs_d{d}']
        print(f'd{d}: grid total {g["total"]} ok17 {g["ok17"]} low {g["low_count"]} capped {g["capped"]}',
              f'| random {r["n"]} ok17 {r["ok17"]} low {r["low_count"]} capped {r["capped"]}',
              f'| alt low {a["low_count"]} stats {a["stats"]}')
    print('low summary:', out['low_summary'])
    print('seconds', round(out['seconds'], 2))


if __name__ == '__main__':
    main()
