> Layout note: this file lives in `results/atlas/information/notes`. The scripts are in `../scripts` and the data in `../data`.

# Theory notes: the three-axis information geometry of self-similar groups

Status: working notes for the computational paper and the geometric-information
programme. These notes record the definitions, the formal claims, the
conjectures, the empirical findings, and the atlas tables. They are not a
polished paper.

## 1. Purpose

The programme has two goals.

1. Give a quantitative information theory of self-similar groups based on
   computable level-wise invariants.
2. Use that theory to separate groups and to make statements about class
   growth, extension structure, and spectral geometry.

The five finite constructions of Papers A and B are the measurement devices.
The theory has three distinct axes. They are not statistically independent:
on the balanced stratified sample the alpha-q correlation is 0.53. Level
growth and orbital rank are derived observables.

## 2. The three axes

Let \(G\le\operatorname{Aut}(X^*)\) be a self-similar group with level
quotients \(G_n=G/\operatorname{Stab}_G(n)\), level kernels
\(K_n=\ker(G_n\to G_{n-1})\), and \(|G_n|=N_n\).

### 2.1 Cloud axis

The cloud coordinate is the class exponent

\[
\alpha_n=\frac{\log k(G_n)}{\log|G_n|}.
\]

The exact anchor is the centralizer kernel

\[
d_H(\kappa_g,\kappa_h)^2
=2-2\,\frac{|C_{G_n}(g^{-1}h)|}{|G_n|}.
\]

The class distribution is \(p_C=|C|/|G_n|\). The class entropy is

\[
H_{\mathrm{cl}}(G_n)=-\sum_C p_C\log_2 p_C.
\]

The class exponent and the class entropy are both computable from the
centralizer spectrum. The class exponent is the primary cloud coordinate.
\(\alpha_n=1\) iff \(G_n\) is abelian. The quantity \(1-\alpha_n\) is an
abelian defect.

### 2.2 Extension axis

The level kernel gives an extension

\[
1\to K_n\to G_n\to G_{n-1}\to 1.
\]

Let \(A_n^{\mathrm{out}}\le\operatorname{Out}(K_n)\) be the image of the outer action of
\(G_{n-1}\) on \(K_n\). The action defect is

\[
I_\alpha(n)=\log_2|A_n^{\mathrm{out}}|.
\]

The action is only defined modulo the inner automorphisms of \(K_n\), so the
outer quotient is the intrinsic object. The full image in
\(\operatorname{Aut}(K_n)\) has order

\[
|\operatorname{Inn}(K_n)|\,|A_n^{\mathrm{out}}|
=\frac{|K_n|}{|Z(K_n)|}\,2^{I_\alpha(n)} .
\]

For abelian kernels the two images agree and this factor is one. The
extension coordinate is

\[
\iota_n=\frac{I_\alpha(n)}{\log_2|G_n|}.
\]

Because \(I_\alpha(n)=\log_2|G_{n-1}|-\log_2|C_{G_{n-1}}(K_n)|\) for the
outer action,

\[
\iota_n
=1-\frac{\log_2|C_{G_{n-1}}(K_n)|}{\log_2|G_{n-1}|}.
\]

So \(\iota_n\) is the normalized outer centralizer defect of the kernel.
\(\iota_n=0\) iff the outer action is trivial. \(\iota_n=1\) iff the outer
action is faithful.

The raw lift-dependent defect is stored separately as
`extension_Ialpha_full`. It can exceed \(\log_2|G_{n-1}|\) when inner
automorphisms enter, as for the Hanoi level-2 kernel. The extension
coordinate uses the outer defect throughout.

The cocycle defect \(I_c(n)\) is the logarithm of the minimum number of
distinct cocycle values over normalized sections. It is exact for small
kernels and out of reach at depth. The action defect is the usable extension
coordinate at scale.

### 2.3 Gibbs axis

Let \(S\) be a finite generating set and \(\theta\in\Delta_S\). The
symmetrized Laplacian is

\[
L_n(\theta)=I-\frac12\sum_{s\in S}\theta_s(A_s+A_s^T),
\]

where \(A_s\) is the permutation matrix of \(s\) on \(X^n\). The Gibbs state
is

\[
\rho_n(\theta)=\frac{e^{-L_n(\theta)}}{\operatorname{tr}e^{-L_n(\theta)}}.
\]

The Gibbs coordinate is the heat capacity at uniform weights,

