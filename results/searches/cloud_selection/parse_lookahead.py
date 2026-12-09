#!/usr/bin/env python3
"""Parse the lookahead tower output and compare with the Fisher benchmark."""
import re, math, sys

def parse(path):
    text = open(path, errors="replace").read()
    blocks = re.split(r"LEVEL ", text)[1:]
    rows = []
    for b in blocks:
        m = re.match(r"s (\d+) order (\d+) k (\d+) D (\d+) minS0 (\d+) nmin (\d+)", b)
        if not m: continue
        r = dict(s=int(m.group(1)), order=int(m.group(2)), k=int(m.group(3)),
                 D=int(m.group(4)), S0=int(m.group(5)), nmin=int(m.group(6)))
        ch = re.search(r"CHOSEN code (\d+) rank (\d+) rankQ (\d+) S0 (\d+) S1 (\d+) childD (\d+)", b)
        if ch:
            r.update(code=int(ch.group(1)), rank=int(ch.group(2)),
                     rankQ=int(ch.group(3)), S0=int(ch.group(4)),
                     S1=int(ch.group(5)), childD=int(ch.group(6)))
        ck = re.search(r"CHILD k (\d+) nextk (\d+) BC ([-0-9.eE+]+) stepms (\d+)", b)
        if ck:
            r.update(childk=int(ck.group(1)), nextk=int(ck.group(2)),
                     BC=float(ck.group(3)), stepms=int(ck.group(4)))
        rows.append(r)
    return rows

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "/tmp/cloud_tower_lookahead.out"
    rows = parse(path)
    print(f"{'s':>3} {'k':>7} {'D':>3} {'S0':>6} {'S1':>6} {'nextk':>8} {'BC':>9} {'eta':>6} {'S1/k':>6}")
    for r in rows:
        eta = math.log(r['k']) / math.log(3 ** r['s'])
        s1k = r.get('S1', float('nan')) / r.get('childk', 1)
        print(f"{r['s']:>3} {r['k']:>7} {r['D']:>3} {r.get('S0',''):>6} "
              f"{r.get('S1',''):>6} {r.get('nextk',''):>8} "
              f"{r.get('BC',float('nan')):>9.5f} {eta:>6.3f} {s1k:>6.3f}")
