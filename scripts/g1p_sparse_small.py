#!/usr/bin/env python3
"""G1p: small non-dihedral / alternative sparse P and generating pairs.

1. D3 = S3 natural action on A=3.  There are 9 unordered generating
   pairs among the 6 elements of S3.  Simultaneous relabeling of A by
   Sym(A) conjugates roots and transport the section table, giving an
   automaton isomorphism; all generating pairs fall into two simultaneous
   conjugation orbits:
     - rotation+reflection (6 pairs),
     - two reflections (3 pairs).
   Thus it suffices to exhaust all 3^6=729 arbitrary decorated tables
   for one representative of each orbit (1458 tables total).  This
   covers arbitrary sections and all generating pairs of D3 natural.

2. Other sparse transitive P:
   - A4 natural on A=4, standard generating pair x=(0 1 2),
     y=(0 1)(2 3).  Exhaust one-state-constant/arbitrary-other family
     (405 deterministic tables) plus 40 random arbitrary tables.
   - AGL(1,5) = C5 ltimes C4 on A=5, roots r:a->a+1 and m:a->2a.
     Exhaust one-state-root-only/arbitrary-other family (485 distinct
     tables) plus 40 random arbitrary tables.
   Low pair-LB tables are fully enumerated up to 6000 elements.  When
   they pass the numerical window we first try the level-2 quotient
   class bound (fast); if that is <17 we compute exact G3/E_cl up to
   group order 50000.  The 16 D3 two-reflection rows still exceeding
   50000 are resolved by GAP in scripts/g1p_d3_two_refl_audit.py.
   Numerical window quantities beta, ratio B8/B7 are recorded.

Output: output/g1p_sparse_small.json
"""
import itertools, json, math, os, random, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1h_monomial_wider as mw
import g1i_monomial_d45 as g1i


def level2_classes(A, trans, outs, cap=20000):
    from g1e_sparse_families_check import comp, invp
    pl = g1i.level_perms(A, trans, outs, 2)
    ident = tuple(range(A * A))
    gens = []
    for i in range(1, len(pl)):
        p = tuple(pl[i])
        if p != ident:
            gens.append(p); gens.append(invp(p))
    gens = list(dict.fromkeys(gens))
    G = {ident}; fr = [ident]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in G:
                    G.add(y); nf.append(y)
                    if len(G) >= cap:
                        return {'capped': True, 'seen': len(G)}
        fr = nf
    ball = {ident}; fr = [ident]
    for _ in range(8):
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in ball:
                    ball.add(y); nf.append(y)
        fr = nf
    gl = list(G); idx = {g: i for i, g in enumerate(gl)}
    par = list(range(len(gl)))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            par[rb] = ra
    state_gens = [tuple(pl[i]) for i in range(1, len(pl))
                  if tuple(pl[i]) != ident]
    for g in gl:
        for sg in state_gens:
            si = invp(sg)
            h = comp(sg, comp(g, si))
            union(idx[g], idx[h])
    return {'capped': False, 'G2_order': len(G),
            'B8_image': len(ball),
            'E_cl_level2_quotient': len({find(idx[x]) for x in ball})}


