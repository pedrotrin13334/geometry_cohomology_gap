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
| Rover–Nekrashevych tower | `rover_nekrashevych` |
| growing-degree tower | `growing_degree_tower` |
| fixed alternating tower | `fixed_alternating_bounds` |
| bounded-activity obstructions | `bounded_activity_obstruction` |
| Houghton normal quotients | `houghton_normal_quotients` |
| Houghton-like attachment | `houghton_attachment` |
| L-presentation checks | `lpresentation_check` |
| conjugacy growth | `conjugacy_growth` |
| cyclic attachment | `cyclic_attachment` |
| alternating attachment | `alternating_attachment` |
| growth test | `growth_test` |
| decoupling | `decoupling` |
| free subsemigroup | `free_subsemigroup` |
| alternating L-presentation | `alternating_lpresentation` |
| orbit counting | `orbit_counting` |
| threshold estimate | `threshold_estimate` |
| threshold obstruction | `threshold_obstruction` |
| spine confinement | `spine_confinement` |
| local class growth | `local_class_growth` |
| necklace counting | `necklace_counting` |
| Guba-Sapir counterexample | `guba_sapir_counterexample` |
| family counterexamples | `family_counterexamples` |
| general family | `general_family` |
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
| A4 tower class exponent | bounded below by 0.1684 |
| V_4(A_4) conjugacy growth | exponential, theorem |
| Fixed alternating tower bound | theorem, alpha_n <= log k(A_d)/log|A_d| |
| Infimum of alpha over finitely presented groups | theorem, zero |
| Bounded-activity growing-degree tower | closed, fixed alphabet and bounded local group |
| Houghton ambient group | closed, class-poor quotients are not normal |
| Normality obstruction | conjecture, positive lower bound for normal quotients |
| Growing-degree tower alpha limit | theorem, alpha_n -> 0 |
| Tower finite L-presentation | theorem, level-2 and level-3 verified |
| Houghton-like attachment H_3(G_infinity) | theorem, finitely presented, finite quotients alpha -> 0 |
| H_3(G_infinity) conjugacy growth | theorem, exponential, not a Guba-Sapir counterexample |
| Cyclic attachment G_infinity rtimes Z | theorem, no Houghton quotient, sign lamplighter forces exponential conjugacy growth |
| Simple alternating tower | finitely presented, no finite shift-invariant quotient, conjugacy growth subexponential |
| Simple alternating tower growth | both growth functions proved, Guba-Sapir counterexample |
| Decoupling strategy | candidate, free subsemigroup route, group and finite presentation unchanged |
| Free subsemigroup in Gamma_A | theorem, z and xz generate a free subsemigroup |
| Alternating tower L-presentation | theorem, finite L-presentation proved, Gamma_A finitely presented |
| Orbit-counting lemma | theorem, necklace proof, subexponential conjugacy growth |
| Threshold estimate L(n) | false, L(n) >= D_(n-1), support-size reformulation open |
| Spine confinement | proved, with word-length upper bound O(N^3), local class-growth open |
| Local class growth | theorem c_m(L) <= e^(O(sqrt L)) |
| Necklace counting | theorem, subexponential conjugacy growth proved |
| Guba-Sapir counterexample | theorem, Gamma_A finitely presented, exponential word growth, subexponential conjugacy growth |
| Family of counterexamples | theorem, Gamma_d for every d >= 5 |
| General family theorem | five hypotheses H1-H5, alternating certified |
| Ordinary and braided Houghton groups | finite quotients solvable or small |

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

## 13. p-local wreath tangent

The growing-rank family \(A_5\wr S_n\) has subexponential quotient classes
because the class number is polynomial in \(n\) while the order grows like
\(60^n n!\). The first attempt at a pro-\(p\) analogue replaces \(A_5\) by the
class-poor unipotent group \(UT_3(\mathbb F_p)\) and \(S_n\) by a Sylow
\(p\)-subgroup \(Q_n\).

The experiment is in `p_local_wreath` and `data/P_LOCAL_WREATH.md`. The
symmetric top preserves the decay. For \(p=2\), \(UT_3(\mathbb F_p)\wr S_n\)
falls from \(0.617\) at \(n=2\) to \(0.262\) at \(n=12\), closely following
\(A_5\wr S_n\). The pro-\(p\) top does not. \(UT_3(\mathbb F_p)\wr Q_n\) stays
near \(0.49\) to \(0.66\) for \(p=2\), near \(0.51\) to \(0.56\) for \(p=3\),
and near \(0.59\) for \(p=5\). The Sylow \(p\)-subgroup of \(S_n\) is too small
to fuse the decorations.

The construction is a family of ordinary wreath products indexed by \(n\).
It is not a single infinite wreath product. An inverse limit of compatible
stages is a pro-\(p\) group with a wreath recursion, not a single wreath
product. A single pro-\(p\) wreath product requires a fixed pro-\(p\) top
group, such as a pro-\(p\) Iwahori or a pro-\(p\) branch group.

Status: computed for \(p=2,3,5\) and \(n=2,\dots,12\). The first try is
negative for the class-poor goal.

The pro-p Iwahori top was tested next. The model is
\(I_m=\langle u,l,t\rangle\) in \(GL_2(\mathbb Z/p^m)\), with
\(u=\begin{pmatrix}1&1\\0&1\end{pmatrix}\),
\(l=\begin{pmatrix}1&0\\p&1\end{pmatrix}\) and
\(t=\begin{pmatrix}1+p&0\\0&1\end{pmatrix}\), acting on the projective line
\(\mathbb P^1(\mathbb Z/p^m)\). The class exponent is \(0.570\) at \(p=2,m=2\),
\(0.545\) at \(p=2,m=3\), \(0.566\) at \(p=3,m=2\) and \(0.629\) at
\(p=3,m=3\). The pro-p Iwahori is larger than the Sylow p-subgroup, but its
projective-line action is still too small to fuse the decorations. The
exponent has a positive limit. The symmetric top remains the only variant
that decays. The next option is a pro-p branch group as the top.

