#!/usr/bin/env python3
"""Gradient descent on the policy weights over the cloud features.

Reads FEAT lines written by feature_dump.g:

    FEAT s <level> code <code> S0 <...> S1 <...> BC <...> D <...>
         M <...> C1 <...> rank <...>

At each level the candidates form the minimum-split fibre.  A policy is
a weight vector w on the normalized features

    phi = [S1, 1-BC, moved mass, C1 load, child D, 1].

The softmax policy p(c) = softmax(phi(c).w / tau) has the differentiable
surrogate cost

    L(w) = sum_levels E_p[ z(S1) + lam (1-BC) ],

where z(S1) is the per-level standard score of the next split.  The
gradient is exact, and gradient descent anneals tau to zero so the
policy approaches the discrete argmax.

The script prints the learned weights, the induced choices, and the
surrogate loss of the learned policy against the min-S1 and min-BC
baselines.
"""
import re, sys, numpy as np, collections

FEATS = ["S1", "1-BC", "mass", "C1", "D", "bias"]

def parse(path):
    rows = []
    for line in open(path, errors="replace"):
        if not line.startswith("FEAT "):
            continue
        d = {}
        for m in re.finditer(r"([A-Za-z0-9]+) (-?\d+(?:\.\d+)?(?:e[-+]?\d+)?)", line):
            d[m.group(1)] = float(m.group(2))
        if "s" in d and "S1" in d:
            rows.append(d)
    return rows

def main(path, lam=0.5, seed=0):
    rows = parse(path)
    if not rows:
        print("no FEAT lines"); return
    levels = collections.defaultdict(list)
    for r in rows:
        levels[int(r["s"])].append(r)
    # build feature matrices and per-level costs
    data = []
    for s, rs in sorted(levels.items()):
        order = 3.0 ** s
        X = np.array([[r["S1"], 1.0 - r["BC"], r["M"] / order,
                       r["C1"] / order, r["D"], 1.0] for r in rs])
        s1 = np.array([r["S1"] for r in rs])
        z = (s1 - s1.mean()) / (s1.std() + 1e-9)
        cost = z + lam * (1.0 - np.array([r["BC"] for r in rs]))
        data.append((s, X, cost, np.array([int(r["code"]) for r in rs])))
    # global feature normalization (bias untouched)
    allX = np.vstack([X for _, X, _, _ in data])
    mu = allX.mean(axis=0); sd = allX.std(axis=0); sd[-1] = 1.0
    mu[-1] = 0.0
    data = [(s, (X - mu) / sd, c, codes) for s, X, c, codes in data]
    m = len(FEATS)
    w = np.zeros(m)
    lr = 0.15
    for epoch in range(4000):
        tau = max(0.03, 1.0 * (1.0 - epoch / 4000.0) ** 2)
        grad = np.zeros(m); total = 0.0
        for s, X, cost, codes in data:
            zz = X @ w / tau
            zz -= zz.max()
            p = np.exp(zz); p /= p.sum()
            ea = p @ cost
            total += ea
            grad += (p * (cost - ea)) @ X / tau
        grad /= len(data)
        w -= lr * grad
        if epoch % 1000 == 0:
            print(f"epoch {epoch:4d} tau {tau:.3f} loss {total/len(data): .6f} "
                  f"w {np.array2string(w, precision=3)}")
    print("\nlearned weights:")
    for name, val in zip(FEATS, w):
        print(f"  {name:>6}: {val: .4f}")
    # discrete choices and baselines
    print("\nper-level policies (code chosen by argmax):")
    agree_s1 = agree_bc = 0; n = 0
    for s, X, cost, codes in data:
        wl = X @ w
        pick = codes[int(np.argmax(wl))]
        ps1 = codes[int(np.argmin(X[:, 0]))]
        pbc = codes[int(np.argmin(X[:, 1]))]
        agree_s1 += pick == ps1; agree_bc += pick == pbc; n += 1
        print(f"  s={s:2d} learned {pick:6d}  minS1 {ps1:6d}  minBC {pbc:6d}")
    print(f"\nagreement with min-S1: {agree_s1}/{n}  with min-BC: {agree_bc}/{n}")
    # surrogate losses of the baselines
    def loss_of(weights):
        tot = 0.0
        for s, X, cost, codes in data:
            zz = X @ weights / 0.03
            zz -= zz.max(); p = np.exp(zz); p /= p.sum()
            tot += p @ cost
        return tot / len(data)
    e1 = np.zeros(m); e1[0] = -1.0   # minimize S1
    e2 = np.zeros(m); e2[1] = -1.0   # maximize BC, i.e. minimize 1-BC
    print(f"surrogate loss: learned {loss_of(w):.6f}  min-S1 {loss_of(e1):.6f}  "
          f"min-BC {loss_of(e2):.6f}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "feature_dump.out")
