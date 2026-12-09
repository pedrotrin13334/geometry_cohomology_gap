#!/usr/bin/env python3
"""Test the shared-endpoint law on the order-81 landscape.

Parses tie_scan.out.  For every group of order 81 it groups the
cocycles by the two-level profile (S0,S1), computes the two-level
minimum, and checks whether the minimizing profiles share their final
cloud, their total moved mass and their total centralizer load.

The two-level class budget is automatic: S0+S1 = (k(F)-k(Q))/(p-1)-2.
The question is whether the geometry of the minimizing set is rigid.
"""
import re, sys, collections

def parse(path):
    rows = []
    for line in open(path, errors="replace"):
        if not line.startswith("ROW "):
            continue
        head, rest = line.split(" CLOUD ", 1)
        c1, c2 = rest.split(" CLOUD2 ", 1)
        d = {}
        m = re.match(r"ROW (\d+) (\d+) S0 (\d+) M0 (\d+) C10 (\d+) S1 (\d+) "
                     r"CODE2 (\d+) M1 (\d+) C11 (\d+)", head)
        if not m:
            continue
        (d['id'], d['code'], d['S0'], d['M0'], d['C10'],
         d['S1'], d['code2'], d['M1'], d['C11']) = map(int, m.groups())
        d['c1'] = c1.strip(); d['c2'] = c2.strip()
        rows.append(d)
    return rows

def load_scan(porder=81):
    exp = {81: '4', 243: '5', 729: '6', 2187: '7'}.get(porder, '4')
    meta = {}
    try:
        for line in open('base_scan.csv'):
            f = line.strip().split(',')
            if len(f) == 9 and f[0] == exp:
                meta[int(f[1])] = (int(f[2]), int(f[3]))
    except FileNotFoundError:
        pass
    return meta

def main(path, porder=81):
    meta = load_scan(porder)
    corder = 3 * porder
    rows = parse(path)
    by = collections.defaultdict(list)
    for r in rows:
        by[r['id']].append(r)
    print(f"groups: {len(by)}  cocycles: {len(rows)}")
    print(f"{'id':>3} {'k':>4} {'D':>3} {'min':>4} {'kF':>5} {'kF/k':>6} {'tie':>4} "
          f"{'profiles':<34} {'endpoints':>9} {'budgets':>7}")
    ties = 0; shared = 0
    for gid in sorted(by):
        rs = by[gid]
        prof = collections.defaultdict(list)
        for r in rs:
            prof[(r['S0'], r['S1'])].append(r)
        sums = {k: k[0] + k[1] for k in prof}
        mn = min(sums.values())
        opt = sorted(k for k, s in sums.items() if s == mn)
        is_tie = len(opt) > 1
        if is_tie:
            ties += 1
        finals = {k: {r['c2'] for r in prof[k]} for k in opt}
        nmass = {k: {(r['M0'], r['M1']) for r in prof[k]} for k in opt}
        nc1 = {k: {(r['C10'], r['C11']) for r in prof[k]} for k in opt}
        all_final = set().union(*finals.values()) if len(opt) > 1 else set()
        n_shared = len(all_final)
        # total moved mass including both identity classes
        mass = {k: {r['M0'] / porder + r['M1'] / corder for r in prof[k]} for k in opt}
        c1sum = {k: {r['C10'] + r['C11'] for r in prof[k]} for k in opt}
        all_mass = set().union(*mass.values())
        all_c1 = set().union(*c1sum.values())
        shared_budget = (len(all_mass) == 1 and len(all_c1) == 1)
        if is_tie and n_shared == 1:
            shared += 1
        prof_str = " ".join(f"{k}:{len(prof[k])}" for k in opt)
        k, D = meta.get(gid, (0, 0))
        kF = k + 2 * (2 + mn)
        ratio = kF / k if k else 0.0
        print(f"{gid:>3} {k:>4} {D:>3} {mn:>4} {kF:>5} {ratio:>6.3f} {str(is_tie):>5} "
              f"{prof_str:<34} {n_shared:>9} {str(shared_budget):>7}")
        if is_tie:
            for k in opt:
                print(f"      profile {k}: n={len(prof[k])} "
                      f"final clouds={len(finals[k])} "
                      f"mass={sorted(round(x, 9) for x in mass[k])} "
                      f"C1sum={sorted(c1sum[k])}")
    print(f"\nties at the two-level minimum: {ties}")
    print(f"of those, shared final cloud: {shared}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tie_scan.out",
         int(sys.argv[2]) if len(sys.argv) > 2 else 81)
