# Local Fisher metric and curvature

The global Gaussian Fisher metric is constant and therefore
flat. This is the point-dependent version. At each query point
the k nearest family profiles define a Gaussian kernel with
bandwidth equal to the k-th distance. The kernel-weighted
covariance `Sigma_h(P)` gives the local metric
`g(P) = Sigma_h(P)^{-1}`.

## Method

* 88 family mean profiles, whitened by the global
  covariance.
* k = 15 nearest neighbours.
* 16 x 16 x 16 grid.
* Metric components smoothed with Gaussian sigma 0.8.
* Curvature from finite differences: Christoffel symbols,
  Riemann tensor, Ricci tensor, scalar curvature and the three
  coordinate sectional curvatures.
* Curvature code validated on stereographic S^3: scalar 5.962, K12 0.994.

## Coverage

* 2744 valid grid points out of 4096
  (67.0%).
* Condition number median 10.65, maximum 254.46.
* Invalid points are extrapolation regions, ill-conditioned
  local covariances, or the outer grid boundary.

## Curvature

| statistic | value |
|---|---|
| scalar mean | -0.454 |
| scalar median | -0.154 |
| scalar range | -11.334 to 3.155 |
| scalar positive fraction | 0.406 |
| K12 mean | -0.124 |
| K13 mean | -0.039 |
| K23 mean | -0.040 |
| K12 positive fraction | 0.416 |
| K13 positive fraction | 0.478 |
| K23 positive fraction | 0.388 |

## Bootstrap stability

Each run perturbs the whitened family profiles by Gaussian
noise sigma=0.05 and recomputes the metric field and the
curvature.

* Mean sign agreement with the original: 0.902.
* Fraction of valid points with sign agreement >= 0.8: 0.839.
* Median bootstrap standard deviation of the scalar: 0.205.

## Curvature by regime

| nearest tier | valid points | mean scalar | positive fraction |
|---|---|---|---|
| alternating wreath towers | 340 | -0.440 | 0.321 |
| binary automata | 1503 | -0.473 | 0.405 |
| branch groups | 661 | -0.250 | 0.492 |
| fiber tower | 128 | -0.343 | 0.336 |
| generalized Grigorchuk | 39 | 0.125 | 0.718 |
| growing rank | 73 | -2.486 | 0.027 |

## Reading the result

* Positive scalar curvature means the local trade-offs bend like
  a sphere: nearby information profiles converge. Negative
  scalar curvature means they bend like a saddle: the axes
  trade off in opposite directions in different neighbourhoods.
* The three sectional curvatures separate the coordinate
  planes. K12 is the alpha-iota plane, K13 the alpha-q plane,
  K23 the iota-q plane. Their signs can differ.
* The tier table shows which regimes carry which curvature.
  The automata region dominates the sample, so it dominates
  the valid grid.

## Caveats

* The local covariance is a kernel estimate from 15 points.
  The bandwidth is adaptive, but the estimate is noisy.
* The curvature is a second derivative of a smoothed field.
  Noise is amplified. The bootstrap sign stability is the
  relevant reliability measure, not the point value.
* The local Gaussian model is an approximation to the full
  Fisher metric of the class-size distribution.
* The grid is in the whitened chart. Curvature is a scalar
  invariant, but the smoothing is chart-dependent.

The tables are `local_fisher_metric`,
`local_fisher_curvature` and `local_fisher_summary`.
