# Simple alternating tower

The symmetric growing-degree tower and its cyclic attachment both
have a sign lamplighter quotient. The local symmetric groups have
sign maps, and the signs at different levels assemble into
`C_2 wr Z`. That quotient has exponential word growth and
exponential conjugacy growth, so both constructions fail as
Guba-Sapir counterexamples.

The obstruction is an abelian quotient of the local group. The
next modification is to remove all abelian local quotients.

## The candidate

Start at `A_5` and grow the local group by one point at each
level:

    G_1 = A_5,   G_n = A_(n+4) wr G_(n-1).

Every local group `A_(n+4)` is simple and non-abelian. There is
no sign map and no abelian lamplighter.

## Class exponent

The local exponent

    alpha(A_m) = log k(A_m) / log |A_m|

tends to zero because `log k(A_m) = O(sqrt(m))` and
`log |A_m| ~ m log m`. The weighted-average bound of the
growing-degree tower gives `alpha(G_n) -> 0`.

The upper bounds for the first levels are:

| n | local group | base degree | log2 order | log2 k bound | alpha bound |
|---:|---|---:|---:|---:|---:|
| 1 | A_5 | 1 | 5.9069 | 2.3219 | 0.3931 |
| 2 | A_6 | 5 | 48.3662 | 16.3587 | 0.3382 |
| 3 | A_7 | 30 | 387.3424 | 111.4565 | 0.2877 |
| 4 | A_8 | 210 | 3390.1761 | 911.0010 | 0.2687 |
| 5 | A_9 | 1680 | 32738.3196 | 7916.4750 | 0.2418 |
| 6 | A_10 | 15120 | 347099.1636 | 77241.1080 | 0.2225 |

The bound decreases slowly but without a positive limit. The
asymptotic argument is the same `O(1/n)` weight comparison as in
the symmetric tower.

## No finite lamplighter quotient

The local groups `A_(n+4)` are simple for every `n`. The
abelianization of `G_infinity^A` is trivial, so the
abelianization of `Gamma_A` is `Z`.

A finite quotient of `Gamma_A` that is invariant under the shift
would have to be a quotient of some `G_N` compatible with
`psi`. Since `A_(N+4)` is simple, the quotient either kills it
or injects it. If it injects it, the shift relation forces the
quotient to contain `A_(N+5)`, then `A_(N+6)`, and so on, so the
quotient is infinite. Therefore a finite shift-invariant
quotient kills every local group and is trivial.

Hence `Gamma_A` has no finite lamplighter quotient `H wr Z`.
The only obvious infinite quotient is `Z`. The known lamplighter
obstruction is gone.

## Finite presentability

The tower has the same wreath recursion structure as the
symmetric tower, with the local generators changed from
transpositions to 3-cycles. The finite L-presentation mechanism
is expected to apply: finitely many seed generators, the local
alternating relations, and the shift endomorphism. The cyclic
semidirect product is then finitely presented.

This is conjectural. The symmetric tower's L-presentation was
checked at levels 2 and 3. The alternating tower has not been
checked computationally.

## What remains

The simple alternating tower has no finite lamplighter quotient.
It may still have other quotients with exponential conjugacy
growth, and its word and conjugacy growth are open. It is the
cleanest candidate that avoids the known obstruction.

The table is `alternating_attachment`.
