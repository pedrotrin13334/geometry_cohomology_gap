#!/usr/bin/env python3
"""Variational (optimal-control) layer over the class clouds of a tower.

The one-step exact dynamics
---------------------------
A group's element cloud is P_G(c) = sum over classes with centralizer c of
1/c, so the class number is the first moment k(G) = sum_c c P_G(c).  A
central C_p lift acts on the cloud by moving each split class c -> p c and
keeping its mass 1/c.  The identity class always splits.  Hence the child
cloud is determined by the parent cloud and the split set, with

    k(E) - k(Q) = W1(P_Q, P_E) = (p-1)(1+|S|).

The variational lAgrangian
--------------------------
For a transition we use

    L(P, S) = Fisher(P, P_S) + lambda * (k(P_S) - k(P)) + mu * dist(S, S_nat),

where Fisher is the Fisher-Rao distance 2 arccos(BC) on the clouds, the
second term is the class-growth increment, and the third is the exact
Jaccard distance to the natural (self-similar-compatible) split set.
The first two terms form the kinetic and potential parts of the action.
The discrete optimal-control problem is the Bellman recursion

    V(P) = min over split sets S [ L(P,S) + V(P_S) ],

whose continuous limit is a Hamilton-Jacobi equation in the cloud
simplex with the Fisher metric.  This script evaluates the Lagrangian on
the real N11 transition for the natural and minimal split sets, verifies
the transport identity, and prints the action comparison as a function
of the trade-off weights.

Usage: variational.py ARRANGEMENT NATURAL_REF
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from continuous_opt import Arrangement


def load_reference(path):
    with open(path) as fh:
        fh.readline()
        vals = []
        for line in fh:
            vals.extend(int(v) for v in line.split())
    return np.array(vals, dtype=np.int64)


def parent_cloud(A):
    P = {A.order: 1.0 / A.order}
    for _, csize, _ in A.classes:
        c = A.order // csize
        P[c] = P.get(c, 0.0) + 1.0 / c
    return P


def child_cloud(A, ind):
    p = A.p
    C = {p * A.order: 1.0 / A.order}
    for (_, csize, _), s in zip(A.classes, ind):
        c = A.order // csize
        if s:
            C[p * c] = C.get(p * c, 0.0) + 1.0 / c
        else:
            C[c] = C.get(c, 0.0) + 1.0 / c
    return C


def class_number(P):
    return sum(c * m for c, m in P.items())


def w1(P, C):
    xs = sorted(set(P) | set(C))
    FP = FC = 0.0
    tot = 0.0
    for i in range(len(xs) - 1):
        FP += P.get(xs[i], 0.0)
        FC += C.get(xs[i], 0.0)
        tot += abs(FP - FC) * (xs[i + 1] - xs[i])
    return tot


def bc(P, C):
    return sum(math.sqrt(P[c] * C[c]) for c in set(P) & set(C))


def jaccard(s, y):
    inter = float(np.minimum(s, y).sum())
    union = float(np.maximum(s, y).sum())
    return 1.0 - (inter / union if union else 1.0)


def exact_indicator(A, alpha):
    p = A.p
    alpha = np.asarray(alpha, dtype=np.int64) % p
    return np.array([1 if (W.shape[0] == 0 or np.all((W @ alpha) % p == 0))
                     else 0 for _, _, W in A.classes], dtype=np.int64)


def main(argv):
    apath = argv[1] if len(argv) > 1 else "n11_arrangement.txt"
    rpath = argv[2] if len(argv) > 2 else "n11_natural.txt"
    A = Arrangement(apath)
    y = load_reference(rpath)
    P = parent_cloud(A)
    kP = class_number(P)
    print(f"N11: D={A.D} classes={len(A.classes)} order={A.order} "
          f"k={kP:.1f} shells={len(P)}")

    # natural split set and exact minimum split set
    nat = y.astype(np.int64)
    best = None
    for code in range(A.p ** A.D):
        ind = exact_indicator(A, [(code // A.p ** j) % A.p
                                  for j in range(A.D)])
        s = int(ind.sum())
        if best is None or s < best[0]:
            best = (s, ind, code)
    mins, minind, mincode = best
    print(f"natural split {int(nat.sum())}, minimum split {mins} "
          f"(code {mincode})")

    print(f"{'set':>8} {'S':>4} {'kE':>6} {'W1':>8} {'dk':>5} {'BC':>10} "
          f"{'Fisher':>10} {'Jaccard':>8}")
    rows = {}
    for name, ind in (("natural", nat), ("minimal", minind)):
        C = child_cloud(A, ind)
        kC = class_number(C)
        W = w1(P, C)
        b = bc(P, C)
        fisher = 2.0 * math.acos(min(1.0, b))
        jac = jaccard(ind, y)
        rows[name] = (int(ind.sum()), kC, W, kC - kP, b, fisher, jac)
        print(f"{name:>8} {int(ind.sum()):4d} {kC:6.1f} {W:8.1f} "
              f"{kC - kP:5.1f} {b:10.6f} {fisher:10.6f} {jac:8.4f}")

    print("\naction L = Fisher + lambda*dk + mu*Jaccard")
    for lam in (0.0, 0.5, 1.0):
        for mu in (0.0, 10.0, 50.0):
            vals = {n: rows[n][5] + lam * rows[n][3] + mu * rows[n][6]
                    for n in rows}
            pick = min(vals, key=vals.get)
            print(f"lambda {lam:4.1f} mu {mu:5.1f}: "
                  f"L_nat {vals['natural']:8.3f} "
                  f"L_min {vals['minimal']:8.3f} -> {pick}")


if __name__ == "__main__":
    main(sys.argv)
