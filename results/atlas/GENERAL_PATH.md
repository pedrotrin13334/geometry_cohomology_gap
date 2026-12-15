# The general path: from Fink's weak bound to the branch-group statement

The question: can the step from Fink's \(e^{n^\sigma}\) to exponential
conjugacy growth be organized as one general argument, with the atlas
data as input, instead of a tower-by-tower analysis?

The answer has three parts. There is a rigorous transfer principle
that moves the problem to finite wreath products, where the atlas
census lives. The class supply at every level is already large enough
in absolute terms. The entire remaining question is one invariant,
the addressing cost, and the atlas data measure it.

## 1. The transfer principle

Let \(G\) be finitely generated with generating set \(S\), and let
\(\pi:G\to Q\) be onto. The image of the \(R\)-ball is the \(R\)-ball:
\[
\pi\bigl(B_G(R)\bigr)=B_Q(R),
\]
because a word of length at most \(R\) in \(\pi(S)\) lifts to a word
of the same length in \(S\). If \(\pi(x)\) and \(\pi(y)\) are not
conjugate in \(Q\), then \(x\) and \(y\) are not conjugate in \(G\).
Hence
\[
f_G(R)\ \ge\ f_Q(R)\qquad\text{for every }R.
\]

For a branch group with level quotients \(W_n\), this gives
\[
f_G(R)\ \ge\ f_{W_n}(R)\qquad\text{for every }n,R.
\]
Every class of \(W_n\) in its \(R\)-ball lifts to a class of \(G\) in
the \(R\)-ball, and distinct classes stay distinct.

This is the bridge. It removes the profinite completion, the dense
subgroup, the section maps and the branch-group axioms from the
problem. The general statement is equivalent to a lower bound for
the finite wreath products \(W_n\) in their compatible generating
sets, which is exactly what the ball censuses compute.

## 2. The class supply is already sufficient

Let
\[
W_n=B_n\wr_{\Omega_{n-1}}W_{n-1},\qquad
|\Omega_{n-1}|=D_{n-1},
\]
with \(B_n\) the local factor. The class formula of the tower paper
over the identity class of \(W_{n-1}\) gives, from the identity
element alone,
\[
k(W_n)\ \ge\ \frac{k(B_n)^{D_{n-1}}}{|W_{n-1}|}.
\]
Therefore
\[
\log k(W_n)\ \ge\ D_{n-1}\Bigl(\log k(B_n)
  -\frac{\log|W_{n-1}|}{D_{n-1}}\Bigr)
\ \approx\
D_{n-1}\Bigl(\log k(B_n)-\frac{\log|B_{n-1}|}{d_{n-1}}\Bigr).
\]
The second term is the orbit loss from permuting the \(D_{n-1}\)
positions.

For alternating factors, \(\log k(A_d)\sim c\sqrt d\) and
\(\log|A_{d-1}|/d_{n-1}\sim\log d_{n-1}\). The supply per position
is
\[
s_n=c\sqrt{d_n}-\log d_{n-1},
\]
which is positive for every \(d_n\) large enough and grows like
\(\sqrt{d_n}\). Class poverty says only that
\(\log k(B_n)/\log|B_n|\to0\). It does not make the absolute supply
per position small: \(s_n>0\) and \(s_n\to\infty\).

Numerically, at level 3 of the alternating tower
(\(B_3=A_7\), \(B_2=A_6\), \(D_2=30\)):
\[
\log k(A_7)=\log 9=2.197,\qquad
\frac{\log|A_6|}{6}=\frac{5.886}{6}=0.981,
\]
so \(s_3=1.216\) and the identity term gives
\(\log k(W_3)\ge 30\cdot1.216=36.5\). The exact level-3 class
exponent computed in the atlas is \(\alpha=0.194\), consistent with
this supply.

## 3. The one remaining invariant: the addressing cost

The supply \(k(W_n)\) is realized by base elements with prescribed
local data at the \(D_{n-1}\) positions. Let \(A_n\) be the word
length needed, in the fixed generators of \(G\), to place independent
local data at all positions, per position. Then the classes are
realized in the ball of radius \(D_{n-1}A_n\), so
\[
f_G(D_{n-1}A_n)\ \ge\ k(W_n)\ \ge\
e^{\rho_n D_{n-1}},
\qquad
\rho_n=\frac{s_n}{A_n}.
\]
Exponential conjugacy growth follows if
\[
\rho_n\ \ge\ \rho\ >\ 0
\quad\text{eventually}.
\]