\[
q_n=F_n''(0)=\frac{\operatorname{tr}L_n^2}{N_n}
-\left(\frac{\operatorname{tr}L_n}{N_n}\right)^2.
\]

The heat capacity is the variance of the spectral measure of \(L_n\). It is
in \([0,1]\). The Gibbs relative entropy is

\[
H_n(\theta)=\frac{1}{\ln2}
D_{\mathrm{rel}}\bigl(\rho_n(\theta)\,\|\,\rho_n(\theta_{\mathrm{unif}})\bigr).
\]

The exact second moment \(m_2(n)=\operatorname{tr}L_n^2/N_n\) is the
spectral anchor. For the standard towers,

\[
m_2^{\mathrm{Grig}}(n)=\frac78-\frac{3}{2^{n+1}},
\qquad
m_2^{\mathrm{Basil}}(n)=\frac{29}{32}.
\]

The heat capacity separates the two towers: \(5/16\) against \(11/32\).

## 3. The information profile and the index

The normalized profile at level \(n\) is

\[
\mathcal P_n=(\alpha_n,\iota_n,q_n)\in[0,1]^3.
\]

The information index is the Euclidean norm

\[
\mathcal G_n=\|\mathcal P_n\|_2
=\sqrt{\alpha_n^2+\iota_n^2+q_n^2}.
\]

The information volume is

\[
\mathcal V_n=\alpha_n\iota_n q_n.
\]

The information balance is the entropy of the normalized profile

\[
\mathcal B_n=-\sum_{i=1}^3 \pi_i\log_2\pi_i,
\qquad
\pi_i=\frac{(\mathcal P_n)_i}{\alpha_n+\iota_n+q_n}.
\]

The rigorous classification is the partial order

\[
G\preceq H
\Longleftrightarrow
\alpha(G)\le\alpha(H),\quad
\iota(G)\le\iota(H),\quad
q(G)\le q(H).
\]

The index is a magnitude. The partial order is the classification. The level
curve \(n\mapsto\mathcal P_n\) is the object.

## 4. Fisher geometry

The Euclidean norm is a coordinate magnitude, not a Fisher norm. The
information-geometric object is a curve in a statistical manifold.

### 4.1 The intrinsic product manifold

The three axes have three statistical models.

- Cloud: the simplex of class distributions \(p_C\), with the Fisher metric
  \(g_{ij}=\delta_{ij}/p_i\).
- Extension: the simplex of cocycle value distributions over normalized
  sections, with the simplex Fisher metric.
- Gibbs: the manifold of Gibbs states \(\rho_n(\theta)\), with the
  Kubo-Mori metric
  \[
  g_{ij}^{\mathrm{Gibbs}}(\theta)
  =\operatorname{Cov}_{\rho(\theta)}(\partial_i L,\partial_j L).
  \]

The product metric is

\[
g=g^{\mathrm{cl}}\oplus g^{\mathrm{ext}}\oplus g^{\mathrm{Gibbs}}.
\]

If the axes are correlated, the full metric has cross terms. The atlas mutual
information shows correlations, so the full metric is not block diagonal.

### 4.2 The Gaussian approximation

For a first computable version, embed the profile in the Gaussian statistical
manifold with mean \(\mu\) and covariance \(\Sigma\) estimated from the atlas.
The Fisher metric is \(g=\Sigma^{-1}\). The level curve is a polyline. Its
Fisher length is

\[
L_F(G)=\sum_n\sqrt{\Delta\mathcal P_n^T\,\Sigma^{-1}\,\Delta\mathcal P_n}.
\]

The diagonal version uses \(\operatorname{diag}(\Sigma)^{-1}\) and is more
stable for a small sample. The Euclidean length is the flat reference.

This is an actual Riemannian path in the Gaussian manifold. It is not yet the
intrinsic product manifold. The next theoretical step is to replace the
Gaussian metric with the intrinsic product metric.

### 4.3 The path data

The atlas stores the following.

| table | contents |
|---|---|
| `fisher_path` | total and per-step lengths for each family |
| `fisher_path_points` | the profile \((\alpha,\iota,q)\) at every level |
| `fisher_metric` | mean, covariance, diagonal, reference count |
| `v_fisher_path`, `v_fisher_path_points`, `v_fisher_metric` | query views |

## 5. Formal bounds and conjectures

### 5.1 Projection bound (theorem)

For any extension \(1\to K\to E\to Q\to1\),

