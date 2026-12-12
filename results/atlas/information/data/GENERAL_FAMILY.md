# General family theorem

The proof route for the alternating family uses five
hypotheses. They are necessary but not sufficient. The
shared-shift necklace cost applies to every tower family, so
none of them is a Guba-Sapir counterexample.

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

## Obstruction

H1-H5 are necessary but not sufficient. The shared-shift
necklace cost applies to every tower family. The defect is
linear in word length and the necklace count is exponential in
the defect. So every family satisfying H1-H5 has exponential
conjugacy growth.

## The frontier

* The alternating family `A_(d+n-1)`, `d >= 5`, fails the
  necklace step.
* The symmetric family fails H2: the sign lamplighter gives a
  quotient with exponential conjugacy growth.
* Chevalley families such as `PSL_n(q)` fail the necklace step.

No tower family in this paradigm is a Guba-Sapir counterexample.

The table is `general_family`.
