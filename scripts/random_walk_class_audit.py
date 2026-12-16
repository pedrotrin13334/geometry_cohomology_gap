#!/usr/bin/env python3
"""Random-walk endpoint entropy / collision / commuting-graph audit.

For selected exact atlas examples, constructs the level-3 permutation group G,
conjugacy classes, the lazy symmetric random walk on the generator states
(identity + generators + inverses), and measures:
  H(X_R), H(Y_R) for Y=conjugacy class,
  element collision sum p^2, conjugacy-class collision sum q_C^2,
  support and class support at R=1..8,
  and a sampled commuting-graph edge density on the R=8 support.

This is a diagnostic audit only; it does not write the atlas.
"""
import argparse, json, math, os, sys, time
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables

OUT = os.path.join(ROOT, 'output')


def build_group(trans, out, A, m=3, order_cap=60000):
    S = len(trans)
    perms = [ir.level_perm(trans, out, s, m, A) for s in range(S)]
    ident = tuple(range(A ** m))
    seen = {ident}
    elems = [ident]
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for s in perms:
                x = ir.compose(s, g)
                if x not in seen:
                    seen.add(x)
                    elems.append(x)
                    nxt.append(x)
                    if len(elems) > order_cap:
                        return None
        frontier = nxt
    order = len(elems)
    idx = {g: i for i, g in enumerate(elems)}
    gens = []
    for p in perms:
        gens.append(p)
        gens.append(ir.inv_perm(p))
    # deduplicate generator set
    uniq = []
    seen_g = set()
    for g in gens:
        if g not in seen_g:
            seen_g.add(g)
            uniq.append(g)
    return elems, idx, uniq


def class_ids(elems, idx, gen_set):
    order = len(elems)
    par = list(range(order))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            par[rb] = ra

    inv_gens = [ir.inv_perm(g) for g in gen_set]
    # conjugation x -> g x g^{-1}
    for gi, g in enumerate(elems):
        for s, si in zip(gen_set, inv_gens):
            y = ir.compose(ir.compose(s, g), si)
            union(gi, idx[y])
    cid = [find(i) for i in range(order)]
    # renumber contiguously
    mp = {}
    cid2 = []
    for c in cid:
        if c not in mp:
            mp[c] = len(mp)
        cid2.append(mp[c])
    return np.asarray(cid2, dtype=np.int64), len(mp)