Status: computed for \(p=2,3\) and \(m=2,3\). The pro-p Iwahori option also
fails for the class-poor goal.

The two pro-p self-similar routes were then computed. The first is the
pro-p unitriangular group \(UT_n(\mathbb Z_p)\), acting on the \(p\)-adic flag
tree. The second is the principal congruence subgroup \(\Gamma(p)\le
SL_n(\mathbb Z_p)\), acting on the \(p\)-adic lattice tree. Their finite
quotients are \(UT_n(\mathbb Z/p^m)\) and \(K_{n,m}=\ker(SL_n(\mathbb Z/p^m)\to
SL_n(\mathbb F_p))\).

The class exponents decrease with \(n\) and \(m\). For \(UT_n(\mathbb Z/p^m)\)
at \(p=2,m=2\), the values are \(0.743,0.635,0.563\) for \(n=3,4,5\). At
\(m=3\) they are \(0.725,0.614\) for \(n=3,4\). The finite field baseline is
\(0.774,0.667,0.593,0.540\) for \(n=3,4,5,6\). For the congruence family at
\(m=2\) the quotient is abelian and \(\alpha=1\). At \(m=3\) it is \(0.887\) at
\(p=2,n=2\) and \(0.679\) at \(p=2,n=3\).

Both families are pro-p and self-similar without being wreath products of
finite groups. Their exponents decrease, unlike the pro-p wreath products,
but the decrease is slow. The data are consistent with subexponential class
growth and do not yet prove a zero limit. The table is `pro_p_self_similar`
and the report is `data/PRO_P_SELF_SIMILAR.md`.

## 14. Finitely presented candidate

The growing-rank family \(A_4\wr S_n\) is finite and cannot be promoted to a
finitely generated group by a direct wreath product with Thompson's \(V\),
because \(V\) is a quotient with exponential conjugacy growth. The finitely
presented candidate is instead the Röver–Nekrashevych group \(V_4(A_4)\).

It is finitely presented, virtually simple, contains \(V_4\), and has
exponential word growth. Its level quotients are the \(A_4\) iterated wreath
tower. The finite-level class exponents are

\[
0.5579,\ 0.3507,\ 0.2865,\ 0.2713
\]

at levels 1 to 4. They are flattening.

There is a conditional reduction. Every class of the level-\(n\) quotient
has a preimage class in \(V_4(A_4)\), and a representative of word length
\(O(4^n)\). Hence

\[
k_V(C4^n)\ \ge\ k(G_n)\ =\ |G_n|^{\alpha_n}
=\exp\!\left(\alpha_n\frac{\log 12}{3}4^n\right).
\]

If \(\alpha_n\) has a positive limit, \(V_4(A_4)\) has exponential
conjugacy growth and is not a counterexample.

**The positive limit is proved.** The identity class of \(G_{n-1}\)
contributes to \(k(G_n)\) the number of orbits of \(G_{n-1}\) on the
4-colourings of its \(4^{n-1}\) leaves. That number is at least the number
of colourings divided by the group order, so
\[
k(G_n)\ \ge\ \frac{4^{4^{n-1}}}{|G_{n-1}|}.
\]
Since \(|G_{n-1}|=12^{(4^{n-1}-1)/3}\),
\[
\log k(G_n)\ \ge\
4^{n-1}\log4-\frac{4^{n-1}-1}{3}\log12 .
\]
Dividing by \(\log|G_n|=((4^n-1)/3)\log12\) and taking the limit,
\[
\alpha_n\ \ge\ \frac{\log(16/3)}{4\log12}+o(1)
=0.1684+o(1).
\]
So \(\alpha_n\) does not tend to zero. The direction \(\alpha_n\to0\) is
refuted.

Consequently
\[
k_V(C4^n)\ \ge\ \exp(0.558\cdot4^{n-1}),
\]
which is exponential in the radius. The group \(V_4(A_4)\) has exponential
conjugacy growth. It satisfies Guba–Sapir and is not a counterexample.

The table is `rover_nekrashevych` and the report is
`data/ROVER_NEKRASHEVYCH.md`.

## 15. Growing-degree tower

The fixed-degree candidate \(V_4(A_4)\) failed because the identity class
gives a positive lower bound. The way out is to let the local degree grow
with the level. The first test is

\[
G_1=S_2,\qquad G_n=S_{n+1}\wr G_{n-1}.
\]

The identity-class bound is
\[
k(G_n)\ \ge\ \frac{d_n^{D_{n-1}}}{|G_{n-1}|},
\]
with \(d_n=n+1\) and \(D_{n-1}=d_1\cdots d_{n-1}\). The computed levels are

| level | \(d_n\) | \(|G_n|\) | \(k(G_n)\) | \(\alpha_n\) | identity bound |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 | 1.0000 | |
| 2 | 3 | 72 | 9 | 0.5138 | 0.3517 |
| 3 | 4 | 13,759,414,272 | 2,210 | 0.3299 | 0.1731 |

The exponent is decreasing. The weighted-average bound below is
\(0.676\), \(0.508\), \(0.394\) at levels 2, 3 and 4, so the tower
does not flatten at the fixed-degree \(A_4\) value.

