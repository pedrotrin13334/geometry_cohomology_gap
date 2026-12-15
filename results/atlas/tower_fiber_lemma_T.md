# The tower fiber lemma T: committed plan

## Statement

Let \(G\) be the dense subgroup of the alternating tower, \(B(R)\) the
radius-\(R\) ball in the two self-similar generators, and
\(\mathrm{Inv}\) the exact recursive class invariant.  There are
\(\delta<\beta\) and \(R_0\) such that for all \(R\ge R_0\),
\[
\#\{g\in B(R): |\mathrm{Inv}^{-1}(\mathrm{Inv}(g))\cap B(R)|
\le \mathrm{poly}(R)\}\ \ge\ e^{-\delta R}\,|B(R)|,
\]
where \(e^{\beta R}\) is the ball growth.  Then the transfer principle
gives
\[
\#\{\text{classes met by }B(R)\}\ \ge\ e^{-\delta R}e^{\beta R}/
\mathrm{poly}(R)\ =\ e^{(\beta-\delta-o(1))R}.
\]

## The fiber identity

The exact invariant is a complete conjugacy invariant of the tower
(the recursive wreath class datum with the split classes resolved).
Hence the fiber over \(\mathrm{Inv}(g)\) is the conjugacy class
\([g]\), and the ball fiber is \([g]\cap B(R)\).  The full class has
size \(N/|C(g)|\) (the cloud centralizer kernel), and the ball fiber
is the set of short conjugates.

The residual-loss theorem gives the exact level recursion of these
fibers, and the cloud paper supplies the centralizer kernel.  The
word-length restriction is the part the cloud does not see.

## The centralizer mechanism

An element of the tower has a wreath decomposition
\(g=(\sigma;(s_v))\).  Its centralizer is the wreath centralizer of
the recursive data: the top centralizer of \(\sigma\) together with
the twisted section centralizers.  Generic data has a product of
small local centralizers, one for each cycle of \(\sigma\), with no
repetition to multiply them.  The ball fiber is bounded by the
short-conjugate count, and for generic data the short-conjugate count
is the ball intersection of that small centralizer.

The measured law is exactly this: the median exact-invariant fiber is
\(R\) for \(R=1,\dots,8\) at depth 4, while the mean fiber grows at
rate \(0.22\) and the maximum at \(0.63\).  At \(R=8\), 93 percent of
the ball lies in fibers of size at most \(8R\).

## The first lemma to prove

> **Generic centralizer bound.**  For a set of ball elements of
> density at least \(e^{-\delta R}\) with \(\delta<\beta\), the number
> of short conjugates \(xgx^{-1}\in B(R)\) is at most
> \(\mathrm{poly}(R)\).

Equivalently, for those \(g\), the centralizer \(C(g)\) intersected
with the ball of the conjugating parameters has size
\(\mathrm{poly}(R)\).

## The proof strategy

1. **Recursion on the depth.**  Decompose \(g\) at the top level.
   The top centralizer and the section centralizers are the local
   factors; the generic case has small factors.
2. **Density of generic data.**  At each level the composed section
   is generic (no repetition, small centralizer) with failure
   probability controlled by the factor degrees.  The product over
   the \(R\) levels gives the density \(e^{-\delta R}\).
3. **Length control.**  The short conjugates are the conjugates by
   \(x\in B(2R)\) with the length of \(xgx^{-1}\) at most \(R\).  The
   addressing-cost obstruction is what makes a conjugate long; the
   generic data has no addressing structure to exploit.
4. **The typical-fiber bound.**  Combining, the density-\(e^{-\delta
   R}\) set has fibers \(\mathrm{poly}(R)\), which is T.

## The first test: the centralizer correlation (negative result)

The exact centralizer of a wreath element is the product of the local
centralizers along the recursive data, with the section factors and
the outer-automorphism twists.  A direct GAP computation at \(W_2\)
timed out, but the local centralizer proxy read off the exact
invariant is computable and matched GAP exactly on a tested element
(proxy \(3\,499\,200\), GAP \(3\,499\,200\)).

