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
0.330 at level 3. The weighted-average bound below is 0.676 at
level 2, 0.508 at level 3 and 0.394 at level 4. The bound is
decreasing.

## The limit is zero

The class number of a wreath product satisfies

    k(H wr K) <= k(K) k(H)^d,

where `d` is the degree of the action of `K`. For
`G_n = S_(n+1) wr G_(n-1)`, the base is `S_(n+1)^(D_(n-1))`, so

    k(G_n) <= k(G_(n-1)) k(S_(n+1))^(D_(n-1)).

Let `a_n = log |G_(n-1)|` and
`b_n = D_(n-1) log |S_(n+1)|`. Then

    alpha_n <= alpha(S_(n+1))
               + (a_n/(a_n+b_n))(alpha_(n-1) - alpha(S_(n+1)))
            <= alpha(S_(n+1)) + a_n/b_n.

Now `log |G_(n-1)|` is dominated by `D_(n-2) log |S_n|`, while
`b_n = D_(n-1) log |S_(n+1)| = n D_(n-2) log |S_(n+1)|`. Hence

    a_n/b_n = O(1/n) -> 0.

Also

    alpha(S_(n+1)) = log p(n+1) / log((n+1)!)
                   = O(1/sqrt(n+1)) -> 0.

Therefore `alpha_n -> 0`.

This is a theorem. The growing-degree tower is the first
explicit tower with vanishing class exponent.

## Status

The tower is not finitely presented. The Houghton-like
attachment `H_3(G_infinity)` is the candidate that may make it
finitely presented. The remaining gap is the finite
shift-similar presentation of the tower, recorded in
`HOUGHTON_ATTACHMENT.md`. The level-4 class number is no longer
needed for the limit. It remains interesting for the
finite-level profile.
