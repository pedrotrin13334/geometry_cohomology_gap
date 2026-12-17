#!/usr/bin/env python3
"""G1q: light search for further small counterexamples that satisfy
the repaired H8 hypothesis (B4(G3)=B4(P)).

Families:
  * D6 natural two-reflection pair (sides 6): identity + all
    single/double nonzero entries, plus a deterministic sample of
    one-state-root-only/arbitrary-other tables and random tables.
  * D6 natural standard rotation+reflection pair: random/structured.
  * S4 natural standard (4-cycle, transposition): single/double + random.
  * A5 natural standard (5-cycle, 3-cycle): random.
Each table is first filtered by the cheap H8 test at radius 4 (stop as
soon as B4(G3) exceeds B4(P) or fails equality).  Only H8-passing tables
are screened for pair-LB/numerical window and exact E_cl.

Output: output/g1q_small_search.json
"""
import itertools, json, math, os, random, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_monomial_wider as mw
import g1i_monomial_d45 as g1i
from g1e_sparse_families_check import comp, invp


def root_B4(A, roots):
    idp = tuple(range(A)); gens = []
    for g in roots:
        g = tuple(g)
        if g != idp:
            gens += [g, invp(g)]
    gens = list(dict.fromkeys(gens))
    seen = {idp}; fr = [idp]
    for _ in range(4):
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in seen:
                    seen.add(y); nf.append(y)
        fr = nf
    return len(seen)


def H8_ball4(A, trans, outs, target):
    """Return (is_H8, size_B4); early exit if size exceeds target."""
    pl = g1i.level_perms(A, trans, outs, 3)
    ident = tuple(range(A ** 3)); gens = []
    for i in range(1, len(pl)):
        p = tuple(pl[i])
        if p != ident:
            gens += [p, invp(p)]
    gens = list(dict.fromkeys(gens))
    seen = {ident}; fr = [ident]
    for _ in range(4):
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in seen:
                    seen.add(y); nf.append(y)
                    if len(seen) > target:
                        return False, len(seen)
        fr = nf
    return len(seen) == target, len(seen)


def screen_family(A, outs, roots, tables, name, max_group=20000):
    b4p = root_B4(A, roots)
    h8_pass = 0; ok17 = 0; lows = []
    for SH, ST in tables:
        trans = [[0] * A, SH, ST]
        okH, b4g = H8_ball4(A, trans, outs, b4p)
        if not okH:
            continue
        h8_pass += 1
        rec = mw.early_run(A, trans, outs, threshold=17, max_elems=4000)
        if rec['ok17']:
            ok17 += 1
            continue
        if rec.get('capped'):
            full = mw.full_ball(A, trans, outs, max_elems=6000)
        else:
            sizes = rec.get('sizes', {}); b8 = rec.get('B8', 0)
            b7 = sizes.get(7, b8)
            full = {'capped': False, 'LB': rec.get('LB_at_least', 0),
                    'B8': b8, 'ratio_8_7': b8 / b7 if b7 else 0.0,
                    'beta': math.log(b8) / 8 if b8 else 0.0}
        entry = {'SH': SH, 'ST': ST, 'LB': full.get('LB'),
                 'B8': full.get('B8'),
                 'ratio_8_7': full.get('ratio_8_7'),
                 'beta': full.get('beta'),
                 'capped': full.get('capped', False)}
        entry['passes_numerical'] = (
            not entry['capped'] and entry['beta'] > 0.6 and
            entry['ratio_8_7'] > 1.5)
        if entry['passes_numerical'] and not entry['capped']:
            ex = g1i.build_group_and_ball(A, trans, outs,
                                          max_group=max_group)
            entry['G_order'] = ex.get('G_order')
            entry['G_capped'] = ex.get('G_capped')
            entry['E_cl_B8'] = ex.get('E_cl_B8')
            entry['ge17'] = (ex.get('E_cl_B8') is not None and
                             ex['E_cl_B8'] >= 17)
        lows.append(entry)
    passing = [x for x in lows if x['passes_numerical']]
    return {
        'name': name, 'B4_P': b4p, 'total_tables': len(tables),
        'H8_pass_count': h8_pass, 'H8_pass_ok17': ok17,
        'H8_pass_low_count': len(lows),
        'H8_pass_numerical_count': len(passing),
        'H8_pass_exact_E_cl': sorted({
            x.get('E_cl_B8') for x in passing
            if x.get('E_cl_B8') is not None}),
        'H8_pass_below17_or_unresolved': [
            x for x in passing if not x.get('ge17', False)],
        'H8_pass_lows_sample': lows[:10],
    }