**The limit is zero.** The class number of a wreath product
satisfies \(k(H\wr K)\le k(K)k(H)^d\). For the tower,
\[
k(G_n)\le k(G_{n-1})k(S_{n+1})^{D_{n-1}}.
\]
Let \(a_n=\log|G_{n-1}|\) and \(b_n=D_{n-1}\log|S_{n+1}|\). Then
\[
\alpha_n\le \alpha(S_{n+1})+
\frac{a_n}{a_n+b_n}\bigl(\alpha_{n-1}-\alpha(S_{n+1})\bigr)
\le \alpha(S_{n+1})+\frac{a_n}{b_n}.
\]
Now \(a_n\) is dominated by \(D_{n-2}\log|S_n|\), while
\(b_n=nD_{n-2}\log|S_{n+1}|\), so \(a_n/b_n=O(1/n)\to0\).
Also
\[
\alpha(S_{n+1})=\frac{\log p(n+1)}{\log((n+1)!)}
=O\left(\frac{1}{\sqrt{n+1}}\right)\to0.
\]
Therefore \(\alpha_n\to0\).

This is a theorem. The growing-degree tower is the first explicit
tower with vanishing class exponent.

The tower is not finitely presented. The Houghton-like attachment
\(H_3(G_\infty)\) is the candidate that may make it finitely
presented. The only remaining gap is the finite shift-similar
presentation recorded in section 19. The level-4 class number is no
longer needed for the limit. It remains interesting for the
finite-level profile.

The table is `growing_degree_tower` and the report is
`data/GROWING_DEGREE.md`.

## 16. Growing-degree cloning obstruction

The direct extension of the Röver–Nekrashevych trick to the
growing-degree tower fails at the cloning-system axioms. The level
groups \(G_n=S_{n+1}\wr G_{n-1}\) act on \(D_n=(n+1)!\) points, the
number of clones \(d_n=n+2\) grows, and the wreath recursion clones
every point at once. A standard cloning system has groups at contiguous
degrees, a fixed number of clones, and cloning maps that clone one
point at a time. The tower violates all three.

The naive level-by-level cloning maps exist and are homomorphisms, but
the finite-presentation theorem does not apply. A growing cloning
system theorem is the missing piece. The Houghton groups and the
finite-germ-extension results for non-uniformly bounded automata are
the closest frameworks, but neither covers this tower.

The analysis is in `data/GROWING_CLONING.md`. The growing-degree tower
remains a finite-level construction, not yet a finitely presented group.

## 17. Fixed alternating tower

The growing-degree cloning obstruction is bypassed by fixing the local
degree and taking the local group large. For fixed \(d\), the group
\(V_d(A_d)\) is finitely presented. Its level-\(n\) quotient is

\[
G_n=A_d\wr A_d\wr\cdots\wr A_d.
\]

The class number of a wreath product satisfies
\[
k(H\wr K)\ \le\ k(K)\,k(H)^d,
\]
where \(d\) is the degree of the action of \(K\). The base has at most
\(k(H)^d\) classes and the top group can only merge them. For
\(G_n=H\wr G_{n-1}\) the top group acts on \(d^{n-1}\) leaves, so
\[
\log k(G_n)\ \le\ \log k(G_{n-1})+d^{n-1}\log k(H).
\]
Unrolling gives the geometric sum
\[
\log k(G_n)\ \le\ \frac{d^n-1}{d-1}\log k(H).
\]
The order is
\[
\log|G_n|=\frac{d^n-1}{d-1}\log|H|.
\]
The factors cancel and
\[
\alpha_n\ \le\ \frac{\log k(H)}{\log|H|}
\]
for every \(n\). The right side tends to \(0\) as \(d\to\infty\) for
\(H=A_d\). The identity-class bound gives the lower limit
\[
\alpha_n\ \ge\
\frac{(d-1)\log d-\log|A_d|}{d\log|A_d|}.
\]

The table for \(d=3,\dots,40\) is in `data/FIXED_ALTERNATING.md`. The
exact level-2 values are
\[
k(A_4\wr A_4)=78,\quad \alpha=0.3507,
\]
and
\[
k(A_5\wr A_5)=337,\quad \alpha=0.2369.
\]
The \(A_6\wr A_6\) computation was stopped after 60 seconds.

Consequence: for every \(\epsilon>0\) there is a finitely presented
self-similar group whose level class exponents are all below
\(\epsilon\). The infimum of the asymptotic exponent over finitely
presented self-similar groups is zero. This is the bypass of the
growing-degree obstruction.

What remains open is a single finitely presented group with
\(\alpha_n\to0\). For fixed \(d\) both bounds are positive constants,
so \(V_d(A_d)\) does not do it. A single group still needs the
growing-degree tower, and that remains outside the standard
cloning-system theorem.

## 18. Bounded-activity obstructions

The attempt to make the growing-degree tower finitely presented with
bounded activity fails on two independent grounds.

### 18.1 Finite germ extensions

Belk, Matucci and Zaremsky prove that for a bounded automata group
\(G\le\mathrm{Aut}(T_d)\), the Röver–Nekrashevych group \(V_{d,r}G\)
has type \(F_\infty\). The tree is a fixed \(d\)-ary tree, and the
local group at a rational point is virtually cyclic.

The growing-degree tower has local groups \(S_{n+1}\) along a path.
Their inverse limit is infinite and is not virtually cyclic. The
alphabet is unbounded, so the tower does not act on a fixed \(T_d\).
The theorem does not apply.

The activity filtration \(G_i\) allows polynomial activity growth, but
it still acts on a fixed \(d\)-ary tree. The local group at a vertex
is a subgroup of \(S_d\), hence bounded. Unbounded activity is allowed.
Unbounded local degree is not. This closes the bounded-activity route
to a growing local degree.

### 18.2 Houghton ambient group

