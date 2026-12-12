# The channel-saturated candidate class

The q pass found a positive-margin class: ternary level-2
automata with iota near 1, alpha near 0.43 and q near 0.3.
Level-2 GAP isomorphisms identify the class.

## Identifications

* `auto_025434` is the Hanoi towers group H_3 at level 2.
* `auto_002498` is S_3 wr S_3 at level 2 and the full
  Aut(T_3) at level 3.
* `auto_011953` has the same level-order tower as H_3 but 17
  classes against 14, so it is not H_3.

The level-order towers are super-exponential.

| name | level 2 | level 3 | level 4 | identification |
|---|---|---|---|---|
| auto_025434 | 6.480e+02 | 8.163e+08 | 1.632e+27 | Hanoi3 |
| auto_011953 | 6.480e+02 | 8.163e+08 | 1.632e+27 | 648 sibling |
| auto_015357 | 1.296e+03 | 1.633e+09 | 3.264e+27 | full-tree dense, level-3 index 8 |
| auto_002498 | 1.296e+03 | 1.306e+10 | 6.684e+30 | full-tree dense, level-3 full |
| auto_039152 | 1.296e+03 | 1.633e+09 | 3.264e+27 | full-tree dense |
| auto_022118 | 1.296e+03 | 1.633e+09 | 3.264e+27 | full-tree dense |
| auto_001223 | 1.296e+03 | 1.633e+09 | 3.264e+27 | full-tree dense |
| auto_047678 | 1.296e+03 | 1.633e+09 | 3.264e+27 | full-tree dense |

The full ternary-tree orders are 6, 1296, 1.3060694e10 and
1.337e31. `auto_002498` matches the full group at level 3 and
has index 2 at level 4. `auto_015357` is index 8 at level 3.

## The level-2 points

| name | order | classes | alpha | iota | q | gap | g | delta |
|---|---|---|---|---|---|---|---|---|
| auto_025434 | 648 | 14 | 0.408 | 1.000 | 0.389 | 0.217 | 0.696 | 0.981 |
| auto_011953 | 648 | 17 | 0.438 | 1.000 | 0.427 | 0.138 | 0.903 | 0.990 |
| auto_015357 | 1296 | 22 | 0.431 | 0.903 | 0.389 | 0.232 | 0.664 | 0.861 |
| auto_002498 | 1296 | 22 | 0.431 | 0.903 | 0.386 | 0.229 | 0.671 | 0.858 |
| auto_039152 | 1296 | 22 | 0.431 | 0.903 | 0.342 | 0.170 | 0.806 | 0.814 |
| auto_022118 | 1296 | 22 | 0.431 | 0.903 | 0.280 | 0.211 | 0.708 | 0.752 |
| auto_001223 | 1296 | 22 | 0.431 | 0.903 | 0.270 | 0.342 | 0.488 | 0.742 |
| auto_047678 | 1296 | 22 | 0.431 | 0.903 | 0.243 | 0.123 | 0.953 | 0.715 |

## What the class is

* It is the maximal-channel ternary branch regime, not an
  unknown family. It contains Hanoi3 and dense finitely
  generated subgroups of the full ternary-tree group.
* The positive q-margin is automatic at iota=1. Since
  alpha-iota<0, any q>0 gives delta>0. The source-channel
  bound is vacuous.
* The gap-margin is positive as well, but the gap-margin is
  conservative and the mixing-time hypothesis is the real
  issue.
* The word growth is exponential from the large level action.
  The conjugacy growth is unknown.
* The finite-presentation status is open. Hanoi3 has an
  L-presentation, not a finite one. The dense subgroups of
  the full ternary-tree group are not known to be finitely
  presented.

## The genuinely new object

`auto_011953` is the one candidate not identified with a known
named group. It has the same order tower as Hanoi3 but a
different class number at level 2, 17 against 14. It is a
648-order sibling of Hanoi3. Its conjugacy growth, finite
presentability and branch status are open.

## Next steps

* Compute the conjugacy growth of auto_011953 at higher
  levels and compare with Hanoi3.
* Search for an L-presentation or a finite presentation of
  the 648 sibling.
* Compute q and the gap at level 3 from the 27-point action.
  The level-3 class number is out of reach, so alpha is an
  estimate.
* Test whether the 1296-order dense subgroups are branch
  groups and whether they are finitely presented.

## Caveats

* The level-2 identification is exact. The higher-level
  identification is by order tower, not by an explicit
  isomorphism.
* The q and gap values are the level-2 generating-set values.
* The conjugacy growth and finite presentability are open.

Tables: `channel_candidates`, `channel_candidate_levels`.
Campaign tier 16 holds the level-2 points.
