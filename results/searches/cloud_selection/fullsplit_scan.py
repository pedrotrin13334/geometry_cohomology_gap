#!/usr/bin/env python3
"""Find the first full split along a tower output.

A full split is a lift with k(E) = p k(Q), equivalently S = k(Q)-1:
every nonidentity class splits.  The script prints the class-number
path and the first level where this happens, for each tower file.
"""
import re, sys

P = 3

def parse(path):
    text = open(path, errors="replace").read()
    rows = []
    k = None; s = None; order = None
    for line in text.splitlines():
        m = re.match(r"LEVEL s (\d+) order (\d+) k (\d+)", line)
        if m:
            s, order, k = int(m.group(1)), int(m.group(2)), int(m.group(3))
            continue
        m = re.match(r"CHILD k (\d+) S (\d+)", line)
        if m and k is not None:
            kE, S = int(m.group(1)), int(m.group(2))
            rows.append(dict(s=s, order=order, k=k, kE=kE, S=S,
                             full=(kE == P * k)))
            k = kE
    return rows

def main(files):
    for f in files:
        rows = parse(f)
        if not rows:
            print(f, "no lifts")
            continue
        path = ", ".join(str(r["kE"]) for r in rows)
        first = next((r for r in rows if r["full"]), None)
        if first:
            print(f"{f.split('/')[-1]}: full split at s={first['s']} "
                  f"k {first['k']}->{first['kE']} S={first['S']}")
        else:
            print(f"{f.split('/')[-1]}: no full split to s={rows[-1]['s']}")
        print("   path:", path)

if __name__ == "__main__":
    main(sys.argv[1:])
