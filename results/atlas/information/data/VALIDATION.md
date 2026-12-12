# Validation audit of the positive Guba-Sapir route

The audit was run before writing the paper. The necklace series
is exponential in the defect. A later weighted-count attempt
used a wrong level-per-defect cost and is rejected. The defect
is linear in word length, so the exponential defect count is an
exponential word-length count.

## The defect grading

The necklace generating function is

    N(x) = sum_{k>=1} phi(k)/k * log(1/(1-P(x^k))).

The earlier argument placed the dominant singularity at `x=1`.
That is wrong. The singularity of `log(1/(1-P(x)))` is where
`P(x)=1`, i.e. where the nonempty partition generating function
equals 1. The equation `P(x)=1` has a positive root inside the
unit disk, at `x` about `0.37`.

Therefore the necklace series has radius of convergence
strictly less than 1, and its coefficients grow exponentially in
the defect.

## The computation

The number of necklaces of partitions for defect `D=1,...,12`
is

    1, 3, 6, 14, 28, 68, 148, 358, 845, 2061, 5018, 12458.

The last ratio is 2.48. This is exponential growth in the
defect.

## The word-length correction

The defect is linear in word length. A class of defect `d` has
local word length `Theta(d)`, at least `d/2` and at most `3d`
in the 3-cycle generators. The level constraint is `i >= d-3`.
The shift cost along a spine is shared: beads at levels
`i_1 < ... < i_k` have total `z`-count `2*i_k`, not the sum of
the levels. A necklace of total defect `D` costs `O(D)`.

So the necklace step proves exponential conjugacy growth. The
alternating tower is not a Guba-Sapir counterexample.

## What survives

* Finite presentability of the alternating tower, modulo the
  L-presentation induction. The necklace correction does not
  affect it.
* Exponential word growth from the free subsemigroup `z, xz`,
  after correcting `x` to a local 3-cycle in `A_6`.
* The local class-growth bound `c_m(L) <= e^(O(sqrt L))` for
  the single alternating groups.
* The Chevalley-family structural analysis.

## What is withdrawn

* The subexponential conjugacy growth claim is false.
* The construction satisfies Guba-Sapir.
* The family and Chevalley-family counterexample claims are
  false. The shared-shift cost applies to every tower family.

## Literature

The cited sources are real and relevant:

* Guba-Sapir, *On the conjugacy growth functions of groups*,
  Illinois J. Math. 54 (2010).
* Bartholdi, *Endomorphic presentations of branch groups*,
  J. Algebra 268 (2003).
* Mallery-Zaremsky, *Houghton-like groups from shift-similar
  groups*, J. Combin. Algebra 9 (2025).
* Guralnick-Kantor-Kassabov-Lubotzky, *Presentation of finite
  simple groups: a computational approach*, JAMS 21 (2008).
* Feit-Fine (1960) and Macdonald (1981) for the q-partition
  class formula.

The error is internal, not a citation problem.

## Script checks

The atlas build passes. The level-2 generator order
`362,797,056,000,000` and the PSL class data are correct. The
defect-graded necklace count and the corrected shared-shift
cost model both pass their checks.

## Paper recommendation

A paper claiming a Guba-Sapir counterexample would be wrong. An
honest paper can present the construction, the finite
presentability, the exponential word growth, and the necklace
obstruction as a negative result. The shared-shift cost model
explains why the tower families cannot be counterexamples.

The table is `validation_audit`.
