#!/usr/bin/env python3
"""Route A7 localized-type scaling audit (light jobs + recorded extended).

Computes, by exact finite quotient BFS (byte permutations, C-level
translate composition), for the branch families:
  - ball-image sizes |B_R(G_n)|;
  - localized local cycle-type supply t_{v,R,n} per vertex/depth;
  - minimal fpf-localized word lengths per depth.

Only four small jobs are run here (cap <= 18000 states total per job)
to keep CPU usage light.  Larger exploratory exact BFS rows that were
recorded in this Route A7 session are included separately under
`recorded_extended_exploration` and are not recomputed by this script.

Writes output/routeA7_scaling.json.
"""
import json
import os
import time
from collections import defaultdict

from routeA5_common import (build_grig, build_basilica, build_bell, build_gs3)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def invert_bytes(p, N):
    r = bytearray(N)
    for i in range(N):
        r[p[i]] = i
    return bytes(r)


def make_byte_generators(aut, n):
    """Distinct generator permutations and inverses as bytes (N<=256),
    plus 256-byte translation tables for compose(g, x)=x.translate(tbl)."""
    N = aut.d ** n
    assert N <= 256, 'byte permutation representation requires N<=256'
    raw = [bytes(aut.level_perm(s, n)) for s in range(len(aut.recs))]
    gens = []
    seen = set()
    for p in raw:
        if p not in seen:
            seen.add(p)
            gens.append(p)
    for p in list(gens):
        q = invert_bytes(p, N)
        if q not in seen:
            seen.add(q)
            gens.append(q)
    tables = []
    for g in gens:
        t = bytearray(range(256))
        t[:N] = g
        tables.append(bytes(t))
    return gens, tables


def common_prefix_depth(lo, hi, d, n):
    if d == 2:
        return min(n - 1, n - (lo ^ hi).bit_length())
    ell = 0
    for j in range(1, n):
        Q = d ** (n - j)
        if lo // Q == hi // Q:
            ell = j
        else:
            break
    return min(ell, n - 1)


def induced_cycle_type_interval(p, start, length):
    seen = bytearray(length)
    out = []
    for i in range(length):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = 1
                j = p[start + j] - start
                l += 1
            out.append(l)
    out.sort()
    return tuple(out)


def localized_type_audit(name, aut, n, maxR, cap):
    d = aut.d
    N = d ** n
    gens, tables = make_byte_generators(aut, n)
    ident = bytes(range(N))
    types = defaultdict(dict)  # (depth, vertex) -> {local ct: min length}
    visited = {ident}
    frontier = {ident}
    rows = []
    t0 = time.time()
    capped = False
    sample_Rs = {1, 4, 8, 10, 12, 14, 16, maxR}
    for R in range(1, maxR + 1):
        nf = set()
        new = []
        for x in frontier:
            for tbl in tables:
                y = x.translate(tbl)
                if y not in visited:
                    if len(visited) >= cap:
                        capped = True
                        break
                    visited.add(y)
                    nf.add(y)
                    new.append(y)
            if capped:
                break
        if capped:
            break
        frontier = nf
        for p in new:
            lo = -1
            hi = -1
            for i in range(N):
                if p[i] != i:
                    if lo < 0:
                        lo = i
                    hi = i
            if lo < 0:
                continue
            ell = common_prefix_depth(lo, hi, d, n)
            for j in range(1, ell + 1):
                length = d ** (n - j)
                v = lo // length
                start = v * length
                ct = induced_cycle_type_interval(p, start, length)
                key = (j, v)
                if ct not in types[key]:
                    types[key][ct] = R
        if R in sample_Rs:
            bydepth = {}
            fpfmin = {}
            max_t1 = 0
            for (j, v), mp in types.items():
                bydepth[str(j)] = max(bydepth.get(str(j), 0), len(mp))
                if j == 1:
                    max_t1 = max(max_t1, len(mp))
                for ct, L in mp.items():
                    if all(l != 1 for l in ct):
                        fpfmin[str(j)] = min(fpfmin.get(str(j), 10 ** 9), L)
            rows.append({
                'R': R, 'ball_image': len(visited),
                'max_types_by_depth': bydepth,
                'max_depth1_types': max_t1,
                'fpf_min_len_by_depth': fpfmin,
            })
        if not frontier:
            break

    # detail of the largest depth-1 localized type set
    detail = []
    if any(j == 1 for (j, v) in types):
        best_key = max(((j, v) for (j, v) in types if j == 1),
                       key=lambda k: (len(types[k]), k))
        j0, v0 = best_key
        mp = types[best_key]
        for ct, L in sorted(mp.items(), key=lambda kv: (kv[1], kv[0])):
            detail.append({
                'min_len': L,
                'fpf': all(l != 1 for l in ct),
                'cycle_type_summary': {
                    'num_cycles': len(ct),
                    'max_cycle': max(ct),
                    'num_fixed': sum(1 for l in ct if l == 1),
                },
            })
        detail_key = {'depth': j0, 'vertex': str(v0),
                      'num_types': len(mp)}
    else:
        detail_key = None

    return {
        'level': n, 'degree': N, 'maxR': maxR, 'cap': cap,
        'capped': capped,
        'ball_image_at_stop': len(visited),
        'rows': rows,
        'best_depth1_vertex': detail_key,
        'best_depth1_types_detail': detail,
        'seconds': round(time.time() - t0, 2),
    }