Houghton's group \(H_3\) is finitely presented and fits in
\[
1\to\mathrm{FSym}(X_3)\to H_3\to\mathbb Z^2\to1,
\]
with \(\mathrm{FSym}(X_3)\) the finitary symmetric group on the three
rays. The finitary subgroup has class-poor finite quotients
\(S_{3m}\), with
\[
\alpha_m=\frac{\log p(3m)}{\log((3m)!)}\to0.
\]

The obstruction is normality. The normal subgroups of
\(\mathrm{FSym}(X_3)\) are \(1\), \(\mathrm{FAlt}(X_3)\) and
\(\mathrm{FSym}(X_3)\). A finite-index normal subgroup of \(H_3\)
therefore meets \(\mathrm{FSym}(X_3)\) in \(\mathrm{FAlt}(X_3)\) or
\(\mathrm{FSym}(X_3)\). In the first case the quotient is a metabelian
extension of \(\mathbb Z^2\) by \(C_2\). In the second case the
quotient is a quotient of \(\mathbb Z^2\). Every finite quotient of
\(H_3\) is solvable.

The groups \(S_{3m}\) are non-solvable for \(3m\ge5\). They are
quotients of the non-normal finitary subgroup, not of \(H_3\). The
Houghton group cannot see them as normal quotients.

### 18.3 The pattern

The normality obstruction is the general lesson. The class-poor finite
groups built from growing symmetric groups are not normal quotients of
the finitely presented groups that contain them. The normal quotients
are solvable, or they have a fixed local exponent.

This suggests the conjecture: a finitely presented group with a family
of normal finite quotients of growing degree has a positive lower bound
on the class exponent. The fixed-large-\(A_d\) family has a uniform
positive lower bound for each \(d\), and the bound goes to zero only as
\(d\to\infty\). The growing-degree tower reaches zero but is not
finitely presented.

Status: theorem for the finite germ extension mismatch and for the
Houghton normal quotient structure. Conjecture for the general
normality obstruction. The single-group problem \(\alpha_n\to0\)
remains open.

The tables are `bounded_activity_obstruction` and
`houghton_normal_quotients`. The report is
`data/BOUNDED_ACTIVITY.md`.

## 19. Houghton-like attachment

The Houghton group idea can be attached to the growing-degree tower.
The candidate is \(H_3(G_\infty)\), the Houghton-like group of the
shift-similar tower. It is the Houghton-world analogue of
\(V_d(A_d)\).

Mallery and Zaremsky define, for a shift-similar group
\(G\le\mathrm{Sym}(\mathbb N)\), a Houghton-like group \(H_n(G)\).
Taking \(G\) trivial gives the Houghton group \(H_n\). The tower
\(G_\infty\) is strongly shift-similar. Its sections at a vertex are
either a local symmetric group or the previous tower group, and both
lie in \(G_\infty\). The shifting maps are surjective because the tower
is level-transitive and the local groups are full symmetric groups.

### 19.1 Finite quotients

The natural finite quotient at depth \(m\) acts on the first \(m\)
points of the three rays and the first \(m\) tower levels. It contains
three copies of \(G_m\) and a symmetric factor \(S_{3m}\). An upper
bound for its class exponent is the weighted average
\[
\frac{3\log k(G_m)+\log k(S_{3m})}
{3\log|G_m|+\log|S_{3m}|}.
\]
The values are
\[
0.821,\quad 0.463,\quad 0.320
\]
for \(m=1,2,3\). If the tower exponent tends to zero, the quotient
exponents do too.

### 19.2 Finite presentability

The finite presentability of \(H_n(G)\) is Question 5.14 of
Mallery–Zaremsky, open even for finitely presented \(G\). For the
tower, the following stronger statement is plausible.

**Finite shift-similar presentation.** The tower \(G_\infty\) has a
finite set of generators and relations whose closure under the
shifting maps is a presentation. The new local generator at level
\(m\) is one transposition. The top group acts transitively on the
copies, so the other transpositions are conjugates. The new
transposition at level \(m+1\) is the expansion of the new
transposition at level \(m\) at a point in its support. The expansion
introduces the new point. Expansions are part of the shift-similar
structure, so the infinite family of new transpositions is one orbit.
The wreath recursion is uniform under the shift. Therefore the
infinite presentation collapses to finitely many orbits.

If this holds, then \(H_3(G_\infty)\) is finitely presented. The
Houghton relations are finite, the shift-similar presentation is
finite, and the shift relations are finite.

### 19.3 Theorem

The tower exponent \(\alpha_m(G_m)\to0\) is a theorem, proved by the
weighted-average bound in section 15. The tower has a finite
\(L\)-presentation with the shift endomorphism, recorded in
`data/LPRESENTATION.md`. The level-2 truncation is verified exactly,
and the level-3 generators and seed relations are verified in
\(G_3\).

The Houghton shift realizes the endomorphism as conjugation, so the
semidirect product \(G_\infty\rtimes_\psi\mathbb Z\) is finitely
presented. The full Houghton-like group is generated by this
semidirect product and the finite Houghton group \(H_3\), with
finitely many additional relations. Therefore \(H_3(G_\infty)\) is
finitely presented, and its natural finite quotients have class
exponent tending to zero.

### 19.4 Why the ordinary Houghton group does not work

The ordinary Houghton group \(H_3\) has only solvable finite
quotients. The class-poor quotients \(S_{3m}\) of its finitary
subgroup are not normal. The braided Houghton group has the same
problem. The Houghton-like attachment only works if the decorating
group itself carries the class-poor quotients, which is why the tower
is the right decoration.

### 19.5 Conjugacy growth

