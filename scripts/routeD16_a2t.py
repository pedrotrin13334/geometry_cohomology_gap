#!/usr/bin/env python3
"""Route D16 audit for a2t_a15: exact involution z=xy^{-1}, all-n
triviality of rigid stabilizers, and finite-level kernel recurrence.

Writes output/routeD16_a2t.json only.  Light, single-threaded.
"""

from __future__ import annotations

import collections
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD16_a2t.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import routeD15_audit as D15  # noqa: E402
import routeD14_audit as D14  # noqa: E402


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inv_perm(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def ev_std(aut, word, n):
    N = 3 ** n
    gs = [aut.level_perm(s, n) for s in range(2)]
    p = tuple(range(N))
    for s, sg in reversed(word):
        g = gs[s] if sg > 0 else inv_perm(gs[s])
        p = compose(g, p)
    return p


def sections_of_perm(p, n):
    M = 3 ** (n - 1)
    root = tuple(p[a * M] // M for a in range(3))
    secs = []
    for a in range(3):
        b = root[a]
        secs.append(tuple(p[a * M + s] - b * M for s in range(M)))
    return root, tuple(secs)


def closure_set(gs, N, cap=20000):
    ids = tuple(range(N))
    H = {ids}
    q = collections.deque([ids])
    while q:
        p = q.popleft()
        for g in gs:
            np = compose(g, p)
            if np not in H:
                H.add(np)
                q.append(np)
                if len(H) > cap:
                    raise RuntimeError("closure cap exceeded")
    return H


def z_checks(aut):
    x = (0, 1)
    y = (1, 1)
    z = ((0, 1), (1, -1))  # x y^{-1}
    rows = {}
    for n in (2, 3, 4):
        N = 3 ** n
        M = 3 ** (n - 1)
        pz = ev_std(aut, z, n)
        root, secs = sections_of_perm(pz, n)
        pzprev = ev_std(aut, z, n - 1)
        rows[str(n)] = {
            "root_perm": list(root),
            "sections_all_equal_z_prev": [sec == pzprev for sec in secs],
            "z_squared_identity": compose(pz, pz) == tuple(range(N)),
        }
    # y recursion y=(y,y,x) with x=z y
    rows_y = {}
    for n in (3, 4):
        py = ev_std(aut, (y,), n)
        root, secs = sections_of_perm(py, n)
        M = 3 ** (n - 1)
        px = ev_std(aut, (x,), n - 1)
        py_prev = ev_std(aut, (y,), n - 1)
        rows_y[str(n)] = {
            "root_perm": list(root),
            "sections_equal_(y,y,x)": (
                secs[0] == py_prev and secs[1] == py_prev and secs[2] == px),
        }
    return {
        "z_word": "x y^-1",
        "z_checks": rows,
        "y_recursion_checks": rows_y,
        "proof": (
            "In standard product convention, y^{-1} has sections "
            "(y^{-1}, x^{-1}, y^{-1}) and root tau=(1 2). Hence "
            "z=x y^{-1} has root tau=(0 2) and sections "
            "(z, y x^{-1}, z)=(z,z^{-1},z). Thus z^2 has root id and "
            "sections (z^2,z^{-2},z^2). If w=z^2 were nontrivial, let m "
            "be its minimal nontrivial level (m>=2 since root id); a "
            "moved word a.u of length m yields a moved suffix u of "
            "length m-1 by section w at branch a (a section is w or "
            "w^{-1}), contradicting minimality. Hence z^2=1, z^{-1}=z, "
            "and z=(z,z,z) with root (0 2)."),
        "label": "PROVED",
    }


def block_support(p, n):
    N = 3 ** n
    movs = []
    for v in range(N // 3):
        arr = [p[3 * v + j] - 3 * v for j in range(3)]
        if arr != [0, 1, 2]:
            movs.append(v)
    tops = sorted(set(v // (3 ** (n - 2)) for v in movs))
    return movs, tops


def kernel_structure(levels=(3, 4, 5)):
    aut = D15.a2t_aut()
    data = {}
    groups = {}
    for n in levels:
        N = 3 ** n
        gs = [aut.level_perm(s, n) for s in range(2)]
        G = closure_set(gs, N, cap=20000)
        groups[n] = (G, tuple(range(N)))
        K = [p for p in G if all(p[i] // 3 == i // 3 for i in range(N))]
        entries = {}
        blocks = {}
        for p in K:
            ids = groups[n][1]
            if p == ids:
                continue
            movs, tops = block_support(p, n)
            entries[p] = {"moved_parents": len(movs), "top_branches": tops}
            if len(tops) == 1:
                blocks[tops[0]] = p
        data[str(n)] = {
            "group_order": len(G),
            "kernel_order": len(K),
            "nonzero_elements": [
                {"moved_parents": e["moved_parents"],
                 "top_branches": e["top_branches"]}
                for e in entries.values()
            ],
            "single_branch_block_count": len(blocks),
            "single_branch_block_orders": {
                str(a): D15.perm_order(blocks[a]) for a in sorted(blocks)
            },
        }
        data[str(n)]["_K"] = K
        data[str(n)]["_blocks"] = blocks
    # recurrence checks
    rec = {}
    # n=4: K4 blocks sections in K3; K3 nonzero elements are complement-supported
    ids3 = groups[3][1]
    u3 = {}
    for p in data["3"]["_K"]:
        if p == ids3:
            continue
        _, tops = block_support(p, 3)
        if len(tops) == 2:
            missing = ({0, 1, 2} - set(tops)).pop()
            u3[missing] = p
    # verify section at a of K4 branch-a block equals u3[a]
    ids4 = groups[4][1]
    blocks4 = data["4"]["_blocks"]
    u4 = {}
    for a in range(3):
        # product of the two complement branch blocks
        others = [b for b in range(3) if b != a]
        u4[a] = compose(blocks4[others[0]], blocks4[others[1]])
    sec4 = {}
    for a in range(3):
        p = blocks4[a]
        M = 3 ** 3
        sec = tuple(p[a * M + s] - a * M for s in range(M))
        sec4[str(a)] = {
            "equals_u3_complement": sec == u3.get(a),
            "section_is_in_K3": sec in data["3"]["_K"],
        }
    # n=5 section at a equals u4[a]
    blocks5 = data["5"]["_blocks"]
    sec5 = {}
    for a in range(3):
        p = blocks5[a]
        M = 3 ** 4
        sec = tuple(p[a * M + s] - a * M for s in range(M))
        sec5[str(a)] = {
            "equals_complement_product_in_K4": sec == u4[a],
            "section_is_in_K4": sec in data["4"]["_K"],
            "section_moved_parents": len(block_support(sec, 4)[0]),
        }
    rec = {
        "K3_complement_elements_identified": len(u3) == 3,
        "K4_block_sections_equal_K3_complement": sec4,
        "K5_block_sections_equal_K4_complement_product": sec5,
        "K4_is_product_of_three_branch_blocks":
            len(data["4"]["_blocks"]) == 3,
        "K5_is_product_of_three_branch_blocks":
            len(data["5"]["_blocks"]) == 3,
    }
    # remove internal permutation objects for JSON
    for n in levels:
        data[str(n)].pop("_K", None)
        data[str(n)].pop("_blocks", None)
    return data, rec


def branch_fixity_checks(levels=(4, 5)):
    aut = D15.a2t_aut()
    out = {}
    for n in levels:
        N = 3 ** n
        M = 3 ** (n - 1)
        gs = [aut.level_perm(s, n) for s in range(2)]
        G = closure_set(gs, N, cap=20000)
        row = {}
        for a in range(3):
            fix = list(range(a * M, (a + 1) * M))
            cnt = 0
            viol = 0
            for p in G:
                if all(p[j] == j for j in fix):
                    cnt += 1
                    if any(p[i] // 9 != i // 9 for i in range(N)):
                        viol += 1
            row[str(a)] = {
                "fixpointwise_count": cnt,
                "violations_trivial_level_n_minus_2": viol,
            }
        out[str(n)] = row
    return out


def main():
    aut = D15.a2t_aut()
    kern, rec = kernel_structure((3, 4, 5))
    out = {
        "source": "routeD16_a2t",
        "a2t_a15_states": "x=(x,x,y)rho, y=(y,y,x)tau, rho=(0 2 1), "
                          "tau=(1 2)",
        "exact_involution_z": z_checks(aut),
        "rigid_stabilizer_all_n_theorem": {
            "statement": ("For every vertex v of the ternary tree, "
                          "rist_G(v)={1}. In particular the compatible/"
                          "infinite rigid stabilizer is trivial."),
            "proof": ("Let g in rist_G(v). Then g fixes pointwise at "
                      "least one first-level branch b (indeed all branches "
                      "outside the top-level branch containing v). For "
                      "every n, the image g_n in G_n fixes branch b "
                      "pointwise on level n. By D15-4 (proved from A24 "
                      "Lemma 1, T_b^2=id on positive words), g_n acts "
                      "trivially on level n-2. Given any level m, take "
                      "n=m+2: g acts trivially on level m. Since G acts "
                      "faithfully on the infinite tree, g=1. QED."),
            "depends_on": "D15-4 (PROVED) + A24 Lemma1 (PROVED)",
            "label": "PROVED",
        },
        "kernel_decomposition": kern,
        "kernel_recurrence_checks": rec,
        "branch_fixity_checks": branch_fixity_checks((4, 5)),
        "status": {
            "K_n_decomposition": (
                "K_3 order 4; K_4,K_5 order 8 = C2^3 with three "
                "single-branch blocks; sections at branch a equal the "
                "complement product u_{n-1,a}; verified n=3,4,5. "
                "All-n inductive proof OPEN/GOAL."),
            "rigid_stabilizer": "trivial all vertices PROVED",
            "D6_D_tame_type_rich": (
                "Trivial rigid stabilizers rule out applying the D-C "
                "infinite-rigid-stabilizer route to a2t_a15, but do not "
                "decide tame/solvable vs type-rich nor D-intrans/D6-D. "
                "OPEN/GOAL."),
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
