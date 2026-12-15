# The general tower fiber lemma T

The alternating tower is one point in a family.  The fiber lemma must
be stated so that every tower construction we have—alternating,
symmetric, PSL, Suzuki, mixed, regular, fixed—is an instance, with
only the local data and the generators changing.

## The tower datum

A tower datum consists of:

- finite local groups \(L_1,L_2,\dots\) with transitive faithful
  actions on sets \(X_i\), \(|X_i|=d_i\);
- a compatible generating family \(S=\{s_1,\dots,s_r\}\) of the dense
  subgroup \(G\), with the self-similar section structure;
- local class functions \(\mathrm{cl}_i\) on \(L_i\), in applications
  the conjugacy classes with the outer-automorphism and split
  subtleties resolved as the local group requires;
- the level quotients \(G_n=L_n\wr\cdots\wr L_1\) acting on
  \(\Omega_n=X_1\times\cdots\times X_n\), and the word metric of the
  compatible family.

The exact invariant is the recursive wreath datum: at each level, the
cycle type of the induced permutation of the blocks together with the
local class values of the products of the sections along the cycles,
recursively.

## Transfer, for any local class functions

The invariant is a class function of the group, for any local class
functions.  Distinct invariant values give distinct conjugacy classes,
so the number of classes met by the ball is at least the number of
invariant values.  Completeness is not needed, and the local groups
need not be alternating.  The fibers of the invariant are unions of
conjugacy classes, and the transfer only needs the class-function
property.

## The statement

> **T, general form.**  Let the dense subgroup have exponential word
> growth of rate \(\beta\).  There are \(\delta<\beta\) and \(R_0\)
> such that for all \(R\ge R_0\), at least \(e^{-\delta R}\) of the
> radius-\(R\) ball lies in invariant fibers of size at most
> \(\mathrm{poly}(R)\).

Then the class count in the ball is at least
\[
e^{-\delta R}e^{\beta R}/\mathrm{poly}(R)
=e^{(\beta-\delta-o(1))R},
\]
which is exponential conjugacy growth.

## The mechanism, uniform across the constructions

The fiber over an invariant value is controlled by the centralizers
of the recursive class data: the top centralizer of the induced block
permutation together with the twisted section centralizers along its
cycles.  Generic recursive data has a product of small local
centralizers, one per cycle, with no repetition to multiply them.
The ball fiber is the short-conjugate ambiguity of that centralizer,
and the word length is what makes a conjugate long.

The two quantitative inputs are:

1. **Local centralizer genericity.**  The generic local class has a
   small centralizer relative to the local group, equivalently the
   local class exponent \(\alpha(L_i)=\log k(L_i)/\log|L_i|\) is
   small.  This is exactly the class-poverty hypothesis of the paper,
   and it holds for the simple factors of unbounded degree
   (Dénes–Erdős–Turán for \(A_m\), the Lie-type estimates for
   PSL and Suzuki).
2. **Length control.**  The short conjugates are the conjugates by
   ball elements whose length budget survives conjugation.  The
   addressing cost is what makes a generic conjugate long; generic
   data has no addressing structure to exploit.

Given these, the density of generic data is the product of the
per-level genericity probabilities, which is \(e^{-\delta R}\) with
\(\delta\) controlled by the local failure rates, and T follows.

## Coverage of the constructions

- **Alternating tower:** local classes \(A_m\) with the split
  resolution, growing degrees.
- **Symmetric tower:** local cycle types, no splits.
- **PSL and Suzuki towers:** local classes on the projective line or
  ovoid; the class functions are the group classes, and the generic
  local centralizers are the torus or unipotent centralizers.
- **Regular tower:** the local class is the class of the abstract
  element represented by the regular permutation.
- **Mixed and fixed towers:** arbitrary products of the above.

In every case the fiber calculus is the same: class sizes from the
centralizer kernel, the residual-loss recursion across levels, and
the word-length restriction.  What changes is only the local class
function and the compatible generators.  That is the generality the
constructions require.

## The gaps in the general statement

1. The local centralizer genericity for an arbitrary simple factor
   family, with the failure rates summing to \(\delta<\beta\).
2. The length control for an arbitrary compatible family; the
   addressing cost is tower-dependent.
3. The density product over the levels, which is the generic-data
   induction.

The first gap is the local finite-group input and is where the
classification of finite simple groups enters.  The second and third
are the tower-recursion input, and they are the same for every
construction.

## Data

The alternating census (`alt_D4_fiber_histogram.json`), the C core
(`tower_core.c`), the PSL/Suzuki/regular/symmetric censuses
(`general_tops_census.md` and `s_prime_proof_attempt.md`), and the
cloud bridge (`cloud_residual_loss_bridge.md`).
