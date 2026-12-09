# Literature survey: finite-level problems and constraints

Distilled from a survey of problem lists, surveys, and recent papers. Every
entry records what is open, what the package could compute, and a confidence
label. Bibliographic details marked "verify" have not yet been checked
against the publisher record.

## 1. Hereditary conjugacy separability of Gupta-Sidki groups

- Question: are the Gupta-Sidki p-groups GS(p) hereditarily conjugacy
  separable, and hence p-hereditarily conjugacy separable? More generally,
  is this automatic for contracting regular branch groups with the
  congruence subgroup property?
- Source: Bishop, Ferov, Pengitore, arXiv:2409.06200, accepted in Groups,
  Geometry, and Dynamics. The question is stated after Theorem 5.15.
- Known: ordinary conjugacy separability of GS(p) for odd p and of the
  Grigorchuk group is due to Wilson and Zalesskii, Arch. Math. 68 (1997),
  441-449.
- Finite object: level quotients GS(3)_n, their finite-index subgroups, and
  conjugacy classes of pairs in those subgroups. The package computes the
  conjugacy data at level 4 (order 3^19, 18,091 classes).
- Why not cohomolo: the question is conjugacy separation, not module
  cohomology.
- Fit: indirect. Testing quotients of subgroups needs machinery beyond the
  current package.
- Confidence: question verified. The computational route is inferred.

## 2. Commutator width 2 of the Grigorchuk group

- Question: does the first Grigorchuk group have commutator width 2?
- Source: Fink, Internat. J. Algebra Comput. 24 (2014), 1213-1231,
  Question 4, DOI 10.1142/S0218196714500544 (verify).
- Known: finite commutator width holds. Fink proves bounded conjugacy width.
  A counterexample must have word length at least 17.
- Finite object: level quotients G_n. The commutator set is a union of
  conjugacy classes, so centralizer and class data enter. A quotient of width
  greater than 2 disproves the question.
- Why not cohomolo: commutator width is not a cohomology computation.
- Fit: medium. Needs a class-product implementation.
- Confidence: question verified. The finite-level route is inferred.

## 3. Twisted conjugacy separability of the Grigorchuk group

- Question: is the Grigorchuk group twisted conjugacy separable with respect
  to all automorphisms? Are the twisted classes closed?