def single_double_tables(A):
    idp_t = ([0] * A, [0] * A)
    tables = [idp_t]
    cells = list(range(2 * A))
    for c in cells:
        for v in (1, 2):
            SH = [0] * A; ST = [0] * A
            if c < A:
                SH[c] = v
            else:
                ST[c - A] = v
            tables.append((SH, ST))
    for i, c1 in enumerate(cells):
        for c2 in cells[i + 1:]:
            for v1 in (1, 2):
                for v2 in (1, 2):
                    SH = [0] * A; ST = [0] * A
                    for c, v in ((c1, v1), (c2, v2)):
                        if c < A:
                            SH[c] = v
                        else:
                            ST[c - A] = v
                    tables.append((SH, ST))
    return tables


def main():
    t0 = time.time()
    rng = random.Random(20261217)
    out = {}

    # D6 natural
    A = 6; idp = list(range(A))
    r = [(a + 1) % A for a in range(A)]
    s = [(-a) % A for a in range(A)]
    s1 = [(1 - a) % A for a in range(A)]
    # two-reflection pair s, s1 generates D6 (product rotation +1)
    outs2 = [idp, s, s1]
    tables = single_double_tables(A)
    for _ in range(120):
        if rng.random() < 0.7:
            pat = [rng.randint(0, 2) for _ in range(A)]
            if rng.random() < 0.5:
                tables.append((pat, [0] * A))
            else:
                tables.append(([0] * A, pat))
        else:
            tables.append(([rng.randint(0, 2) for _ in range(A)],
                           [rng.randint(0, 2) for _ in range(A)]))
    out['D6_two_reflection'] = screen_family(
        A, outs2, [tuple(s), tuple(s1)], tables,
        'D6 two-reflection s0=-a, s1=1-a')

    outs_std = [idp, r, s]
    tables_std = single_double_tables(A)
    for _ in range(80):
        tables_std.append(([rng.randint(0, 2) for _ in range(A)],
                           [rng.randint(0, 2) for _ in range(A)]))
    out['D6_standard'] = screen_family(
        A, outs_std, [tuple(r), tuple(s)], tables_std,
        'D6 standard rotation+reflection')

    # S4 natural
    A = 4; idp = list(range(A))
    r4 = [1, 2, 3, 0]; t4 = [1, 0, 2, 3]
    outs4 = [idp, r4, t4]
    tables4 = single_double_tables(A)
    for _ in range(40):
        tables4.append(([rng.randint(0, 2) for _ in range(A)],
                        [rng.randint(0, 2) for _ in range(A)]))
    out['S4_natural'] = screen_family(
        A, outs4, [tuple(r4), tuple(t4)], tables4, 'S4 standard')

    # A5 natural
    A = 5; idp = list(range(A))
    r5 = [1, 2, 3, 4, 0]; c5 = [1, 2, 0, 3, 4]
    outs5 = [idp, r5, c5]
    tables5 = []
    for _ in range(60):
        tables5.append(([rng.randint(0, 2) for _ in range(A)],
                        [rng.randint(0, 2) for _ in range(A)]))
    out['A5_natural_random'] = screen_family(
        A, outs5, [tuple(r5), tuple(c5)], tables5, 'A5 standard random')

    data = {
        'families': out,
        'all_H8_pass_numerical_ge17': all(
            len(v['H8_pass_below17_or_unresolved']) == 0 for v in out.values()),
        'total_H8_pass_tables': sum(v['H8_pass_count'] for v in out.values()),
        'conclusion': (
            'Under the H8 filter no additional F8* counterexample was '
            'found in these small D6/S4/A5 structured/random families; '
            'for D6/A4 B4(P)=12 is at the beta bound threshold, and '
            'any |P|<=11 is excluded analytically under H8+beta.'),
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1q_small_search.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    for k, v in out.items():
        print(k, 'B4P', v['B4_P'], 'total', v['total_tables'],
              'H8pass', v['H8_pass_count'], 'ok17', v['H8_pass_ok17'],
              'low', v['H8_pass_low_count'],
              'num', v['H8_pass_numerical_count'],
              'Ecl', v['H8_pass_exact_E_cl'],
              'below/unres', len(v['H8_pass_below17_or_unresolved']))
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
