# The G=1 Bishop-Schesler case

This note records the first computation for the finite-base case of the
Bishop-Schesler construction.

## Why this case

Take `G = 1`, so `H = A = Alt(6)` and `B_l = Alt(6)` for every level.
The group is a fixed-alphabet self-similar branch group on the six
letters `{o,x,y,z,p,q}`.  Its level groups are the iterated wreath
products of `Alt(6)`.

Two properties are known:

- the word growth is exponential, by the Neumann-Segal theorem for
  bounded degrees at least 5,
- the level groups are class-bad, so this case does not satisfy the
  level class-poor criterion.

The H-norm base case is finite here, because `H = Alt(6)`.  The
remaining issue is the number of active vertices at each level.  This
case is the cleanest test of whether an alternating-level branch group
can have subexponential conjugacy growth.

## The level-2 ball census

The level-2 tree has 36 points.  The generating set is two even
permutations generating the rooted `Alt(6)` and two generating the
lifted `Alt(6)`.  The BFS uses the inverses too.  The ball grows
exponentially.  The number of distinct cycle types on the 36 points is
a lower bound for the number of conjugacy classes in the ball.

| R | ball | cycle types |
|---|---|---|
| 1 | 9 | 5 |
| 2 | 53 | 11 |
| 3 | 289 | 17 |
| 4 | 1,477 | 28 |
| 5 | 7,087 | 48 |
| 6 | 32,555 | 73 |
| 7 | 144,637 | 105 |
| 8 | 300,000 (cap) | 151 |

The ball ratios are about 5.9, 5.5, 5.1, 4.8, 4.6 and 4.4.  The type
count grows much more slowly.  This is consistent with subexponential
conjugacy growth, but it is a diagnostic, not a proof.  The R=8 row is
capped, so the type count at R=8 is a lower bound.

The cycle type on 36 points is a coarse invariant.  The number of
possible cycle types is the number of partitions of 36, which is
17,977, so the type count can saturate while the class count continues
to grow.  The data do not settle the growth.

## Status

The G=1 group is a candidate for the residually finite branch form of
Guba-Sapir.  It has exponential word growth and a slowly growing
cycle-type count in the ball.  What is missing is an upper bound on the
number of conjugacy classes, not just on the number of cycle types.

The next test is to count the active-vertex configurations at each
level, or to compute the level-3 ball and see whether the type count
continues to grow slowly.  The scripts are
`bishop_g1_ball_classes.py` and its JSON and TSV.
