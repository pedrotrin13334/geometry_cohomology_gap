# Class-fusion comparison across the channel family

The sibling and Hanoi3 share the level-3 order
$816293376$. The dense group has level-3 order
$13060694016$. The class numbers and fusion matrices are
exact.

| group | $k_2$ | $k_3$ | $\alpha_2$ | $\alpha_3$ | added bits | uniform | max fiber | max/mean | eff. share | rate | $q_2$ | $q_3$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| auto_025434 | 14 | 427 | 0.4076 | 0.2952 | 3.408 | 3.330 | 90 | 2.95 | 0.269 | 0.168 | 0.389 | 0.352 |
| auto_011953 | 17 | 702 | 0.4376 | 0.3194 | 3.426 | 3.317 | 196 | 4.75 | 0.167 | 0.169 | 0.427 | 0.375 |
| auto_002498 | 22 | 2530 | 0.4313 | 0.3364 | 4.309 | 3.650 | 495 | 4.30 | 0.116 | 0.185 | 0.386 | 0.337 |

## What the comparison shows

All three groups have class numbers that grow much more
slowly than their orders, and all three fusions are
non-uniform. The maximum fibers are far above the mean,
so none of the towers is product-like. The fusion channel
is a family-wide property, not a one-group accident.

The statistics do not single out the sibling. Hanoi3 has
almost the same added entropy, 3.408 bits against 3.426,
and a more uniform fiber distribution, with a max/mean
ratio of 2.95 against 4.75. The dense group has the
smallest effective share, 0.116, and the largest class
count, 2530. The three coherence orderings disagree: the
sibling is the most skewed by max/mean, the dense group is
the most concentrated by effective share, and Hanoi3 is
the most uniform. Only the max/mean ordering puts the
sibling first, and even there the dense group is close.

The q ordering is sibling, Hanoi3, dense, with $q_3$
0.3747, 0.3519 and 0.3367. It matches the max/mean
ordering only in the sibling's first place. It does not
match the effective-share ordering. So the finite fusion
statistics do not give a clean cross-axis law with q.

The negative result is informative. The class-fusion
matrix at level 3 is not enough to separate the
counterexample candidate from a known L-presented branch
group. The bridge must include the word-length distortion
and the section-coherence cocycle, not the fusion counts
alone.

These are finite-level diagnostics. They do not prove
subexponential conjugacy growth for any of the groups.

Tables: `fusion_family` and `fusion_family_summary`.