def main():
    result = {
        'label': 'COMPUTATIONAL (exact finite-level quotient BFS)',
        'light_jobs': {},
        'recorded_extended_exploration': {},
        'notes': [
            'Localized means the level-n permutation fixes all leaves '
            'outside L_n(v) for a vertex v at depth j; the local type is '
            'the induced cycle type on L_n(v).',
            'Rows are ball-image qBFS rows in G_n, not word balls in G.',
            'Target-level refinement is not stable at fixed R; counts '
            'depend on n and must not be extrapolated blindly.',
        ],
    }

    light_jobs = [
        ('grigorchuk', build_grig(), 6, 16, 10000),
        ('basilica', build_basilica(), 5, 10, 16000),
        ('gs3', build_gs3(), 4, 12, 18000),
        ('bellaterra', build_bell(), 6, 14, 9000),
    ]
    for name, aut, n, maxR, cap in light_jobs:
        info = localized_type_audit(name, aut, n, maxR, cap)
        result['light_jobs'][name + '_n' + str(n)] = info
        last = info['rows'][-1] if info['rows'] else {}
        print(name, 'n', n, 'stopR', last.get('R'),
              'ball', info['ball_image_at_stop'],
              'depth1_t', last.get('max_depth1_types'),
              'capped', info['capped'],
              'sec', info['seconds'], flush=True)

    # Exact BFS rows recorded earlier in this session (larger radii/levels;
    # not recomputed by this light script).  Schema is the same summary.
    result['recorded_extended_exploration'] = {
        'grigorchuk_n5': {
            'level': 5, 'rows': [
                {'R': 1, 'ball_image': 5, 'max_depth1_types': 1},
                {'R': 4, 'ball_image': 40, 'max_depth1_types': 1},
                {'R': 8, 'ball_image': 271, 'max_depth1_types': 2},
                {'R': 12, 'ball_image': 1487, 'max_depth1_types': 2},
                {'R': 16, 'ball_image': 7191, 'max_depth1_types': 6},
                {'R': 18, 'ball_image': 14973, 'max_depth1_types': 6},
                {'R': 20, 'ball_image': 30446, 'max_depth1_types': 6},
                {'R': 22, 'ball_image': 59700, 'max_depth1_types': 6},
                {'R': 24, 'ball_image': 113785, 'max_depth1_types': 8},
            ],
            'max_types_by_depth_at_R24': {'1': 8, '2': 1},
            'fpf_min_depth1': 8,
        },
        'grigorchuk_n6': {
            'level': 6, 'rows': [
                {'R': 1, 'ball_image': 5, 'max_depth1_types': 1},
                {'R': 4, 'ball_image': 40, 'max_depth1_types': 1},
                {'R': 8, 'ball_image': 271, 'max_depth1_types': 2},
                {'R': 12, 'ball_image': 1487, 'max_depth1_types': 2},
                {'R': 16, 'ball_image': 7213, 'max_depth1_types': 7},
                {'R': 18, 'ball_image': 15303, 'max_depth1_types': 7},
                {'R': 20, 'ball_image': 31949, 'max_depth1_types': 7},
                {'R': 22, 'ball_image': 65527, 'max_depth1_types': 7},
                {'R': 24, 'ball_image': 132748, 'max_depth1_types': 10},
            ],
            'max_types_by_depth_at_R24': {'1': 10, '2': 1},
            'fpf_min_depth1': 8,
            'localized_elements_depth1_vertex0_at_R24': 218,
            'depth1_type_min_lengths': [1, 8, 16, 16, 16, 16, 16, 24, 24, 24],
        },
        'grigorchuk_n7': {
            'level': 7, 'rows': [
                {'R': 16, 'ball_image': 7213, 'max_depth1_types': 7},
                {'R': 18, 'ball_image': 15303, 'max_depth1_types': 7},
                {'R': 20, 'ball_image': 31949, 'max_depth1_types': 7},
                {'R': 22, 'ball_image': 65527, 'max_depth1_types': 7},
                {'R': 24, 'ball_image': 132748, 'max_depth1_types': 10},
            ],
            'max_types_by_depth_at_R24': {'1': 10, '2': 1},
            'fpf_min_depth1': 8,
        },
        'basilica_n5': {
            'level': 5, 'rows': [
                {'R': 1, 'ball_image': 5, 'max_depth1_types': 1},
                {'R': 2, 'ball_image': 16, 'max_depth1_types': 2},
                {'R': 4, 'ball_image': 119, 'max_depth1_types': 2},
                {'R': 6, 'ball_image': 679, 'max_depth1_types': 3},
                {'R': 8, 'ball_image': 3315, 'max_depth1_types': 3},
                {'R': 10, 'ball_image': 13519, 'max_depth1_types': 4},
                {'R': 12, 'ball_image': 47733, 'max_depth1_types': 7},
                {'R': 13, 'ball_image': 85415, 'max_depth1_types': 7},
                {'R': 14, 'ball_image': 147771, 'max_depth1_types': 8},
            ],
            'max_types_by_depth_at_R14': {'1': 8, '2': 2, '3': 1},
            'fpf_min_len_by_depth': {'1': 1, '2': 8, '3': 12},
            'depth1_type_min_lengths_vertex1':
                [1, 2, 6, 10, 11, 12, 12, 14],
            'localized_elements_depth1_vertex0_at_R14': 416,
        },
        'basilica_n6': {
            'level': 6, 'rows': [
                {'R': 8, 'ball_image': 6623, 'max_depth1_types': 8},
                {'R': 10, 'ball_image': 37439, 'max_depth1_types': 10},
                {'R': 12, 'ball_image': 194451, 'max_depth1_types': 14},
            ],
            'max_types_by_depth_at_R12': {'1': 14, '2': 2, '3': 1},
            'fpf_min_len_by_depth': {'1': 1, '2': 8, '3': 12},
            'localized_elements_depth1_vertex0_at_R12': 795,
        },
        'gs3_n4': {
            'level': 4, 'rows': [
                {'R': 8, 'ball_image': 1021, 'max_depth1_types': 0},
                {'R': 10, 'ball_image': 4061, 'max_depth1_types': 0},
                {'R': 12, 'ball_image': 15997, 'max_depth1_types': 1},
                {'R': 14, 'ball_image': 61117, 'max_depth1_types': 1},
                {'R': 16, 'ball_image': 226795, 'max_depth1_types': 1},
            ],
            'fpf_min_len_by_depth': {'1': 12},
        },
        'gs3_n5': {
            'level': 5, 'rows': [
                {'R': 8, 'ball_image': 1021, 'max_depth1_types': 0},
                {'R': 10, 'ball_image': 4061, 'max_depth1_types': 0},
                {'R': 12, 'ball_image': 16013, 'max_depth1_types': 1},
                {'R': 13, 'ball_image': 31485, 'max_depth1_types': 1},
                {'R': 14, 'ball_image': 61565, 'max_depth1_types': 1},
            ],
            'fpf_min_len_by_depth': {'1': 12},
        },
        'bellaterra_n5': {
            'level': 5, 'rows': [
                {'R': 8, 'ball_image': 458, 'max_depth1_types': 0},
                {'R': 10, 'ball_image': 896, 'max_depth1_types': 3},
                {'R': 12, 'ball_image': 1023, 'max_depth1_types': 3},
                {'R': 14, 'ball_image': 1024, 'max_depth1_types': 3},
            ],
            'fpf_min_len_by_depth': {'1': 10},
            'saturated': True,
        },
        'bellaterra_n6': {
            'level': 6, 'rows': [
                {'R': 8, 'ball_image': 731, 'max_depth1_types': 0},
                {'R': 10, 'ball_image': 2615, 'max_depth1_types': 1},
                {'R': 12, 'ball_image': 6232, 'max_depth1_types': 1},
                {'R': 14, 'ball_image': 8051, 'max_depth1_types': 3},
                {'R': 16, 'ball_image': 8192, 'max_depth1_types': 3},
            ],
            'fpf_min_len_by_depth': {'1': 10},
            'saturated': True,
        },
        'bellaterra_n7': {
            'level': 7, 'rows': [
                {'R': 8, 'ball_image': 766, 'max_depth1_types': 0},
                {'R': 10, 'ball_image': 3070, 'max_depth1_types': 0},
                {'R': 12, 'ball_image': 11163, 'max_depth1_types': 0},
                {'R': 14, 'ball_image': 33747, 'max_depth1_types': 1},
                {'R': 15, 'ball_image': 48617, 'max_depth1_types': 1},
            ],
            'fpf_min_len_by_depth': {'1': 14},
        },
    }

    path = os.path.join(ROOT, 'output', 'routeA7_scaling.json')
    with open(path, 'w') as f:
        json.dump(result, f, indent=1)
    print('wrote', path)


if __name__ == '__main__':
    main()
