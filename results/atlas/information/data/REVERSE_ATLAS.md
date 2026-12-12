# Reverse maps from the manifold to groups

The forward map sends a group or level to
`P = (alpha, iota, q)`. It is many-to-one. The reverse map is a
correspondence, not a function. Three inverse layers are built.

## Coverage and metric

* 269 complete level rows, 88 families.
* Gaussian manifold: mean [0.719, 0.226, 0.271].
* Covariance condition number: 6.96.
* The Fisher metric is the pseudo-inverse of the family-profile
  covariance.

## Layer 1: point to nearest group

The nearest family is the Mahalanobis nearest neighbour of the
query point among the family mean profiles. The tables
`reverse_atlas_families` and `reverse_atlas_grid` store the
neighbours and the canonical representatives.

## Layer 2: point to tier region

The tier is the nearest centroid in the same metric.

| tier | label | families | alpha | iota | q | radius |
|---|---|---|---|---|---|---|
| 1 | binary automata | 65 | 0.777 | 0.201 | 0.282 | 4.013 |
| 2 | generalized Grigorchuk | 13 | 0.657 | 0.320 | 0.285 | 1.575 |
| 3 | alternating wreath towers | 3 | 0.260 | 0.170 | 0.043 | 1.048 |
| 4 | growing rank | 1 | 0.195 | 0.258 | 0.124 | 0.000 |
| 5 | branch groups | 5 | 0.560 | 0.380 | 0.299 | 2.081 |
| 6 | fiber tower | 1 | 0.390 | 0.038 | 0.141 | 0.000 |

Leave-one-out nearest-centroid accuracy: 52/88 (59.1%).

Confusion matrix (true tier -> predicted tier):

| true | predictions |
|---|---|
| 1 | 1: 42, 2: 19, 5: 4 |
| 2 | 1: 5, 2: 8 |
| 3 | 3: 2, 4: 1 |
| 4 | 3: 1 |
| 5 | 2: 4, 4: 1 |
| 6 | 3: 1 |

## Layer 3: point to structural coordinates

Linear regressions on the family profiles.

| target | R^2 | intercept | alpha | iota | q |
|---|---|---|---|---|---|
| log2 order | 0.618 | 62.926 | -65.988 | -35.344 | -0.056 |
| log2 classes | 0.591 | 13.719 | -12.371 | -3.089 | 0.570 |

The alpha coefficient is the alpha-order law in reverse: a
point with high alpha predicts a smaller group.

## The grid

* 74 occupied cells out of 1000.
* 926 empty cells.
* Mean fibre multiplicity: 3.22 families per occupied cell.
* Largest fibre: 21 families.

Top occupied cells by fibre multiplicity:

| cell | centre | rows | families | tier | representative | order |
|---|---|---|---|---|---|---|
| (7, 3, 2) | (0.75, 0.35, 0.25) | 21 | 21 | generalized Grigorchuk | a3_133b74f455 | 3.000 |
| (7, 3, 3) | (0.75, 0.35, 0.35) | 16 | 16 | binary automata | a3_0692245f3f | 3.000 |
| (9, 0, 3) | (0.95, 0.05, 0.35) | 16 | 13 | binary automata | a3_06e87f49c2 | 2.000 |
| (7, 3, 1) | (0.75, 0.35, 0.15) | 13 | 13 | binary automata | a3_094aa47880 | 3.000 |
| (7, 0, 2) | (0.75, 0.05, 0.25) | 9 | 9 | generalized Grigorchuk | a3_0692245f3f | 4.000 |
| (6, 4, 2) | (0.65, 0.45, 0.25) | 9 | 9 | generalized Grigorchuk | grig_12 | 7.000 |
| (7, 3, 4) | (0.75, 0.35, 0.45) | 8 | 8 | binary automata | a3_1d2a7bb409 | 3.000 |
| (6, 2, 2) | (0.65, 0.25, 0.25) | 8 | 8 | binary automata | a3_9ce9593008 | 5.000 |
| (9, 0, 2) | (0.95, 0.05, 0.25) | 10 | 7 | binary automata | a3_09103e5838 | 2.000 |
| (8, 2, 2) | (0.85, 0.25, 0.25) | 7 | 7 | binary automata | a3_06e87f49c2 | 4.000 |
| (6, 5, 2) | (0.65, 0.55, 0.25) | 6 | 6 | binary automata | a3_0e5e855f7b | 6.000 |
| (5, 3, 2) | (0.55, 0.35, 0.25) | 6 | 6 | binary automata | a3_b6433869c4 | 8.000 |
| (6, 2, 1) | (0.65, 0.25, 0.15) | 5 | 5 | binary automata | a3_ab7f68f337 | 5.000 |
| (9, 0, 1) | (0.95, 0.05, 0.15) | 6 | 4 | binary automata | a3_c15a83795b | 1.000 |
| (4, 5, 3) | (0.45, 0.55, 0.35) | 5 | 4 | generalized Grigorchuk | grig_123 | 12.000 |

## Demo queries

| query | point | nearest family | tier | distance | predicted log2 order | predicted log2 classes |
|---|---|---|---|---|---|---|
| channel-rich | (0.20, 0.26, 0.12) | growing_rank_A5 | growing rank | 0.005 | 40.932 | 10.581 |
| alpha-rich | (0.80, 0.20, 0.28) | a3_2890e318c6 | binary automata | 0.199 | 3.051 | 3.365 |
| branch | (0.56, 0.38, 0.30) | grig_122 | generalized Grigorchuk | 0.742 | 12.525 | 5.789 |
| low-volume | (0.20, 0.15, 0.05) | A6_tower | alternating wreath towers | 0.450 | 44.424 | 10.811 |

## What the reverse map shows

* The map is many-to-one. The grid has occupied cells with
  multiple families, so a point does not determine a group.
  The canonical representative is a section choice, not a
  canonical inverse.
* The tier centroids are separated enough for the nearest
  centroid to recover the tier in many cases, but the small
  tiers have few families and are easily absorbed by their
  neighbours. Tier 1 recovers 42 of 65 families, tier 2 recovers
  8 of 13. Tier 5 is absorbed by tier 2 (0 of 5), so the three
  axes do not separate branch groups from generalized Grigorchuk
  groups. Tier 4 and tier 6 are absorbed by tier 3.
* The channel-rich query maps back to growing_rank_A5 at
  distance 0.005. The inverse recovers the family almost exactly
  when the point lies in the sparse channel-rich region.
* The branch query maps to grig_122, not to a branch group.
  This is the same overlap seen in the confusion matrix.
* The structural regressions are coarse. They predict the
  order of magnitude of the group and the class count from the
  three axes, not the group itself.
* Empty cells are unattained information profiles. They are
  not groups with zero axes. They are regions the campaign
  does not cover.

## Caveats

* The Fisher metric is estimated from 88 family profiles. It
  is a Gaussian approximation, not the intrinsic metric.
* The tier labels are the atlas taxonomy, not intrinsic group
  invariants.
* The data is unbalanced. Tier 1 supplies 65 of the 88
  complete families.
* The inverse is a correspondence. A true inverse would need a
  classification of the fibres, which is open.

The tables are `reverse_atlas_families`, `reverse_atlas_tiers`,
`reverse_atlas_grid`, and `reverse_atlas_queries`.
