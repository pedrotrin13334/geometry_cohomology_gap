#!/usr/bin/env python3
"""First transition tables of the cloud automaton.

Reads the per-cocycle two-level profiles and groups the candidates into
cloud states.  A state is a child cloud.  The fibre of a state is the
set of cocycles of the parent that produce it.  The transition is the
minimum-split lift.  The table records, for each state, the fibre size,
the split count, the transport budgets and the next state.

Usage: cloud_automaton.py candidate_clouds.out <parent order> <parent cloud>
       cloud_automaton.py candidate_clouds_base.out 81 "27:72,81:9"
"""
import re, sys, collections

def parse_std(path):
    rows = []
    for line in open(path, errors="replace"):
        if not line.startswith("ROW "):
            continue
        head, rest = line.split(" CLOUD ", 1)
        c1s, c2s = rest.split(" CLOUD2 ", 1)
        d = {}
        for m in re.finditer(r"([A-Z0-9]+) (-?\d+)", head):
            d[m.group(1)] = int(m.group(2))
        d['cloud1'] = c1s.strip()
        d['cloud2'] = c2s.strip()
        rows.append(d)
    return rows

def cloud_str(spec):
    return ", ".join(f"{a}:{b}" for a, b in re.findall(r"\[\s*(\d+)\s*,\s*(\d+)\s*\]", spec))

def main(path, porder, pcloud):
    rows = parse_std(path)
    if not rows:
        print("no rows"); return
    states = collections.OrderedDict()
    for r in rows:
        key = r['cloud1']
        states.setdefault(key, []).append(r)
    print(f"parent cloud (order {porder}): {pcloud}")
    print(f"candidates: {len(rows)}  child cloud states: {len(states)}")
    print()
    print(f"{'state':>5} {'fibre':>7} {'S0':>4} {'M0':>6} {'C10':>10} "
          f"{'S1':>4} {'M1':>6} {'C11':>10}  child cloud")
    final = collections.Counter()
    for i, (key, rs) in enumerate(states.items(), 1):
        s0 = {r['S0'] for r in rs}
        s1 = {r['S1'] for r in rs}
        m0 = {r['M0'] for r in rs}
        m1 = {r['M1'] for r in rs}
        c10 = {r['C10'] for r in rs}
        c11 = {r['C11'] for r in rs}
        fcloud = {r['cloud2'] for r in rs}
        print(f"{i:>5} {len(rs):>7} {min(s0):>4} {min(m0):>6} {min(c10):>10} "
              f"{min(s1):>4} {min(m1):>6} {min(c11):>10}  {cloud_str(key)}")
        assert len(s0) == 1 and len(s1) == 1 and len(fcloud) == 1, (i, s0, s1, len(fcloud))
        final[next(iter(fcloud))] += 1
    print()
    print("transitions to final clouds:")
    for f, n in final.items():
        print(f"  {n} state(s) -> {cloud_str(f)}")
    print()
    print("state fibres sum to", sum(len(v) for v in states.values()))
    # two-level invariants across states
    print("\nper-state two-level budgets:")
    for i, (key, rs) in enumerate(states.items(), 1):
        r = rs[0]
        print(f"  state {i}: S0+S1={r['S0']+r['S1']} "
              f"M0+M1={r['M0']}+{r['M1']} C10+C11={r['C10']}+{r['C11']}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
