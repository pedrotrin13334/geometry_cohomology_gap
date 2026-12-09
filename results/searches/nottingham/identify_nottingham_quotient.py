#!/usr/bin/env python3
"""Identify the Nottingham quotient of order 3^6 = 729 as a SmallGroup.

The quotient is the truncation of the Nottingham group over F_3 to
degree 7: elements x + a_2 x^2 + ... + a_7 x^7, with six coefficients
and order 3^6.  We build its left regular permutation representation
from the elementary generators e_i = x + x^i and print a GAP script
that calls IdGroup.
"""

import itertools
import os

P = 3
DEG = 7          # coefficients a_2 .. a_7
M = DEG - 1      # six coefficients
HERE = os.path.dirname(os.path.abspath(__file__))


def digits(idx):
    a = [0] * (DEG + 1)
    a[1] = 1  # the leading coefficient of every Nottingham series is 1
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
    """Return A o B, truncated at degree DEG."""
    C = [B[k] for k in range(DEG + 1)]
    Pw = [B[k] for k in range(DEG + 1)]
    for i in range(2, DEG + 1):
        Pw = mul_poly(Pw, B)
        if A[i]:
            for k in range(DEG + 1):
                C[k] = (C[k] + A[i] * Pw[k]) % P
    return C


def main():
    N = P ** M
    units = []
    for i in range(2, DEG + 1):
        u = [0] * (DEG + 1)
        u[1] = 1
        u[i] = 1
        units.append(u)
    lines = []
    for gi, g in enumerate(units):
        perm = []
        for idx in range(N):
            f = digits(idx)
            perm.append(encode(compose(g, f)) + 1)  # GAP is 1-indexed
        lines.append("p%d := PermList(%s);;" % (gi + 2, str(perm)))
    gap = os.path.join(HERE, "identify_nottingham.g")
    with open(gap, "w") as fh:
        fh.write("\n".join(lines) + "\n")
        fh.write("G := Group(%s);;\n"
                 % ", ".join("p%d" % (gi + 2) for gi in range(len(units))))
        fh.write('Print("size=", Size(G), "\\n");\n')
        fh.write('Print("id=", IdGroup(G), "\\n");\n')
        fh.write('Print("structure=", StructureDescription(G), "\\n");\n')
        fh.write('Print("center=", Size(Center(G)), " derived=", '
                 'Size(DerivedSubgroup(G)), " exponent=", Exponent(G), "\\n");\n')
        fh.write("QUIT;\n")
    print("wrote", gap)


if __name__ == "__main__":
    main()
