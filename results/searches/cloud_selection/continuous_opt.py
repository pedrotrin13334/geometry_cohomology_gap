#!/usr/bin/env python3
"""Continuous optimization over the cocycle arrangement of a central C_p lift.

The exact one-step problem
--------------------------
For a p-group Q with V = H^2(Q, F_p) of dimension D, each conjugacy class
C of Q carries a list of constraint vectors W_C in V* (the centralizer
pairings).  A cocycle alpha in F_p^D splits C exactly when alpha . w = 0
for every w in W_C.  The split count is

    S(alpha) = #{C : alpha . w = 0 for all w in W_C},

and the lift has k(E) = k(Q) + (p-1)(1 + S(alpha)).  Minimising S over
alpha is the one-step optimal lift.

The continuous relaxation
-------------------------
Embed alpha in R^D and replace the vanishing condition by the smooth
mod-p penalty

    e_C(alpha) = sum_{w in W_C} sin^2(pi (alpha . w) / p),

which is zero exactly when alpha . w is a multiple of p, in particular
at the lattice points of F_p^D.  The smooth objective is

    F(alpha; T) = sum_C exp(-e_C(alpha) / T).

As T -> 0 the minimisers concentrate on the flats of the arrangement,
and the value approaches the exact minimum split.  The gradient is
analytic, so classical optimisers (L-BFGS-B) apply.  An annealing
schedule followed by snapping to the nearest lattice point gives a
candidate cocycle whose split count is checked exactly.

The transport diagnostic
------------------------
The same split probabilities define a soft child cloud (each split class
moves its mass c -> p c).  The script reports the soft class number,
the soft Bhattacharyya coefficient between the parent and child clouds,
and the transport bound |S| <= (diam/(p-1)) sqrt(1-BC).

Usage
-----
    continuous_opt.py ARRANGEMENT [RESTARTS]

The arrangement file is produced by export_n12_arrangement.g.  Its
header is "p P D D k K order N", followed by one line per non-identity
class: "index classsize nvec w_1 ... w_{nvec*D}".
"""

import math
import sys
import time

import numpy as np
from scipy.optimize import minimize


class Arrangement:
    def __init__(self, path):
        with open(path) as fh:
            head = fh.readline().split()
            rec = {head[i]: int(head[i + 1]) for i in range(0, len(head), 2)}
            self.p = rec["p"]
            self.D = rec["D"]
            self.k = rec["k"]
            self.order = rec["order"]
            self.classes = []
            for line in fh:
                parts = line.split()
                if not parts:
                    continue
                idx = int(parts[0])
                csize = int(parts[1])
                m = int(parts[2])
                vals = np.array(list(map(int, parts[3:3 + m * self.D])),
                                dtype=np.int64)
                W = vals.reshape(m, self.D) if m else np.zeros((0, self.D),
                                                               dtype=np.int64)
                self.classes.append((idx, csize, W))

    # ---------- exact lattice problem ----------

    def exact_split(self, alpha):
        p = self.p
        alpha = np.asarray(alpha, dtype=np.int64) % p
        cnt = 0
        for _, _, W in self.classes:
            if W.shape[0] == 0:
                cnt += 1
            elif np.all((W @ alpha) % p == 0):
                cnt += 1
        return cnt

    # ---------- smooth relaxation ----------

    def smooth(self, alpha, T):
        p = self.p
        F = 0.0
        for _, _, W in self.classes:
            if W.shape[0] == 0:
                F += 1.0
            else:
                s = np.sin(np.pi * (W @ alpha) / p)
                F += math.exp(-float(s @ s) / T)
        return F

    def smooth_grad(self, alpha, T):
        p = self.p
        g = np.zeros(self.D)
        for _, _, W in self.classes:
            if W.shape[0] == 0:
                continue
            v = W @ alpha
            s = np.sin(np.pi * v / p)
            e = float(s @ s)
            wgt = math.exp(-e / T)
            de = (np.pi / p) * (W.T @ np.sin(2.0 * np.pi * v / p))
            g += wgt * (-1.0 / T) * de
        return g

    # ---------- transport diagnostic ----------

    def soft_clouds(self, x):
        """Parent and soft child clouds on centralizer shells.

        x[t] is the split probability of class t.  The identity class is
        always split: its mass moves from |Q| to p|Q|.
        """
        p = self.p
        parent = {}
        child = {}
        # identity class
        parent[self.order] = parent.get(self.order, 0.0) + 1.0 / self.order
        child[p * self.order] = child.get(p * self.order, 0.0) + 1.0 / self.order
        for (idx, csize, W), xt in zip(self.classes, x):
            c = self.order // csize
            parent[c] = parent.get(c, 0.0) + 1.0 / c
            child[c] = child.get(c, 0.0) + (1.0 - xt) / c
            child[p * c] = child.get(p * c, 0.0) + xt / c
        return parent, child

    @staticmethod
    def bc(parent, child):
        keys = set(parent) & set(child)
        return sum(math.sqrt(parent[c] * child[c]) for c in keys)

    # ---------- optimisation ----------

    def optimize(self, restarts=6, seed=1, schedule=None, verbose=False):
        p = self.p
        if schedule is None:
            schedule = [2.0, 1.5, 1.0, 0.7, 0.5, 0.35, 0.25, 0.18,
                        0.12, 0.08, 0.05, 0.03, 0.02, 0.01]
        rng = np.random.default_rng(seed)
        best = None
        for r in range(restarts):
            x = rng.uniform(0.0, p, size=self.D)
            for T in schedule:
                res = minimize(self.smooth, x, args=(T,),
                               jac=self.smooth_grad, method="L-BFGS-B",
                               bounds=[(0.0, float(p))] * self.D,
                               options={"maxiter": 500, "ftol": 1e-12,
                                        "gtol": 1e-10})
                x = res.x
            alpha = np.rint(x).astype(np.int64) % p
            split = self.exact_split(alpha)
            soft = self.smooth(x, schedule[-1])
            if verbose:
                print(f"  restart {r}: split {split} alpha {list(alpha)} "
                      f"soft {soft:.3f}")
            if best is None or split < best["split"]:
                best = {"split": split, "alpha": alpha, "soft": soft,
                        "x": x.copy(), "restart": r}
        return best


def main(argv):
    path = argv[1] if len(argv) > 1 else "n12_arrangement.txt"
    restarts = int(argv[2]) if len(argv) > 2 else 6
    A = Arrangement(path)
    print(f"arrangement: p={A.p} D={A.D} classes={len(A.classes)} "
          f"order={A.order}")
    t0 = time.time()
    best = A.optimize(restarts=restarts, seed=1, verbose=True)
    dt = time.time() - t0
    print(f"RESULT split {best['split']} alpha {list(best['alpha'])} "
          f"smooth {best['soft']:.4f} seconds {dt:.2f}")
    # transport diagnostic at the best cocycle
    x = np.array([1.0 if A.exact_split(best["alpha"]) and
                  np.all((W @ best["alpha"]) % A.p == 0) else 0.0
                  for _, _, W in A.classes])
    parent, child = A.soft_clouds(x)
    bc = A.bc(parent, child)
    kP = sum(c * m for c, m in parent.items())
    kC = sum(c * m for c, m in child.items())
    print(f"transport: kP {kP:.1f} kC {kC:.1f} BC {bc:.6f} "
          f"1-BC {1 - bc:.3e}")


if __name__ == "__main__":
    main(sys.argv)
