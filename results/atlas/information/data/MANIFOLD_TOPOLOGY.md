# Persistent homology of the family profiles

The 88 family mean profiles are points in the three-axis space.
The Gaussian Fisher metric is the inverse of their covariance.
Whitening turns Mahalanobis distance into Euclidean distance, so
the alpha complex of the whitened points is the alpha complex in
the Fisher metric.

## The complex

* 88 family profiles.
* Covariance condition number: 6.96.
* Delaunay complex: 575 edges, 957 triangles, 469 tetrahedra.

## Betti curves

| alpha | H0 | H1 | H2 |
|---|---|---|---|
| 0.000 | 80 | 0 | 0 |
| 0.122 | 58 | 0 | 0 |
| 0.212 | 38 | 2 | 0 |
| 0.242 | 32 | 2 | 0 |
| 0.281 | 27 | 4 | 0 |
| 0.326 | 17 | 5 | 1 |
| 0.363 | 15 | 4 | 0 |
| 0.399 | 14 | 0 | 0 |
| 0.433 | 10 | 6 | 0 |
| 0.480 | 8 | 4 | 1 |
| 0.522 | 7 | 5 | 0 |
| 0.571 | 5 | 0 | 0 |
| 0.643 | 3 | 2 | 0 |
| 0.683 | 3 | 1 | 1 |
| 0.818 | 3 | 2 | 0 |
| 0.980 | 2 | 1 | 0 |
| 1.178 | 1 | 1 | 0 |
| 1.413 | 1 | 2 | 0 |
| 1.631 | 1 | 0 | 1 |
| 2.158 | 1 | 0 | 0 |

* Maximum H1: 8 at alpha 0.454.
* Integral of H1 over the filtration: 2.861.

## Bootstrap

Each run perturbs the whitened points by Gaussian noise sigma=0.05 and recomputes the alpha complex.

| statistic | value |
|---|---|
| original max H1 | 8 |
| bootstrap max H1 mean | 7.83 |
| bootstrap max H1 std | 1.39 |
| bootstrap max H1 range | 6 to 11 |
| fraction of runs with H1 > 0 | 1.00 |
| original H1 integral | 2.861 |
| bootstrap H1 integral mean | 2.028 |

## Interpretation

* H0 counts the connected components. It falls from the number
  of families to one as alpha grows. The scale at which it
  reaches one is the connectivity scale of the family profiles.
* H1 counts loops. A loop that lives over a long alpha interval
  is a hole in the family-profile distribution. A loop that
  appears only briefly is a sampling artifact.
* H2 counts voids. With 88 points in three dimensions it is
  usually short-lived when it appears at all.

## What the barcode says

* The original maximum H1 is 8 at alpha 0.454. The bootstrap maximum is 7.83 +/- 1.39 over 30 runs, with range 6 to 11. The original is inside the bootstrap distribution. The loops are stable to small perturbations.
* The original H1 integral is 2.861. The bootstrap integral is 2.028 +/- 0.175. The original integral is above the noise distribution, so the loops in the original profiles are more persistent than under random perturbation.
* H1 returns to zero at the full Delaunay complex, so the holes
  are intermediate-scale features. They are filled by the
  tetrahedra at large alpha.
* H2 is zero except for isolated short-lived bars, so the data
  is loop-like, not cavity-like.
* The loops live at alpha 0.2 to 0.55 in the whitened metric,
  the scale of the family separations. They are the
  quantitative version of the empty cells in the reverse atlas.
* The result is scale-dependent. The alpha complex at a fixed
  radius is the right object, not the cohomology of the flat
  three-dimensional cube.

## Caveats

* The sample is 88 family means and is unbalanced: 65 of the 88
  families are tier 1.
* The noise bootstrap tests stability to small perturbations,
  not resampling of the group families.
* The Delaunay joggle (QJ) perturbs the points slightly.
* The alpha complex is a 3D object. It sees the family means,
  not the individual level rows.

The tables are `manifold_topology_summary`,
`manifold_topology_betti` and `manifold_topology_bootstrap`.