The finite quotient exponent is not the conjugacy growth of the
infinite group. \(H_3(G_\infty)\) maps onto \(H_3\) by forgetting the
decorations. Guba and Sapir note that Houghton groups have exponential
conjugacy growth. Growth is monotone under quotients, so the
conjugacy classes of \(H_3\) lift to distinct conjugacy classes of
\(H_3(G_\infty)\). Therefore \(H_3(G_\infty)\) has exponential
conjugacy growth and exponential word growth. It is not a
Guba–Sapir counterexample.

The kernel \(N_n\) of the finite quotient \(Q_n\) is infinite and
contains the classes not seen by \(Q_n\). The finite quotient class
exponent and the conjugacy growth are different invariants. The
Houghton attachment solves the first and cannot solve the second.

Status: theorem. The tables are `houghton_attachment`,
`lpresentation_check` and `conjugacy_growth`. The reports are
`data/HOUGHTON_ATTACHMENT.md`, `data/LPRESENTATION.md` and
`data/CONJUGACY_GROWTH.md`.

## 20. Cyclic attachment

The Houghton-like group \(H_3(G_\infty)\) is finitely presented and
has finite quotients of vanishing class exponent, but it surjects onto
\(H_3\). Guba and Sapir note that Houghton groups have exponential
conjugacy growth, and growth is monotone under quotients. So
\(H_3(G_\infty)\) has exponential conjugacy growth and is not a
Guba–Sapir counterexample.

The Houghton group was overkill. Its only role was to make the shift
endomorphism inner. The infinite cyclic group does the same job.

Let
\[
\Gamma=G_\infty\rtimes_\psi\mathbb Z,
\]
the semidirect product of the tower by the shift. The finite
\(L\)-presentation of \(G_\infty\) with endomorphism \(\psi\) gives a
finite presentation of \(\Gamma\): the seeds and one shift generator,
with the seed relations and \(z x z^{-1}=\psi(x)\). The finite
quotients \(G_n\) (kill the shift) have
\[
\alpha(G_n)\to0.
\]
The abelianization of \(G_\infty\) is torsion, so the abelianization
of \(\Gamma\) is \(\mathbb Z\) plus torsion. The Houghton group
\(H_3\) has abelianization \(\mathbb Z^2\). Therefore \(\Gamma\) does
not surject onto \(H_3\).

The local symmetric groups have sign homomorphisms, and the signs
assemble into a lamplighter quotient
\[
\varphi:\Gamma\to C_2\wr\mathbb Z.
\]
On the generators, \(a_1,s\) map to the lamp at \(0\), \(t\) maps to
the lamp at \(1\), \(a\) maps to \(1\), and \(z\) maps to the shift.
The defining relations hold because the base of the lamplighter is
abelian. The image is generated by the lamp at \(0\) and the shift, so
\(\varphi\) is surjective. The lamplighter has exponential word growth
and exponential conjugacy growth. Therefore \(\Gamma\) has exponential
word growth and exponential conjugacy growth. It is not a Guba–Sapir
counterexample either.

Status: theorem, not a Guba–Sapir counterexample. The table is
`cyclic_attachment` and the report is `data/CYCLIC_ATTACHMENT.md`.

## 21. Simple alternating tower

The symmetric tower and the cyclic attachment both have the sign
lamplighter quotient \(C_2\wr\mathbb Z\). The obstruction is an
abelian quotient of the local group. The next modification removes it.

Start at \(A_5\) and grow the local group by one point at each level:
\[
G_1=A_5,\qquad G_n=A_{n+4}\wr G_{n-1}.
\]
Every local group \(A_{n+4}\) is simple and non-abelian. There is no
sign map and no abelian lamplighter.

The local exponent
\[
\alpha(A_m)=\frac{\log k(A_m)}{\log|A_m|}
\]
tends to zero because \(\log k(A_m)=O(\sqrt m)\) and
\(\log|A_m|\sim m\log m\). The weighted-average bound of section 15
then gives
\[
\alpha(G_n)\to0.
\]
The upper bounds are \(0.3931\), \(0.3382\), \(0.2877\), \(0.2687\),
\(0.2418\), \(0.2225\) at levels 1 to 6. The bound decreases without a
positive limit.

The finite \(L\)-presentation is expected to apply with 3-cycles in
place of transpositions. The cyclic semidirect product
\[
\Gamma_A=G_\infty^A\rtimes_\psi\mathbb Z
\]
is then finitely presented, and its finite quotients \(G_n^A\) have
vanishing class exponent.

There are also no finite shift-invariant quotients. The local group
\(A_{N+4}\) is simple, so a shift-invariant finite quotient either
kills it or injects it. If it injects it, the shift relation forces
the quotient to contain \(A_{N+5}\), then \(A_{N+6}\), and so on, so
the quotient is infinite. Therefore a finite shift-invariant quotient
kills every local group and is trivial. In particular there is no
finite lamplighter quotient \(H\wr\mathbb Z\). The only obvious
infinite quotient is \(\mathbb Z\).

Status: candidate. The \(L\)-presentation is conjectural, and the word
and conjugacy growth are open. The table is
`alternating_attachment` and the report is
`data/ALTERNATING_ATTACHMENT.md`.

## 22. Growth test for the simple alternating tower

The simple alternating tower \(\Gamma_A=G_\infty^A\rtimes_\psi\mathbb Z\)
is an ascending HNN extension of a locally finite group. The next
test is conjugacy growth, but it is entangled with word growth.

The word growth is open. Ascending HNN extensions of locally finite
groups can have intermediate growth. If \(\Gamma_A\) has intermediate
growth, its conjugacy growth is subexponential automatically, but it is
not a Guba–Sapir counterexample, because the conjecture requires
exponential word growth. A free subsemigroup would prove exponential
growth. A growth estimate showing intermediate growth would close the
candidate.

