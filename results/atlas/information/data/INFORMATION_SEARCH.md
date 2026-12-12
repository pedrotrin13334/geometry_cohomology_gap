# Groups selected by the information laws

The class-information sandwich is used as a search criterion on
the small-group extension data. The data covers every proper
nontrivial normal subgroup of every group of order 8 to 64.

## Coverage

* 22294 extension rows over 556 groups.
* 0 sandwich violations.
* 0 rows with a tight lower bound.
* 6820 rows with a tight upper bound.
* 222 channel-rich rows, iota > alpha(E).
* Smallest lower gap: 0.022382.

## Channel-rich groups

These are the rows where the action image is larger than the
class count of the extension. The information laws select them
as the extensions with the most merging capacity per class.

| rank | group | |E| | |K| | k(E) | k(K) | k(Q) | |A| | alpha | iota | iota-alpha | split | K abelian |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 52,3 | 52 | 26 | 7 | 8 | 2 | 52 | 0.492 | 1.000 | 0.508 | false | 0 |
| 2 | 36,9 | 36 | 18 | 6 | 6 | 2 | 36 | 0.500 | 1.000 | 0.500 | false | 0 |
| 3 | 24,12 | 24 | 12 | 5 | 4 | 2 | 24 | 0.506 | 1.000 | 0.494 | true | 0 |
| 4 | 42,1 | 42 | 14 | 7 | 5 | 3 | 42 | 0.521 | 1.000 | 0.479 | true | 0 |
| 5 | 42,1 | 42 | 21 | 7 | 5 | 2 | 42 | 0.521 | 1.000 | 0.479 | true | 0 |
| 6 | 20,3 | 20 | 10 | 5 | 4 | 2 | 20 | 0.537 | 1.000 | 0.463 | false | 0 |
| 7 | 54,5 | 54 | 18 | 10 | 6 | 3 | 54 | 0.577 | 1.000 | 0.423 | true | 0 |
| 8 | 54,6 | 54 | 18 | 10 | 6 | 3 | 54 | 0.577 | 1.000 | 0.423 | true | 0 |
| 9 | 60,8 | 60 | 30 | 12 | 9 | 2 | 60 | 0.607 | 1.000 | 0.393 | true | 0 |
| 10 | 36,10 | 36 | 18 | 9 | 6 | 2 | 36 | 0.613 | 1.000 | 0.387 | true | 0 |
| 11 | 48,28 | 48 | 8 | 8 | 5 | 3 | 24 | 0.537 | 0.821 | 0.284 | false | 0 |
| 12 | 48,28 | 48 | 24 | 8 | 7 | 2 | 24 | 0.537 | 0.821 | 0.284 | false | 0 |
| 13 | 48,29 | 48 | 8 | 8 | 5 | 3 | 24 | 0.537 | 0.821 | 0.284 | true | 0 |
| 14 | 48,29 | 48 | 24 | 8 | 7 | 2 | 24 | 0.537 | 0.821 | 0.284 | true | 0 |
| 15 | 48,30 | 48 | 12 | 10 | 4 | 4 | 24 | 0.595 | 0.821 | 0.226 | true | 0 |
| 16 | 48,30 | 48 | 24 | 10 | 8 | 2 | 24 | 0.595 | 0.821 | 0.226 | false | 0 |
| 17 | 48,48 | 48 | 12 | 10 | 4 | 4 | 24 | 0.595 | 0.821 | 0.226 | true | 0 |
| 18 | 48,48 | 48 | 24 | 10 | 5 | 2 | 24 | 0.595 | 0.821 | 0.226 | true | 0 |
| 19 | 48,48 | 48 | 24 | 10 | 5 | 2 | 24 | 0.595 | 0.821 | 0.226 | true | 0 |
| 20 | 48,48 | 48 | 24 | 10 | 8 | 2 | 24 | 0.595 | 0.821 | 0.226 | true | 0 |

## Group-level winners

| group | order | rows | channel-rich rows | max iota-alpha | max source-channel |
|---|---|---|---|---|---|
| 52,3 | 52 | 2 | 1 | 0.508 | 0.492 |
| 36,9 | 36 | 2 | 1 | 0.500 | 0.500 |
| 24,12 | 24 | 2 | 2 | 0.494 | 0.506 |
| 42,1 | 42 | 3 | 2 | 0.479 | 0.521 |
| 20,3 | 20 | 2 | 1 | 0.463 | 0.537 |
| 54,5 | 54 | 5 | 2 | 0.423 | 0.577 |
| 54,6 | 54 | 5 | 2 | 0.423 | 0.577 |
| 60,8 | 60 | 8 | 2 | 0.393 | 0.607 |
| 36,10 | 36 | 8 | 3 | 0.387 | 0.613 |
| 48,28 | 48 | 3 | 2 | 0.284 | 0.441 |
| 48,29 | 48 | 3 | 2 | 0.284 | 0.441 |
| 48,30 | 48 | 5 | 2 | 0.226 | 0.488 |
| 48,48 | 48 | 7 | 4 | 0.226 | 0.488 |
| 64,32 | 64 | 11 | 5 | 0.217 | 0.514 |
| 64,33 | 64 | 11 | 5 | 0.217 | 0.514 |

## What the search found

* The sandwich holds on every row. The information laws are
  not approximate on this dataset.
* The channel-rich rows have a clear structure. 221 of 222
  have a non-abelian kernel, 201 of 222 have quotient order 2
  or 3, and 163 of 222 are split. The top 10 rows have a
  faithful action, `|A|=|E|`, so the whole group acts on the
  kernel. In general the action is large but not necessarily
  faithful.
* The channel-rich rows live in 80 distinct groups.
* The upper bound is tight in the opposite regime. These are the
  extensions where the kernel contributes all its classes, which
  happens with a small or trivial action.
* The lower bound is never tight in the library. The action
  always has at least one extra orbit. The smallest gap is
  0.022382.

## The information-theoretic push

The laws select large-action semidirect products: a non-abelian
kernel, a small quotient, and an action that sees much of the
group. The top rows are the faithful case. These groups
maximize the channel per class. They are the small-group
extremals that a twist construction would want to imitate.

The campaign's growing-rank family is the large-scale shadow of
the same structure. It is the only campaign tier with mean
iota > mean alpha, and its local groups are finite with a large
action on the level. The search says the small-group version of
that regime is the faithful-action semidirect product.

## Caveats

* The data stops at order 64 and contains no infinite families.
* The action image includes the inner automorphisms of the
  kernel, so `|A|` can equal `|E|` even when the quotient is
  small. That is the correct action for the orbit bound.
* The search uses class counts and action sizes only. It does not
  include the Gibbs heat capacity or the word-length distortion.
* A channel-rich extension is necessary for a class-merging
  construction, not sufficient. The labels and the distortion
  still have to match.

The tables are `information_search_rows`,
`information_search_groups`, and `information_search_extremes`.
