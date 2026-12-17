#!/usr/bin/env python3
"""G1q: test repaired finite-window hypothesis H8 on the D3
counterexamples and known G1/G3 examples.

Original F8 window: beta>0.6, B8/B7>1.5, saturation<1/2, non-finite
level growth, conclusion E_cl(B8)>=17.

Repair hypothesis H8:
   pi_m is injective on B_4(G_m), equivalently there is no
   nonidentity root-kernel word of length <=8 in the state generators.
This is weaker than tight zero-excess (tight => pi injective B4 by
G3e-3(1)) and weaker than the B8<=|B4(P)|^2 inflation bound as a
definition (which follows from H8 by the G3e-3(2) factorization
injection).  Tight => H8 => (B8 bound).  H8 excludes the 8 D3
counterexamples because b^2/a^2 is a nontrivial length-2 kernel word.

Under H8 + F8 window, the proofs of G3d-1/2/3, G3e-1(state-count
parts), G3e-2, G3e-3(2)-(4), G3e-5 and G3f-1(delayed dichotomy) go
through with "tight" replaced by injectivity on B4; in particular
|B8|<=|B4(P)|^2 and beta>0.6 imply |B4(P)|>=12 and |P|>=12.

We evaluate H8 (B4(G3)==B4(P)) and the inflation bound on:
  * all 8 D3 counterexamples (must fail H8);
  * one D3 B8=201 E_cl=17 resolved row;
  * representative monomial d5 E_cl=14/16 finite kernel-branch tables
    (219 table satisfies H8 and the bound yet is finite; 330 fails H8);
  * d4 single-cell E_cl=15 stage-failing representative;
  * G1o decorated D5 candidate/lows (closed by level2 classes, fail H8);
  * root data for D3, monomial d4/d5, D5 natural.

Output: output/g1q_repair.json
"""
import json, math, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import g1i_monomial_d45 as g1i
import g1h_monomial_wider as mw
from g1e_sparse_families_check import comp, invp

D3_A = 3
D3_IDP = (0, 1, 2)
D3_OUTS = [D3_IDP, (1, 0, 2), (0, 2, 1)]


def ball_size(A, ident, gens, R):
    seen = {ident}; fr = [ident]; sizes = [1]
    for _ in range(R):
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in seen:
                    seen.add(y); nf.append(y)
        fr = nf; sizes.append(len(seen))
    return len(seen), sizes


def G3_ball_sizes(A, trans, outs, R=8):
    pl = g1i.level_perms(A, trans, outs, 3)
    ident = tuple(range(A ** 3))
    gens = []
    for i in range(1, len(pl)):
        p = tuple(pl[i])
        if p != ident:
            gens.extend([p, invp(p)])
    gens = list(dict.fromkeys(gens))
    n, sizes = ball_size(A ** 3, ident, gens, R)
    return sizes[4], sizes[8]


def root_ball_sizes(A, roots, R=8):
    idp = tuple(range(A)); gens = []
    for g in roots:
        g = tuple(g)
        if g != idp:
            gens.extend([g, invp(g)])
    gens = list(dict.fromkeys(gens))
    n, sizes = ball_size(A, idp, gens, R)
    return sizes[4], sizes[8]


def check(A, roots, SH, ST, outs, label):
    b4p, b8p = root_ball_sizes(A, roots, 8)
    trans = [[0] * A, SH, ST]
    b4g, b8g = G3_ball_sizes(A, trans, outs, 8)
    return {
        'label': label, 'SH': SH, 'ST': ST,
        'B4_P': b4p, 'B8_P': b8p,
        'B4_G3': b4g, 'B8_G3': b8g,
        'H8_B4_injective': b4g == b4p,
        'inflation_bound_B8_le_B4P2': b8g <= b4p ** 2,
        'B4P_ge_12': b4p >= 12,
    }