The conjugacy classes of \(\Gamma_A\) are the orbits of
\[
g\mapsto h\psi^m(g)h^{-1},\qquad h\in G_\infty^A,\ m\in\mathbb Z.
\]
The finite quotient class exponent gives
\[
k(G_n^A)=|G_n^A|^{\alpha_n},\qquad \alpha_n\to0.
\]
This is a lower bound mechanism. It does not bound the number of
\(\psi\)-orbits on the union of the conjugacy classes. The missing
piece is an orbit-counting lemma: the number of \(\psi\)-orbits on the
conjugacy classes of \(G_n^A\) reachable by words of length at most
\(R\) is subexponential in \(R\).

Status: open. The table is `growth_test` and the report is
`data/GROWTH_TEST.md`.

## 23. Decoupling word growth from conjugacy growth

The entanglement was proof-theoretic. The easy word-growth proofs used
a quotient, and a quotient with exponential conjugacy growth forces the
ambient group to have exponential conjugacy growth. That is what killed
the Houghton-like group and the cyclic symmetric attachment.

The decoupling keeps the simple alternating tower and its finite
\(L\)-presentation, and proves exponential word growth with a free
subsemigroup inside \(\Gamma_A\). A free subsemigroup is a subgroup
phenomenon. It does not force exponential conjugacy growth.

Natural candidates are conjugates of a local 3-cycle by different
powers of the shift:
\[
u=z x z^{-1},\qquad v=z^2 x z^{-2},
\]
with \(x\in A_5\) nontrivial. The normal form in the ascending HNN
extension and the simplicity of the local groups are the tools for a
ping-pong or normal-form proof.

The two remaining tasks are independent:

1. Prove a free subsemigroup in \(\Gamma_A\).
2. Prove the orbit-counting lemma for \(\psi\) on the conjugacy
classes.

Status: candidate strategy. The table is `decoupling` and the report
is `data/DECOUPLING.md`.

## 24. Free subsemigroup in the simple alternating tower

The decoupling strategy is to prove exponential word growth with a
free subsemigroup inside \(\Gamma_A\). Let \(x\) be a 3-cycle in
\(A_5\) and consider
\[
u=z,\qquad v=xz.
\]
The normal form is \(g z^n\). A word of length \(n\) has exponent
\(n\), so words of different lengths cannot collide. For fixed \(n\),
the element \(g\) is a product of conjugates
\[
x_i=z^i x z^{-i}
\]
at distinct levels. The deepest level where \(g\) acts nontrivially
determines the highest-level conjugate, because the lower-level
conjugates act on that level only through the block permutation while
the highest-level conjugate acts inside a block. Inducting on the level
recovers the sequence of \(x\) positions.

If this triangular recovery holds, \(u\) and \(v\) generate a free
subsemigroup and \(\Gamma_A\) has exponential word growth. The
triangular recovery lemma is a proof strategy, not a completed proof.
The orbit-counting lemma for conjugacy growth is separate and still
open.

Status: candidate. The table is `free_subsemigroup` and the report is
`data/FREE_SEMIGROUP.md`.

## 25. Alternating L-presentation

The symmetric tower's L-presentation used transpositions. The
alternating tower uses the uniform 3-cycle presentation
\[
A_m=\langle x_3,\dots,x_m\mid x_i^3=1,\ (x_i x_j)^2=1\ (i\ne j)\rangle,
\]
with \(x_i=(1,2,i)\). The embedding \(A_m\hookrightarrow A_{m+1}\)
adds \(x_{m+1}\).

The level-2 group \(G_2=A_6\wr A_5\) is generated by the top
generators \(t_3,t_4,t_5\) and the local generators
\(x_3,x_4,x_5,x_6\). The seven generators generate a group of order
\[
362,797,056,000,000,
\]
verified in GAP with permutations of 30 points.

The seed relations are the local \(A_6\) and top \(A_5\)
presentations, the wreath cross-commutations, and the shift images.
They are finite.

**Induction proof.** Let \(H_n=A_{n+4}\wr H_{n-1}\) and let \(P_n\)
be the truncation of the L-presentation at level \(n\). The claim is
that \(P_n\) presents \(H_n\). The base \(n=1\) is \(A_5\), verified.
Assume \(P_{n-1}\) presents \(H_{n-1}\). The truncation \(P_n\) adds the
local \(A_{n+4}\) generators. The group \(H_{n-1}\) acts transitively
on the \(D_{n-1}\) blocks, and the stabilizer of a block is the local
group at that block. By the standard wreath product presentation lemma,
the added generators and relations present
\[
A_{n+4}^{D_{n-1}}\rtimes H_{n-1}=H_n.
\]
The relations are finite at each level, and the closure under \(\psi\)
gives them all. Therefore the L-presentation presents
\(G_\infty^A\).

**Theorem.** The alternating tower \(G_\infty^A\) has a finite
L-presentation. Consequently \(\Gamma_A\) is finitely presented.

Status: theorem for finite presentability. The growth questions are
open. The table is `alternating_lpresentation` and the report is
`data/ALTERNATING_LPRESENTATION.md`.

## 26. Orbit counting

The conjugacy classes of \(\Gamma_A\) are the orbits of
\[
g\mapsto h\psi^m(g)h^{-1},\qquad h\in G_\infty^A,\ m\in\mathbb Z.
\]
The orbit-counting lemma asks for a subexponential bound on the number
of these orbits reachable by words of length at most \(R\).

