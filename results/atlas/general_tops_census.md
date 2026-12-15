# Generalized tops: shifted alternating and fixed local groups

The alternating tower has profile \([5,6,\dots,D+4]\), with \(A_5\)
as the top factor.  This note tests the same wreath recursion and the
same exact invariant on other degree profiles, depth 4 and radius 6.

A profile is a list \(\mathrm{dims}=[m_1,\dots,m_D]\), and
\[
G_d=A_{m_d}\wr_{\Omega_{d-1}}G_{d-1},\qquad
G_1=A_{m_1},
\]
acting on \(\Omega_d=X_1\times\cdots\times X_d\) with
\(|X_i|=m_i\).  The compatible two-generator family and the exact
invariant are as in the alternating tower, with the general split
classes of every \(A_m\) resolved (distinct odd parts).

## Results at \(R=6\)

| profile | points | ball | invariants | rate | max fiber | median fiber |
|---|---|---|---|---|---|---|
| \([5,6,7,8]\) | 1680 | 1457 | 187 | 0.872 | 44 | 6 |
| \([6,7,8,9]\) | 3024 | 1457 | 201 | 0.884 | 44 | 6 |
| \([7,8,9,10]\) | 5040 | 1457 | 178 | 0.864 | 44 | 6 |
| \([5,5,5,5]\) | 625 | 1241 | 68 | 0.703 | 72 | 12 |
| \([7,7,7,7]\) | 2401 | 1403 | 116 | 0.792 | 69 | 6 |
| \([9,9,9,9]\) | 6561 | 1445 | 84 | 0.738 | 94 | 12 |

## Findings

1. The three shifted alternating profiles have identical ball sizes
   at every radius, \(5,17,53,161,485,1457\), and identical
   max-fiber and median-fiber sequences, \(2,4,8,14,28,44\) and
   \(1,2,3,4,5,6\).  The top degree changes only the number of
   distinct invariants (\(187,201,178\)): the class partition of the
   same ball.
2. The fixed towers \(V_d(A_d)\) have slightly smaller balls, lower
   invariant rates (\(0.70\)--\(0.79\) against \(0.86\)--\(0.88\)),
   and faster-growing fibers (max \(72\)--\(94\) against \(44\),
   median \(12\) against \(6\) at \(R=6\)).
3. So the short ball geometry and the fiber law are universal across
   the growing alternating profiles, while the class richness tracks
   the local class numbers.  Fixing the local group makes the tower
   less class-rich and more fiber-heavy, which is the quantitative
   form of the need for unbounded local degrees.

## Local-group engine: symmetric and mixed factors

The engine `general_tower_engine.py` removes the alternating
assumption: a level is any local group with a generating list, a
section pattern (`base` or `all`) for each generator, and a conjugacy
class function.  The recursive cycle-product datum is a conjugacy
invariant for arbitrary local class functions, so distinct values
lower-bound the classes met by the ball.  The alternating control is
reproduced exactly.

Results at \(R=6\):

| tower | points | ball | invariants | rate | max fiber | median |
|---|---|---|---|---|---|---|
| \(A_5\)-\(A_6\)-\(A_7\)-\(A_8\) | 1680 | 1457 | 187 | 0.872 | 44 | 6 |
| \(S_5\)-\(S_6\)-\(S_7\)-\(S_8\) | 1680 | 1445 | 87 | 0.744 | 96 | 12 |
| \(S_5\)-\(A_6\)-\(A_7\)-\(A_8\) | 1680 | 1445 | 150 | 0.835 | 28 | 6 |
| \(A_5\)-\(S_6\)-\(S_7\)-\(S_8\) | 1680 | 1457 | 107 | 0.779 | 60 | 12 |
| \(A_5\)-\(A_5\)-\(A_5\)-\(A_5\) | 625 | 1241 | 68 | 0.703 | 72 | 12 |
| \(S_5\)-\(S_5\)-\(S_5\)-\(S_5\) | 625 | 1229 | 48 | 0.645 | 128 | 20 |

Findings:

1. Symmetric local factors are less class-rich: the fully symmetric
   tower has less than half the invariants and twice the maximal
   fiber of the alternating tower.  Part of the gap is the class
   function itself, since the symmetric class is the cycle type while
   the alternating class resolves the splits.
2. A symmetric top with alternating lower factors keeps most of the
   class richness (\(150\) against \(187\), max fiber \(28\)), so the
   lower alternating factors carry the class structure.
3. Fixed symmetric local groups are the weakest case (\(48\), max
   fiber \(128\)).
4. The engine is now general over local groups, profiles and numbers
   of local generators.  The remaining input for a non-alternating
   simple local group such as \(PSL_2(q)\) is a conjugacy-class table
   for the local action, which plugs into `class_fn`.

## PSL2(q) local factors

`psl_tower_census.py` plugs PSL2(q) into the engine, in its
projective-line action of degree \(q+1\), with the generators from
`psl_action_export.py` and local conjugacy classes computed inside
the generated group by BFS on conjugation orbits.  The generated
orders are verified: \(60,168,660,1092\) for \(q=5,7,11,13\), with
\(5,6,8,9\) classes.

| tower | points | \(R\) | ball | invariants | rate | max fiber | median |
|---|---|---|---|---|---|---|---|
| PSL(5)-PSL(7)-PSL(11)-PSL(13) | 8064 | 5 | 94 | 23 | 0.627 | 8 | 5 |
| PSL(7) fixed | 4096 | 6 | 166 | 19 | 0.491 | 18 | 8 |
| PSL(5) fixed | 1296 | 6 | 126 | 13 | 0.427 | 16 | 8 |
| A5-PSL(7)-PSL(11) | 480 | 6 | 1450 | 123 | 0.802 | 72 | 6 |
| A5-A6-A7-A8 control | 1680 | 6 | 1457 | 187 | 0.872 | 44 | 6 |

Findings:

1. The engine runs PSL local factors with computed class tables and
   verified local orders, so the tool is no longer alternating-bound.
2. The standard PSL generating pair gives a much smaller ball
   (\(94\) at \(R=5\) against \(485\) for the alternating tower)
   because the generators have small orders (the unipotent has order
   \(q\), the Weyl element is an involution).  The class rate is
   correspondingly lower.
3. Fixed PSL towers have declining rates (\(0.43\)--\(0.49\) at
   \(R=6\)), the same saturation as the fixed alternating tower.
4. The mixed tower with an alternating top keeps the alternating ball
   and a rate \(0.80\), close to the control \(0.87\).  The top
   generators dominate the short ball geometry.

The comparison across local groups is confounded by the generating
set.  For a fair comparison the compatible generators should be
matched in structure, for instance by using a long-cycle local
generator in every level.  The engine accepts arbitrary local
generators and section patterns, so this is a specification choice,
not a limitation of the tool.

## Split correction

The old invariant code resolved the split classes of \(A_5,\dots,A_9\)
through a hard-coded table whose \(A_9\) entry was stored as
\((5,3,1)\) while the cycle type is sorted as \((1,3,5)\), so the
\(A_9\) split class was never resolved.  The code now uses the
general criterion (cycle type of distinct odd parts) and a general
conjugator parity.  The corrected depth-5 census is unchanged at
\(203,477,1171\) for \(R=6,7,8\), so the split does not occur at
these radii.  The corrected depth-6 run reproduces
\(4,10,19,39,85,203\) at \(R=0,\dots,6\), so the \(A_{10}\) splits do
not occur there either, and the depth-5/depth-6 stabilization at
\(R\le6\) is confirmed with the general split resolution.

Data: `general_tower_census.py`.
