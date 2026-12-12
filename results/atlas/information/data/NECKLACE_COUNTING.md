# Necklace proof of subexponential conjugacy growth

The shift `psi` inserts a zero at level 2 and shifts the local
classes one level deeper. Therefore a `psi`-orbit is a necklace
of local conjugacy classes.

## The spine tuple

A `psi`-orbit has a representative given by

* a top `A_5` class, fixed by `psi`,
* a finite sequence of local classes at levels `>= 2`.

Under `psi`, the top class is fixed, a zero is inserted at level
2, and the local sequence shifts one level deeper. The orbit is
the cyclic shift class of the nonzero local sequence.

## The defect bound

A local class of word length `L` has defect at most `2L`. The
total word length is at most `R`, so the total defect is at most
`2R`.

## The necklace count

The generating function for necklaces of partitions is

    N(x) = sum_{k>=1} phi(k)/k * log(1/(1 - P(x^k))),

where `P(x)` is the partition generating function.

The partition function has the singularity

    P(x) ~ exp(C/sqrt(1-x)).

Therefore

    log(1/(1-P(x))) ~ -C/sqrt(1-x),

whose coefficients are polynomial. The `k >= 2` terms have weaker
singularities. So the coefficient of `x^n` in `N(x)` is
polynomial in `n`.

## Theorem

The number of `psi`-orbits of word length at most `R` is
polynomial in `R`, hence subexponential. Therefore `Gamma_A` has
subexponential conjugacy growth.

## What remains

The Guba-Sapir counterexample needs exponential word growth. The
free subsemigroup proof is still open.

The table is `necklace_counting`.
