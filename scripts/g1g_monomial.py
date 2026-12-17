#!/usr/bin/env python3
"""G1g: monomial/hyperoctahedral sparse family.

Template (as in G1e/G1f): alphabet A=2d letters (pair i in Z/d, bit b in
{0,1}); states {I,H,T} with root outputs
  H: pair rotation r(i,b)=(i+1 mod d,b), sections H on both letters of
     pairs in a nonempty proper support S subset Z/d, identity elsewhere;
  T: single-pair flip f(i,b)=(i,b xor 1) if i=0 else (i,b), root-only.
Root group P = C_2^d semidirect C_d (order 2^d d).

Checks/proves:
  * Root P-conjugacy class count of words in B_8 is support- and
    section-independent. For d>=17 the 17 powers H^j, -8<=j<=8, are in B_8
    and have distinct rotation exponent r^j in C_d, hence 17 distinct
    P-classes. For 12<=d<=16, all d pure-rotation classes plus 5 explicit
    nonidentity h=0 root classes from words T, THTh, HHThhT, ThTHHTh,
    hhhTHHHT give >=d+5>=17 classes. For d=6..11 exact symbolic enumeration
    of the root ball gives >=18 classes (finite certificate; explicit
    17-word witness sets recorded).
  * d=4,5: exhaustive over all nonempty proper pair supports, the
    (P-class, depth-3 cycle-type) lower bound is 19 (computed exactly via
    the level-3 permutation ball). d=3 has LB 12 but B_8=112 (beta<0.6).
  * Stage-1 window quantities for the standard template: d=3 B8=112
    beta<0.6; d=4 ratio~1.229<1.5; d=5 ratio~1.411<1.5; d>=6 LB>=17.
Output: output/g1g_monomial.json
"""
import json, math, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))


def compose_root(d, a, b):
    ha, fa = a
    hb, fb = b
    return ((ha + hb) % d, tuple(fb[i] ^ fa[(i + hb) % d] for i in range(d)))


def root_generators(d):
    H = (1 % d, tuple([0] * d))
    hi = ((-1) % d, tuple([0] * d))
    e0 = [0] * d
    e0[0] = 1
    T = (0, tuple(e0))
    return H, hi, T


def root_of_word(d, word):
    H, hi, T = root_generators(d)
    mp = {'H': H, 'h': hi, 'T': T}
    r = (0, tuple([0] * d))
    for ch in word:
        r = compose_root(d, mp[ch], r)
    return r


def pclass_key(d, el):
    h, f = el
    g = math.gcd(d, h)
    par = [0] * g
    for i in range(d):
        par[i % g] ^= f[i]
    rots = [tuple(par[(i + a) % g] for i in range(g)) for a in range(g)]
    return (h, min(rots))


def root_ball_with_words(d, maxlen=8):
    H, hi, T = root_generators(d)
    ident = (0, tuple([0] * d))
    seen = {ident}
    frontier = {ident}
    word = {ident: ''}
    for _ in range(maxlen):
        nf = {}
        for p in frontier:
            for name, g in (('H', H), ('h', hi), ('T', T)):
                q = compose_root(d, g, p)
                if q not in seen:
                    seen.add(q)
                    nf[q] = word[p] + name
        word.update(nf)
        frontier = set(nf)
    return seen, word


def uniform_h0_check(d_range=range(6, 61)):
    words = ['T', 'THTh', 'HHThhT', 'ThTHHTh', 'hhhTHHHT']
    out = []
    ok = True
    for d in d_range:
        keys = {pclass_key(d, root_of_word(d, w)) for w in words}
        if len(keys) != 5:
            ok = False
        # all must have h=0
        if any(k[0] != 0 for k in keys):
            ok = False
        out.append({'d': d, 'distinct_nonidentity_h0_classes': len(keys)})
    return {'words': words, 'all_5_distinct_for_d_6_to_60': ok,
            'records_head': out[:5], 'records_tail': out[-5:]}


