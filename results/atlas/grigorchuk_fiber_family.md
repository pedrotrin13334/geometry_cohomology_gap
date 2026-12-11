# The Grigorchuk-fibered alternating family

This note records a family that uses a contracting Grigorchuk layer at
the bottom and grows alternating kernels through a fixed `C_2`
quotient.  The first version put the pure Grigorchuk level group
`Gamma_{d-1}` in the top.  That version is not nested: the projection
kills the new `A_{m_d}` base and lands in `Gamma_{d-2}`, not in
`G_{d-1}`.  The recursive tower uses the previous level group as the
top.

## Construction

    G_1 = D_8,
    G_d = G_{d-1} x_{C_2} (A_{m_d} wr C_2).

The group `G_{d-1}` maps to `C_2` through the fixed sign quotient, and
the alternating wreath product maps to `C_2` through its top
transposition.  The projection `G_d -> G_{d-1}` is onto and its kernel
is the base `A_{m_d}^2`.  The finite lamplighter is therefore bounded
by `C_2 wr C_2`, not by a growing wreath product.

## Level 2

With `m_2 = 5` the level-2 group is

    G_2 = D_8 x_{C_2} (A_5 wr C_2),

of order 28,800.  GAP verifies that the two matched generators produce
the full fiber product.  The exact word ball is

| N | ball in G_2 | free group ball |
|---|---|---|
| 3 | 53 | 53 |
| 4 | 155 | 161 |
| 8 | 6,600 | 13,121 |
| 12 | 28,675 | 1,062,881 |
| 14 | 28,800 | 9,563,937 |

The ball matches the free group only to N=3, then falls far behind and
saturates at the group order.  This is the first finite-level ball in
the project that is not nearly free.  The group is small, so this is
encouraging but not decisive.

## Quotient exponent

The class number is bounded by

    k(G_d) <= k(G_{d-1}) k(A_{m_d} wr C_2),

and the order is

    |G_d| = |G_{d-1}| |A_{m_d}|^2.

The class number of `A_m wr C_2` is asymptotically `p(m)^2/2`.  With
`m_d = |G_{d-1}|` the growing base dominates the top.  Using the
Hardy-Ramanujan estimate for `p(m)`:

| d | m_d | alpha upper bound |
|---|---|---|
| 1 | 8 (D_8) | 0.773976 |
| 2 | 8 | 0.324092 |
| 3 | 3.251e9 | 2.15185e-6 |
| 4 | exp(1.359e11) | exp(-6.796e10) |

The exponent decays extremely fast.  The quotient criterion holds.

## Why this family is different

- The top is the previous level group, so the tower is a valid nested
  level system with surjective projections.
- The kernel `A_{m_d}^2` has fixed rank 2.
- The growing base dominates the order, so the quotient exponent still
  tends to zero.
- The `C_2` quotient is fixed, so the matched generators are compatible
  across levels.
- The level-2 word ball is far from free, unlike the alternating-top
  and fiber-product families.

## Level-3 orbit

The corrected level-3 group is `G_3 = G_2 x_{C_2} (A_5 wr C_2)`.  A
first orbit check used the product of the two natural actions: `G_2`
on 40 points and `A_5 wr C_2` on 10 points, for 400 points in total.
The four matched generators give a zero-vertex orbit of 20 points,
which saturates at R=4.  The product action is not the fibered tree
action, so this is only a finite-level data point.  The decisive
computation is the recursive fibered tree action.

## Status

The quotient side is strong, the level-2 fiber product is two-generated,
and the level-2 word ball is far from free.  The level-3 product orbit
is small, 20 of 400 points.  The infinite-group growth is still open.
The next implementation is the recursive fibered tree action, where the
`C_2` coordinate is shared and the alternating blocks sit at each
fiber-product stage.

Files: `grigorchuk_fiber_recursive_class.py`, its JSON and TSV,
`grigorchuk_fiber_check.g`, `grigorchuk_fiber_ball.py`,
`grigorchuk_fiber_level3_orbit.py`, their logs, and the earlier
`grigorchuk_fiber_class.py` for the non-nested pure-Gamma sequence.