\[
k(Q)\le k(E)\le |K|\,k(Q).
\]

The lower bound holds because every class of \(Q\) lifts to at least one class
of \(E\). The upper bound holds because each class of \(Q\) has at most
\(|K|\) classes above it.

In the tower,

\[
\frac{\log k(G_{n-1})}{\log|G_n|}
\le\alpha_n\le
\frac{\log k(G_{n-1})+\log|K_n|}{\log|G_n|}.
\]

This is proved.

### 5.2 Extension-class bound (theorem and counterexample)

**Orbit-count lemma.** Let \(1\to K\to E\to Q\to1\) be a finite extension and
let \(A\le\operatorname{Aut}(K)\) be the image of \(E\) under conjugation. Fix
a conjugacy class \(C\) of \(Q\) and a lift \(x\in E\) of its representative.
Put
\[
S_C=\{e\in E:\pi(e)\in C_Q(\pi(x))\}.
\]
The classes of \(E\) over \(C\) are the orbits of \(S_C\) acting on the coset
\(xK\) by conjugation. Under the identification \(xk\leftrightarrow k\) this
is the affine action
\[
e\cdot k=\alpha_x(e)\,(e k e^{-1}),\qquad
\alpha_x(e)=x^{-1}exe^{-1}\in K .
\]
Therefore
\[
k(E)=\sum_{C\in\operatorname{Cl}(Q)}n_C,
\]
where \(n_C\) is the number of orbits of this affine action.

For the identity class, \(x=1\), the action is plain conjugation and the
orbits are the orbits of \(A\) on \(K\). Hence
\[
n_1=\#\{\text{orbits of }A\text{ on }K\}\ge\left\lceil\frac{|K|}{|A|}\right\rceil .
\]
Every other class contributes at least one orbit, so
\[
k(E)\ \ge\ \left\lceil\frac{|K|}{|A|}\right\rceil+k(Q)-1 .
\]

**The conjectured bound is false.** Take the dihedral group \(D_{10}\), with
\(K=C_5\), \(Q=C_2\) and \(|A|=2\). Then \(k(E)=4\), while
\[
k(Q)\,\frac{k(K)}{|A|}=2\cdot\frac{5}{2}=5 .
\]
The same failure occurs for every dihedral group \(D_{2p}\) with an odd prime
\(p\ge 5\), where \(k(D_{2p})=(p+3)/2\) and
\(k(C_2)k(C_p)/2=p\). The error in the original proof idea is that the action
image can fuse classes inside the identity fiber while every other quotient
class contributes only one class. The class count is additive over quotient
classes, not multiplicative.

A sharper sufficient condition follows from the correction: the original
bound holds whenever \(|K|\le |A|\), since then
\[
\left\lceil\frac{|K|}{|A|}\right\rceil+k(Q)-1\ \ge\ k(Q)\,\frac{k(K)}{|A|} .
\]
It also holds when \(k(Q)=1\).

**Sharpness.** The corrected bound is an equality for every \(D_{2p}\), for
the Heisenberg group of order \(p^3\), and for \(D_8\) and \(Q_8\) over their
central \(C_2\). It was checked on every extension pair from groups of order at most 64,
with no failure (`extension_bound` table).

**Tower form.** The full action image on \(K_n\) has order
\((|K_n|/|Z(K_n)|)2^{I_\alpha(n)}\), with \(I_\alpha(n)\) the outer defect of
section 2.2. Therefore
\[
\alpha_n\ \ge\
\frac{\log_2\left(\left\lceil
|Z(K_n)|/2^{I_\alpha(n)}\right\rceil+k(G_{n-1})-1\right)}{\log_2|G_n|}.
\]
For abelian kernels this reduces to the form with \(|K_n|\) in place of
\(|Z(K_n)|\). For the atlas towers the right side is smaller than the
observed \(\alpha_n\), so this bound is not the mechanism behind the class
growth. It is a genuine lower bound, and it shows that the extension
coordinate enters
the cloud exponent only through the crude ratio between the kernel and its
full action image, \(|Z(K_n)|/2^{I_\alpha(n)}\).

Status: theorem (corrected orbit-count bound) and counterexample (original
conjecture).

### 5.3 Cloud-Gibbs domination (conjecture)

\[
q_n\le\alpha_n.
\]

