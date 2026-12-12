# Free subsemigroup in the simple alternating tower

Let `x` be a local 3-cycle in `A_6` at level 2. The elements `z`
and `x z` generate a free subsemigroup of `Gamma_A`. A top
`A_5` element does not work: `psi` fixes it, so it commutes
with `z`.

## Normal form

A word of length `n` in `z` and `x z` has normal form `g z^n`
with `g` in `G_infinity^A`. The exponent `n` is the number of
factors, so words of different lengths cannot collide.

The `x` factors contribute conjugates

    x_i = z^i x z^-i

at distinct levels.

## Highest-level detection

Let `i_max` be the largest level among the `x` factors. The
lower-level factors act on the blocks at level `i_max` by
permuting them, with trivial sections inside the blocks. The
factor `x_(i_max)` acts inside a block.

Therefore the deepest level where `g` acts nontrivially is
`i_max`, and the local action there is conjugate to `x`.

This recovers the highest-level `x`. Remove it and induct. The
whole sequence of `x` positions is recovered.

## Theorem

Different words in `z` and `x z` give different elements. So
`z` and `x z` generate a free subsemigroup, and `Gamma_A` has
exponential word growth.

## Status

Exponential word growth is proved. Combined with the necklace
theorem, `Gamma_A` is a finitely presented group of exponential
word growth and exponential conjugacy growth.

The table is `free_subsemigroup`.
