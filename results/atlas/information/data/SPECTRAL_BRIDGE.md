# Spectral bridge: Gibbs, Kesten and Fisher

## The spectral atlas

The level KNS measure is the empirical measure of the uniform-weight
Laplacian eigenvalues. The table `spectral_atlas` records its
moments, the Kesten gap and the Shannon entropy of the binned
measure. The deepest levels are:

| family | level | gap | variance | spectral entropy | Gibbs bits |
|---|---:|---:|---:|---:|---:|
| grigorchuk | 10 | 3.137e-06 | 0.3125 | 4.7934 | 0.056637 |
| basilica | 10 | 7.109e-05 | 0.3438 | 4.8489 | 0.030071 |
| hanoi3 | 6 | 3.856e-04 | 0.3333 | 4.0944 | 0.024116 |
| gs3 | 6 | 7.863e-04 | 0.2505 | 3.8485 | 0.032446 |
| fg | 6 | 1.082e-04 | 0.2497 | 3.5784 | 0.027773 |
| aleshin | 10 | 2.513e-01 | 0.1667 | 5.2545 | 0.014265 |
| A4_tower | 4 | 6.017e-04 | 0.0131 | 3.1462 | 0.003219 |
| A5_tower | 4 | 2.250e-04 | 0.0114 | 3.5962 | 0.002633 |
| A6_tower | 3 | 1.514e-03 | 0.0400 | 3.8706 | 0.005006 |
| A7_tower | 3 | 9.232e-04 | 0.0440 | 3.8758 | 0.005408 |
| growing_rank_A5 | 20 | 2.567e-03 | 0.0705 | 3.9192 | 0.003942 |

The gap is the finite-level Kesten gap. It falls geometrically for
the amenable families and stabilizes near 0.25 for Aleshin, the
free-like case.

## Gibbs versus Kesten

The Gibbs information and the spectral entropy are different
functionals. The Gibbs information is a relative entropy between
two Gibbs states on the level matrix algebra. The spectral entropy
is the Shannon entropy of the eigenvalue measure. In the atlas the
Gibbs values are two orders of magnitude smaller than the spectral
entropies.

This is not an accident of the sample. For a two-point spectral
measure with weights `p` and `1-p` on eigenvalues `a` and `b`, the
variance is `p(1-p)(a-b)^2`, the Shannon entropy is `H(p)`, and the
Gibbs relative entropy is a function of `p` and the inverse
temperature times `a-b`. The three functionals are independent.

## Fisher versus Kesten

The Fisher metric is the Hessian of the relative entropy on the
weight simplex. It depends on the eigenbasis of the Laplacian
relative to the generator permutations. The KNS measure depends only
on the eigenvalues. Hence the Fisher metric is not a function of the
KNS measure.

The table `fisher_spectral_pairs` shows the weaker statement that
the heat capacity, one spectral moment, does not determine the
Fisher curvature:

| family | level | heat capacity | Kubo-Mori bits | spectral entropy |
|---|---:|---:|---:|---:|
| basilica | 1 | 0.250000 | 0.567297 | 1.0000 |
| grigorchuk | 2 | 0.250000 | 0.972884 | 2.0000 |
| a4b_896a84ea76 | 3 | 0.296875 | 0.462211 | 2.7500 |
| grigorchuk | 3 | 0.296875 | 1.122075 | 3.0000 |
| a4b_896a84ea76 | 2 | 0.234375 | 0.462211 | 2.0000 |
| a4b_742f520864 | 2 | 0.234375 | 1.306300 | 2.0000 |

The pairs with equal heat capacity and different Kubo-Mori
curvature are the explicit separation. The statistical metric and
the spectral measure are different invariants.

The ledger items S5.1, S5.2 and S5.3 are satisfied by these tables.