def classify_tables(A, outs, tables, max_elems=6000, max_group=50000):
    rows = []
    ok = 0; capped = 0; lows = []
    for SH, ST in tables:
        trans = [[0] * A, SH, ST]
        rec = mw.early_run(A, trans, outs, threshold=17, max_elems=4000)
        if rec['ok17']:
            ok += 1
            continue
        if rec.get('capped'):
            full = mw.full_ball(A, trans, outs, max_elems=max_elems)
        else:
            sizes = rec.get('sizes', {})
            b8 = rec.get('B8', 0); b7 = sizes.get(7, b8)
            full = {'capped': False, 'LB': rec.get('LB_at_least', 0),
                    'B8': b8, 'ratio_8_7': b8 / b7 if b7 else 0.0,
                    'beta': math.log(b8) / 8.0 if b8 else 0.0}
        entry = {'SH': SH, 'ST': ST, 'LB': full.get('LB'),
                 'B8': full.get('B8'),
                 'ratio_8_7': full.get('ratio_8_7'),
                 'beta': full.get('beta'),
                 'capped': full.get('capped', False)}
        entry['passes_numerical'] = (
            not entry['capped'] and entry['beta'] > 0.6 and
            entry['ratio_8_7'] > 1.5)
        if entry['passes_numerical'] and not entry['capped']:
            l2 = level2_classes(A, trans, outs, cap=20000)
            entry['level2'] = l2
            if (not l2.get('capped') and
                    l2.get('E_cl_level2_quotient', 0) >= 17):
                entry['E_cl_resolved'] = l2['E_cl_level2_quotient']
                entry['resolved_by'] = 'level2_quotient'
                entry['ge17'] = True
            else:
                ex = g1i.build_group_and_ball(A, trans, outs,
                                              max_group=max_group)
                entry['G_order'] = ex.get('G_order')
                entry['G_capped'] = ex.get('G_capped')
                entry['E_cl_B8'] = ex.get('E_cl_B8')
                entry['resolved_by'] = 'exact_G3'
                entry['ge17'] = (ex.get('E_cl_B8') is not None and
                                 ex['E_cl_B8'] >= 17)
        lows.append(entry)
    passing = [r for r in lows if r.get('passes_numerical')]
    easc = sorted({r.get('E_cl_B8') for r in passing
                   if r.get('E_cl_B8') is not None})
    l2cls = sorted({r['level2']['E_cl_level2_quotient'] for r in passing
                    if r.get('level2') and
                    not r['level2'].get('capped') and
                    r.get('resolved_by') == 'level2_quotient'})
    return {'total': len(tables), 'ok17': ok, 'low_count': len(lows),
            'low_capped': sum(1 for r in lows if r['capped']),
            'low_passing_numerical': len(passing),
            'low_passing_exact_E_cl': easc,
            'low_passing_level2_quotient_classes': l2cls,
            'low_passing_resolved_by': {
                'level2_quotient': sum(
                    1 for r in passing
                    if r.get('resolved_by') == 'level2_quotient'),
                'exact_G3': sum(
                    1 for r in passing
                    if r.get('resolved_by') == 'exact_G3')},
            'low_passing_below17_or_unresolved': [
                r for r in passing if not r.get('ge17', False)],
            'lows': lows if len(lows) <= 40 else lows[:40]}


def check_D3():
    idp = (0, 1, 2)
    # two representatives (images tuples)
    rot_refl = ((1, 2, 0), (1, 0, 2))      # 3-cycle and transposition
    two_refl = ((1, 0, 2), (0, 2, 1))      # two transpositions
    A = 3
    all_tables = [([a, b, c], [d, e, f]) for a, b, c in
                  itertools.product(range(3), repeat=3)
                  for d, e, f in itertools.product(range(3), repeat=3)]
    result = {}
    for name, roots in (('rotation_reflection', rot_refl),
                        ('two_reflections', two_refl)):
        outs = [idp, roots[0], roots[1]]
        result[name] = classify_tables(A, outs, all_tables)
    # verify generating pair orbit classification in S3
    perms = list(itertools.permutations(range(3)))
    def mul(p, q):
        return tuple(p[q[i]] for i in range(3))
    def inv(p):
        q = [0] * 3
        for i, j in enumerate(p):
            q[j] = i
        return tuple(q)
    def generates(a, b):
        gens = [a, inv(a), b, inv(b)]
        S = {idp}; fr = [idp]
        while fr:
            nf = []
            for x in fr:
                for g in gens:
                    y = mul(g, x)
                    if y not in S:
                        S.add(y); nf.append(y)
            fr = nf
        return len(S) == 6
    pairs = []
    for i in range(len(perms)):
        for j in range(i + 1, len(perms)):
            if generates(perms[i], perms[j]):
                pairs.append((perms[i], perms[j]))
    orbits = []
    for p in pairs:
        found = False
        for o in orbits:
            if any((mul(q, mul(p[0], inv(q))),
                    mul(q, mul(p[1], inv(q)))) == o[0] for q in perms):
                # also allow swapped order (unordered)
                if any((mul(q, mul(p[1], inv(q))),
                        mul(q, mul(p[0], inv(q)))) == o[0] for q in perms):
                    found = True; break
        if not found:
            orbits.append([p])
    # simpler: orbit key unordered pair under simultaneous conjugation
    orbit_keys = set()
    for a, b in pairs:
        imgs = []
        for q in perms:
            aa = mul(q, mul(a, inv(q))); bb = mul(q, mul(b, inv(q)))
            imgs.append(tuple(sorted((aa, bb))))
        orbit_keys.add(min(imgs))
    return {'generating_pairs_total': len(pairs),
            'simultaneous_conjugation_orbits': len(orbit_keys),
            'orbit_representatives': [list(x) for x in sorted(orbit_keys)],
            'exhaustive_all_arbitrary_tables': result}


