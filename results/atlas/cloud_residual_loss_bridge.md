# The cloud construction as fiber calculus: bridge and its length gap

The geometric-information cloud construction (conjugation clouds,
centralizer kernel, residual loss) is the exact fiber calculus for the
exact-invariant census.  This note records the dictionary, the
verification in the smallest nontrivial tower, and the precise place
where the word metric enters and the cloud alone cannot reach.

## Dictionary

For a finite group \(G\) of order \(N\), the conjugation cloud is
\[
\kappa_g=\frac1N\sum_{h\in G}\delta_{(h,\,ghg^{-1})}.
\]
The centralizer kernel (Theorem 5.1 of the cloud paper, ``centralizer
kernel'') gives
\[
d_H(\kappa_{g_1},\kappa_{g_2})^2
=2-2\frac{\lvert C_G(g_2^{-1}g_1)\rvert}{N},
\qquad
\mathrm{BC}(\kappa_e,\kappa_g)=\frac{\lvert C_G(g)\rvert}{N}.
\]
Hence the conjugacy class size is
\[
\lvert[g]\rvert=\frac{N}{\lvert C_G(g)\rvert},
\]
an exact integer computable from the cloud overlap with the identity.

The exact invariant of `alt_growing_exact_classes_d.py` is the
standard wreath-product conjugacy classification (cycle type of the
block permutation and the split classes of the composed sections,
recursively, with the alternating splits resolved by the parity of a
conjugator).  Distinct values give distinct \(W_D\)-classes by
construction, and the invariant is complete: two elements of \(W_D\)
have the same value exactly when they are conjugate.  Therefore

> the fiber of the invariant over \(\mathrm{Inv}(g)\) inside \(W_D\)
> is the conjugacy class \([g]_{W_D}\), and the ball fiber is the
> short-conjugate set \([g]_{W_D}\cap B(R)\).

The residual-loss theorem of the self-similar information paper gives
the exact level recursion of these fibers.  For a surjection
\(\pi=\pi_{m,n}:G_m\to G_n\) with kernel \(K=K_{m,n}\), the fibre of
the class over the projected class has
\[
r_{m,n}(g)=\bigl\lvert[g]_{G_m}\cap gK\bigr\rvert
=\bigl[S_{m,n}(g):C_{G_m}(g)\bigr]
\]
elements, where \(S_{m,n}(g)=\{x\in G_m:x(gK)x^{-1}=gK\}\), and
\[
\lvert[g]_{G_m}\rvert=r_{m,n}(g)\,\lvert[\pi(g)]_{G_n}\rvert,
\qquad 1\le r_{m,n}(g)\le\lvert K\rvert.
\]

## Verification in \(W_2=A_6\wr A_5\)

\(W_2\) has degree \(30\) and order \(362\,797\,056\,000\,000\)
(\(360^5\cdot 60\)), computed in GAP from the two self-similar
generators.  A ball element \(p\) in a same-invariant pair (exact
invariant computed at depth 2, radius 5) gives, in GAP:

| quantity | value |
|---|---|
| same-invariant pair conjugate | true |
| `Size(ConjugacyClass(G,p))` | \(103\,680\,000\) |
| `Size(Centralizer(G,p))` | \(3\,499\,200\) |
| \(\lvert G\rvert/\lvert C_G(p)\rvert\) | \(103\,680\,000\) (cloud identity) |
| projection \(\bar p\in A_5\) | class size \(20\) |
| residual index \(r\) | \(5\,184\,000=103\,680\,000/20\) |

So the cloud identity and the residual-loss recursion both hold
exactly in the tower.  The same-invariant pair is conjugate, which
confirms the fiber-meets-class dictionary on a nontrivial instance.

## The length gap

The cloud calculus is generating-set blind: it is a class function,
unchanged under automorphisms and tied to no word metric.  The fiber
lemma T is a word-metric statement, the number of short elements of
each class.  The verification shows the mismatch sharply: the class
of a short ball element has \(1.04\times10^{8}\) elements in \(W_2\),
while its intersection with the radius-5 ball is a handful.  The
residual-loss recursion counts all class elements, not the
length-\(\le R\) slice, so it bounds the full class but not the ball
fiber.

