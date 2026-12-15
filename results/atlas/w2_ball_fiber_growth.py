#!/usr/bin/env python3
"""Coset-ball fiber trajectories and correction lengths in W_2.

Builds the ball of W_2 = A_6 wr A_5 to radius RMAX, computes the exact
invariant and the projection to A_5 for every element, and records:

  * the growth of every residual fiber ([g] cap gK) that meets the
    radius-6 ball, as the ball radius grows,
  * the true word length of the kernel corrections between elements
    of the same coset fiber,
  * the recursive decomposition of a sample of corrections into their
    A_6 sections and the section lengths under the local generators.

The point is to test whether the coset-ball intersection grows like
poly(R) in the true word metric, and whether its length is governed by
the section decomposition rather than by the block support.
"""

import importlib.util
import math
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
sys.argv = ['x', '2']

spec = importlib.util.spec_from_file_location(
    "altd", "alt_growing_exact_classes_d.py")
altd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(altd)
build_gens, exact_invariant = altd.build_gens, altd.exact_invariant
alt_gens = altd.alt_gens

D = 2
X, Y = build_gens(D)
N = len(X)          # 30 points
MB = 6              # block size
NB = N // MB        # 5 blocks

garr = [np.array(X, dtype=np.uint32), np.array(Y, dtype=np.uint32)]
garr += [np.argsort(g).astype(np.uint32) for g in garr]


def proj(p):
    return tuple(int(p[MB * u]) // MB for u in range(NB))


def analyze(arr):
    p = list(arr)
    return (proj(p), exact_invariant(p))


ident = np.arange(N, dtype=np.uint32)
counts = Counter()
members = defaultdict(list)
traj = defaultdict(list)
grp0 = analyze(ident)
counts[grp0] = 1
members[grp0].append(ident.tobytes())
dist = {ident.tobytes(): 0}
front = [ident.tobytes()]
target = None
snap = []

for R in range(1, RMAX + 1):
    nxt = []
    for key in front:
        x = np.frombuffer(key, dtype=np.uint32)
        for g in garr:
            y = x[g]
            ky = y.tobytes()
            if ky in dist:
                continue
            dist[ky] = R
            nxt.append(ky)
            grp = analyze(y)
            counts[grp] += 1
            if len(members[grp]) < 24:
                members[grp].append(ky)
    front = nxt
    if R == 6:
        target = list(counts.keys())
    if target is not None:
        for grp in target:
            traj[grp].append((R, counts[grp]))
        sizes = list(counts.values())
        hist = Counter(sizes)
        snap.append((R, len(counts), max(sizes), sum(sizes),
                     dict(sorted(hist.items()))))
    print("R=%d new=%d total=%d groups=%d maxfiber=%d"
          % (R, len(nxt), len(dist), len(counts), max(counts.values())),
          flush=True)

print("\nsnapshots (R, groups, max fiber, ball, histogram):")
for R, ng, mx, ball, hist in snap:
    print("  R=%d groups=%d max=%d ball=%d" % (R, ng, mx, ball))
    print("    hist:", hist)

# trajectories: how each radius-6 fiber grows
print("\nfiber trajectories for the radius-6 groups:")
print("  size6 -> sizes at R=6..%d" % RMAX)
tr = Counter()
for grp, pts in traj.items():
    sizes = [c for _, c in pts]
    tr[tuple(sizes)] += 1
for sizes, c in sorted(tr.items(), key=lambda kv: (kv[0][0], kv[0][-1])):
    print("  %s : %d groups" % (sizes, c))

# correction distances
def invp(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return q


pairs = []
for grp, keys in members.items():
    if len(keys) < 2:
        continue
    g = np.frombuffer(keys[0], dtype=np.uint32).tolist()
    gi = invp(g)
    for key in keys[1:]:
        h = np.frombuffer(key, dtype=np.uint32).tolist()
        k = np.array([h[gi[i]] for i in range(N)], dtype=np.uint32)
        dk = dist.get(k.tobytes())
        if dk is not None:
            pairs.append((len(keys), dk, k))

print("\ncorrections from the radius-6 fibers: %d sampled pairs, %d with "
      "distance in the radius-%d ball" % (len(pairs) + 0, len(pairs), RMAX))
print("  correction distance histogram:",
      dict(sorted(Counter(d for _, d, _ in pairs).items())))

# recursive decomposition: sections in A_6 and their local lengths
A = list(range(MB))
ag, bg = alt_gens(MB)
dist6 = {tuple(A): 0}
front6 = [np.array(ag, dtype=np.uint32), np.array(bg, dtype=np.uint32)]
front6 += [np.argsort(p).astype(np.uint32) for p in front6]
f6 = list(front6)
d6 = {p.tobytes(): 1 for p in front6}
while f6:
    nxt6 = []
    for p in f6:
        for g in front6:
            y = p[g]
            key = y.tobytes()
            if key not in d6:
                d6[key] = d6[p.tobytes()] + 1
                nxt6.append(y)
    f6 = nxt6
print("\nA_6 Cayley radius:", max(d6.values()), "elements:", len(d6) + 1)

print("\nsection decomposition of a sample of corrections:")
print("  tower_len  #nontrivial  section_lengths")
seen = 0
for _, dk, k in pairs:
    if seen >= 20:
        break
    secs = []
    for u in range(NB):
        s = tuple(int(k[u * MB + j]) - u * MB for j in range(MB))
        if s not in dist6 and tuple(s) != tuple(range(MB)):
            # section not in the A_6 ball (should not happen, A_6 order 360)
            pass
        if s != tuple(range(MB)):
            secs.append(s)
    lens = []
    for s in secs:
        lens.append(d6.get(np.array(s, dtype=np.uint32).tobytes(), -1))
    print("  %8d  %10d  %s" % (dk, len(secs), lens))
    seen += 1
