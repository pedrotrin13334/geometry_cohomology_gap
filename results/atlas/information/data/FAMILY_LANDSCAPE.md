# Family landscape and three-axis trends

The three axes are alpha (class information), iota (normalized
extension information), and q (Gibbs heat capacity). The index
is `sqrt(alpha^2 + iota^2 + q^2)` and the volume is
`alpha * iota * q`.

## Coverage

* 112 campaign families.
* 348 level rows, 269 with all three axes.
* 2 families have no level rows (A7_tower, aleshin).
* 18 finite simple groups (tier 8) and 3 finitely presentable families (tier 9) are alpha-only and do not enter the iota/q correlations.
* 10 new families cataloged separately, none with a complete three-axis profile yet.

## Tier summary

| tier | label | families | levels | complete | mean a | mean i | mean q | mean idx | mean vol | slopes | a down | i down | q down |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | binary automata | 65 | 195 | 195 | 0.777 | 0.201 | 0.282 | 0.878 | 0.039 | 65 | 48 | 23 | 36 |
| 2 | generalized Grigorchuk | 13 | 52 | 39 | 0.615 | 0.320 | 0.285 | 0.810 | 0.057 | 13 | 13 | 4 | 0 |
| 3 | alternating wreath towers | 4 | 3 | 3 | 0.260 | 0.170 | 0.043 | 0.316 | 0.002 | 0 | 0 | 0 | 0 |
| 4 | growing rank | 1 | 19 | 19 | 0.195 | 0.258 | 0.124 | 0.363 | 0.005 | 1 | 1 | 0 | 1 |
| 5 | branch groups | 5 | 12 | 12 | 0.560 | 0.380 | 0.299 | 0.751 | 0.064 | 2 | 2 | 0 | 1 |
| 6 | fiber tower | 2 | 2 | 1 | 0.398 | 0.038 | 0.141 | 0.416 | 0.002 | 0 | 0 | 0 | 0 |
| 7 | free-like | 1 | 0 | 0 | - | - | - | - | - | 0 | 0 | 0 | 0 |
| 8 | finite simple | 18 | 18 | 0 | 0.317 | - | - | - | - | 0 | 0 | 0 | 0 |
| 9 | finite presentable | 3 | 47 | 0 | 0.327 | - | - | - | - | 0 | 0 | 0 | 0 |

## Axis correlations

Pearson and Spearman correlations over the complete level rows.
Only pairs with at least 3 observations are shown.

| pair | n | Pearson | Spearman |
|---|---|---|---|
| log2_order / expected_defect | 234 | 0.978 | 0.949 |
| alpha / index | 269 | 0.932 | 0.867 |
| classes / expected_defect | 234 | 0.916 | 0.874 |
| alpha / expected_defect | 234 | -0.856 | -0.969 |
| class_entropy / expected_defect | 234 | 0.846 | 0.856 |
| iota / volume | 269 | 0.832 | 0.887 |
| log2_order / class_entropy | 249 | 0.801 | 0.972 |
| alpha / class_entropy | 249 | -0.759 | -0.775 |
| alpha / log2_order | 269 | -0.704 | -0.910 |
| index / log2_order | 269 | -0.684 | -0.813 |
| log2_order / classes | 269 | 0.676 | 0.983 |
| index / class_entropy | 249 | -0.633 | -0.664 |
| index / expected_defect | 234 | -0.629 | -0.833 |
| iota / expected_defect | 234 | 0.579 | 0.564 |
| q / index | 269 | 0.567 | 0.479 |
| alpha / iota | 269 | -0.479 | -0.526 |
| classes / class_entropy | 249 | 0.417 | 0.998 |
| iota / class_entropy | 249 | 0.412 | 0.412 |
| q / log2_order | 269 | -0.398 | -0.202 |
| alpha / q | 269 | 0.373 | 0.221 |
| volume / expected_defect | 234 | 0.371 | 0.416 |
| q / volume | 269 | 0.316 | 0.279 |
| alpha / classes | 269 | -0.316 | -0.836 |
| index / classes | 269 | -0.289 | -0.746 |
| iota / index | 269 | -0.220 | -0.195 |
| volume / log2_order | 269 | -0.206 | 0.211 |
| q / classes | 269 | -0.204 | -0.203 |
| volume / class_entropy | 249 | 0.187 | 0.253 |
| iota / log2_order | 269 | 0.142 | 0.405 |
| index / volume | 269 | 0.140 | 0.007 |
| alpha / volume | 269 | -0.118 | -0.325 |
| volume / classes | 269 | -0.114 | 0.167 |
| iota / classes | 269 | 0.069 | 0.358 |
| q / class_entropy | 249 | -0.066 | -0.048 |
| iota / q | 269 | -0.049 | 0.011 |
| q / expected_defect | 234 | -0.013 | -0.050 |

