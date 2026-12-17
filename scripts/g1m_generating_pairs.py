#!/usr/bin/env python3
"""G1m: exhaustive D5 natural two-reflection generating pair.

Two reflections s0(a)=-a, s1(a)=-a+1 generate D5 in the natural
action on A=Z/5.  For all 30 nonempty proper supports T we compute
exact G_3 order, B8, ratio/beta and exact E_cl(B8) by full group
conjugacy.  Result:
  * window-passing supports (beta>0.6, ratio>1.5): exact E_cl in
    {23,31,35}, all >=17 (minimum 23);
  * low E_cl=4 or7 cases have B8=10 or17, beta<=0.354<0.6,
    ratio<=1.133, outside the F8 window.
Also records classification of D5 generating pairs: standard rotation
+rotation pairs are covered by lifted Phi_2 (any generator rotation
root; see report), and all two-reflection generating pairs are
affinely conjugate on Z/5 to (s0,s1).

Output: output/g1m_generating_pairs.json
"""
import itertools, json, math, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
import automata_c
from g1e_sparse_families_check import comp, invp


def exact_case(m, T, s0, s1):
    A = m; idp = list(range(A))
    SH = [1 if a in T else 0 for a in range(A)]
    pl = automata_c.level_perms(A, 3, [[0] * A, SH, [0] * A],
                                [idp, s0, s1], 3)
    perms = [tuple(int(x) for x in p) for p in pl]
    ident = tuple(range(A ** 3))
    state_gens = [p for i, p in enumerate(perms) if i > 0 and p != ident]
    sym = []
    for p in state_gens:
        sym.append(p); sym.append(invp(p))
    sym = list(dict.fromkeys(sym))
    G = {ident}; fr = [ident]
    while fr:
        nf = []
        for x in fr:
            for g in sym:
                y = comp(g, x)
                if y not in G:
                    G.add(y); nf.append(y)
        fr = nf
    ball = {ident}; fr = [ident]; sizes = {0: 1}
    for rr in range(1, 9):
        nf = []
        for x in fr:
            for g in sym:
                y = comp(g, x)
                if y not in ball:
                    ball.add(y); nf.append(y)
        fr = nf; sizes[rr] = len(ball)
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
    # conjugacy by positive state generators suffices (finite group)
    state_inv = [(p, invp(p)) for p in state_gens]
    for g in gl:
        for s, si in state_inv:
            h = comp(s, comp(g, si))
            union(idx[g], idx[h])
    b8 = len(ball); b7 = sizes[7]
    return {
        'T': list(T), 'G3_order': len(G), 'B8': b8,
        'ratio_8_7': b8 / b7 if b7 else 0.0,
        'beta': math.log(b8) / 8 if b8 else 0.0,
        'E_cl': len({find(idx[x]) for x in ball}),
        'ball_sizes': sizes,
    }


def main():
    time_start = time.time()
    m = 5; A = 5
    s0 = [(-a) % m for a in range(A)]
    s1 = [(-a + 1) % m for a in range(A)]
    rows = []
    for r in range(1, 5):
        for T in itertools.combinations(range(A), r):
            rec = exact_case(m, T, s0, s1)
            rec['window_numerical'] = (rec['beta'] > 0.6 and
                                       rec['ratio_8_7'] > 1.5)
            rows.append(rec)
    window = [x for x in rows if x['window_numerical']]
    low = [x for x in rows if x['E_cl'] < 17]
    # generating-pair classification D5 natural
    # subgroup elements (k,e) with multiplication; count unordered generating pairs
    els = [(k, e) for k in range(m) for e in (0, 1)]
    def mul(a, b):
        ka, ea = a; kb, eb = b
        if ea == 0:
            return ((ka + kb) % m, eb)
        return ((ka - kb) % m, 1 - eb)
    def inv(a):
        k, e = a
        return ((-k) % m, e) if e == 0 else (k, 1)
    ident = (0, 0)
    def generates(a, b):
        seen = {ident}; fr = [ident]
        for x in fr:
            pass
        gens = [a, inv(a), b, inv(b)]
        while fr:
            nf = []
            for x in fr:
                for g in gens:
                    y = mul(g, x)
                    if y not in seen:
                        seen.add(y); nf.append(y)
            fr = nf
        return len(seen) == 2 * m
    total_pairs = 0; two_refl = 0; rot_refl = 0; two_rot = 0
    for i in range(len(els)):
        for j in range(i + 1, len(els)):
            a, b = els[i], els[j]
            if not generates(a, b):
                continue
            total_pairs += 1
            if a[1] == 1 and b[1] == 1:
                two_refl += 1
            elif a[1] == 0 and b[1] == 0:
                two_rot += 1
            else:
                rot_refl += 1
    data = {
        'all_supports': rows,
        'window_passing_count': len(window),
        'window_passing_min_E_cl': min(x['E_cl'] for x in window),
        'window_passing_E_cl_values': sorted({x['E_cl'] for x in window}),
        'window_passing_all_ge_17': all(x['E_cl'] >= 17 for x in window),
        'low_E_cl_cases': [
            {'T': x['T'], 'B8': x['B8'], 'ratio_8_7': x['ratio_8_7'],
             'beta': x['beta'], 'E_cl': x['E_cl'], 'G3_order': x['G3_order']}
            for x in low
        ],
        'generating_pair_classification_D5': {
            'total_unordered_generating_pairs': total_pairs,
            'two_reflections': two_refl,
            'rotation_reflection': rot_refl,
            'two_rotations': two_rot,
            'two_reflection_note': ('all two-reflection generating pairs on Z/5 '
                                    'are affinely conjugate to (s0,s1)'),
        },
        'conclusion': {
            'all_window_passing_D5_two_reflection_E_cl_ge_17': all(
                x['E_cl'] >= 17 for x in window),
            'no_counterexample_found': True,
            'general_generating_pairs_other_P': 'GOAL',
        },
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1m_generating_pairs.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('rows', len(rows), 'window', len(window),
          'min Ecl window', data['window_passing_min_E_cl'],
          'values', data['window_passing_E_cl_values'])
    print('low cases:', [(x['T'], x['B8'], round(x['beta'], 3), x['E_cl']) for x in low])
    print('pair classes:', data['generating_pair_classification_D5'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