def monomial_root_table(d_max=40):
    table = []
    witness_sets = {}
    for d in range(3, d_max + 1):
        ball, word = root_ball_with_words(d)
        classes = {}
        for e in ball:
            k = pclass_key(d, e)
            if k not in classes or len(word[e]) < len(classes[k]):
                classes[k] = word[e] or '1'
        # greedy witness set sorted by word length
        items = sorted(classes.items(), key=lambda kv: (len(kv[1]), kv[1], kv[0]))
        witness = [w for _, w in items[:17]]
        rec = {
            'd': d,
            'root_ball_size': len(ball),
            'P_classes': len(classes),
            'at_least_17_root_classes': len(classes) >= 17,
        }
        table.append(rec)
        if 6 <= d <= 11:
            witness_sets[str(d)] = {
                'n_distinct_classes': len(classes),
                'witness_17_words': witness,
                'witness_17_distinct': len({pclass_key(d, root_of_word(d, w)) for w in witness}) == 17,
            }
    return table, witness_sets


def exhaustive_pair_supports_d4_d5():
    import g1_e_sparse_families_check as sf  # note actual module name below
    # dynamic import with real filename
    import importlib
    sf = importlib.import_module('g1e_sparse_families_check')
    summary = {}
    all_records = []
    for d in (4, 5):
        rows = []
        for mask in range(1, (1 << d) - 1):
            pset = {i for i in range(d) if mask >> i & 1}
            # alphabet letter support = both letters of pairs in pset
            Tletters = {2 * i + b for i in pset for b in (0, 1)}
            outs = [list(range(2 * d)),
                    [2 * ((a // 2 + 1) % d) + (a % 2) for a in range(2 * d)],
                    [a ^ 1 if a // 2 == 0 else a for a in range(2 * d)]]
            trans = [[0] * (2 * d),
                     [1 if a in Tletters else 0 for a in range(2 * d)],
                     [0] * (2 * d)]
            rec = sf.run(2 * d, trans, outs, f'd{d}_mask{mask}', cap=4000)
            row = {
                'support': sorted(pset), 'B8': rec.get('B8'),
                'ratio_8_7': rec.get('ratio'), 'beta': rec.get('beta'),
                'P_classes': rec.get('P_classes'), 'LB': rec.get('LB'),
                'capped': rec.get('capped'),
            }
            rows.append(row)
        summary[str(d)] = {
            'n_supports': len(rows),
            'LB_min': min(r['LB'] for r in rows),
            'LB_max': max(r['LB'] for r in rows),
            'all_LB_ge_17': all(r['LB'] >= 17 for r in rows),
            'ratio_max': max(r['ratio_8_7'] for r in rows),
            'B8_values': sorted({r['B8'] for r in rows}),
        }
        all_records.extend(rows)
    return summary, all_records


def window_standard_supports():
    import importlib
    sf = importlib.import_module('g1e_sparse_families_check')
    rows = []
    for d in (3, 4, 5, 6, 7, 8):
        A = 2 * d
        idp = list(range(A))
        rot = [2 * ((a // 2 + 1) % d) + (a % 2) for a in range(A)]
        flip = [a ^ 1 if a // 2 == 0 else a for a in range(A)]
        pset = {0}
        Tletters = {2 * i + b for i in pset for b in (0, 1)}
        trans = [[0] * A, [1 if a in Tletters else 0 for a in range(A)], [0] * A]
        rec = sf.run(A, trans, [idp, rot, flip], f'standard_d{d}', cap=4000)
        rows.append({
            'd': d, 'B8': rec.get('B8'), 'beta': rec.get('beta'),
            'ratio_8_7': rec.get('ratio'), 'P_classes': rec.get('P_classes'),
            'LB': rec.get('LB'), 'capped': rec.get('capped'),
            'sizes': rec.get('ball_sizes'),
        })
    return rows


def main():
    t0 = time.time()
    h0 = uniform_h0_check()
    table, witness_sets = monomial_root_table(d_max=40)
    d4d5_summary, d4d5_records = exhaustive_pair_supports_d4_d5()
    win = window_standard_supports()
    data = {
        'uniform_h0_classes': h0,
        'root_class_table_d3_to_40': table,
        'explicit_witness_sets_d6_to_11': witness_sets,
        'exhaustive_pair_supports_d4_d5_summary': d4d5_summary,
        'exhaustive_pair_supports_d4_d5_records': d4d5_records,
        'standard_support_window': win,
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1g_monomial.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('uniform h0 ok:', h0['all_5_distinct_for_d_6_to_60'])
    print('min P_classes d>=6:', min(r['P_classes'] for r in table if r['d'] >= 6))
    print('d4/5 summary:', d4d5_summary)
    print('window:', [(r['d'], r['B8'], round(r['ratio_8_7'], 3), r['LB']) for r in win])


if __name__ == '__main__':
    main()