## The hybrid lemma: length-graded residual loss

What the tower needs is the length-refined version of the level
recursion.  For \(y\in[g]_{G_n}\) of word length \(\ell(y)\), the
class fiber over \(y\) has \(r_{m,n}(g)\) lifts in \(W_m\), but only
those whose local correction has length \(\le R-\ell(y)\) lie in the
radius-\(R\) ball.  Writing \(f_{m,n}(y,R)\) for that short-lift
count, the ball fiber obeys
\[
F_m(R)\ \le\ \sum_{y\in[\pi(g)]\cap B(R)}
f_{m,n}(y,R)\ \le\ r_{m,n}(g)\,F_n(R),
\]
and T asks that this product of short-lift counts be
\(\le\mathrm{poly}(R)\) on a set of ball elements of density at least
\(e^{-\delta R}\), \(\delta<\beta\).

The cloud construction supplies the exact index \(r_{m,n}(g)\), the
centralizer kernel and the residual-loss factorization.  The
self-similar addressing structure of the tower supplies the
short-lift counts \(f\).  The census is the measurement of \(f\): at
\(R=8\) the median ball fiber is \(R\), the max is \(152\), and
fibers of size \(\le8R\) hold \(93\%\) of the ball.

So the cloud construction does not close the gap by itself, because
it is blind to length, but it supplies the exact denominator and the
per-level factorization.  The remaining lemma is the length-graded
residual loss above, and it is the precise meeting point of the two
projects.

## First measurement of the short-lift profile

The hybrid was tested in the radius-6 ball of \(W_2\) (\(1229\)
elements).  Grouping ball elements by (projection to \(A_5\), exact
invariant) gives the intersections of the residual fibers with the
ball.  There are \(542\) groups: \(237\) singletons and \(305\) of
size at least two, with histogram

| fiber size | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 11 | 12 | 13 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| groups | 237 | 192 | 26 | 34 | 16 | 15 | 4 | 4 | 6 | 2 | 2 | 2 | 2 |

The block support of the kernel corrections \(h g^{-1}\) is almost
always full (histogram \(\{2{:}\,37,\ 3{:}\,78,\ 4{:}\,164,\
5{:}\,408\}\)), so block support is not a length proxy: the
self-similar generators move all blocks at once.  The true word
lengths, read from the radius-10 ball, are
\(\{3{:}\,23,\ 5{:}\,13,\ 6{:}\,20,\ 7{:}\,59,\ 8{:}\,106,\
9{:}\,84,\ 10{:}\,160\}\), with the top bin censored by the radius.
So the corrections are at intermediate distance, comparable to the
ball radius, and the short lifts are not small-support corrections.
The fiber size correlates only weakly with the projection order
(median \(5\) for order \(1\), \(2\) for order \(2\), \(1\) for order
\(3\), \(2\) with maximum \(16\) for order \(5\)).

The naive support-count mechanism is therefore falsified.  The
remaining lemma is a genuine coset-ball intersection bound: for
typical ball elements, the residual fiber \([g]\cap gK\) meets the
radius-\(R\) ball in \(\mathrm{poly}(R)\) points.  The cloud
construction supplies the exact total \(r\) of the fiber, the metric
side must supply how much of it lies in the ball.

## Depth law: the \(W_2\) ball to radius 12

The ball of \(W_2\) was built to radius 12
(`w2_ball_fiber_growth.py`).  Snapshots:

| \(R\) | ball | invariant groups | max fiber |
|---|---|---|---|
| 1 | 5 | 5 | 1 |
| 2 | 17 | 15 | 2 |
| 3 | 51 | 39 | 2 |
| 4 | 149 | 97 | 5 |
| 5 | 429 | 236 | 8 |
| 6 | 1229 | 542 | 16 |
| 7 | 3517 | 1109 | 28 |
| 8 | 10061 | 1934 | 60 |
| 9 | 28755 | 2961 | 147 |
| 10 | 82141 | 4213 | 371 |
| 11 | 234547 | 5434 | 887 |
| 12 | 669457 | 6296 | 2487 |

