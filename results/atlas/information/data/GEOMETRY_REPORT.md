# Geometry report: a strict information order in bits

## Purpose

The three-axis index is a normalized density. It ranks abelian groups high
because \(\alpha=1\), and it dilutes large constructions because the
coordinates are divided by \(\log|G_n|\). The campaign needed a stricter
sense of "group A carries more information than group B".

The answer is a four-component **information vector in bits** and the product
order on it. The vector uses the full distributions, not the normalized
summaries. It removes the abelian trap, preserves scale, and does not depend
on the ill-conditioned Shannon Fisher metric.

## The vector

For a level \(n\),

\[
\mathcal B_n=
\bigl(
I_{\mathrm{cl}},\
D_{\mathrm{cl}},\
I_{\mathrm{ext}},\
I_{\mathrm{Gibbs}}
\bigr),
\]

where

\[
I_{\mathrm{cl}}=\log_2 k(G_n),
\]

\[
D_{\mathrm{cl}}=\log_2 k(G_n)-H_{\mathrm{cl}}(G_n)
=D\bigl(p_C\,\big\|\,\mathrm{uniform}\bigr),
\]

\[
I_{\mathrm{ext}}=I_\alpha(n)=\log_2|A_n|,
\]

where \(A_n\le\operatorname{Out}(K_n)\) is the outer action image. For
abelian kernels this is the full action image. The raw lift-dependent defect
is reported separately when it differs.

\[
I_{\mathrm{Gibbs}}=H_n(\theta)
=\frac{1}{\ln2}D_{\mathrm{rel}}
\bigl(\rho_n(\theta)\,\|\,\rho_n(\theta_{\mathrm{unif}})\bigr).
\]

The components are all in bits.

- \(I_{\mathrm{cl}}\) is the total class information.
- \(D_{\mathrm{cl}}\) is the class inhomogeneity. It is zero for an abelian
  level group, because the class distribution is uniform.
- \(I_{\mathrm{ext}}\) is the extension action information.
- \(I_{\mathrm{Gibbs}}\) is the Gibbs relative entropy.

The **strict information order** is the product order:

\[
A\succeq B
\Longleftrightarrow
I_{\mathrm{cl}}(A)\ge I_{\mathrm{cl}}(B),\quad
D_{\mathrm{cl}}(A)\ge D_{\mathrm{cl}}(B),\quad
I_{\mathrm{ext}}(A)\ge I_{\mathrm{ext}}(B),\quad
I_{\mathrm{Gibbs}}(A)\ge I_{\mathrm{Gibbs}}(B).
\]

The **total bits** is the summary

\[
T=D_{\mathrm{cl}}+I_{\mathrm{ext}}+I_{\mathrm{Gibbs}}.
\]

It is not \(I_{\mathrm{cl}}+D_{\mathrm{cl}}\), because \(D_{\mathrm{cl}}\) is
already the class information beyond the uniform class distribution. The total
is a summary, not the order. The order is the vector.

## Why this fixes the traps

**The abelian trap.** The raw class exponent ranks an abelian group at
\(\alpha=1\). The information vector gives it \(D_{\mathrm{cl}}=0\) and
\(I_{\mathrm{ext}}=0\). Its total bits are at most the tiny Gibbs term. The
abelian face is the minimal face of the strict order, not the maximal one.

**The normalization trap.** The normalized index divides by \(\log|G_n|\).
A large construction can have a low density. The bits vector preserves scale.
The fiber tower has a low normalized index but a large raw order, a large
class negentropy and a small nonzero outer extension. Its bits vector records
that.

**The Fisher ill-conditioning.** The Shannon class Fisher information is
dominated by the small-probability classes, with a range of six orders of
magnitude. The bits vector does not use that metric. The Fisher metric remains
the theoretical refinement, but the strict order is bits-based.

## The campaign table

The table `campaign_bits` stores the Shannon vector at every complete campaign
level. The table `campaign_renyi2` stores the Rényi-2 vector. The views are
`v_campaign_bits`, `v_campaign_negentropy`, and `v_campaign_renyi2`.

Top total bits:

| tier | family | level | \(D_{\mathrm{cl}}\) | \(I_{\mathrm{ext}}\) | \(I_{\mathrm{Gibbs}}\) | total |
|---|---|---:|---:|---:|---:|---:|
| branch | Grigorchuk | 5 | 2.09 | 12.00 | 0.056 | 14.15 |
| automata | a4b_60262579db | 4 | 0.98 | 7.00 | 0.029 | 8.01 |
| automata | a3_094aa47880 | 4 | 0.93 | 7.00 | 0.007 | 7.94 |
| Grigorchuk class | grig_12 | 4 | 0.81 | 7.00 | 0.055 | 7.86 |
| automata | a3_6ca04abc9f | 4 | 0.81 | 7.00 | 0.015 | 7.83 |
| Grigorchuk class | grig_123 | 4 | 0.75 | 7.00 | 0.055 | 7.80 |
| branch | FG | 3 | 1.43 | 6.34 | 0.027 | 7.80 |
| fiber tower | fiber_tower_5gen | 3 | 2.19 | 1.00 | 0.034 | 3.22 |