The two regimes:

- If the local class supply were available at bounded cost per
  position, \(A_n=O(1)\), then \(\rho_n\sim c\sqrt{d_n}\to\infty\)
  and the growth would be more than exponential.
- If the local class supply costs the local radius, \(A_n\asymp d_n\),
  then the coloring rate is \(\rho_n\sim c/\sqrt{d_n}\to0\).

The local class-supply test settles which regime holds. In the ball
of the local block:

| \(m\) | classes total | radius at saturation |
|---|---|---|
| 9 | 18 | 11 |
| 10 | 42 | 14 |

The full local class supply appears only at radius comparable to the
degree, not at \(\sqrt d\). The class entropy per unit local length is
therefore \(\sim c\sqrt d/d\to0\). The coloring route is dead for
growing degrees: it gives vanishing rate, not positive rate.

The block-growth data agree: the ball of \(A_m\) has diameter about
\(2m\), so sequential addressing is the real cost.

This means the positive signal cannot come from coloring positions
by local classes. It must come from the nested global class count,
where the classes of the whole level group, not of the local factor,
are multiplied. Section 6 measures that directly, along the diagonal.

## 4. Fink's recursion in the same coordinates, and its ceiling

Fink's proof, made level-dependent, runs the recursion
\[
f(d_nM_nR)\ \ge\ \frac{f(R)^{d_n}}{T_nK_n},
\]
where \(M_n\) is the ambient length of the generators of the
level-\(n\) rigid-stabilizer copies and \(K_n\) is the order of the
local action. Iterating,
\[
f(R_n)\ \ge\ \Bigl(\frac{f(R_0)}{Q}\Bigr)^{D_n},
\qquad
R_n=D_n\prod_{i<n}M_i,
\]
so
\[
f(R)\ \ge\ e^{cR^{\sigma_n}},\qquad
\sigma_n=
\frac{\log D_n}{\log R_n}
=
\frac{\sum_{i<n}\log d_i}
     {\sum_{i<n}(\log d_i+\log M_i)}.
\]
For fixed \(d,M\) this is exactly Fink's
\(\sigma=\log d/\log(dM)\).

The exponential case requires \(\prod_{i<n}M_i=O(1)\), that is,
\(M_n\to1\) in the product. This fails whenever the copies at
increasing depth need increasingly long words. A copy at depth \(n\)
is first detected at level \(n\), so \(M_n\) grows at least linearly
in \(n\). For the alternating tower, with \(d_i\asymp i\),
\[
\sum_{i<n}\log M_i\ \asymp\ n\log n\ \asymp\ \log D_n,
\]
and \(\sigma_n\to1/2\). This is the precise ceiling of the weak
method: growing degrees alone raise the exponent from Fink's
\(\log d/\log(dM)\) toward one half, they do not reach one. Fink
herself flags exactly this point: on a non-regular tree the constants
vary with the level, and the levels "might not even follow the same
recursion."

## 5. What the atlas now says

- The local block data (`alt_block_growth.tsv`) give local diameters
  about \(2m\). Sequential addressing is therefore real, and it alone
  would force \(\rho_n\to0\).
- The local class-supply test (`local_ball_class_types`): the ball of
  \(A_9\) reaches 16 classes only at radius 11, and the ball of
  \(A_{10}\) reaches all 42 classes only at radius 14. The full local
  supply is available at radius linear in the degree, not at
  \(\sqrt d\). The local coloring route has no positive class
  entropy per unit length.
- The alternating-tower ball censuses for levels 2, 3, 4 use the
  compatible two-generator recursion
  \(x_d=(a_d,1,\dots,1)x_{d-1}\),
  \(y_d=(b_d,\dots,b_d)y_{d-1}\). The cycle-type counts are:

      R        4    5    6    7    8    9     10
      n=2     13   24   39   60   97  137   192
      n=3     18   36   79  174  384  812  1714
      n=4     19   40   94  217  535 1271  3049
      n=5     20   43  100  237  588 1430  3567

  Along the diagonal \(R=2n\) the counts are \(13,79,535,3567\), with
  per-level factors \(6.08,6.77,6.67\), a rate of about \(0.82\) per
  unit radius. The exponent
  \(\log(\text{types})/\log(\text{ball})\) rises through
  \(0.51,0.60,0.66\), so the classes approach the full ball rather
  than thinning out. The level-4 curve has ratio \(2.40\) per radius
  at \(R=9,10\), and at the common ball of 117,961 elements it has
  3,049 types against 1,714 at level 3. The \(c=2.5\) diagonal
  \(24\to174/384\to3049\) has per-level factor about \(11\).

