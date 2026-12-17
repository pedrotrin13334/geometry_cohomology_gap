#!/usr/bin/env python3
"""Audit C5⋉F2^4 degree-10 partial-self-section candidate.

Faithful degree-10 action on pairs (i,b), i mod5, b in {0,1};
h shifts i by +1; m has even flip mask 0b00011 (pairs 0,1).
States {I,H,M}: M-sections M everywhere (global involution), H-sections H
on pair0 and I elsewhere.  B8=490 passes stage-1 ball metrics; root P has
8 classes hit, depth3 cycle-type lower bound is 13-14, but ker8=4.
GAP gives G2^ab = C25; M has order2 (maps trivially), H maps to a
generator.  (root P-class, H-exponent mod25) takes 26 values on B8, so
E_cl(B8)>=26>16.
"""
import json, math, os, subprocess, sys, tempfile
from collections import defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c

A = 10
A2 = 100
A3 = 1000


def idx(i, b):
    return 2 * (i % 5) + b


def rot5(m, d=1):
    d %= 5
    out = 0
    for i in range(5):
        if (m >> i) & 1:
            out |= 1 << ((i + d) % 5)
    return out


Hroot = [0] * A
Mroot = [0] * A
for i in range(5):
    for b in range(2):
        a = idx(i, b)
        Hroot[a] = idx(i + 1, b)
        Mroot[a] = idx(i, b ^ ((0b00011 >> i) & 1))
idp = list(range(A))
outs = [idp, Hroot, Mroot]
T = {idx(0, 0), idx(0, 1)}
dh = [1 if a in T else 0 for a in range(A)]
trans = [[0] * A, dh, [2] * A]


def gap_ab(H2, M2):
    script = [
        "SizeScreen([1000,100000]);;",
        "H:=PermList(%s);;" % str([int(x) + 1 for x in H2]),
        "M:=PermList(%s);;" % str([int(x) + 1 for x in M2]),
        "G:=Group(H,M);;Print(AbelianInvariants(G),\"\\n\");QUIT;",
    ]
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as f:
        f.write("\n".join(script))
        path = f.name
    try:
        out = subprocess.run(["gap", "-q", path], capture_output=True, text=True, timeout=120)
    finally:
        os.unlink(path)
    line = [l for l in out.stdout.splitlines() if l.startswith("[")]
    return json.loads(line[-1].replace(" ", ""))


def rootp(p):
    return tuple(int(p[a * A2]) // A2 for a in range(A))


def pclass(rp):
    out0 = rp[idx(0, 0)]
    j = (out0 // 2) % 5
    if j != 0:
        return ("j", j)
    v = 0
    for i in range(5):
        out = rp[idx(i, 0)]
        pair, b = divmod(out, 2)
        if b:
            v |= 1 << i
    if v == 0:
        return ("id",)
    return ("m", min(rot5(v, k) for k in range(5)))


def main():
    pl = automata_c.level_perms(A, 3, trans, outs, 3)
    ps = [np.array(p, dtype=np.int32) for p in pl]
    gens = []
    for p, inc in [(ps[1], (1, 0)), (ps[2], (0, 1))]:
        inv = np.empty_like(p)
        inv[p] = np.arange(A3, dtype=np.int32)
        gens += [(p, inc), (inv, (-inc[0], -inc[1]))]
    ident = np.arange(A3, dtype=np.int32)
    ball = {ident.tobytes(): 0}
    elems = [ident]
    exps = [(0, 0)]
    fr = [(ident, 0, 0)]
    sizes = {}
    for r in range(1, 9):
        nxt = []
        for x, eh, em in fr:
            for g, (deh, dem) in gens:
                y = g[x]
                key = y.tobytes()
                if key not in ball:
                    ball[key] = len(elems)
                    elems.append(y)
                    exps.append((eh + deh, em + dem))
                    nxt.append((y, eh + deh, em + dem))
        fr = nxt
        sizes[str(r)] = len(elems)
    pl2 = automata_c.level_perms(A, 3, trans, outs, 2)
    ab = gap_ab(pl2[1], pl2[2])
    comb = defaultdict(set)
    rootid = tuple(range(A))
    ker = 0
    for p, (eh, em) in zip(elems, exps):
        rp = rootp(p)
        if rp == rootid:
            ker += 1
        comb[pclass(rp)].add(eh % 25)
    lb = sum(len(v) for v in comb.values())
    out = {
        "candidate": "C5_degree10_pair0_relator_delayed",
        "root_group": "F2^4 semidirect C5, order 80, faithful degree 10",
        "transitions": {"delta_h": dh, "delta_m": [2] * A},
        "ball_sizes": sizes,
        "B8": len(elems),
        "beta": math.log(len(elems)) / 8.0,
        "last_ratio": len(elems) / sizes["7"],
        "gap_abelian_invariants_G2": ab,
        "kernel_root_identity_elements_in_B8": ker - 1,
        "distinct_Pclass_Hexp_mod25": lb,
        "E_cl_lower_bound": lb,
        "E_cl_le_16": lb <= 16,
        "note": (
            "G2^ab=C25 and M maps trivially, so H maps to a generator; "
            "(root P-class, H-exp mod25) takes 26 values on B8, hence "
            "E_cl(B8)>=26>16."
        ),
    }
    path = os.path.join(ROOT, "output", "relator_delayed_C5_degree10_audit.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
