#!/usr/bin/env python3
"""Audit relator-delayed Mealy candidate over the faithful degree-18 action
of the near-miss affine seed G = F_2^6 semidirect C_9 (order 576).

Root action: pairs (i,b), i mod 9, b in {0,1}; h shifts i by +1; the
translation m flips the two pairs encoded by mask w=0b1001 (pairs 0 and 3),
chosen in the 6-dimensional irreducible C_9-invariant even-flip submodule.

States {I,H,M}: M-sections M everywhere (M is a global involution);
H-sections H on pair 0 and I elsewhere.  B8 has size 490 (stage-1 ball
metrics pass).  G_2^ab = C_81 via GAP; M has order 2, so M maps trivially
and H maps to a generator; (root P-class, H-exponent mod 81) takes 21
distinct values on B8, proving E_cl^{G_3}(B8) >= 21 > 16.
"""
import json, math, os, subprocess, sys, tempfile
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c

A = 18
A2 = A * A
A3 = A ** 3
W_MASK = 0b1001


def idx(i, b):
    return 2 * (i % 9) + b


def rot_mask(m, d=1):
    d %= 9
    out = 0
    for i in range(9):
        if (m >> i) & 1:
            out |= 1 << ((i + d) % 9)
    return out


Hroot = [0] * A
Mroot = [0] * A
for i in range(9):
    for b in range(2):
        a = idx(i, b)
        Hroot[a] = idx(i + 1, b)
        Mroot[a] = idx(i, b ^ ((W_MASK >> i) & 1))

idp = list(range(A))
outs = [idp, Hroot, Mroot]
Tpair0 = {idx(0, 0), idx(0, 1)}
dh = [1 if a in Tpair0 else 0 for a in range(A)]  # H self-sections on pair 0
dm = [2] * A  # M sections M everywhere
trans = [[0] * A, dh, dm]


def gap_abelian_invariants(H2, M2):
    script = [
        "SizeScreen([1000,100000]);;",
        "H:=PermList(%s);;" % str([int(x) + 1 for x in H2]),
        "M:=PermList(%s);;" % str([int(x) + 1 for x in M2]),
        "G:=Group(H,M);;",
        'Print(AbelianInvariants(G),"\\n");',
        "QUIT;",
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


def pclass_aff(rp):
    out0 = rp[idx(0, 0)]
    j = (out0 // 2) % 9
    if j != 0:
        return ("j", j)
    v = 0
    for i in range(9):
        out = rp[idx(i, 0)]
        pair, b = divmod(out, 2)
        if b:
            v |= 1 << i
    if v == 0:
        return ("id",)
    return ("m", min(rot_mask(v, k) for k in range(9)))


def pow_arr(p, k):
    res = np.arange(len(p), dtype=np.int32)
    base = np.asarray(p, dtype=np.int32).copy()
    while k:
        if k & 1:
            res = base[res]
        base = base[base]
        k //= 2
    return res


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
    ab = gap_abelian_invariants(pl2[1], pl2[2])

    comb_mod81 = defaultdict(set)
    for p, (eh, em) in zip(elems, exps):
        comb_mod81[pclass_aff(rootp(p))].add(eh % 81)
    lb = sum(len(v) for v in comb_mod81.values())

    H2 = np.array(pl2[1], dtype=np.int32)
    H3 = ps[1]
    id2 = np.arange(len(H2), dtype=np.int32)
    id3 = np.arange(len(H3), dtype=np.int32)
    out = {
        "candidate": "C9_degree18_pair0_relator_delayed",
        "root_group": "F_2^6 semidirect C_9, order 576, faithful degree 18",
        "ball_sizes": sizes,
        "B8": len(elems),
        "beta": math.log(len(elems)) / 8.0,
        "last_ratio": len(elems) / sizes["7"],
        "gap_abelian_invariants_G2": ab,
        "distinct_Pclass_Hexp_mod81": lb,
        "E_cl_lower_bound": lb,
        "E_cl_le_16": lb <= 16,
        "H_81_identity_level2": bool(np.array_equal(pow_arr(H2, 81), id2)),
        "H_81_identity_level3": bool(np.array_equal(pow_arr(H3, 81), id3)),
        "level_growth_witness_H81": bool(
            np.array_equal(pow_arr(H2, 81), id2)
            and not np.array_equal(pow_arr(H3, 81), id3)
        ),
        "note": (
            "G2^ab=C81 and M maps trivially, so H maps to a generator; "
            "(root P-class, H-exp mod81) takes 21 values on B8. Hence "
            "E_cl^{G3}(B8)>=21>16; candidate ruled out."
        ),
    }
    path = os.path.join(ROOT, "output", "relator_delayed_C9_degree18_audit.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
