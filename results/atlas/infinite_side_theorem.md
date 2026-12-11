# The infinite side for the Bishop-Schesler group

## Correction

The proof below is not complete.  A formal check of the H-norm
recursion shows that the base case fails.  The H-norm 1 elements are
`b_1 h b_2` with `b_i` in the rooted alternating group `B_l`.  The
`B_l` action mixes the `A`-part of `h`, so the `Gamma_l`-classes of
these elements are not controlled by H-classes.  The base count
`F_l(1,R) <= v_G(R)|A|` is false.  The subexponential conjugacy growth
bound is not proved.  The free subgroup proof is independent and
stands.  See `formal_conjugacy_growth_proof.md`.

This note records the original argument and the point where it fails.

## Theorem

Let `G` be the Grigorchuk group, with word growth

    v_G(R) <= exp(C R^alpha),   alpha = log 2 / log lambda < 1.

Let `Gamma` be the Bishop-Schesler branch group with base `G`.  Then:

1. `Gamma` is finitely generated, residually finite, and branch.
2. The level groups `W_n` satisfy `k(W_n) = |W_n|^{o(1)}`.
3. The conjugacy growth of `Gamma` is subexponential.  The number of
   `Gamma`-conjugacy classes of elements of word length at most `R` is
   at most `exp(O(R^alpha log R))`.

The first claim is Theorem B and Lemma 4.3 of Bishop-Schesler.  The
second and third are proved below.

## The level class number

The level group is the iterated wreath product

    W_n = B_0 wr B_1 wr ... wr B_{n-1},
    B_i = Alt(d_i),   d_i = |X_{i+1}| = |Q_{i+1}| + 5.

The group `W_n` has a normal series whose factors are `B_i^{N_i}` with

    N_i = d_0 d_1 ... d_{i-1}.

For a normal subgroup `N` of a finite group `H`,

    k(H) <= k(N) k(H/N),

so by induction

    k(W_n) <= prod_i k(B_i)^{N_i},
    |W_n| = prod_i |B_i|^{N_i}.

The local class number is `k(B_i) = p(d_i)`.  Hence the class exponent

    e_n = log k(W_n) / log|W_n|

is at most the weighted average of the local exponents

    e_i = log p(d_i) / log|B_i|

with weights `N_i log|B_i|`.  Each local exponent tends to zero as
`d_i` tends to infinity.  The weights are dominated by the last term,
because `N_{i+1}/N_i = d_i` and `log|B_{i+1}|/log|B_i|` grows with `i`.
The top terms have fixed denominators but weights that are negligible
against the last term.  Therefore `e_n` tends to zero and

    k(W_n) = |W_n|^{o(1)}.

The quotient criterion holds.

## The conjugacy growth

Let `n(gamma)` be the H-norm, the number of `H = G x A` factors in a
normal form over `H * B_0`.  A word of length at most `R` in the
generating set has

    n(gamma) <= C_1 R.

Every section at the first level has H-norm at most

    ceil(n(gamma)/2)

by Lemma 5.3.  The first-level sections are:

    x-section: the recursive element, in Gamma_1,
    y-section: a rooted permutation phi(g), in the image of G,
    z-section: a rooted permutation psi(sigma), in the finite group A,
    all other sections: identity.

The element is determined by its top action and its first-level
sections.  The y and z sections are rooted, so they have trivial
sections below.  The rigid stabilizer of the x-vertex is a copy of
`Gamma_1`, so it conjugates the x-section independently and fixes the
top action and the y, z sections.  Therefore the conjugacy class of
`gamma` is determined by the top and y, z data and by the conjugacy
class of the x-section.

The top and y, z data come from the H-factors.  An H-factor is an
element `(g, sigma)` of `G x A`, and its sections are `phi(g)` and
`psi(sigma)`.  A word of length at most `R` has at most `R` H-factors,
and their G-parts have total word length at most `R`.  The number of
possible `g` in the image is at most `v_G(R)`, and the number of
possible `sigma` is at most `|A|`.  Hence the number of possibilities
for the top and y, z data at one level is at most

    C_2 v_G(R)^3.

Define `F(n,R)` as the number of conjugacy classes of elements of
H-norm at most `n` and word length at most `R`.  The recursion is

    F(n,R) <= C_2 v_G(R)^3 F(ceil(n/2),R).

The base is an H-element of word length at most `R`.  Its class count
is at most the number of such elements, which is at most

    F(1,R) <= v_G(R) |A|.

Unrolling over `log_2 n <= log_2(C_1 R)` steps gives

    F(R) <= (C_2 v_G(R)^3)^{log_2(C_1 R)} v_G(R) |A|
         = exp(O(R^alpha log R)).

Since `alpha < 1`, the exponent `R^alpha log R` is `o(R)`.  Therefore
the conjugacy growth of `Gamma` is subexponential.

## What is used

- Theorem B and Lemma 4.3 of Bishop-Schesler give finite generation,
  residual finiteness, the branch property, and the rigid stabilizer
  decomposition.
- Lemma 5.3 gives the H-norm halving.
- The Grigorchuk group gives `v_G(R) <= exp(C R^alpha)` with `alpha`
  approximately 0.767.
- The level class bound uses the normal series of the iterated wreath
  product and `k(Alt(d)) = p(d)`.

## Conclusion

The argument above is conditional on Lemma A, and Lemma A fails at the
base case.  The subexponential conjugacy growth bound is not proved.
The free subgroup proof is independent.  The group has exponential word
growth.  Its conjugacy growth remains open and may be exponential,
since it contains `F_2`.  The group is not yet a counterexample to the
residually finite branch form of Guba-Sapir.

The proof does not use the fiber tower.  The fiber tower remains a
second construction with the quotient side and finite generation.  The
conjugacy depth lemma stated in `conjugacy_growth_route.md` is not
needed for this route.

## Exponential word growth

The Neumann-Segal subgroup of the alternating level groups gives a free
subgroup on two generators.  The proof is in
`free_subgroup_theorem.md`.  Hence the word growth of `Gamma` is
exponential.

The subexponential conjugacy growth bound above is not proved, so the
group is not yet a counterexample to the residually finite branch form
of Guba-Sapir.  The construction does not give a finite presentation,
so the finitely presented conjecture is not addressed.  It contains
`F_2`, so it is non-amenable and does not address the amenable version.
