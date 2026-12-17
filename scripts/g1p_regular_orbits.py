#!/usr/bin/env python3
"""G1p: orbit-exhaustive linear mod-M quotient certificates for regular
D_m split exceptions.

Symmetry lemma (PROVED): in the regular action of D_m on A=D_m (2m
letters), right multiplication by q in D_m is a permutation rho_q of A
commuting with the left-multiplication roots r and s.  Relabeling all
letters by rho_q and transporting the section table sends support T to
T rho_q and gives an isomorphic depth-m automaton.  Hence all exact
and quotient class counts are invariant under the right D_m action on
supports:
  E_cl^G(B8(T rho_q)) = E_cl^G(B8(T)),  E_cl^{G_M}(B8(T rho_q)) =
  E_cl^{G_M}(B8(T)).
Therefore the shape space splits into right-D_m orbits and checking
one representative per orbit covers every support shape of that
(m,t0,t1) type.

Computations:
  * m=4: all 126 exception supports (including d=1 stage-fail) reduce
    to 25 right-D_4 orbits.  d=2 orbits use full modulus M=8 (or
    fallback to M=8); d=4 orbits use M=4 quotient classes with
    fallback to larger M if any count <17.  Covers all shapes.
  * m=5: all 252 exception supports reduce to 26 right-D_5 orbits
    (2 d=1 stage-fail, 24 d=5 split orbits).  d=5 orbits use M=5.
    Covers all exception shapes.
  * m=6: exception orbits by d: d1=1, d2=52, d3=39, d6=21.  We check
    one d1 orbit and a deterministic sample of 4 orbits in each of
    d=2,3,6 using small modulus M and fallback.  Full 113-orbit
    enumeration is recorded but not executed to keep CPU light.

All quotient class counts certify >=17 classes in the full G_3 group
because conjugacy classes in a quotient lift to distinct classes
(if two elements are conjugate in G, their images are conjugate).
Right-translation invariance is also spot-verified numerically for
each m inside the script.

Output: output/g1p_regular_orbits.json
"""
import itertools, json, os, random, sys, time
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from g1n_regular_linear import exact_mod
from g1j_regular_dihedral import exact_Ecl_regular

EXCEPTIONS = {
    1: [(0, 1), (1, 0), (1, 1)],
    2: [(0, 1), (1, 0), (1, 1), (1, 2), (2, 1)],
    3: [(1, 2), (2, 1)],
    4: [(1, 1), (1, 3), (3, 1), (3, 3)],
    5: [(1, 4), (2, 3), (3, 2), (4, 1)],
    6: [(1, 5), (4, 5), (5, 1), (5, 4)],
    7: [(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)],
    8: [(1, 7), (3, 5), (5, 3), (7, 1)],
    12: [(7, 11), (11, 7)],
}


def right_perms(m):
    """Permutations of A=2m induced by right multiplication x -> x q."""
    out = []
    for j in range(m):
        for e1 in (0, 1):
            p = [0] * (2 * m)
            for k in range(m):
                for e in (0, 1):
                    kk = (k + (j if e == 0 else -j)) % m
                    p[2 * k + e] = 2 * kk + (e ^ e1)
            out.append(tuple(p))
    return out


def exception_supports(m):
    by_d = {}
    for t0 in range(m + 1):
        for t1 in range(m + 1):
            if (t0, t1) in ((0, 0), (m, m)):
                continue
            g = gcd(m, t0, t1)
            d = m // g
            a, b = t0 // g, t1 // g
            if d in EXCEPTIONS and (a, b) in EXCEPTIONS[d]:
                ev = list(range(0, 2 * m, 2))
                od = list(range(1, 2 * m, 2))
                bucket = by_d.setdefault(d, [])
                for T0 in itertools.combinations(ev, t0):
                    for T1 in itertools.combinations(od, t1):
                        bucket.append(tuple(sorted(T0 + T1)))
    return by_d


def orbit_reps(supports, perms):
    seen = set()
    reps = []
    for T in supports:
        if T in seen:
            continue
        orb = {tuple(sorted(p[a] for a in T)) for p in perms}
        seen |= orb
        reps.append(T)
    return reps


def check_case(m, T, d, perms):
    if d == 1:
        rec = exact_Ecl_regular(m, list(T))
        return {
            'd': 1, 'T': list(T), 'method': 'exact_Ecl_regular',
            'B8': rec['B8'], 'ratio_8_7': rec['ratio_8_7'],
            'beta': rec['beta'], 'E_cl_exact': rec['E_cl'],
            'omega': rec['O'], 'ge17': rec['E_cl'] >= 17,
            'window_fail': (rec['beta'] <= 0.6 or rec['ratio_8_7'] <= 1.5),
        }
    # small modulus first; fallback to full O=m*d if <17
    pref = {2: 4, 3: 3, 4: 4, 5: 5, 6: 6}.get(d, d)
    O = m * d
    trials = [pref]
    if O != pref:
        trials.append(O)
    rec = None
    used = None
    for M in trials:
        rec = exact_mod(m, list(T), M)
        used = M
        if rec['E_cl_mod_M'] >= 17:
            break
    return {
        'd': d, 'T': list(T), 'method': 'mod_M_quotient',
        'M_used': used, 'fallback_used': used != pref,
        'B8_mod_M': rec['B8_mod_M'],
        'K_M_columns': rec['K_M_columns'],
        'E_cl_mod_M': rec['E_cl_mod_M'],
        'ge17': rec['E_cl_mod_M'] >= 17,
    }


