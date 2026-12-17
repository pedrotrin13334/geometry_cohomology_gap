#!/usr/bin/env python3
"""G2 audit: delayed/derived kernel obstructions for standard cyclic seeds.

Checks:
1. Inversion parity equations for q=5,9,11 standard even-flip actions:
   for every even translation mask v and every rotation part d, decompose
   sigma=(v,h^d) on the 2q letters into cycles and test whether a
   C_q-valued vector constant on sigma-cycles can satisfy the M-inversion
   relation k(a) = -k(M a) modulo q (M = weight-2 translation mask of the
   seed).  A nonzero solution exists iff the signed cycle graph has a
   bipartite/free component; otherwise all k=0.
2. q=11 pure-V level-2 order of H (should be 11, so H^11=1 and no
   delayed q-kernel element in that family), compared with the known T0
   candidate H order 121.
3. Relator length accounting for the standard presentation of
   P=V semidirect C_q: short (<=8) vs long (>8) root relators among
   h^q, m^2, commutators [m,m^{h^k}], and module product relations.
"""
import json, math, os, sys
from collections import defaultdict
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "results", "searches", "cloud_selection"))
import automata_c


def parity_check(q, maskpair):
    A = 2 * q
    MASK_M = (1 << maskpair[0]) | (1 << maskpair[1])

    def idx(i, b):
        return 2 * (i % q) + b

    def perm_sigma(v, rot):
        p = [0] * A
        for i in range(q):
            for b in range(2):
                p[idx(i, b)] = idx(i + rot, b ^ ((v >> i) & 1))
        return p

    def cycles(p):
        seen = [False] * A
        cid = [None] * A
        cs = []
        for a in range(A):
            if not seen[a]:
                cyc = []
                x = a
                while not seen[x]:
                    seen[x] = True
                    cyc.append(x)
                    x = p[x]
                j = len(cs)
                cs.append(cyc)
                for y in cyc:
                    cid[y] = j
        return cs, cid

    Mp = perm_sigma(MASK_M, 0)
    Minv = [0] * A
    for a in range(A):
        Minv[Mp[a]] = a
    even_masks = [v for v in range(1 << q) if bin(v).count("1") % 2 == 0]
    rows = []
    nonzero_rot_bad = []
    rot0_bad_examples = []
    for rot in range(q):
        bad_count = 0
        max_free = 0
        example = None
        for v in even_masks:
            p = perm_sigma(v, rot)
            cs, cid = cycles(p)
            nc = len(cs)
            adj = defaultdict(list)
            for a in range(A):
                u = cid[a]
                w = cid[Minv[a]]
                adj[u].append((w, 1))
                adj[w].append((u, 1))
            color = {}
            free = 0
            for start in range(nc):
                if start in color:
                    continue
                color[start] = 0
                stack = [start]
                odd = False
                while stack:
                    u = stack.pop()
                    for w, par in adj[u]:
                        np_ = color[u] ^ par
                        if w in color:
                            if color[w] != np_:
                                odd = True
                        else:
                            color[w] = np_
                            stack.append(w)
                if not odd:
                    free += 1
            if free > 0:
                bad_count += 1
                if free > max_free:
                    max_free = free
                if example is None:
                    example = (v, nc, free)
        rows.append({"rotation": rot, "even_masks": len(even_masks),
                     "masks_with_nonzero_solution": bad_count,
                     "max_free_components": max_free, "example": example})
        if rot != 0 and bad_count > 0:
            nonzero_rot_bad.append({"rot": rot, "example": example})
        if rot == 0 and bad_count > 0:
            rot0_bad_examples.append({"masks": bad_count, "example": example})
    return {
        "q": q, "mask_pairs": list(maskpair), "alphabet": A,
        "rows": rows,
        "nonzero_rotation_solution_exists": bool(nonzero_rot_bad),
        "rot0_solution_examples": rot0_bad_examples,
    }


def q11_pure_v_H_order():
    A = 22
    A2 = A * A

    def idx(i, b):
        return 2 * (i % 11) + b
    Hroot = [idx((a // 2) + 1, a % 2) for a in range(A)]
    Mroot = [idx(a // 2, 1 - (a % 2)) if (a // 2) in (0, 1) else a for a in range(A)]
    idp = list(range(A))
    outs = [idp, Hroot, Mroot]
    AH = [0, 2, 3, 6, 11, 13, 14, 15, 16, 18]
    AM = [7, 8, 9, 10, 12, 13, 15, 16, 17, 18]
    trans = [[0] * A,
             [2 if a in AH else 0 for a in range(A)],
             [2 if a in AM else 0 for a in range(A)]]
    pl2 = automata_c.level_perms(A, 3, trans, outs, 2)
    H2 = np.array(pl2[1], dtype=np.int32)
    M2 = np.array(pl2[2], dtype=np.int32)
    id2 = np.arange(A2, dtype=np.int32)
    x = id2.copy()
    order = None
    for k in range(1, 3000):
        x = H2[x]
        if np.array_equal(x, id2):
            order = k
            break
    return {"H_order_level2": order, "H11_identity": order == 11,
            "M2_order2": bool(np.array_equal(M2[M2], id2))}


def main():
    out = {
        "inversion_parity": [],
        "pure_v_q11": q11_pure_v_H_order(),
        "relator_lengths": {
            "q11_standard": {
                "short_le_8": ["m^2 (len 2)", "[m,m^h] (len 8)"],
                "long_gt_8": ["h^11 (len 11)",
                              "[m,m^{h^k}] k=2..5 (len 4k+4 >= 12)",
                              "module product prod_{i=0}^{10} m_i (long)"],
            },
            "q9_standard_mask0_3": {
                "short_le_8": ["m^2 (len 2)", "[m,m^h] (len 8)"],
                "long_gt_8": ["h^9 (len 9)",
                              "[m,m^{h^k}] k>=2 (len >= 12)",
                              "3 module product relations (length > 8)"],
            },
        },
    }
    for q, mask in [(5, (0, 1)), (9, (0, 3)), (11, (0, 1))]:
        out["inversion_parity"].append(parity_check(q, mask))
    path = os.path.join(ROOT, "output", "g2_delayed_kernel_audit.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