## Level trends

Slopes are least-squares fits of each axis against the level n,
for families with at least three complete levels.

* 81 families have at least three complete levels.
* alpha decreases in 64, increases in 6.
* iota decreases in 27, increases in 32.
* q decreases in 38, increases in 35.

The growing-rank family, the only one with 19 levels, has
slopes alpha -0.010, iota 0.013, q -0.010, index -0.001.

## Outliers

* highest index: a4b_aaf209b8b6 (1.179), a4b_8670f7e917 (1.163), a3_5cc3f2be66 (1.144), a3_06f2a7088a (1.118), a4b_d297780862 (1.068)
* highest volume: a4b_c5751aa4af (0.134), a3_4da8004725 (0.127), a3_665aee07b2 (0.127), a4b_ad92c77790 (0.125), a4b_970c791a4d (0.117)
* highest alpha: A_n (1.000), S_n (1.000), a3_06e87f49c2 (1.000), a3_06f2a7088a (1.000), a3_09103e5838 (1.000)
* highest iota: grig_12 (0.583), grig_121 (0.583), grig_1213 (0.583), grig_123 (0.583), grig_1232 (0.583)
* highest q: a4b_aaf209b8b6 (0.625), a4b_8670f7e917 (0.594), a3_5cc3f2be66 (0.556), a4b_ad92c77790 (0.500), a3_06f2a7088a (0.500)

## New family catalog

These families are not yet in the three-axis pipeline. The
table records what is known and what is missing.

| family | nature | finite model | classes | twist orbits | status |
|---|---|---|---|---|---|
| PSL(2,4) wr PSL(2,4) | PSL wreath tower | level 2, A5 wr A5 | 286 | 181 | class data only |
| PSL(2,8) wr PSL(2,8) | PSL wreath tower | level 2 | 30172 | 10204 | class data only |
| A6 wr A5 | alternating wreath tower | level 2 | 868 | 486 | class data only |
| Rattaggi Sigma_0 | product-of-trees lattice | conjugacy components n<=5 | - | - | components only |
| HNN stationary ansatz | HNN limit | stage 2 | - | - | stages collapse |
| HNN fixed target | HNN limit | stage 2 | - | - | unresolved |
| S-arithmetic Borel PU(m,A) | S-arithmetic Borel | q=1 class count | - | - | asymptotic only |
| Lamplighter C_p wr Z | lamplighter | standard generators | - | - | asymptotic only |
| Baumslag group | metabelian | finitely presented | - | - | asymptotic only |
| Branch tower (finite local groups) | branch tower | iterated wreath product | - | - | blocked |

## Candidate laws

* Alpha dilution. Alpha decreases with level in 64 of 81 families with at least three complete levels, and increases in 6.
* Alpha-order law. Alpha versus log2 order has Pearson -0.704 and Spearman -0.910. Larger finite groups have lower normalized class information.
* Alpha-iota trade-off. Alpha versus iota has Pearson -0.479 and Spearman -0.526.
* Volume separation. Mean information volume is tier 1 0.039, tier 2 0.057, tier 5 0.064, tier 3 0.002, tier 4 0.005.
* Q is not a function of the other axes. Iota versus q has Pearson -0.049, while q versus log2 order has Pearson -0.398.
* The index is dominated by alpha. Alpha versus index has Pearson 0.932, while iota versus index has -0.220.

## The growing-rank series

The growing-rank family is the only long level series, with 19
levels. Its slopes are the cleanest available test of level
laws:

* alpha -0.010,
* iota 0.013,
* q -0.010,
* index -0.001.

Alpha and q decrease, iota increases, and the index stays
nearly flat. The flat index is the most interesting feature:
the three axes move in compensating directions.

The growing-rank family is also the only tier where mean iota
(0.258) exceeds mean alpha (0.195). It is the one family in the
channel-rich regime. This is the information-theoretic reason it
is the most promising place to look for a twist construction,
even though it is not itself a twist tower.

