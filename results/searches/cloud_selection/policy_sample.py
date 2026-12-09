#!/usr/bin/env python3
"""Summarize a sample of fibre-choice policies.

For each tower output, extract the first full split (k(E) = p k(Q))
and the class number at the target order 3^17, which is the child of
the s=16 lift.  Print a table and the distribution of first-full-split
levels.

Usage: policy_sample.py target_k tower1.out tower2.out ...
"""
import re, sys, statistics

P = 3

def lifts(path):
    text = open(path, errors="replace").read()
    out = []
    s = k = None
    for line in text.splitlines():
        m = re.match(r"LEVEL s (\d+) order (\d+) k (\d+)", line)
        if m:
            s, k = int(m.group(1)), int(m.group(3))
            continue
        m = re.match(r"CHILD k (\d+) S (\d+)", line)
        if m and s is not None:
            kE = int(m.group(1))
            out.append(dict(s=s, k=k, kE=kE, full=(kE == P * k)))
            k = kE
    return out

def main(target, files):
    rows = []
    for f in files:
        L = lifts(f)
        if not L:
            continue
        first = next((r for r in L if r["full"]), None)
        # target k is the child of the s=16 lift; partial paths are flagged
        tgt = None
        for r in L:
            if r["s"] == 16:
                tgt = r["kE"]
        complete = tgt is not None
        if not complete:
            tgt = L[-1]["kE"]
        off = re.search(r"offs_(\d+)\.out", f)
        rows.append(dict(off=off.group(1) if off else f, first=first, tgt=tgt,
                         complete=complete, last=L[-1], path=[r["kE"] for r in L]))
    print(f"{'offset':>8} {'first full split':>18} {'k(3^17)':>9} {'status':>7}")
    for r in sorted(rows, key=lambda x: int(x["off"])):
        fs = f"s={r['first']['s']}" if r["first"] else "none"
        if not r["complete"]:
            status = "partial"
            print(f"{r['off']:>8} {fs:>18} {'-':>9} {status:>7} "
                  f"(last k={r['tgt']} at 3^{r['last']['s']+1})")
            continue
        status = "WINS" if r["tgt"] < target else "dead"
        print(f"{r['off']:>8} {fs:>18} {r['tgt']:>9} {status:>7}")
    print()
    splits = [r["first"]["s"] for r in rows if r["first"]]
    if splits:
        print(f"first full-split levels: min {min(splits)} max {max(splits)} "
              f"median {statistics.median(splits)}")
        from collections import Counter
        print("distribution:", dict(sorted(Counter(splits).items())))
    full = [r for r in rows if r["complete"]]
    print(f"policies: {len(rows)}  complete: {len(full)}  winners below {target}: "
          f"{sum(1 for r in full if r['tgt'] < target)}")
    if full:
        best = min(full, key=lambda r: r["tgt"])
        print(f"best complete target k: {best['tgt']} at offset {best['off']}")

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1395,
         sys.argv[2:])
