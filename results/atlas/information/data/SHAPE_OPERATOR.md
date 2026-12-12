# The shape operator in the full information space

The three-axis manifold is embedded in the eight-dimensional
information space by fitting the five extra coordinates as
quadratic functions of (alpha, iota, q). The ambient metric is
the regularized inverse correlation matrix of the eight
standardized features. The second fundamental form, the mean
curvature vector, and the shape operator in the mean normal
direction are computed on a grid inside the convex hull. The
Gauss equation `R = 9|H|^2 - |II|^2` is checked against the
intrinsic scalar curvature of the induced metric.

## The embedding

* 78 families have all eight features: 65 binary automata and 13 generalized Grigorchuk.
* This is the main limitation of the computation. The
  full-feature embedding covers the automata region of the
  atlas, not all nine tiers. The other tiers lack one or more
  of the five extra features.
* Ambient metric condition number: 98.45 (ridge 0.01).
* Quadratic fit residual: mean 0.55, max 1.23 standard deviations across the five extra features.

| extra feature | quadratic R^2 | used in subset |
|---|---|---|
| class_entropy | 0.870 | yes |
| expected_defect | 0.956 | yes |
| m2 | 0.731 | yes |
| gibbs_entropy | 0.392 | no |
| kubo_mori_bits | 0.320 | no |

## Shape operator invariants

* 1468 valid grid points.
* `|II|^2` mean 1.295, median 1.067.
* Trace part `3|H|^2` mean 0.410, trace-free part `|II|^2 - 3|H|^2` mean 0.885.
* `|H|^2` mean 0.137, median 0.120.
* Gauss scalar mean -0.064, range -1.202 to 0.709, positive at 52% of the points.
* Mean-direction principal curvatures: mean 0.350, absolute mean 0.358, range -0.143 to 1.756.
* All three principal curvatures positive at 77% of the points.
* The curvature is mostly in two directions: the largest
  principal curvature is positive at every point, the middle
  one at almost every point, and the smallest one mixes signs
  around zero. The same pattern holds under the Euclidean
  metric.

## Gauss check

* Induced scalar curvature mean -0.063.
* Gauss error mean 0.001, absolute mean 0.010, absolute max 0.083.
* The small error validates the second fundamental form and
  the sign convention.

## Metric robustness

The same computation with the standardized Euclidean ambient
metric (identity):

* `|H|^2` mean 0.046 versus 0.137.
* `|II|^2` mean 0.497 versus 1.295.
* Pearson correlation of `|H|^2`: -0.303, Spearman -0.374.
* Pearson correlation of `|II|^2`: 0.070, Spearman 0.008.
* All three principal curvatures positive at 53% of the points under the Euclidean metric.
* The magnitudes and the pointwise pattern depend on the
  ambient metric. The positivity of the bending survives, but
  the spatial ranking does not. The shape operator is a
  metric-dependent summary, not an invariant of the family
  data alone.

## Sensitivity to the poorly fitted coordinates

The same computation with only class_entropy, expected_defect
and m2 (quadratic R^2 above 0.7), a six-dimensional ambient
space:

* `|H|^2` mean 0.141 versus 0.137, Spearman 0.946.
* `|II|^2` mean 1.117 versus 1.295, Spearman 0.963.
* Dropping gibbs_entropy and kubo_mori_bits lowers the
  magnitude of `|II|^2` by about 14% but leaves the
  spatial pattern almost intact. Those two coordinates carry
  little smooth structure.

## Mean curvature by regime

| tier | families | mean II2 | mean H2 | mean k1 | mean k2 | mean k3 | all positive |
|---|---|---|---|---|---|---|---|
| binary automata | 65 | 1.014 | 0.112 | 0.022 | 0.250 | 0.655 | 60% |
| generalized Grigorchuk | 13 | 0.682 | 0.069 | -0.019 | 0.198 | 0.575 | 23% |

The grid points nearest to each tier:

| nearest tier | valid grid points |
|---|---|
| binary automata | 1446 |
| generalized Grigorchuk | 22 |

## Reading the result

* The shape operator measures how the 3-axis manifold bends in
  the full information space. `|II|^2` is the total extrinsic
  bending, `|H|^2` the mean bending, and the eigenvalues of the
  mean-direction shape operator are the signed principal
  curvatures.
* The manifold is extrinsically bent but nearly intrinsically
  flat. The total bending is order one and its trace-free
  part is about twice the trace part, but the Gauss scalar
  is small because the two contributions nearly cancel. The
  induced metric is much flatter than the extrinsic bending
  suggests.
* Two principal curvatures are positive at essentially every
  point. The smallest one mixes sign around zero. The
  manifold bends toward the mean normal along two principal
  directions and is nearly flat along the third.
* The local Fisher curvature of C99 was negative on average
  under a different metric. The induced scalar curvature here
  is near zero and changes sign. The two metrics do not give
  comparable magnitudes. They agree only that the automata
  bulk has no large, stable positive scalar curvature.
* The result is metric-dependent. The correlation Fisher
  metric and the Euclidean metric give the same sign pattern
  for the two larger principal curvatures, but different
  magnitudes and different pointwise rankings of `|H|^2` and
  `|II|^2`.
* The two coordinates with weak quadratic fits add noise, not
  structure. The six-dimensional well-fit embedding preserves
  the spatial pattern at Spearman 0.95.
* The 78 families are only the binary automata and
  generalized Grigorchuk tiers. The shape operator describes
  the automata region of the atlas, not the whole atlas.

## Caveats

* The extra features are fitted by a quadratic polynomial. The
  R^2 column shows which coordinates are well represented.
  gibbs_entropy and kubo_mori_bits are weak fits and are
  treated as noise in the sensitivity run.
* The ambient metric is the regularized inverse correlation
  matrix. The smallest correlation eigenvalue and the ridge
  control the stiffness.
* The shape operator is evaluated inside the convex hull of
  the 78 families. It is an interpolation, not an
  extrapolation.
* The mean-direction shape operator is a summary of a
  five-dimensional normal bundle. The full second fundamental
  form has more data than the three principal curvatures.
* The 78 families are only two tiers. The computation does
  not cover the tower, fiber, hybrid, or finite tiers.

The tables are `shape_operator_embedding`,
`shape_operator_families`, `shape_operator_grid` and
`shape_operator_summary`.