The extension component uses the outer action defect. The full lift group of
the fiber tower has 12.81 bits, but 11.81 of those bits are inner
automorphisms of the kernel. The outer action is only \(C_2\), so the honest
extension information is one bit. The raw lift value is kept in
`fiber_tower_extension` for comparison. The same correction applies to the
Hanoi level-2 row, whose extension information drops from 9.34 to 2.58 bits.

The abelian rows have \(D_{\mathrm{cl}}=0\) and total bits at most 0.03. There
are 43 such rows. The mean class negentropy on the abelian face is exactly
zero.


### Rényi-2 refinement

The Shannon class negentropy is sensitive to the small-probability classes.
The Rényi-2 entropy

\[
H_2=-\log_2\sum_C p_C^2
\]

is better conditioned and weights the large classes more.  The table
`campaign_renyi2` stores the Rényi-2 entropy, the Rényi-2 negentropy

\[
D_2=\log_2 k-H_2,
\]

the Rényi-2 Fisher information, and the Rényi-2 total bits

\[
T_2=D_2+I_{\mathrm{ext}}+I_{\mathrm{Gibbs}}.
\]

Top Rényi-2 total bits:

| tier | family | level | \(D_2\) | \(I_{\mathrm{ext}}\) | \(I_{\mathrm{Gibbs}}\) | \(T_2\) |
|---|---|---:|---:|---:|---:|---:|
| branch | Grigorchuk | 5 | 3.13 | 12.00 | 0.056 | 15.19 |
| automata | a4b_60262579db | 4 | 1.73 | 7.00 | 0.029 | 8.76 |
| automata | a3_094aa47880 | 4 | 1.43 | 7.00 | 0.007 | 8.44 |
| branch | FG | 3 | 2.06 | 6.34 | 0.027 | 8.42 |
| Grigorchuk class | grig_12 | 4 | 1.26 | 7.00 | 0.055 | 8.31 |
| automata | a3_6ca04abc9f | 4 | 1.29 | 7.00 | 0.015 | 8.31 |
| Grigorchuk class | grig_123 | 4 | 1.19 | 7.00 | 0.055 | 8.25 |
| fiber tower | fiber_tower_5gen | 3 | 3.50 | 1.00 | 0.034 | 4.54 |

The Rényi-2 Fisher information has range

\[
g_{H_2H_2}\in[33.3,\ 63{,}705],
\]

against the Shannon range \([0,\ 12{,}820{,}736]\).  The Rényi-2 coordinate
is the preferred cloud coordinate for the strict order and for any future
submersion metric.

The abelian rows still have \(D_2=0\).  The abelian face is minimal in the
Rényi-2 order as well.

## What the order says

The strict order is led by Grigorchuk level 5, at 14.15 Shannon and 15.19
Rényi-2. It combines a class negentropy of 2.09 bits with extension
information of 12 bits and a small Gibbs term. It is the cleanest
branch-group benchmark and the information-richest complete vector in the
campaign.

The fiber tower is the instructive correction. Its full lift group has 12.81
bits, but 11.81 of those bits are inner automorphisms of the 3600-element
kernel. The outer action is only \(C_2\), so the honest extension information
is one bit. Its class negentropy is still the largest at 2.19 bits (3.50
Rényi-2), but its total falls to 3.22 (4.54 Rényi-2) and it no longer tops
the strict order. Its complexity is concentrated in the cloud axis, not in
the extension axis.

Hanoi level 2 is corrected in the same way. Its full lift defect is 9.34
bits, but the outer action is faithful of order 6, giving 2.58 bits. The
normalized extension coordinate drops from 1.0 to 0.277, and the index from
1.127 to 0.588.

The generalized Grigorchuk classes are intermediate. They have class
negentropy around 0.75 to 0.81 and extension information 7 bits at level 4.
Their total bits are about 7.8.

The finite automata with high raw class numbers but small extension
information sit below the branch groups. The abelian face is minimal.

The Aleshin automaton is a useful contrast. Its total bits are 2.54 at level 5.
The level quotients are 2-groups with small class inhomogeneity and small
extension. The Aleshin group is free-like, but the bits vector measures
level-quotient information, not algebraic complexity. A free group can have
low quotient information.

