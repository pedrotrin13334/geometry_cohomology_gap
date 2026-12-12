# General family theorem

The proof route for the alternating family uses five
hypotheses. Any sequence of finite groups satisfying them gives
a Guba-Sapir counterexample by the same construction.

## The five hypotheses

**H1. Uniform L-presentation.** Finite generating sets `X_n` with
`X_(n+1) = X_n union {x_(n+1)}`, uniform relations, compatible
embeddings `H_n -> H_(n+1)`, and a shift endomorphism `psi`.

**H2. Simple local groups.** Finite simple non-abelian local
groups, or perfect groups with no finite shift-invariant
quotient.

**H3. Class-growth singularity.** The class-growth generating
function `P(x)` has the property that `log(1/(1-P(x)))` has
subexponential coefficients.

**H4. Highest-level detection.** A nontrivial `x` in `H_1` such
that `z` and `x z` generate a free subsemigroup by highest-level
detection.

**H5. Transitive action.** The top group acts transitively on the
blocks, and the wreath product presentation lemma applies.

## Theorem

Any family satisfying H1-H5 gives a finitely presented group of
exponential word growth and subexponential conjugacy growth.

## The frontier

* The alternating family `A_(d+n-1)`, `d >= 5`, is certified.
* The symmetric family fails H2: the sign lamplighter gives a
  quotient with exponential conjugacy growth.
* Chevalley families such as `PSL_n(q)` are the natural next
  test. H1 and H3 need verification.

The furthest certified extension is the alternating family. The
furthest abstract extension is any family satisfying H1-H5.

The table is `general_family`.
