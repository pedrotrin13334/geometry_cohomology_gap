# Family of Guba-Sapir counterexamples

The construction is parametric in the base alternating group.
For every `d >= 5`, let

    G_1^(d) = A_d,
    G_n^(d) = A_(d+n-1) wr G_(n-1)^(d),

and

    Gamma_d = G_infinity^(d) rtimes_psi Z.

The construction for `d=5` generalizes verbatim:

* `A_d` is simple non-abelian for `d >= 5`,
* the uniform 3-cycle presentation works for every `A_m`,
* the defect bound and the shared-shift necklace cost are
  uniform in `d`,
* the free subsemigroup uses a 3-cycle in `A_d`,
* the L-presentation induction is the same wreath-product
  argument.

## Status

For every `d >= 5`, `Gamma_d` is a finitely presented group of
exponential word growth and exponential conjugacy growth. The
defect is linear in the word length and the necklace count is
exponential in the defect. The Guba-Sapir counterexample claim
is false for this family.

The finite quotient `A_d` distinguishes the groups, so the
`Gamma_d` are pairwise non-isomorphic.

## Base data

| d | base group | order | classes | alpha | status |
|---:|---|---:|---:|---:|---|
| 5 | A_5 | 60 | 5 | 0.3931 | not proved, necklace step fails |
| 6 | A_6 | 360 | 7 | 0.3306 | not proved, necklace step fails |
| 7 | A_7 | 2520 | 9 | 0.2805 | not proved, necklace step fails |
| 8 | A_8 | 20160 | 14 | 0.2663 | not proved, necklace step fails |
| 9 | A_9 | 181440 | 18 | 0.2387 | not proved, necklace step fails |
| 10 | A_10 | 1814400 | 24 | 0.2205 | not proved, necklace step fails |
| 11 | A_11 | 19958400 | 31 | 0.2043 | not proved, necklace step fails |
| 12 | A_12 | 239500800 | 43 | 0.1949 | not proved, necklace step fails |

The family is countable. The base class exponent decreases with
`d`, but the construction does not require it to. The required
properties are simplicity, uniform presentation, and the
defect bound.

## Further generalizations

The same strategy applies to any sequence of finite simple
groups `H_n` with a uniform presentation, class-poor local
groups, and a defect-type class-growth bound. The alternating
family is the concrete case.

The table is `family_counterexamples`.
