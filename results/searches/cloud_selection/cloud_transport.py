#!/usr/bin/env python3
"""Transport geometry of the exact central C_p lift.

The element cloud of a group G is the probability measure

    P_G = sum over classes C of (1/|C_G|) * delta_{|C_G|},

equivalently P_G(c) = m_G(c)/|G| at each centralizer shell c.  Its first
moment is the class number k(G).

For a lift E = Q . C_p with splitting set S (nonidentity) and identity
class S+, the lift acts on each class of Q by

    c -> p c   if the class is in S+,
    c -> c     otherwise,

and preserves the mass 1/c of each class.  Hence P_E is the pushforward
of P_Q under the monotone map T in {c, p c}, and

    k(E) - k(Q) = (p-1) |S+| = W1(P_Q, P_E),
    M_m(E) = M_m(Q) + (p^m - 1) sum_{C in S+} c_C^{m-1}.

This script reconstructs the split classes from the parent and child
clouds alone, by the exact descending mass recurrence, then verifies
these identities on every lift of a tower output.  It writes a transport
profile with the moved mass, the first centralizer sum C1, and the split
fraction of the class number.
"""
import re, sys, math, csv

P = 3

def parse_cloud(s):
    return [(int(a), int(b)) for a, b in re.findall(r"\[\s*(\d+)\s*,\s*(\d+)\s*\]", s)]

def cloud_dict(spec, order):
    return {c: m / order for c, m in spec}

def moments(P):
    k = sum(c * p for c, p in P.items())
    m2 = sum(c * c * p for c, p in P.items())
    return k, m2

def reconstruct(parent, child):
    """Recover the number of split classes s_c at each parent shell c.

    parent and child map centralizer -> element fraction.  For a parent
    shell c the child receives s_c/c at p c plus (n_c - s_c)/c at c,
    where n_c = P_Q(c) * c / |Q|?  Written in fractions, the child mass
    at p c is s_c/c plus, when p c is also a parent shell, the non-split
    part (n_{pc} - s_{pc})/(p c).  Processing shells in decreasing order
    gives s_c exactly.
    """
    order = max(parent)  # the identity class has centralizer |Q|
    # number of classes at shell c: n_c = P_Q(c) * c
    npar = {c: round(p * c) for c, p in parent.items()}
    shells = sorted(parent)
    s = {}
    errs = {}
    for c in reversed(shells):
        pc = P * c
        val = child.get(pc, 0.0)
        if pc in parent:  # subtract non-split parent classes at pc
            val -= (npar[pc] - s[pc]) / pc
        sc = c * val
        sc_int = round(sc)
        errs[c] = abs(sc - sc_int)
        s[c] = sc_int
    return s, npar, errs

def main(path):
    text = open(path, errors="replace").read()
    # Split into lifts at every PARENTCLOUD.
    blocks = re.split(r"(?=PARENTCLOUD )", text)
    rows = []
    prev_child = None
    prev_order = None
    for b in blocks:
        mc = re.search(r"PARENTCLOUD (\[.*?\])\s*\n", b)
        if not mc:
            continue
        spec_p = parse_cloud(mc.group(1))
        order = max(c for c, m in spec_p)
        parent = cloud_dict(spec_p, order)
        mch = re.search(r"CHILD k (\d+) S (\d+)", b)
        mcc = re.search(r"CHILDCLOUD (\[.*?\])\s*\n", b)
        mbc = re.search(r"BC ([0-9.eE+-]+)", b)
        if not (mch and mcc and mbc):
            continue
        kE, S = int(mch.group(1)), int(mch.group(2))
        spec_c = parse_cloud(mcc.group(1))
        orderE = max(c for c, m in spec_c)
        child = cloud_dict(spec_c, orderE)
        if orderE != P * order:
            print("ORDER MISMATCH", order, orderE, file=sys.stderr)
        kP, m2P = moments(parent)
        kE_c, m2E = moments(child)
        if abs(kP - round(kP)) > 1e-6 or abs(kE_c - kE) > 1e-6:
            print("MOMENT/CLASS MISMATCH", kP, kE_c, kE, file=sys.stderr)
        s, npar, errs = reconstruct(parent, child)
        split = sum(s.values())          # split classes, identity included
        moved_mass = sum(s[c] / c for c in s)
        C1 = sum(s[c] * c for c in s)
        C2 = sum(s[c] * c * c for c in s)
        dk = kE - kP
        w1 = (P - 1) * split
        m2_formula = m2P + (P * P - 1) * C1
        maxerr = max(errs.values()) if errs else 0.0
        rows.append(dict(
            order=order, orderE=orderE, kP=kP, kE=kE, S=S, split=split,
            splitN=1 + S, dk=dk, w1=w1, moved_mass=moved_mass,
            C1=C1, C2=C2, m2P=m2P, m2E=m2E,
            m2_formula=m2_formula, reconstruct_err=maxerr,
            split_frac=split / kP,
            mean_move=(P - 1) * split / moved_mass if moved_mass else 0.0,
            BC=float(mbc.group(1))))
    if not rows:
        print("no lifts parsed", file=sys.stderr)
        return
    out = path.rsplit('.', 1)[0] + "_transport.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{'ord':>10} {'k':>6} {'S':>4} {'split':>5} {'dk':>4} {'W1':>4} "
          f"{'moved':>8} {'C1':>10} {'split/k':>8} {'meanmv':>7} {'BC':>8} {'err':>7}")
    for r in rows:
        print(f"{r['order']:>10} {int(r['kP']):>6} {r['S']:>4} {r['split']:>5} "
              f"{r['dk']:>4} {int(r['w1']):>4} {r['moved_mass']:>8.5f} "
              f"{r['C1']:>10} {r['split_frac']:>8.4f} {r['mean_move']:>7.3f} "
              f"{r['BC']:>8.5f} {r['reconstruct_err']:.2e}")
    print(f"\nwrote {out}")
    # identity checks
    bad = [r for r in rows if abs(r['dk'] - r['w1']) > 1e-9
           or abs(r['split'] - r['splitN']) > 1e-9
           or abs(r['m2E'] - r['m2_formula']) > 1e-6
           or r['reconstruct_err'] > 1e-6]
    print("identity failures:", len(bad))
    for r in bad:
        print("  ", {k: r[k] for k in ('order', 'S', 'dk', 'w1', 'split',
                                       'm2E', 'm2_formula', 'reconstruct_err')})

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tower_base12_fisher.out")
