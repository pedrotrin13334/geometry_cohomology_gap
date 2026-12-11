# Houghton-like attachment to the growing-degree tower

The Houghton group idea can be attached to the growing-degree
tower. The candidate is

    H_3(G_infinity),

the Houghton-like group of the shift-similar tower
`G_infinity`. It is the Houghton-world analogue of the
Rover-Nekrashevych group `V_d(A_d)`.

## The construction

Mallery and Zaremsky define, for a shift-similar group
`G <= Sym(N)`, a Houghton-like group `H_n(G)`. It consists of
bijections of `n` rays built from finite exceptional sets and
elements of `G` on the quasi-rays. Taking `G` trivial gives the
Houghton group `H_n`. Taking `G = G_infinity` gives the tower
attachment.

The growing-degree tower is shift-similar. Its sections at a
vertex are either a local symmetric group or the previous tower
group, and both lie in `G_infinity`. The tower is level-transitive
and the local groups are full symmetric groups, so the shifting
maps are surjective and the tower is strongly shift-similar.

## Finite quotients

The natural finite quotient at depth `m` acts on the first `m`
points of the three rays and the first `m` tower levels. It
contains three copies of `G_m` and a symmetric factor `S_(3m)`.
An upper bound for its class exponent is the weighted average

    (3 log k(G_m) + log k(S_(3m)))
    / (3 log |G_m| + log |S_(3m)|).

| m | |G_m| | k(G_m) | alpha(G_m) | k(S_(3m)) | alpha(S_(3m)) | quotient bound |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 1.000000 | 3 | 0.613147 | 0.820948 |
| 2 | 72 | 9 | 0.513770 | 11 | 0.364463 | 0.463159 |
| 3 | 13759414272 | 2210 | 0.329867 | 30 | 0.265681 | 0.319948 |

The bound falls from 0.821 at `m=1` to 0.463 at `m=2` and
0.320 at `m=3`. If the tower exponent tends to zero, the
quotient exponents do too.

## Finite presentability

The finite presentability of `H_n(G)` is Question 5.14 of
Mallery-Zaremsky, open even for finitely presented `G`.
For the tower, the following stronger statement is plausible.

**Finite shift-similar presentation.** The tower `G_infinity`
has a finite set of generators and relations whose closure under
the shifting maps is a presentation. The new local generator at
level `m` is one transposition. The top group acts transitively
on the copies, so the other transpositions are conjugates. The
wreath recursion is uniform under the shift. Therefore the
infinite presentation collapses to finitely many orbits.

If this holds, then `H_3(G_infinity)` is finitely presented by
the Houghton-like construction. The Houghton relations are
finite, the shift-similar presentation is finite, and the shift
relations are finite.

## Conditional theorem

Assume the finite shift-similar presentation of the tower and
`alpha_m(G_m) -> 0`. Then `H_3(G_infinity)` is a single finitely
presented group whose natural finite quotients have class
exponent tending to zero.

The two hypotheses are now the whole problem. The first is a
finite-presentation statement about a uniform wreath recursion.
The second is the finite-level exponent problem already recorded
in the growing-degree tower. The Houghton attachment does not
solve them, but it turns them into the only remaining gap.

## Why the ordinary Houghton group does not work

The ordinary Houghton group `H_3` has only solvable finite
quotients. The class-poor quotients `S_(3m)` of its finitary
subgroup are not normal. The braided Houghton group has the same
problem: the class-poor braid quotients are not normal in the
ambient group. The Houghton-like attachment only works if the
decorating group itself carries the class-poor quotients, which
is why the tower is the right decoration.

The table is `houghton_attachment`.