The correlation between the log fiber size and the log centralizer
proxy:

- depth 2, \(R=5\): correlation \(-0.62\),
- depth 4, \(R=8\): correlation \(+0.25\).

At depth 2 the largest fiber, 82, sits on a proxy of 45, one of the
smallest in the list, while a fiber of 26 sits on the proxy
\(3\,499\,200\).  The large fibers occur on the *small*-centralizer
elements.

The reason is the class size.  A small centralizer means a huge
class; the class contains many short elements; the fiber is the
ball's slice of that huge class.  The centralizer size caps the fiber
only through the class size, and the cap is not binding.  The fiber
is the short-conjugate count, not a centralizer measure.

So the simple mechanism, generic small centralizer implies small
fiber, is false.  The typical-fiber lemma T cannot be proved through
the centralizer size.  Its proof must control the short-conjugate
count directly: the number of \(x\in B(2R)\) with
\(xgx^{-1}\in B(R)\), which is the word-metric contraction under
conjugation.  The measured law, median fiber \(R\), is a statement
about that contraction, not about the centralizers.

## The length formula and the local counts

Three candidate recursive length formulas were tested on the
depth-two ball to radius eight.

- The sum of the top length and the section lengths correlates with
  the actual length at \(0.285\), and the residual is negative with
  mean \(-8.32\).
- Quotienting the diagonal \(\langle b\rangle\) raises the
  correlation to \(0.348\) and the mean residual to \(-3.86\).
- The cycle products along the top cycles correlate at \(0.196\).

The tower length is not a simple function of the local data.  The
full formula is more intricate than the wreath decomposition
suggests.

The contraction proof does not need the full formula.  The
projections to the local factors are 1-Lipschitz: the section of a
word of length \(R\) at a vertex has local length at most \(R\).
Hence a short conjugate \(xgx^{-1}\) has a short local conjugate
\(\pi_v(x)s_v\pi_v(x)^{-1}\) at every vertex, and the section-wise
recursion follows without the exact length formula.

The local counts were computed exactly.  For \(A_6\), order 360, the
median number of \(h\) with \(\ell(hsh^{-1})\le r\) is
\[
0,\ 0,\ 16,\ 40,\ 80,\ 140
\]
at \(r=0,\dots,5\), while the identity has all 360 elements at every
\(r\).  For \(A_5\), order 60, the medians are \(0,6,18,36,60\) at
\(r=0,\dots,4\).

So the local contraction is polynomial for the generic element and
maximal for the identity.  This is the local form of the fiber law.
The exceptional identity-like sections carry the whole local group,
and their density in the ball is the tail that the recursion must
control.

## The identity-section census

At depth four, radius eight, each ball element has 210 sections in
\(A_8\).  Counting the identity sections and grouping the fibers:

| identity sections | fraction | mean fiber | max fiber |
|---|---|---|---|
| 0 | 85.6\% | 18.0 | 99 |
| 204 | 1.4\% | 30.5 | 152 |
| 205 | 1.2\% | 37.9 | 152 |
| 206 | 7.3\% | 47.5 | 152 |
| 207 | 2.4\% | 60.5 | 152 |
| 208 | 1.6\% | 83.4 | 152 |

The maximal fiber, 152, is attained by the element with 209 identity
sections out of 210, whose only nontrivial section has length 7.
The correlation between fiber size and identity-section count is
\(0.459\) at depth four and \(0.029\) at depth two.

The large fibers are carried by the identity-rich repetitive
elements.  The generic identity-free ball, 85.6 percent of the
elements, has mean fiber 18 and maximum 99.  The contraction's
density set can therefore be the generic ball, and the repetitive
tail is the exceptional set whose density controls \(\delta\).

At depth two the correlation is weak and all fibers are large.  That
is the shallow regime, where the local factor \(A_6\) has only 360
elements and the class structure is too coarse to separate the
fiber sizes.

## Bounded versus growing degree: where the length theory lives

