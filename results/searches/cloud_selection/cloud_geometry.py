#!/usr/bin/env python3
"""Parametrized cloud manifold, metric zoo and statistics gluing.

The clouds of a tower are probability measures on the shell line
x = log_3 c.  This module

  * parses the clouds from a tower output,
  * computes a metric zoo: Fisher-Rao (Hellinger), Jensen-Shannon,
    total variation, Wasserstein-1 and 2 in log coordinates, and an
    energy/MMD distance with a Gaussian kernel,
  * computes statistics: mean, variance, skewness, entropy, quantiles
    and support size,
  * glues the information geometry and the statistics into one
    positive-definite kernel K = BC + RBF(statistics), and runs kernel
    PCA on the tower clouds,
  * parametrizes a cloud by softmax logits on the shell grid and runs
    a finite-difference gradient descent of the combined distance to a
    target cloud, giving a differentiable flow on the manifold.

Usage: cloud_geometry.py tower_base12_fisher.out
"""
import re, sys, math, csv
import numpy as np

P = 3
EPS = 1e-12

# ---------------------------------------------------------------- parsing

def parse_cloud(spec):
    return {int(c): int(m) for c, m in re.findall(r"\[\s*(\d+)\s*,\s*(\d+)\s*\]", spec)}

def parse_tower(path):
    text = open(path, errors="replace").read()
    blocks = re.split(r"(?=LEVEL s )", text)
    clouds = []
    for b in blocks:
        m = re.match(r"LEVEL s (\d+) order (\d+) k (\d+)", b)
        if not m:
            continue
        s, order, k = int(m.group(1)), int(m.group(2)), int(m.group(3))
        mpc = re.search(r"PARENTCLOUD (\[.*?\])\s*\n", b)
        mcc = re.search(r"CHILDCLOUD (\[.*?\])\s*\n", b)
        mck = re.search(r"CHILD k (\d+) S", b)
        if mpc:
            clouds.append((s, order, k, parse_cloud(mpc.group(1))))
        if mcc:
            ck = int(mck.group(1)) if mck else None
            clouds.append((s + 1, 3 * order, ck, parse_cloud(mcc.group(1))))
    # one record per order, preferring the parent record that carries k
    seen = {}
    for s, order, k, cl in clouds:
        if order not in seen or (seen[order][2] is None and k is not None):
            seen[order] = (s, order, k, cl)
    out = [seen[o] for o in sorted(seen)]
    return out

def vec(cloud, order, Emax):
    v = np.zeros(Emax + 1)
    for c, m in cloud.items():
        e = int(round(math.log(c, P)))
        if 0 <= e <= Emax:
            v[e] += m / order
    return v

# ---------------------------------------------------------------- metrics

def H(p):
    p = p[p > 0]
    return float(-(p * np.log(p)).sum())

def bc(p, q):
    return float(np.sqrt(p * q).sum())

def fisher_rao(p, q):
    b = min(1.0, bc(p, q))
    return 2.0 * math.acos(b)

def jsd(p, q):
    m = 0.5 * (p + q)
    return H(m) - 0.5 * (H(p) + H(q))

def tv(p, q):
    return 0.5 * float(np.abs(p - q).sum())

