# The q-distortion margin and the Guba-Sapir candidate region

The source-channel-distortion synthesis gives the class-growth
lower bound

`rate >= (alpha - iota) / D`,

where `D` is the distortion length in units of `log2 |G|`.
The Gibbs coordinate `q` is the heat capacity of the
Fisher-colored orbital graph. The bridge hypothesis is

`D >= exp(q log |G|)`.

If it holds, the class-growth bound carries the exponent
`alpha - iota - q`. The distortion margin is

`delta = q - alpha + iota`.

* `delta > 0`: the standard bound decays. Exponential word
  growth does not force exponential conjugacy growth through
  this route.
* `delta <= 0`: the bound still forces it.

## Tier table

| tier | families | alpha | iota | q | delta | positive | min rate |
|---|---|---|---|---|---|---|---|
| alternating wreath towers | 3 | 0.260 | 0.170 | 0.043 | -0.047 | 33% | 0.593 |
| binary automata | 65 | 0.777 | 0.201 | 0.282 | -0.295 | 12% | 0.473 |
| branch groups | 5 | 0.560 | 0.380 | 0.299 | +0.119 | 100% | 0.408 |
| fiber tower | 1 | 0.390 | 0.038 | 0.141 | -0.211 | 0% | 2.500 |
| generalized Grigorchuk | 13 | 0.657 | 0.320 | 0.285 | -0.051 | 46% | 0.703 |
| growing rank | 1 | 0.195 | 0.258 | 0.124 | +0.187 | 100% | -1.019 |

Across the atlas 21 of 88 families (24%) and 73 of 269 levels (27%) have positive margin.

## The positive-margin families

| family | tier | alpha | iota | q | delta | rate |
|---|---|---|---|---|---|---|
| basilica | branch groups | 0.630 | 0.444 | 0.385 | +0.200 | 0.439 |
| hanoi3 | branch groups | 0.408 | 0.277 | 0.321 | +0.190 | 0.408 |
| grigorchuk | branch groups | 0.577 | 0.473 | 0.292 | +0.188 | 0.428 |
| growing_rank_A5 | growing rank | 0.195 | 0.258 | 0.124 | +0.187 | -1.019 |
| a4b_970c791a4d | binary automata | 0.630 | 0.444 | 0.324 | +0.138 | 0.473 |
| a3_8217003050 | binary automata | 0.627 | 0.433 | 0.315 | +0.121 | 0.520 |
| a3_6ca04abc9f | binary automata | 0.624 | 0.433 | 0.310 | +0.119 | 0.897 |
| grig_123 | generalized Grigorchuk | 0.629 | 0.448 | 0.285 | +0.105 | 0.703 |
| grig_1232 | generalized Grigorchuk | 0.629 | 0.448 | 0.285 | +0.105 | 0.703 |
| grig_1233 | generalized Grigorchuk | 0.629 | 0.448 | 0.285 | +0.105 | 0.703 |
| grig_12 | generalized Grigorchuk | 0.636 | 0.448 | 0.285 | +0.098 | 0.727 |
| grig_121 | generalized Grigorchuk | 0.636 | 0.448 | 0.285 | +0.098 | 0.727 |
| grig_1213 | generalized Grigorchuk | 0.636 | 0.448 | 0.285 | +0.098 | 0.727 |
| a3_d6047acb3c | binary automata | 0.630 | 0.444 | 0.280 | +0.094 | 0.567 |
| a4b_60262579db | binary automata | 0.633 | 0.421 | 0.286 | +0.074 | 1.540 |

The branch groups are positive on every family. Basilica,
Hanoi3 and Grigorchuk have the largest margins, followed by
the growing-rank family. The negative side is the abelian
and high-alpha automata, where `alpha` is close to one and
`iota` is zero.

## The Guba-Sapir criterion

A finitely presented group with exponential word growth,
`delta > 0`, and a distortion exponent at least `q` is a
counterexample candidate. The first two conditions are met
by the branch region. The third is the bridge hypothesis.
Finite presentability is the missing piece.

* The branch region is exactly where finitely presented
  branch groups are open (Kourovka 15.13). Every known
  branch group is infinitely presented.
* The growing-rank family also has `delta > 0`, but it is a
  sequence of finite wreath products, not one finitely
  presented infinite group.
* The automata, Grigorchuk and towers are mostly `delta <= 0`.
  The standard bound still forces exponential conjugacy
  growth there, which is consistent with the known cases.

The branch groups are the sharp test. Their known conjugacy
growth is exponential or unknown, so `delta > 0` is not
sufficient for failure. It is the region where the standard
lower bound stops working and where the finite-presentation
obstruction sits.

## The bridge

The bridge `D >= exp(q log |G|)` is not a theorem in this
strong form. It fails for bounded-degree expanders, where
the gap is constant and the heat capacity is positive. The
correct form uses the gap exponent
`g = -log(lambda_1)/log N`. Under the hypothesis that the
distortion length is at least the mixing time, the spectral
bound gives `D >= c N^g`. The q-bridge follows when `q <= g`.
The q pass now records the gap and tests this condition.
The measured named levels satisfy it. The direction is to
populate the `q = g` boundary, the `q <= g` side (branch and
self-similar) and the `q > g` side (expanders and finite
simple groups). The full argument is in
`data/Q_DISTORTION_THEOREM.md`.

The heat capacity is the spectral variance of the
generating-set Laplacian. A high variance alone does not
force a small gap, which is why the strong form fails. The
gap is the quantity that controls mixing and distortion.

## Caveats

* The bridge is conditional, not a theorem. The strong form
  fails for expanders. The gap form `D >= c N^g` and the
  condition `q <= g` are in `Q_DISTORTION_THEOREM.md`.
* The tier split is empirical.
* The heat capacity depends on the Fisher-colored orbital
  graph. A different coloring or weight changes `q`.
* `delta > 0` does not prove polynomial conjugacy growth. It
  says the standard lower-bound mechanism decays.
* The growing-rank family is a sequence of finite groups, not
  one infinite finitely presented group.
* The branch groups have exponential or unknown conjugacy
  growth, so the positive margin is a candidate region, not a
  counterexample.

The tables are `q_distortion_families`, `q_distortion_levels`,
`q_distortion_tiers` and `q_distortion_summary`.
