#!/usr/bin/env python3
"""Census of generalized alternating towers with different tops.

A tower is specified by a degree profile dims = [m_1, ..., m_D].  The
point set is X_1 x ... x X_D with |X_i| = m_i, enumerated with the
last coordinate fastest.  The group is built by the same wreath
recursion as the alternating tower:

  W_1 = A_{m_1},
  W_d = A_{m_d} wr W_{d-1},

with the compatible two-generator family

  X_d(u,k) = (X_{d-1}(u), a_d(k) if u = base else k),
  Y_d(u,k) = (Y_{d-1}(u), b_d(k)),

where a_d, b_d generate A_{m_d}.  The exact invariant is the
recursive wreath class datum with the general split classes of the
alternating factors resolved.

Profiles tested here:
  5,6,7,8       the original alternating tower, top A_5
  6,7,8,9       top A_6
  7,8,9,10      top A_7
  5,5,5,5       fixed tower V_d(A_5), level 4
  7,7,7,7       fixed tower V_d(A_7), level 4
  9,9,9,9       fixed tower V_d(A_9), level 4

Usage: python3 general_tower_census.py [RMAX]
"""

import importlib.util
import math
import statistics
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
wreath_data = altd.wreath_data


def build_points(dims):
    if len(dims) == 1:
        return [(k,) for k in range(dims[0])]
    sub = build_points(dims[:-1])
    return [u + (k,) for u in sub for k in range(dims[-1])]


def build_gens_general(dims):
    if len(dims) == 1:
        a, b = alt_gens(dims[0])
        return list(a), list(b)
    px, py = build_gens_general(dims[:-1])
    sub_pts = build_points(dims[:-1])
    base = sub_pts[0]
    a, b = alt_gens(dims[-1])
    md = dims[-1]
    nsub = len(sub_pts)
    X = [0] * (nsub * md)
    Y = [0] * (nsub * md)
    for ui, u in enumerate(sub_pts):
        for k in range(md):
            i = ui * md + k
            X[i] = px[ui] * md + (a[k] if u == base else k)
            Y[i] = py[ui] * md + b[k]
    return X, Y


def exact_inv(g, dims):
    return wreath_data(list(g), list(reversed(dims)))


def census(dims, RMAX):
    X, Y = build_gens_general(dims)
    N = len(X)
    gens = [np.array(X, dtype=np.uint32), np.array(Y, dtype=np.uint32)]
    gens += [np.argsort(g).astype(np.uint32) for g in gens]
    ident = np.arange(N, dtype=np.uint32)
    seen = {ident.tobytes()}
    front = [ident]
    counts = Counter({exact_inv(ident, dims): 1})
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
                counts[exact_inv(y, dims)] += 1
        front = nxt
        sizes = sorted(counts.values())
        rows.append((R, len(seen), len(counts), sizes[-1],
                     sizes[len(sizes) // 2]))
        if not nxt:
            break
    return N, rows


def main():
    profiles = [
        [5, 6, 7, 8],
        [6, 7, 8, 9],
        [7, 8, 9, 10],
        [5, 5, 5, 5],
        [7, 7, 7, 7],
        [9, 9, 9, 9],
    ]
    for dims in profiles:
        N, rows = census(dims, RMAX)
        print("profile %s  points %d" % (dims, N), flush=True)
        for R, ball, inv, mx, med in rows:
            rate = (math.log(inv) / R) if inv > 1 else 0.0
            print("  R=%d ball=%d inv=%d maxfiber=%d medfiber=%d rate=%.3f"
                  % (R, ball, inv, mx, med, rate), flush=True)
        print(flush=True)


if __name__ == "__main__":
    main()
