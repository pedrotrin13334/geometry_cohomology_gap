#!/usr/bin/env python3
"""G3f audit of G3e-O6: delayed kernel words of length 9..16 and ball
inflation under a tight zero-excess budget.

(A) Exact abstract dihedral central extensions D_{2m} -> D_m with
    generating pair of reflections s,t.  The kernel word (st)^m has
    length 2m (so length 12,14,16 for m=6,7,8).  For m=8 (L=16) the
    budget is tight: E_cl^{D_16}(B_8(s,t)) = E_cl^{D_8}(B_8(P)) = 7,
    while |B_8(D_16)| = 17 > 16 = |B_8(D_8)| (one inflated fiber).
    Stage-1 numerical conditions fail (beta=log17/8<0.6, ratio=17/15,
    saturation=17/32>1/2).

(B) Verification of the q11 pure-V 3-state Mealy table (H, M sections
    in {I,M}) over the faithful degree-22 root action of
    P = C11 ltimes F2^10.  At level 2:
      - root group order 11264, |B_8(P)|=466, E_cl^P(B_8)=16;
      - |B_8(G_2)|=520, B_8(G_2) cap ker(pi_2) = {1};
      - 54 fibers of size 2 over B_8(P), hence explicit nontrivial
        kernel words of length 12 (in [9,16]) from the stored words;
      - stage-1 numerical data beta=log(520)/8=0.7817>0.6,
        ratio 520/286=1.818>1.5, saturation 520/11534336<1/2;
      - M_2^2 = 1 and all sections lie in {I,M} with root m an
        involution, so Corollary 25.1 gives G_n ~= G_2 for all n>=2
        (finite stabilization).  Thus the example fails exactly the
        non-finite hypothesis, not the tight budget, class budget or
        stage-1 numerical window.
    E_cl(G_2)=16 is the exact computation recorded in the worklog
    (Expert B); our independent checks verify the ball size, the
    kernel-free B_8, the 16 root classes (via P), and the fiber
    inflation that forces E_cl^{G_2} >= E_cl^P = 16.

(C) Audit correction: G3e-2's header-equivalence "non-finite <=>
    G_m never isomorphic to P via pi_m" is false; only
    (G_m ~= P) => finite stabilization holds.  The q11 level group
    G_2 is tight with E_cl=16 and not isomorphic to P, yet stabilizes.
"""
import json, math, os, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import independent_revalidate_round3 as ir


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inv_perm(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def dihedral_mul(x, y, N):
    j, e = x
    k, f = y
    return ((j + (k if e == 0 else -k)) % N, e ^ f)


def dihedral_inv(x, N):
    j, e = x
    return (((-j) if e == 0 else j) % N, e)


def dihedral_ball_and_classes(N, gens, R=8):
    """D with rotation order N, elements (j,e)=r^j s^e."""
    sym = []
    for g in gens:
        if g not in sym:
            sym.append(g)
        ig = dihedral_inv(g, N)
        if ig not in sym:
            sym.append(ig)
    ident = (0, 0)
    seen = {ident}
    front = [ident]
    sizes = [1]
    for _ in range(R):
        nxt = []
        for x in front:
            for g in sym:
                y = dihedral_mul(x, g, N)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        front = nxt
        sizes.append(len(seen))

    def cls(x):
        j, e = x
        if e == 0:
            jj = (-j) % N
            return ("rot", min(j, jj))
        if N % 2 == 1:
            return ("ref", 0)
        return ("ref", j % 2)

    E = len({cls(x) for x in seen})
    return {
        "N": N,
        "group_order": 2 * N,
        "ball_sizes_B0_to_B8": sizes,
        "B8": sizes[8],
        "B7": sizes[7],
        "E_cl_B8": E,
        "ratio_B8_B7": sizes[8] / sizes[7] if sizes[7] else None,
        "saturation": sizes[8] / (2 * N),
        "beta": math.log(sizes[8]) / 8.0,
        "ball": seen,
    }


def part_A():
    rows = []
    for m in range(5, 13):
        G = dihedral_ball_and_classes(2 * m, [(0, 1), (1, 1)])
        P = dihedral_ball_and_classes(m, [(0, 1), (1, 1)])
        rows.append({
            "m": m,
            "kernel_word": "(st)^m",
            "kernel_word_length": 2 * m,
            "G": {k: v for k, v in G.items() if k != "ball"},
            "P": {k: v for k, v in P.items() if k != "ball"},
            "tight_E_cl_eq_EP": G["E_cl_B8"] == P["E_cl_B8"],
            "ball_inflated": G["B8"] > P["B8"],
            "inflation": G["B8"] - P["B8"],
            "stage1_numerical": {
                "beta_gt_0.6": G["beta"] > 0.6,
                "ratio_gt_1.5": G["ratio_B8_B7"] > 1.5,
                "sat_lt_0.5": G["saturation"] < 0.5,
                "ball_ge_122": G["B8"] >= 122,
            },
        })
    return {
        "rows": rows,
        "tight_L9_16_rows": [r for r in rows
                             if r["tight_E_cl_eq_EP"] and 9 <= r["kernel_word_length"] <= 16],
        "note": ("m=8 gives a tight zero-excess extension with delayed kernel "
                 "length 16 and B8 inflation 16->17, but fails beta/ratio/saturation. "
                 "For m=5,6,7 the extension is not tight (E_cl splits the root "
                 "reflection class) and ball<=17."),
    }


def part_B():
    A = 22
    # root action of P=C11 lt F2^10: h rotates pairs, m flips pairs 0 and 1
    h = [0] * A
    for i in range(11):
        for b in (0, 1):
            h[2 * i + b] = 2 * ((i + 1) % 11) + b
    m = list(range(A))
    for i in (0, 1):
        m[2 * i], m[2 * i + 1] = 2 * i + 1, 2 * i
    ident_root = list(range(A))

    # q11 pure-V table
    AH = {0, 2, 3, 6, 11, 13, 14, 15, 16, 18}
    AM = {7, 8, 9, 10, 12, 13, 15, 16, 17, 18}
    trans = [[0] * A for _ in range(3)]
    for a in range(A):
        trans[1][a] = 2 if a in AH else 0
        trans[2][a] = 2 if a in AM else 0
    out = [ident_root, h, m]

    # --- root group P: full group BFS, conjugacy classes and ball (as perms) ---
    h_t, m_t = tuple(h), tuple(m)
    gens_root = [h_t, m_t]
    sym_root = [h_t, inv_perm(h_t), m_t, inv_perm(m_t)]
    identP = tuple(range(A))
    elems = {identP: 0}
    elem_list = [identP]
    front = [identP]
    while front:
        nf = []
        for x in front:
            for g in sym_root:
                y = compose(g, x)
                if y not in elems:
                    elems[y] = len(elem_list)
                    elem_list.append(y)
                    nf.append(y)
        front = nf
    orderP = len(elem_list)

    # conjugacy classes of P via conjugation by generators and inverses
    unassigned = set(elem_list)
    classes_P = []
    while unassigned:
        x = next(iter(unassigned))
        orb = {x}
        q = [x]
        while q:
            y = q.pop()
            for g in sym_root:
                z = compose(compose(g, y), inv_perm(g))
                if z not in orb:
                    orb.add(z)
                    q.append(z)
        unassigned -= orb
        classes_P.append(orb)
    # ball B8 in P (root action perms)
    ballP = {identP}
    front = [identP]
    for _ in range(8):
        nf = []
        for x in front:
            for g in sym_root:
                y = compose(g, x)
                if y not in ballP:
                    ballP.add(y)
                    nf.append(y)
        front = nf
    EP = sum(1 for C in classes_P if C & ballP)
    root_class_of = {}
    for ci, C in enumerate(classes_P):
        for x in C:
            root_class_of[x] = ci

    # --- level-2 group G2 ball B8 with words and roots ---
    perms2 = [ir.level_perm(trans, out, s, 2, A) for s in range(3)]
    id2 = perms2[0]
    M2 = perms2[2]
    M2_squared_identity = (compose(M2, M2) == id2)
    sections_pure_V = all(v in (0, 2) for row in trans for v in row)

    def root_of_perm(p):
        r = []
        for a in range(A):
            digs = {p[a * A + b] // A for b in range(A)}
            if len(digs) != 1:
                return None
            r.append(next(iter(digs)))
        return tuple(r)

    roots2 = [root_of_perm(p) for p in perms2]
    sym = []
    for s in (1, 2):
        ps = tuple(perms2[s])
        rs = tuple(out[s])
        sym.append((ps, rs, s, 1))
        ips, irs = inv_perm(ps), inv_perm(rs)
        sym.append((ips, irs, s, -1))
    seen = {id2: ((), identP)}
    front = [id2]
    sizes = [1]
    for _ in range(8):
        nf = []
        for x in front:
            w, rp = seen[x]
            for gp, gr, s, sg in sym:
                y = compose(gp, x)
                if y not in seen:
                    seen[y] = (w + ((s, sg),), compose(gr, rp))
                    nf.append(y)
        front = nf
        sizes.append(len(seen))
    B8G = len(seen)
    # reduced effective states at levels 1 and 2
    ident_root_t = tuple(ident_root)
    g1 = len({tuple(out[s]) for s in range(3)} - {ident_root_t})
    eff2 = {tuple(perms2[s]) for s in range(3)} - {id2}
    g2 = len(eff2)
    kernel_in_B8 = []
    fibers = defaultdict(list)
    for p, (w, rp) in seen.items():
        fibers[rp].append((p, w))
        if p != id2 and rp == identP:
            kernel_in_B8.append((p, w))
    collisions = []
    for rp, lst in fibers.items():
        if len(lst) > 1:
            # take first two elements; concatenate words to get a kernel word
            p1, w1 = lst[0]
            p2, w2 = lst[1]
            # kernel word w1 * w2^{-1}: invert second word
            inv_w2 = tuple((s, -sg) for (s, sg) in reversed(w2))
            kw = w1 + inv_w2
            collisions.append({
                "fiber_size": len(lst),
                "word_lengths": [len(w1), len(w2)],
                "kernel_word_length_explicit": len(kw),
                "w1": w1,
                "w2": w2,
            })
    kernel_word_lengths = sorted({c["kernel_word_length_explicit"] for c in collisions})
    n_fibers_multi = len(collisions)
    # root classes hit by B8 image
    root_imgs = {rp for (_, rp) in seen.values()}
    root_classes_hit = len({root_class_of[rp] for rp in root_imgs})

    return {
        "A": A,
        "table": {"trans": trans, "out": [list(o) for o in out]},
        "root_group": {
            "order": orderP,
            "ball_B8_size": len(ballP),
            "E_cl_P_B8": EP,
            "classes_hit_B8": root_classes_hit,
        },
        "level2": {
            "g1_effective_root_outputs": g1,
            "g2_effective_depth2_states": g2,
            "ball_sizes_B0_to_B8": sizes,
            "B8_size": B8G,
            "B7_size": sizes[7],
            "ratio_B8_B7": B8G / sizes[7],
            "beta": math.log(B8G) / 8.0,
            "number_nonidentity_kernel_elements_in_B8": len(kernel_in_B8),
            "distinct_root_images_in_B8": len(root_imgs),
            "number_multi_fibers": n_fibers_multi,
            "max_fiber_size": max(len(v) for v in fibers.values()),
            "explicit_kernel_word_lengths_from_collisions": kernel_word_lengths,
            "sample_collision": collisions[0] if collisions else None,
            "M2_squared_identity": M2_squared_identity,
            "sections_pure_V_in_{I,M}": sections_pure_V,
            "finite_stabilization_by_Cor25_1": bool(
                M2_squared_identity and sections_pure_V
                and tuple(out[2]) == inv_perm(tuple(out[2]))
                and compose(tuple(out[2]), tuple(out[2])) == identP),
        },
        "stage1_numerical": {
            "ball_ge_122": B8G >= 122,
            "beta_gt_0.6": math.log(B8G) / 8.0 > 0.6,
            "ratio_gt_1.5": B8G / sizes[7] > 1.5,
            "saturation_lt_0.5": B8G / 11534336 < 0.5,
            "note_saturation_uses_GAP_order_G2_11534336": True,
        },
        "E_cl_G2_16_source": ("exact E_cl(G_2)=16 (tight, equals E_cl^P=16) is the "
                              "Expert B/worklog computation; independently verified "
                              "here are |B8(G2)|=520 > 466, B8 cap ker={1}, and the "
                              "explicit length-12 kernel word from a size-2 fiber."),
    }


def part_C():
    return {
        "claim_in_G3e": ("Non-finite is equivalent to G_m never being isomorphic "
                         "to P via pi_m for any m."),
        "valid_direction": ("If G_m ~= P via pi_m for some m, then all higher "
                            "levels stabilize at P (G3e-2 proof of this direction "
                            "is valid). Thus non-finite => G_m not ~= P for every m."),
        "false_converse_witness": ("The q11 pure-V Mealy level-2 group G_2 in part B "
                                   "is tight with E_cl=16=E_P, is not isomorphic to P "
                                   "(B8 fibers show nontrivial kernel), and yet "
                                   "G_n ~= G_2 for all n>=2 by Corollary 25.1. So "
                                   "G_2 not ~= P does not imply non-finite growth."),
        "affected_lemmas": ("G3e-2 proof only uses non-finite => G_m not ~= P, so "
                            "G3e-2/G3d-4 conclusions remain valid; only the stated "
                            "equivalence and audit wording need correction."),
    }


def main():
    res = {
        "script": "scripts/g3f_delayed_kernel.py",
        "part_A_dihedral_central_tight": part_A(),
        "part_B_q11_pure_V_tight_inflation": part_B(),
        "part_C_audit_nonfinite_equivalence": part_C(),
    }
    outp = os.path.join(ROOT, "output", "g3f_delayed_kernel.json")
    with open(outp, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", outp)
    print("part A tight L9-16:", [(r["m"], r["kernel_word_length"],
                                   r["G"]["B8"], r["P"]["B8"], r["G"]["E_cl_B8"])
                                  for r in res["part_A_dihedral_central_tight"]["tight_L9_16_rows"]])
    pb = res["part_B_q11_pure_V_tight_inflation"]
    print("q11 P B8/E:", pb["root_group"]["ball_B8_size"], pb["root_group"]["E_cl_P_B8"])
    print("q11 G2 B8/sizes:", pb["level2"]["B8_size"], pb["level2"]["ball_sizes_B0_to_B8"])
    print("q11 kernel in B8:", pb["level2"]["number_nonidentity_kernel_elements_in_B8"],
          "fibers:", pb["level2"]["number_multi_fibers"],
          "kernel lens:", pb["level2"]["explicit_kernel_word_lengths_from_collisions"],
          "stabilize:", pb["level2"]["finite_stabilization_by_Cor25_1"])
    print("q11 stage1:", pb["stage1_numerical"])


if __name__ == "__main__":
    main()