A self-similar group on the \(d\)-ary tree, with \(d\) fixed, has level
groups inside the \(n\)-fold wreath product of \(S_d\).  The
composition factors of that wreath product are the composition
factors of \(S_d\), so every non-abelian simple section has degree at
most \(d\).  Hence a non-abelian finite simple local factor of
unbounded degree cannot occur on a tree with a fixed alphabet.

The finite-state length theory, with a finite nucleus carrying the
length recursion, lives in the bounded-degree world.  The conjecture's
hypothesis forces a spherically homogeneous tree with growing degrees,
the alternating tower being the model.  There the alphabet grows, the
state set grows, the nucleus does not exist, and the length theory is
new.

The contraction problem in the conjecture's setting is therefore a
growing-degree length problem by necessity, not by a failure of
technique.  Two modifications clarify the boundary:

1. **Fix the local group.**  The tower becomes bounded-degree and
   finite-state.  The nucleus length theory applies, the contraction
   is provable, and the class-richness follows.  The fixed towers,
   measured at class rates \(0.63\) to \(0.70\), are the theorem
   target.  This is a positive theorem for the bounded-degree family,
   outside the conjecture's unbounded-degree hypothesis.
2. **Keep the growing degrees and design the addressing.**  A
   compatible family whose addressing costs are regular, for instance
   a cyclic addressing at each level, could make the length formula
   tractable while keeping the growing simple factors.  This is the
   only route to the contraction inside the conjecture's hypothesis.

A counterexample to the conjecture needs the opposite of the
contraction, namely large fibers and few classes.  The known
class-poor mechanisms are the solvable and virtually free towers,
which are class-rich, and the bounded-exponent Burnside level
actions, which the unbounded-exponent theorem removes.  The
unbounded-exponent \(p\)-groups are type-rich in every computed case.
No candidate for the anti-contraction currently exists.

## The convolution test

The maximal fiber at depth two and radius five is carried by an
element whose five sections are four copies of one 5-cycle and one
shifted 5-cycle.  Each local centralizer in \(A_6\) has size 5.  The
number of centralizer tuples with total local length at most ten is

\[
2965.
\]

The scan's coset size is 9 to 11.  The independent section-wise
product overcounts by a factor of about 300.

The reason is the diagonal redundancy.  Adding the same centralizer
element at every vertex moves the conjugator by a diagonal element,
and the assembled word's length is not the sum of the local lengths.
The local data does not determine the conjugator up to a bounded
factor.

Three tests now fail for the same reason.  The recursive length
formula does not predict the tower length.  The centralizer size does
not predict the fiber.  The independent section convolution
overcounts.  The tower's length is a single-word self-similar
quantity, and the contraction must be proved at the level of the
self-similar length structure, not as a sum of independent local
data.

A fifth formula was tested, the lift-deviation form.  The shortest
word for the top part is lifted to the tower, the deviation of the
element from the lift is computed in the base group, and the
deviation is costed with the diagonal quotient and the addressing.
The correlation with the actual length is \(0.282\) and the mean
residual is \(-18.82\).  The actual lengths are far below the
deviation cost as well.

Five local formulas now fail, and all in the same direction.  Every
decomposition overestimates the length, and none orders the elements
correctly.  The tower length is a minimum over the recursive
decompositions, not a function of any single decomposition.  The
required theory is the self-similar length theory of the tower, with
the recursive minimum as its object.

For a finite-state self-similar group this is the nucleus theory,
where a finite set of states carries the length recursion.  The
alternating tower is not finite-state: the local degrees grow with
the level, so the state set grows and the nucleus does not exist.
The length theory for this tower family is therefore a genuinely new
research problem, and it is the core that the contraction needs.

The positive results stand.  The local contraction counts are
polynomial for generic sections.  The identity-section census
separates the generic ball, 85.6 percent with mean fiber 18, from the
repetitive tail that carries the maximal fibers.  The short
conjugators form centralizer cosets of small ball size.  The missing
input is the correlation of the sections within one word, and that is
the self-similar length theory for the tower.

## The short-conjugate scan

The scan at depth two takes fiber representatives at radius five and
conjugators in the radius-ten ball, counting the conjugates that land
in the radius-five ball.

