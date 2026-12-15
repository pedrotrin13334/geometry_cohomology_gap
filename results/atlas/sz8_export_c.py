#!/usr/bin/env python3
"""Export the Sz8-Sz8 tower data for the C core.

Files:
  /tmp/fam/sz8_classes.bin   count, then per element 65 uint8 perm
                             followed by one uint8 class id
  /tmp/fam/sz8_sz8_tower.bin N, then X[N], Y[N] as uint32
"""

import importlib.util
import struct
import sys

sys.argv = ['x', '6']
spec = importlib.util.spec_from_file_location(
    "sz", "sz_tower_census.py")
sz = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sz)

g1 = sz.perm_from_matrix(sz.M1)
g2 = sz.perm_from_matrix(sz.M2)
order, ncls, table = sz.class_table([g1, g2], 65)
labels = sorted(set(table.values()))
lid = {L: i for i, L in enumerate(labels)}

with open('/tmp/fam/sz8_classes.bin', 'wb') as f:
    f.write(struct.pack('<I', len(table)))
    for perm, lab in table.items():
        f.write(bytes(perm))
        f.write(struct.pack('<B', lid[lab]))

sz8 = dict(m=65, local_gens=[list(g1), list(g2)],
           pattern=['base', 'all'],
           class_fn=lambda P, m: table[tuple(int(v) for v in P)],
           name='Sz8')
X, Y = sz.engine.build_gens([sz8, sz8])
N = len(X)
with open('/tmp/fam/sz8_sz8_tower.bin', 'wb') as f:
    f.write(struct.pack('<I', N))
    f.write(struct.pack('<%dI' % N, *X))
    f.write(struct.pack('<%dI' % N, *Y))

print("order %d classes %d labels %d points %d" % (order, ncls, len(labels), N))
