#!/usr/bin/env python3
"""Pareto optimization of class growth against self-similar distance.

The one-step metric is

    J(alpha; lambda) = sum_C x_C(alpha;T) + lambda * D(alpha),

where x_C is the smooth split indicator of class C on the arrangement and
D is the soft Jaccard distance to the natural, self-similar cocycle's
split set y:

    D(alpha) = 1 - sum_C min(x_C, y_C) / sum_C max(x_C, y_C).

Both terms are differentiable in alpha, so L-BFGS-B with annealing
applies.  For each lambda the optimiser returns a snapped cocycle whose
exact split count and exact Jaccard distance are computed and reported.
Sweeping lambda traces the Pareto front between class growth (coordinate
1) and distance from the natural self-similar split set (coordinate 2).

The natural split set is produced by natural_n11_split.g, which builds
the true N11 and N12 and reads the split set off the natural truncation
homomorphism.  Its split count should be 26, matching
(k(N12)-k(N11)-2)/2.

Usage:
    metric_opt.py ARRANGEMENT REFERENCE [LAMBDAS]
"""

import math
import os
import sys
import time

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from continuous_opt import Arrangement


def load_reference(path):
    with open(path) as fh:
        fh.readline()  # header: count ...
        vals = []
        for line in fh:
            vals.extend(int(v) for v in line.split())
    return np.array(vals, dtype=float)


class MetricProblem:
    def __init__(self, arr, y):
        self.A = arr
        self.y = np.asarray(y, dtype=float)
        if len(self.y) != len(arr.classes):
            raise ValueError(f"reference has {len(self.y)} entries for "
                             f"{len(arr.classes)} classes")

    def class_terms(self, alpha, T):
        p = self.A.p
        xs = []
        gs = []
        for (_, _, W) in self.A.classes:
            if W.shape[0] == 0:
                xs.append(1.0)
                gs.append(np.zeros(self.A.D))
                continue
            v = W @ alpha
            s = np.sin(np.pi * v / p)
            e = float(s @ s)
            x = math.exp(-e / T)
            de = (np.pi / p) * (W.T @ np.sin(2.0 * np.pi * v / p))
            xs.append(x)
            gs.append(x * (-1.0 / T) * de)
        return np.array(xs), gs

    def objective(self, alpha, T, lam):
        xs, _ = self.class_terms(alpha, T)
        A = np.minimum(xs, self.y).sum()
        B = np.maximum(xs, self.y).sum()
        D = 1.0 - (A / B if B > 0 else 1.0)
        return float(xs.sum() + lam * D)

    def grad(self, alpha, T, lam):
        xs, gs = self.class_terms(alpha, T)
        A = np.minimum(xs, self.y).sum()
        B = np.maximum(xs, self.y).sum()
        if B <= 0:
            dD = np.zeros_like(xs)
        else:
            dA = np.where(xs < self.y, 1.0, 0.0)
            dB = np.where(xs > self.y, 1.0, 0.0)
            dD = -(dA * B - A * dB) / (B * B)
        g = np.sum(gs, axis=0)
        for i in range(len(xs)):
            g += lam * dD[i] * gs[i]
        return g

    def exact_point(self, alpha):
        p = self.A.p
        alpha = np.asarray(alpha, dtype=np.int64) % p
        s = np.array([1.0 if (W.shape[0] == 0 or
                              np.all((W @ alpha) % p == 0)) else 0.0
                      for _, _, W in self.A.classes])
        split = int(s.sum())
        inter = np.minimum(s, self.y).sum()
        union = np.maximum(s, self.y).sum()
        jac = 1.0 - (inter / union if union > 0 else 1.0)
        return split, jac, s

    def solve(self, lam, restarts=4, seed=1, schedule=None, verbose=False):
        p = self.A.p
        if schedule is None:
            schedule = [2.0, 1.5, 1.0, 0.7, 0.5, 0.35, 0.25, 0.18,
                        0.12, 0.08, 0.05, 0.03, 0.02, 0.01]
        rng = np.random.default_rng(seed)
        best = None
        for r in range(restarts):
            x = rng.uniform(0.0, p, size=self.A.D)
            for T in schedule:
                res = minimize(self.objective, x, args=(T, lam),
                               jac=self.grad, method="L-BFGS-B",
                               bounds=[(0.0, float(p))] * self.A.D,
                               options={"maxiter": 500, "ftol": 1e-12,
                                        "gtol": 1e-10})
                x = res.x
            alpha = np.rint(x).astype(np.int64) % p
            split, jac, _ = self.exact_point(alpha)
            score = split + lam * jac
            if verbose:
                print(f"    restart {r}: split {split} jac {jac:.4f} "
                      f"score {score:.4f}")
            if best is None or score < best["score"]:
                best = {"split": split, "jac": jac, "score": score,
                        "alpha": alpha, "restart": r}
        return best


def main(argv):
    apath = argv[1] if len(argv) > 1 else "n11_arrangement.txt"
    rpath = argv[2] if len(argv) > 2 else "n11_natural.txt"
    lams = ([float(x) for x in argv[3].split(",")] if len(argv) > 3
            else [0.0, 0.5, 2.0, 10.0, 100.0])
    A = Arrangement(apath)
    y = load_reference(rpath)
    prob = MetricProblem(A, y)
    print(f"arrangement: D={A.D} classes={len(A.classes)} "
          f"order={A.order} natural splits={int(y.sum())}")
    t0 = time.time()
    print(f"{'lambda':>8} {'split':>6} {'jaccard':>8} {'J':>10} {'alpha'}")
    for lam in lams:
        best = prob.solve(lam, restarts=4, seed=1)
        print(f"{lam:8.3f} {best['split']:6d} {best['jac']:8.4f} "
              f"{best['score']:10.4f} {list(best['alpha'])}")
    print(f"seconds {time.time() - t0:.2f}")


if __name__ == "__main__":
    main(sys.argv)
