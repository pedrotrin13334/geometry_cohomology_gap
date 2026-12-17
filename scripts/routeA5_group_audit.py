#!/usr/bin/env python3
"""Route A5 exact small-level group audit.

For Grigorchuk, Basilica, Bellaterra, GS3 at manageable levels:
  - quotient order, cycle-type spectrum, max disjoint non-1 spectrum family
    (compared with RA26 cap r);
  - pure root-layer p-cycle localization witnesses per depth;
  - localized elements supported in a single vertex subtree:
    local root permutations (RA27/LS), local cycle types and min word
    lengths, max spectrum-separated local-type family;
  - exact multiset injectivity of localized types (RA24/RA13.2).
Writes output/routeA5_group_audit.json.
"""
import json, os, time, itertools
from collections import defaultdict
from routeA5_common import (
    build_grig, build_bell, build_basilica, build_gs3,
    closure_with_lengths, cycle_type, spectrum, incidence,
    pure_root_lift_perm, vertex_leaf_set, induced_cycle_type,
    max_disjoint_spectrum_family, is_multiset_injective,
)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def vertex_index(prefix, d):
    x = 0
    for q in prefix:
        x = x * d + q
    return x


def decode_prefix(idx, d, n):
    digits = []
    for _ in range(n):
        digits.append(idx % d)
        idx //= d
    return tuple(reversed(digits))


def analyze_level(aut, n, cap=400000, depth_limit_types=2):
    d = aut.d
    N = d ** n
    gens = aut.generator_perms(n)
    dist, capped = closure_with_lengths(gens, cap=cap)
    ident = tuple(range(N))

    # precompute moved masks for nonidentity elements
    nonid = []
    for p, L in dist.items():
        if p == ident:
            continue
        m = 0
        for i in range(N):
            if p[i] != i:
                m |= (1 << i)
        nonid.append((p, L, m))

    cts = defaultdict(int)
    for p in dist:
        cts[cycle_type(p)] += 1
    ct_list = sorted(cts.keys(), key=lambda x: (len(x), x))
    full_disc = max_disjoint_spectrum_family(ct_list)

    # pure root-layer p-cycle witnesses (p=d for p-ary tree)
    root_cycle = tuple(range(1, d)) + (0,)
    pure_rows = []
    for j in range(1, n):
        members = []
        for vertex in itertools.product(range(d), repeat=j):
            target = pure_root_lift_perm(d, n, vertex, root_cycle)
            if target in dist:
                members.append({'vertex': ''.join(map(str, vertex)),
                                'min_len': dist[target]})
        best = min(members, key=lambda x: x['min_len']) if members else None
        pure_rows.append({
            'depth': j, 'num_vertices': d ** j,
            'num_witness_vertices': len(members),
            'min_len': best['min_len'] if best else None,
            'best_vertex': best['vertex'] if best else None,
        })

    # localized elements at vertices
    vertex_rows = []
    for j in range(1, n):
        for vertex in itertools.product(range(d), repeat=j):
            leaf = vertex_leaf_set(vertex, d, n)
            leaf_mask = 0
            for x in leaf:
                leaf_mask |= (1 << x)
            full_mask = (1 << N) - 1
            comp_mask = full_mask ^ leaf_mask
            vname = ''.join(map(str, vertex))
            types = {}  # local cycle type -> min length
            root_perms = {}  # local root perm -> min length
            supp_count = 0
            for p, L, moved in nonid:
                if moved & comp_mask:
                    continue
                supp_count += 1
                lt = induced_cycle_type(p, leaf)
                if lt not in types or L < types[lt]:
                    types[lt] = L
                # root action on children of v at level j+1
                img = []
                for w in range(d):
                    src = vertex + (w,) + (0,) * (n - j - 1)
                    si = vertex_index(src, d)
                    dst = p[si]
                    digits = decode_prefix(dst, d, n)
                    img.append(digits[j])
                img = tuple(img)
                if img not in root_perms or L < root_perms[img]:
                    root_perms[img] = L
            types_sorted = sorted(types.items(), key=lambda kv: (kv[1], kv[0]))
            nontriv = [(list(t), L) for t, L in types_sorted
                       if any(q != 1 for q in t)]
            trivial_root = tuple(range(d))
            nontriv_root = {''.join(map(str, k)): L
                            for k, L in root_perms.items()
                            if k != trivial_root}
            row = {
                'vertex': vname, 'depth': j,
                'num_supported_nonid': supp_count,
                'num_local_types': len(types),
                'min_len_by_type': [[list(t), L] for t, L in types_sorted],
                'nontrivial_local_types': nontriv,
                'nontrivial_local_root_perms': nontriv_root,
            }
            if j <= depth_limit_types:
                # include identity in supplied type set? Test both.
                all_types = [t for t, _ in types_sorted]
                disc = max_disjoint_spectrum_family(all_types)
                row['max_disjoint_spectrum_local_types'] = [
                    {'cycle_type': x['cycle_type'],
                     'spectrum': x['spectrum']} for x in disc]
                if j == 1:
                    row['multiset_injectivity_test'] = is_multiset_injective(
                        all_types, d)  # d vertices at level 1
            vertex_rows.append(row)

    return {
        'level': n,
        'degree': N,
        'order': len(dist),
        'log2_order': round(__import__('math').log2(len(dist)), 4),
        'capped': capped,
        'num_cycle_types': len(cts),
        'cycle_types': [{'type': list(t), 'count': cts[t]} for t in ct_list],
        'max_disjoint_non1_spectrum_family': full_disc,
        'pgroup_spectrum_cap_r': n,
        'pure_root_layer_witnesses': pure_rows,
        'localized_vertices': vertex_rows,
    }


def main():
    specs = [
        ('grigorchuk', build_grig(), [2, 3, 4]),
        ('basilica', build_basilica(), [2, 3, 4]),
        ('bellaterra', build_bell(), [2, 3, 4, 5, 6]),
        ('gs3', build_gs3(), [2, 3]),
    ]
    result = {'generated_note': 'exact finite-level permutation quotients',
              'families': {}}
    for name, aut, levels in specs:
        result['families'][name] = {}
        for n in levels:
            t0 = time.time()
            info = analyze_level(aut, n)
            info['seconds'] = round(time.time() - t0, 2)
            result['families'][name][n] = info
            print(name, 'n', n, 'order', info['order'],
                  'types', info['num_cycle_types'],
                  'disc', len(info['max_disjoint_non1_spectrum_family']),
                  'sec', info['seconds'], flush=True)
    out = os.path.join(ROOT, 'output', 'routeA5_group_audit.json')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w') as f:
        json.dump(result, f, indent=1)
    print('wrote', out)


if __name__ == '__main__':
    main()
