# Spectral atlas

The level KNS measure is the empirical measure of the eigenvalues of
the uniform-weight Laplacian. The table `spectral_atlas` records its
moments, its gap at zero, its binned Shannon entropy and the L1
distance to the previous level.

There is no standard invariant in the literature called the Kesten
entropy. The entropy column below is the Shannon entropy of the KNS
measure at bin width `1/64` on `[0,2]`. The gap is the smallest
positive eigenvalue, the finite-level counterpart of the Kesten
spectral gap.

| family | level | vertices | gap | support | variance | entropy (bits) | L1 previous |
|---|---:|---:|---:|---:|---:|---:|---:|
| A4_tower | 4 | 256 | 0.000602 | [0.000, 0.458] | 0.013123 | 3.1462 | 1.2422 |
| A5_tower | 4 | 625 | 0.000225 | [0.000, 0.420] | 0.011357 | 3.5962 | 0.6560 |
| A6_tower | 3 | 216 | 0.001514 | [0.000, 0.910] | 0.040014 | 3.8706 | 1.1481 |
| A7_tower | 3 | 343 | 0.000923 | [0.000, 0.928] | 0.044037 | 3.8758 | 1.1020 |
| a3_09103e5838 | 8 | 256 | 0.666667 | [0.000, 2.000] | 0.333333 | 1.7673 | 0.0448 |
| a3_49fac96780 | 8 | 256 | 0.195262 | [0.000, 2.000] | 0.444444 | 2.9958 | 0.0675 |
| a3_5cc3f2be66 | 8 | 256 | 0.666667 | [0.000, 2.000] | 0.555556 | 1.9669 | 0.0901 |
| a3_7797be5f77 | 10 | 1024 | 0.004279 | [0.000, 1.996] | 0.333333 | 5.7314 | 0.2363 |
| a4b_742f520864 | 10 | 1024 | 0.011997 | [0.000, 1.835] | 0.187500 | 5.6519 | 0.2637 |
| a4b_896a84ea76 | 8 | 256 | 0.146447 | [0.000, 2.000] | 0.312500 | 3.7201 | 0.0557 |
| aleshin | 10 | 1024 | 0.251349 | [0.000, 1.749] | 0.166667 | 5.2545 | 0.2500 |
| basilica | 10 | 1024 | 0.000071 | [0.000, 1.707] | 0.343750 | 4.8489 | 0.0410 |
| fg | 6 | 729 | 0.000108 | [0.000, 1.500] | 0.249742 | 3.5784 | 0.0384 |
| grigorchuk | 10 | 1024 | 0.000003 | [0.000, 1.500] | 0.312499 | 4.7934 | 0.0156 |
| growing_rank_A5 | 20 | 100 | 0.002567 | [0.000, 1.467] | 0.070475 | 3.9192 | 0.3979 |
| gs3 | 6 | 729 | 0.000786 | [0.000, 1.500] | 0.250510 | 3.8485 | 0.0850 |
| hanoi3 | 6 | 729 | 0.000386 | [0.000, 1.667] | 0.333331 | 4.0944 | 0.0576 |

The Kesten gap separates the amenable families from the free-like
Aleshin automaton. For Grigorchuk, Basilica, Hanoi, GS3 and FG the
gap falls by roughly a constant factor at each level and approaches
zero. For Aleshin it stabilizes near 0.25, the finite-level shadow
of a positive spectral gap and nonamenability.

The spectral entropy is not the Gibbs information. It is the
entropy of the KNS measure, while the Gibbs information is a
relative entropy between two Gibbs states. The heat capacity is the
variance of the same measure, so the Gibbs coordinate uses one
moment of the spectral measure, not its entropy.