The A4 to A7 towers are in the table as partial rows. Their class information
at level 3 is 21.6, 36.1, 60.0 and 89.7 bits. The class negentropy is missing
because the full centralizer spectra are not stored. They cannot enter the
strict order until the spectra are computed.

This is the strict sense of "A carries more information than B": A dominates B
in all four components. It is stronger than the index order, and it does not
reward abelian class counts.

## The cocycle entropy boundary

The extension component \(I_{\mathrm{ext}}\) is the outer action defect, not
the full cocycle entropy. The C kernel now returns the full cocycle
histogram, so the section-averaged cocycle entropy is available for small
kernels.

Basilica level 3 is complete: 2,097,152 normalized sections and
102,760,448 cocycle values. The support is the full kernel of order 8 and the
entropy is 2.99798 bits against the ceiling of 3, a fraction 0.9993 of the
maximal value. The pooled distribution is close to uniform, with the identity
value slightly heavier than the other seven.

Grigorchuk level 3 has \(2^{28}\) sections. A prefix of 2,000,000 sections
gives 98,000,000 cocycle values, support 16 and entropy 3.98410 bits against a
ceiling of 4, a fraction 0.9960. The full enumeration is out of reach at the
current speed.

The pooled entropy is not the minimum over sections. The minimizing sections
still have only four distinct cocycle values, while the average over all
sections is nearly uniform on the kernel. The two quantities answer different
questions: the minimum measures the best splitting, the histogram measures
the typical section.

A nontrivial full cocycle entropy for a deeper nonsplit tower remains a
boundary of the current C kernel. The streaming enumeration is linear in the
number of sections and cannot reach \(2^{28}\).

## The manifold picture

The four components are coordinates on the positive orthant
\(\mathbb R_{\ge0}^4\). The level curve is \(n\mapsto\mathcal B_n\). The
manifold is the orthant with the product order, not a Riemannian manifold.
The Fisher metric of the previous sections is a refinement of the local
geometry. The bits vector is the global order.

The faces of the orthant are the degenerate families:

- \(D_{\mathrm{cl}}=0\): the class distribution is uniform. Abelian groups
  lie here.
- \(I_{\mathrm{ext}}=0\): the level extension is central.
- \(I_{\mathrm{Gibbs}}=0\): the spectral measure is a point.

The interior is the generic case. The strict order is the product order on
the orthant. The total bits is the \(L^1\) summary of the interior
coordinates.

The level curve has a velocity

\[
\Delta\mathcal B_n=\mathcal B_{n+1}-\mathcal B_n.
\]

The velocity is the information gained per level. Its direction distinguishes
the families:

- The branch groups gain class inhomogeneity and extension information.
- The growing-rank family gains class information slowly but keeps a large
  extension coordinate.
- The abelian families stay on the class-uniform face.
- The fiber tower has a large extension coordinate and a small Gibbs
  coordinate.

## Conjectures

1. **Strict information order.** The product order on
   \(\mathcal B_n\) is the correct strict order. \(A\) carries more
   information than \(B\) iff \(A\) dominates \(B\) in all four components.
2. **Branch dominance.** A branch group with a nontrivial level kernel
   dominates a finite automaton of comparable level in total bits, because
   the extension information and the class negentropy are both positive.
3. **Class-poor compensation.** A class-poor family can have a total bits
   comparable to a class-rich family through the extension coordinate. The
   growing rank and the fiber tower are the candidates.
4. **Abelian minimality.** The abelian face is minimal in the strict order:
   \(D_{\mathrm{cl}}=0\) and \(I_{\mathrm{ext}}=0\).
5. **Velocity law.** The direction of \(\Delta\mathcal B_n\) is a family
   invariant. The branch groups move along the extension and class directions.
   The growing rank moves along the extension direction with a small class
   velocity.

## What is still missing

- The Rényi-2 cloud coordinate and the Rényi-2 submersion path. The Shannon
  coordinate is ill-conditioned.
- The Aleshin automaton and the A4 to A7 towers in the bits table. The
  Aleshin group is free-like and tests the abelian and branch extremes.
- The Bishop-Schesler group at level 3 and beyond.
- More branch groups, to balance the 65 automata.
- The full cocycle distribution for the campaign families, to replace the
  action defect with the cocycle entropy in the extension component.

## Queries

```sql
select * from v_campaign_bits limit 20;
select * from v_campaign_negentropy limit 20;
select tier_label, avg(total_bits), avg(class_negentropy), avg(extension_information)
from campaign_bits where total_bits is not null group by tier_label;
```
