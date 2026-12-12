# The q-distortion theorem: a conditional result and a counterexample

## Setting

Let \(G\) be a finitely generated group with finite generating set \(S\),
\(|S|=k\), acting transitively on a finite level set \(\Omega_n\) of
size \(N\). Let \(P_s\) be the permutation matrix of \(s\) on
\(\Omega_n\) and let

\[
L=I-\frac{1}{2k}\sum_{s\in S}(P_s+P_s^{-1})
\]

be the generating-set Laplacian. Its eigenvalues are
\(0=\lambda_0\le \lambda_1\le\cdots\le\lambda_{N-1}\le2\). The heat
capacity is

\[
q=\operatorname{Var}(\lambda).
\]

The spectral gap is \(\lambda_1\). The gap exponent is

\[
g=-\frac{\log\lambda_1}{\log N},
\]

so \(1/\lambda_1=N^g\). The distortion length \(D_n\) is the word
length in \(G\) needed to spread the level classes, and the
class-growth lower bound is

\[
\text{rate}\ge\frac{\alpha-\iota}{D_n}.
\]

## The strong bridge

The bridge used in `Q_DISTORTION.md` is

\[
D_n\ge N^q.
\]

It would give the class-growth exponent \(\alpha-\iota-q\) and the
margin \(\delta=q-\alpha+\iota\).

## The strong bridge is false in general

Take a family of bounded-degree expander graphs on \(N\) vertices,
with a fixed generating set acting transitively on each. The
normalized Laplacian gap is bounded below by a constant
\(\lambda_1\ge c>0\), so \(g\to0\). The heat capacity \(q\) is
bounded below by a positive constant, since the spectrum is spread.
The mixing time, and hence the distortion length, is
\(O(\log N)\). But \(N^q\) grows polynomially. For large \(N\),

\[
D_n=O(\log N)\ll N^q.
\]

So \(D_n\ge N^q\) fails. The strong bridge cannot hold for all
level actions.

## Proposition 1: the gap bound

Assume:

**(H1)** The distortion length \(D_n\) is at least the mixing time of
the generating-set random walk on \(\Omega_n\).

Then

\[
D_n\ge \frac{c}{\lambda_1}=cN^g
\]

for an absolute constant \(c>0\). The constant comes from the
standard spectral lower bound
\(t_{\text{mix}}(\epsilon)\ge \frac{1}{2\lambda_1}\log\frac{1}{2\epsilon}\)
at \(\epsilon=1/4\).

## Proposition 2: the conditional q-bridge

Assume (H1) and

**(H2)** \(q\le g\).

Then

\[
D_n\ge cN^q,
\]

and the class-growth exponent is at most \(\alpha-\iota-q\). The
q-margin

\[
\delta=q-\alpha+\iota
\]

is valid. If \(q>g\), the correct bound is \(D_n\ge cN^g\) and the
correct margin is

\[
\delta_g=g-\alpha+\iota.
\]

The q-margin overestimates the distortion precisely when \(q>g\).

## The named-group evidence

The q pass computes both \(q\) and \(g\) for the named self-similar
levels. On all eight validated levels, \(q\le g\).

| level | N | q | gap | g | q <= g |
|---|---|---|---|---|---|
| Grigorchuk n2 | 4 | 0.250 | 0.191 | 1.194 | yes |
| Grigorchuk n3 | 8 | 0.297 | 0.051 | 1.436 | yes |
| Basilica n2 | 4 | 0.437 | 0.293 | 0.886 | yes |
| Basilica n3 | 8 | 0.375 | 0.099 | 1.112 | yes |
| Hanoi3 n2 | 9 | 0.321 | 0.232 | 0.664 | yes |
| Fabrykowski-Gupta3 n2 | 9 | 0.222 | 0.138 | 0.903 | yes |
| Gupta-Sidki3 n2 | 9 | 0.264 | 0.317 | 0.523 | yes |
| Gupta-Sidki3 n3 | 27 | 0.261 | 0.071 | 0.802 | yes |

The mean gap exponent is 0.940, against a mean q of 0.303. On these
levels the conditional theorem applies and the q-margin is
conservative. The gap-margin \(\delta_g\) is larger than the q-margin
in every case. For Grigorchuk n3, \(\delta=0.108\) and
\(\delta_g=1.247\).

## What this means for Guba-Sapir

* The branch region has \(q\le g\) on the measured levels, \(g\)
  large, and \(\delta>0\). The corrected gap-margin strengthens the
  candidate.
* The expander and finite-simple region has \(q>g\), so the strong
  q-bridge fails there. The gap-margin \(\delta_g=g-\alpha+\iota\)
  is at most \(\iota-\alpha\le0\), so the bound still forces
  exponential conjugacy growth. That region is safe.
* The boundary \(q=g\) is the phase boundary of the theorem. It is
  the most informative place to populate.

## The direction to populate the atlas

1. **Record the gap.** The q pass now stores \(\lambda_1\), \(g\),
   and the flag \(q\le g\) for every sample. The q-margin is only
   valid on the \(q\le g\) side.
2. **Populate the \(q\le g\) side.** This is the branch and
   self-similar region, where \(g\) is large and the gap-margin is
   positive. The named groups are already there. Add more branch
   levels and more self-similar p-groups.
3. **Populate the \(q>g\) side.** This is the expander and finite
   simple region. The q-margin overestimates the distortion there.
   The finite simple groups are alpha-only in the atlas. Adding
   their q and gap would map the safe side of the phase boundary.
4. **Populate the boundary \(q=g\).** The theorem changes form
   there. The atlas should target cells with \(q-g\) near zero.
5. **Measure the distortion directly where possible.** (H1) is a
   hypothesis. The word length of the level classes and the mixing
   time of the generating-set walk should be compared on the named
   groups and on small levels of the automata.

## Caveats

* Proposition 1 is standard, but (H1) is a hypothesis. The
  distortion length may be larger than the mixing time, which would
  strengthen the bound.
* Proposition 2 is conditional on \(q\le g\). The strong bridge is
  false for expanders.
* The gap is the generating-set Laplacian gap, not the orbital-graph
  gap. The atlas q is the generating-set heat capacity.
* The level action must be transitive for the mixing bound. The
  self-similar level actions are transitive on the level set.
* The constants are not optimized. The phase boundary \(q=g\) is
  exact up to the constant \(c\).