## Unifying obstruction principle

The obstructions are not independent. They are the failure modes
of a single source-channel-distortion inequality.

For a construction with finite quotients `Q_n`, a twisting
automorphism of order `f_n`, and a word length `L_n` for the
classes of `Q_n` in the ambient group, let

* `H_n = log c_n` be the source entropy, where `c_n` is the
  number of classes of `Q_n`,
* `K_n = log f_n` be the channel capacity, the logarithm of the
  twist order,
* `D_n = L_n` be the distortion, the word length of the classes.

The twist identifies at most `f_n` classes per orbit, so the
twisted class count is at least `c_n/f_n`. The twisted class
growth rate is at least `(H_n - K_n)/D_n`. The twist succeeds
only if this rate tends to zero. There are three ways to make
it vanish, and each corresponds to a known obstruction.

**1. Channel too small.** If `H_n` grows faster than `K_n` and
`D_n` is polynomial, the rate is positive. The field-orbit
formula is the exact version: `c_n = q+1` and `f_n = log_2 q`,
so `q/log q` orbits remain. The fixed `A6` tower is the extreme
case `K_n = 0` on the top quotient. The necklace theorem is the
same inequality with the shift as a finite-capacity channel.

**2. Support constraint.** A two-class group has `c_n = 2`, so
the rate inequality is vacuous. The obstruction is a conserved
label: the order invariant. The channel cannot change the label
of a class. This is a support constraint on the source alphabet,
not a rate constraint. It is why two-class gluing fails for
`A_m`.

**3. Distortion too small.** The rate `(H_n - K_n)/D_n` can
vanish only if `D_n` grows exponentially. The torsion
obstruction says the known exponential-distortion mechanism
needs unbounded torsion-free coefficients. Finite local groups
give bounded coefficients and polynomial `D_n`, so the rate
stays positive. The S-arithmetic Borel group is the same:
finite coefficients, polynomial distortion, logarithmic twist.

A fourth failure mode sits before the inequality: the ambient
word length may not exist at all as a finite presentation. That
is the branch barrier. A finitely presented branch group is
Kourovka 15.13, open, and every known branch group is infinitely
presented.

The three-axis data is the empirical shadow of the inequality.
The identification is exact. Alpha is
`log2(k(G_n))/log2(|G_n|)`, the normalized source entropy.
Iota is
`log2(|Im(G_{n-1} -> Sym(N_n))|)/log2(|G_n|)`, the normalized
action information of the quotient on the level kernel `N_n`.
That action image is the channel capacity. q is the Gibbs heat
capacity, the thermodynamic distortion cost. The
landscape shows the expected signatures: alpha decreases with
group order, alpha and iota trade off, and the index is
dominated by alpha. A successful construction must either make
the twist capacity grow as fast as the class entropy, or make
the distortion exponential, or leave the branch regime. None of
the known families does all three.

| obstruction | source H | channel K | distortion D | failure |
|---|---|---|---|---|
| field-orbit | log(q+1) | log f | n | H-K > 0 |
| quotient | log c_top | 0 | n | K = 0 |
| necklace | linear in defect | finite | linear | H-K > 0 |
| order | 1 | log 2 | 0 | support label |
| torsion | linear in level | log f | polynomial | H-K > 0 |
| branch | linear | log f | undefined | no finite presentation |
| S-arithmetic Borel | linear in degree | log f | polynomial | H-K > 0 |

This is a synthesis, not a theorem. The orbit bound is rigorous
for each finite quotient. Making the principle a theorem needs a
uniform distortion bound and a support-label theorem. The
individual obstruction notes supply the cases.

## Caveats

* The campaign is unbalanced. Tier 1 has 65 of the 91
  families, and most families have only one or three levels.
* The correlations are dominated by tier 1. They describe the
  campaign as sampled, not a uniform sample of all groups.
* The slopes are short fits for all but the growing-rank
  family, so they are indicative rather than asymptotic.
* The Rattaggi component counts are upper bounds on class
  counts, not class counts, and the finite-level quotients
  are not the simple group itself.
* The new families are cataloged with their known invariants
  but not yet run through the alpha/iota/q pipeline.

The tables are `family_landscape`, `family_tier_summary`,
`family_axis_correlation`, and `family_catalog`.
