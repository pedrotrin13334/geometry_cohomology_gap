#!/usr/bin/env python3
"""Route A5 ball BFS audit on branch families.

Computes:
  A. ball cycle-type counts tau_n(B_R) across levels/radii (level
     saturation and ball-local type growth);
  B. minimal word lengths for level-n localized fixed-point-free elements
     at vertices of each depth (RA23 hypothesis witnesses);
  C. GS3 level-6 R<=8 validation against atlas (ball 1021 / types 19 at R8).
Writes output/routeA5_ball_audit.json.
"""
import json, os, time, itertools
from collections import defaultdict
from routeA5_common import (
    build_grig, build_bell, build_basilica, build_gs3,
    compose, cycle_type, vertex_leaf_set,
)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ball_type_counts(aut, level, maxR, cap=250000):
    gens = aut.generator_perms(level)
    N = aut.d ** level
    ident = tuple(range(N))
    seen = {ident}
    frontier = {ident}
    rows = [{'R': 0, 'ball': 1, 'types': 1}]
    capped = False
    for r in range(1, maxR + 1):
        nf = set()
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in seen:
                    if len(seen) >= cap:
                        capped = True
                        return rows, capped
                    seen.add(y)
                    nf.add(y)
        frontier = nf
        types = {cycle_type(p) for p in seen}
        rows.append({'R': r, 'ball': len(seen), 'types': len(types)})
        if not frontier:
            break
    return rows, capped


def leaf_masks(d, n):
    masks = {}
    for j in range(1, n):
        for prefix in itertools.product(range(d), repeat=j):
            leaf = vertex_leaf_set(prefix, d, n)
            m = 0
            for x in leaf:
                m |= (1 << x)
            masks[m] = (j, ''.join(map(str, prefix)))
    return masks


def localized_fpf_bfs(aut, n, maxR, cap=250000):
    gens = aut.generator_perms(n)
    N = aut.d ** n
    masks = leaf_masks(aut.d, n)
    ident = tuple(range(N))
    seen = {ident: 0}
    frontier = {ident}
    best = {}  # (depth) -> {vertex: minlen}
    capped = False
    for r in range(1, maxR + 1):
        nf = set()
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in seen:
                    if len(seen) >= cap:
                        capped = True
                        break
                    seen[y] = r
                    nf.add(y)
            if capped:
                break
        if capped:
            break
        frontier = nf
        for y in frontier:
            m = 0
            for i in range(N):
                if y[i] != i:
                    m |= (1 << i)
            if m in masks:
                j, v = masks[m]
                best.setdefault(j, {})
                if v not in best[j]:
                    best[j][v] = r
        if not frontier:
            break
    summary = {}
    for j, dct in sorted(best.items()):
        summary[str(j)] = {
            'num_vertices_witnessed': len(dct),
            'min_len': min(dct.values()),
            'witness_min_vertex': min(dct.items(), key=lambda kv: kv[1])[0],
            'min_len_by_vertex_sample': dict(
                list(sorted(dct.items(), key=lambda kv: (kv[1], kv[0]))[:8])),
        }
    return {
        'level': n, 'maxR': maxR, 'ball_size_at_maxR': len(seen),
        'capped': capped, 'fpf_localized_by_depth': summary,
    }


def main():
    result = {'ball_type_counts': {}, 'localized_fpf_bfs': {},
              'gs3_level6_atlas_validation': {}}
    ball_jobs = [
        ('grigorchuk', build_grig(), [2, 3, 4, 5, 6], 10),
        ('basilica', build_basilica(), [2, 3, 4, 5], 10),
        ('bellaterra', build_bell(), [2, 3, 4, 5, 6, 7], 10),
        ('gs3', build_gs3(), [2, 3, 4, 5], 8),
    ]
    for name, aut, levels, maxR in ball_jobs:
        result['ball_type_counts'][name] = {}
        for n in levels:
            t0 = time.time()
            rows, capped = ball_type_counts(aut, n, maxR)
            result['ball_type_counts'][name][str(n)] = {
                'rows': rows, 'capped': capped,
                'seconds': round(time.time() - t0, 2),
            }
            print('ball counts', name, 'n', n, 'R', rows[-1]['R'],
                  'ball', rows[-1]['ball'], 'types', rows[-1]['types'],
                  'capped', capped, flush=True)

    # GS3 level 6 validation (matches atlas named_gs3_l6 exactly at R<=8)
    rows, capped = ball_type_counts(build_gs3(), 6, 8, cap=200000)
    result['gs3_level6_atlas_validation'] = {
        'rows': rows, 'capped': capped,
        'atlas_named_gs3_l6_R8_ball': 1021,
        'atlas_named_gs3_l6_R8_types': 19,
        'matches_atlas': (rows[-1]['ball'] == 1021 and
                          rows[-1]['types'] == 19),
    }
    print('gs3 n6 validation', rows[-1], result['gs3_level6_atlas_validation'])

    fpf_jobs = [
        ('grigorchuk_n5', build_grig(), 5, 12),
        ('grigorchuk_n6', build_grig(), 6, 12),
        ('basilica_n5', build_basilica(), 5, 13),
        ('bellaterra_n6', build_bell(), 6, 13),
        ('bellaterra_n7', build_bell(), 7, 12),
        ('gs3_n4', build_gs3(), 4, 11),
    ]
    for label, aut, n, maxR in fpf_jobs:
        t0 = time.time()
        info = localized_fpf_bfs(aut, n, maxR)
        info['seconds'] = round(time.time() - t0, 2)
        result['localized_fpf_bfs'][label] = info
        print('fpf', label, 'ball', info['ball_size_at_maxR'],
              'depths', list(info['fpf_localized_by_depth'].keys()),
              'sec', info['seconds'], flush=True)

    out = os.path.join(ROOT, 'output', 'routeA5_ball_audit.json')
    with open(out, 'w') as f:
        json.dump(result, f, indent=1)
    print('wrote', out)


if __name__ == '__main__':
    main()
