#!/usr/bin/env python3
"""Statistical geometry of the clouds along a tower output.

Parses PARENTCLOUD/CHILDCLOUD lines, treats each cloud as a probability
measure on the shell line (centralizer sizes), and computes entropy,
Jensen-Shannon divergence, total variation and Wasserstein-1 distance.
"""
import re, math, sys, csv

def parse_cloud(s):
    return [(int(a), int(b)) for a, b in re.findall(r"\[\s*(\d+)\s*,\s*(\d+)\s*\]", s)]

def dist(spec, n):
    return {c: m/n for c, m in spec}

def entropy(P):
    return -sum(p*math.log(p) for p in P.values() if p > 0)

def jsd(P, Q):
    keys = set(P) | set(Q)
    M = {k: 0.5*(P.get(k,0)+Q.get(k,0)) for k in keys}
    return entropy(M) - 0.5*(entropy(P)+entropy(Q))

def total_variation(P, Q):
    keys = set(P) | set(Q)
    return 0.5*sum(abs(P.get(k,0)-Q.get(k,0)) for k in keys)

def mean_var(P):
    m = sum(c*p for c, p in P.items())
    v = sum((c-m)**2*p for c, p in P.items())
    return m, v

def wasserstein1(P, Q):
    keys = sorted(set(P) | set(Q))
    cp = cq = 0.0
    w = 0.0
    for i, k in enumerate(keys):
        cp += P.get(k, 0.0)
        cq += Q.get(k, 0.0)
        if i+1 < len(keys):
            w += abs(cp-cq)*(keys[i+1]-k)
    return w

path = sys.argv[1] if len(sys.argv) > 1 else "tower_base12_fisher.out"
text = open(path, errors="replace").read()
parents = re.findall(r"PARENTCLOUD (\[.*?\])\s*\n", text)
children = re.findall(r"CHILDCLOUD (\[.*?\])\s*\nBC ", text)
levels = re.findall(r"LEVEL s (\d+) order (\d+) k (\d+)", text)
rows = []
for i, ((s, order, k), ps, cs) in enumerate(zip(levels, parents, children)):
    P = dist(parse_cloud(ps), int(order))
    C = dist(parse_cloud(cs), 3*int(order))
    sf = s
    mP, vP = mean_var(P)
    mC, vC = mean_var(C)
    W = wasserstein1(P, C)
    rows.append(dict(s=int(s), k=int(k), H_P=entropy(P), H_C=entropy(C),
                     JSD=jsd(P, C), TV=total_variation(P, C), W1=W,
                     W1_rel=W/(3*int(order)), mean_P=mP, mean_C=mC,
                     var_P=vP, var_C=vC))
print(f"{'s':>3} {'k':>8} {'H_P':>7} {'H_C':>7} {'JSD':>8} {'TV':>7} {'W1':>9} {'W1/|G|':>9}")
for r in rows:
    print(f"{r['s']:>3} {r['k']:>8} {r['H_P']:>7.4f} {r['H_C']:>7.4f} "
          f"{r['JSD']:>8.5f} {r['TV']:>7.4f} {r['W1']:>9.1f} {r['W1_rel']:>9.2e}")
out = path.rsplit(".",1)[0] + "_stats.csv"
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["s","k","H_P","H_C","JSD","TV","W1",
                                     "W1_rel","mean_P","mean_C","var_P","var_C"])
    w.writeheader(); w.writerows(rows)
print("written", out)
