#!/usr/bin/env python3
"""Level-3 Gibbs action for the growing alternating tower A_7 wr G_2."""
from pathlib import Path
import itertools
HERE = Path(__file__).resolve().parent
lines = [l for l in (HERE / "family_actions.txt").read_text().splitlines() if l.startswith("ACT\t")]
def perm(name, n, gen):
    for l in lines:
        p = l.split("\t")
        if p[1] == name and int(p[3]) == n and int(p[4]) == gen:
            return [int(x) for x in p[5].split(",")]
    raise KeyError((name, n, gen))
top = [perm("growing_alt_A6_A5", 2, i) for i in (1, 2, 3, 4)]
base = [[2, 3, 1, 4, 5, 6, 7], [2, 3, 4, 5, 6, 7, 1]]  # (1,2,3), (1..7)
acts = []
for p in top:
    acts.append([(p[w - 1] - 1) * 7 + x for w in range(1, 31) for x in range(1, 8)])
for q in base:
    acts.append([(w - 1) * 7 + (q[x - 1] if w == 1 else x) for w in range(1, 31) for x in range(1, 8)])
out = []
for g, a in enumerate(acts, 1):
    out.append(f"ACT\tgrowing_alt_A6_A5_L3\t210\t3\t{g}\t" + ",".join(map(str, a)))
(HERE / "alt_l3_actions.txt").write_text("\n".join(out) + "\n")
print("generators", len(acts), "points", len(acts[0]))
