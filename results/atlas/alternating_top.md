# The alternating-top family

This note records the first new construction after the diagonal product:
put the growing alternating group in the top instead of the symmetric
group.

## Construction

    G_1 = A_5,
    G_d = G_{d-1} wr A_{m_d},    m_d -> infinity.

The top is alternating.  The level groups are perfect and the
quotient exponent still decays.  But the lamplighter survives.

## Abelianization

    G_d^ab = G_{d-1}^ab x A_{m_d}^ab = G_{d-1}^ab = 0.

Every level group is perfect.  The symmetric-top family had
`W_d^ab = C_2^d`, which forced at least `d` generators.  That
obstruction is gone.

## Quotient exponent

The simple-group census gives the level-2 pairs `A_5 wr A_m` with
alternating tops:

| top | alpha |
|---|---|
| A5 | 0.236916 |
| A6 | 0.217827 |
| A7 | 0.203672 |
| A8 | 0.192503 |
| A9 | 0.183145 |
| A10 | 0.175115 |

The values decrease with the alternating rank.  The quotient side is
preserved by the alternating top.

## The lamplighter witness

The finite level-2 group `W = A_5 wr A_6` has trivial abelianization.
It is order `60^6 * 360`.  Take the base double transposition
`d = (1,2)(3,4)` in the first block and the top 5-cycle
`t = (1,2,3,4,5)`.  They generate a subgroup `H` of order 160 with
structure

    C2 x ((C2 x C2 x C2 x C2) : C5),

which is the finite lamplighter `C2 wr C5`.  The base involutions in
the five blocks are disjoint, and the top cycle permutes them.

So the lamplighter mechanism is present already at level 2.  In the
infinite growing-top family the compatible even shift is expected to
give `C2 wr Z`, and the word growth is exponential.

## Conclusion

The alternating top fixes the abelianization obstruction but not the
lamplighter.  The candidate fails the infinite-group criterion.  The
next construction is the imprimitive fallback: a top that preserves a
block system, so disjoint supports are never conjugated across blocks.

The imprimitive fallback is tested in `imprimitive_barrier.md`.  The
block-diagonal top keeps the lamplighter bounded, but the class
exponent stalls at a positive value, and any block growth strong
enough to send the exponent to zero makes the lamplighter unbounded.

Files: `alternating_top_check.g`, `.log` and the timing log.
