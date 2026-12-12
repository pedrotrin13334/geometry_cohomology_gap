# Guba-Sapir counterexample

Let

    Gamma_A = G_infinity^A rtimes_psi Z,

where

    G_1 = A_5,   G_n = A_(n+4) wr G_(n-1).

The ingredients are:

1. **Finite presentability.** The alternating tower has a finite
   L-presentation with the 3-cycle generators. The cyclic
   semidirect product `Gamma_A` is finitely presented.

2. **No finite shift-invariant quotient.** The local groups
   `A_(n+4)` are simple. A finite shift-invariant quotient kills
   every local group and is trivial.

3. **Class-poor finite quotients.** The finite quotients `G_n`
   have class exponent `alpha(G_n) -> 0`.

4. **Exponential word growth.** The elements `z` and `x z`,
   with `x` a local 3-cycle in `A_6` at level 2, generate a
   free subsemigroup. A top `A_5` element would commute with `z`.

5. **Exponential conjugacy growth.** The necklace count is
   exponential in the defect, and the defect is linear in the
   word length. The shared-shift cost makes the count
   exponential.

## Status

The finite presentability and exponential word growth parts
stand. The construction has exponential conjugacy growth and
satisfies Guba-Sapir. It is not a counterexample.

The table is `guba_sapir_counterexample`.
