# Growing-degree wreath tower

The tower is

    G_1 = S_2,   G_n = S_(n+1) wr G_(n-1).

The local degree grows with the level. The identity-class bound
is

    k(G_n) >= d_n^(D_(n-1)) / |G_(n-1)|,

with `d_n = n+1` and `D_(n-1) = d_1 ... d_(n-1)`.

| level | d_n | order | classes | alpha | identity bound | bound alpha |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 | 1.000000 | n/a | n/a |
| 2 | 3 | 72 | 9 | 0.513770 | 4.5 | 0.351694 |
| 3 | 4 | 13759414272 | 2210 | 0.329867 | 56.8889 | 0.173104 |

The exponent falls from 1 at level 1 to 0.514 at level 2 and
0.330 at level 3. This is the first growing-degree tower that
does not flatten at the fixed-degree A4 value of about 0.27.

The identity bound at level 3 is 0.173, below the actual 0.330.
The actual exponent is still above the bound, but the trend is
downward.

## Status

This is a positive finite-level test, not yet a finitely
presented group. The tower is level-dependent: the local degree
grows with the level. A finitely presented group with this
growing-degree level structure is the next target. Houghton-type
groups and growing-degree Rover-Nekrashevych groups are the
known candidates.

The next computation is the level-4 class number. It needs the
2210-class profile of `G_3`, which is too large for direct
enumeration. The symbolic class calculus from the Nottingham
programme is the tool for that step.
