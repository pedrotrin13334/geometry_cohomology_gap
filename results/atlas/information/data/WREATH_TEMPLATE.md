# The wreath-product level template

The single-extension blueprint assumes maximal merging,
`k(G) = k(N)/|A|`. Most of the atlas violates that assumption.
The natural non-maximal template is the finite wreath product
`W(m,n) = C_m wr S_n`, a single extension with a non-maximal
action. The sequence over `n` is the level family. It is not
the exact level group of the tree tower, but its class/action
trade-off matches the automata, branch and Grigorchuk levels.

## The presentation

`W(m,n)` has generators `a_1,...,a_n` and `t_1,...,t_{n-1}`,
with relators

* `a_i^m`, `[a_i,a_j]`,
* `t_k^2`, `(t_k t_{k+1})^3`, `[t_k,t_l]` for `|k-l| > 1`,
* `t_k a_k t_k^-1 = a_{k+1}`, `t_k a_{k+1} t_k^-1 = a_k`,
* `t_k a_i t_k^-1 = a_i` for `i` not in `{k,k+1}`.

The group is finite of order `m^n n!`, so it is finitely
presented at every `(m,n)`. It has `2n-1` generators and
`O(n^2)` relators.

## The class number

By Clifford theory the characters of the abelian base are the
multisets of `n` values in `C_m`. The stabilizer of a multiset
with multiplicities `c_1,...,c_m` is a product of symmetric
groups, so

`k(m,n) = sum_{c_1+...+c_m=n} prod_i p(c_i)`,

the coefficient of `x^n` in `(sum_j p(j) x^j)^m`. The formula
matches GAP at all seven check points.

The coordinates are

`log2 |W| = n log2 m + log2(n!)`,
`iota = log2(n!) / log2 |W|`,
`alpha = log2 k(m,n) / log2 |W|`.

The action image is `S_n`, faithful for `n >= 2`.

## Coverage

* 132 grid points with `m` from 2 to 12 and
  `n` from 1 to 12.
* 88 atlas family means.
* Median nearest distance in `(alpha,iota)`: 0.044.
* Mean distance 0.055.
* Within 0.03: 26%, within 0.05: 56%, within 0.10: 94%.
* The non-maximal families have median distance 0.043, the maximal-merging families 0.059.
* On the 269 level rows the median distance is 0.022, with 78% within 0.10.
* 92% of the grid has `alpha + 2 iota > 1`, so the template lives mostly in the
  region that the maximal-merging blueprint cannot reach.

By tier, family means:

| tier | families | median distance | min distance |
|---|---|---|---|
| alternating wreath towers | 3 | 0.259 | 0.169 |
| binary automata | 65 | 0.047 | 0.000 |
| branch groups | 5 | 0.036 | 0.012 |
| fiber tower | 1 | 0.284 | 0.284 |
| generalized Grigorchuk | 13 | 0.037 | 0.009 |
| growing rank | 1 | 0.213 | 0.213 |

By tier, individual level rows:

| tier | levels | median distance | within 0.10 |
|---|---|---|---|
| alternating wreath towers | 3 | 0.259 | 0% |
| binary automata | 195 | 0.017 | 86% |
| branch groups | 12 | 0.036 | 100% |
| fiber tower | 1 | 0.284 | 0% |
| generalized Grigorchuk | 39 | 0.041 | 77% |
| growing rank | 19 | 0.218 | 0% |

## What the template says

* The maximal-merging line `alpha + 2 iota = 1` is not a
  single-extension existence boundary. It is the boundary of
  the maximal-merging parameterization. The wreath products
  are single extensions with non-maximal action, and they cross
  the line.
* A non-maximal action merges fewer classes than the maximal
  bound, so the class number stays high while the extension
  image is large. This is exactly the behavior of the
  automata, branch and Grigorchuk tiers.
* The template covers the automata, branch and Grigorchuk
  family means at median distance below 0.06. Their level
  means are close to the template.
* The alternating towers, the fiber tower and the growing-rank
  family are not on this grid, with distances 0.19 to 0.32.
  They have different fibers or a growing rank, so they need
  their own level templates.
* The sequence over n is the level family. Its inverse limit
  is `C_m wr S_infinity`, which is not finitely presented.
  The finite levels are finitely presented, but the branch
  limit is not. This is consistent with the open status of
  finitely presented branch groups (Kourovka 15.13).

## Caveats

* The comparison is in `(alpha, iota)` only. The Gibbs
  coordinate `q` needs the weighted orbital graph of the
  wreath product action and is not computed here.
* The wreath product is a level template, not the exact
  family. The coverage is an approximation of the family
  means, not an isomorphism of level rows.
* The class-number formula is exact for `C_m wr S_n` with
  `C_m` abelian. The GAP checks cover small cases.
* The grid is finite. Larger `m` and `n` extend the covered
  region but do not change the qualitative picture.

The tables are `wreath_template`, `wreath_coverage`,
`wreath_level_coverage`, `wreath_validation` and
`wreath_summary`.