def main():
    t0 = time.time()
    aud = json.load(open(os.path.join(ROOT, 'output',
                                      'g1p_d3_two_refl_audit.json')))
    rows = []
    # 1. all 8 counterexamples
    for r in aud['F8_counterexample_rows']:
        c = check(3, [(1, 0, 2), (0, 2, 1)], r['SH'], r['ST'],
                  D3_OUTS, 'D3_counterexample')
        c.update({'E_cl': r['E_cl_exact'], 'is_counterexample': True})
        rows.append(c)
    # 2. B8=201 E_cl=17 row (outside below17; from audit rows)
    r201 = next(x for x in aud['rows'] if x['B8'] == 201)
    c = check(3, [(1, 0, 2), (0, 2, 1)], r201['SH'], r201['ST'],
              D3_OUTS, 'D3_B8_201_Ecl17')
    c.update({'E_cl': r201['E_cl_exact'], 'is_counterexample': False})
    rows.append(c)

    # 3. monomial d5 219(14)/330(16), d4 Ecl15
    idp10 = list(range(10)); r5, f5 = mw.make_roots(5)
    outs10 = [idp10, r5, f5]
    for lab, SH, ST, ecl, finite in [
        ('mono_d5_219_Ecl14', [0] * 10,
         [0, 0, 0, 0, 2, 0, 2, 0, 0, 0], 14, True),
        ('mono_d5_330_Ecl16', [0] * 10,
         [0, 0, 2, 0, 0, 0, 0, 0, 2, 0], 16, True),
    ]:
        c = check(10, [tuple(r5), tuple(f5)], SH, ST, outs10, lab)
        c.update({'E_cl': ecl, 'finite_stabilization': finite,
                  'note': 'G3=G2=2560'})
        rows.append(c)
    idp8 = list(range(8)); r4, f4 = mw.make_roots(4)
    outs8 = [idp8, r4, f4]
    SH = [0] * 8; ST = [0] * 8; ST[4] = 2
    c = check(8, [tuple(r4), tuple(f4)], SH, ST, outs8,
              'mono_d4_single_Ecl15')
    c.update({'E_cl': 15, 'finite_stabilization': True,
              'note': 'ratio 1.276<1.5 beta .572<0.6 stage fail'})
    rows.append(c)

    # 4. decorated D5 candidate/lows
    idp5 = list(range(5)); r = [(a + 1) % 5 for a in range(5)]
    s = [(-a) % 5 for a in range(5)]
    outs5 = [idp5, r, s]
    for lab, SH, ST, ecl in [
        ('decorated_D5_candidate', [2, 1, 2, 1, 1], [2, 1, 1, 1, 1], None),
        ('decorated_D5_low42', [0, 0, 1, 1, 1], [2, 2, 2, 2, 2], None),
        ('decorated_D5_low142', [0, 0, 0, 0, 0], [0, 1, 1, 0, 1], None),
        ('decorated_D5_low63', [1, 2, 2, 0, 1], [0, 0, 2, 2, 0], None),
    ]:
        c = check(5, [tuple(r), tuple(s)], SH, ST, outs5, lab)
        c.update({'E_cl_lower_or_exact': ecl,
                  'note': 'closed by level2 quotient >=42'})
        rows.append(c)

    # 5. representative regular split examples (already directly closed)
    from g1j_regular_dihedral import _dihedral_perms
    for lab, m, T in [
        ('regular_m4_T0123', 4, [0, 1, 2, 3]),
        ('regular_m4_T02', 4, [0, 2]),
        ('regular_m5_T01357', 5, [0, 1, 3, 5, 7]),
    ]:
        Areg, rr, ss = _dihedral_perms(m)
        SH = [1 if a in T else 0 for a in range(Areg)]
        ST = [0] * Areg
        c = check(Areg, [rr, ss], SH, ST,
                  [list(range(Areg)), list(rr), list(ss)], lab)
        c.update({'note': 'regular split; directly closed E_cl>=17',
                  'm': m, 'T': T})
        rows.append(c)

    cnt_ce = [x for x in rows if x.get('is_counterexample')]
    repaired_rows = [x for x in rows if x['H8_B4_injective']]
    data = {
        'repair_hypothesis_H8': (
            'pi_m injective on B_4(G_m) <=> no nonidentity root-kernel '
            'word of length <=8.  Tight -> H8 -> B8<=|B4(P)|^2.  Under '
            'H8 + beta>0.6, |B4(P)|>=12 and |P|>=12.'),
        'implications_proved': {
            'tight_implies_H8': 'G3e-3(1): tight => pi injective B4',
            'H8_implies_inflation_bound': (
                'factorization injection B8 into B4(P)^2, G3e-3(2) proof'),
            'H8_plus_beta_implies_B4P_ge12': (
                '|B8|>=122 => |B4(P)|^2>=122 => |B4(P)|>=12'),
            'H8_plus_beta_implies_P_ge12': (
                '|B4(P)|<=|P| => |P|>=12'),
            'P_le_11_impossible': (
                'log(121)/8=0.59887<0.6, so H8+beta forces |P|>=12'),
        },
        'tests': rows,
        'n_counterexample_rows': len(cnt_ce),
        'all_counterexamples_fail_H8': all(
            not x['H8_B4_injective'] for x in cnt_ce),
        'all_counterexamples_fail_inflation_bound': all(
            not x['inflation_bound_B8_le_B4P2'] for x in cnt_ce),
        'H8_passing_examples': [
            {'label': x['label'], 'B4_G3': x['B4_G3'],
             'B8_G3': x['B8_G3'], 'finite': x.get('finite_stabilization'),
             'E_cl': x.get('E_cl')} for x in repaired_rows],
        'regular_checks': [
            {'label': x['label'], 'B4_P': x['B4_P'],
             'B4_G3': x['B4_G3'], 'B8_G3': x['B8_G3'],
             'H8': x['H8_B4_injective'],
             'inflation_bound': x['inflation_bound_B8_le_B4P2']}
            for x in rows if x['label'].startswith('regular_')],
        'conclusion': (
            'H8 excludes all 8 D3 counterexamples (which have B4(G3)=30 '
            'vs B4(P)=6 and short kernel b^2/a^2).  The monomial d5 219 '
            'tight delayed-kernel E_cl=14 table satisfies H8, the B8 '
            'inflation bound and the numerical window, but is finite '
            '(G3=G2), so it is excluded by the non-finite hypothesis; '
            'this shows F8* retains the delayed-kernel 9..16 branch.  '
            'Decorated D5 candidate/lows fail H8 (B4(P)=10, B4(G3)>46). '
            'Representative regular m=4,5 split examples also fail H8 '
            '(B4(G3)=B4(P)+1); one satisfies the B8 bound (m4 T=0123: '
            '59<=64) and others violate it (m4 T=02: 624>64).  Those '
            'regular cases are already directly closed by mod-M quotient '
            'arguments, so F8* narrows rather than reopens them.'),
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1q_repair.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    for x in rows:
        print(x['label'], x['SH'], x['ST'], 'B4P', x['B4_P'],
              'B4G', x['B4_G3'], 'H8', x['H8_B4_injective'],
              'bound', x['inflation_bound_B8_le_B4P2'])
    print('counterexamples fail H8:', data['all_counterexamples_fail_H8'],
          'fail bound:', data['all_counterexamples_fail_inflation_bound'])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