Status: empirical. The largest observed ratio is Hanoi at \(0.79\).
Grigorchuk is \(0.74\), Basilica \(0.69\), growing rank \(0.53\),
A4 \(0.06\). A proof would need a spectral interpretation of the class
exponent. A counterexample would also be valuable.

If true,

\[
\mathcal G_n\le\sqrt{1+2\alpha_n^2},
\]

so class-poor towers cannot have an arbitrarily large index from the Gibbs
axis alone. They must use the extension axis.

### 5.4 Information conservation (conjecture)

If \(\alpha_n\to0\), then \(\iota_n+q_n\) cannot tend to zero if
\(\mathcal G_n\) stays bounded away from zero. Class-poorness forces the
information into the extension or Gibbs axes.

Status: empirical. The growing-rank family is the proof of concept:
\(\alpha_{20}=0.134\), \(q_{20}=0.071\), but \(\iota_{20}=0.341\), so
\(\mathcal G_{20}=0.374\). The A4 tower is the opposite: \(\alpha=0.287\),
\(\iota\approx0\), \(q=0.018\), so its index is dominated by class
information.

## 6. Empirical findings

### 6.1 The profile table

Deepest level with all three coordinates:

| family | level | \(\alpha\) | \(\iota\) | \(q\) | \(\mathcal G\) |
|---|---:|---:|---:|---:|---:|
| A7 tower | 3 | 0.139 | \(\approx0\) | 0.044 | 0.146 |
| A6 tower | 3 | 0.164 | \(\approx0\) | 0.040 | 0.169 |
| A5 tower | 3 | 0.197 | \(\approx0\) | 0.015 | 0.198 |
| A4 tower | 3 | 0.287 | \(\approx0\) | 0.018 | 0.287 |
| growing rank \(A_5\wr S_{20}\) | 20 | 0.134 | 0.341 | 0.071 | 0.374 |
| Hanoi | 2 | 0.408 | 0.277 | 0.321 | 0.588 |
| FG | 3 | 0.467 | 0.400 | 0.242 | 0.661 |
| GS3 | 3 | 0.530 | 0.429 | 0.261 | 0.730 |
| Grigorchuk | 5 | 0.422 | 0.545 | 0.312 | 0.757 |
| Basilica | 4 | 0.500 | 0.500 | 0.344 | 0.786 |

The A4 to A7 extension coordinate is not exactly zero. By the wreath formula,
\(I_\alpha(n)=\log_2|G_{n-1}|\), while
\(\log_2|G_n|\sim|G_{n-1}|\log_2|A|\). The ratio is \(O(1/|G_{n-1}|)\),
effectively zero.

### 6.2 Fisher path lengths

| family | steps | total Euclidean | Fisher per step |
|---|---:|---:|---:|
| GS3 | 1 | 0.219 | 1.574 |
| FG | 1 | 0.234 | 1.542 |
| Basilica | 2 | 0.358 | 1.271 |
| Grigorchuk | 3 | 0.469 | 1.050 |
| growing rank \(A_5\wr S_{20}\) | 18 | 0.442 | 0.202 |
| Hanoi | 1 | 0.000 | 0.000 |

The branch groups move fast in the manifold. The growing-rank family moves
slowly per level but for 18 steps, so its total Fisher length is the largest,
3.63 against 3.15 for Grigorchuk. This is a fast-branch versus slow-growing
distinction.

### 6.3 Growing-rank power laws

For the fixed four-generator family \(A_5\wr S_n\), \(n=2,\dots,20\):

\[
\alpha(n)\sim0.471\,n^{-0.413},\qquad R^2=0.996,
\]
\[
q(n)\sim0.467\,n^{-0.640},\qquad R^2=0.994,
\]
\[
H(n)\sim0.0281\,n^{-0.713},\qquad R^2=0.944.
\]

The extension coordinate

\[
\iota(n)=\frac{\log_2 n!}{n\log_2 60+\log_2 n!}
\]

increases to 1. The three axes decay or grow at different rates. This is the
quantitative statement that the axes are not redundant.

### 6.4 The five-site hierarchy

The five finite sites are not five independent invariants.

- Level growth is a theorem-level shadow of the cloud spectrum. The spectrum
  determines the order and the class number.
- Orbital rank is an empirical shadow of extension or Gibbs. There is no
  unique orbital-rank witness in the atlas.
- The fine orbital Betti number `ob1` raises the all-five cover from 27,537
  to 32,337 pairs, but it is presentation-level because it depends on the
  generating tuple.
