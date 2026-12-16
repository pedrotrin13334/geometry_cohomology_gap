#!/usr/bin/env python3
"""Audit relator-delayed Mealy candidate over the degree-22 C11 root action.

States {I,H,M}: roots identity, sigma_h (11-cycle on pairs), sigma_m
(flip pairs 0 and 1).  M-sections are M at every letter (so M is a
global involution).  H-sections are H on the two letters of pair 0 and I
elsewhere.  This is the T={0} pair-support relator-delayed candidate.

Outputs level-3 ball statistics, cycle-type count, P-conjugacy class
distribution, and an abelianization lower bound on E_cl(B8):
G_2^ab has invariants [121] (GAP), M has order 2 hence trivial image,
H maps to a generator of C121, and (P-class, H-exponent mod 121) takes
22 distinct values on B8.  Hence E_cl(B8) >= 22 > 16.
"""
import json, math, os, subprocess, sys, tempfile
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c

N = 22
N2 = N * N
N3 = N * N * N


def idx(i, b):
    return 2 * (i % 11) + (b & 1)


def pt(a):
    return a // 2, a % 2


idp = list(range(N))
Hroot = [idx(pt(a)[0] + 1, pt(a)[1]) for a in range(N)]
Mroot = [idx(pt(a)[0], 1 - pt(a)[1]) if pt(a)[0] in (0, 1) else a for a in range(N)]
outs = [idp, Hroot, Mroot]

# T={0}: H-section H on pair 0 (letters 0,1), I elsewhere; M-section M always.
dh = [1 if pt(a)[0] == 0 else 0 for a in range(N)]
dm = [2] * N
trans = [[0] * N, dh, dm]


def cyc_type(p):
    n = len(p)
    seen = np.zeros(n, dtype=bool)
    lens = []
    p = np.asarray(p, dtype=np.int32)
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            lens.append(l)
    return tuple(sorted(lens))


def rootp(p):
    return tuple(int(p[a * N2]) // N2 for a in range(N))


def pclass(rp):
    j = pt(rp[0])[0] % 11
    if j != 0:
        return ("j", j)
    m = 0
    for i in range(11):
        a = idx(i, 0)
        _, b2 = pt(rp[a])
        m |= (b2 & 1) << i
    if m == 0:
        return ("id",)
    best = min(tuple((m >> ((i + k) % 11)) & 1 for i in range(11)) for k in range(11))
    return ("m", best)


def gap_abelian_invariants(H2, M2):
    script = [
        "SizeScreen([1000,100000]);;",
        "H:=PermList(%s);;" % str([int(x) + 1 for x in H2]),
        "M:=PermList(%s);;" % str([int(x) + 1 for x in M2]),
        "G:=Group(H,M);;",
        "Print(AbelianInvariants(G),\"\\n\");",
        "QUIT;",
    ]
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as f:
        f.write("\n".join(script))
        path = f.name
    try:
        out = subprocess.run(
            ["gap", "-q", path], capture_output=True, text=True, timeout=120
        )
    finally:
        os.unlink(path)
    line = [l for l in out.stdout.splitlines() if l.startswith("[")]
    if not line:
        raise RuntimeError("GAP abelianization failed: " + out.stderr[-500:])
    return json.loads(line[-1].replace(" ", ""))


def main():
    pl = automata_c.level_perms(N, 3, trans, outs, 3)
    ps = [np.array(p, dtype=np.int32) for p in pl]
    gens = []
    for p in ps[1:]:
        inv = np.empty_like(p)
        inv[p] = np.arange(N3, dtype=np.int32)
        gens += [(p, (1, 0)), (inv, (-1, 0))]
        # p index: ps[1]=H, ps[2]=M
    # rebuild generator list correctly with exponent increments
    gens = []
    for p, inc in [(ps[1], (1, 0)), (ps[2], (0, 1))]:
        inv = np.empty_like(p)
        inv[p] = np.arange(N3, dtype=np.int32)
        gens += [(p, inc), (inv, (-inc[0], -inc[1]))]

    ident = np.arange(N3, dtype=np.int32)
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

    # GAP check on level-2 abelianization
    pl2 = automata_c.level_perms(N, 3, trans, outs, 2)
    ab = gap_abelian_invariants(pl2[1], pl2[2])

    # P-class distribution and H-exponent mod121 lower bound
    pc_all = Counter()
    comb_mod121 = defaultdict(set)
    cts = Counter()
    for p, (eh, em) in zip(elems, exps):
        rp = rootp(p)
        pc = pclass(rp)
        pc_all[pc] += 1
        comb_mod121[pc].add(eh % 121)
        cts[cyc_type(p)] += 1

    lb_121 = sum(len(v) for v in comb_mod121.values())
    lb_11 = sum(len({e % 11 for e in v}) for v in comb_mod121.values())

    def pow_arr(p, k):
        res = np.arange(len(p), dtype=np.int32)
        base = np.asarray(p, dtype=np.int32).copy()
        while k:
            if k & 1:
                res = base[res]
            base = base[base]
            k //= 2
        return res

    H2 = np.array(pl2[1], dtype=np.int32)
    H3 = ps[1]
    ident2 = np.arange(len(H2), dtype=np.int32)
    ident3 = np.arange(len(H3), dtype=np.int32)
    level_growth_cert = bool(
        np.array_equal(pow_arr(H2, 121), ident2)
        and not np.array_equal(pow_arr(H3, 121), ident3)
    )
    b8 = len(elems)
    b7 = sizes["7"]
    out = {
        "candidate": "C11_degree22_pairT0_relator_delayed",
        "transitions": {"delta_h": dh, "delta_m": dm},
        "ball_sizes": sizes,
        "B8": b8,
        "beta": math.log(b8) / 8.0,
        "last_ratio": b8 / b7,
        "distinct_cycle_types_level3": len(cts),
        "h_type": math.log(len(cts)) / 8.0,
        "P_classes_hit": len(pc_all),
        "P_class_counts": {str(k): v for k, v in pc_all.items()},
        "gap_abelian_invariants_G2": ab,
        "H_exponent_mod11_Pclass_count": lb_11,
        "H_exponent_mod121_Pclass_count": lb_121,
        "H_order121_trivial_at_level2": bool(np.array_equal(pow_arr(H2, 121), ident2)),
        "H_order121_trivial_at_level3": bool(np.array_equal(pow_arr(H3, 121), ident3)),
        "level_growth_witness_H121": level_growth_cert,
        "E_cl_lower_bound": max(len(pc_all), lb_121),
        "E_cl_le_16": max(len(pc_all), lb_121) <= 16,
        "note": (
            "G2^ab=C121 and M has order 2, so M maps trivially and H maps to a "
            "generator; conjugacy in G3 implies equality of the projected "
            "G2^ab image. Distinct (P-class, H-exp mod121) pairs are therefore "
            "non-conjugate in G3. Lower bound exceeds 16, ruling out this candidate."
        ),
    }
    path = os.path.join(ROOT, "output", "relator_delayed_C11_pairT0_audit.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
