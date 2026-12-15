#!/usr/bin/env python3
"""Short conjugators of the W_2 ball fibers.

Builds the W_2 ball to radius 10 with exact distances.  For sampled
fiber representatives at radius 5, scans the radius-10 ball for
conjugators x with x g x^{-1} in the radius-5 ball.  Reports the
distinct conjugates (the fiber), the number of conjugators, the
conjugator length distribution, and the number of conjugators per
conjugate (the centralizer ball intersection of the coset).
"""

import importlib.util
import sys
from collections import Counter, defaultdict

import numpy as np

sys.argv = ['x', '2']
spec = importlib.util.spec_from_file_location(
    "altd", "alt_growing_exact_classes_d.py")
altd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(altd)

X, Y = altd.build_gens(2)
N = len(X)
gens = [np.array(X, dtype=np.uint32), np.array(Y, dtype=np.uint32)]
gens += [np.argsort(g).astype(np.uint32) for g in gens]

ident = np.arange(N, dtype=np.uint32)
dist = {ident.tobytes(): 0}
front = [ident]
for R in range(1, 11):
    nxt = []
    for x in front:
        for g in gens:
            y = x[g]
            k = y.tobytes()
            if k not in dist:
                dist[k] = R
                nxt.append(y)
    front = nxt
print("radius-10 ball", len(dist), flush=True)

elems5 = [np.frombuffer(k, dtype=np.uint32) for k in dist if dist[k] <= 5]
fib = defaultdict(list)
for p in elems5:
    fib[altd.exact_invariant(list(p))].append(p)
sizes = sorted(((len(v), k) for k, v in fib.items()), reverse=True)
print("R=5 ball", len(elems5), "fibers", len(fib),
      "sizes", [s for s, _ in sizes], flush=True)

samples = [
    ('max %d' % sizes[0][0], fib[sizes[0][1]][0]),
    ('median %d' % sizes[len(sizes) // 2][0], fib[sizes[len(sizes) // 2][1]][0]),
    ('small %d' % sizes[-2][0], fib[sizes[-2][1]][0]),
]
keys = list(dist.keys())
for name, g in samples:
    garr = np.asarray(g, dtype=np.uint32)
    pery = Counter()
    lens = Counter()
    tot = 0
    for k in keys:
        x = np.frombuffer(k, dtype=np.uint32)
        xinv = np.argsort(x).astype(np.uint32)
        y = x[garr[xinv]]
        d = dist.get(y.tobytes())
        if d is not None and d <= 5:
            pery[y.tobytes()] += 1
            lens[dist[k]] += 1
            tot += 1
    print(name, "distinct conjugates", len(pery), "conjugators", tot,
          flush=True)
    print("  per-conjugate", dict(sorted(Counter(pery.values()).items())),
          flush=True)
    print("  conjugator lengths", dict(sorted(lens.items())), flush=True)
