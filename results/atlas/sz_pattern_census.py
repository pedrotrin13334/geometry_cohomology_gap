#!/usr/bin/env python3
"""Pattern-sparse Sz8-Sz8 towers.

The engine's section patterns control which sections enter the ball.
'base' places a generator's local section only at the base prefix,
'all' places it at every prefix.  The standard tower is ['base',
'all'].  This script runs the four pattern combinations and reports
the ball and exact-class counts, to test whether a sparser section
placement makes the tower class-poorer.
"""

import importlib.util
import math
import sys

sys.argv = ['x', '6']
spec = importlib.util.spec_from_file_location(
    "sz", "sz_tower_census.py")
sz = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sz)
engine = sz.engine

g1 = sz.perm_from_matrix(sz.M1)
g2 = sz.perm_from_matrix(sz.M2)
_, ncls, table = sz.class_table([g1, g2], 65)
print("Sz(8) classes", ncls, flush=True)


def make_level(pattern):
    def fn(P, m, table=table):
        return table[tuple(int(v) for v in P)]
    return dict(m=65, local_gens=[list(g1), list(g2)],
                pattern=pattern, class_fn=fn,
                name='Sz8[%s]' % ','.join(pattern))


def run(tag, pattern, RMAX=5):
    lvl = make_level(pattern)
    N, rows = engine.census([lvl, lvl], RMAX)
    print("%s pattern %s points %d" % (tag, pattern, N), flush=True)
    for R, ball, inv, mx, med in rows:
        rate = math.log(inv) / R if inv > 1 else 0.0
        print("  R=%d ball=%d inv=%d maxfiber=%d medfiber=%d rate=%.3f"
              % (R, ball, inv, mx, med, rate), flush=True)
    print(flush=True)


for pat in (['base', 'all'], ['base', 'base'],
            ['all', 'all'], ['all', 'base']):
    run('sz8', pat)
