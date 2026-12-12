# Follow-up on the channel-saturated candidates

## The index-2 identification

The full level-2 group is `S3 wr S3` of order 1296. Its
abelianization is `C2 x C2`, so it has three index-2
subgroups. GAP identifies them:

* `Hanoi3` is the alternating index-2 subgroup, order 648,
  14 classes.
* `auto_011953` is one of the two non-Hanoi index-2
  subgroups, order 648, 17 classes.
* The third index-2 subgroup also has 17 classes but is not
  isomorphic to `auto_011953`.

The derived subgroup has order 324 and 13 classes, so it is
not the sibling. The sibling is a natural index-2 subgroup of
the full group, not an isolated unknown group.

## Higher-level q and gap

| name | level | q | gap | g | q <= g |
|---|---|---|---|---|---|
| auto_011953 | 2 | 0.427 | 0.1376 | 0.903 | yes |
| auto_011953 | 3 | 0.375 | 0.0256 | 1.112 | yes |
| auto_011953 | 4 | 0.350 | 0.0059 | 1.166 | yes |
| auto_025434 | 2 | 0.389 | 0.2168 | 0.696 | yes |
| auto_025434 | 3 | 0.352 | 0.0713 | 0.801 | yes |
| auto_025434 | 4 | 0.340 | 0.0146 | 0.961 | yes |
| auto_002498 | 2 | 0.386 | 0.2292 | 0.671 | yes |
| auto_002498 | 3 | 0.337 | 0.1359 | 0.606 | yes |
| auto_002498 | 4 | 0.306 | 0.0823 | 0.568 | yes |

The sibling has the smallest gap and the largest gap
exponent. At level 4 its gap is 0.0059 against 0.0146 for
Hanoi3 and 0.0823 for the full-tree dense subgroup. The
q <= g condition holds at every measured level.

The q-margin cannot be recomputed at levels 3 and 4 because
the class numbers are out of reach, so alpha is unknown. The
level-2 margin is the exact point.

## The level-2 branch check

| name | order | classes | transitive | rigid orders | product | index |
|---|---|---|---|---|---|---|
| auto_011953 | 648 | 17 | yes | 3,3,3 | 27 | 24 |
| auto_025434 | 648 | 14 | yes | 3,3,3 | 27 | 24 |
| auto_002498 | 1296 | 22 | yes | 6,6,6 | 216 | 6 |

All three groups are level-transitive. The rigid stabilizers
of the three level-1 vertices are nontrivial, transitive on
the subtree, and their product has finite index. This is the
level-2 branch condition. The sibling and Hanoi3 have the
same local branch data but different class numbers, so they
are different branch-like groups.

The level-3 rigid-stabilizer computation through the generic
GAP stabilizer timed out. The level-3 group has order
816,293,376 and degree 27. The section-group or wreath
recursion route is the next attempt.

## The two boundaries

* The level-3 class number is out of reach. This blocks the
  conjugacy-growth comparison at higher levels.
* The level-3 rigid stabilizer is out of reach through the
  generic stabilizer. This blocks the branch proof at level 3.

## Finite presentability and conjugacy growth

* Hanoi3 has an L-presentation, not a finite one.
* The 648 sibling is a finitely generated index-2 subgroup of
  the full ternary-tree group. Its finite presentability is
  open.
* The full ternary-tree group is not finitely generated. The
  1296-order dense subgroups are finitely generated, but their
  finite presentability is open.
* The conjugacy growth of all three is unknown.

## What this changes

The new candidate class is the maximal-channel ternary branch
regime. The positive q-margin at iota=1 is automatic and not
by itself evidence of a counterexample. The source-channel
bound is vacuous there.

The genuinely new object is the 648 sibling. It is a natural
index-2 subgroup of the full group, distinct from Hanoi3 by
its class number and by its faster gap decay. It is the best
concrete target for an L-presentation search and for a
level-3 class-number method.

## Next steps

* Compute the level-3 rigid stabilizer through the section
  group or the wreath recursion, not the generic stabilizer.
* Compute the level-3 class number by a scalable method or a
  wreath-product class formula.
* Search for an L-presentation of the 648 sibling.
* Compare the sibling with the other non-Hanoi index-2
  subgroup; they are non-isomorphic at level 2.

Tables: `channel_followup`, `channel_followup_levels` and
`channel_branch_checks`.
