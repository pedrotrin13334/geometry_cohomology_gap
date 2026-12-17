#!/usr/bin/env python3
"""Checks for Lemma G3-D (elementary abelian quotient order threshold)
and exploratory small abelian-group ball sizes at radius 8."""
import itertools, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def ball_size_elems(gens, mods, R=8, cap=None):
    """Elements reachable by symmetric words length<=R in abelian product of cyclic mods."""
    d = len(mods)
    zero = tuple([0]*d)
    sym = []
    for g in gens:
        sym.append(g)
        sym.append(tuple((-g[i]) % mods[i] for i in range(d)))
    sym = list(dict.fromkeys(sym))
    seen = {zero}
    frontier = [zero]
    for _ in range(R):
        nxt = []
        for x in frontier:
            for g in sym:
                y = tuple((x[i] + g[i]) % mods[i] for i in range(d))
                if y not in seen:
                    seen.add(y); nxt.append(y)
                    if cap and len(seen) > cap:
                        return None
        frontier = nxt
    return len(seen)

def basis_ball(p, d, R=8):
    mods = [p]*d
    gens = []
    for i in range(d):
        v = [0]*d; v[i] = 1; gens.append(tuple(v))
    return ball_size_elems(gens, mods, R)

def main():
    primes = [2,3,5,7,11,13,17,19,23]
    elem = []
    for p in primes:
        d = 1
        while p**d <= 1000:
            order = p**d
            if order >= 2:
                b = basis_ball(p, d, 8)
                elem.append({'p': p, 'd': d, 'order': order, 'ball8_basis': b,
                             'order_ge17': order >= 17,
                             'passes_threshold': (order < 17) or (b >= 17)})
            d += 1
    # cyclic groups C_n with symmetric generating set subsets of standard basis elements:
    # test minimal generating sets represented by divisors (orders) for n up to 60.
    cyc = []
    for n in range(1, 61):
        gen_sets = []
        # single generator 1
        b1 = ball_size_elems([(1,)], [n], 8)
        gen_sets.append(('single', b1))
        # pairs/triples of elements generating C_n; sample all subsets of size<=3 for n<=30
        if n <= 30:
            best = b1
            best_set = (1,)
            for k in [2,3]:
                for comb in itertools.combinations(range(1, n), k):
                    # generate iff gcd(n, comb elements)=1
                    import math
                    g = n
                    for a in comb: g = math.gcd(g, a)
                    if g != 1: continue
                    gens = [(a,) for a in comb]
                    b = ball_size_elems(gens, [n], 8)
                    if b < best:
                        best = b; best_set = comb
            cyc.append({'n': n, 'single_ball': b1, 'min_ball_subsets_upto3': best,
                        'best_gens': list(best_set)})
        else:
            cyc.append({'n': n, 'single_ball': b1})
    out = {
        'elementary_abelian_basis_ball8': elem,
        'all_elem_order_ge17_ball_ge17': all(x['passes_threshold'] for x in elem),
        'cyclic_basis_and_small_subset_search': cyc,
        'cyclic_order_ge17_with_ball_le16': [x for x in cyc if x['n']>=17 and x.get('min_ball_subsets_upto3', x['single_ball']) <= 16],
    }
    path = os.path.join(ROOT, 'output', 'g3b_abelian_ball_check.json')
    json.dump(out, open(path, 'w'), indent=1)
    print('elem checks pass:', out['all_elem_order_ge17_ball_ge17'])
    print('cyclic anomalies:', out['cyclic_order_ge17_with_ball_le16'][:10])

if __name__ == '__main__':
    main()
