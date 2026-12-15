#!/usr/bin/env python3
"""Numerical test of the recursive length formula on W_2.

Decompose each ball element g = (sigma; s_0,...,s_4) at the top
level, compute the A_5 length of sigma, the A_6 lengths of the
sections, the addressing distances to the five blocks, and compare
the combination with the actual tower length.
"""

import importlib.util
import sys
from collections import defaultdict

import numpy as np

sys.argv = ['x', '2']
spec = importlib.util.spec_from_file_location(
    "altd", "alt_growing_exact_classes_d.py")
altd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(altd)


def cayley(gens, n):
    ident = tuple(range(n))
    d = {ident: 0}
    front = [ident]
    gs = [tuple(g) for g in gens] + [tuple(np.argsort(g).tolist()) for g in gens]
    while front:
        nxt = []
        for x in front:
            for g in gs:
                y = tuple(g[x[i]] for i in range(n))
                if y not in d:
                    d[y] = d[x] + 1
                    nxt.append(y)
        front = nxt
    return d


a5, b5 = altd.alt_gens(5)
a6, b6 = altd.alt_gens(6)
d5 = cayley([a5, b5], 5)
d6 = cayley([a6, b6], 6)

# addressing distances on the five A_5 points
addr = {0: 0}
front = [0]
gs5 = [a5, b5, np.argsort(a5).tolist(), np.argsort(b5).tolist()]
while front:
    nxt = []
    for x in front:
        for g in gs5:
            y = int(g[x])
            if y not in addr:
                addr[y] = addr[x] + 1
                nxt.append(y)
    front = nxt
print("addressing distances", dict(sorted(addr.items())))

X, Y = altd.build_gens(2)
N = len(X)
gens = [np.array(X, dtype=np.uint32), np.array(Y, dtype=np.uint32)]
gens += [np.argsort(g).astype(np.uint32) for g in gens]
ident = np.arange(N, dtype=np.uint32)
dist = {ident.tobytes(): 0}
front = [ident]
for R in range(1, 9):
    nxt = []
    for x in front:
        for g in gens:
            y = x[g]
            k = y.tobytes()
            if k not in dist:
                dist[k] = R
                nxt.append(y)
    front = nxt
print("radius-8 ball", len(dist), flush=True)

rows = []
for k, R in dist.items():
    p = np.frombuffer(k, dtype=np.uint32).tolist()
    top = [p[u * 6] // 6 for u in range(5)]
    secs = [[p[u * 6 + j] - top[u] * 6 for j in range(6)] for u in range(5)]
    ltop = d5.get(tuple(top))
    lsecs = [d6.get(tuple(s)) for s in secs]
    if ltop is None or any(x is None for x in lsecs):
        continue
    ssum = sum(lsecs)
    smax = max(lsecs)
    addr_sum = sum(2 * addr[u] for u in range(5))
    rows.append((R, ltop, ssum, smax, addr_sum, lsecs))

print("elements analysed", len(rows))


def corr(a, b):
    n = len(a)
    ma = sum(a) / n
    mb = sum(b) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    da = sum((x - ma) ** 2 for x in a) ** 0.5
    db = sum((y - mb) ** 2 for y in b) ** 0.5
    return num / (da * db)


R = [r[0] for r in rows]
ltop = [r[1] for r in rows]
ssum = [r[2] for r in rows]
smax = [r[3] for r in rows]
add = [r[4] for r in rows]
print("corr(ell, ltop)   %.3f" % corr(R, ltop))
print("corr(ell, sumsec) %.3f" % corr(R, ssum))
print("corr(ell, maxsec) %.3f" % corr(R, smax))
print("corr(ell, ltop+sumsec) %.3f" % corr(R, [a + b for a, b in zip(ltop, ssum)]))
print("corr(ell, ltop+maxsec) %.3f" % corr(R, [a + b for a, b in zip(ltop, smax)]))
# residuals for the sum formula
res = [e - (a + b) for e, a, b in zip(R, ltop, ssum)]
print("residual ell-(ltop+sumsec): mean %.2f min %d max %d" %
      (sum(res) / len(res), min(res), max(res)))
