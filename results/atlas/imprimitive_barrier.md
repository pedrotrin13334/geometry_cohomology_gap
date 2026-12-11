# The imprimitive block-diagonal barrier

This note records the test of the fallback proposed after the
alternating-top family: an imprimitive top that preserves a block
system, so disjoint supports are never conjugated across blocks.

## Construction

    G_1 = A_5,
    G_d = (G_{d-1} wr A_{b_d})^2.

The top is `A_{b_d} x A_{b_d}`, with two orbits of size `b_d` on the
`2 b_d` base blocks.  It fixes each orbit setwise, so a base element in
one orbit is never conjugated into the other.  Within an orbit the top
`A_{b_d}` is transitive, and the only lamplighter is the finite
`C_2 wr C_{b_d}`, or `C_2 wr C_{b_d-1}` when `b_d` is even, since
`A_{b_d}` has no `b_d`-cycle then.  The level-2 group is two-generated:
random pairs reach the full order `60^12` in the GAP check.

## Exact class numbers

For a base with `k` conjugacy classes, the census profile of `A_5`
gives

    P_5(k) = (k^5 + 35 k^3 + 24 k)/60 + (k^3 + k^2)/2 + k^3 + 2k.

At `k = 5` this is `337`, the census class number of `A_5 wr A_5`.
The level classes and orders are

    k_1 = 5,   k_d = P_{b_d}(k_{d-1})^2,
    |G_d| = (|G_{d-1}|^{b_d} |A_{b_d}|)^2.

For large `b` and `k` the identity class of `A_b` dominates the
Burnside sum and

    P_b(k) ~ k^b / |A_b|,
    log P_b(k) = b log k - log|A_b| + O(k^-2).

The script uses the exact profile formula for `b <= 10` and this
leading term for larger `b`.

## Fixed blocks

With `b_d = 5`:

| d | alpha | lamplighter |
|---|---|---|
| 2 | 0.236916 | 5 |
| 3 | 0.216638 | 5 |
| 4 | 0.214647 | 5 |
| 5 | 0.214448 | 5 |
| 6 | 0.214428 | 5 |
| 10 | 0.214426 | 5 |

The exponent converges to `0.214426`, not zero.  The lamplighter stays
bounded.

## Growing blocks

With `b_d = d + 4`:

| d | b | alpha | lamplighter |
|---|---|---|---|
| 2 | 6 | 0.217827 | 5 |
| 3 | 7 | 0.195859 | 7 |
| 4 | 8 | 0.194155 | 7 |
| 5 | 9 | 0.194039 | 9 |
| 6 | 10 | 0.194032 | 9 |

The exponent appears to converge to `0.19403`, and the lamplighter
grows with `b_d`.

With the degree choice `b_d = N_{d-1}`:

| d | b | alpha | lamplighter |
|---|---|---|---|
| 2 | 5 | 0.236916 | 5 |
| 3 | 50 | 0.166728 | 49 |
| 4 | 5000 | 0.165046 | 4999 |
| 5 | 5e7 | 0.165046 | 5e7 - 1 |

The exponent converges to `0.165046`.  The lamplighter sizes are
`5, 49, 4999, 49,999,999, ...` and explode.

## The recurrence

Let

    r_d = log|A_{b_d}| / (b_d log|G_{d-1}|).

The leading term gives

    alpha_d = (alpha_{d-1} - r_d)/(1 + r_d) + o(1).

Since `log|A_b|/b ~ log b`, the ratio is

    r_d ~ log b_d / log|G_{d-1}|.

The exponent decreases, and it tends to zero only if

    sum_d log b_d / log|G_{d-1}| = infinity.

The order log satisfies `log|G_d| >= 2 log|G_{d-1}|`, so
`log|G_{d-1}|` grows at least exponentially in `d`.  The sum can
diverge only if `b_d` grows roughly like `exp(c_d log|G_{d-1}|)` with
non-summable `c_d`.  In that regime the finite lamplighter
`C_2 wr C_{b_d}` has unbounded size.  The same compatible shift as in
the alternating-top family is then expected to give `C_2 wr Z` in the
inverse limit.

## The generator search

The block-diagonal top fixes the blocks, and the stall above applies to
it.  A less restrictive imprimitive construction keeps the top
transitive but lets the conjugating element preserve a block system.
The first tests used a single 3-cycle and a product of transpositions,
or periodic block systems, and generated only bounded diagonal groups
of orders 24, 18, 324 and 9.  The search was then repeated with
generators spread over all points and random block systems:

    x = product of disjoint 3-cycles on a random triple system,
    y = product of disjoint transpositions on a random pair system.

At degree 12 the random pairs stayed small, but at degrees 24 and 48
they generated the full alternating group.  Bounded-cycle
block-preserving generators do generate `A_m` for large `m`.

This points to the imprimitive diagonal product

    G = <x, y> <= prod_i A_{m_i},

with `x_i` and `y_i` random block-preserving generators of `A_{m_i}`
and `m_i = 24 * 2^i`.  Each `y_i` preserves a pairing and has bounded
cycles.  The level factors are still `A_{m_i}`, so the quotient
exponent decays as in the original diagonal product.  The long-cycle
shift of the original diagonal product is absent at the generator
level.  Whether a fixed word in `x,y` supplies a new shift is the next
test.

## Conclusion

The block-diagonal imprimitive top cannot be the both construction.  A
bounded block size keeps the lamplighter bounded but leaves a positive
exponent.  Block growth strong enough to send the exponent to zero
makes the lamplighter unbounded.  The quotient criterion and the
bounded lamplighter pull in opposite directions.

This is the imprimitive barrier for the block-diagonal top.  The top
that fixes the blocks protects the supports and also removes the
mixing.  The generator search opens a different imprimitive route: the
imprimitive diagonal product, where the conjugating element preserves
a block system but the level factors remain the full alternating
groups.  Its word growth is the next test.  The test is recorded in
`imprimitive_diagonal_product.md`: the quotient exponent decays, a
fixed shift word exists, no short lamplighter base was found, and the
direct ball bound is exponential to length 50.

Files: `imprimitive_stall.py`, `.json`, `.tsv` and the log, the
generation check `imprimitive_generation_check.g` and its log, and the
generator searches `imprimitive_diagonal_check.g` and its log.
