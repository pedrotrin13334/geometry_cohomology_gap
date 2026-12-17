#!/usr/bin/env python3
"""G3f p-group audit for G3e-O8 (small-rank p=2,3 quotient families).

(A) Audit of Corollary G3-E(3) generator-order claim.
    The claim "for p=2, generator images in Q have order <=16" is FALSE
    for nonabelian p-groups: the dihedral 2-group with rotation order 32
    (order 64, d=2) and generating set {x (order 32), s (reflection)}
    has E_cl^Q(B_8) = 11 <= 16.  Similarly 17 powers of an order-32
    generator in C32:C8 fall in only 8 conjugacy classes.  The
    Frattini/rank bounds d(Q)<=4 (p=2), <=2 (p=3) remain valid.

(B) Enumeration of all minimal generating pairs of dihedral 2-groups
    (rotation order N=2^e, e=3..8): whenever E_cl(B_8)<=16 the ball
    size is at most 32, so no stage-1 ball window (|B8|>=122).

(C) Structural reductions proved in the report (recorded for metadata):
    p=2 d=4 eliminated completely; p=2 d=1/p=3 d=1 cyclic excluded;
    remaining p=2 d=2,3 and p=3 d=2 have Frattini kernel class budgets
    c_Phi(B_8)<=9 (2,3), <=13 (2,2), <=8 (3,2), with the short Phi
    generators x_i^p and [x_i,x_j] all lying in B_4.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def dihedral_stats(N, gens, R=8):
    def mul(x, y):
        j, e = x
        k, f = y
        return ((j + (k if e == 0 else -k)) % N, e ^ f)

    def inv(x):
        j, e = x
        return (((-j) if e == 0 else j) % N, e)

    sym = []
    for g in gens:
        if g not in sym:
            sym.append(g)
        ig = inv(g)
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
                y = mul(x, g)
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
    return sizes, E


def affine_p_stats(n, mult, k):
    def mul(x, y):
        c, j = x
        d, l = y
        return ((c + pow(mult, j, n) * d) % n, (j + l) % k)

    def inv(x):
        c, j = x
        jj = (-j) % k
        return ((-pow(mult, jj, n) * c) % n, jj)

    gens = [(1, 0), (0, 1)]
    sym = []
    for g in gens:
        sym.append(g)
        sym.append(inv(g))
    ident = (0, 0)
    seen = {ident}
    front = [ident]
    sizes = [1]
    for _ in range(8):
        nxt = []
        for x in front:
            for g in sym:
                y = mul(x, g)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        front = nxt
        sizes.append(len(seen))
    # full group
    elems = {ident}
    front = [ident]
    while front:
        nxt = []
        for x in front:
            for g in sym:
                y = mul(x, g)
                if y not in elems:
                    elems.add(y)
                    nxt.append(y)
        front = nxt
    un = set(elems)
    classes = []
    while un:
        x = next(iter(un))
        orb = {x}
        q = [x]
        while q:
            y = q.pop()
            for g in gens:
                z = mul(mul(g, y), inv(g))
                if z not in orb:
                    orb.add(z)
                    q.append(z)
        un -= orb
        classes.append(orb)
    E = sum(1 for C in classes if C & seen)
    # conjugacy classes among the 17 powers of the order-n generator
    powset = [ (c % n, 0) for c in range(-8, 9) ]
    pow_classes = set()
    for x in powset:
        for ci, C in enumerate(classes):
            if x in C:
                pow_classes.add(ci)
                break
    return {
        "order": len(elems),
        "ball_sizes_B0_to_B8": sizes,
        "B8": sizes[8],
        "E_cl_B8": E,
        "distinct_powers_minus8_to8": len(set(powset)),
        "classes_of_17_powers_of_translation": len(pow_classes),
    }


def metacyclic2_stats(n, k, mult):
    # elements (i,j): x -> mult^j x + i mod n on Z/n, j mod k
    assert pow(mult, k, n) == 1

    def mul(x, y):
        i, j = x
        ip, jp = y
        return ((i + pow(mult, j, n) * ip) % n, (j + jp) % k)

    def inv(x):
        i, j = x
        jj = (-j) % k
        return ((-pow(mult, jj, n) * i) % n, jj)

    gens = [(1, 0), (0, 1)]
    sym = []
    for g in gens:
        sym.append(g)
        sym.append(inv(g))
    ident = (0, 0)
    seen = {ident}
    front = [ident]
    sizes = [1]
    for _ in range(8):
        nxt = []
        for x in front:
            for g in sym:
                y = mul(x, g)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        front = nxt
        sizes.append(len(seen))
    # full group
    elems = {ident}
    front = [ident]
    while front:
        nxt = []
        for x in front:
            for g in sym:
                y = mul(x, g)
                if y not in elems:
                    elems.add(y)
                    nxt.append(y)
        front = nxt
    un = set(elems)
    classes = []
    while un:
        x = next(iter(un))
        orb = {x}
        q = [x]
        while q:
            y = q.pop()
            for g in gens:
                z = mul(mul(g, y), inv(g))
                if z not in orb:
                    orb.add(z)
                    q.append(z)
        un -= orb
        classes.append(orb)
    E = sum(1 for C in classes if C & seen)
    powset = [((c % n), 0) for c in range(-8, 9)]
    pow_classes = set()
    for x in powset:
        for ci, C in enumerate(classes):
            if x in C:
                pow_classes.add(ci)
                break
    return {
        "n": n, "k": k, "mult": mult, "order": len(elems),
        "B8": sizes[8], "E_cl_B8": E,
        "classes_of_17_powers": len(pow_classes),
    }


def part_A_generator_order_audit():
    # D with rotation order 32, generators x=rotation (order32), s=reflection
    sizes, E = dihedral_stats(32, [(1, 0), (0, 1)])
    # verify order of x=rotation index 1 mod32 is 32
    dihedral_x_order = 32
    dihedral_d = 2
    return {
        "dihedral_2group": {
            "description": "D with rotation order 32 (group order 64), generating set {x=r (order 32), s=reflection (order 2)}",
            "d": dihedral_d,
            "generator_x_order": dihedral_x_order,
            "ball_sizes_B0_to_B8": sizes,
            "B8": sizes[8],
            "E_cl_B8": E,
            "E_cl_le_16": E <= 16,
            "counterexample_to_generator_order_le_16": (dihedral_x_order >= 17 and E <= 16),
        },
        "metacyclic_C32_C8": metacyclic2_stats(32, 8, 3),
        "p3_cyclic_extension_examples": {
            "C9:C3": affine_p_stats(9, 4, 3),
            "C27:C3": affine_p_stats(27, 10, 3),
        },
        "audit_conclusion": (
            "Corollary G3-E(3) generator-image order bound in a general nonabelian "
            "p-group is FALSE: D_64 with a rotation generator has order-32 generator "
            "image and E_cl(B8)=11<=16. The 17-powers proof only gives 17 distinct "
            "elements/classes in an abelian quotient. Valid parts retained: "
            "|Q/Phi(Q)|<=16, d(Q)<=4 (p=2), <=2 (p=3), and for p>=5 cyclic/abelian "
            "settings the order bound still applies."
        ),
    }


def part_B_dihedral_pairs():
    rows = []
    for e in range(3, 9):
        N = 2 ** e
        order = 2 * N
        best_E_le16 = None
        n_E_le16 = 0
        n_stage = 0
        for u in range(1, N, 2):
            sizes, E = dihedral_stats(N, [(u, 0), (0, 1)])
            if E <= 16:
                n_E_le16 += 1
                if best_E_le16 is None or sizes[8] > best_E_le16["B8"]:
                    best_E_le16 = {
                        "type": "rot_ref", "u": u, "B8": sizes[8], "E": E,
                        "ratio_B8_B7": sizes[8] / sizes[7] if sizes[7] else None,
                    }
                if sizes[8] >= 122 and sizes[8] * 2 > 3 * sizes[7] and sizes[8] * 2 < order:
                    n_stage += 1
        for v in range(1, N, 2):
            sizes, E = dihedral_stats(N, [(0, 1), (v, 1)])
            if E <= 16:
                n_E_le16 += 1
                if best_E_le16 is None or sizes[8] > best_E_le16["B8"]:
                    best_E_le16 = {
                        "type": "two_ref", "v": v, "B8": sizes[8], "E": E,
                        "ratio_B8_B7": sizes[8] / sizes[7] if sizes[7] else None,
                    }
                if sizes[8] >= 122 and sizes[8] * 2 > 3 * sizes[7] and sizes[8] * 2 < order:
                    n_stage += 1
        rows.append({
            "rotation_order_N": N, "group_order": order,
            "minimal_pairs_total": N,
            "num_E_cl_le_16": n_E_le16,
            "max_B8_among_E_le_16": best_E_le16,
            "num_stage_window_pairs": n_stage,
        })
    return {
        "rows": rows,
        "all_stage_window_counts_zero": all(r["num_stage_window_pairs"] == 0 for r in rows),
    }


def part_C_structural_metadata():
    return {
        "proved_G3f_P1": {
            "statement": (
                "Let G be a finite 2-group generated by S with E_cl^G(B_8(S))<=16. "
                "If d(G)=4 then |B_8(G)|<=16 or E_cl>=17. If d(G)=1 then G is cyclic "
                "and |B_8|<=17. Hence no finite p-group with d(G) in {1,4} can lie in "
                "the stage-1 ball window (|B_8|>=122, E_cl<=16)."
            ),
            "proof": (
                "Let T subset S be a minimal generating set of size d. For d=1 cyclic "
                "B_8 has <=17 powers. For p=2,d=4: Q=G/Phi(G)=C2^4, B_8(Q)=Q has size "
                "16. Phi is normally generated by x_i^2 (length2) and [x_i,x_j] "
                "(length4), all words in T subset S lying in B_4(S) subset B_8(S). If "
                "Phi=1 then |G|=16<122. If Phi!=1 some generator element is a "
                "nonidentity element of ker(G->Q) cap B_8(S); Lemma 19 applied to "
                "G->Q gives E_cl^G(B_8(S)) >= E_cl^Q(B_8(Q))+1 = 17."
            ),
            "status": "PROVED",
        },
        "remaining_rank_cases": {
            "description": (
                "Surviving p-group rank cases under Cor G3-E are p=2 d in {2,3} and "
                "p=3 d=2. With K=Phi(G), the basic Phi generators x_i^p (length 2 or 3) "
                "and [x_i,x_j] (length 4) lie in B_4(T) subset B_8(S) and are nonidentity "
                "unless K=1."
            ),
            "status": "PROVED conditional reduction; see G3f P2/P3 for abelianization and class-2 quotient reductions",
        },
        "proved_G3f_P2_abelianization_classification": {
            "statement": (
                "Let G be a p-group generated by S with E_cl^G(B_8(S))<=16 and let "
                "A=G^{ab} with induced generating images. Then |B_8(A)|<=16. "
                "Exact abelian classifications (all generating tuples checked, orders <=128 "
                "for p=2 rank3 and <=81 for p=3 rank2): "
                "(i) p=2,d=2: A is C2^2 (B8=4) or C4 x C2 (B8=8); A=C8 x C2 or C4 x C4 "
                "has B8=16 and forces G'=1 -> |G|=16<122; "
                "(ii) p=2,d=3: A=C2^3 (B8=8); C4 x C2^2 has B8=16 and forces |G|=16<122; "
                "(iii) p=3,d=2: A=C3^2 (B8=9); any C9 x C3 or C9 x C9 has B8>=27>16."
            ),
            "status": "PROVED (p=3 and p=2 order<=128 exhaustive; larger exponent elementary counting)",
        },
        "proved_G3f_P3_class2_quotient_and_gamma3_delay": {
            "statement": (
                "In the residual cases let Q=G/gamma_3(G). Since Q is class <=2 with "
                "Q^{ab}=A: |Q|<=8 (p2 d2, A=C2^2), |Q|<=16 (p2 d2, A=C4xC2), "
                "|Q|<=64 (p2 d3, A=C2^3), |Q|<=27 (p3 d2, A=C3^2). "
                "Proof: Q' is central and generated by commutators [t_i,t_j]; "
                "t_i^2 in Q' (or t_i^3 for p=3) for abelianization basis generators "
                "gives [t_i,t_j]^2=1 (respectively ^3=1), so Q' is elementary abelian "
                "of rank <=C(d,2) and |Q|=|A||Q'|. "
                "If G has nilpotency class<=2 then Q=G has order <=64<245, impossible with "
                "|B_8|>=122 and saturation<1/2. Thus gamma_3(G)!=1. Since |B_8(G)|>=122>64, "
                "there are distinct x,y in B_8(G) with the same image in Q; z=x y^{-1} "
                "is a nonidentity element of gamma_3(G) of word length<=16. Either z is "
                "a short kernel element in B_8(G) (consuming kernel class budget), or its "
                "minimal word length is 9..16: a delayed gamma_3 kernel word (O6 type)."
            ),
            "quotient_order_bounds": {"p2_d2_C2xC2": 8, "p2_d2_C4xC2": 16,
                                      "p2_d3_C2^3": 64, "p3_d2_C3^2": 27},
            "status": "PROVED; residual cases reduced to O6 delayed kernel length 9..16 over a class-2 quotient of order <=64",
        },
    }


def main():
    res = {
        "script": "scripts/g3f_pgroup_audit.py",
        "part_A_generator_order_audit": part_A_generator_order_audit(),
        "part_B_dihedral_pairs": part_B_dihedral_pairs(),
        "part_C_structural_metadata": part_C_structural_metadata(),
    }
    outp = os.path.join(ROOT, "output", "g3f_pgroup_audit.json")
    with open(outp, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", outp)
    a = res["part_A_generator_order_audit"]
    print("D_64 audit:", a["dihedral_2group"])
    print("C32:C8:", a["metacyclic_C32_C8"])
    print("dihedral pairs max B8/E<=16:", [(r["rotation_order_N"], r["max_B8_among_E_le_16"], r["num_stage_window_pairs"]) for r in res["part_B_dihedral_pairs"]["rows"]])


if __name__ == "__main__":
    main()