- Source: D'Angeli, Rodaro, arXiv:2611.14127, Question 9.3 (verify).
- Known: ordinary conjugacy separability is known. The Reidemeister number
  is infinite for every automorphism of a saturated weakly branch group
  (Fel'shtyn, Leonov, Troitsky, Geom. Dedicata 134 (2008), 61-73).
- Finite object: Reidemeister numbers R_n(alpha) of the induced automorphisms
  on G_n, and twisted centralizers as stabilizers.
- Why not cohomolo: twisted conjugacy is non-abelian H^1 of a cyclic group.
- Fit: medium-high. Needs a twisted orbit implementation.
- Confidence: question verified. The mapping is inferred.

## 4. Conjugacy class growth in pro-p groups

- Question: is there a pro-p group whose number of conjugacy classes in its
  finite quotients grows non-exponentially?
- Source: Jaikin-Zapirain, J. London Math. Soc. 68 (2003), 699-711,
  DOI 10.1112/S002461070300454X (verify).
- Known: linear growth is impossible, and many known pro-p groups have
  exponential growth. No example with polynomial or intermediate growth is
  known. Jaikin-Zapirain (Adv. Math. 2011) proves the super-logarithmic
  bound `k(G) > C log log n / (log log log n) * log n` for nilpotent groups
  of order `n`, and notes the bound `a(G) >= sqrt(m)/(3p^3) - 1` for the
  abundance. Poland's theorem says abundance zero forces maximal class and
  order at most `p^(p+2)`, so every infinite tower must have positive
  abundance after level `p + 2`.
- Finite object: class numbers k(G_n) of the level quotients, read from the
  centralizer spectrum. The package reaches orders 2^42 and 3^29.
- Computed: the p = 3 maximal class main line has the exact class number
  `k(G_n) = 3^(n-2) + 8` for `n = 3..12`, so its density tends to one.
  The minimal class numbers at levels 3 to 7 are `11, 17, 19, 41, 107` and
  the minimal groups do not form a coherent sequence. For p = 5 the
  abundance-zero chain is coherent through level 7 with class numbers
  `49, 53, 73, 77`, and level 8 forces abundance at least one. The unique
  maximal class mainline for p = 5 has abundance `32, 162, 813` at levels
  7, 8, 9 and density `0.716, 0.752, 0.781`, increasing toward one. The
  permutation-module lamplighter tower has density one, and the affine
  unitriangular and congruence-subgroup towers have densities between
  one third and one half. The central cloud towers have density 0.30 to
  0.58. These are exponential.
- Extended Nottingham data: the level-quotient class numbers now reach
  order exponent 18, with values `9, 11, 17, 35, 41, 59, 113, 131, 185,
  219, 273, 339, 441, 459, 657, 963, 1161` and abundances `0, 0, 0, 1, 1,
  2, 5, 6, 9, 11, 14, 18, 24, 25, 37, 56, 68`. The density falls from
  `0.4459` at exponent 11 to `0.3691` at 16, `0.3678` at 17 and `0.3569`
  at 18, so the last decrement is `0.0109` and the density is not
  monotonically flattening. The ratio `k/n^3` falls to `0.136` at
  exponent 15, then rises through `0.160` at 16 and `0.196` at 17 to
  `0.199` at 18. For p = 5 the abundance is 0
  through order `5^6`, then `1, 1, 2, 2, 3` at exponents 7 to 11, with
  class numbers `29, 49, 53, 73, 173, 193, 293, 313, 413` and density
  falling to `0.34`. On this range the abundance is
  `max(0, floor((n-5)/2))`, linear in the order exponent. The whole p = 5
  range is inside Palfy's proven range `t <= 3p+1 = 16`, so it validates
  the enumerator against the published formula rather than extending it.
  The new values are the p = 3 ones beyond `t = 10`. The p = 2 table
  reaches exponent 29, with 1621 and 1622 classes at exponents 28 and
  29 and densities `0.3808` and `0.3677`, close to the p = 3 value
  `0.3569`. Both primes point to a common positive exponent near
  `0.36` to `0.37`, that is, polynomial class growth in the group
  order, rather than a density tending to zero. Palfy's formula is
  reproduced exactly on the whole proven range, `n <= 10` for p = 3 and
  `n <= 16` for p = 5. Beyond it the deviation `d = a - A` from the
  continuation of Palfy's third branch is `0, 1, 1, 4, 7, 7, 16, 34, 43`
  at exponents 10 to 18, with increments `1, 0, 3, 3, 0, 9, 18, 9`.
  The deviation increments measure the split classes beyond Palfy's
  baseline exactly: the extra split count is `8` times the increment,
  confirmed in the ramification dumps at `t = 13, 14, 16` and by the
  identities `S_17 = 153` and `S_18 = 99`. The period-3 pair pattern
  suggested by the increments through 16 predicted 819 classes at
  exponent 17. The computed value, 963, rejected that pattern and the
  cubic prediction of 755. At exponent 18 the increment drops back to 9,
  so the increments oscillate. The density staying between `0.36` and
  `0.45` over the computed range is more consistent with a positive
  limit than with decay to zero, but no clean limit has emerged. Both
  readings are subexponential. A `T=20` run would take about nine hours
  with the current code and is postponed. The natural tower is far ahead
  of the base-12 cloud tower in absolute class numbers, 1161 against
  3465 at `3^18`.
  Caveat: Jaikin-Zapirain's `r_n` is the maximum over all quotients of
  index `n`, and the level quotients are a subsequence, so this does not
  settle the pro-p question. It is the first tested family whose density
  stays bounded away from one, and the natural test case for the
  abundance growth beyond Palfy's range.
- Why not cohomolo: class growth is a conjugacy invariant.
- Fit: high for new data. The cube-root conjecture is a quantitative
  refinement for binary branch groups.
- Confidence: question verified. The conjecture is empirical.

## 5. Lamplighter R-infinity residual cases

- Question: determine R-infinity for the residual cases of A wr Z^k, in
  particular finite abelian A with k >= 2 and arbitrary finite non-abelian A.
- Source: Troitsky, arXiv:2208.13018, Math. Notes 113 (2023), 605-609
  (verify).
- Finite object: twisted orbit counts on A wr (Z/m)^k.
- Fit: low with current code. Needs twisted orbit counting.
- Confidence: question verified. The route is inferred.

## 6. Hanoi double coset separability

- Question: are the Hanoi towers groups H^(k), k >= 4, double coset
  separable? Describe the closure of PQ for H^(3).
- Source: D'Angeli, Rodaro, arXiv:2611.14127, Questions 9.1 and 9.2
  (verify).
- Known: the Grigorchuk group and the Gupta-Sidki 3-group are not double
  coset separable.
- Finite object: level quotients H^(k)_n and images of the subgroups P, Q.
- Fit: medium. Needs a double coset closure test.
- Confidence: question verified. The route is inferred.

## 7. Hanoi non-abelian level extensions

- Question: classify the level extensions
  `1 -> K_{n-1,n} -> H_n -> H_{n-1} -> 1` of H^(3), and determine the
  non-abelian H^2 classes and twist pairs.
- Source: no explicit problem in the literature. Background: Grigorchuk and
  Sunic, Groups St Andrews 2005, LMS Lecture Note Ser. 339 (2007), 36-95.
- Computed: level 2 has |H_2|=648, kernel order 108, I_alpha=4.1699,
  I_alpha_out=2.58496, and the extension splits.
- Fit: high for the twist pair. The exact profile is out of reach because
  there are 108^5 = 14,693,280,768 sections, and the extension is split, so
  the cocycle defect is zero without enumeration.
- Confidence: structural claim inferred.

## 8. Fabrykowski-Gupta computational conjectures

- Question: commutator width 2 and infinite Schur multiplier for the
  generalized Fabrykowski-Gupta groups.
- Source: Hartung, LMS J. Comput. Math. 13 (2010), 260-271 (verify).
- Fit: weak. The finite Schur multipliers are abelian and already accessible
  to HAP or GAP.
- Confidence: verified conjecture. Weak fit for a non-abelian package.

## Dead ends

- Amenability questions are not finite-level.
- Conjugacy separability of the Grigorchuk group and GS(p) is solved.
- Schur multipliers of the Grigorchuk level quotients are known:
  H_2(G_n,Z) is (C_2)^(2n-2) (Benli, arXiv:1011.3880).
- Growth degree and finite presentability are not centralizer questions.
- Non-amenability of H^(k), k >= 4, cannot be certified by finite quotients.

## Nottingham abundance

P. Hall's class number formula for a p-group of order `p^(2n+e)` is

    k(G) = (p^2-1) n + p^e + (p^2-1)(p-1) a,

where `a` is the abundance. The abundance of the natural Nottingham
quotients is computed in the following papers.

- P. P. Palfy, "The number of conjugacy classes in some quotients of the
  Nottingham group", Proc. Edinburgh Math. Soc. (II) 41 (1998), 369-384,
  DOI 10.1017/S0013091500019714. The abundance is given for order exponent
  `t <= 3p+1`.
- J. Sangroniz, "Conjugacy classes and characters in some quotients of the
  Nottingham group", J. Algebra 211 (1999), 26-41.
- I. O. York, Proc. Edinburgh Math. Soc. 33 (1990), 483-490, for
  `t <= p+1`.

The package computations reproduce these values and extend the table to
order exponent 16 for p=3, exponent 23 for p=2, and exponent 11 for p=5.
The p=5 range lies inside Palfy's theorem, so it validates the
enumerator. The p=2 and p=3 extensions go beyond `3p+1`.

Two further connections matter.

- Jaikin-Zapirain, "On the number of conjugacy classes in finite
  p-groups", J. London Math. Soc. (2) 68 (2003), 699-711, DOI
  10.1112/S002461070300454X. This is the same paper as the pro-p
  conjugacy growth function `r_n` in Section 4. It proves finiteness of
  p-groups of given abundance and shows that the Nottingham quotients do
  not answer Pyber's question on the minimum number of conjugacy classes
  of a p-group of given order negatively (verify the precise statement).
  Our abundance growth data is exactly the input to that question for
  the Nottingham tower.
- Kourovka Notebook problems 14.89-14.91 (Fernandez-Alcober, O'Brien,
  Shalev) ask whether coclass is bounded by a function of the abundance,
  whether a centralizer bound `|C_P(s)| <= p^f(a)` holds, and whether
  p-groups of every abundance exist. The Nottingham quotients realize
  abundances `a(n)` growing with the order exponent, so they are a
  natural test family for these questions.

The growth of the abundance beyond `3p+1` is the open quantitative
question. No later extension of Palfy's range surfaced in the search.
The core literature on the abundance is 1998-2009.