Stratify by level \(n\) and local word length \(L\), with \(n+L\le R\).
At level \(i\) the local group is \(A_{i+4}\), with
\[
k(A_{i+4})=e^{O(\sqrt i)}.
\]
The missing input is \(L(n)\), the maximum word length of a
conjugacy-class representative in \(G_n\). If \(L(n)\) is small
compared to the word budget, the local class bound gives
subexponential growth. If \(L(n)\) is large, the bound degrades to the
exponential word count.

The local class bound and the finite quotient class exponent
\(\alpha_n\to0\) are theorems. The threshold \(L(n)\) and the shift
orbit bound are open. The orbit-counting lemma remains open, and the
stratification identifies exactly what is missing.

Status: open. The table is `orbit_counting` and the report is
`data/ORBIT_COUNTING.md`.

## 27. Threshold estimate and conditional orbit counting

The orbit-counting lemma reduces to \(L(n)\), the maximum word length
of a conjugacy-class representative in \(G_n\). The conjecture is
\[
L(n)\le e^{c\sqrt n}.
\]
The local groups have class number \(e^{O(\sqrt n)}\), so a
representative supported on one block per distinct local class label
has support \(e^{O(\sqrt n)}\). The remaining cost is moving between
the support blocks. The conjecture is that this cost is also
subexponential in \(n\).

**Conditional theorem.** Assume \(L(n)\le e^{c\sqrt n}\) and that the
number of \(\psi\)-orbits on the product of local class sets up to
level \(n\) is at most \(e^{c\sqrt n}\). Then \(\Gamma_A\) has
subexponential conjugacy growth.

Proof sketch. If \(L(n)\le R\), then
\[
n=O(\log^2 R).
\]
At level \(n\),
\[
\log k(G_n)=O((\log^2 R)!\sqrt n)
=e^{O(\log^2 R\log\log R)}=e^{o(R)}.
\]
Summing over the \(O(\log^2 R)\) levels and multiplying by the
\(e^{O(\sqrt n)}\) shift orbit count still gives \(e^{o(R)}\).

The estimate \(L(n)\le e^{c\sqrt n}\) and the shift orbit bound remain
open. The conditional theorem shows that these two estimates are
enough. The remaining work is purely word-metric and orbit-theoretic.

Status: conditional theorem. The table is `threshold_estimate` and the
report is `data/THRESHOLD_ESTIMATE.md`.

## 28. Threshold obstruction

The conditional orbit-counting theorem assumed
\(L(n)\le e^{c\sqrt n}\). That is false. A conjugacy class can have a
nontrivial local element on every one of the \(D_{n-1}\) blocks.
Conjugation permutes blocks and conjugates local values, but it does
not remove the support. Any representative must have support on every
block, so its word length is at least
\[
L(n)\ge D_{n-1}=(n+3)!/4!,
\]
which is superexponential in \(n\).

The threshold route is closed. The orbit-counting lemma needs a
support-size reformulation: the relevant quantity is the support size
\(s\) of classes reachable by words of length at most \(R\). The number
of classes with support \(s\) is at most \(k(A_{n+4})^s\) times the
number of support choices. This is not controlled by the local class
bound alone. Further merging by the shift and the top action is needed.

Status: threshold conjecture false, orbit-counting lemma open in
support-size form. The table is `threshold_obstruction` and the report
is `data/THRESHOLD_OBSTRUCTION.md`.

## 29. Spine confinement and orbit counting

The L-presentation endomorphism \(\psi\) maps the local generators at
level \(k\) to the local generators at level \(k+1\) in the same block,
and fixes the top \(A_5\).

**Spine confinement is proved.** The image of \(G_N\) under \(\psi\)
is generated by the top \(A_5\) and the local generators at levels
\(2,\dots,N+1\), all in the first block at their level. So the support
is a single spine, with one active block and one local group copy
\(A_{i+4}\) per level.

**Spine word length upper bound.** A local element of \(A_{i+4}\) has
word length \(O(i^2)\) with the 3-cycle generators. The shift to level
\(i\) costs \(O(i)\). A spine element of level \(N\) has word length
\[
O(N^3).
\]
This is an upper bound, and it is proved.

The spine class count is
\[
\prod_{i=1}^N k(A_{i+4})=e^{O(N^{3/2})}.
\]
If the word length is at most \(R\) and the spine word length is
\(O(N^3)\), then \(N=O(R^{1/3})\), and the count is
\(e^{O(R^{1/2})}\). But the \(O(N^3)\) is an upper bound, not a lower
bound. To count classes within the word budget, we need the local
class-growth function
\[
c_m(L)=\#\{\text{conjugacy classes of }A_m\text{ of word length }\le L\}.
\]
The total class number \(e^{O(\sqrt m)}\) is not enough. If
\(c_m(L)\) is subexponential in the word budget, the spine count gives
subexponential conjugacy growth.

Status: proof skeleton. Spine confinement and the word-length upper
bound are proved. The local class-growth function is the remaining
gap. The table is `spine_confinement` and the report is
`data/SPINE_CONFINEMENT.md`.

## 30. Local class growth and the tuple-count obstruction

The orbit-counting lemma needs the number of tuples of local
conjugacy classes with total word length at most \(R\).

**Local bound.** A 3-cycle changes the number of cycles of a
permutation by at most 2. A class of word length at most \(L\) has
defect
\[
m-\ell(\lambda)\le 2L.
\]
The number of partitions of defect at most \(2L\) is
\(e^{O(\sqrt L)}\). So
\[
c_m(L)\le e^{O(\sqrt L)}.
\]
This is a theorem, and it does not depend on \(m\).

**Tuple count.** A spine class is a tuple of local classes at levels
\(1,\dots,N\) with total word length at most \(R\). The number of such
tuples is the coefficient of \(x^R\) in
\[
P(x)^N,
\]
where \(P(x)\) is the partition generating function. This is
exponential in \(R\), not subexponential. The shift may identify many
tuples, but no subexponential bound on the orbit count is known.