- The unique information over 100,848 decidable pairs is Gibbs 0.831 bits,
  extension 0.048, orbital 0.012, growth 0.0008, cloud 0.0002.

The distinct triple is cloud, extension, Gibbs. They are separate
invariants, but the balanced sample shows they are statistically coupled.
Growth and orbital are derived observables.

### 6.5 The class-rich hubs

The top all-five presentations are class-rich finite or slowly growing
automata, not class-poor towers. The champions stabilize at order 512 with
32 classes. \(a3\_7797be5f77\) has \(k_n=6+2^{n-2}\) and
\(|G_n|=2^{n+1}\), so \(\alpha_n\to1\). \(a4b\_742f520864\) has exponent
rising to 0.875 at level 10. The all-five cover is a fingerprint-richness
phenomenon, not a class-poorness phenomenon.

### 6.6 The extension split threshold

The action defect grows linearly:

| tower | m=2 | m=3 | m=4 | m=5 |
|---|---:|---:|---:|---:|
| Grigorchuk | 1 | 3 | 7 | 12 |
| Basilica | 1 | 3 | 6 | 12 |

Grigorchuk splits at levels 2 and 3 and stops splitting at level 4.
Basilica splits at level 2 and stops at level 3. The cocycle defect is out of
reach after the threshold.

## 7. The atlas

### 7.1 Rebuild

```bash
python3 scripts/build_all.py
```

This rebuilds `data/atlas_info.sqlite` and `data/atlas_extended.sqlite` from
the cached logs in a few seconds. It does not rerun GAP.

### 7.2 Query

```sql
select * from v_tree_axis;
select * from v_growing_rank_axis;
select * from v_fisher_path;
select * from v_fisher_path_points;
select * from v_fisher_metric;
select * from v_computation_log;
```

### 7.3 Tables

| layer | table |
|---|---|
| information level | `information_level` |
| site information | `site_information` |
| fine orbital | `orbital_fine`, `pair_fine`, `pattern_fine` |
| extension action | `extension_action`, `extension_families` |
| extension cocycle | `extension_level` |
| section prefix | `section_profile_prefix` |
| residual loss | `residual_loss`, `residual_loss_families` |
| deep hubs | `deep_hubs` |
| Gibbs entropy | `gibbs_entropy`, `spectral_eigenvalues` |
| three-axis profile | `tree_axis` |
| growing rank | `growing_rank_axis` |
| Fisher path | `fisher_path`, `fisher_path_points`, `fisher_metric` |
| orbital complex | `orbital_complex` |
| computation registry | `computation_log` |

## 8. Open problems

1. Sharpen the corrected orbit-count bound with the affine orbit count of
   the section cocycle. The original extension-class bound is false, with
   \(D_{10}\) as the smallest counterexample.
2. Prove or disprove \(q_n\le\alpha_n\).
3. Replace the Gaussian Fisher metric with the intrinsic product Fisher
   metric.
4. Prove the observed convergence of the diagonal restriction of the Gibbs
   state to the Bernoulli KMS state. The numerical decay is clean but not a
   theorem.
5. Compute the extension axis for the A4 to A7 towers and the Mealy automata.
6. Extend the growing-rank family to larger \(n\) to confirm the power laws.
7. Compute the Fisher path for more families and with a larger reference
   sample.
8. Determine whether the fast-branch versus slow-growing distinction is
   stable and whether it predicts class growth.
9. Turn the level-kernel dictionary \(K_n=\bigcap_{|v|=n}G_v\) into a map on
   the Miller-Steinberg exact sequence.
10. Prove that the extension class is invisible to K-theory in general, not
    only for the \(C_4\) and \(V_4\) example.

## 9. Status ledger