def wasserstein(p, q, xs, power=1):
    # 1D Wasserstein between discrete measures on xs
    cp = np.cumsum(p); cq = np.cumsum(q)
    d = np.abs(cp - cq)
    w = float((d[:-1] * np.diff(xs)).sum())
    if power == 1:
        return w
    # exact W2 for piecewise-constant quantile functions
    cp0 = np.concatenate([[0.0], np.cumsum(p)])
    cq0 = np.concatenate([[0.0], np.cumsum(q)])
    br = np.unique(np.concatenate([cp0, cq0, np.array([0.0, 1.0])]))
    tot = 0.0
    for a, b in zip(br[:-1], br[1:]):
        mid = 0.5 * (a + b)
        ip = int(np.searchsorted(cp0, mid, side="right") - 1)
        iq = int(np.searchsorted(cq0, mid, side="right") - 1)
        ip = min(max(ip, 0), len(xs) - 1); iq = min(max(iq, 0), len(xs) - 1)
        tot += (xs[ip] - xs[iq]) ** 2 * (b - a)
    return float(math.sqrt(tot))
    # unreachable approximation kept out of the exact path
    grid = np.linspace(xs[0], xs[-1], 2000)
    pp = np.interp(grid, xs, p, left=0, right=0)
    qq = np.interp(grid, xs, q, left=0, right=0)
    pp = pp / pp.sum(); qq = qq / qq.sum()
    cp = np.cumsum(pp); cq = np.cumsum(qq)
    # inverse CDFs on the fine grid
    u = np.linspace(0, 1, len(grid))
    xp = np.interp(u, cp, grid); xq = np.interp(u, cq, grid)
    return float(np.sqrt(np.mean((xp - xq) ** 2)))

def mmd(p, q, xs, sigma):
    K = np.exp(-(xs[:, None] - xs[None, :]) ** 2 / (2 * sigma ** 2))
    return float(p @ K @ p + q @ K @ q - 2 * p @ K @ q)

def stats(p, xs):
    m = float((p * xs).sum())
    v = float((p * (xs - m) ** 2).sum())
    sk = float((p * (xs - m) ** 3).sum() / (v ** 1.5 + EPS))
    support = int((p > 1e-12).sum())
    cdf = np.cumsum(p)
    q10 = float(np.interp(0.1, cdf, xs))
    q50 = float(np.interp(0.5, cdf, xs))
    q90 = float(np.interp(0.9, cdf, xs))
    return dict(mean=m, var=v, skew=sk, H=H(p), support=support,
                q10=q10, q50=q50, q90=q90)

# ---------------------------------------------------------------- gluing

def combined_kernel(Ps, stats_list, sigma_stat=None):
    n = len(Ps)
    B = np.array([[bc(Ps[i], Ps[j]) for j in range(n)] for i in range(n)])
    keys = ["mean", "var", "skew", "H", "q10", "q50", "q90"]
    Z = np.array([[s[k] for k in keys] for s in stats_list])
    Z = (Z - Z.mean(axis=0)) / (Z.std(axis=0) + EPS)
    d2 = ((Z[:, None, :] - Z[None, :, :]) ** 2).sum(axis=2)
    if sigma_stat is None:
        sigma_stat = math.sqrt(np.median(d2[d2 > 0])) if (d2 > 0).any() else 1.0
    R = np.exp(-d2 / (2 * sigma_stat ** 2))
    return B + R, B, R, sigma_stat

def kernel_pca(K, k=8):
    n = K.shape[0]
    one = np.ones((n, n)) / n
    Kc = K - one @ K - K @ one + one @ K @ one
    w, V = np.linalg.eigh(Kc)
    idx = np.argsort(w)[::-1]
    w = w[idx]; V = V[:, idx]
    pos = w > max(1e-12, w[0] * 1e-12)
    w = w[pos]; V = V[:, pos]
    coords = V * np.sqrt(w)
    return w, coords

# ---------------------------------------------------------------- gradient flow

def softmax(theta):
    z = theta - theta.max()
    e = np.exp(z)
    return e / e.sum()