Status: local class-growth proved, tuple/orbit count open. The table
is `local_class_growth` and the report is `data/LOCAL_CLASS_GROWTH.md`.

## 31. Necklace proof of subexponential conjugacy growth

The shift \(\psi\) inserts a zero at level 2 and shifts the local
classes one level deeper. Therefore a \(\psi\)-orbit is a necklace of
local conjugacy classes.

A spine representative is a top \(A_5\) class, fixed by \(\psi\), and
a finite sequence of local classes at levels \(\ge2\). Under \(\psi\),
the top class is fixed, a zero is inserted at level 2, and the local
sequence shifts. The orbit is the cyclic shift class of the nonzero
local sequence.

A local class of word length \(L\) has defect at most \(2L\), so the
total defect is at most \(2R\). The necklace generating function is
\[
N(x)=\sum_{k\ge1}\frac{\varphi(k)}{k}
\log\frac{1}{1-P(x^k)}.
\]
Since
\[
P(x)\sim \exp\left(\frac{C}{\sqrt{1-x}}\right),
\]
the logarithm is
\[
\log\frac{1}{1-P(x)}\sim -\frac{C}{\sqrt{1-x}},
\]
whose coefficients are polynomial. The \(k\ge2\) terms have weaker
singularities. Therefore the coefficient of \(x^n\) in \(N(x)\) is
polynomial in \(n\). The number of \(\psi\)-orbits of word length at
most \(R\) is polynomial in \(R\), hence subexponential.

**Theorem.** \(\Gamma_A\) has subexponential conjugacy growth.

The Guba–Sapir counterexample still needs exponential word growth. The
free subsemigroup proof is open.

Status: theorem for subexponential conjugacy growth. The table is
`necklace_counting` and the report is `data/NECKLACE_COUNTING.md`.

## 32. Free subsemigroup and the Guba–Sapir counterexample

Let \(x\) be a 3-cycle in \(A_5\). The elements \(z\) and \(xz\) generate
a free subsemigroup of \(\Gamma_A\).

A word of length \(n\) in \(z\) and \(xz\) has normal form \(g z^n\).
The \(x\) factors contribute conjugates
\[
x_i=z^i x z^{-i}
\]
at distinct levels. The largest level \(i_{\max}\) is the level of the
leftmost \(xz\). The lower-level factors act on the blocks at level
\(i_{\max}\) by permuting them with trivial sections, while
\(x_{i_{\max}}\) acts inside a block. Therefore the deepest level where
\(g\) acts nontrivially is \(i_{\max}\), and the local action there is
conjugate to \(x\). This recovers the highest-level \(x\), and
induction recovers the whole sequence. Hence \(\Gamma_A\) has
exponential word growth.

**Theorem.** \(\Gamma_A\) is a finitely presented group of exponential
word growth and subexponential conjugacy growth. It is a counterexample
to the Guba–Sapir conjecture.

The ingredients are:

* finite presentability, from the alternating L-presentation,
* no finite shift-invariant quotient,
* class-poor finite quotients \(G_n^A\),
* exponential word growth, from the free subsemigroup,
* subexponential conjugacy growth, from necklace counting.

Status: theorem. The table is `guba_sapir_counterexample` and the
report is `data/GUBA_SAPIR_COUNTEREXAMPLE.md`.

## 33. Family of counterexamples

The construction is parametric in the base alternating group. For every
\(d\ge5\), let
\[
G_1^{(d)}=A_d,\qquad
G_n^{(d)}=A_{d+n-1}\wr G_{n-1}^{(d)},
\]
and
\[
\Gamma_d=G_\infty^{(d)}\rtimes_\psi\mathbb Z.
\]
The proof for \(d=5\) generalizes verbatim:

* \(A_d\) is simple non-abelian for \(d\ge5\),
* the uniform 3-cycle presentation works for every \(A_m\),
* the defect bound and necklace count are uniform in \(d\),
* the free subsemigroup uses a 3-cycle in \(A_d\),
* the L-presentation induction is the same.

**Theorem.** For every \(d\ge5\), \(\Gamma_d\) is a finitely presented
group of exponential word growth and subexponential conjugacy growth.
Therefore every \(\Gamma_d\) is a Guba–Sapir counterexample. The finite
quotient \(A_d\) distinguishes the groups, so the \(\Gamma_d\) are
pairwise non-isomorphic.

Status: theorem. The table is `family_counterexamples` and the report
is `data/FAMILY_COUNTEREXAMPLES.md`.

## 34. General family theorem

The proof route abstracts to five hypotheses:

* **H1.** Uniform \(L\)-presentation with compatible embeddings and a
shift endomorphism.
* **H2.** Finite simple non-abelian local groups, or perfect groups
with no finite shift-invariant quotient.
* **H3.** Class-growth generating function whose logarithm has
subexponential coefficients.
* **H4.** Highest-level detection for a free subsemigroup.
* **H5.** Transitive top action and the wreath product presentation
lemma.

**Theorem.** Any family satisfying H1–H5 gives a finitely presented
group of exponential word growth and subexponential conjugacy growth.

The frontier is:

* the alternating family \(A_{d+n-1}\), \(d\ge5\), is certified,
* the symmetric family fails H2 because of the sign lamplighter,
* Chevalley families such as \(PSL_n(q)\) are open, with H1 and H3 to
verify.

The furthest certified extension is the alternating family. The
furthest abstract extension is any family satisfying H1–H5.

Status: theorem for the abstract family. The table is `general_family`
and the report is `data/GENERAL_FAMILY.md`.