| claim | status |
|---|---|
| Centralizer kernel | theorem |
| Residual loss | theorem |
| Exact second moment | theorem |
| Heat capacity separation | theorem |
| Projection bound | theorem |
| Level growth is a shadow of cloud | theorem |
| Orbital rank is a shadow of extension or Gibbs | empirical |
| Independent axes are cloud, extension, Gibbs | empirical |
| Extension-class bound | counterexample and corrected theorem |
| Orbit-count bound | theorem, checked on the small-group atlas to order 64 |
| Cloud-Gibbs domination | conjecture |
| Information conservation | conjecture |
| Growing-rank power laws | empirical fit |
| Fast-branch versus slow-growing | empirical, small sample |
| Gibbs coordinate generating-set-independent | canonical color-layer version, action-level |
| Grigorchuk diagonal Gibbs versus Bernoulli KMS | computed, levels 1 to 10 |
| Cloud axis is C*-algebraic | theorem at each finite level |
| Extension axis is C*-algebraic | false, \(C_4\) versus \(V_4\) |
| Gibbs axis is C*-algebraic | false, action-theoretic |
| Grigorchuk groupoid homology and K-theory | computed by Miller-Steinberg |
| Alternating tower level-2 spectra | A4, A5, A6 computed, A7 boundary |
| Balanced stratified sample | 24 infinite families against 13 automata |
| Alpha-iota correlation | not universal, 0.04 balanced, stratum-dependent |
| Gibbs-alpha correlation | 0.53 balanced, axes not independent |

## 10. Relation to the papers

Paper A gives the finite constructions and the exact certificates.
Paper B gives the level-wise transport, the information content, and the
spectral anchor.
Paper C, the computational paper, gives the algorithms, the package, the
atlas, the information calculations, and the three-axis theory.

The theory notes are the bridge between Paper B and Paper C. The exact
identities are the foundation. The three-axis profile is the empirical
architecture. The Fisher geometry is the programme.

## 11. Canonical Gibbs coordinate

The generating-set Laplacian is presentation-level. The canonical replacement is
the color-layer Laplacian. For each centralizer size \(c\) appearing in the
orbital coloring of \(G_n\curvearrowright X^n\), let \(A_c\) be the adjacency
matrix of unordered pairs whose color set contains \(c\). Let

\[
L_c=I-D_c^{-1/2}A_cD_c^{-1/2}.
\]

The canonical heat capacity is the dimension-weighted average of the layer
variances,

\[
q_n^{\mathrm{can}}
=\frac{1}{\sum_c N}\sum_c N\,\operatorname{Var}\bigl(\operatorname{spec}L_c\bigr).
\]

The construction uses all group elements and the centralizer-size coloring. It
does not use a generating set. Therefore it is invariant under changing the
generating set of the action. This is the invariance proposition for the Gibbs
axis.

The table `canonical_gibbs` stores the canonical values. The columns are
`q_canonical` (the union-weight scalarization), `q_layers_mean` (the canonical
color-layer value), `q_generating_set`, the number of colors, and the mean
layer gap.

Values at the computed levels:

| family | levels | \(q^{\mathrm{can}}\) | \(q^{\mathrm{gen}}\) |
|---|---|---|---|
| Grigorchuk | 2,3,4 | 0.667, 0.545, 0.447 | 0.250, 0.297, 0.309 |
| Basilica | 2,3,4 | 0.667, 0.619, 0.439 | 0.438, 0.375, 0.344 |
| FG | 2,3 | 0.389, 0.293 | 0.222, 0.242 |
| GS3 | 2,3 | 0.313, 0.336 | 0.264, 0.261 |
| Hanoi | 2 | 0.302 | 0.321 |
| fiber tower | 3 | 0.063 | 0.141 |

The canonical and generating-set values differ, sometimes by a factor of two.
The presentation-level heat capacity is not a group invariant. The canonical
color-layer value is the one to use in the Gibbs axis. The fiber tower has the
smallest canonical Gibbs value, consistent with its low generating-set value.

The canonical coordinate satisfies the first critique ledger item B1.2. The
remaining gap is the action-level versus group-level scope: the color-layer
Laplacian is an invariant of the level action, not of the abstract group alone.
For a self-similar group with a fixed level action, it is canonical.


## 12. Operator-algebraic bridge

### 12.1 The KMS and Bernoulli states

Nekrashevych's Cuntz-Pimsner algebra \(\mathcal O_{(G,X)}\) carries the gauge
dynamics. Laca, Raeburn, Ramagge and Whittaker prove that the critical inverse
temperature is \(\beta_c=\log|X|\), that there are no KMS states below it, and
that at and above it the KMS states are controlled by traces on \(C^*(G)\).
For contracting actions, including the Grigorchuk and Basilica actions, there
is a unique critical KMS state. Yoshida identifies it with the Bernoulli state
under a genericity hypothesis that contractivity supplies. For the Grigorchuk
group the GNS von Neumann algebra is an AFD factor of type \(\mathrm{III}_{1/2}\).

