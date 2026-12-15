# Atlas synthesis: what the data says about the general conjecture

The atlas contains many finitely generated branch groups with the same
fingerprint:

- class-poor level groups: \(k(W_n)=|W_n|^{o(1)}\),
- exponential word growth, often through a free subgroup,
- a subexponential conjugacy-growth bound that fails at the local
  base case,
- local finite simple factors, usually alternating groups of growing
  degree.

The pattern is stable across the fiber tower, the Bishop--Schesler
group, the hybrid constructions and the contracting-top family.

## The barrier theorem

The level-class route to subexponential conjugacy growth is blocked by
an absolute class-number obstruction.

Let
\[
W_n=B_0\wr B_1\wr\cdots\wr B_{n-1}
\]
be an iterated wreath tower with \(B_i\) finite of degree \(d_i\ge2\).
The identity-class term at the deepest factor gives
\[
k(W_n)\ \ge\ \frac{k(B_{n-1})^{N_{n-1}}}{|W_{n-1}'|},
\qquad N_{n-1}=d_0d_1\cdots d_{n-2},
\]
where \(W_{n-1}'=B_0\wr\cdots\wr B_{n-2}\). Hence
\[
\log k(W_n)\ \ge\ N_{n-1}\log k(B_{n-1})
  -\log|W_{n-1}'|.
\]

For the atlas towers, \(B_i\) is an alternating group of degree
\(d_i\) growing without bound, so
\[
\log k(B_i)\sim c\sqrt{d_i}.
\]
The deepest term alone grows like a tower in \(n\), since
\(N_{n-1}\) is the product of all the degrees.

Now suppose a ball of radius \(R\) reaches depth \(n\approx\log R\).
Then \(\log k(W_n)\) is a tower in \(\log R\), which is
super-polynomial in \(R\). The level-class injection
\[
\#\{\text{conjugacy classes in the }R\text{-ball}\}\le k(W_n)
\]
is therefore not a subexponential bound.

This is a **barrier theorem**, not a proof of exponential conjugacy
growth. It explains why every class-poor tower in the atlas fails the
subexponential estimate: the level class exponent is small relative to
the level order, but the absolute class number at the depth of the
ball is enormous.

## What is actually known

The weaker statement is known. Elisabeth Fink, *Conjugacy Growth and
Conjugacy Width of Certain Branch Groups* (arXiv:1409.8222, 2014),
proves that a finitely generated regular branch group acting on a
\(d\)-regular rooted tree has conjugacy growth at least
\[
e^{n^\sigma},\qquad 0<\sigma<1.
\]
For the Grigorchuk group the bound is between \(e^{n^{0.521}}\) and
\(e^{n^{0.767}}\). This is **stretch-exponential**, not exponential.

The stronger statement is open:

> **Conjecture.** A finitely generated branch group of exponential
> word growth with a non-abelian finite simple local factor of
> unbounded degree has exponential conjugacy growth.

Equivalently: class-poor level groups do not make a branch group
class-poor.

Fink's theorem gives only the stretch-exponential lower bound. The
step from \(e^{n^\sigma}\) to \(e^{cn}\) is not known. The evidence
for the stronger conjecture is:

- every atlas construction with alternating local factors has
  exponential word growth and resists subexponential bounds,
- the failure is always the same local mixing of the finite simple
  factor,
- the branch groups contain free subgroups, so there is no shortage of
  elements,
- the finite level class spectra show many local classes at every
  level, not a degenerate few-class picture.

What is missing is a lower bound that turns the local simple factors
into distinct conjugacy classes. The natural candidate is the support
of an element on the boundary: an element with a nontrivial local
action in a rigid stabilizer has a support subtree, and conjugacy
permutes that subtree. The local simple factor has several conjugacy
classes, so the support data should produce many classes. The top
group is highly transitive, so the count has to be made invariant
under the tree automorphisms, not just the raw subsets. That is the
technical step.

## What this changes

The class-poor route to Guba--Sapir is not rescued by making the level
groups class-poor. The atlas shows that class-poorness is compatible
with a super-polynomial absolute class number at the depth of the
ball.

The correct general target is the branch-group conjecture above, not
the level class exponent. If the conjecture is true, it gives a large
class of finitely generated branch groups with exponential conjugacy
growth, and it explains all the negative results in the atlas. If it
is false, a counterexample must come from a branch group where the
local simple factors are mixed so thoroughly that the support data
collapses. That is a precise place to look.

## The general path

The step from Fink's weak bound to the general statement is organized
in `GENERAL_PATH.md`. The bridge is a transfer principle,
\(f_G(R)\ge f_{W_n}(R)\) for every level quotient, so the problem
becomes a lower bound for finite wreath products in compatible
generators. The class supply at level \(n\) is
\(k(B_n)^{D_{n-1}}/|W_{n-1}|\), which is already positive and growing
per position for alternating factors. The only remaining invariant is
the addressing cost \(A_n\), the radius per position needed to realize
independent local data. Exponential conjugacy growth is equivalent to
a positive eventual rate \(s_n/A_n\), with
\(s_n=\log k(B_n)-\log|B_{n-1}|/d_{n-1}\). The block-growth data give
the sequential cost, and the ball censuses give the effective
parallel cost, which is the decisive measurement. Fink's recursion in
the same coordinates is
\(\sigma_n=\sum\log d_i/(\sum\log d_i+\sum\log M_i)\), with ceiling
one half for linear degree growth, so the weak method provably cannot
reach exponential for these towers.

The decisive computation is the diagonal \(R=2n\). For the growing
alternating tower the cycle-type counts are \(13,79,535,3567\) at
\(n=2,3,4,5\), with per-level factors \(6.08,6.77,6.67\). The
exact-class refinement, with the split classes of \(A_5,\dots,A_8\)
resolved, gives on the diagonal \(R=2D\) the exact lower bounds
\(16,174,1107\) for \(D=2,3,4\), against cycle-type counts
\(13,79,535\). The exact rate is \(0.693,0.860,0.879\) per unit
radius: it rises and stabilises near \(0.88\). The sampling fraction
\(\kappa=\log(\text{exact})/\log k(W_D)\) decays along the tower
because the full class number grows super-exponentially, so the
stable quantity is the rate, not \(\kappa\). The census is recorded
in the `ball_census` table of `atlas.sqlite`. The local
class-supply test shows the local factors cannot account for this:
the ball of \(A_9\) reaches its 18 classes only at radius 11 and the
ball of \(A_{10}\) reaches its 42 classes only at radius 14. The
diagonal growth is therefore a nested global phenomenon, and it is a
direct lower bound for the conjugacy growth of the dense subgroup by
the transfer principle.

A first automata-family sample extends the measurement. In the a2t
family (2 states, ternary, level 6, \(R=8\)), five exponential groups
give entropy gaps \(0.39\) to \(0.70\); the a3 group at index 41
shows decaying ball ratios, the intermediate-growth boundary
excluded by the hypothesis. Across the tested exponential families
the gap is positive: a2t \(0.39\)–\(0.70\), alternating
\(0.22\)–\(0.35\), Bishop--Schesler \(0.82\)–\(0.89\). The note is
`automata_ball_census.md`.

## The finitely presented side

The atlas groups are not finitely presented. The stable-letter
construction from the tower paper can turn a finitely presented
branch group with a large automorphism group into a finitely presented
group with the same automorphic orbits. The branch-group conjecture is
therefore relevant to the automorphic growth conjecture as well: a
branch group with exponential automorphic growth would be a test case,
and a branch group with subexponential automorphic growth would give a
counterexample through the stable-letter construction.