def flow_to_target(p_start, p_target, xs, lam=0.3, steps=400, lr=0.05):
    """Gradient descent on theta for P_theta = softmax(theta)."""
    theta = np.log(np.maximum(p_start, 1e-6))
    target_stats = stats(p_target, xs)

    def loss(theta):
        p = softmax(theta)
        fr = fisher_rao(p, p_target) ** 2
        st = stats(p, xs)
        pen = ((st["mean"] - target_stats["mean"]) ** 2
               + (st["var"] - target_stats["var"]) ** 2
               + (st["H"] - target_stats["H"]) ** 2)
        return fr + lam * pen

    traj = [loss(theta)]
    for it in range(steps):
        g = np.zeros_like(theta)
        h = 1e-6
        for i in range(len(theta)):
            tp = theta.copy(); tp[i] += h
            tm = theta.copy(); tm[i] -= h
            g[i] = (loss(tp) - loss(tm)) / (2 * h)
        theta -= lr * g
        if it % 20 == 0:
            traj.append(loss(theta))
    return theta, traj

# ---------------------------------------------------------------- main

def main(path):
    clouds = parse_tower(path)
    if not clouds:
        print("no clouds"); return
    Emax = max(int(round(math.log(max(cl), P))) for _, _, _, cl in clouds)
    xs = np.arange(Emax + 1, dtype=float)
    Ps = [vec(cl, order, Emax) for _, order, _, cl in clouds]
    st = [stats(p, xs) for p in Ps]
    print(f"clouds: {len(Ps)}  shells: {Emax+1}  orders: "
          f"{clouds[0][1]} to {clouds[-1][1]}")
    print(f"\n{'s':>3} {'order':>12} {'k':>7} {'H':>7} {'JSD':>8} "
          f"{'TV':>7} {'W1':>7} {'W2':>7} {'MMD':>8} {'mean':>6} {'var':>7}")
    rows = []
    for i, (s, order, k, cl) in enumerate(clouds):
        p = Ps[i]
        if i == 0:
            vals = (0, 0, 0, 0, 0)
        else:
            q = Ps[i - 1]
            vals = (jsd(q, p), tv(q, p), wasserstein(q, p, xs, 1),
                    wasserstein(q, p, xs, 2), mmd(q, p, xs, 1.0))
        s_i = st[i]
        kk = k if k is not None else 0
        print(f"{s:>3} {order:>12} {kk:>7} {s_i['H']:>7.4f} {vals[0]:>8.5f} "
              f"{vals[1]:>7.4f} {vals[2]:>7.4f} {vals[3]:>7.4f} {vals[4]:>8.5f} "
              f"{s_i['mean']:>6.3f} {s_i['var']:>7.3f}")
        rows.append([s, order, kk, s_i['H'], *vals, s_i['mean'], s_i['var'],
                     s_i['skew'], s_i['support'], s_i['q10'], s_i['q50'], s_i['q90']])
    with open("cloud_geometry_stats.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["s", "order", "k", "H", "JSD", "TV", "W1", "W2", "MMD",
                    "mean", "var", "skew", "support", "q10", "q50", "q90"])
        w.writerows(rows)
    K, B, R, sig = combined_kernel(Ps, st)
    wv, coords = kernel_pca(K, 8)
    print(f"\ncombined kernel BC + RBF(statistics), sigma_stat={sig:.3f}")
    print("kernel PCA spectrum (top 8):")
    tot = wv.sum()
    print("  " + ", ".join(f"{x/tot:.4f}" for x in wv[:8]))
    print("  participation ratio:", (wv.sum() ** 2) / (wv ** 2).sum())
    print("\nfirst three kernel-PCA coordinates of the tower clouds:")
    for i in range(len(Ps)):
        print(f"  s={clouds[i][0]:>2}  " + "  ".join(f"{coords[i,j]:+.4f}"
                                                    for j in range(min(3, coords.shape[1]))))
    # gradient flow from the last parent to the last child
    if len(Ps) >= 2:
        theta, traj = flow_to_target(Ps[-2], Ps[-1], xs)
        print(f"\ngradient flow on softmax logits, last lift:")
        print(f"  initial loss {traj[0]:.6f}  final loss {traj[-1]:.6f}"
              f"  trajectory points {len(traj)}")
        print("  loss trajectory:", ", ".join(f"{x:.4f}" for x in traj[::4]))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tower_base12_fisher.out")