The Laplacian Gibbs state \(\rho_n(\theta)\) is a state on the matrix algebra
of level \(n\), not a state on \(\mathcal O_{(G,X)}\). The KMS state restricts
to a probability measure on \(X^n\), so the correct comparison is the position
diagonal of \(\rho_n(\theta)\).

For the Grigorchuk group the diagonal deviation from the Bernoulli measure
falls by roughly one half at each level:

| \(n\) | vertices | \(D(p_0\|\mu_n)\) | \(D(p_\theta\|\mu_n)\) | Gibbs bits |
|---:|---:|---:|---:|---:|
| 2 | 4 | 0.024566 | 0.011885 | 0.048359 |
| 4 | 16 | 0.013402 | 0.006481 | 0.054851 |
| 6 | 64 | 0.003929 | 0.001882 | 0.056236 |
| 8 | 256 | 0.001021 | 0.000488 | 0.056558 |
| 10 | 1024 | 0.000258 | 0.000123 | 0.056637 |

Here \(p_0\) is the uniform-weight diagonal, \(p_\theta\) the skew-weight
diagonal, and \(\mu_n\) the Bernoulli measure at level \(n\). The diagonal
shadow of the Gibbs state approaches the Bernoulli KMS state.

The last column is the density-matrix relative entropy between the skew and
uniform Gibbs states. It is the Gibbs component of the strict bits vector. It
measures a finite-level deformation inside the matrix algebra and does not
decay. It is not the distance to the KMS state.

### 12.2 Which axes are C*-algebraic

The cloud axis is C*-algebraic at each finite level. For a finite group
\(C^*(G_n)\cong\bigoplus_\pi M_{d_\pi}(\mathbb C)\), and the centralizer size
of the class dual to \(\pi\) is \(|G_n|/d_\pi^2\). The centralizer spectrum and
the class distribution are read from the finite-dimensional algebra.

The extension axis is not C*-algebraic. \(C_4\) and \(V_4\) have the same
C*-algebra \(C^4\) and identical cloud data, but the extension
\(1\to C_2\to G\to C_2\to1\) is nonsplit for \(C_4\) and split for \(V_4\).
The cocycle defect is 2 and 1 respectively.

The Gibbs axis is action-theoretic. It depends on the generating set and the
level action. Its diagonal limit is the KMS/Bernoulli state, but the heat
capacity and the Gibbs bits are not invariants of \(C^*(G)\).

The strict bits order is therefore a finite-level action-theoretic order, not
a C*-algebraic invariant.

### 12.3 Miller-Steinberg homology and the level kernels

Miller and Steinberg prove long exact sequences for the homology of
Nekrashevych's groupoid and the K-theory of \(\mathcal O_{(G,X)}\). The maps
are

\[
\Phi_n=\sum_{x\in T} H_n(\sigma_x)\circ\operatorname{tr}^{G}_{G_x},
\]

with the analogous formula in K-theory. For the Grigorchuk group \(H_0=0\),

\[
H_n(\mathscr G)=
\begin{cases}
(\mathbb Z/2)^{n/3+1}, & n\equiv0\pmod3,\ n\ge1,\\
(\mathbb Z/2)^{(n-1)/3}, & n\equiv1\pmod3,\\
(\mathbb Z/2)^{(n+1)/3}, & n\equiv2\pmod3,
\end{cases}
\]

and \(K_0(\mathcal O)\cong K_1(\mathcal O)\cong\mathbb Z\).

The level-kernel dictionary connects this sequence to the extension site. For
\(v\in X^n\) let \(G_v\) be the setwise stabilizer and
\(\sigma_v:G_v\to G\), \(g\mapsto g|_v\), the virtual endomorphism. Then

\[
K_n=\bigcap_{|v|=n}G_v,
\]

the intersection of the domains of the virtual endomorphisms. For a
level-transitive action \([G:G_v]=|X|^n\). The Grigorchuk action is
level-transitive at the computed levels 1 to 6, so the transfer indices are
\(2^n\). These are the finite-index inclusions used by the Miller-Steinberg
transfer maps and their iterates.

The extension class is invisible to K-theory. \(C_4\) and \(V_4\) both have
\(K_0=\mathbb Z^4\), but different extension classes. This is why the
extension coordinate is combinatorial rather than K-theoretic.

The tables are `kms_comparison`, `operator_invariants`, `groupoid_homology`,
`level_transitivity` and `cstar_extension_example`. The report is
`data/OPERATOR_BRIDGE.md`. This satisfies ledger items O3.1, O3.2 and O3.3.
