#!/usr/bin/env python3
"""Generate the left regular permutation representation of the
Nottingham quotient of order 3^(DEG-1) over F_3.

Elements are x + a_2 x^2 + ... + a_DEG x^DEG with a_i in F_3, so there
are DEG-1 coefficients and the group has order 3^(DEG-1).  The
generators are the elementary substitutions e_i = x + x^i.  The output
is a GAP script defining p2, ..., pDEG as permutations of the group
elements (1-indexed).

Usage: make_nott_perms.py DEG out.g
"""

import sys

P = 3


def make(DEG, path):
    M = DEG - 1
    N = P ** M

    def digits(idx):
        a = [0] * (DEG + 1)
        a[1] = 1
        for k in range(2, DEG + 1):
            a[k] = idx % P
            idx //= P
        return a

    def encode(a):
        idx = 0
        mul = 1
        for k in range(2, DEG + 1):
            idx += a[k] * mul
            mul *= P
        return idx

    def mul_poly(A, B):
        C = [0] * (DEG + 1)
        for i in range(1, DEG + 1):
            if not A[i]:
                continue
            for j in range(1, DEG + 1 - i):
                if B[j]:
                    C[i + j] = (C[i + j] + A[i] * B[j]) % P
        return C

    def compose(A, B):
        C = [B[k] for k in range(DEG + 1)]
        Pw = [B[k] for k in range(DEG + 1)]
        for i in range(2, DEG + 1):
            Pw = mul_poly(Pw, B)
            if A[i]:
                for k in range(DEG + 1):
                    C[k] = (C[k] + A[i] * Pw[k]) % P
        return C

    units = []
    for i in range(2, DEG + 1):
        u = [0] * (DEG + 1)
        u[1] = 1
        u[i] = 1
        units.append(u)

    with open(path, "w") as fh:
        for gi, g in enumerate(units):
            perm = [str(encode(compose(g, digits(idx))) + 1) for idx in range(N)]
            fh.write("p%d := PermList([%s]);;\n" % (gi + 2, ",".join(perm)))
        fh.write("NOTT_GENS := [%s];;\n"
                 % ",".join("p%d" % (gi + 2) for gi in range(len(units))))
        fh.write("NOTT_DEG := %d;;\n" % DEG)


if __name__ == "__main__":
    make(int(sys.argv[1]), sys.argv[2])
