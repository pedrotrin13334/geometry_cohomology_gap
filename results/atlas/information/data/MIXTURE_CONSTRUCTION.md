# A mixture construction over the three-axis manifold

A single response surface is not general enough. The atlas has
several regimes: alpha-rich automata, channel-rich growing rank,
low-volume towers, and an overlapping branch/Grigorchuk region.
The mixture replaces the single blueprint by a gate over those
regimes.

## Components

LOO selection chose 3 components with diag
covariance. The tested configurations are

| k | covariance | LOO RMSE | LOO MAE |
|---|---|---|---|
| 2 | diag | 7.721 | 3.312 |
| 3 | diag | 7.628 | 1.951 |
| 4 | diag | 13.995 | 3.007 |
| 5 | diag | 14.709 | 3.284 |
| 6 | diag | 14.469 | 3.452 |
| 2 | tied | 7.379 | 2.608 |
| 3 | tied | 7.564 | 2.156 |
| 4 | tied | 13.867 | 2.926 |
| 5 | tied | 13.666 | 2.928 |
| 6 | tied | 12.943 | 2.785 |

| comp | weight | alpha | iota | q | effective n | anchor | anchor tier | anchor order | tiers |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.461 | 0.659 | 0.352 | 0.283 | 40.7 | a3_51cf03e065 | binary automata | 6.000 | binary automata: 26, generalized Grigorchuk: 11, branch groups: 4 |
| 1 | 0.425 | 0.710 | 0.150 | 0.246 | 37.4 | a3_133b74f455 | binary automata | 4.333 | binary automata: 29, alternating wreath towers: 3, generalized Grigorchuk: 2, fiber tower: 1, growing rank: 1, branch groups: 1 |
| 2 | 0.113 | 0.994 | 0.000 | 0.321 | 10.0 | a3_09103e5838 | binary automata | 2.667 | binary automata: 10 |

The anchors are the families closest to the component means,
chosen greedily and distinct. The top families by
responsibility are:

* component 0: grig_12, grig_121, grig_1213, grig_123, grig_1233
* component 1: A4_tower, A5_tower, A6_tower, a3_9038419f01, a4b_a052a5ce47
* component 2: a4b_aaf209b8b6, a3_5cc3f2be66, a4b_8670f7e917, a3_06f2a7088a, a4b_dd72c88e8a

## Fit

The gate is the Gaussian mixture posterior. The structural
coordinates use the single log-quadratic blueprint, which is
more stable than the local experts.

* Mixture gate: 3 components, diag covariance.
* Local expert LOO diagnostic: RMSE 7.628, MAE 1.951 bits.
* Blueprint LOO: RMSE 6.708, MAE 1.807 bits.

## The inverse

| query | point | top comp | posterior | anchor | predicted log2 order | predicted log2 classes | nearest family |
|---|---|---|---|---|---|---|---|
| channel-rich | (0.20, 0.26, 0.12) | 1 | 1.000 | a3_133b74f455 | 59.848 | 11.347 | growing_rank_A5 |
| alpha-rich | (0.80, 0.20, 0.28) | 1 | 0.999 | a3_133b74f455 | 4.439 | 3.435 | a4b_742f520864 |
| branch | (0.56, 0.38, 0.30) | 0 | 0.997 | a3_51cf03e065 | 8.011 | 4.075 | gs3 |
| low-volume | (0.20, 0.15, 0.05) | 1 | 1.000 | a3_133b74f455 | 65.872 | 13.347 | A6_tower |
| extrapolate: high iota | (0.30, 0.60, 0.10) | 1 | 1.000 | a3_133b74f455 | 26.656 | 6.840 | growing_rank_A5 |
| extrapolate: high alpha | (0.90, 0.05, 0.60) | 1 | 1.000 | a3_133b74f455 | 1.946 | 1.822 | a4b_aaf209b8b6 |
| extrapolate: centre | (0.50, 0.50, 0.50) | 1 | 0.954 | a3_133b74f455 | 4.290 | 1.981 | basilica |

## Coverage of the cube

Every cell of the 10 x 10 x 10 cube is assigned to its top
component. The cell counts are:

| component | cells | anchor |
|---|---|---|
| 0 | 210 | a3_51cf03e065 |
| 1 | 790 | a3_133b74f455 |
| 2 | 0 | a3_09103e5838 |

## Is this general enough?

* It is more general than the single blueprint. The mixture has
  multiple regimes, a posterior over constructions, and a full
  assignment of the cube.
* It is still anchored to the atlas. Each component is an
  explicit atlas family, so the mixture cannot create a group
  outside the atlas. It can interpolate between anchors and
  assign empty cells to the nearest regime, but existence at an
  empty cell is not proved.
* The mixture's value is the construction assignment, not a
  lower order error. The single blueprint remains the better
  structural predictor. The gate supplies the regime and the
  anchor.
* The mixture inherits the overlapping branch/Grigorchuk region.
  If two components split that region, the posterior still
  assigns the point to one anchor, not to a new construction.

## Caveats

* The components are statistical regimes, not intrinsic group
  invariants.
* The anchors are atlas families, not new finitely presented
  constructions.
* The LOO selection is on 88 family means. It is a small sample.
* The inverse is a distribution over anchors, not a group
  existence theorem.

The tables are `mixture_components`,
`mixture_family_responsibilities`, `mixture_inverse_demos`, and
`mixture_grid`.
