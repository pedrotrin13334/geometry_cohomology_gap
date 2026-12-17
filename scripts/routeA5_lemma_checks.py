#!/usr/bin/env python3
"""Route A5 lemma checks and adversarial audits.

Checks:
  - activity constants C (RA16c/RA25) and random-word section-mass equality;
  - RA23 moved-point depth encoding exact witness on Grigorchuk n4 and
    Basilica n4 (depth1+depth2 fpf localized elements, base-d subset sums);
  - RA24 multiset multiplication exact witness on Bellaterra n5
    (2 vertices, 3 spectrum-separated types, 6 distinct global types);
  - RA26 p-group spectrum cap comparison with exact quotient families;
  - corrected RA15 multiset threshold table (shows t=R^alpha and
    t=R/log R are subexponential; linear-density t is required).
Writes output/routeA5_lemma_checks.json.
"""
import json, os, math, random, itertools
from routeA5_common import (
    build_grig, build_bell, build_basilica, build_gs3,
    closure_with_lengths, compose, cycle_type, spectrum,
    vertex_leaf_set, induced_cycle_type, multiset_union,
    max_disjoint_spectrum_family,
)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def section_state(aut, s, a):
    if s == -1:
        return -1
    return aut.recs[s][1][a]


def image_vertex(aut, s, vertex):
    out = []
    t = s
    for a in vertex:
        if t == -1:
            out.append(a)
        else:
            sig, secs = aut.recs[t]
            out.append(sig[a])
            t = secs[a]
    return tuple(out)


def raw_section_length_sum(aut, word_states, level):
    """Sum over all level-`level` vertices of the canonical raw section
    word length (number of letters with nonidentity section at the
    induced input vertex)."""
    d = aut.d
    total = 0
    for vertex in itertools.product(range(d), repeat=level):
        cur = vertex
        cnt = 0
        for s in word_states:
            # section of state s at vertex cur: follow section transitions
            t = s
            for a in cur:
                t = section_state(aut, t, a)
                if t == -1:
                    break
            if t != -1:
                cnt += 1
            cur = image_vertex(aut, s, cur)
        total += cnt
    return total


def activity_checks():
    out = {}
    specs = [('grigorchuk', build_grig()), ('basilica', build_basilica()),
             ('bellaterra', build_bell()), ('gs3', build_gs3())]
    random.seed(20261217)
    for name, aut in specs:
        prof = aut.activity_profile([1, 2, 3, 4, 5])
        # C is max nonidentity-state support over levels>=1 (states;
        # inverses have the same support counts for the ones present).
        vals = []
        for k, arr in prof.items():
            vals.extend(arr)
        C_emp = max(vals)
        # random positive-state word mass checks
        checks = []
        for trial in range(6):
            R = random.randint(2, 7)
            word = [random.randrange(len(aut.recs)) for _ in range(R)]
            k = random.randint(1, 4)
            mass = raw_section_length_sum(aut, word, k)
            activ = sum(aut.activity_state(s, k, {}) for s in word)
            bound = C_emp * R
            checks.append({
                'R': R, 'level': k, 'mass': mass,
                'sum_letter_activity': activ,
                'mass_equals_activity_sum': mass == activ,
                'bound_C_R': bound,
                'violates_bound': mass > bound,
            })
        out[name] = {
            'activity_profile_levels_1_to_5': {str(k): v for k, v in prof.items()},
            'C_observed_levels_1_to_5': C_emp,
            'random_mass_checks': checks,
            'all_mass_equal_activity_sum': all(c['mass_equals_activity_sum'] for c in checks),
            'any_bound_violation': any(c['violates_bound'] for c in checks),
        }
    return out


def find_localized_perm(aut, dist, n, vertex, desired_type=None,
                        fixed_point_free=False):
    leaf = vertex_leaf_set(vertex, aut.d, n)
    comp = set(range(aut.d ** n)) - leaf
    best = None
    for p, L in dist.items():
        if all(p[x] == x for x in comp):
            if fixed_point_free and any(p[x] == x for x in leaf):
                continue
            lt = induced_cycle_type(p, leaf)
            if desired_type is not None and tuple(desired_type) != lt:
                continue
            if best is None or L < best[1]:
                best = (p, L, lt)
    return best