- A structural fact from the ball sizes: for levels 3, 4 and 5 the
  ball is exactly the free ball on two generators with inverses up
  to \(R=8\),
  \[
  |B(R)|=1+2(3^R-1)=5,17,53,161,485,1457,4373,13121.
  \]
  The first deficit is at \(R=9\) (\(39{,}347\) against
  \(39{,}365\)), and at \(R=10\) it is \(117{,}961\) against
  \(118{,}097\). The ball sizes are identical across the three
  levels through \(R=10\). So the girth is 9 at every level: the
  lifted \(W_3\) relation repeats, and it does not grow with \(m\).
  The diagonal \(R=2m\) is therefore free only for \(m\le4\). At
  \(m=5\) it is just past the girth, and for larger \(m\) it lies
  well beyond it. The relations are sparse, but exact freeness is
  not a diagonal input. The cycle-type counts remain counts of
  distinct elements' types, which is all the lower-bound logic
  needs.
- The fixed-degree level-3 Bishop--Schesler census
  (`bishop_g1_level3_ext_ball_classes.tsv`) gives 2,356 cycle types
  at radius 8 (capped at 2,000,000 ball elements), a slope of about
  \(0.9\) per unit radius.
- The exact-class census resolves the split classes of
  \(A_5,\dots,A_8\) and records the top class at each level. On the
  diagonal \(R=2D\) it gives

  | \(D\) | cycle types | exact classes | rate |
  |---|---|---|---|
  | 2 | 13 | 16 | 0.693 |
  | 3 | 79 | 174 | 0.860 |
  | 4 | 535 | 1,107 | 0.879 |

  The exact rate rises and stabilises near \(0.88\) per unit radius.
  The refinement factor over cycle types is \(1.23\), \(2.20\),
  \(2.07\). The sampling fraction
  \(\kappa=\log(\text{exact})/\log k(W_D)\) decays
  (\(0.322,0.099,0.017\)) because the full class number grows
  super-exponentially; \(\kappa\) is not the right universal
  invariant. The stable quantity is the class entropy rate. With
  near-free ball entropy \(\log3=1.099\), the entropy gap at \(D=4\)
  is \(h_{\text{fibre}}\approx0.22>0\).

  The data are in the atlas database: the `ball_census` table holds
  all census rows, and `meta` holds the orders and class numbers.
  The note is `alt_growing_exact_classes.md`.
- The Mealy automaton ball census extends the measurement to the
  atlas automata families. In the a2t family (2 states, ternary,
  level 6, \(R=8\)), five exponential groups give

  | index | ball | types | \(h_{\text{ball}}\) | \(h_{\text{type}}\) | gap |
  |---|---|---|---|---|---|
  | 57 | 12,999 | 417 | 1.184 | 0.754 | 0.430 |
  | 339 | 3,612 | 65 | 1.024 | 0.522 | 0.502 |
  | 69 | 13,121 | 583 | 1.185 | 0.796 | 0.389 |
  | 150 | 909 | 12 | 0.852 | 0.311 | 0.541 |
  | 56 | 13,089 | 49 | 1.185 | 0.486 | 0.699 |

  Indices 69 and 56 reach the free 4-generator ball (13,121), so the
  level action is faithful on the ball. The a3 group at index 41 has
  decaying ball ratios (4.14 to 3.59), the intermediate-growth
  boundary; it is excluded by the conjecture's hypothesis. The gap
  is positive on every exponential sample across three families:
  a2t 0.39–0.70, alternating 0.22–0.35, Bishop--Schesler 0.82–0.89.
  The note is `automata_ball_census.md`.
- The fiber histogram measures the theorem's hypothesis directly.
  At the alternating diagonals the maximum cycle-type fiber is

  | model | R | ball | types | max fiber | \(\beta\) | \(\gamma_{\max}\) | margin |
  |---|---|---|---|---|---|---|---|
  | \(W_3\) | 6 | 1,457 | 78 | 128 | 1.214 | 0.809 | 0.405 |
  | \(W_4\) | 8 | 13,121 | 534 | 326 | 1.185 | 0.723 | 0.462 |

  The fiber bound \(\gamma_{\max}<\beta\) holds with a margin of about
  \(0.4\)–\(0.46\), and the margin grows with the level while the
  maximum fiber rate falls. The data are in the new `fiber_census`
  table of `atlas.sqlite`.
