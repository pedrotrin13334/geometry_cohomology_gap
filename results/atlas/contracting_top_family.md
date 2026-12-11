# The contracting alternating-top family

This note records the construction that follows from the contraction
lesson: the sections of the generators at a vertex are the previous
generators, not fixed base elements.  The level groups are

    G_1 = A_5,
    G_d = G_{d-1} wr A_{m_d},

and the generators satisfy

    x_t = (x_{t-1}, 1, ..., 1) alpha_t,
    y_t = (1, y_{t-1}, 1, ..., 1) beta_t,

with `alpha_t = (1,2,3)` and `beta_t` a cycle of length `m_t`.  The
sections are the previous generators, so a long word splits among the
branches instead of being carried unchanged to the next level.

## The recursion is valid

The top permutations generate `A_{m_t}`.  The top is transitive, so
the conjugates of the branch-1 section `x_{t-1}` generate `x_{t-1}` in
every branch.  The same holds for `y_{t-1}`.  Hence the base is the
full `G_{t-1}^{m_t}`, and the level group is the wreath product
`G_{t-1} wr A_{m_t}`.  The action on the tree gives the level maps, so
the groups are nested even though the abstract wreath product has no
projection onto `G_{t-1}`.

## Quotient exponent with linear degrees

With `m_d = d + 4` the exact census profiles give

| d | m | alpha |
|---|---|---|
| 2 | 6 | 0.217827 |
| 3 | 7 | 0.174673 |
| 4 | 8 | 0.168124 |
| 5 | 9 | 0.167241 |
| 6 | 10 | 0.167136 |

The exponent stalls near 0.1671 because the new top is too small
relative to the previous order.

## Quotient exponent with fast degrees

Take `m_d = k_{d-1}`, the class number of the previous level.  The
class number of `G_{d-1} wr A_{m_d}` is dominated by the coloured
partition number `p_{k_{d-1}}(m_d)`, whose saddle point is

    log p_c(c) = kappa c + o(c),   kappa = 1.6776014.

The first values are

| d | m_d | alpha |
|---|---|---|
| 1 | 5 | 0.393088 |
| 2 | 5 | 0.236916 |
| 3 | 337 | 0.0570701 |
| 4 | 3.381e245 | 1.6022e-4 |
| 5 | exp(3.381e245) | 4.737e-250 |

The exponent decays to zero extremely fast.  The quotient criterion
holds with the fast degree choice.

## Orbit growth

The zero-vertex orbit was computed for small degrees and for a
fast-growing degree sequence.

With `m_t = 2t+3` the four- and five-stage orbits saturate at the full
tree.  With the large degrees

    5, 11, 101, 1001

the orbit at radius 60 has 145,561 vertices, which is 2.6 percent of
the finite tree.  The ratio at R=60 is 1.0399, and the rate
`log(ball)/R` is 0.198.  Compare the fiber product, whose rate at
saturation was 0.422, and the non-contracting growing-alternating-base
family, whose rate was 0.363.  The contraction is visible.

The orbit is still growing at R=60, so this is not yet a subexponential
growth proof.

## Direct word-growth bound

The free model is `F = C_3 * Z`, because `x` has order 3 and `y` has
infinite order in the inverse limit.  At level 2 the group is
`G_2 = A_5 wr A_7`.  The normal forms of `F` were evaluated in `G_2`,
and distinct permutations were counted:

| N | free ball | distinct in G_2 | states |
|---|---|---|---|
| 15 | 531,097 | 501,605 | 504,526 |

The level-2 group is within 5.5 percent of the free ball.  The
contraction is visible in the orbit but not in the word ball: almost
all free words remain distinct in `G_2`.  The word growth is nearly
free over the computed range.

A deeper level has more room and is likely to be at least as free-like.
The direct word-growth route therefore does not support the
contraction candidate over this range.

## Split sections

The single-branch sections put `x` in branch 1 and `y` in branch 2.  A
Grigorchuk-style split was also tested:

    x = (x_1, y_1, 1, ..., 1) alpha_2,
    y = (y_1, x_1, 1, ..., 1) beta_2.

Both previous generators now appear in the first two branches.  The
level-2 group is again `A_5 wr A_7`.  The ball against the free group
`F_2` is

| N | free ball | ball in G_2 |
|---|---|---|
| 12 | 1,062,881 | 1,046,327 |

The deficit is 1.6 percent, and the per-step ratio is 2.9866 against
the free ratio 3.  The split sections still do not collapse the word
ball.  The contraction remains visible only in the orbit.

## Status

The construction has the quotient side with fast degrees, a valid
level-dependent self-similar recursion, and the strongest orbit
contraction signal.  The direct balls are nearly free in both section
choices: 501,605 of 531,097 with the single-branch sections at length
15, and 1,046,327 of 1,062,881 with the split sections at length 12.
The word-growth route does not support the contraction family.  The
both construction remains open.

Files: `contracting_top_orbit.py`, `.json`, `.tsv`, the fast-degree
log, `contracting_top_class.py`, its JSON and TSV,
`contracting_top_ball.py`, `contracting_split_ball.py`, their JSON and
TSV, and the logs.
