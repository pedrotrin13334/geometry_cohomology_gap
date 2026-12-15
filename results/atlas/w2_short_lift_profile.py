#!/usr/bin/env python3
"""Short-lift profile of the residual fiber in W_2 = A_6 wr A_5.

Builds the radius-10 ball of W_2 with exact distances, then for every
radius-6 ball element groups elements by (projection to A_5, exact
invariant).  Each group is the intersection of a residual fiber
[g]_{W_2} cap gK with the ball.  Reports:

  * the coset-fiber size histogram,
  * the block support of the kernel corrections h g^{-1},
  * the word length of the corrections from the radius-10 BFS,
  * the fiber size by projection order.

Records the finding that block support is not a length proxy (the
self-similar generators move all blocks at once), so the short lifts
must be counted in the true word metric.
"""

import importlib.util
import math
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

sys.argv = ['x', '2']
spec = importlib.util.spec_from_file_location(
    "altd", "alt_growing_exact_classes_d.py")
altd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(altd)
build_gens, exact_invariant = altd.build_gens, altd.exact_invariant

D = 2
X, Y = build_gens(D)
N = len(X)
garr = [np.array(X, dtype=np.uint32), np.array(Y, dtype=np.uint32)]
garr += [np.argsort(g).astype(np.uint32) for g in garr]

ident = np.arange(N, dtype=np.uint32)
dist = {ident.tobytes(): 0}
front = [ident]
RMAX = 10
for R in range(1, RMAX + 1):
    nxt = []
    for x in front:
        for g in garr:
            y = x[g]
            key = y.tobytes()
            if key not in dist:
                dist[key] = R
                nxt.append(y)
    front = nxt
    print("R=%d new=%d total=%d" % (R, len(nxt), len(dist)), flush=True)

elems = [x for x in front]  # radius 10
elems6 = []
x = ident
# rebuild radii 1..6 explicitly for the analysis ball
front = [ident]
radii = {0: [ident]}
for R in range(1, 7):
    nxt = []
    for x in front:
        for g in garr:
            y = x[g]
            if dist[y.tobytes()] == R:
                nxt.append(y)
    front = nxt
    radii[R] = nxt
elems6 = [p for R in range(7) for p in radii[R]]


def proj(p):
    return tuple(int(p[6 * u]) // 6 for u in range(5))


def order(p):
    n = len(p)
    seen = [False] * n
    o = 1
    for i in range(n):
        if not seen[i]:
            length = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                length += 1
            o = o * length // math.gcd(o, length)
    return o


def invp(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return q


groups = defaultdict(lambda: defaultdict(list))
for p in elems6:
    groups[proj(p)][exact_invariant(list(p))].append(p)

fiber_sizes = Counter()
block_hist = Counter()
corr_dist = Counter()
pairs = 0
known = 0
for pr, d in groups.items():
    for v, ps in d.items():
        fiber_sizes[len(ps)] += 1
        if len(ps) < 2:
            continue
        g = ps[0].tolist()
        gi = invp(g)
        for h in ps[1:]:
            pairs += 1
            k = np.array([h[gi[i]] for i in range(N)], dtype=np.uint32)
            kk = k.tolist()
            moved = [i for i in range(N) if kk[i] != i]
            block_hist[len(set(i // 6 for i in moved))] += 1
            dk = dist.get(k.tobytes())
            if dk is not None:
                known += 1
                corr_dist[dk] += 1

print("ball R=6:", len(elems6), "groups:", sum(fiber_sizes.values()))
print("coset-fiber size histogram:", dict(sorted(fiber_sizes.items())))
print("pairs in coset fibers:", pairs, "corrections with known distance:", known)
print("block-support histogram:", dict(sorted(block_hist.items())))
print("correction distance histogram:", dict(sorted(corr_dist.items())))

by_ord = defaultdict(list)
for pr, d in groups.items():
    for v, ps in d.items():
        by_ord[order(pr)].append(len(ps))
print("fiber size by projection order:")
for o in sorted(by_ord):
    cs = by_ord[o]
    print("  order %d: groups=%d median=%s max=%d mean=%.1f"
          % (o, len(cs), statistics.median(cs), max(cs), sum(cs) / len(cs)))