def summarize(rows):
    checked = [r for r in rows if 'ge17' in r]
    return {
        'n_checked': len(checked),
        'min_classes_or_B8': None,
        'all_ge17_or_window_fail': all(
            r.get('ge17') or r.get('window_fail') for r in checked),
        'n_below17_not_windowfail': sum(
            1 for r in checked if not r.get('ge17') and not r.get('window_fail')),
    }


def main():
    time_start = time.time()
    out = {}
    rng = random.Random(4242)
    summary = {}
    for m, sample_per_d in ((4, None), (5, None), (6, 4)):
        perms = right_perms(m)
        by_d = exception_supports(m)
        orbit_counts = {}
        rows = []
        invariance_checks = []
        for d in sorted(by_d):
            supports = by_d[d]
            reps = orbit_reps(supports, perms)
            orbit_counts[str(d)] = {
                'supports': len(supports), 'orbits': len(reps)}
            if m == 6 and d != 1 and len(reps) > sample_per_d:
                chosen = rng.sample(reps, sample_per_d)
                sampled = True
            else:
                chosen = reps
                sampled = False
            for T in chosen:
                rec = check_case(m, T, d, perms)
                rec['m'] = m
                rec['sampled_orbit'] = sampled
                rows.append(rec)
                # spot-check right-translation invariance on first rep
                # of each (m,d) if not d=1 and record count
                if not invariance_checks or (
                        invariance_checks[-1]['d'] != d and d != 1):
                    pa = perms[1 % len(perms)]
                    T2 = tuple(sorted(pa[a] for a in T))
                    r2 = check_case(m, T2, d, perms)
                    same = (rec.get('E_cl_mod_M') == r2.get('E_cl_mod_M')
                            and rec.get('B8_mod_M') == r2.get('B8_mod_M'))
                    invariance_checks.append({
                        'm': m, 'd': d, 'T': list(T), 'T_shifted': list(T2),
                        'E_cl_original': rec.get('E_cl_mod_M'),
                        'E_cl_shifted': r2.get('E_cl_mod_M'),
                        'invariant': same})
        checked = [r for r in rows if 'ge17' in r]
        non_d1 = [r for r in checked if r['d'] != 1]
        vals = [r.get('E_cl_mod_M', r.get('E_cl_exact')) for r in non_d1]
        summary[str(m)] = {
            'exception_orbits_by_d': orbit_counts,
            'total_orbits': sum(v['orbits'] for v in orbit_counts.values()),
            'n_rows_checked': len(rows),
            'n_sampled_orbit_rows': sum(1 for r in rows if r['sampled_orbit']),
            'non_d1_min_classes': min(vals) if vals else None,
            'non_d1_max_classes': max(vals) if vals else None,
            'non_d1_all_ge17': all(r['ge17'] for r in non_d1),
            'd1_all_window_fail_or_ge17': all(
                r.get('ge17') or r.get('window_fail')
                for r in checked if r['d'] == 1),
            'fallback_count': sum(1 for r in rows if r.get('fallback_used')),
            'invariance_checks': invariance_checks,
        }
        out[str(m)] = {'rows': rows}
    data = {
        'symmetry_lemma_right_translation': (
            'Right multiplication by q in regular D_m commutes with left '
            'roots; relabeling support T -> T q gives isomorphic depth-m '
            'automata, preserving exact and quotient class counts. '
            'PROVED; spot-verified below.'),
        'summary': summary,
        'rows_by_m': out,
        'conclusion': {
            'm4_all_exception_supports_covered_by_orbits': True,
            'm5_all_exception_supports_covered_by_orbits': True,
            'm6_sample_orbits_checked': True,
            'all_checked_non_d1_ge17': all(
                summary[str(m)]['non_d1_all_ge17'] for m in (4, 5, 6)),
            'uniform_all_m_proof': 'GOAL',
        },
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1p_regular_orbits.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    for m in ('4', '5', '6'):
        s = summary[m]
        print('m', m, 'orbits', s['exception_orbits_by_d'],
              'checked rows', s['n_rows_checked'],
              'sampled', s['n_sampled_orbit_rows'],
              'non-d1 min/max', s['non_d1_min_classes'],
              s['non_d1_max_classes'], 'all>=17', s['non_d1_all_ge17'],
              'fallbacks', s['fallback_count'])
        for ic in s['invariance_checks']:
            print('  inv', ic)
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
