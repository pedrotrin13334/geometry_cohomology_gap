#!/usr/bin/env python3
"""Parametrized transport envelope of the tower paths.

Each lift is parametrized by the split class count a = 1 + S (identity
included) and the parent class number k.  The exact transport law is

    k(E) = k(Q) + (p-1) a,        W1 = (p-1) a.

A path is subexponential in the level when a/k -> 0.  The script reports,
for every tower output, the density k = |G|^rho, the split ratio a/k and
the log-log slope of a against k, which is the empirical transport
exponent theta in a = O(k^theta).  It also reports the smallest constant
A(theta) with a <= A k^theta on the pooled full-tower levels.
"""
import re, sys, glob, math

P = 3

def lifts(path):
    text = open(path, errors="replace").read()
    out = []
    parentk = None
    for line in text.splitlines():
        m = re.match(r"LEVEL s (\d+) order (\d+) k (\d+)", line)
        if m:
            parentk = int(m.group(3)); order = int(m.group(2)); s = int(m.group(1))
            continue
        m = re.match(r"CHILD k (\d+) S (\d+)", line)
        if m and parentk is not None:
            kE = int(m.group(1)); S = int(m.group(2))
            out.append(dict(s=s, order=order, k=parentk, kE=kE, S=S, a=1 + S))
            parentk = kE
    return out

def slope(xs, ys):
    n = len(xs)
    if n < 2: return float('nan')
    mx = sum(xs)/n; my = sum(ys)/n
    num = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
    den = sum((x-mx)**2 for x in xs)
    return num/den if den else float('nan')

def main(files):
    pooled = []
    print(f"{'file':>34} {'lev':>4} {'lastord':>11} {'k':>7} {'rho':>6} "
          f"{'amin':>5} {'amax':>5} {'a/k':>7} {'theta':>6}")
    for f in files:
        L = lifts(f)
        if len(L) < 3: continue
        ks = [r['k'] for r in L]; a = [r['a'] for r in L]
        ratios = [x/y for x, y in zip(a, ks)]
        last = L[-1]
        rho = math.log(last['kE'])/math.log(P*last['order'])
        th = slope([math.log(k) for k in ks], [math.log(x) for x in a])
        print(f"{f.split('/')[-1]:>34} {len(L):>4} {P*last['order']:>11} "
              f"{last['kE']:>7} {rho:>6.4f} {min(a):>5} {max(a):>5} "
              f"{sum(ratios)/len(ratios):>7.4f} {th:>6.3f}")
        if len(L) >= 10:  # full runs only
            pooled += [(r['k'], r['a'], f) for r in L]
    print("\npooled full-tower points:", len(pooled))
    print(f"{'theta':>6} {'A_min':>10}  (a <= A k^theta)")
    for th in [0.6, 0.7, 0.8, 0.9, 0.95, 1.0]:
        A = max(x/(k**th) for k, x, f in pooled)
        print(f"{th:>6.2f} {A:>10.4g}")
    # best sustained ratios: the last three levels of each full run
    print("\nlate split ratios (last three lifts of each full run):")
    for f in files:
        L = lifts(f)
        if len(L) >= 10:
            tail = ", ".join(f"{r['a']/r['k']:.3f}" for r in L[-3:])
            print(f"  {f.split('/')[-1]:>34}  {tail}")

if __name__ == "__main__":
    files = sys.argv[1:] or sorted(glob.glob("tower_*.out"))
    main(files)
