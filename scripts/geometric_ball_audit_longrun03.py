#!/usr/bin/env python3
"""Geometric ball audit for longrun_03: word-ball isoperimetry and
conjugation-orbital expansion on the level-3 Cayley graph.

Records for R=1..Rmax:
  ball size/growth, Cayley edge boundary and vertex boundary fractions,
  conjugation saturation Sat_1(B_R) (conjugates by generators) and its
  containment in B_{R+2}, and the fraction of conjugation-generator edges
  leaving B_R inside the conjugacy-class orbital graph.
"""
import json, math, os, sys, time, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from random_walk_class_audit import build_group, class_ids
OUT = os.path.join(ROOT, 'output')


def main():
    t0 = time.time()
    entries, uniq = collect_tables()
    u = [x for x in uniq if x['hash'].startswith('d7a1e5a3')][0]
    trans, out, A = u['trans'], u['out'], u['A']
    elems, idx, gen_set = build_group(trans, out, A)
    order = len(elems)
    cid, nclasses = class_ids(elems, idx, gen_set)
    inv_gens = [ir.inv_perm(g) for g in gen_set]
    ident = tuple(range(A ** 3))
    ident_i = idx[ident]

    # Balls up to Rmax; symmetric generator set.
    Rmax = 10
    balls = {0: {ident_i}}
    frontier = [ident_i]
    for R in range(1, Rmax + 1):
        nxt = []
        cur = set(frontier)
        for xi in frontier:
            x = elems[xi]
            for s in gen_set:
                y = ir.compose(s, x)
                yi = idx[y]
                if yi not in balls[R - 1] and yi not in cur:
                    cur.add(yi)
                    nxt.append(yi)
        balls[R] = balls[R - 1] | set(nxt)
        frontier = nxt
        if not frontier:
            break

    rows = []
    for R in sorted(balls):
        if R < 1:
            continue
        B = balls[R]
        size = len(B)
        # Cayley directed boundary and vertex boundary
        boundary_directed = 0
        vertex_boundary = set()
        for xi in B:
            x = elems[xi]
            for s in gen_set:
                y = ir.compose(s, x)
                yi = idx[y]
                if yi not in B:
                    boundary_directed += 1
                    vertex_boundary.add(yi)
        # Conjugation saturation by one generator step
        sat = set(B)
        conj_inside = 0
        conj_total = 0
        for xi in B:
            x = elems[xi]
            for s, si in zip(gen_set, inv_gens):
                y = ir.compose(ir.compose(s, x), si)
                yi = idx[y]
                conj_total += 1
                if yi in B:
                    conj_inside += 1
                else:
                    sat.add(yi)
        # containment test in B_{R+2} if available
        contained = None
        if R + 2 in balls:
            contained = sat.issubset(balls[R + 2])
        rows.append({
            'R': R,
            'ball_size': size,
            'saturation_G': size / order,
            'growth_from_prev': (size / len(balls[R - 1])) if R > 1 else None,
            'cayley_edge_boundary_directed': boundary_directed,
            'cayley_vertex_boundary': len(vertex_boundary),
            'cayley_edge_boundary_fraction': boundary_directed / (len(gen_set) * size),
            'cayley_vertex_boundary_fraction': len(vertex_boundary) / size,
            'conj_saturation_size': len(sat),
            'conj_saturation_growth_over_ball': len(sat) / size,
            'conj_edges_total_from_ball': conj_total,
            'conj_edges_inside_ball': conj_inside,
            'conj_inside_fraction': conj_inside / conj_total,
            'sat_subset_B_Rplus2': contained,
            'classes_met': len({cid[xi] for xi in B}),
        })

    # Conjugacy-class sizes and ball intersection summary at max R.
    maxR = max(balls)
    B = balls[maxR]
    cls_sizes = collections.Counter(cid)
    ball_inter = collections.Counter(cid[xi] for xi in B)
    cls_summary = [
        {'class_id': int(c), 'total_size': int(cls_sizes[c]), 'ball_inter': int(ball_inter.get(c, 0)),
         'ball_fraction_of_class': ball_inter.get(c, 0) / cls_sizes[c]}
        for c in sorted(ball_inter)
    ]
    result = {
        'status': 'OK',
        'elapsed_seconds': round(time.time() - t0, 2),
        'order': order,
        'num_classes_total': nclasses,
        'max_R_computed': maxR,
        'rows': rows,
        'ball_intersection_at_maxR': cls_summary,
    }
    json.dump(result, open(os.path.join(OUT, 'geometric_ball_audit_longrun03.json'), 'w'), indent=1)
    for r in rows:
        print(r)
    print('wrote geometric_ball_audit_longrun03.json')


if __name__ == '__main__':
    main()