The ball grows by a factor \(2.85\) per radius (\(\beta\approx1.05\)).
The invariant-group count grows by factors \(2.05,1.74,1.53,1.42,
1.29,1.16\), decaying toward one.  The number of conjugacy classes of
a finite group is finite, and the depth-2 quotient \(W_2\) is a finite
group, so the group count must saturate, and the fibers must absorb
the ball's exponential growth.  The max fiber grows from \(16\) to
\(2487\) over \(R=6\) to \(12\) (rate \(0.84\)), the mean fiber from
\(5.2\) to \(106\) (rate \(0.75\)).  Fixed fibers track the ball:
for example \((4,4,20,51,170,508,1540)\) and
\((16,28,60,147,309,769,1863)\) at \(R=6,\dots,12\).

This is the shallow-depth regime.  The fiber lemma T lives in the
dense subgroup, where the depth grows with \(R\), not in a finite
depth-2 quotient.  The depth-4 and depth-5 censuses make the point
quantitatively: the balls are identical at every radius up to 7, the
depth-5 invariant counts exceed depth 4 by only about \(8\%\)
(\(19\) vs \(17\), \(39\) vs \(37\), \(85\) vs \(79\), \(203\) vs
\(187\), \(477\) vs \(443\) at \(R=3,\dots,7\)), so depth 4 is already
near the stabilized invariant, while \(W_2\) at \(R=12\) has depth
far below radius.

The stabilization is in fact exact at the next depth.  The depth-6
census to radius 6 reproduces the depth-5 invariant counts at every
radius: \(19,39,85,203\) at \(R=3,4,5,6\).  This was re-verified
after the split-table correction (the general criterion now resolves
the \(A_{10}\) splits as well), with identical counts.  So for the
computed radii the dense-limit invariant is reached at depth 5, and
the depth-5 distribution is the stabilized one.  The shallow \(W_2\)
saturation is a depth-2 effect that has disappeared by depth 5.  The
depth-6 radius-8 confirmation remains to be run.

The correction lengths at \(R=12\) resolve as
\(\{3{:}\,137,\ 5{:}\,90,\ 6{:}\,54,\ 7{:}\,248,\ 8{:}\,460,\
9{:}\,494,\ 10{:}\,984,\ 11{:}\,1202,\ 12{:}\,2520\}\), with the top
bin at the radius boundary.  The section decomposition shows that the
tower length is neither the sum nor the maximum of the section
lengths: \([1,5]\mapsto11\), \([1,4,1]\mapsto12\), \([4,4]\mapsto8\),
\([1,1,4]\mapsto10\).  The overhead is the addressing cost of placing
each section in its block, which is the mechanism the dense-limit
lemma must control.

## Can the cloud prove sphere separation? The test

Full-group type fibers against ball type fibers:

| group | full order | full types | full max fiber | ball at \(R\) | ball | ball types | ball max fiber |
|---|---|---|---|---|---|---|---|
| Sz(8) | 29120 | 6 | 12480 | 8 | 214 | 6 | 134 |
| lamplighter level 8 | 2048 | 8 | 512 | 12 | 2048 | 8 | 512 |

The Sz(8) full-group maximum type fiber is \(12480\), 43 percent of
the group.  The ball at \(R=8\) has maximum fiber \(134\).  The
word-length restriction shrinks the fibers by two orders of
magnitude.  The cloud and the residual-loss theorem compute the
full-level fibers exactly, and the sphere separation lives entirely
in the sphere slice, which the cloud does not see.

The lamplighter is the contrast.  Its ball saturates the full group by
\(R=12\), so its fiber data equal the full-group data, and its
type-poverty is the small type count, eight, not the word metric.

Verdict: the cloud cannot prove sphere separation.  It is the level
bookkeeping; the word metric is the substance.  The main line is the
tower fiber lemma T.

## Data

GAP verification: `/tmp/fam/w2_check.g`, `/tmp/fam/w2_resloss.g`.
Short-lift profile: `w2_short_lift_profile.py`.  Ball-to-12
trajectories: `w2_ball_fiber_growth.py`, log
`/tmp/fam/w2_traj_R12.log`.  The census it explains:
`alt_D4_fiber_histogram.json`.