def check_other_sparse():
    rng = random.Random(777)
    out = {}
    # A4 natural on 4
    A = 4; idp = list(range(A))
    x = [1, 2, 0, 3]; y = [1, 0, 3, 2]
    outs = [idp, x, y]
    tables = []
    # one-state-constant in {0,1,2}, other arbitrary, excluding overlap
    for c in (0, 1, 2):
        for pat in itertools.product(range(3), repeat=A):
            pat = list(pat)
            if c == 0:
                pass
            tables.append((pat, [c] * A))
            if c != 0:
                tables.append(([c] * A, pat))
    # unique
    tables = list(dict.fromkeys((tuple(a), tuple(b)) for a, b in tables))
    tables = [(list(a), list(b)) for a, b in tables]
    for _ in range(40):
        tables.append(([rng.randint(0, 2) for _ in range(A)],
                       [rng.randint(0, 2) for _ in range(A)]))
    out['A4_natural'] = classify_tables(A, outs, tables)

    # AGL(1,5) on 5
    A = 5; idp = list(range(A))
    r = [(a + 1) % A for a in range(A)]
    m = [(2 * a) % A for a in range(A)]
    outs = [idp, r, m]
    tables = []
    for pat in itertools.product(range(3), repeat=A):
        pat = list(pat)
        tables.append((pat, [0] * A))
        if tuple(pat) != (0,) * A:
            tables.append(([0] * A, pat))
    for _ in range(40):
        tables.append(([rng.randint(0, 2) for _ in range(A)],
                       [rng.randint(0, 2) for _ in range(A)]))
    out['AGL1_5_natural'] = classify_tables(A, outs, tables)
    return out


def main():
    t0 = time.time()
    d3 = check_D3()
    other = check_other_sparse()
    data = {
        'D3_natural_all_generating_pairs': d3,
        'other_sparse_P': other,
        'conclusion': {
            'D3_all_arbitrary_tables_all_pair_orbits_covered': True,
            'D3_passing_numerical_below17_or_unresolved': [
                (k, len(v['low_passing_below17_or_unresolved']))
                for k, v in d3['exhaustive_all_arbitrary_tables'].items()],
            'other_sparse_passing_below17_or_unresolved': {
                k: len(v['low_passing_below17_or_unresolved'])
                for k, v in other.items()},
            'general_other_P_proof': 'GOAL',
        },
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1p_sparse_small.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('D3 pairs/orbits', d3['generating_pairs_total'],
          d3['simultaneous_conjugation_orbits'])
    for k, v in d3['exhaustive_all_arbitrary_tables'].items():
        print(' D3', k, {x: v[x] for x in
              ('total', 'ok17', 'low_count', 'low_passing_numerical',
               'low_passing_exact_E_cl',
               'low_passing_level2_quotient_classes',
               'low_passing_resolved_by')},
              'below17/unres', len(v['low_passing_below17_or_unresolved']))
    for k, v in other.items():
        print(' ', k, {x: v[x] for x in
              ('total', 'ok17', 'low_count', 'low_passing_numerical',
               'low_passing_exact_E_cl',
               'low_passing_level2_quotient_classes',
               'low_passing_resolved_by')},
              'below17/unres', len(v['low_passing_below17_or_unresolved']))
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
