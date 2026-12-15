# Regular-action towers: the first sieve-shaped candidate

## Design

A level is a simple group \(H\) acting on itself regularly.  The
local action has \(|H|\) points but only as many cycle types as \(H\)
has element orders, and the local class function is the conjugacy
class of the abstract element represented by the regular
permutation.  The tower is
\[
G_n=H_n\wr_{\mathrm{reg}}G_{n-1},
\]
with the compatible two-generator family (left multiplications by two
generators of \(H_n\), one section at the base prefix and one at
every prefix).  The local factors are \(A_5,A_6,\dots\), simple, with
degrees \(|H_n|\) unbounded.  This is the regular-action obstruction
built into a tower, so it is the natural sieve-passing design.

## Census

| tower | points | \(R\) | ball | invariants | types | max fiber |
|---|---|---|---|---|---|---|
| reg \(A_5\) | 60 | 6 | 60 | 5 | 4 | 20 |
| reg \(A_5\)-reg \(A_5\) | 3600 | 5 | 429 | 25 | 19 | 46 |
| reg \(A_5\)-reg \(A_5\) | 3600 | 6 | 1229 | 44 | 31 | 90 |
| reg \(A_5\)-reg \(A_5\)-reg \(A_5\) | 216000 | 5 | 431 | 26 | 21 | 46 |
| reg \(A_5\)-reg \(A_6\) | 21600 | 4 | 149 | 17 | 13 | 22 |

## Findings

1. The ball grows exponentially, by a factor approaching \(2.86\) per
   radius.  The class data grows much more slowly: at \(R=6\) the
   exact-class rate is \(0.63\) and the cycle-type rate \(0.57\),
   against \(0.87\) and \(0.76\) for the alternating tower.  This is
   the first tower whose rates are far below the alternating
   control.
2. The class data is nearly independent of the depth.  At \(R=5\)
   depth 2 gives \(25\) invariants and \(19\) types, depth 3 gives
   \(26\) and \(21\).  Changing the bottom factor from reg \(A_5\) to
   reg \(A_6\) changes nothing at \(R=4\) (\(17\) invariants, \(13\)
   against \(14\) types).  The ball is adding elements without
   producing new class data, which is exactly the sieve-shaped
   behaviour.
3. The caveat is decisive for the sieve: the rate is declining toward
   a positive plateau near \(0.6\), not to zero.  At \(R=5\) and \(6\)
   the exact-class rates are \(0.644\) and \(0.631\), a drop of only
   \(0.013\).  So the computed radii do not establish subexponential
   growth.  The regular tower is a serious counterexample candidate,
   the first with the right shape, but it has not yet passed the
   sieve.
4. The design lever is local class coarseness.  Regular actions of
   simple groups with few element orders (regular \(PSL_2(q)\) with
   growing \(q\)) are the next test.  The extreme regular action, a
   group of exponent \(p\) with two cycle types, is not simple, and
   that is the quantitative form of the S\(^\prime\) wall.

## The paper's obstructions

The growing regular tower is a growing wreath tower in the paper's
sense, and the obstructions split cleanly.

1. **Class-poverty theorem: applies.**  The local class exponent
   \(\alpha(H_n)\to0\) for the simple factors, and
   \(\log|G_{n-1}|/(D_{n-1}\log|H_n|)\to0\) because
   \(D_{n-1}=|H_1|\cdots|H_{n-1}|\) grows superexponentially in
   \(|H_{n-1}|\).  So the level quotients are class-poor, which is the
   sieve-friendly side.
2. **Direct limit: obstructed.**  A local generator of the new
   regular factor at the first block lies in \(G_{n+1}\) but not in
   \(G_n\), so the chain is strict and the direct limit is not
   finitely generated.
3. **Inverse limit: the hypothesis fails.**  Vannacci's theorem
   requires non-regular actions, that distinct points have distinct
   stabilizers.  The regular action has every stabilizer trivial, the
   extreme violation.  So the paper's construction of a finitely
   generated dense subgroup does not apply, and the Schur multiplier
   obstruction has no subgroup to act on.

This is the structural tension.  The mechanism that coarsens the
class data (regularity) is exactly the hypothesis that the finitely
generated completion needs (non-regularity).  The growing tower is
class-poor but cannot be completed to a finitely generated group by
the paper's route, and the fixed version \(V_{60}(A_5,\mathrm{reg})\)
is finitely presented by R\over--Nekrashevych but has bounded local
degree \(60\), outside the conjecture's hypothesis.  A viable
counterexample would need a non-regular action that is still
regular-like enough to keep the class data subexponential.

Data: `regular_tower_census.py`.
