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

The exponent decays extremely fast.  The quotient criterion holds for
the growing tower.  The values are upper bounds from
`k(G_d) <= k(G_{d-1}) k(A_{m_d} wr C_2)` and the Hardy-Ramanujan
estimate for `p(m_d)`.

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

## Recursive fibered tree orbit

The recursive action has vertices

    (i_d, j_d, i_{d-1}, j_{d-1}, ..., i_1, k_1),

with `i_t` the `C_2` root at stage `t`, `j_t` the `A_{m_t}` block, and
`(i_1,k_1)` the bottom `D_8` binary tree.  The four fixed generators are
the Grigorchuk generators `a,b,c,d`, lifted through the tower with the
matching alternating base components: `A,C` have sign 1 and base
`a_{m_t}` in block 0, and `B,D` have sign 0 and base `b_{m_t}` in both
blocks.  At the bottom they use the standard `D_8` action.

With `m_t = 5` the orbit sizes are

| stages | tree size | zero orbit | random orbit | saturates at R |
|---|---|---|---|---|
| 3 | 400 | 20 | 80 | 6 |
| 4 | 4,000 | 20 | 100 | 5 |
| 5 | 40,000 | 20 | 1,200 | 12 |
| 6 | 400,000 | 20 | 1,200 | 10 |

The orbits are far below the tree at every stage and saturate at small
radius.  The zero vertex lies in a 20-point invariant set.  Generic
basepoints give 80 to 1,200 points.  This is the strongest confinement
signal in the project, but the orbit size does not grow monotonically
with the stage count, so it is a positive diagnostic rather than an
asymptotic proof.

## Contraction test

A direct word-growth bound needs the root sections to be shorter than
the element.  At level 2 the group has order 28,800 and the section
group has order 480.  For every element the maximum root-section word
length was computed:

| R | elements | max section |
|---|---|---|
| 1 | 8 | 1 |
| 4 | 357 | 4 |
| 7 | 3,648 | 7 |
| 8 | 6,552 | 7 |
| 11 | 1,144 | 7 |
| 12 | 64 | 6 |

The maximum section length follows the word length up to R=7 and then
saturates at the section-group diameter 7.  The simple halving
inequality `section <= R/2` fails at level 2.  The section group is
finite and small, so this is not decisive for the infinite tower, but
the direct constant-factor contraction is not supported by this test.

## Level-3 ball

The level-3 group has order 103,680,000 and acts on 400 points.  The
word ball with the four fixed generators is

| R | ball |
|---|---|
| 1 | 9 |
| 2 | 50 |
| 3 | 218 |
| 4 | 788 |
| 5 | 2,398 |
| 6 | 6,372 |
| 7 | 13,984 |
| 8 | 23,134 |
| 9 | 27,472 |
| 10 | 28,588 |
| 11 | 28,800 |

The ball saturates at 28,800 by R=11, exactly the level-2 group order,
against a level-3 group of order 103,680,000.  The free group ball at
R=11 is 354,293, so the level-3 ball is 8.1 percent of free.  The
level-3 section computation is too heavy for the current Python
approach, but the ball itself is a strong confinement result.

## Generation correction

GAP computes the order of the group generated by the four fixed
generators at level 3.  The result is

    |<A,B,C,D>| = 28,800,

not the full level-3 group of order 103,680,000.  The index is 3,600,
exactly `|A_5|^2`, the new kernel.  The four sequences generate a
diagonal copy of `G_2`.  The new alternating base is not generated.
The section group has order 1,728,000, also showing that the sections
are larger than the generated level group.

The level-2 ball, the recursive orbit, and the level-3 ball computed
earlier are therefore balls of this diagonal subgroup, not of the full
fiber-product tower.  The class exponent computed for the full `G_d`
is not realized by the four-generator group.

The natural six-generator repair also fails.  Adding two compatible
base sequences `X,Y` with components `(a,h_3)` and `(c,h_3)` at level
2 still gives

    |<A,B,C,D,X,Y>| = 28,800

at level 3, the same as the four-generator group, not the full
103,680,000.  The extra sequences remain inside the graph.  The graph
condition is about the relations of `G_{d-1}`, not about the number of
base components.

A different repair succeeds.  A compatible sequence `W` whose new top
section is a kernel element breaks the graph.  At level 3 the four
lifts plus one kernel element generate the full group of order
103,680,000.  GAP checks four kernel choices, and all four give the
full order.  The full group has 1,325 conjugacy classes, while the
four-generator graph has 65.  The same five compatible sequences work
at every level, so the full tower is finitely generated.  The
construction and proof are in `kernel_generator_tower.md`.

The fixed `m = 5` tower has exact class exponents 0.4065 and 0.3895 at
levels 2 and 3.  It does not decay.  The decaying values in the table
belong to the growing tower with `m_d = |G_{d-1}|`.

## Status

The full growing tower is finitely generated by five compatible
sequences, and its level class exponent decays.  The quotient criterion
holds.  The infinite conjugacy growth is open.  The earlier
four-generator balls and orbits describe the diagonal subgroup, not the
five-generator group.

Files: `grigorchuk_fiber_recursive_class.py`, its JSON and TSV,
`grigorchuk_fiber_check.g`, `grigorchuk_fiber_ball.py`,
`grigorchuk_tower_orbit.py`, `grigorchuk_contraction_test.py`,
`grigorchuk_contraction_test3.py`, `grigorchuk_sections_to_gap.py`,
`grigorchuk_level3_sections.g`, their logs, and the earlier
`grigorchuk_fiber_class.py` for the non-nested pure-Gamma sequence.
