# The infinite-group target: the Grigorchuk group

This note records the switch from the level-quotient candidate to the
Grigorchuk-type construction for subexponential conjugacy growth of
the infinite group.

## The target

Let `G` be a finitely generated group with the word metric from a
finite generating set.  Its conjugacy growth is

    f(R) = number of conjugacy classes of G represented by words
           of length at most R.

Subexponential conjugacy growth means `f(R) = exp(o(R))`.

## The group

The standard Grigorchuk group

    G = <a,b,c,d>,

the 4-state binary self-similar group.  In the package it is
`GrigorchukGroups([1,2,3])`, and in the atlas it is the presentation
`grig012`.  It is a branch, just infinite, torsion 2-group of
intermediate word growth.

## The theorem

The conjugacy growth of the Grigorchuk group is intermediate.  The
known bounds are

    (1/n) exp(n^0.5)  <  f(n)  <  (1/n) exp(n^0.767)

up to constants.  The lower bound is the branch-group estimate, and
the upper bound follows from Bartholdi's word-growth bound.  Both
bounds are subexponential, so

    log f(n) / n -> 0.

The standard Grigorchuk group therefore meets the infinite-group
subexponential conjugacy growth criterion.  It is a classical
self-similar group, not a level-dependent one.

Reference: Conjugacy Growth and Conjugacy Width of Certain Branch
Groups, arXiv:1409.8222.

## The level-quotient contrast

The atlas has the level class numbers of `grig012`:

| n | order | k(G_n) | delta_n |
|---|---|---|---|
| 1 | 2 | 2 | 1 |
| 2 | 8 | 5 | 0.774 |
| 3 | 128 | 20 | 0.617 |
| 4 | 4,096 | 61 | 0.494 |
| 5 | 4,194,304 | 619 | 0.422 |
| 6 | 2^42 | 61,216 | 0.379 |

Here `delta_n = log k(G_n) / log|G_n|`.  The values decrease slowly,
and the ratio `k(G_n)/|G_n|^{1/3}` is nearly constant near 3.8 at
levels 3 to 6.  The cube-root conjecture would give

    k(G_n) = Theta(|G_n|^{1/3}),   delta_n -> 1/3.

So the level-quotient exponent is positive, while the infinite-group
conjugacy growth is subexponential.  The two measures are genuinely
different, and the Grigorchuk group is the clean example of the
difference.

## The five-site data

`grig012` has all five sites populated at levels 1 to 5 in
`atlas.sqlite`.  The level-5 records are

- cloud: `32:1310720;64:655360; ...; 4194304:2`,
- extension: `a2,2,2d32768z2`,
- Gibbs: 32 vertices, 15 bars, entropy 3.9068905938151577,
- orbital: rank 6, the same barcode,
- level_growth: `o4194304k619`.

The standard Grigorchuk group is the reference presentation of the
five-site atlas.  The generalized Grigorchuk family, 363 words over
`{1,2,3}` of length at most 5, gives 13 fingerprints and is also in
the atlas.

## What this means for the paper

- The infinite-group subexponential conjugacy growth target is met by
  the standard Grigorchuk group.  This is a known theorem, and the
  group is exactly the kind of classical self-similar group the paper
  studies.
- The level-quotient target `k(G_n) = |G_n|^{o(1)}` is a different and
  stronger statement.  The growing-alternating-base family is the
  level-quotient candidate, and its infinite group has exponential
  word growth.
- The Grigorchuk group shows that a positive level-quotient exponent
  does not imply exponential conjugacy growth of the infinite group.
  The paper should state both measures and use the Grigorchuk group
  for the infinite-group claim and the level-wise five-site
  computations for the atlas.

## Records

- `atlas.sqlite`: the presentation `grig012`, its `level`,
  `site_level`, `site_summary` and site-necessity rows.
- `results/logbook.md`: the level class numbers 2, 5, 20, 61, 619,
  61,216, the spectra, the delta and eta table, and the cube-root
  conjecture.
- `results/benchmarks.csv`: the Grigorchuk level-6 centralizer
  spectrum, 61,216 classes, 111 s CPU.
- The package function `GrigorchukGroups([1,2,3])` and the paper's
  Grigorchuk tower section.