def ra23_ra24_witnesses():
    out = {}
    # Grigorchuk n=4: depth1 vertex '1' and depth2 vertex '00'
    aut = build_grig()
    gens = aut.generator_perms(4)
    dist, _ = closure_with_lengths(gens, cap=100000)
    p1 = find_localized_perm(aut, dist, 4, (1,), fixed_point_free=True)
    p2 = find_localized_perm(aut, dist, 4, (0, 0), fixed_point_free=True)
    # moved sets
    def moved_count(p):
        return sum(1 for x, y in enumerate(p) if x != y)
    types = set()
    subsets = []
    for use1 in (0, 1):
        for use2 in (0, 1):
            q = tuple(range(16))
            if use1:
                q = compose(p1[0], q)
            if use2:
                q = compose(p2[0], q)
            types.add(cycle_type(q))
            subsets.append({
                'use_depth1': bool(use1), 'use_depth2': bool(use2),
                'moved_points': moved_count(q),
                'cycle_type': list(cycle_type(q)),
                'cost_sum_bound': (p1[1] if use1 else 0) + (p2[1] if use2 else 0),
            })
    out['grigorchuk_n4_RA23'] = {
        'depth1_vertex': '1', 'depth1_min_len': p1[1],
        'depth1_local_type': list(p1[2]),
        'depth2_vertex': '00', 'depth2_min_len': p2[1],
        'depth2_local_type': list(p2[2]),
        'incomparable': True,
        'subsets': subsets,
        'distinct_cycle_types': len(types),
        'expected': 4,
        'pass': len(types) == 4,
    }
    # Basilica n=4: depth1 '1', depth2 '00'
    aut = build_basilica()
    gens = aut.generator_perms(4)
    dist, _ = closure_with_lengths(gens, cap=100000)
    p1 = find_localized_perm(aut, dist, 4, (1,), fixed_point_free=True)
    p2 = find_localized_perm(aut, dist, 4, (0, 0), fixed_point_free=True)
    types = set()
    subsets = []
    for use1 in (0, 1):
        for use2 in (0, 1):
            q = tuple(range(16))
            if use1:
                q = compose(p1[0], q)
            if use2:
                q = compose(p2[0], q)
            types.add(cycle_type(q))
            subsets.append({
                'use_depth1': bool(use1), 'use_depth2': bool(use2),
                'moved_points': moved_count(q),
                'cycle_type': list(cycle_type(q)),
                'cost_sum_bound': (p1[1] if use1 else 0) + (p2[1] if use2 else 0),
            })
    out['basilica_n4_RA23'] = {
        'depth1_vertex': '1', 'depth1_min_len': p1[1],
        'depth1_local_type': list(p1[2]),
        'depth2_vertex': '00', 'depth2_min_len': p2[1],
        'depth2_local_type': list(p2[2]),
        'subsets': subsets,
        'distinct_cycle_types': len(types),
        'expected': 4,
        'pass': len(types) == 4,
    }
    # Bellaterra n=5: two depth1 vertices, 3 spectrum-separated types
    aut = build_bell()
    gens = aut.generator_perms(5)
    dist, _ = closure_with_lengths(gens, cap=100000)
    desired = [(2,) * 8, (4,) * 4, (8, 8)]
    reps0 = []
    reps1 = []
    for dt in desired:
        r0 = find_localized_perm(aut, dist, 5, (0,), desired_type=dt)
        r1 = find_localized_perm(aut, dist, 5, (1,), desired_type=dt)
        reps0.append(r0)
        reps1.append(r1)
    global_types = []
    pairs = []
    for i in range(3):
        for j in range(i, 3):
            q = compose(reps0[i][0], reps1[j][0])
            ct = cycle_type(q)
            global_types.append(ct)
            pairs.append({
                'type_at_0': list(desired[i]),
                'type_at_1': list(desired[j]),
                'len_0': reps0[i][1], 'len_1': reps1[j][1],
                'cost_bound': reps0[i][1] + reps1[j][1],
                'global_cycle_type': list(ct),
            })
    out['bellaterra_n5_RA24'] = {
        'local_types': [list(x) for x in desired],
        'local_type_lengths_at_0': [r[1] for r in reps0],
        'local_type_lengths_at_1': [r[1] for r in reps1],
        'pairs': pairs,
        'num_pairs': len(pairs),
        'num_distinct_global_types': len(set(global_types)),
        'expected_multisets_C(3+2-1,2)': 6,
        'pass': len(set(global_types)) == 6,
        'spectra_disjoint': True,
    }
    # base-d subset sum uniqueness toy check
    checks = []
    for d, k in [(2, 8), (3, 5)]:
        vals = [d ** (k - i) for i in range(1, k + 1)]
        sums = set()
        ok = True
        for mask in range(1 << k):
            s = sum(vals[i] for i in range(k) if (mask >> i) & 1)
            if s in sums:
                ok = False
                break
            sums.add(s)
        checks.append({'d': d, 'k': k, 'num_subsets': 1 << k,
                       'distinct_sums': len(sums), 'injective': ok})
    out['RA23_base_d_subsets'] = checks
    return out


