"""Open-chain nested bitwise template.

The cyclic template pairs bit j with bit j+1 mod m.  The top bit then
has bit 0 as its neighbour, and an exact lift from m to m+1 forces
a[x][m-1] = 0, which is exactly the coefficient that would let the new
bit feed back into the core.  The new column is therefore a passive
decoration of the champion.

The open-chain template removes the wrap: bit j uses bit j+1 for
j < m-1, and the top bit has no a-term.  A lift from m to m+1 turns
the old top coefficient a[x][m-1] into the coupling from the new bit
into the old top, a genuinely new parameter.  Setting it to zero keeps
the old tower exact, and turning it on activates the new bit.

The parameter layout is unchanged (a, b, omask of length m).  The entry
a[x][m-1] is ignored by the open-chain automaton, so the same
BitDistribution and embed_params machinery can be reused.
"""

import automata


def open_chain_automaton(params, m, k=2):
    """Build the d = 2^m open-chain automaton from a parameter point."""
    d = 1 << m
    q = 2
    a = params["a"]
    b = params["b"]
    omask = 0
    for j, bit in enumerate(params["omask"]):
        if bit:
            omask |= 1 << j
    trans = []
    for s in range(d):
        row = []
        for x in range(q):
            ns = 0
            for j in range(m):
                bit = (s >> j) & 1
                if j + 1 < m:
                    nxt = (s >> (j + 1)) & 1
                    v = bit ^ (a[x][j] & nxt) ^ b[x][j]
                else:
                    v = bit ^ b[x][j]
                ns |= (v & 1) << j
            row.append(ns)
        trans.append(row)
    out = []
    for s in range(d):
        par = bin(s & omask).count("1") & 1
        out.append((1, 0) if par else (0, 1))
    return automata.Automaton(q, trans, out)