- The level quotients are class-poor in the exponent sense
  (\(\alpha=0.194\) at alternating level 3), but their absolute supply
  is large and grows with the degree. Class poverty is not the
  obstruction to the general statement. Addressing cost is, and the
  local class data say the supply must come from the nested global
  structure, not from local factors.

## 6. The decisive computation

At fixed \(R\) the sequence \(f_{W_n}(R)\) is nondecreasing in \(n\)
and bounded by \(f_G(R)\), so it stabilizes. The shell bound must
therefore be tested along a diagonal \(R=cn\). This is the correct
form of the test:

\[
f_{W_n}(cn)\ \ge\ e^{c' n}
\quad\text{for all }n
\ \Longrightarrow\
f_G(R)\ \ge\ e^{(c'/c)R}.
\]

The diagonal data above give, at \(c=2\), the sequence
\(13,79,535\). The per-level factors \(6.1,6.8\) and the rising
class-to-ball exponent \(0.51,0.60,0.66\) are the first direct
evidence that the shell bound holds for the growing alternating
tower. By the transfer principle the same numbers are lower bounds
for \(f_G(2n)\).

The remaining proof obligation is a uniform multiplier. Equivalently:
prove that for some \(q>1\),
\[
f_{W_n}(2n)\ \ge\ q\,f_{W_{n-1}}(2n-2)
\qquad\text{for all }n.
\]
The diagonal data give \(q\approx 6.1\) and \(6.8\) for the two
computed steps at \(c=2\), and about \(11\) per level for the
\(c=2.5\) diagonal. The data also identify the mechanism: the two extra
letters at the new level insert local data at positions that the top
permutation distinguishes, so each class of the smaller diagonal
ball produces several classes of the larger one. The local class
data say the insertion cannot use many independent positions with
full local classes; the gain must come from a small number of
distinguished positions multiplied across the levels. Making this
quantitative is a finite combinatorial statement about the recursive
generators, not an analytic statement about the infinite group.

The fixed-degree counterpart is the level-4 Bishop--Schesler census
(\(6^4=1296\) points), which is running. It tests whether the same
diagonal phenomenon appears when the degrees are constant and only
the depth grows.

## 6b. The splitting test and the corrected target

A direct splitting test was run with a refined invariant: the top
class data together with the cycle type of the local product around
each top cycle. The invariant turns out to be equivalent to the
global cycle type, but the fibre sizes over top invariants are still
informative:

| level, radius | top invariants | full invariants | mean fibre |
|---|---|---|---|
| \(n=3,\ R=6\) | 39 | 79 | 2.03 |
| \(n=4,\ R=6\) | 79 | 94 | 1.19 |
| \(n=4,\ R=8\) | 384 | 535 | 1.39 |

The level-to-level split at fixed radius is real but weak, and it
decays with the level. That decay is forced: \(f_{W_n}(R)\)
stabilizes in \(n\) for fixed \(R\), so the split factor must tend to
one. The naive splitting lemma is false asymptotically.

The diagonal factor decomposes as
\[
\frac{f_{W_n}(2n)}{f_{W_{n-1}}(2n-2)}
=
\frac{f_{W_n}(2n)}{f_{W_{n-1}}(2n)}
\times
\frac{f_{W_{n-1}}(2n)}{f_{W_{n-1}}(2n-2)}.
\]
The first factor is the split: \(2.03\) at \(n=3\), \(1.39\) at
\(n=4\), \(1.17\) at \(n=5\). The second is the radius growth of the
top: \(3.0\), \(4.86\), \(5.70\) for \(m=2,3,4\). The radius growth
is the dominant and increasing factor, and the diagonal factors
\(6.08,6.77,6.67\) are stable.

The corrected target is therefore:

> **Radius-growth lemma.** For every \(m\),
> \[
> f_{W_m}(2m+2)\ \ge\ p\,f_{W_m}(2m)
> \]
> with an absolute \(p>1\).

Combined with the quotient transfer, this proves the shell bound
outright:
\[
f_{W_n}(2n)\ \ge\ f_{W_{n-1}}(2n)\ \ge\
p\,f_{W_{n-1}}(2n-2)\ =\ p\,f_{W_{n-1}}(2(n-1)),
\]
so \(f_{W_n}(2n)\ge p^n\) by induction. No splitting lemma is
needed.

The natural invariant candidate was the **support pattern**. For
\(g\in W_m\) let \(\mathrm{supp}(g)\) be the set of tree vertices
where the section of \(g\) is nontrivial. Conjugation transports it
exactly:
\[
\mathrm{supp}(hgh^{-1})=h\cdot\mathrm{supp}(g).
\]
So the orbit of the support pattern under the level group is a
conjugacy invariant. The support *size* profile is the cheap version:
the vector of support sizes at each depth.

The computation kills the cheap version. The number of distinct
support-size profiles in the ball is

| level, radius | ball | profiles |
|---|---|---|
| \(n=2,\ R=6\) | 1229 | 6 |
| \(n=3,\ R=6\) | 1457 | 12 |

It grows slowly, not exponentially. The support sizes do not see the
local class data that distinguish the cycle types. The support
*pattern* orbit count could still be large, but the size profile
gives no evidence for it, and computing pattern orbits is a harder
problem.

The strong invariant remains the cycle type. The radius-growth lemma
must therefore be proved by a **cycle-type encoding**: exhibit a
family of \(e^{cm}\) words of length \(2m+2\) whose cycle types on
\(\Omega_m\) are distinct. The data say the type map loses only a
constant fraction: the type count is \(e^{0.9R}\) against a ball of
\(e^{1.1R}\) at level 4. The encoding route is the one consistent
with all the measurements.

A direct test of the decoration mechanism was also run. The number
of distinct cycle lengths of the top action in the diagonal ball has
maximum 6 at \(n=3,\ R=6\) and 10 at \(n=4,\ R=8\), with most
elements carrying 3 to 8 distinct lengths. The decoration bound over
those cycles is \(2^c/\prod l_i\), and with growing cycle lengths
the product \(\prod l_i\) kills it: only cycle lengths bounded by an
absolute \(L\) give a constant factor \(2^L\), not an exponential
one. The equal-length multiset variant has rate approximately
\[
\frac{\log k(B_n)}{A_n+\operatorname{diam}(B_n)},
\]
positive for alternating factors and for \(\mathrm{PSL}_2(q)\) only
when the addressing cost \(A_n\) is controlled.

So decoration is not the mechanism either. The growth in the data is
the **cycle-type entropy of the ball itself**: the ball grows at
rate about \(1.1\) per letter and the cycle-type fibres at about
\(0.3\) per letter. The missing link is the entropy gap
\[
h_{\mathrm{fibre}}<h_{\mathrm{ball}}.
\]
That is a statement about how much of the conjugacy action stays
inside the ball, and it is the quantitative form of the general
question.

## 7. What would prove the general statement

The transfer principle plus a uniform shell bound is a complete
route. What is missing is the uniform bound itself. The corrected
target is the radius-growth lemma
\[
f_{W_m}(2m+2)\ \ge\ p\,f_{W_m}(2m),\qquad p>1,
\]
which implies the shell bound by the quotient transfer and induction.

The proposed proof route is through the support pattern. Conjugation
transports the support exactly, so the number of support-pattern
orbits in a ball is a lower bound for its class count. The lemma then
reduces to a purely combinatorial statement: two extra letters at
radius \(2m+2\) create at least a constant fraction of new
support-pattern orbits. The data give \(p=3.0,4.86,5.70\) for
\(m=2,3,4\), so the target is not delicate.

Two things could still fail. The support-pattern orbit count could
grow more slowly than the class count, in which case the lemma needs
a finer invariant (the full portrait, not just its support). Or the
new orbits could be a vanishing fraction of the old ones at large
\(m\), in which case \(p\to1\) and the radius-growth route fails.
The census can distinguish these: compute the number of support
profiles in the balls and compare its growth with the class count.

If the radius-growth lemma is proved for the atlas towers, the
general statement for these towers follows from the transfer
principle. The subdirect-product case for a general branch group
still needs its own argument.

## Status

The transfer principle is proved. The class-supply estimate is
proved from the class formula. The Fink exponent formula is the
level-dependent version of Fink's proof, with the standard caveat
about the level-index constants. The addressing-cost reduction is a
criterion, not yet a theorem. The census data extend the level-3
evidence to \(R=8\) and are the input to the decisive fixed-radius
computation.