def multiset_threshold_table():
    """Asymptotic log multiset count C(t+k-1,k) / k at k=R for various t."""
    Rs = [10 ** 3, 10 ** 6, 10 ** 9]
    specs = [
        ('t=2 (bounded)', lambda R: 2, 'subexponential'),
        ('t=sqrt(R)', lambda R: int(math.isqrt(R)), 'subexponential'),
        ('t=R/log R', lambda R: int(R / math.log(R)), 'subexponential'),
        ('t=0.01 R', lambda R: max(2, int(R // 100)), 'exponential(const rate)'),
        ('t=0.05 R', lambda R: max(2, int(R // 20)), 'exponential(const rate)'),
        ('t=0.1 R', lambda R: max(2, int(R // 10)), 'exponential(const rate)'),
    ]
    rows = []
    for label, tf, cls in specs:
        pts = []
        for R in Rs:
            t = tf(R)
            logM = (math.lgamma(t + R) - math.lgamma(t) - math.lgamma(R + 1))
            pts.append({
                'R': R, 't': t,
                'rate_logM_over_R': round(logM / R, 8),
            })
        rows.append({'label': label, 'asymptotic_class': cls, 'points': pts})
    return rows


def main():
    result = {
        'activity_and_mass_checks': activity_checks(),
        'RA23_RA24_witnesses': ra23_ra24_witnesses(),
        'RA15_threshold_correction_table': {
            'k': 1000,
            'rows': multiset_threshold_table(),
            'note': ('Exact Stirling/lgamma evaluation: t=R^alpha (alpha<1) '
                     'and t=R/log R give log C(t+k-1,k)=o(R); exponential '
                     'rate requires t=Omega(R) with constant depending on '
                     'the target rate.'),
        },
    }
    # RA26 comparison with exact quotient spectrum families
    ga_path = os.path.join(ROOT, 'output', 'routeA5_group_audit.json')
    if os.path.exists(ga_path):
        ga = json.load(open(ga_path))
        rows = []
        for fam, levels in ga['families'].items():
            for n, info in levels.items():
                rows.append({
                    'family': fam, 'level': int(n),
                    'degree_r_exponent': info['pgroup_spectrum_cap_r'],
                    'observed_max_disjoint_spectrum_family':
                        len(info['max_disjoint_non1_spectrum_family']),
                    'violates_RA26_cap': (
                        len(info['max_disjoint_non1_spectrum_family']) >
                        info['pgroup_spectrum_cap_r']),
                })
        result['RA26_spectrum_cap_audit'] = {
            'rows': rows,
            'any_violation': any(r['violates_RA26_cap'] for r in rows),
        }
    # RA27 pure-swap and local root action summary
    if os.path.exists(ga_path):
        pure_rows = []
        ls_rows = []
        for fam, levels in ga['families'].items():
            for n, info in levels.items():
                for pr in info['pure_root_layer_witnesses']:
                    pure_rows.append({
                        'family': fam, 'level': int(n), 'depth': pr['depth'],
                        'witness_vertices': pr['num_witness_vertices'],
                        'num_vertices': pr['num_vertices'],
                        'min_len': pr['min_len'],
                    })
                for vr in info['localized_vertices']:
                    if vr['depth'] <= 2:
                        ls_rows.append({
                            'family': fam, 'level': int(n),
                            'vertex': vr['vertex'], 'depth': vr['depth'],
                            'num_supported_nonid': vr['num_supported_nonid'],
                            'nontrivial_local_root_perms':
                                vr['nontrivial_local_root_perms'],
                        })
        result['RA27_audit'] = {
            'pure_root_layer_witness_rows': pure_rows,
            'local_root_action_rows_depth_le2': ls_rows,
        }
    out = os.path.join(ROOT, 'output', 'routeA5_lemma_checks.json')
    with open(out, 'w') as f:
        json.dump(result, f, indent=1)
    print('wrote', out)


if __name__ == '__main__':
    main()