def run_example(trans, out, A, Rmax=8, sample_pairs=4000, seed=12345):
    res = build_group(trans, out, A)
    if res is None:
        return {'status': 'ORDER_BOUND'}
    elems, idx, gen_set = res
    order = len(elems)
    cid, nclasses = class_ids(elems, idx, gen_set)
    ident = tuple(range(A ** 3))
    ident_i = idx[ident]

    # Steps: lazy symmetric = identity + generators + inverses.
    lazy_steps = [ident] + gen_set
    # Non-lazy symmetric = generators + inverses (already symmetric set).
    nonlazy_steps = gen_set

    def make_maps(steps):
        maps = []
        for s in steps:
            arr = np.empty(order, dtype=np.int64)
            for i, g in enumerate(elems):
                arr[i] = idx[ir.compose(s, g)]
            maps.append(arr)
        return maps

    lazy_maps = make_maps(lazy_steps)
    nonlazy_maps = make_maps(nonlazy_steps)

    def evolve(maps, Rmax):
        p = np.zeros(order, dtype=np.float64)
        p[ident_i] = 1.0
        prob_step = 1.0 / len(maps)
        rows = []
        for R in range(1, Rmax + 1):
            pn = np.zeros(order, dtype=np.float64)
            for arr in maps:
                pn[arr] += p * prob_step
            p = pn
            nz = p > 0.0
            H_X = -float(np.sum(p[nz] * np.log(p[nz])))
            q = np.bincount(cid, weights=p, minlength=nclasses)
            nzq = q > 0.0
            H_Y = -float(np.sum(q[nzq] * np.log(q[nzq])))
            P2_elem = float(np.sum(p * p))
            P2_conj = float(np.sum(q * q))
            rows.append({
                'R': R,
                'support': int(np.count_nonzero(nz)),
                'E_cl_support': int(np.count_nonzero(nzq)),
                'H_X': H_X,
                'H_Y': H_Y,
                'H_X_given_Y': H_X - H_Y,
                'P2_elem': P2_elem,
                'P2_conj': P2_conj,
                'log1_over_P2_conj': -math.log(P2_conj) if P2_conj > 0 else None,
                'hY_over_R': H_Y / R,
                'H_X_ge_log17': H_X >= math.log(17),
                'H_Y_ge_log17': H_Y >= math.log(17),
                'max_class_mass': float(np.max(q)),
            })
        return p, rows

    p_lazy, rows_lazy = evolve(lazy_maps, Rmax)
    p_nl, rows_nl = evolve(nonlazy_maps, Rmax)

    # Commuting graph edge probability inside the R=Rmax lazy support
    # (uniform pair sample from support).
    supp = np.flatnonzero(p_lazy > 0.0)
    rng = np.random.default_rng(seed)
    nsamp = min(sample_pairs, len(supp) * len(supp))
    if len(supp) > 0:
        ai = rng.integers(0, len(supp), size=nsamp)
        bi = rng.integers(0, len(supp), size=nsamp)
        comm = 0
        for a, b in zip(ai, bi):
            x = elems[int(supp[a])]
            y = elems[int(supp[b])]
            if ir.compose(x, y) == ir.compose(y, x):
                comm += 1
        comm_prob = comm / nsamp if nsamp else None
    else:
        comm_prob = None

    return {
        'status': 'OK',
        'order': order,
        'num_classes_total': nclasses,
        'num_symmetric_generators': len(gen_set),
        'lazy_step_count': len(lazy_steps),
        'rows_lazy': rows_lazy,
        'rows_nonlazy': rows_nl,
        'commuting_prob_ball_sample': comm_prob,
        'commuting_sample_size': int(nsamp),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--names', nargs='*', default=['longrun_03_d7a1e5a3'])
    ap.add_argument('--all-stage1-unsat', action='store_true')
    ap.add_argument('--out', default=os.path.join(OUT, 'random_walk_class_audit.json'))
    ap.add_argument('--Rmax', type=int, default=8)
    args = ap.parse_args()

    t0 = time.time()
    audit = json.load(open(os.path.join(OUT, 'ball_intersection_audit.json')))
    recs = audit['records']
    uns = [r for r in recs if r['stage1'] and r['saturation'] < 0.5]
    if args.all_stage1_unsat:
        names = [r['name'] for r in uns]
    else:
        names = args.names
    wanted = set(names)
    entries, uniq = collect_tables()
    byhash = {u['hash']: u for u in uniq}
    out_records = []
    for r in recs:
        if r['name'] not in wanted:
            continue
        u = byhash.get(r['hash'])
        if u is None:
            continue
        t1 = time.time()
        rr = run_example(u['trans'], u['out'], u['A'], Rmax=args.Rmax)
        rr.update({'hash': r['hash'], 'name': r['name'], 'elapsed': round(time.time() - t1, 2)})
        out_records.append(rr)
        print(r['name'], rr.get('status'), 'order', rr.get('order'),
              'lazy R8', {k: round(v, 5) if isinstance(v, float) else v
                          for k, v in rr.get('rows_lazy', [{}])[-1].items()}
              if rr.get('status') == 'OK' else '')
    out = {
        'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'elapsed_seconds': round(time.time() - t0, 2),
        'Rmax': args.Rmax,
        'records': out_records,
    }
    json.dump(out, open(args.out, 'w'), indent=1)
    print('wrote', args.out, 'elapsed', out['elapsed_seconds'])


if __name__ == '__main__':
    main()