| element | fiber | reachable conjugates | conjugators | coset sizes | lengths |
|---|---|---|---|---|---|
| max 82 | 82 | 7 | 68 | 9, 10, 11 | 0:1, 1:4, 2--10: 7 each |
| median 10 | 10 | 5 | 21 | 4, 5 | 0:1, 1:2, 2--10: 2 each |
| small 4 | 4 | 2 | 21 | 10, 11 | 0:1, 1:2, 2--10: 2 each |

The short conjugators form cosets of the centralizer.  The coset
intersections with the radius-ten ball have size 4 to 11, so the
centralizer's ball intersection is small even for the maximal fiber.
The scan reaches only 2 to 7 of the fiber's conjugates at the radius
ten budget, so most of the fiber requires longer conjugators.

This is the contraction picture in data.  The fiber is a graph of
centralizer cosets, the coset ball sizes are small, and the open
problem is the count of cosets reachable within the length budget.
The short-conjugate structure is the right object, and it is
measurable.

## How to solve the contraction problem

The contraction count is
\[
C(g,R)=\#\{x\in B(2R):xgx^{-1}\in B(R)\}.
\]
The problem asks for \(C(g,R)\le\Poly(R)|\Cent_G(g)|\) on a set of
density \(e^{-\delta R}\) with \(\delta<\beta\).

Three ingredients are needed.

1. **The recursive length formula.**  The self-similar length of
   \(g=(\sigma;(s_v))\) must be comparable to the length of the top
   part plus the sum of the section lengths plus the transport costs,
   \[
   \ell(g)\ \asymp\ \ell(\sigma)+\sum_v\ell(s_v)+\text{addressing}.
   \]
   This is the missing metric tool.  It turns the inequality
   \(\ell(xgx^{-1})\le R\) into a constraint on the sections of \(x\).
   The session's earlier addressing-cost analysis is the starting
   point.

2. **The section-wise conjugation recursion.**  A conjugate
   \(xgx^{-1}\) is in the ball only if its top part is short and each
   conjugated section is short.  The conjugators therefore decompose
   into tuples of sections \(x_v\) that conjugate \(s_v\) into a short
   ball of the subtree, with the section lengths summing to the
   budget.  This gives a self-similar recursion
   \[
   C(g,R)\ \le\ \sum_{\text{top structures}}
   \prod_v C_{s_v}(R_v),\qquad \sum_v R_v\le 2R,
   \]
   with the local factors \(C_{s_v}\) the same problem at the next
   level.  The base of the recursion is the local simple group.

3. **The local bound and the density.**  For a generic element \(s\)
   of a simple factor, the number of local conjugators into a short
   ball is polynomial, controlled by the class and centralizer
   structure of the finite simple group.  The sections of a random
   ball element are generic at each level, with failure probabilities
   whose sum is \(\delta<\beta\).  The measured coset sizes, 4 to 11
   at radius 10, are the local counts in action.

The expected solution is a fixed point of the recursion.  The
observed median fiber exactly \(R\) suggests the recursion's typical
solution is linear, and the exceptional repetitive data is the tail
whose density is the \(e^{-\delta R}\) factor.

The obstruction is the transport cost in ingredient 1.  If the
addressing term dominates the section sum, the lower bound on the
length is too weak and the recursion does not close.  The measured
data put the coset sizes at 4 to 11, which is small enough for the
recursion to have a chance.

## The first concrete test

Compute the centralizer sizes of the ball elements in the depth-4
tower and correlate them with the measured fiber sizes.  The
mechanism predicts that large fibers come with centralizers whose
ball intersection is large, and that the generic elements have a
bounded centralizer.  A sample of the depth-4 ball, with the wreath
centralizer sizes computed recursively, will confirm or refute the
mechanism before the analytic work begins.

## Data

`alt_D4_fiber_histogram.json` (the fiber law), the C core
`tower_core.c` (the exact fibers to \(R=12\) on the Sz tower),
`cloud_residual_loss_bridge.md` (the centralizer calculus), and the
tower census files.
