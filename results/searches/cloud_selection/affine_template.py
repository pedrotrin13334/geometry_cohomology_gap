"""Affine F_2^m template.

States are the m-bit strings, d = 2^m, and the generators are states 0
and 1.  For each letter x the section map is affine,

    f_x(s) = L_x s + t_x,

with L_x an arbitrary binary m x m matrix and t_x a binary vector.
The root permutation of the state s is the swap exactly when
parity(s AND ell) XOR c is one.  It is one permutation per state, as in
the Mealy automaton convention.

The cyclic bitwise template is the special case L_x = I + A_x, where
A_x has entry a[x][j] at (j, j+1 mod m), t_x = b[x] and ell_0 =
ell_1 = omask with c = 0.  The affine space therefore contains the
champion exactly and adds every linear coupling between the state
bits.
"""

import automata


def _parity(x):
    return bin(x).count("1") & 1


def affine_automaton(params, m):
    """Build the d = 2^m affine automaton from a parameter record."""
    d = 1 << m
    L = params["L"]
    t = params["t"]
    ell = sum((bit & 1) << j for j, bit in enumerate(params["ell"]))
    c = params["c"] & 1
    trans = []
    out = []
    for s in range(d):
        trow = []
        for x in range(2):
            v = 0
            for j in range(m):
                acc = 0
                for i in range(m):
                    acc ^= (L[x][j][i] & ((s >> i) & 1))
                acc ^= t[x][j] & 1
                v |= (acc & 1) << j
            trow.append(v)
        trans.append(trow)
        sw = _parity(s & ell) ^ c
        out.append([x ^ sw for x in range(2)])
    return automata.Automaton(2, trans, out)


def champion_params(params, m):
    """The affine record of the bitwise champion (or its zero-fill)."""
    old = len(params["a"][0])
    L = []
    t = []
    for x in range(2):
        mat = [[0] * m for _ in range(m)]
        for j in range(m):
            mat[j][j] = 1
            if j < old:
                if j + 1 < old:
                    mat[j][j + 1] = params["a"][x][j]
                elif j == old - 1:
                    mat[j][(j + 1) % m] = params["a"][x][j]
        L.append(mat)
        t.append([params["b"][x][j] if j < old else 0
                  for j in range(m)])
    ell = [params["omask"][j] if j < old else 0 for j in range(m)]
    return dict(L=L, t=t, ell=ell, c=0)
