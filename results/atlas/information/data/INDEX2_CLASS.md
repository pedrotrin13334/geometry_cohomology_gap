# Index-2 class numbers of S3^n and the dense level-4 floor

For an index-2 subgroup $H$ of $S_3^n$ defined by the product
of the signs on a support $S$ of size $k$,

$$k(H)=\frac{(3^k+3)\,3^{n-k}}{2}.$$

The formula was checked in GAP on $S_3^3$:

| n=3 support | classes |
|---|---|
| 1 | 27 |
| 2 | 18 |
| 3 | 15 |

## The dense level-4 kernel

The dense level-4 kernel $N_4$ has index 2 in $S_3^{27}$.
Therefore

$$k(N_4)\in\left[\frac{3^{27}+3}{2},\ 3^{27}\right]
=[3812798742495,\ 7625597484987].$$

The class information is in
$[0.6075,0.6221]$. The maximum outer iota is 0.3282. The
sandwich floor is

$$[0.2793,0.2939].$$

This improves the rank-based dense floor 0.0498 by a large
factor. The exact value depends on the support size of the
sign functional, but the floor is positive for every support.

## The sibling

The sibling level-4 kernel has index 512 in $S_3^{27}$.
The index-2 formula does not apply. The C123 bounds stand:
the rank floor is vacuous and the exact class number remains
open.

## Relation to the class-growth analysis

The dense level-4 sandwich floor is now 0.2793 at worst.
That is a strong finite-level class-information input, much
closer to the level-3 floors 0.3055 (dense) and 0.2628
(sibling). The dense group's class information is bounded
below at level 4 without knowing its exact class number.

The sibling remains the bottleneck at this stage. Its level-4
kernel has index 512. C125 supplies the index-512 matroid
formula and a sibling level-4 floor of at least 0.2284, so
the rank floor is no longer vacuous.

Tables: `index2_class` and `index2_class_summary`.
