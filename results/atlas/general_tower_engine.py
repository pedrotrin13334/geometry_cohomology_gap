#!/usr/bin/env python3
"""A local-group-agnostic exact-class census for wreath towers.

A tower is a list of levels.  Each level supplies

  m          the degree of the local action,
  local_gens a generating list of permutations of range(m),
  pattern    for each local generator, 'base' (its section of the
             tower generator acts only at the base prefix) or 'all'
             (it acts at every prefix),
  class_fn   a conjugacy-class function on the local group, taking a
             permutation and m and returning a hashable label.

The tower is built by the compatible recursion

  G_i^d(u,k) = (G_i^{d-1}(u), g_i(k))            pattern 'all',
  G_i^d(u,k) = (G_i^{d-1}(u), g_i(k) if u=base else k)  'base',

and the exact invariant is the recursive wreath datum

  Inv_d(g) = ( Inv_{d-1}(top),
               sorted{ (len(c), class_fn(prod_{u in c} s_u)) } ),

where top is the induced permutation of the prefixes and s_u are the
local sections.  For any local class functions this is a conjugacy
invariant, so distinct values lower-bound the number of conjugacy
classes met by the ball.  The engine does not require the local group
to be simple or alternating.

The script runs a fixed panel of profiles: the alternating control,
the symmetric tower, mixed top-symmetric and lower-symmetric towers,
and fixed symmetric and alternating local groups.
"""

import importlib.util
import math
import sys
from collections import Counter

import numpy as np

RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
sys.argv = ['x', '4']
spec = importlib.util.spec_from_file_location(
    "altd", "alt_growing_exact_classes_d.py")
altd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(altd)
alt_gens = altd.alt_gens
cycles_of = altd.cycles_of
compose = altd.compose
alt_class = altd.local_class


def sym_gens(m):
    a = list(range(m))
    a[0], a[1] = 1, 0                      # transposition (0 1)
    b = list(range(1, m)) + [0]            # long cycle (0 1 ... m-1)
    return a, b


def sym_class(p, m):
    return tuple(sorted(len(c) for c in cycles_of(p, m)))


def alt_level(m):
    a, b = alt_gens(m)
    return dict(m=m, local_gens=[a, b], pattern=['base', 'all'],
                class_fn=alt_class, name='A%d' % m)


def sym_level(m):
    a, b = sym_gens(m)
    return dict(m=m, local_gens=[a, b], pattern=['base', 'all'],
                class_fn=sym_class, name='S%d' % m)


def build_points(levels):
    if len(levels) == 1:
        return [(k,) for k in range(levels[0]['m'])]
    sub = build_points(levels[:-1])
    m = levels[-1]['m']
    return [u + (k,) for u in sub for k in range(m)]


def build_gens(levels):
    if len(levels) == 1:
        return [list(g) for g in levels[0]['local_gens']]
    lower = build_gens(levels[:-1])
    sub_pts = build_points(levels[:-1])
    base = sub_pts[0]
    m = levels[-1]['m']
    nsub = len(sub_pts)
    out = []
    for G, g, pat in zip(lower, levels[-1]['local_gens'],
                         levels[-1]['pattern']):
        P = [0] * (nsub * m)
        for ui, u in enumerate(sub_pts):
            if pat == 'base':
                sec = g if u == base else list(range(m))
            else:
                sec = g
            for k in range(m):
                P[ui * m + k] = G[ui] * m + sec[k]
        out.append(P)
    return out


def exact_inv(g, levels):
    if len(levels) == 1:
        return levels[0]['class_fn'](list(g), levels[0]['m'])
    m = levels[-1]['m']
    nsub = len(g) // m
    top = [g[u * m] // m for u in range(nsub)]
    secs = []
    for u in range(nsub):
        b = u * m
        blk = top[u]
        secs.append([g[b + k] - blk * m for k in range(m)])
    data = []
    for cyc in cycles_of(top, nsub):
        prod = list(range(m))
        for u in cyc:
            prod = compose(secs[u], prod)
        data.append((len(cyc), levels[-1]['class_fn'](prod, m)))
    data.sort()
    return (exact_inv(top, levels[:-1]), tuple(data))


def census(levels, RMAX):
    gens0 = build_gens(levels)
    N = len(gens0[0])
    gens = [np.array(g, dtype=np.uint32) for g in gens0]
    gens += [np.argsort(g).astype(np.uint32) for g in gens0]
    ident = np.arange(N, dtype=np.uint32)
    seen = {ident.tobytes()}
    front = [ident]
    counts = Counter({exact_inv(ident, levels): 1})
    rows = []
    for R in range(1, RMAX + 1):
        nxt = []
        for x in front:
            for g in gens:
                y = x[g]
                key = y.tobytes()
                if key in seen:
                    continue
                seen.add(key)
                nxt.append(y)
                counts[exact_inv(y, levels)] += 1
        front = nxt
        sizes = sorted(counts.values())
        rows.append((R, len(seen), len(counts), sizes[-1],
                     sizes[len(sizes) // 2]))
        if not nxt:
            break
    return N, rows


def run(tag, levels):
    N, rows = census(levels, RMAX)
    names = '-'.join(l['name'] for l in levels)
    print("%s [%s] points %d" % (tag, names, N), flush=True)
    for R, ball, inv, mx, med in rows:
        rate = math.log(inv) / R if inv > 1 else 0.0
        print("  R=%d ball=%d inv=%d maxfiber=%d medfiber=%d rate=%.3f"
              % (R, ball, inv, mx, med, rate), flush=True)
    print(flush=True)


def main():
    run("alt-4", [alt_level(m) for m in (5, 6, 7, 8)])
    run("sym-4", [sym_level(m) for m in (5, 6, 7, 8)])
    run("top-sym", [sym_level(5), alt_level(6), alt_level(7), alt_level(8)])
    run("low-sym", [alt_level(5), sym_level(6), sym_level(7), sym_level(8)])
    run("alt-fixed", [alt_level(5)] * 4)
    run("sym-fixed", [sym_level(5)] * 4)


if __name__ == "__main__":
    main()
