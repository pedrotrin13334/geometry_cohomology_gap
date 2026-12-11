# The growing-alternating-base family

This note records the candidate that survives the abelianization
obstruction, its explicit two-generator recursion, and its
subexponential class-number bound.

## The obstruction to the symmetric-top family

The growing-root family used the full level groups

    W_d = W_{d-1} wr S_{m_d},    W_1 = S_{m_1}.

Its abelianization is

    W_d^ab = C_2^d,

because the abelianization of a wreath product is the product of the
abelianizations and every S_m has abelianization C_2.  GAP confirms
`W_2^ab = [2,2]` and `W_3^ab = [2,2,2]`.  Hence W_d needs at least d
generators, and the inverse limit has abelianization C_2^N.  No
finitely generated group can have all W_d as quotients.  The full
growing-root family cannot be finitely generated.

## The modified family

Put the growing alternating group in the base:

    G_1 = A_5,
    G_d = A_{m_d} wr G_{d-1},    m_d -> infinity.

Since A_{m_d} is perfect for m_d >= 5,

    G_d^ab = A_{m_d}^ab x G_{d-1}^ab = 0.

All level groups are perfect, and the abelianization obstruction is
gone.

For the class number, let `N_{d-1}` be the degree of `G_{d-1}`, so
that `G_d` has base `A_{m_d}^{N_{d-1}}` and

    |G_d| = |A_{m_d}|^{N_{d-1}} |G_{d-1}|.

The Burnside formula gives

    p(m_d)^{N_{d-1}} / |G_{d-1}|
      <= k(G_d) <=
    p(m_d)^{N_{d-1}} k(G_{d-1}).

Therefore

    alpha_d ~ log p(m_d) / log|A_{m_d}| -> 0,

provided m_d grows fast enough that log|G_{d-1}| is negligible
compared with N_{d-1} log|A_{m_d}|.  A safe choice is m_d >= N_{d-1}.

## The two-generator recursion

Let `A_{m_d} = <a_d, b_d>` and `G_{d-1} = <x_{d-1}, y_{d-1}>`.  Define

    x_d = (a_d, 1, ..., 1) x_{d-1},
    y_d = (b_d, ..., b_d) y_{d-1}.

Theorem: `G_d = <x_d, y_d>`.

Proof.  The projection to `G_{d-1}` sends `x_d` to `x_{d-1}` and `y_d`
to `y_{d-1}`, so the image is `G_{d-1}`.  The kernel is the base
`A_{m_d}^{N_{d-1}}`.  At block 1 the sections of `x_d` and `y_d` are
`a_d` and `b_d`, which generate `A_{m_d}`.  The top `G_{d-1}` is
transitive on the `N_{d-1}` blocks, so the conjugates of the block-1
base generate `A_{m_d}` in every block.  Hence the kernel is contained
in `<x_d, y_d>`, and the two elements generate `G_d`.

The projections are compatible: `x_d -> x_{d-1}` and
`y_d -> y_{d-1}`.  The inverse limit therefore contains the two
compatible sequences `x = (x_d)` and `y = (y_d)`.  The group
`G = <x, y>` is two-generated and acts on the spherically homogeneous
tree with level degrees `m_1, m_2, ...`, and its level-`d` quotient is
exactly `G_d`.

The group is level-transitive, and its level groups are perfect and
two-generated.  It is a level-dependent self-similar group: the
alphabet at level d is the degree `m_d`, which grows with the level.
It is not a fixed-alphabet finite-state self-similar group, which the
barrier theorem forbids.

## Level-2 exact data

The simple-group census contains the level-2 groups `A_m wr A_5` with
top A5.  Their exponents are

| base | alpha |
|---|---|
| A5 | 0.236916 |
| A6 | 0.207104 |
| A7 | 0.181478 |
| A8 | 0.178992 |
| A9 | 0.165360 |
| A10 | 0.157510 |

The sequence decreases with the base size, as the bound predicts.

## Generation tests

GAP verifies:

| group | order | abelianization | two-generated |
|---|---|---|---|
| A6 wr A5 | 362,797,056,000,000 | trivial | yes, trial 2 |
| A7 wr A5 | 6,097,530,120,192,000,000 | trivial | yes, trial 2 |
| A5 wr (A5 wr A5) | 60^31 = 1.3264e55 | trivial | yes, trial 2 |
| A7 wr (A6 wr A5) | 3.9965e116 | trivial | yes, trial 3 |

The explicit level-2 pair `x_2 = (a,1,1,1,1)x_1`,
`y_2 = (b,b,b,b,b)y_1` generates `A_6 wr A_5` of order
362,797,056,000,000, confirming the recursion.

The files are `growing_alternating_base.g`,
`growing_alternating_base_level3.g`,
`growing_alternating_base_g3_trials.g`, their logs and timing logs,
and the reproduction script `run_growing_alternating_base.sh`.

## Word growth of the infinite group

The infinite orbit of the zero vertex was computed directly in the
inverse limit for `m_d = d+4`, with level `D = 50` and word radius 40.
The ball sizes are

| R | ball | ratio |
|---|---|---|
| 20 | 44,191 | 1.3005 |
| 25 | 135,518 | 1.2227 |
| 30 | 340,199 | 1.1952 |
| 35 | 833,699 | 1.1989 |
| 40 | 2,072,450 | 1.1984 |

The ratio `B(R)/B(R-1)` stays between 1.198 and 1.201 from `R = 35`
to `39`.  The orbit growth is exponential, and the word growth of
`G` is at least the orbit growth, so `G` has exponential word
growth.

The easy bound `conjugacy growth <= word growth` therefore gives
nothing.  Subexponential conjugacy growth of the infinite group would
need a direct bound on conjugacy classes.  The level-quotient result
does not supply it.

The computation takes 111 seconds and 1.0 GB.  The files are
`infinite_group_growth.py`, `.json`, `.tsv` and the logs.

## Status

The family is a two-generated group with perfect, two-generated level
quotients and

    k(G_d) = |G_d|^{o(1)}.

That is the level-quotient candidate.  The infinite group has
exponential word growth, so it is not a Grigorchuk-type
intermediate-growth group.  Whether its conjugacy growth is
subexponential remains open and requires a direct class bound.  The
remaining work for the paper is to fix the definition of
level-dependent self-similarity, state the exact growth condition on
`m_d`, and present the two-generator theorem and the class-number
bound as the main construction.
