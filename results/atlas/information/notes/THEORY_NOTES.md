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
| Chevalley families | `psl_class_data`, `chevalley_families` |
| PSL target | `psl_target` |
| classical families | `classical_families` |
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
| Simple alternating tower | finitely presented, no finite shift-invariant quotient, subexponential conjugacy growth false |
| Simple alternating tower growth | exponential word growth proved, exponential conjugacy growth |
| Decoupling strategy | candidate, free subsemigroup route, group and finite presentation unchanged |
| Free subsemigroup in Gamma_A | theorem, z and xz generate a free subsemigroup |
| Alternating tower L-presentation | theorem, finite L-presentation proved, Gamma_A finitely presented |
| Orbit-counting lemma | false, necklace count exponential in defect and defect linear in word length |
| Threshold estimate L(n) | false, L(n) >= D_(n-1), support-size reformulation open |
| Spine confinement | proved, with word-length upper bound O(N^3), local class-growth open |
| Local class growth | theorem c_m(L) <= e^(O(sqrt L)) for the local alternating groups |
| Necklace counting | theorem, exponential in defect, defect linear in word length |
| Guba-Sapir counterexample | false for Gamma_A |
| Family of counterexamples | false for Gamma_d |
| General family theorem | five hypotheses H1-H5, shared-shift cost kills H5 |
| Chevalley families | not proved, shared-shift cost applies |
| PSL target | not proved, shared-shift cost applies |
| Classical Chevalley families | not proved, shared-shift cost applies |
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

Status: proof skeleton, superseded. Spine confinement and the
word-length upper bound are proved. The local class-growth function is
not the right final input: section 31 shows that the shared-shift cost
makes the defect linear in the word length, so the spine count is
exponential, not subexponential. The table is `spine_confinement` and
the report is `data/SPINE_CONFINEMENT.md`.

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

## 31. Correction: the necklace count is graded by defect

The shift \(\psi\) adds a 1 to each local partition and inserts the
identity at level 2. Removing the 1s gives the reduced partition, whose
size is the defect. The reduced partition is invariant under \(\psi\).

A \(\psi\)-orbit is the cyclic shift class of the sequence of reduced
partitions. Conversely, every necklace of reduced partitions is
realized by choosing a high enough starting level and padding with 1s.
So the number of \(\psi\)-orbits equals the number of necklaces of
reduced partitions.

The computed necklace counts for defect \(D=1,\dots,12\) are
\[
1, 3, 6, 14, 28, 68, 148, 358, 845, 2061, 5018, 12458,
\]
with last ratio \(2.48\). This is exponential in the defect.

The defect is linear in word length. A class of defect \(d\) has local
word length \(\Theta(d)\) in the 3-cycle generators, at least \(d/2\)
and at most \(3d\). The level constraint is \(i\ge d-3\). The shift
cost along a spine is shared: beads at levels \(i_1<\dots<i_k\) have
total \(z\)-count \(2i_k\), not the sum of the levels. So a necklace
of total defect \(D\) costs \(O(D)\).

A weighted-count attempt used the cost \(i d\) per bead and found a
subexponential series. That model is wrong. The correct shared-shift
cost restores the exponential count. The number of level patterns of
total defect \(D\) is exponential in \(D\), and \(D\) is linear in the
word length.

The tower has exponential conjugacy growth. It is not a Guba–Sapir
counterexample.

Status: false counterexample. The tables are `necklace_counting` and
`weighted_necklace`, and the reports are
`data/NECKLACE_COUNTING.md` and `data/WEIGHTED_NECKLACE.md`.

## 32. Free subsemigroup and the Guba–Sapir counterexample

Let \(x\) be a local 3-cycle in \(A_6\) at level 2. The elements \(z\)
and \(xz\) generate a free subsemigroup of \(\Gamma_A\). A top \(A_5\)
element does not work: \(\psi\) fixes it, so it commutes with \(z\).

A word of length \(n\) in \(z\) and \(xz\) has normal form \(g z^n\).
The \(x\) factors contribute conjugates
\[
x_i=z^i x z^{-i}
\]
at distinct levels starting at level 2. The largest level
\(i_{\max}\) is the level of the leftmost \(xz\). The lower-level factors act on the blocks at level
\(i_{\max}\) by permuting them with trivial sections, while
\(x_{i_{\max}}\) acts inside a block. Therefore the deepest level where
\(g\) acts nontrivially is \(i_{\max}\), and the local action there is
conjugate to \(x\). This recovers the highest-level \(x\), and
induction recovers the whole sequence. Hence \(\Gamma_A\) has
exponential word growth.

The finite presentability and exponential word growth parts stand. The
necklace count is exponential in the defect, and the defect is linear
in the word length. The construction has exponential conjugacy growth
and satisfies Guba–Sapir.

Status: false counterexample. The table is `guba_sapir_counterexample`
and the report is `data/GUBA_SAPIR_COUNTEREXAMPLE.md`.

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
The finite-presentability and free-subsemigroup parts generalize for
\(d=5\):

* \(A_d\) is simple non-abelian for \(d\ge5\),
* the uniform 3-cycle presentation works for every \(A_m\),
* the defect bound is uniform in \(d\),
* the free subsemigroup uses a 3-cycle in \(A_d\),
* the L-presentation induction is the same.

The necklace count is exponential in the defect, and the defect is
linear in the word length. The subexponential conjugacy growth claim is
false. The \(\Gamma_d\) are finitely presented groups of exponential
word growth with exponential conjugacy growth, so they satisfy
Guba–Sapir. The finite quotient \(A_d\) still distinguishes the groups,
so the \(\Gamma_d\) are pairwise non-isomorphic.

Status: false counterexample. The table is
`family_counterexamples` and the report is
`data/FAMILY_COUNTEREXAMPLES.md`.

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

**Obstruction.** H1–H5 are necessary but not sufficient. The
shared-shift necklace cost applies to every tower family. A class of
defect \(d\) has local word length \(\Theta(d)\), the shift cost along a
spine is \(2i_k\), and the number of level patterns is exponential in
the defect. So every family satisfying H1–H5 has exponential conjugacy
growth.

The frontier is:

* the alternating family \(A_{d+n-1}\), \(d\ge5\), fails the necklace
step,
* the symmetric family fails H2 because of the sign lamplighter,
* Chevalley families such as \(PSL_n(q)\) fail the necklace step.

No tower family in this paradigm is a Guba–Sapir counterexample.

Status: obstruction theorem. The table is `general_family` and the
report is `data/GENERAL_FAMILY.md`.

## 35. Chevalley-family targets

The natural next targets are the Chevalley families with \(q\) fixed
and \(n\) growing: \(PSL_n(q)\), \(PSU_n(q)\), \(PSp_{2n}(q)\) and the
\(PSO\) families.

The hypothesis check is:

* **H1.** Supported by Guralnick–Kantor–Kassabov–Lubotzky, *Presentation
of finite simple groups: a computational approach*, JAMS 21 (2008).
They give a uniform presentation of \(PSL(n,q)\) with 7 generators and
26 relations, independent of \(n\) and \(q\).
* **H2.** Yes. The groups are simple.
* **H3.** Supported structurally by Feit–Fine and Macdonald. The number
of conjugacy classes of \(GL_n(q)\) is the coefficient of \(t^n\) in
\[
\prod_{i\ge1}\frac{1-t^i}{1-qt^i},
\]
and \(k(SL_n(q))\sim q^{n-1}\). The classes are \(q\)-coloured
partitions. The remaining check is the word-length defect relation: a
class of word length at most \(L\) should have defect at most \(CL\).
* **H4.** Plausible. A root element should give highest-level
detection.
* **H5.** Yes. The natural action on the projective or polar space is
transitive.

So the Chevalley families are candidates, with H1 and H3 the open
checks. The alternating family remains the only certified one.

The computed \(PSL\) class data is:

| \(n\) | \(q\) | order | classes | \(\alpha\) |
|---:|---:|---:|---:|---:|
| 2 | 2 | 6 | 3 | 0.613 | 
| 2 | 3 | 12 | 4 | 0.558 |
| 2 | 4 | 60 | 5 | 0.393 |
| 2 | 5 | 60 | 5 | 0.393 |
| 3 | 2 | 168 | 6 | 0.350 |
| 3 | 3 | 5,616 | 12 | 0.288 |
| 3 | 4 | 20,160 | 10 | 0.232 |
| 3 | 5 | 372,000 | 30 | 0.265 |
| 4 | 2 | 20,160 | 14 | 0.266 |
| 4 | 3 | 6,065,280 | 29 | 0.216 |

At \(PSL(4,3)\) there are 29 classes out of 6,065,280 elements, with
exponent \(0.216\). The class number grows slowly while the order grows
fast, confirming the class-poor behaviour the construction needs.

Status: candidate families. The tables are `psl_class_data` and
`chevalley_families`, and the report is `data/CHEVALLEY_FAMILIES.md`.

## 36. PSL target: L-presentation and defect lemma

The two remaining checks for \(PSL_n(q)\) are H1 and H3.

**H1.** The Curtis–Tits presentation uses the simple root generators
\(x_i(a)\), \(i=1,\dots,n-1\), \(a\in\mathbb F_q\), together with a
torus element. The relations are uniform: additivity, Chevalley
commutator formulas, trivial commutators for non-adjacent roots, and
the torus action. The standard embedding
\[
PSL_n(q)\hookrightarrow PSL_{n+1}(q)
\]
adds the new simple root \(x_n\) and fixes the old roots. The shift
\(\psi\) fixes the old roots and adds the new one. This gives a finite
\(L\)-presentation for fixed \(q\) and a fixed base \(n_0\).

**H3.** A conjugacy class of \(PSL_n(q)\) corresponds to a
\(q\)-coloured partition \(\lambda\). The defect is
\[
d=n-\ell(\lambda).
\]
A class of word length at most \(L\) has defect at most \(CL\). The
number of \(q\)-coloured partitions of defect at most \(D\) is
\(e^{O(\sqrt D)}\). Therefore
\[
c_n(L)\le e^{O(\sqrt L)}.
\]

The Curtis–Tits \(L\)-presentation is standard. Each Curtis–Tits
generator acts on a 2-dimensional subspace, so it changes the
\(q\)-partition defect by at most 2. A word of length \(L\) has defect
at most \(2L\). The \(q\)-partition count gives
\[
c_n(L)\le e^{O(\sqrt L)}.
\]
The \(PSL_n(q)\) tower therefore has the finite-presentation and defect
structure. The necklace step fails: the shared-shift cost makes the
defect linear in word length, so the necklace count is exponential. The
counterexample claim is withdrawn.

Status: not proved, necklace step fails. The table is `psl_target` and
the report is `data/PSL_TARGET.md`.

## 37. Classical Chevalley families

The four classical families share the same route:

* \(PSL_n(q)\), root system \(A_{n-1}\), adds one simple root.
* \(PSU_n(q)\), root system \(^2A_{n-1}\), adds one or two roots.
* \(PSp_{2n}(q)\), root system \(C_n\), adds one simple root.
* \(PSO_n(q)\), root system \(B_n\) or \(D_n\), adds one or two roots.

In each case:

* **H1.** Curtis–Tits presentation, uniform, with a bounded number of
new roots per level.
* **H2.** Simple local groups for large \(n\).
* **H3.** \(q\)-partition defect. Each generator acts on a
2-dimensional subspace, so the defect is at most \(2L\).
* **H4.** Root element highest-level detection.
* **H5.** Transitive action on the projective or polar space.

The finite-presentation and defect structure hold for each family. The
necklace step fails: the shared-shift cost makes the defect linear in
word length, so the Guba–Sapir counterexample claim is withdrawn.

Status: not proved, necklace step fails. The table is
`classical_families` and the report is `data/CLASSICAL_FAMILIES.md`.

## 38. Engineering barrier for a necklace-passing family

The question is whether a family can keep finite presentation,
exponential word growth and class-poor local data, and also collapse
the level-position necklace.

The level-position lower bound is a theorem. In a level-preserving
tower, choose \(L\) levels from \(1,\dots,I\) and put a 3-cycle at each.
The nested word has word length \(2I+L\), and distinct subsets give
distinct conjugacy classes because the level pattern is invariant under
the shift. So there are at least \(\binom{I}{L}\) classes.

The quotient obstruction is a theorem. A quotient has at most the class
growth of the ambient group. In a semidirect or wreath construction the
head is a quotient, so the head must be class-poor.

The known finitely generated class-poor groups are finite, virtually
nilpotent with polynomial growth, or not finitely generated. None gives
an infinite finitely generated head of exponential growth. The tower
avoids the head obstruction by using finite heads at each level, but the
limit then has independent level positions, and the level-position
bound applies.

A counterexample must therefore have no infinite class-rich quotient.
This forces a just-infinite or nearly just-infinite group. The known
finitely presented just-infinite groups are Thompson-like or
branch-like, and the known ones have exponential conjugacy growth.

What remains is a new finitely presented just-infinite group with a
highly homogeneous action and no symmetric or alternating local
structure. That is a different construction, not another local group in
the tower. The family search reduces to the open Guba–Sapir problem.

Status: reduction theorem, no construction. The table is
`engineering_barrier` and the report is
`data/ENGINEERING_BARRIER.md`.

## 39. Burger–Mozes / Rattaggi candidate

The next family outside the tower paradigm is the finitely presented
torsion-free simple group of Rattaggi. It is an index-4 subgroup
\(\Sigma_0\) of a group \(\Sigma\) with 10 generators and 24 relators,
and \(\Sigma\) is a cocompact lattice in
\(\operatorname{Aut}(\mathcal T_{12})\times\operatorname{Aut}(\mathcal
T_8)\).

The family clears the known barriers. It is simple, so there is no
infinite class-rich quotient. It is not a level-preserving tower, so
the level-position necklace lower bound does not apply. It has
exponential word growth. Its local groups are \(M_{12}\) and
\(M_8\)-like, which are highly transitive on the tree edges, so the
finite defect data may merge the way it does in \(S_\infty\).

The conjugacy growth is not known. The tree-action conjecture predicts
exponential conjugacy growth for non-trivial faithful actions on trees,
but it is not proved for these lattices. This is the cleanest remaining
family to test.

The presentation is encoded in `scripts/build_burger_mozes.py` and the
report is `data/BURGER_MOZES.md`. KBMAG computed a shortlex automatic
structure with 21 word-acceptor states. The reduced-word counts by exact
length are
\[
20,\ 284,\ 3572,\ 42428,\ 488660,\ 5528924
\]
for lengths 1 to 6, with ratio about 11.3. The generator-conjugacy
component count on the balls of radius 3 and 4 is the first class-count
estimate. Components are subsets of conjugacy classes, so the component
count is an upper bound on the number of classes.

Status: candidate, open. The table is `burger_mozes`.

## 40. Finite-presentation and homogeneity trade-off

The Burger–Mozes construction can be modified by changing the finite
square complex, the degrees and the local permutations. The properties
of finite presentability, simplicity and exponential word growth are
stable under these modifications.

The property we need is different. To collapse defect configurations,
the local group at a vertex must be \(k\)-transitive for unbounded
\(k\). A finite square complex gives a finite vertex group, so the
local action is only \(k\)-transitive for a bounded \(k\). Defect
configurations larger than \(k\) are not collapsed.

Unbounded local homogeneity needs an infinite local group, which needs
an infinite link. Then the tree is not locally finite and the square
complex is infinite. Finite presentability is lost, or the construction
becomes a tower and the level-position necklace returns.

So in the product-of-trees lattice construction, finite presentation and
unbounded local homogeneity cannot both hold. The modification that
would force subexponential class growth breaks the finite presentation.
This sharpens the engineering barrier of section 38.

Status: barrier. The table is `engineering_barrier` and the report is
`data/ENGINEERING_BARRIER.md`.

## 41. Ascending HNN extension with a class-poor limit

A new construction bypasses both the quotient obstruction and the
level-position necklace. Let \(H\) be finitely presented and
\(\phi\) an injective endomorphism. The ascending HNN extension
\[
G=\langle H,t\mid t h t^{-1}=\phi(h)\rangle
\]
is finitely presented. The ascending union
\[
N=\bigcup_{n\ge0} t^{-n} H t^n
\]
is normal, and \(G/N\cong\mathbb Z\).

If \(N\) has two conjugacy classes, then the class count of \(G\) is
small. Elements of \(N\) give two classes. For \(k\ne0\), conjugation
of \(n t^k\) by \(m t^j\) gives
\[
m\,\phi^j(n)\,\phi^{j+k}(m)^{-1}\,t^k.
\]
If this twisted action is transitive for each \(k\), there is one class
per exponent \(k\). The class growth is then polynomial in \(|k|\) and
hence polynomial in the word length. The group \(G\) has exponential
word growth when \(H\) is non-amenable and \(\phi\) expands.

The construction bypasses the quotient obstruction because \(\mathbb Z\)
is class-poor. It bypasses the necklace because it is not a
level-preserving tower. The missing input is a **stationary Osin
limit**: a finitely presented \(H\) and an injective endomorphism
\(\phi\) whose ascending union \(N\) has two conjugacy classes.

No such stationary limit is known. Osin's construction is a sequence of
HNN extensions, not a single stationary one, and the known two-class
groups are finitely generated but not finitely presented. This is a new
candidate construction, and the stationary small cancellation theorem
is the open input.

Status: open, candidate construction. The table is `hnn_limit` and the
report is `data/HNN_LIMIT.md`.

## 42. Reusing the toolkit for the HNN limit

The previous attempts leave a reusable toolkit.

* **L-presentations.** The finite L-presentation of the alternating
tower is the format for a finitely presented self-similar limit. The
same seed-relations plus shift can encode a stationary limit \(N\).
* **Class-poor local data.** The tower used finite simple local groups
with \(k(A_m)=e^{O(\sqrt m)}\). The HNN limit replaces the local data by
a two-class kernel \(N\), the extreme class-poor group.
* **The necklace warning.** The tower shift already makes the seed
generators conjugate across levels. The exponential growth came from
the local class data and level positions. The two-class limit must
collapse all internal data, not only the generators.
* **The quotient obstruction.** The HNN limit has quotient \(\mathbb Z\)
and kernel \(N\), both class-poor. This is the first construction where
both ends pass.
* **The BS(1,2) analysis.** The \(m=0\) kernel classes were the source
of exponential growth. A two-class kernel removes them.
* **Free subsemigroups.** The \(z,xz\) method is available for the
exponential word growth of \(H*_\phi\).
* **The engineering barrier.** The HNN limit uses global class collapse,
not local homogeneity, so the finite-local-group barrier is bypassed.

There is also a new obstruction. A naive finite set of relations
\(t^{-1}g_i t=x\) collapses the group. Conjugation by \(t\) is an
automorphism of \(N\), so it maps products to products. The image of
\(H\) lies in the cyclic subgroup generated by \(x\). The collapse has
to come from the internal conjugation of the limit, not from the stable
letter.

The correct target is a stationary small cancellation limit whose
internal conjugation has two classes, with relations invariant under
the shift. This is the missing theorem. The toolkit above is exactly
what is needed to state and test it.

Status: synthesis and obstruction. The table is `hnn_limit` and the
report is `data/HNN_LIMIT.md`.

## 43. First stationary Osin ansatz tested

The first ansatz is the three-generator L-presentation
\[
F=\langle a,b,t\rangle,\quad
r_1=t^{-1}atb^{-1},\quad
r_2=t\,w(a,b),
\]
with a shift \(\psi\) satisfying \(\psi(t)=t\). Stage \(k\) is the
quotient by the \(\psi^j\)-images of \(r_1,r_2\) for \(j=0,\dots,k-1\).
The semidirect product with \(\psi\) is finitely presented.

GAP tested small words \(w\) and several injective endomorphisms. The
observed behaviour:

* Stage 1 is infinite with abelianization \(\mathbb Z\) and several
low-index subgroups.
* Most stage-2 groups collapse to the trivial group.
* Several stage-2 groups are finite of order 2.
* Some stage-2 groups stay infinite but keep abelianization
\(\mathbb Z\).
* No tested case gives a perfect infinite stage.

A sharded search covered 396 stage-2 groups: four base endomorphisms,
eleven images of \(t\), word lengths 4, 6 and 8, and three random
trials each. The necessary filter, trivial abelianization and no
proper subgroup of index at most 5, left 167 candidates. Every one of
them has `Size=1`. No infinite perfect stage was found in the tested
space.

So the naive stationary ansatz does not reproduce Osin's collapse. A
single shift with a seed conjugacy relation either collapses the group,
makes it finite, or leaves an abelian quotient.

The next design needs longer seed words, more seed generators, a
non-trivial action on the stable letter, or a non-stationary
approximation with several shifts. The stationary Osin limit remains
open.

Status: first ansatz rejected. The table is `hnn_ansatz` and the report
is `data/HNN_ANSATZ.md`.

## 44. Fixed-target Osin ansatz

The first multi-shift design collapsed at stage 2. The next variant
uses a fixed target \(x\) and a single internal stable letter \(t\):
\[
r_1=t^{-1}atx^{-1},\qquad r_2=t\,w(x,a),
\]
with a shift \(\psi\) that fixes \(x\). All conjugacy relations point
to the same target \(x\), as in Osin's construction. This avoids the
\(a\)-to-\(b\)-to-\(c\) chain collapse.

GAP tested five images of \(a\) and five images of \(t\), with two
short words \(w\). Most stage-2 groups are trivial. A few are finite
of order 2. One case stays infinite:
\[
\psi(x)=x,\quad \psi(a)=axa^{-1},\quad \psi(t)=t,\quad w=[x,a].
\]
Its abelianization is \(\mathbb Z\) and it has five low-index
subgroups. No tested combination gives trivial abelianization and an
infinite group.

A second search used ten images of \(a\), twelve images of \(t\), and
six random words of lengths 8, 10 and 12, for 720 stage-2 groups split
across eight shards. The necessary filter left 468 candidates. Of
these, 369 have `Size=1`. The other 99 did not finish a `Size`
computation within 30 seconds.

Representative 128 has \(a\mapsto ax\), \(t\mapsto tat^{-1}\) and
\(w=ax^2a^4xa^2\). KBMAG failed to build an automatic structure,
`IsTrivial` did not finish in 60 seconds, there is no \(A_5\) quotient,
and Knuth-Bendix with 5000 equations failed. The group is not yet known
to be trivial or infinite.

Substituting \(t=w^{-1}\) gives a two-generator presentation for each
unresolved candidate. All 99 reduced groups have trivial
abelianization, no proper subgroup of index at most 6, and a `Size`
computation that times out. Representative 128 has no quotient to
\(A_5\), \(A_6\), \(A_7\), \(PSL(2,7)\), \(PSL(2,8)\), \(PSL(2,11)\),
\(PSL(2,13)\), \(PSL(2,16)\), \(PSL(2,17)\), \(PSL(2,19)\) or
\(PSL(3,3)\). The \(A_8\) search timed out. The 600-second `Size` and
`IsTrivial` run on the reduced representative also times out. The coset
table calculation repeatedly increases its limit and returns no
verdict. The evidence is consistent with an infinite simple group, but
it is not a proof.

The fixed target is the right shape, but short seed words and a fixed
stable letter still over-constrain the group. The next design needs
longer small cancellation words and a nontrivial action on the stable
letters.

Status: fixed-target ansatz rejected in the tested space, with 99
unresolved candidates. The table is `hnn_fixed_target` and the report
is `data/HNN_FIXED_TARGET.md`.

## 45. What is missing for the HNN-limit groups to be counterexamples

The 99 unresolved stage-2 groups are not the counterexample. They are
truncations of a stationary L-presentation. A counterexample needs five
theorems.

**T1. Infinity.** The limit \(N\) is infinite. The stage-2 groups are
not yet known to be infinite. A small cancellation or normal form
argument is missing.

**T2. Two classes.** \(N\) has two conjugacy classes, or the twisted
action \(n\mapsto m n \phi^k(m)^{-1}\) has subexponentially many
orbits. The stationary small cancellation theorem is missing.

The generator strategy is: make every seed generator conjugate to
\(x\), show the shift orbits generate \(N\), and make every nonidentity
power of \(x\) conjugate to \(x\). Then every word is conjugate to a
power of \(x\), and every nonidentity power is conjugate to \(x\). So
every element is conjugate to \(x\).

**T3. Finite presentation.** \(G=N\rtimes\mathbb Z^d\) is finitely
presented. The L-presentation template gives the finite presentation.
The shifts must be injective, commute, and preserve the relations.

**T4. Exponential word growth.** \(G\) has exponential word growth. A
free subsemigroup or the growth of the ascending HNN extension gives
the proof.

**T5. Subexponential class growth.** If \(N\) has two classes and the
twisted action is transitive for each exponent \(k\), the class growth
is polynomial. The orbit bound is open.

If T1 and T2 hold for a finite presentation, the finite presentation is
itself an infinite two-class group. That solves a well-known open
problem, and the semidirect product would be a Guba–Sapir
counterexample.

Status: two core gaps, T1 and T2. T3 and T4 have templates. T5 is
conditional on T2. The table is `counterexample_certificate` and the
report is `data/CERTIFICATE.md`.

## 46. Literature check and candidate structure

**Literature.** Finitely presented groups with few conjugacy classes are
still open. The problem is FP17 in the 2026
Kapovich–Myasnikov–Shpilrain list. Makovsky's slides state that Osin's
HNN and small cancellation method cannot give finitely presented
groups. The finitely presented case is open, not impossible. No paper
was found on stationary small cancellation combined with finite
L-presentations for few conjugacy classes.

**Structure.** After substituting \(t=w^{-1}\), each candidate is a
two-generator group with three nontrivial relators. Relator lengths are
16 to 41. The relators share long pieces. For candidate 128, a piece of
length 5 sits in a relator of length 18, so the presentation fails
\(C'(1/4)\) and \(C'(1/6)\).

The deficiency is \(2-3=-1\), so the groups are not one-relator. All 99
have trivial abelianization and no proper subgroup of index at most 6.
Representative 128 has no quotient to \(A_5\), \(A_6\), \(A_7\),
\(PSL(2,7)\), \(PSL(2,8)\), \(PSL(2,11)\), \(PSL(2,13)\),
\(PSL(2,16)\), \(PSL(2,17)\), \(PSL(2,19)\) or \(PSL(3,3)\).

`Size`, `IsTrivial`, Knuth-Bendix, KBMAG automatic structure and
low-index subgroup search all time out or fail.

The candidates are not standard small cancellation groups, not
one-relator groups, and not accessible by the standard decision tools.
The literature suggests the finite presentation barrier for
few-conjugacy-class groups is fundamental for Osin's method. A new idea
is needed.

Status: literature check complete, candidates structurally hard. The
table is `candidate_structure` and the report is
`data/CANDIDATE_STRUCTURE.md`.

## 47. Do the candidates have any evidence for few classes?

No. The necessary conditions we found are not evidence.

Perfect, no low-index subgroups and no small finite quotients are
necessary for a two-class group. They are not sufficient. Thompson's
group \(T\) is simple, has no finite-index subgroups and has
exponential conjugacy growth. The Higman group has no finite quotients,
is acylindrically hyperbolic and has exponential conjugacy growth. The
profile of the 99 candidates is exactly the profile of a class-rich
simple group with a hard word problem.

The only reason to hope was the design intent: Osin's iterative
conjugacy mechanism. But the stage-2 groups have run only one step.
The shift \(\psi\) is an automorphism, so it preserves the class
structure. The stage-2 truncations do not realize the global collapse
that T2 requires.

So there is no positive evidence that the 99 candidates have few
conjugacy classes. The burden is entirely on T2, the stationary small
cancellation theorem, and T2 is unproven. The generic expectation, the
Guba–Sapir conjecture, is exponential class growth.

Status: epistemic correction. The table is `candidate_structure` and
the report is `data/CANDIDATE_STRUCTURE.md`.

## 48. Trying the generator-conjugacy route

The first item in the evidence list was: prove that the full
L-presentation forces every generator, and then every word, to be
conjugate to \(x\).

The generator part works for the shift orbit of the seed \(a\). The
relation \(r_1=t^{-1}atx^{-1}\) makes \(a\) conjugate to \(x\), and
its shift images make \(\psi^n(a)\) conjugate to \(x\) via
\(\psi^n(t)\). So the shift orbit of \(a\) is conjugate to \(x\).

But this is not enough. The shift orbit of the stable letter is a word
in \(x\) and the shift orbit of \(a\). It is a product of conjugates of
\(x\), and a product of conjugates of \(x\) is not automatically
conjugate to \(x\). Two conjugates of \(x\) generate a free group of
rank 2 in general, and that free group has exponentially many conjugacy
classes. So generator conjugacy does not imply the subgroup generated
by the conjugates is two-class.

There is also a covering problem. A finite seed set under one shift
does not cover all words. Osin's iteration uses a sequence of stable
letters, one for each element it makes conjugate. The stationary shift
has to bridge this gap, and no such theorem is known.

So the generator-conjugacy route is necessary but not sufficient. The
core of T2 is the product and covering problem, not the generators.

Status: generator route checked, product obstruction remains. The table
is `counterexample_certificate` and the report is
`data/CERTIFICATE.md`.

## 49. Hybrid tower and HNN idea

Gluing the HNN-limit collapse to the alternating tower is possible, but
not for a two-class group.

**Order obstruction.** A two-class group has all nonidentity elements of
the same order, because conjugation preserves order. The alternating
local groups \(A_m\) have elements of orders 2, 3, 5 and more. A
two-class group containing \(A_m\) would force \(A_m\) to be trivial.
So a two-class gluing is impossible with the alternating tower.

**The right target.** The target is subexponential class growth, not two
classes. Keep the local groups \(A_m\), and add internal stable letters
that conjugate elements of the same order to canonical representatives.
Conjugation preserves order, so this is allowed.

The number of possible orders in \(A_m\) is at most \(m\), polynomial.
The local class data within a fixed order is a partition,
subexponential. If the stable letters collapse the level positions, the
class growth becomes subexponential.

At level 2, \(G_2=A_6\wr A_5\) has 868 conjugacy classes and 23
distinct element orders. The largest number of classes of a fixed order
is 130. If all classes of the same order merge, level 2 has at most 23
classes, one per order. The number of distinct orders of elements of
\(A_m\) is the number of lcms of partitions of \(m\), subexponential in
\(m\). If same-order merging works uniformly, the class count is
bounded by the number of orders, subexponential in the level and hence
in the word length.

**Outer automorphism twist.** The local group \(A_6\) has an outer
automorphism that swaps the 3-cycle and 3,3 classes and the two
5-cycle classes. Applying the simultaneous outer automorphism to all
five local \(A_6\) factors gives an automorphism of \(G_2\). It is not
inner. It merges 382 pairs of the 868 classes, leaving 486 orbits. On
the 26 order-3 classes it merges 11 pairs, leaving 15.

This is the first concrete class-merging mechanism that keeps the local
group and preserves the order invariant. The uniformity problem is that
\(A_n\) is complete for \(n\ne6\), so the alternating growing-degree
tower has the outer automorphism only at level 2. A uniform hybrid needs
a family with outer automorphisms at every level, such as fixed \(A_6\)
at every level or \(PSL(n,q)\) with field automorphisms.

**The fixed \(A_6\) tower fails the quotient obstruction.** For
\(G_n=A_6\wr G_{n-1}\) there is a quotient map to \(G_{n-1}\) that kills
the base. A twist of the base \(A_6\) factors fixes the top group, so it
descends trivially to the quotient. The top group's class growth remains
a lower bound. The local twist cannot collapse the quotient.

The twist has to act on the top group as well as the base. The
alternating outer automorphism does not preserve the natural 6-point
action in the right way. The \(PSL(n,q)\) field automorphism preserves
the action on the projective points and can be applied at every level,
to the top and base factors simultaneously. This is the next candidate:
the \(PSL(n,q)\) tower with the field automorphism twist.

**The \(PSL(2,4)\) model.** \(A_5\) is \(PSL(2,4)\). The group
\(A_5\wr A_5\) has 286 classes. The simultaneous top and local outer
automorphism twist gives 181 orbits. The top \(A_5\)'s two 5-cycle
classes merge, so the twist acts on the quotient. The quotient
obstruction is weakened. This is the proof of concept for the \(PSL\)
hybrid. The next step is the actual \(PSL(n,q)\) tower with the field
automorphism at every level.

**The \(PSL(2,8)\) model.** \(PSL(2,8)\) has order 504, acts on 9
projective points, and has 9 conjugacy classes. Its field automorphism
has order 3. The class permutation cycles the three order-9 classes and
the three order-7 classes.

\(PSL(2,8)\wr PSL(2,8)\) has 30,172 classes. The simultaneous top and
local field automorphism twist gives 10,204 orbits. The orbits are 220
fixed and 9,984 of size 3. The merging factor is about 3, equal to the
field automorphism order.

The top quotient \(PSL(2,8)\) has 9 classes. The twist merges the three
order-9 classes and the three order-7 classes, leaving 5 orbits. The
quotient obstruction is weakened further than in the \(A_5\) model.

The next test is a growing field order, \(q=2^f\) with \(f\) growing, or
the next level of the tower. The question is whether the merging factor
compounds faster than the class growth.

The construction reuses the finite L-presentation of the tower, the
class-poor local groups, the free subsemigroup, and the HNN conjugacy
mechanism. The remaining challenge is the product and covering problem:
the stable letters must conjugate products, not only generators, and
the relations must be uniform under the shift. The finite local groups
and their uniform presentations make this more tractable than in the
free-group case.

Status: new candidate direction, untested. The two-class gluing is
ruled out by the order obstruction. The subexponential gluing remains
open. The table is `hybrid_tower` and the report is
`data/HYBRID_TOWER.md`.

## 50. The growing-field-order test

The growing-field-order question can be settled at the local quotient.
For \(q=2^f\), the field automorphism has order \(f=\log_2 q\), while
\(PSL(2,q)\) has \(q+1\) classes. The twist can merge at most \(f\)
classes per orbit, so the number of orbits is at least \((q+1)/f\).

The exact orbit count is given by the divisors of \(q-1\) and \(q+1\).
The identity and the involution class are fixed. The remaining classes
are unordered pairs \(\{\lambda,\lambda^{-1}\}\). A pair of parameter
order \(n\) has orbit size \(h(n)\), the least \(k\) with
\(2^k\equiv\pm1\pmod n\). There are \(\varphi(n)/2\) pairs for each
divisor \(n>1\) of \(q-1\) (split case) or \(q+1\) (non-split case).
Hence

\[
o(q)=2+\sum_{\substack{n\mid q-1\\ n>1}}\frac{\varphi(n)}{2h(n)}
+\sum_{\substack{n\mid q+1\\ n>1}}\frac{\varphi(n)}{2h(n)}.
\]

The formula matches the GAP enumeration for \(f=2,\dots,6\):

| \(f\) | \(q\) | classes | orbits | \(c/o\) |
|---|---|---|---|---|
| 8 | 256 | 257 | 37 | 6.95 |
| 16 | 65536 | 65537 | 4117 | 15.92 |
| 24 | 16777216 | 16777217 | 699253 | 23.99 |
| 32 | 4294967296 | 4294967297 | 134219797 | 32.00 |

The orbit count grows like \(q/f\). The merging factor approaches
\(f\), and the class count is \(2^f+1\). Growing the field order makes
the orbit count larger, not smaller. The local twist cannot produce
subexponential class growth.

The local orbit count is a lower bound on the number of twisted classes
of the tower. The twist can win only if the word length of the
level-\(n\) classes grows exponentially in \(n\), so that \(q/f\)
classes become subexponential in the word length. That is exponential
distortion. Finite presentability is the obstacle, as in the
engineering barrier. The next question is whether the hybrid tower can
have exponential distortion while remaining finitely presented.

Status: the growing-field-order twist fails at the local quotient. The
two-class gluing remains ruled out by the order obstruction. The
subexponential gluing is reduced to the distortion versus finite
presentation question.

## 51. The distortion test: torsion versus torsion-free

The growing-field-order failure leaves exponential distortion as the
only escape. The literature sharpens the picture.

**Finite presentability does not forbid exponential distortion.**
Cleary proved that \(\mathbb{Z}\wr\mathbb{Z}\) is at least
exponentially distorted in Baumslag's finitely presented metabelian
group
\[
G=\langle a,s,t\mid [s,t],\,[a^t,a],\,a^s=a a^t\rangle.
\]
The mechanism is the element \(a^{s^n}=(1+x)^n\). Its integer
coefficients sum to \(2^n\), the ambient word length of \(a^{s^n}\)
is \(n\), and the lamplighter word length is exponential.

**The self-similar examples are torsion.** Bartholdi and Sunic show
that the torsion lamplighters \(C_p\wr\mathbb{Z}^d\) are automaton
groups. Dantas and Sidki show that \(\mathbb{Z}\wr\mathbb{Z}\) has no
faithful transitive self-similar representation. Kochloukova and
Sidki construct finitely presented metabelian self-similar groups
containing \(C_p\wr\mathbb{Z}^d\). Kochloukova and Luiz conjecture that
a finitely presented self-similar metabelian group cannot contain
\(\mathbb{Z}\wr\mathbb{Z}\).

**The torsion mechanism is linear.** In \(C_p\wr\mathbb{Z}\), the
element \((1+x)^n\) has coefficients reduced modulo \(p\), so their sum
is at most \((p-1)(n+1)\). The number of lamp toggles is at least this
sum, and the word length is at most \(2n+(p-1)(n+1)\), linear in
\(n\). The exponential mechanism of Baumslag's group is unavailable.
The computed table is in `DISTORTION_CHECK.md`.

**Nekrashevych's question.** It is open whether a finitely presented
contracting self-similar group is virtually nilpotent. A positive
answer would make a contracting tower with exponential word growth
impossible. Contracting groups have exponential distortion of the
level stabilizers, but finite presentability is expected to force
virtual nilpotency, hence polynomial growth. So the contracting route
is blocked by the open question, and the non-contracting route is
blocked by the torsion obstruction in the known examples.

**Verdict.** The distortion escape is not realized by any known
finitely presented self-similar group with finite local groups. The
hybrid tower is in the torsion case. A new finite-group mechanism for
exponential distortion of the level stabilizers would be needed. Absent
that, the hybrid tower fails.

References:
* S. Cleary, Distortion of wreath products in some finitely presented
  groups, Pacific J. Math. 228 (2006), 53-61.
* D. Kochloukova, S. Sidki, Self-similar groups of type \(FP_n\),
  Geom. Dedicata 204 (2020), 241-264, arXiv:1710.04745.
* D. Kochloukova, M. de Sousa Luiz, Non self-similar metabelian
  groups, arXiv:2509.05798.
* L. Bartholdi, Z. Sunic, Some solvable automaton groups,
  arXiv:math/0603032.
* V. Nekrashevych, lecture notes, open question on finitely presented
  contracting groups.

## 52. The branch-group barrier

The hybrid tower is an iterated wreath product of finite
\(PSL(2,q)\) groups acting on the projective points. The action is
spherically transitive. The rigid stabilizer of a vertex at level \(n\)
is the direct product of the local groups in the subtree, and its
index in the tower is finite. So the tower is a branch group.

Every known infinite branch group is infinitely presented. The
Grigorchuk group, the Hanoi towers group, the Gupta-Sidki groups, the
Aleshin group, and the Basilica group have finite L-presentations
rather than finite presentations.

Kourovka Problem 15.13 asks whether an infinite finitely presented
branch group exists. It is open. It was posed by Bartholdi,
Grigorchuk, and Sunic. A finitely presented hybrid tower would answer
it. So the finite-presentation step is not a technical gap. It is an
open problem of the same difficulty as 15.13.

The known finitely presented self-similar groups are not branch. The
lamplighter has infinite local groups. The S-arithmetic groups have
infinite sections. The metabelian groups of Kochloukova-Sidki have an
infinite abelian normal subgroup. None of them is a branch group with
finite local groups.

Status: the hybrid tower is blocked at finite presentability. A
successful construction must avoid the branch-group regime, for
example by using infinite local groups or a non-branch action.

## 53. The S-arithmetic Borel twist

The branch barrier leaves one known family of finitely presented
self-similar groups: the S-arithmetic examples of Kochloukova and
Sidki. Their group is the projective Borel subgroup
\[
G=U(m,A)\rtimes Q,\qquad
A=\mathbb{F}_p[x^{\pm1},1/f_1,\dots,1/f_{n-1}],
\]
with \(Q=(\mathbb{F}_p^\times Q_0)^m\), not the full S-arithmetic
group. It is solvable, transitive self-similar, finite-state, and
finitely presented for \(n\ge2\).

For \(m=2\), \(G=A\rtimes Q\) is metabelian with \(Q=\langle x,y\rangle
\cong\mathbb{Z}^2\), where \(x\) acts by multiplication by \(x\) and
\(y\) by multiplication by \(1+x\). Conjugation by \((g,r)\) sends
\((f,q)\) to
\[
(r f+(1-q)g,\ q).
\]
For \(q=1\) the class is the multiplicative \(Q\)-orbit
\(\{x^i(1+x)^j f\}\). There are \(p^{N+1}\) polynomials of degree at
most \(N\), and the orbit size is at most the number of monomials
\(x^i(1+x)^j\) of degree at most \(N\), which is \(O(N^2)\). So the
number of \(q=1\) classes is at least \(p^{N+1}/O(N^2)\), exponential
in \(N\).

The Frobenius twist \(\phi\colon x\mapsto x^p\) sends \(x^k\) to
\(x^{pk}\). On monomials of degree at most \(N\) its orbit size is
\(O(\log_p N)\). It merges at most a logarithmic factor. The number of
twisted \(q=1\) classes is still \(p^{N+1}/(N^2\log N)\), exponential
in \(N\).

The group has finite coefficients, so the exponential distortion
mechanism of Baumslag's torsion-free group is unavailable. The
metabelian lamplighter inside it has polynomial distortion by
Davis-Olshanskii. The word length of a class of degree \(N\) is
polynomial in \(N\). Hence the class growth in the word metric is
exponential.

The S-arithmetic Borel twist fails for the same quantitative reason as
the \(PSL\) tower: the twist order is logarithmic in the class count.
The branch barrier remains the fundamental obstruction for the
finite-local-group tower.

Status: the S-arithmetic Borel route is closed. The branch barrier and
the logarithmic twist order together close the self-similar
constructions considered so far.

## 54. Conjugacy components in the Rattaggi group

The Rattaggi group is identified with the vertices of
\(T_{12}\times T_8\). A normal form is a pair \((h,v)\) of reduced tree
paths, and the word length is \(|h|+|v|\). The square-relation
rewriting reduces all 24 defining relators to the identity, and the
sphere counts \(20,284,3572,42428,488660,5528924\) match the
convolution of the tree spheres exactly.

The conjugacy component counts on the balls are
\(1,10,65,501,3073,25945\) for \(n=0,\dots,5\), with new components by
minimal length \(1,9,55,436,2572,22872\). The component count grows by
a factor of about 8.4 from \(n=4\) to \(n=5\), while the ball grows by
about 11.5. The upper bound is exponential.

Each component is contained in a conjugacy class, so the component
count is an upper bound on the number of classes represented in the
ball. The true class count lies between the polynomial
translation-length lower bound and this exponential upper bound. The
data is consistent with exponential conjugacy growth, and hence with
Guba-Sapir, but does not prove it. A proof needs a conjugacy invariant
with exponentially many values or a lower bound on the class count.

Status: the Rattaggi group remains a candidate. The computation gives
an exponential upper bound and a polynomial lower bound, not a proof.

## 55. Family landscape and the source-channel-distortion synthesis

The three-axis construction was applied to the whole campaign. The
campaign has 91 families and 283 level rows, 269 with all three
coordinates. The tier means are:

| tier | label | families | levels | mean alpha | mean iota | mean q | mean index | mean volume |
|---|---|---|---|---|---|---|---|---|
| 1 | binary automata | 65 | 195 | 0.777 | 0.201 | 0.282 | 0.878 | 0.039 |
| 2 | generalized Grigorchuk | 13 | 52 | 0.657 | 0.320 | 0.285 | 0.810 | 0.057 |
| 3 | alternating wreath towers | 4 | 3 | 0.260 | 0.170 | 0.043 | 0.316 | 0.002 |
| 4 | growing rank | 1 | 19 | 0.195 | 0.258 | 0.124 | 0.363 | 0.005 |
| 5 | branch groups | 5 | 12 | 0.560 | 0.380 | 0.299 | 0.751 | 0.064 |
| 6 | fiber tower | 2 | 2 | 0.390 | 0.038 | 0.141 | 0.416 | 0.002 |
| 7 | free-like | 1 | 0 | - | - | - | - | - |

The strongest correlations over the complete rows are

* \(\log_2|G|\) versus expected defect, Pearson \(0.978\),
* \(\alpha\) versus index, \(0.932\),
* number of classes versus expected defect, \(0.916\),
* \(\alpha\) versus expected defect, \(-0.856\),
* \(\alpha\) versus \(\log_2|G|\), \(-0.704\) with Spearman \(-0.910\),
* \(\alpha\) versus \(\iota\), \(-0.479\) with Spearman \(-0.526\),
* \(\iota\) versus \(q\), \(-0.049\),
* \(q\) versus \(\log_2|G|\), \(-0.398\).

Alpha decreases with level in 64 of the 81 families with at least
three complete levels and increases in 6. Iota decreases in 27 and
increases in 32. \(q\) decreases in 38 and increases in 35. The
growing-rank family, the only long series with 19 levels, has slopes
alpha \(-0.010\), iota \(0.013\), \(q\) \(-0.010\), index \(-0.001\).
The index is nearly flat because the axes compensate.

The new families are cataloged separately. PSL(2,4) wr PSL(2,4) has
286 classes and 181 twist orbits. PSL(2,8) wr PSL(2,8) has 30,172
classes and 10,204 twist orbits. \(A_6\wr A_5\) has 868 classes and
486 twist orbits. The Rattaggi group has conjugacy component counts
\(1,10,65,501,3073,25945\). None has a complete three-axis profile
yet.

**The synthesis.** The obstructions are the failure modes of one
source-channel-distortion inequality. For finite quotients \(Q_n\), a
twist of order \(f_n\), and a word length \(L_n\) for the classes,
let
\[
H_n=\log c_n,\qquad K_n=\log f_n,\qquad D_n=L_n.
\]
The twist identifies at most \(f_n\) classes per orbit, so the twisted
class count is at least \(c_n/f_n\) and the twisted class growth rate
is at least \((H_n-K_n)/D_n\). The twist succeeds only if this rate
tends to zero.

There are three ways to make it vanish, plus a presentation barrier
before the inequality:

1. **Channel too small.** \(H_n\) grows faster than \(K_n\) and
   \(D_n\) is polynomial. The field-orbit formula is the exact case:
   \(c_n=q+1\), \(f_n=\log_2 q\), so \(q/\log q\) orbits remain. The
   fixed \(A_6\) tower is the extreme case \(K_n=0\) on the top
   quotient. The necklace theorem is the same inequality with the
   shift as a finite-capacity channel.
2. **Support constraint.** A two-class group has \(c_n=2\), so the
   rate inequality is vacuous. The obstruction is a conserved label,
   the order invariant. The channel cannot change the label. This is
   a support constraint on the source alphabet, not a rate
   constraint.
3. **Distortion too small.** The rate can vanish only if \(D_n\)
   grows exponentially. The torsion obstruction says the known
   exponential-distortion mechanism needs unbounded torsion-free
   coefficients. Finite local groups give bounded coefficients and
   polynomial \(D_n\), so the rate stays positive. The S-arithmetic
   Borel group is the same: finite coefficients, polynomial
   distortion, logarithmic twist.
4. **No finite presentation.** The branch tower is a branch group,
   and a finitely presented branch group is Kourovka 15.13, open.
   Every known branch group is infinitely presented.

The three-axis data is the empirical shadow of the inequality.
\(\alpha\) is the normalized source entropy, \(\iota\) the extension
or channel information, and \(q\) the thermodynamic distortion cost.
The landscape shows the expected signatures: \(\alpha\) decreases with
group order, \(\alpha\) and \(\iota\) trade off, and the index is
dominated by \(\alpha\).

Status: this is a synthesis, not a theorem. The orbit bound is
rigorous for each finite quotient. Making the principle a theorem
needs a uniform distortion bound and a support-label theorem. The
individual obstruction notes supply the cases. The tables are
`family_landscape`, `family_tier_summary`,
`family_axis_correlation`, and `family_catalog`. The report is
`data/FAMILY_LANDSCAPE.md`.

**Exact identification with the three-axis construction.** The source
entropy and the channel capacity are the numerators of \(\alpha\) and
\(\iota\):
\[
\alpha_n=\frac{\log_2 k(G_n)}{\log_2|G_n|},\qquad
\iota_n=\frac{\log_2|\mathrm{Im}(G_{n-1}\to\mathrm{Sym}(N_n))|}
{\log_2|G_n|}.
\]
The numerator of \(\iota_n\) is the size of the image of the action of
the quotient on the level kernel \(N_n\). That image is the channel.
The alpha-iota trade-off in the landscape is the source-channel
tension. The only tier with mean iota above mean alpha is the
growing-rank family, which is also the only long level series with a
flat index. This is the information-theoretic reason it is the most
promising place to look for a twist, even though it is not itself a
twist tower.

## 56. Information-theoretic laws, flipped

The three-axis construction can be run in reverse. Treat
\(\alpha\), \(\iota\) and \(q\) as primitive capacities and derive
group-theoretic constraints.

The central law is the class-information sandwich. For an extension
\(1\to N\to G\to Q\to1\) with action image
\(A=\operatorname{Im}(Q\to\operatorname{Sym}(N))\),
\[
\alpha(N)-\iota(G)\le\alpha(G)\le
\frac{\log_2|N|}{\log_2|G|}
+\alpha(Q)\frac{\log_2|Q|}{\log_2|G|}.
\]
The lower bound is the orbit bound. \(A\) can identify at most
\(|A|\) classes of \(N\), so at least \(k(N)/|A|\) survive. The upper
bound is the counting bound \(k(G)\le|N|k(Q)\).

The other laws are:

* Normalization: \(0\le\alpha(G)\le1\), equality iff \(G\) is
  abelian.
* Defect:
  \(D=\log_2 k(G)-H(G)
  =D_{\mathrm{KL}}(\text{uniform}\|\text{class-size distribution})
  \ge0\).
* Channel bound:
  \(\iota(G)\le\log_2|\operatorname{Aut}(N)|/\log_2|G|\).
* Source-channel criterion: if \(\alpha(N)>\iota(G)\), then
  \(k(G)\ge2^{(\alpha(N)-\iota(G))\log_2|G|}>1\). The extension cannot
  merge all classes of the kernel.
* Distortion: the class count \(k(G)\) becomes class growth at the
  distortion length.
* Volume budget: \(V=\alpha\iota q\) is the
  source-channel-distortion product.

The upper bound of the sandwich was checked on all 156 campaign rows
where the kernel size and the consecutive class counts are known. It
holds on 156/156. The ratio
\(k(G_n)/(|N_n|k(G_{n-1}))\) ranges from 0.041 to 1.000. The lower
bound is not checked because the campaign stores the kernel size but
not the kernel class count.

The flip gives design constraints:

* To force \(k(G)\) small, the channel must satisfy
  \(|A|\ge k(N)/k(G)\).
* The class count is at most \(|N|k(Q)\). No action can exceed the
  counting bound.
* If the kernel is class-rich and the action image is small, the
  extension is necessarily class-rich. The field-orbit obstruction is
  the case \(k(N)=q+1\), \(|A|=f\).
* The defect is nonnegative. A construction cannot make the class
  distribution more uniform than uniform.
* The volume is budget-limited. The campaign maximum is 0.134.

Status: laws 1 to 6 are theorems from the definitions and the
orbit-stabilizer theorem. The volume budget is empirical. The exact
reverse classification would need a converse to the sandwich and a
distortion theorem. The growing-rank family is the only campaign tier
in the channel-rich regime \(\iota>\alpha\), which is where the laws
predict a twist has room to work. The tables are
`information_laws` and `information_law_checks`. The report is
`data/INFORMATION_LAWS.md`.

## 57. Pushing groups from the information theory

The information laws were used as a search criterion on the small-group
extension data. The data covers every proper nontrivial normal subgroup
of every group of order 8 to 64, with 22,294 rows over 556 groups.

The class-information sandwich holds on every row. The lower bound is
never tight. The upper bound is tight in 6,820 rows. The smallest lower
gap is 0.022.

222 rows are channel-rich, \(\iota>\alpha(E)\). They live in 80
distinct groups. The structural pattern is sharp:

* 221 of 222 have a non-abelian kernel.
* 201 of 222 have quotient order 2 or 3.
* 163 of 222 are split extensions.
* The top 10 rows have faithful action, \(|A|=|E|\).

The top rows are:

| group | order | kernel | \(k(E)\) | \(k(K)\) | \(k(Q)\) | \(|A|\) | \(\alpha\) | \(\iota\) | \(\iota-\alpha\) |
|---|---|---|---|---|---|---|---|---|---|
| 52,3 | 52 | 26 | 7 | 8 | 2 | 52 | 0.492 | 1.000 | 0.508 |
| 36,9 | 36 | 18 | 6 | 6 | 2 | 36 | 0.500 | 1.000 | 0.500 |
| 24,12 | 24 | 12 | 5 | 4 | 2 | 24 | 0.506 | 1.000 | 0.494 |
| 42,1 | 42 | 14 | 7 | 5 | 3 | 42 | 0.521 | 1.000 | 0.479 |
| 20,3 | 20 | 10 | 5 | 4 | 2 | 20 | 0.537 | 1.000 | 0.463 |
| 54,5 | 54 | 18 | 10 | 6 | 3 | 54 | 0.577 | 1.000 | 0.423 |
| 60,8 | 60 | 30 | 12 | 9 | 2 | 60 | 0.607 | 1.000 | 0.393 |

The laws select large-action semidirect products: a non-abelian kernel,
a small quotient, and an action that sees much of the group. The top
rows are the faithful case. These groups maximize the channel per
class. They are the small-group extremals that a twist construction
would want to imitate.

The growing-rank family is the campaign's large-scale shadow of the
same regime. It is the only campaign tier with mean \(\iota>\alpha\).
The search says the small-group version of that regime is the
large-action semidirect product.

Status: the search is a selection principle, not a construction. A
channel-rich extension is necessary for a class-merging construction,
not sufficient. The labels and the distortion still have to match. The
tables are `information_search_rows`, `information_search_groups`, and
`information_search_extremes`. The report is
`data/INFORMATION_SEARCH.md`.

## 58. Feeding finitely presentable families

A new tier 8 was added to the campaign: 18 finite simple groups with
class information only.

| group | order | classes | \(\alpha\) |
|---|---|---|---|
| PSL(2,2) | 6 | 3 | 0.613 |
| PSL(2,3) | 12 | 4 | 0.558 |
| PSL(2,4) | 60 | 5 | 0.393 |
| PSL(2,5) | 60 | 5 | 0.393 |
| A_5 | 60 | 5 | 0.393 |
| PSL(3,2) | 168 | 6 | 0.350 |
| A_6 | 360 | 7 | 0.331 |
| PSL(3,3) | 5616 | 12 | 0.288 |
| A_7 | 2520 | 9 | 0.281 |
| PSL(4,2) | 20160 | 14 | 0.266 |
| A_8 | 20160 | 14 | 0.266 |
| PSL(3,5) | 372000 | 30 | 0.265 |
| A_9 | 181440 | 18 | 0.239 |
| PSL(3,4) | 20160 | 10 | 0.232 |
| A_10 | 1814400 | 24 | 0.221 |
| PSL(4,3) | 6065280 | 29 | 0.216 |
| A_11 | 19958400 | 31 | 0.204 |
| A_12 | 239500800 | 43 | 0.195 |

The tier mean is 0.317, the median 0.273, the maximum 0.613. The
values decrease with order, the same alpha-order law seen in the
complete campaign. The tier is alpha-only. It contributes to the alpha
distribution but not to the iota/q correlations.

The feed file `data/finite_families.tsv` accepts more rows:

    name, level, order, classes, alpha, iota, q, status

Alpha is computed from classes and order if empty. Iota and q are
optional. The builder `build_finite_family_feed.py` writes tier 9,
"finite presentable", and updates the campaign family summary. The
build order is campaign, feed, landscape.

Status: tier 8 is recorded. The full three-axis version of a finite
simple family needs an extension action for iota and a Gibbs spectrum
for q. The feed is ready for both alpha-only and complete rows.

## 59. Finitely presentable sequences and infinite constructions

The feed was populated with three finitely presentable sequences:

* \(S_n\), \(n=2,\dots,20\) (19 levels),
* \(A_n\), \(n=3,\dots,20\) (18 levels),
* \(PSL(2,q)\), \(q=2,3,4,5,7,8,9,11,13,16\) (10 levels).

Tier 9 has 3 families and 47 alpha-only levels. The tier mean alpha is
0.327, the median 0.309, the maximum 1.0 (the abelian \(S_2\) and
\(A_3\)). The family means are \(S_n\) 0.309, \(A_n\) 0.275 and
\(PSL(2,q)\) 0.397. The sequences show the alpha-order law: \(S_{20}\)
alpha 0.152, \(A_{20}\) alpha 0.139, \(PSL(2,16)\) alpha 0.341.

The feed overlaps the tier 8 rows: \(A_5,\dots,A_{12}\) and
\(PSL(2,2),\dots,PSL(2,5), A_6\) are counted again under the sequence
names. The duplicates are alpha-only and do not enter the iota/q
correlations.

A new table `infinite_constructions` records the infinite groups behind
the constructions, or the limits of the finite-level families. It has
20 rows:

* 10 finitely presented: Rattaggi \(\Sigma\) (10 gens, 24 rels,
  deficiency \(-14\)), Rattaggi \(\Sigma_0\) (3 gens, 62 rels,
  deficiency \(-59\), total relation length 4866), the S-arithmetic
  Borel group (type \(F_n\)), the lamplighter (2,2,0), the Baumslag
  group (3,3,0), Houghton \(H_n\) for \(n\ge3\), Thompson \(F\)
  (2,2,0), the free group \(F_2\) (2,0,2), \(BS(1,2)\) (2,1,1), and
  the Heisenberg group (3,3,0).
* 5 finite L-presentations: Grigorchuk, Hanoi, Gupta-Sidki, the
  alternating tower, and the PSL hybrid tower.
* 2 finite-level families: growing rank \(A_5\wr S_n\) and the fiber
  tower.
* 3 open or non-finitely-presented limits: the HNN stationary ansatz,
  the HNN fixed target, and the Burger-Mozes universal group.

The presentation split matters for the axes. The finitely presented
rows are where the word metric and the class-growth question are well
posed for the whole group. Their conjugacy growth is often known
exponentially, or open for Rattaggi. The finite L-presentation rows are
the branch and self-similar families: the finite levels have three-axis
data, but the limit is infinitely presented. The open rows are the HNN
limits and the universal product-of-trees group. The growing-rank family
is finite at every level but has no finitely generated infinite limit.

Status: tier 9 and the infinite-construction table are recorded.
Unknown presentation entries are marked. The next feed is any new
infinite construction with a finite presentation and a known
finite-level profile.

## 60. Reverse maps from the manifold to groups

The forward map \(G\mapsto(\alpha,\iota,q)\) is many-to-one. Three
inverse layers were built on the 88 families with complete three-axis
profiles.

The metric is the Gaussian Fisher metric \(\Sigma^{-1}\), estimated
from the family mean profiles. The mean is \((0.719,0.226,0.271)\),
the covariance condition number is 6.96.

The tier centroids are:

| tier | label | families | alpha | iota | q | radius |
|---|---|---|---|---|---|---|
| 1 | binary automata | 65 | 0.777 | 0.201 | 0.282 | 4.013 |
| 2 | generalized Grigorchuk | 13 | 0.657 | 0.320 | 0.285 | 1.575 |
| 3 | alternating wreath towers | 3 | 0.260 | 0.170 | 0.043 | 1.048 |
| 4 | growing rank | 1 | 0.195 | 0.258 | 0.124 | 0.000 |
| 5 | branch groups | 5 | 0.560 | 0.380 | 0.299 | 2.081 |
| 6 | fiber tower | 1 | 0.390 | 0.038 | 0.141 | 0.000 |

The leave-one-out nearest-centroid accuracy is 52/88 (59.1%). Tier 1
recovers 42/65, tier 2 8/13. Tier 5 is absorbed by tier 2 (0/5). Tier
4 and tier 6 are absorbed by tier 3. The three axes do not separate
branch groups from generalized Grigorchuk groups.

The structural regressions are
\[
\log_2|G|\approx 62.93-65.99\alpha-35.34\iota-0.06q,\quad R^2=0.618,
\]
\[
\log_2 k\approx 13.72-12.37\alpha-3.09\iota+0.57q,\quad R^2=0.591.
\]
The negative alpha coefficient is the alpha-order law in reverse.

The grid has 74 occupied cells out of 1000, with mean fibre
multiplicity 3.22 families per occupied cell and a largest fibre of 21
families. The canonical representative is the smallest-order group in
the cell. It is a section choice, not a canonical inverse.

Demo queries:

* \((0.20,0.26,0.12)\to\) growing_rank_A5, distance 0.005.
* \((0.80,0.20,0.28)\to\) an automaton, distance 0.199.
* \((0.56,0.38,0.30)\to\) grig_122, distance 0.742, not a branch group.
* \((0.20,0.15,0.05)\to\) A6_tower, distance 0.450.

Status: the inverse is a correspondence, not a function. The
channel-rich point is recovered almost exactly. The branch region
overlaps the Grigorchuk region, so the branch property is not encoded
in the three axes alone. The structural regressions are coarse. A true
inverse would need a classification of the fibres. The tables are
`reverse_atlas_families`, `reverse_atlas_tiers`, `reverse_atlas_grid`,
and `reverse_atlas_queries`. The report is `data/REVERSE_ATLAS.md`.

## 61. A universal extension construction and its fitted inverse

The construction is the blueprint behind the sandwich. An object
\(U(n,x,y)\) is an extension
\[
1\to N\to G\to Q\to1
\]
with \(n=\log_2|G|\), \(x=\log_2 k(N)\), \(y=\log_2|A|\) for
\(A=\operatorname{Im}(G\to\operatorname{Aut}(N))\), and the
maximal-merging section \(k(G)=k(N)/|A|\). The axes are
\[
\alpha=(x-y)/n,\qquad \iota=y/n.
\]
The inverse fits \(n\) from \((\alpha,\iota,q)\), then sets
\[
y=\iota n,\qquad x=\min((\alpha+\iota)n,n).
\]
The cap is the feasibility condition \(k(N)\le|N|\le|G|\). When the
raw value exceeds \(n\), the kernel is abelian and the target class
count lies above the orbit bound, which the sandwich still allows.

The primary fit is a log-quadratic response surface for
\(\log_2 n\):
\[
\begin{aligned}
\log_2 n={}&9.202-15.975\alpha-3.748\iota+0.957q
+6.323\alpha^2+1.726\iota^2\\
&-13.175q^2+7.085\alpha\iota+9.476\alpha q-2.307\iota q.
\end{aligned}
\]
The fit has \(R^2=0.881\) on \(n\), \(R^2=0.956\) on \(\log_2 n\),
leave-one-out RMSE 6.708 and MAE 1.807 bits. The direct linear,
quadratic and log-linear fits are in the table for comparison.

Per-tier leave-one-out MAE is 0.417 for tier 1, 0.372 for tier 2,
15.612 for tier 3, 51.624 for tier 4, 2.765 for tier 5 and 14.749 for
tier 6. The model is accurate for the large tiers and poor for the
small and long ones. Tier 4 is the growing-rank family, whose order
grows without bound with the level, so a family-mean response surface
cannot capture it.

Demo inverses:

* channel-rich \((0.20,0.26,0.12)\): \(n=59.85\), \(x=27.11\),
  \(y=15.44\), \(\log_2 k(G)=11.67\), nearest growing_rank_A5.
* alpha-rich \((0.80,0.20,0.28)\): \(n=4.44\), \(x=4.44\),
  \(y=0.89\), nearest an automaton.
* branch \((0.56,0.38,0.30)\): \(n=8.01\), \(x=7.53\), \(y=3.04\),
  nearest gs3.
* low-volume \((0.20,0.15,0.05)\): \(n=65.87\), \(x=23.06\),
  \(y=9.88\), nearest A6_tower.
* high-alpha \((0.90,0.05,0.60)\): \(n=1.95\), positive, nearest an
  automaton.
* infeasible cap \((0.95,0.15,0.30)\): \(x_{\text{raw}}=4.15>n=3.78\),
  so the cap triggers.

Status: the blueprint is a structural interpolation and extrapolation
template, not an existence theorem. The log model keeps the predicted
order positive, but the errors are large for the long and small tiers.
The \(q\) axis is an input, not predicted by the construction. The
tables are `universal_construction` and `universal_inverse_demos`.

## 62. The mixture diagnostic

A single response surface is not general enough because the atlas has
several regimes. The first attempt was a Gaussian mixture over the 88
family profiles. The number of components was selected by
leave-one-out error over \(K=2,\dots,6\) and diagonal or tied
covariance, not by BIC. BIC overfits this small, unbalanced sample.

The selected model is three diagonal components. The components are:

| comp | weight | alpha | iota | q | tiers |
|---|---|---|---|---|---|
| 0 | 0.461 | 0.659 | 0.352 | 0.283 | automata 26, Grigorchuk 11, branch 4 |
| 1 | 0.425 | 0.710 | 0.150 | 0.246 | automata 29, alternating 3, Grigorchuk 2, fiber 1, growing rank 1, branch 1 |
| 2 | 0.113 | 0.994 | 0.000 | 0.321 | automata 10 |

The component means are broad and they mix tiers. The anchors,
chosen as the families closest to the component means, are
\(a3\_51cf03e065\), \(a3\_133b74f455\) and \(a3\_09103e5838\), all
automata. The anchor assignment is therefore not a meaningful
constructive mixture. The components do not separate the branch and
Grigorchuk families, and they do not isolate the growing-rank family.

The mixture's local experts have leave-one-out MAE 1.951 and RMSE
7.628, slightly worse than the single blueprint's MAE 1.807 and RMSE
6.708. The structural inverse therefore continues to use the single
blueprint for the order and class coordinates. The mixture is used
only as a gating diagnostic.

Status: the data-driven mixture is a diagnostic, not the general
construction. It shows that the atlas does not decompose into clean
constructive regimes at the current resolution. A genuinely general
construction needs explicit components with exact axes, not more
Gaussian components. The Frobenius-times-cyclic component is the first
validated piece. The wreath-product component is the next piece, but
its exact class count and action image need a separate validation,
especially because the campaign's alternating tower groups are not the
full wreath products. The tables are `mixture_components`,
`mixture_family_responsibilities`, `mixture_inverse_demos` and
`mixture_grid`. The registry status is diagnostic.

## 63. Persistent homology of the family profiles

The 88 family mean profiles were whitened with the Gaussian Fisher
metric, so the alpha complex of the whitened points is the alpha
complex in the Mahalanobis metric. The filtration value of a simplex
is its miniball radius, not its circumradius. The circumradius version
produced near-degenerate tetrahedra with radii up to \(3.2\times10^7\)
and a spurious H1 integral of \(3.8\times10^8\). The miniball version
has a full complex with \(H_1=H_2=0\) and a meaningful scale.

The Delaunay complex has 575 edges, 957 triangles and 469 tetrahedra.
The Betti curves are:

* \(H_0\) falls from 80 to 1 as \(\alpha\) grows.
* \(H_1\) is zero at small scales, rises to a maximum of 8 at
  \(\alpha=0.454\), and returns to zero at the full complex. It is
  positive roughly between 0.21 and 0.55, with a gap.
* \(H_2\) is zero except for isolated short-lived bars of 1 at a few
  scales.
* At \(\alpha=3.19\), the full complex has \(H_1=H_2=0\).

The bootstrap used 30 runs with Gaussian noise \(\sigma=0.05\) in the
whitened coordinates. The maximum \(H_1\) is \(7.83\pm1.39\), range 6
to 11, and \(H_1>0\) in every run. The original 8 is inside the
distribution. The \(H_1\) integral is 2.861 original versus
\(2.028\pm0.175\) bootstrap. The loops are stable to noise and more
persistent in the original than under perturbation.

The loops live at the scale of the family separations,
\(\alpha\in[0.2,0.55]\). They are the quantitative version of the empty
regions in the reverse atlas. \(H_2\) is absent, so the data is
loop-like, not cavity-like. The loops are stable in the current
88-family sample, but more families could fill them. The noise
bootstrap does not test new samples, so the holes are missing-regime
candidates, not proved gaps.

Status: the topology is computed with a correct miniball filtration.
The next step is to extract cycle representatives and identify the
families that bound each loop, then match them to the empty regions of
the reverse atlas. The tables are `manifold_topology_summary`,
`manifold_topology_betti` and `manifold_topology_bootstrap`. The report
is `data/MANIFOLD_TOPOLOGY.md`.

## 64. Local Fisher metric and curvature

The global Gaussian Fisher metric is constant across the three-axis
space, so its curvature is zero. A point-dependent metric is
\[
g(P)=\Sigma_h(P)^{-1},
\]
where \(\Sigma_h(P)\) is the \(k\)-nearest-neighbour Gaussian kernel
covariance, with \(k=15\) and bandwidth equal to the 15th distance.
The manifold is whitened by the global covariance, and the metric is
evaluated on a \(16^3\) grid, smoothed with Gaussian \(\sigma=0.8\)
and differentiated by finite differences. The curvature code was
validated on stereographic \(S^3\): scalar curvature 5.962 and
\(K_{12}=0.994\).

Of the 4096 grid points, 2744 are valid (67%). The median local
condition number is 10.6 and the maximum 254. The scalar curvature has
mean \(-0.454\), median \(-0.154\), range \(-11.33\) to \(3.15\), and
is positive at 40.6% of the valid points. The sectional curvatures
are slightly negative on average: \(K_{12}\) (alpha-iota) \(-0.124\),
\(K_{13}\) (alpha-\(q\)) \(-0.039\), \(K_{23}\) (iota-\(q\))
\(-0.040\). The positive fractions are 41.6%, 47.8% and 38.8%.

By nearest tier:

| tier | valid points | mean scalar | positive fraction |
|---|---|---|---|
| binary automata | 1503 | -0.473 | 0.405 |
| branch groups | 661 | -0.250 | 0.492 |
| alternating towers | 340 | -0.440 | 0.321 |
| fiber tower | 128 | -0.343 | 0.336 |
| generalized Grigorchuk | 39 | +0.125 | 0.718 |
| growing rank | 73 | -2.486 | 0.027 |

The manifold is mostly negatively curved, with a strongly saddle-like
channel-rich/growing-rank pocket and a small positively curved
Grigorchuk pocket. The branch region is nearly balanced. The automata
and towers are mildly negative.

The bootstrap used 20 runs with Gaussian noise \(\sigma=0.05\). Mean
sign agreement with the original is 0.902, 83.9% of the valid points
have sign agreement at least 0.8, and the median bootstrap standard
deviation of the scalar is 0.205. The sign map is reliable at most
points, but the magnitudes are noisy.

Status: the local metric and curvature are computed and validated. The
global metric is flat; the local metric has genuine curvature. The
curvature separates the channel-rich region (negative) from the
Grigorchuk region (positive), with the branch and automata regions near
zero or mildly negative. The next step is the shape operator in the
full feature space, which needs the embedding and the normal bundle.
The tables are `local_fisher_metric`, `local_fisher_curvature` and
`local_fisher_summary`. The report is
`data/LOCAL_FISHER_CURVATURE.md`.

## 65. Shape operator in the full information space

The local Fisher metric of Section 64 is intrinsic. The shape operator
asks how the three-axis manifold bends in the larger information
space. The ambient space is
\[
(\alpha,\iota,q,H_c,D,m_2,H_g,K),
\]
the three axes plus class entropy, expected defect, second moment,
Gibbs entropy and Kubo-Mori bits. Of the 88 families, 78 have all
eight features. They are 65 binary automata and 13 generalized
Grigorchuk families, so the embedding describes the automata region of
the atlas, not all nine tiers.

The five extra coordinates are fitted as quadratic functions of the
three axes. The quadratic \(R^2\) is 0.870 for \(H_c\), 0.956 for
\(D\), 0.731 for \(m_2\), 0.392 for \(H_g\) and 0.320 for \(K\). The
fit residual is 0.55 standard deviations on average and 1.23 at the
worst family. The ambient metric is the regularized inverse
correlation matrix of the eight standardized features, with ridge
\(0.01\). Its condition number is 98.45. The tangent space is spanned
by the three derivatives of the embedding, and the normal space is
its orthogonal complement in this metric.

On a \(24^3\) grid inside the convex hull, 1468 points are valid. The
second fundamental form has
\[
|II|^2=1.295\ (1.067),\qquad |H|^2=0.137\ (0.120),
\]
with medians in parentheses. The trace part \(3|H|^2\) is 0.411 and
the trace-free part \(|II|^2-3|H|^2\) is 0.884. The Gauss scalar
\(R=9|H|^2-|II|^2\) has mean \(-0.064\), range \(-1.202\) to
\(0.709\), and is positive at 52% of the points. The induced scalar
curvature has mean \(-0.063\).

The mean-direction principal curvatures are 0.034, 0.234 and 0.783.
The smallest is positive at 77% of the points. The middle and largest
are positive at every point. All three are positive at 77% of the
points. The manifold bends toward the mean normal along two principal
directions and is nearly flat along the third.

The Gauss equation is the consistency check. The absolute error
between the induced scalar curvature and \(9|H|^2-|II|^2\) is 0.010
on average and 0.083 at the worst point. This validates the second
fundamental form, the normal bundle and the sign convention.

Two sensitivity checks were run. First, with the standardized
Euclidean ambient metric the bending is weaker, with
\(|II|^2=0.497\), \(|H|^2=0.046\), and the principal curvatures
\(-0.037, 0.135, 0.525\). The middle and largest remain positive at
98% and 100% of the points. The smallest is positive at 53.5%. The
pointwise pattern changes, with Spearman correlation \(-0.374\) for
\(|H|^2\) and 0.008 for \(|II|^2\). The sign pattern of the two larger
curvatures is robust, the magnitudes and the spatial ranking are not.
The shape operator is metric-dependent.

Second, dropping \(H_g\) and \(K\) leaves a six-dimensional ambient
space with only the three coordinates of quadratic \(R^2\) above 0.7.
The result is \(|II|^2=1.117\), \(|H|^2=0.141\), with Spearman
correlation 0.963 for \(|II|^2\) and 0.946 for \(|H|^2\) against the
eight-dimensional computation. The two weak coordinates add noise,
not structure.

At the family points, the binary automata have mean \(|II|^2=1.014\),
\(|H|^2=0.112\), principal curvatures \(0.022, 0.250, 0.655\), and
all three positive at 60% of the families. The generalized Grigorchuk
families have \(|II|^2=0.682\), \(|H|^2=0.069\), principal curvatures
\(-0.019, 0.198, 0.575\), and all three positive at 23%. The
Grigorchuk pocket is the least bent and the only one where the
smallest principal curvature is negative on average.

The manifold is extrinsically bent but nearly intrinsically flat. The
total bending is order one and its trace-free part is about twice the
trace part, but the Gauss scalar is small because the two
contributions nearly cancel. Two principal curvatures are positive at
essentially every point and the third mixes sign. The local Fisher
curvature of Section 64 was negative on average under a different
metric, with mean \(-0.454\). The induced scalar curvature here is
near zero and changes sign. The two metrics do not give comparable
magnitudes. They agree only that the automata bulk has no large,
stable positive scalar curvature.

Status: the shape operator is computed and validated by the Gauss
equation. The main limitation is coverage. Only the automata and
Grigorchuk tiers have all eight features, so the computation is a
two-tier embedding, and the quadratic fit has a sizable residual. The
next step is to extend the full-feature coverage, either by computing
the missing features for the tower, fiber and finite tiers, or by
using a reduced embedding on the tiers where only the three axes are
present. The tables are `shape_operator_embedding`,
`shape_operator_families`, `shape_operator_grid` and
`shape_operator_summary`. The report is `data/SHAPE_OPERATOR.md`.

## 66. The universal presentation group and the meaning of the map

The ambient object is the free group
\[
F_r=\langle s_1,\dots,s_r\mid\ \rangle
\]
of rank \(r=10\). It is finitely presented and it is the initial
object of the category of \(r\)-marked groups. Every group generated
by at most \(r\) elements is a quotient \(F_r\to G\). A quotient is
determined by a normal subgroup \(N\triangleleft F_r\), so the set of
\(r\)-marked groups is the set of normal subgroups of \(F_r\) with the
Chabauty topology, the space of marked groups. The unbounded version
\(F_\infty\) is the universal presentation group for all countable
groups, at the price of not being finitely presented.

A manifold point \(P\) maps to the marked quotient
\[
\Phi(P)=[F_r/N_P],
\]
where \(N_P\) is the normal closure of the presentation of the group
at \(P\). The map is defined on marked presentations. The three-axis
data is recovered from the quotient through the atlas profile. The
plain presentation does not determine \(q\), which needs a generating
set and a Gibbs potential, so the full object is a weighted marked
quotient \((F_r/N_P,S_P,w_P)\).

The interpretation has four layers. First, \(F_r\) is syntax and
\(N_P\) is semantics. The free group is the space of words with no
relations, and the normal subgroup is the set of relations that turns
a word into the group at the point. Second, the three axes are
functionals on the quotient, not coordinates inside the group. They
measure how the relations merge conjugacy classes, how large the
extension image is, and how the Gibbs measure spreads. Third, the map
is a section of the invariant map. It chooses one presentation with
the given invariant profile. It is not a bijection. Different points
can share a presentation, and different presentations can share a
point. Fourth, the map is discontinuous on the continuous manifold,
because the space of marked groups is totally disconnected. The
manifold is a discrete or dense chart of the marked-group space, and
the atlas is a finite sample of that chart.

The single-extension blueprint is the simplest three-axis-aware
section. For an extension \(1\to N\to G\to Q\to1\),
\[
x=\log_2 k(N)\le\log_2|N|,\qquad
y=\log_2|A|\le\log_2|Q|,
\]
with \(A=\operatorname{Im}(Q\to\operatorname{Sym}(N))\), so
\(x+y\le n\). In axis coordinates this is
\[
\alpha+2\iota\le1.
\]
This is the feasibility region of the maximal-merging section. It
holds for 113 of the 269 level rows (42.0%) and 24 of the 88 families
(27.3%). The alternating towers, the growing-rank family and the
fiber tower are fully feasible. The binary automata are feasible on
41% of the levels and 25% of the families, the generalized Grigorchuk
on 23% and 15%, the branch groups on 8% and 20%.

The boundary \(\alpha+2\iota=1\) is a phase boundary of the
presentation template, not of group existence. Points outside it have
class information above the maximal-merging lower bound. They need
non-maximal merging, an iterated extension, or a branch
\(L\)-presentation. The free group still presents them, but the
three-axis-aware section does not factor through a single
maximal-merging extension. A single extension with a non-maximal
action, such as a wreath product, can reach them.
The atlas splits into the single-extension region, which contains the
towers, and the non-maximal region, which contains the automata,
branch and Grigorchuk bulk. The branch part is the hardest, because
finitely presented branch groups are open (Kourovka 15.13).

Status: the universal presentation group, the marked-quotient map and
the feasibility classification are computed. The map is an
interpretation of the atlas as a chart of the marked-group space, with
the normal subgroup as the hidden variable. Section 67 builds the
non-maximal wreath-product template, which covers the rest of the
atlas on the two axes alpha and iota. The tables are
`presentation_group`, `presentation_feasibility` and
`presentation_summary`. The report is
`data/PRESENTATION_GROUP.md`.

## 67. The non-maximal wreath-product template

The single-extension blueprint of Section 66 assumes maximal merging,
\(k(G)=k(N)/|A|\). The feasibility line \(\alpha+2\iota=1\) is the
boundary of that assumption, not of single-extension existence. The
natural non-maximal template is the finite wreath product
\[
W(m,n)=C_m\wr S_n=C_m^n\rtimes S_n,
\]
with presentation
\[
\langle a_1,\dots,a_n,t_1,\dots,t_{n-1}\mid
a_i^m,\ [a_i,a_j],\ t_k^2,\ (t_kt_{k+1})^3,\ [t_k,t_l]\ (|k-l|>1),\
t_ka_kt_k^{-1}=a_{k+1},\ t_ka_{k+1}t_k^{-1}=a_k,\
t_ka_it_k^{-1}=a_i\ (i\notin\{k,k+1\})\rangle.
\]
The group has order \(m^nn!\), so it is finite and finitely presented
at every \((m,n)\), with \(2n-1\) generators and \(O(n^2)\) relators.

The class number follows from Clifford theory. The characters of the
abelian base are the multisets of \(n\) values in \(C_m\). The
stabilizer of a multiset with multiplicities \(c_1,\dots,c_m\) is a
product of symmetric groups, so
\[
k(m,n)=\sum_{c_1+\dots+c_m=n}\prod_i p(c_i),
\]
the coefficient of \(x^n\) in \((\sum_j p(j)x^j)^m\). The formula
matches GAP at \((2,1),(2,2),(2,3),(2,4),(2,5),(3,2)\) and \((4,2)\).
The coordinates are
\[
\log_2|W|=n\log_2 m+\log_2(n!),\qquad
\iota=\frac{\log_2(n!)}{\log_2|W|},\qquad
\alpha=\frac{\log_2 k(m,n)}{\log_2|W|}.
\]
The action image is \(S_n\), faithful for \(n\ge2\).

The grid \(2\le m\le12\), \(1\le n\le12\) has 132 points. Of these,
92% have \(\alpha+2\iota>1\), so the template lives mostly in the
region that the maximal-merging blueprint cannot reach. The nearest
grid point to the 88 atlas family means has median distance 0.044 in
\((\alpha,\iota)\), and 94% of the families lie within 0.10. On the
269 individual level rows the median distance is 0.022, with 78%
within 0.10.

By tier, the family-mean median distances are 0.047 for the binary
automata, 0.036 for the branch groups and 0.037 for the generalized
Grigorchuk families. On the level rows the medians are 0.017, 0.036
and 0.041, with 86%, 100% and 77% within 0.10. The alternating
towers, the fiber tower and the growing-rank family are not on the
grid, with distances 0.21 to 0.28. They have different fibers or a
growing rank and need their own level templates.

The result corrects the reading of Section 66. The maximal-merging
line is not an existence boundary for single extensions. A
non-maximal action merges fewer classes than the maximal bound, so
the class number stays high while the extension image is large. The
wreath products are single extensions with non-maximal action, and
they cross the line. The automata, branch and Grigorchuk level means
are close to the wreath grid, so their finite-level invariants are
wreath-product-like. The sequence over \(n\) is the level family. Its
inverse limit is \(C_m\wr S_\infty\), which is not finitely
presented. The finite levels are finitely presented, but the branch
limit is not. This is consistent with the open status of finitely
presented branch groups (Kourovka 15.13).

Status: the non-maximal template and its two-axis coverage are
computed and validated. The Gibbs coordinate \(q\) is not computed.
It needs the weighted orbital graph of the wreath product action, not
just the class number. The next step is to build that graph and
extend the coverage to \((alpha,iota,q)\). The exceptional tower and
growing-rank tiers also need their own level templates. The tables
are `wreath_template`, `wreath_coverage`, `wreath_level_coverage`,
`wreath_validation` and `wreath_summary`. The report is
`data/WREATH_TEMPLATE.md`.

## 68. The clean hold-out test

The clean test holds each of the 88 complete families out in turn and
refits the fitted models on the remaining 87. The wreath grid is not
refitted, because it comes from the class-number formula of Section
67. The sandwich is a theorem and is checked on the held-out levels.
The next-level alpha is fitted on the earlier levels of the same
family and tested on the last level, with a persistence baseline.

The order model is the log-quadratic fit of Section 66. The class
model uses the same features. The tier model is the nearest centroid
in the training Mahalanobis metric.

Results:

* Order: LOO MAE \(1.807\) bits, median absolute error \(0.458\),
  RMSE \(6.708\), LOO \(R^2=0.667\), bias \(-0.187\). Within 1 bit
  86%, within 2 bits 91%.
* Class count: LOO MAE \(0.552\) bits, median \(0.254\), \(R^2=0.593\).
  Within 1 bit 90%, within 2 bits 94%.
* Tier: exact 53.4%, coarse 63.6%.
* Wreath template: median distance \(0.044\), 94% within 0.10.
* Last-level alpha: MAE \(0.045\), persistence \(0.072\), sign
  accuracy 95.6%, slope model better than persistence on 58% of the
  families.
* Sandwich: 165 consecutive level pairs, zero upper-bound violations,
  ratio range 0.001 to 1.000.

The per-tier order errors explain the aggregate. The binary automata
have order MAE \(0.417\) bits and the generalized Grigorchuk families
\(0.372\), both with 100% within 2 bits and class MAE below 0.3 bits.
The branch groups have order MAE \(2.765\). The alternating towers,
the fiber tower and the growing-rank family have order errors 15.6,
14.7 and 51.6 bits. The aggregate 1.8-bit MAE is carried by these
outliers. The median 0.46 bits is the typical core error.

The tier confusion is mostly automata against Grigorchuk. The branch
tier overlaps both. The coarse grouping merges branch with Grigorchuk
and the fiber tower with the alternating towers, which raises the
exact 53.4% to 63.6%, but it does not fix the automata/Grigorchuk
confusion. The reverse atlas reports 59.1% with a slightly different
LOO scheme, so the two numbers are consistent within the protocol
difference.

The class result is partly algebraic. Since
\(\log_2 k(G)=\alpha\log_2|G|\) and \(\alpha\) is an input, the class
forecast mostly tests the order forecast. It is not an independent
class law. The order forecast and the wreath distance are the
independent tests.

The clean test passes the order, wreath, slope and sandwich
predictions. The tier forecast is partial. The test also makes the
boundary of the theory explicit: the core automata and Grigorchuk
tiers are predicted at about 0.4 bits, while the tower, fiber and
growing-rank tiers are not predicted by the current models. The
wreath template has the same boundary, with 100% within 0.10 on the
core and 0% on the exceptional tiers.

Status: the clean test is computed and the scorecard is stored. The
theory is a core theory with a validated order forecast, a
theory-derived wreath template, a strong within-family level-slope
law, and theorem-backed sandwich constraints. It does not yet predict
the exceptional tiers or the Gibbs axis. The next steps are the
weighted orbital graph for \(q\), and separate templates for the
alternating, fiber and growing-rank tiers. The tables are
`clean_test_predictions`, `clean_test_summary` and
`clean_test_scorecard`. The report is `data/CLEAN_TEST.md`.

## 69. The q-distortion margin and the Guba-Sapir candidate region

The source-channel-distortion synthesis of Section 55 gives the
twisted class growth lower bound
\[
\text{rate}\ge \frac{\alpha-\iota}{D},
\]
where \(D\) is the distortion length in units of \(\log_2|G|\). The
Gibbs coordinate \(q\) is the heat capacity of the Fisher-colored
orbital graph. The bridge hypothesis is
\[
D\ge \exp(q\log|G|),
\]
that is, the distortion exponent is at least \(q\). If the bridge
holds, the lower bound carries the exponent \(\alpha-\iota-q\). The
distortion margin is
\[
\delta=q-\alpha+\iota.
\]
When \(\delta>0\) the standard lower bound decays, so exponential word
growth does not force exponential conjugacy growth through this route.
When \(\delta\le0\) the bound still forces it.

The atlas splits sharply. Of the 88 complete families, 21 (24%) have
\(\delta>0\), and 73 of 269 levels (27%) do.

| tier | families | alpha | iota | q | delta | positive | min rate |
|---|---|---|---|---|---|---|---|
| alternating wreath towers | 3 | 0.260 | 0.170 | 0.043 | -0.047 | 33% | 0.593 |
| binary automata | 65 | 0.777 | 0.201 | 0.282 | -0.295 | 12% | 0.473 |
| branch groups | 5 | 0.560 | 0.380 | 0.299 | +0.119 | 100% | 0.408 |
| fiber tower | 1 | 0.390 | 0.038 | 0.141 | -0.211 | 0% | 2.500 |
| generalized Grigorchuk | 13 | 0.657 | 0.320 | 0.285 | -0.051 | 46% | 0.703 |
| growing rank | 1 | 0.195 | 0.258 | 0.124 | +0.187 | 100% | -1.019 |

The branch groups are positive on every family. Basilica
\(\delta=+0.200\), Hanoi3 \(+0.190\) and Grigorchuk \(+0.188\) have the
largest margins, followed by the growing-rank family \(+0.187\). The
negative side is the abelian and high-alpha automata, where
\(\alpha\approx1\) and \(\iota=0\).

The Guba-Sapir criterion is: a finitely presented group with
exponential word growth, \(\delta>0\), and a distortion exponent at
least \(q\) is a counterexample candidate. The first two conditions
are met by the branch region. The third is the bridge hypothesis.
Finite presentability is the missing piece.

The branch region is exactly where finitely presented branch groups
are open (Kourovka 15.13). Every known branch group is infinitely
presented. The growing-rank family also has \(\delta>0\), but it is a
sequence of finite wreath products, not one finitely presented
infinite group. The automata, Grigorchuk and towers are mostly
\(\delta\le0\), where the standard bound still forces exponential
conjugacy growth, consistent with the known cases.

The branch groups are the sharp test. Their known conjugacy growth is
exponential or unknown, so \(\delta>0\) is not sufficient for failure.
It is the region where the standard lower bound stops working and
where the finite-presentation obstruction sits.

The bridge is the missing theorem. The heat capacity is the spectral
variance of the orbital graph. A high variance forces a spread
Laplacian spectrum, hence a small spectral gap and a large graph
diameter. The distortion length is at least the diameter of the support
of a class in the orbital graph. The proof route is a Cheeger or
mixing-time inequality from the spectral variance to the diameter,
then a support-label theorem relating the diameter to the class
distortion. The second moment of the class-size distribution is an
alternative route: a high \(q\) forces a heavy tail, and the largest
class has length at least \(q\log|G|\).

Status: the margin is computed and the tier split is clean, but the
bridge is a hypothesis, not a theorem. The heat capacity depends on
the Fisher coloring. \(\delta>0\) does not prove polynomial conjugacy
growth. The next step is to prove a q-to-diameter inequality and to
compute q for the new Monte Carlo families, so the margin can be tested
outside the atlas. The tables are `q_distortion_families`,
`q_distortion_levels`, `q_distortion_tiers` and
`q_distortion_summary`. The report is `data/Q_DISTORTION.md`.

## 70. The q-distortion theorem: conditional result and counterexample

The strong bridge of Section 69 is \(D\ge N^q\), where
\(q=\operatorname{Var}(\lambda)\) is the heat capacity of the
generating-set Laplacian on the level set of size \(N\), and \(D\)
is the distortion length. The strong bridge is false in general.
For a bounded-degree expander family the spectral gap is bounded
below, so the gap exponent
\[
g=-\frac{\log\lambda_1}{\log N}
\]
tends to zero, while \(q\) is bounded below by a positive constant.
The mixing time, hence the distortion length, is \(O(\log N)\), but
\(N^q\) grows polynomially. So \(D\ge N^q\) fails.

The correct spectral statement is conditional.

**Proposition 1.** Assume the distortion length is at least the
mixing time of the generating-set walk. Then
\[
D\ge \frac{c}{\lambda_1}=cN^g
\]
for an absolute constant \(c>0\). This is the standard spectral
lower bound \(t_{\text{mix}}(\epsilon)\ge
\frac{1}{2\lambda_1}\log\frac{1}{2\epsilon}\) at
\(\epsilon=1/4\).

**Proposition 2.** Assume Proposition 1 and \(q\le g\). Then
\(D\ge cN^q\), the class-growth exponent is at most
\(\alpha-\iota-q\), and the q-margin
\(\delta=q-\alpha+\iota\) is valid. If \(q>g\), the correct bound
is \(D\ge cN^g\) and the correct margin is
\[
\delta_g=g-\alpha+\iota.
\]
The q-margin overestimates the distortion exactly when \(q>g\).

The q pass now records the spectral gap, \(g\), and the flag
\(q\le g\). On the eight validated named levels, \(q\le g\) holds
every time. The mean gap exponent is 0.940 against a mean q of
0.303. The gap-margin is larger than the q-margin in every case.
For Grigorchuk level 3, \(\delta=0.108\) and \(\delta_g=1.247\).

This changes the atlas direction. The q-margin is only valid on the
\(q\le g\) side. The branch and self-similar region is on that side,
with large \(g\) and positive gap-margin, so the Guba-Sapir candidate
is strengthened. The expander and finite-simple region is on the
\(q>g\) side, where the q-margin overestimates the distortion and the
gap-margin is at most \(\iota-\alpha\le0\). That side is safe. The
boundary \(q=g\) is the phase boundary of the theorem and the most
informative place to populate.

The next steps are to record the gap for the full Monte Carlo q pass,
to populate the \(q=g\) boundary and the \(q>g\) expander side, and to
measure the distortion or mixing time directly on the named groups and
small automata levels to test the mixing-time hypothesis. The report
is `data/Q_DISTORTION_THEOREM.md`. The tables are `q_pass` and
`q_pass_summary` in `data/q_pass.sqlite`.

## 71. Ledger of laws and atlas directions for Guba-Sapir

The ledger in `data/LAW_LEDGER.md` separates the proved, conditional,
empirical and open statements and tracks two paths.

**Counterexample path.** A finitely presented group with exponential
word growth, positive gap-margin, and a distortion or support label
that makes the class-growth rate vanish. The branch region is the
target. Finite presentability is the barrier.

**Proof path.** A theorem that finite presentability and exponential
word growth force either a non-positive gap-margin or polynomial
distortion, so the class count converts to exponential conjugacy
growth. The contracting route uses Nekrashevych's question. The
non-contracting route uses the torsion obstruction.

The load-bearing laws are:

* L1, class-growth conversion. If the level classes are distinct in
  the infinite group and have word length at most \(D_n\), the ball
  of radius \(D_n\) contains at least \(k(G_n)\) conjugacy classes.
  Theorem under the distinctness and uniform-distortion hypotheses.
* L2, uniform distortion bound. Finite local groups give polynomial
  distortion, or at least subexponential. Known for the torsion-free
  Baumslag mechanism and torsion lamplighters, open for general
  self-similar towers.
* L3, gap exponent and \(q\le g\). Under the mixing-time hypothesis,
  \(D\ge cN^g\). If \(q\le g\), the q-margin is valid. Verified
  \(q\le g\) on 8/8 named levels.
* L4, expander safe side. If \(q>g\) and \(\iota\le\alpha\), then
  \(\delta_g\le0\) and the bound forces exponential class growth.
* L5, support-label theorem. The channel cannot change a conserved
  label. Proved in special cases, open in general.
* L6, finite presentability of branch groups. Kourovka 15.13, open.
* L7, torsion obstruction. Known. Exponential distortion needs
  unbounded torsion-free coefficients.
* L8, class-information sandwich. Theorem, upper bound 156/156, lower
  bound unchecked because \(k(N)\) is not stored.

The eight atlas directions are:

* D1, the \(q=g\) boundary, priority P0.
* D2, the \(q>g\) safe side, P1.
* D3, the \(q\le g\) branch side, P0.
* D4, direct distortion and mixing measurements, P0.
* D5, kernel class counts and the sandwich lower bound, P1.
* D6, torsion-free self-similar groups, P0.
* D7, the iterated extension and tower region, P2.
* D8, the q pass on the Monte Carlo sweep, P0.

The decision tree is: measure q, gap, g, alpha, iota on the branch
levels. If the branch stays on \(q\le g\) with positive gap-margin,
the counterexample path needs a finitely presented branch group (L6).
If it crosses to \(q>g\), the safe-side lemma applies and the proof
path needs polynomial distortion (L2). If the distortion is polynomial
and the classes are distinct, L1 converts the exponential class count
into exponential conjugacy growth.

The missing measurements are D4 and D5. The missing theorems are L2,
L5 and L6. The immediate priorities are D4, D6, D3/D8, L8/L12 and
L11. The tables are `law_ledger` and `atlas_directions`. The report
is `data/LAW_LEDGER.md`.

## 72. A canonical section via generalized wreath products

The inverse map is many-to-one, so a section needs a family and a
selection rule. The general element is the generalized wreath product
\[
G(m,n,Q)=C_m^n\rtimes Q,
\]
with \(Q\) a transitive permutation group of degree \(n\). The
presentation is
\[
\langle a_1,\dots,a_n,Q\mid a_i^m,\ [a_i,a_j],\ \mathrm{rel}(Q),\
t a_i t^{-1}=a_{\sigma_t(i)}\rangle.
\]
The family contains the ordinary wreath products at \(Q=S_n\) and
adds the lower-channel actions. The class number is computed exactly
in GAP on the natural action on the base. The heat capacity \(q\) is
the generating-set Laplacian on the base, with a weight split \(t\)
between the base generators and the \(Q\) generators.

The canonical section is the regularized metric projection
\[
s(P)=\arg\min_{G}\left[d((\alpha,\iota),\Phi(G))
+\lambda\log_2|G|\right],
\]
with the description length as the tie-breaker. Among near
minimizers the section picks the smallest order. If the target \(q\)
lies in the weight range of the chosen group, the weights are tuned
to it. The fiber is the set of family points within the tolerance.

The grid has 25 generalized points (\(m=2..5\), \(n=2..4\),
\(Q\in\{C_n,V_4,D_n,A_n,S_n\}\)) and 126 \(S_n\) template points for
the high-order tail. On the 88 complete families the section has
median distance 0.038 in \((\alpha,\iota)\), mean 0.049, and 94%
within 0.10. The \(S_n\)-only median is 0.044. By tier: branch groups
0.021, generalized Grigorchuk 0.027, binary automata 0.040. The
exceptional tiers remain far: alternating towers 0.268, fiber tower
0.293, growing rank 0.221.

The q tuning succeeds for 44 of 88 families. The fiber median is 2,
the maximum 14. The new points fill the low-channel gaps, for example
\(G(3,2,C_2)\) at \((0.760,0.240)\), \(G(2,3,C_3)\) at
\((0.654,0.346)\), and \(G(2,4,D_4)\) at \((0.617,0.429)\).

The limitation is the lexicographic choice. The high-alpha automata
with \(\iota=0\) are matched exactly by the degenerate level-1 point
\((1,0)\), which has no q weight curve, so their q is lost even when a
nearby generalized point could tune it. The next refinement is a
joint metric on \((\alpha,\iota,q)\), with a q penalty, a full weight
vector instead of the one-dimensional split, and a larger \(Q\) and
level grid.

Status: the canonical section is computed and validated on the atlas.
It is deterministic given the family, the metric and the
description-length tie-breaker. It is not continuous: the
discontinuities are the fiber boundaries. The exceptional tiers need
their own family. The tables are `canonical_grid`,
`canonical_section` and `canonical_section_summary`. The report is
`data/CANONICAL_SECTION.md`.

## 73. Second expert critique: literature, usefulness, objectives

The six panels of Section 44 return for a second round. Each of the 18
sub-lines has a literature analysis, a usefulness verdict for the
current theory, and a new objective. The theory under review is the
three-axis atlas, the q-distortion margin, the gap exponent, the wreath
template, the canonical section and the law ledger.

The verdict is that the theory is a **strong locator and a weak
resolver**. It maps the candidate region, validates the non-maximal
template and proves several constraints. It does not yet reach
conjugacy growth, canonical q, finite presentability or the exceptional
tiers.

The panel verdicts:

* Branch groups: useful as a locator, not as a resolution. The branch
  region is a candidate, not a counterexample. The finite-presentation
  barrier is the gate.
* Conjugacy growth: useful as input, not as a growth theorem. The
  level class counts are not conjugacy growth. The growth bridge and
  the D10 separation are useful checks. The sandwich is one of the
  strongest pieces.
* Operator algebras: the KMS comparison and the C*-algebraic
  separation are useful. q is not the KMS state. The gap exponent is
  the better candidate for an operator-algebraic invariant.
* Computational: the package and sweep are useful. The inverse
  functions are not packaged. The branch levels are blocked by
  class-number cost.
* Spectral: the spectral atlas and the Gibbs/Kesten separation are
  useful. q is one moment, not the full measure. The gap exponent
  should replace q in the margin.
* Atlas: the landscape and the canonical section are useful. The
  atlas is unbalanced. The exceptional tiers are 0.21 to 0.30 away.
  The finite-simple side is alpha-only.

The new objectives ledger has 22 entries. The P0 path is:

* B2.1, finitely presented branch group with positive gap-margin.
* B2.2, gap exponent at the highest feasible branch levels.
* G3.1, class-growth conversion.
* G3.2, uniform distortion.
* G3.4, the Guba-Sapir decision.
* C5.2, scalable class-number and gap computation.
* S6.1, gap-margin replacing the q-margin.
* S6.3, the mixing-time hypothesis.
* A9.1, the \(q=g\) boundary and the \(q>g\) safe side.

The first ledger asked whether the data and methods were sound. Most of
those demands are satisfied. The second ledger asks the theory to make
a decision: which branch of the \(q=g\) boundary, which proof of L1 and
L2, and which finite-presentation result. The tables are
`expert_literature_v2`, `expert_critique_v2` and `objectives_v2`. The
report is `data/EXPERT_LITERATURE_CRITIQUE.md`.

## 74. The q pass on the Monte Carlo sweep

The q pass computed the generating-set heat capacity, the spectral
gap, the gap exponent \(g\) and the margin on 800 samples from the
sweep: 792 automata and 8 named groups. All 800 had a q value.

Overall the q mean is 0.324 and the median 0.263. The q-margin
\(\delta=q-\alpha+\iota\) is positive on 9.25% of the 800 samples,
with mean \(-0.365\). The named branch groups are positive on 50% of
their levels.

The raw \(q\le g\) fraction is 51.25%, but 372 of the samples have
gap 0. Those are disconnected level actions, where the spectral gap
vanishes and the transitivity hypothesis of the gap theorem fails.
On the 428 connected samples, \(q\le g\) holds on 95.8%, and
\(\delta_g=g-\alpha+\iota>0\) on 80.4%. The named groups are
\(q\le g\) and \(\delta_g>0\) on every level. The mean \(\delta_g\)
is 0.754 for the named groups and 4.14 for the automata.

The gap-margin is too conservative to be a candidate criterion on its
own. The largest \(\delta_g\) values are the abelian \(a=1,\iota=0\)
automata with \(g\approx26\), where the q-margin is negative and the
distortion is trivial. The correlation between q and g is 0.174, so
q is not a proxy for g.

The result supports the spectral panel's verdict. The q-margin is
selective and valid on the \(q\le g\) side. The gap-margin is the
conservative fallback and needs the mixing-time hypothesis. The
disconnected actions should be excluded from the gap analysis, not
counted as failures. The tables are `q_pass` and `q_pass_summary` in
`data/q_pass.sqlite`. The report is `data/Q_PASS.md`.

## 75. The channel-saturated candidate class

The q pass found a positive-margin class: ternary level-2 automata
with iota near 1, alpha near 0.43 and q near 0.3. Level-2 GAP
isomorphisms identify the class.

* `auto_025434` is the Hanoi towers group \(H_3\) at level 2.
* `auto_002498` is \(S_3\wr S_3\) at level 2 and the full
  \(\operatorname{Aut}(T_3)\) at level 3.
* `auto_011953` has the same level-order tower as \(H_3\) but 17
  classes against 14, so it is not \(H_3\).

The level-order towers are super-exponential. The \(H_3\) tower is
\(6, 648, 8.163\times10^8, 1.632\times10^{27}\). The full-tree dense
subgroups are \(6, 1296, 1.633\times10^9, 3.264\times10^{27}\) and
\(6, 1296, 1.306\times10^{10}, 6.684\times10^{30}\). The full ternary
orders are \(6, 1296, 1.306\times10^{10}, 1.337\times10^{31}\), so
`auto_002498` is full at level 3 and index 2 at level 4, and
`auto_015357` is index 8 at level 3.

The level-2 points are the new candidate class:

| name | order | classes | alpha | iota | q | gap | g | delta |
|---|---|---|---|---|---|---|---|---|
| auto_025434 (Hanoi3) | 648 | 14 | 0.408 | 1.000 | 0.389 | 0.217 | 0.696 | 0.981 |
| auto_011953 (648 sibling) | 648 | 17 | 0.438 | 1.000 | 0.427 | 0.138 | 0.903 | 0.990 |
| auto_002498 (full-tree dense) | 1296 | 22 | 0.431 | 0.903 | 0.386 | 0.229 | 0.671 | 0.858 |

The class is the maximal-channel ternary branch regime, not an unknown
family. The positive q-margin is automatic at \(\iota=1\): since
\(\alpha-\iota<0\), any \(q>0\) gives \(\delta>0\). The source-channel
bound is vacuous. The gap-margin is positive as well, but it is
conservative and the mixing-time hypothesis is the real issue. The
word growth is exponential from the large level action. The conjugacy
growth is unknown. The finite-presentation status is open. \(H_3\) has
an \(L\)-presentation, not a finite one, and the dense subgroups of the
full ternary-tree group are not known to be finitely presented.

The genuinely new object is `auto_011953`, the 648-order sibling of
\(H_3\). It has the same order tower but a different class number at
level 2. Its conjugacy growth, finite presentability and branch status
are open.

The eight level-2 points are fed into campaign tier 16, "channel
saturated". The next steps are the higher-level q and gap from the
27-point action, the conjugacy growth of the 648 sibling, the search
for an \(L\)-presentation or finite presentation, and the branch test
for the 1296-order dense subgroups. The tables are
`channel_candidates` and `channel_candidate_levels`. The report is
`data/CHANNEL_CANDIDATES.md`.

## 76. Follow-up on the channel-saturated candidates

The full level-2 group is \(S_3\wr S_3\) of order 1296. Its
abelianization is \(C_2\times C_2\), so it has three index-2
subgroups. GAP identifies them:

* Hanoi3 is the alternating index-2 subgroup, order 648, 14 classes.
* `auto_011953` is one of the two non-Hanoi index-2 subgroups, order
  648, 17 classes.
* The third index-2 subgroup also has 17 classes but is not
  isomorphic to `auto_011953`.
* The derived subgroup has order 324 and 13 classes, so it is not the
  sibling.

The sibling is a natural index-2 subgroup of the full group, not an
isolated unknown group.

The level-3 and level-4 q and gap are computed from the 27-point and
81-point actions:

| name | level 3 q | level 3 gap | level 3 g | level 4 q | level 4 gap | level 4 g |
|---|---|---|---|---|---|---|
| auto_011953 | 0.375 | 0.0256 | 1.112 | 0.350 | 0.0059 | 1.166 |
| auto_025434 (Hanoi3) | 0.352 | 0.0713 | 0.801 | 0.340 | 0.0146 | 0.961 |
| auto_002498 (dense) | 0.337 | 0.1359 | 0.606 | 0.306 | 0.0823 | 0.568 |

The sibling has the smallest gap and the largest gap exponent.
\(q\le g\) holds at every measured level. The q-margin cannot be
recomputed at levels 3 and 4 because the class numbers are out of
reach, so \(\alpha\) is unknown. The level-2 margin is the exact
point.

The level-2 branch check: all three groups are level-transitive. The
rigid stabilizers of the three level-1 vertices have orders \(3,3,3\)
with product order 27 and index 24 for the two 648 groups, and
\(6,6,6\) with product order 216 and index 6 for the full-tree dense
group. The rigid stabilizers are transitive on their subtrees. This is
the level-2 branch condition. The sibling and Hanoi3 have the same
local branch data but different class numbers, so they are different
branch-like groups.

The level-3 rigid-stabilizer computation through the generic GAP
stabilizer timed out. The level-3 group has order 816,293,376 and
degree 27. The section-group or wreath-recursion route is the next
attempt. The level-3 class number is out of reach, which blocks the
conjugacy-growth comparison at higher levels.

Finite presentability and conjugacy growth: Hanoi3 has an
\(L\)-presentation, not a finite one. The 648 sibling is a finitely
generated index-2 subgroup of the full ternary-tree group, and its
finite presentability is open. The full ternary-tree group is not
finitely generated. The 1296-order dense subgroups are finitely
generated, but their finite presentability is open. The conjugacy
growth of all three is unknown.

The new candidate class is the maximal-channel ternary branch regime.
The positive q-margin at \(\iota=1\) is automatic and is not by itself
evidence of a counterexample. The source-channel bound is vacuous
there. The genuinely new object is the 648 sibling, a natural index-2
subgroup distinct from Hanoi3 by its class number and by its faster
gap decay. It is the best concrete target for an \(L\)-presentation
search and for a level-3 class-number method. The tables are
`channel_followup`, `channel_followup_levels` and
`channel_branch_checks`. The report is `data/CHANNEL_FOLLOWUP.md`.

## 77. Stronger resolver: the full-tree class recursion and maximal branch checks

The channel follow-up left two walls, the level-3 class number and
the level-3 rigid stabilizer. Both are broken here.

Class recursion. For a group \(G\) with \(k\) classes,
\[
k(G\wr S_3)=3k+2k(k-1)+\binom{k}{3}.
\]
GAP confirms the formula on \(C_k\wr S_3\) for \(k=1,2,3,4,6\)
with class numbers \(3,10,22,40,98\). The full ternary level group
is \(\mathrm{Aut}_n=\mathrm{Aut}_{n-1}\wr S_3\), so
\[
k_{n+1}=(k_n^3+9k_n^2+8k_n)/6,\qquad k_1=3.
\]
The first class numbers are \(3,22,2530,2{,}708{,}650{,}890\).
GAP directly confirms the level-3 value: the group of order
\(13{,}060{,}694{,}016\) has 2530 classes.
With \(|\mathrm{Aut}_n|=6^{(3^n-1)/2}\) and
\(\alpha_n=\log_2 k_n/\log_2|\mathrm{Aut}_n|\), the decrement is
\(O(3^{-n})\), and the level-14 value \(0.28696335\) gives the limit
\[
\alpha_\infty=0.286963
\]
to six decimals. This is the first exact \(\alpha\) tower in the
atlas. The infinite full group is profinite, not a finitely
generated discrete group, so the limit is a benchmark. It is the
maximal tower into which every ternary automaton group embeds level
by level.

Dense group. The group `auto_002498` is the full level group through
level 3, with orders \(6,1296,13{,}060{,}694{,}016\), classes
\(3,22,2530\), and \(\alpha=0.613147,0.431286,0.336411\). At level
4 its order is
\(6{,}683{,}747{,}269{,}421{,}867{,}033{,}919{,}422{,}988{,}288\),
which is exactly \(|\mathrm{Aut}_4|/2=6^{40}/2\). It is an index-2
subgroup, and one level-4 generator is odd, so it is not the even
subgroup. At level 5 it has index 16. The class number at level 4 is
open, so the recursion does not transfer to the finitely generated
group beyond level 3.

Branch. The generic `Stabilizer` timed out. The block action on the
three top-level blocks and the section group work. At level 3 the
section group orders are \(648=|G_2|\) for `auto_011953` and
`auto_025434`, and \(1296=|\mathrm{Aut}_2|\) for `auto_002498`. At
level 4 they are \(816{,}293{,}376=|G_3|\) and
\(13{,}060{,}694{,}016=|\mathrm{Aut}_3|\). The section group is the
full level-\((n-1)\) group in every row, so the rigid stabilizer of a
level-1 vertex is maximal at levels 3 and 4. The branch wall is gone
at these levels.

Spectral. For `auto_002498`: level 2, \(q=0.3858\), gap
\(0.2292\), \(g=0.6705\); level 3, \(0.3367\), \(0.1359\),
\(0.6056\); level 4, \(0.3059\), \(0.0823\), \(0.5683\); level 5,
\(0.2761\), \(0.0556\), \(0.5260\); level 6, \(0.2572\),
\(0.0378\), \(0.4969\). \(q\le g\) at all five levels. The q-alpha
difference is exact only at levels 2 and 3, where the level group is
full: \(-0.0455\) and \(+0.0003\). The level-3 agreement is a
coincidence of that level, not a law. The exact level-2 margins are
\(\delta=0.8578\) and \(\delta_g=1.1425\) with
\(\iota=0.9033\). The extension information beyond level 2 is open,
because the extension action enumerates a kernel of order \(2.18e9\)
already at level 3.

Scorecard. Resolved: the full-tower class axis, the dense group
through level 3, the exact level-4 and level-5 indices, the maximal
branch property at levels 3 and 4, and q/gap to level 6. Open: the
level-4 class number of the index-2 subgroup, the level-3 and
level-4 class numbers of the 648 sibling and Hanoi3, the extension
information beyond level 2, finite presentability, and conjugacy
growth. The 648 sibling remains the best finite-presentation target.
The tables are `full_tree_resolver_levels`, `full_tree_resolver_rigid`,
`full_tree_resolver_spectral`, `full_tree_resolver_validation` and
`full_tree_resolver_summary`. The report is
`data/FULL_TREE_RESOLVER.md`.

## 78. Direct distortion and mixing: D4

The ledger's D4 is now measured on the finite levels where the BFS
is exact. The sample has 36 levels: 16 named FR levels (Grigorchuk
and Basilica to level 4, FG3 and GS3 to level 3, Hanoi3 to level 2),
the 8 channel candidates at level 2, and 12 stratified small
automata. For each level the script builds the level group, exports
the generator images and the conjugacy classes from GAP, runs BFS on
the symmetric generating set, and checks the reached order against
the group order. The class entry diameter is the largest over
classes of the minimum word length of a class element. The gap is
the second eigenvalue of the same normalized Laplacian used in the q
pass. Since \(N^g=1/\mathrm{gap}\), the mixing-time hypothesis
\(D\ge cN^g\) is tested as \(D\cdot\mathrm{gap}\ge c\).

Of the 36 levels, 30 are connected and 6 random actions are
disconnected. Over the connected levels, \(D\cdot\mathrm{gap}\)
ranges from 0.061 to 2.556 with median 0.927. It is at least 1 on
half of the sample and at least 0.1 on 29 of 30 levels. The class
entry diameter times gap has median 0.809, and the median ratio of
the diameter to the mixing bound \(\log|P|/\mathrm{gap}\) is 0.213.
The channel class is uniformly strong: the eight level-2 rows have
\(D\cdot\mathrm{gap}\) from 1.02 to 2.56. The 648 sibling gives
1.514, Hanoi3 gives 2.385, and the dense group gives 1.375.

The named families show the direction of the trend. The diameters
are Grigorchuk \(1,4,8,24\), Basilica \(1,4,8,16\), FG3
\(1,6,20\), GS3 \(1,4,12\), and Hanoi3 \(2,10\). The corresponding
\(D\cdot\mathrm{gap}\) sequences are Grigorchuk
\(0.500,0.764,0.404,0.307\), Basilica
\(1.000,1.172,0.792,0.583\), FG3 \(0.750,0.826,0.466\), GS3
\(0.750,1.268,0.854\), and Hanoi3 \(2.000,2.324\). On the deepest
measured level of Grigorchuk, Basilica, FG3 and GS3 the diameter
exponent \(\log D/\log N\) is below \(g\): 1.15 against 1.57, 1.00
against 1.20, 0.91 against 1.14, and 0.75 against 0.80. Hanoi3 at
level 2 is the exception, 1.05 against 0.66. In the four families
with a level trend, the finite lower bound does not track \(N^g\)
and the margin shrinks with level.

This is a positive lower-bound test and a negative trend. The
level diameter is a lower bound for the word length of the level
classes in the infinite group, so a positive \(D\cdot\mathrm{gap}\)
passes the mixing-time test on the lower-bound side. But the finite
bound does not grow like \(N^g\) in the four families with a trend,
so the test weakens with level. The infinite distortion can exceed
the level diameter, so the hypothesis is not refuted and L2 remains
open. The class entry diameter is close to the full diameter, so
the ball that contains one representative of every class is only
slightly smaller than the ball that contains every element.

The ledger now has D4 at partial, directions 1 done, 2 strong,
5 partial and 0 open. L3 and L15 are strengthened, L2 stays open,
and L6 remains the counterexample barrier. The tables are
`distortion_mixing` and `distortion_mixing_summary`. The report is
`data/DISTORTION_MIXING.md`.

## 79. Finite-presentation probe for the 648 sibling

The 648 sibling `auto_011953` is the constant two-state ternary
automaton with transition table `[[1,2,2],[1,2,2]]` and root
permutations \(a=(1\,3\,2)\), \(b=(1\,2)\). The root group is
\(S_3\). The level orders are \(6, 648, 816293376,
1.631774235698698e27\), and the level-2 group has 648 elements and
17 classes, against 14 for Hanoi3. The activity is full at each
measured level: \(a\) moves \(3^n\) points and \(b\) moves
\(3^n-1\), through level 10.

The FR `IsContracting` test returns true for the Grigorchuk group
and for Hanoi3, but it does not terminate on the sibling within 900
seconds. A slow or absent nucleus is consistent with a large or
infinite section set. This is evidence against quick
contractibility, not a proof of non-contraction.

The level-2 group has abelianization \(C_2\) and a two-generator
presentation with seven relators:
\[
(ab^{-1})^2,\ b^4,\ (ab)^4,\ a^9,\
a^{-2}bab^{-1}a^{-1}(bab)^2,\ (aba^2)^4,\ (a^{-1}b^{-1}a^{-1})^6.
\]
This is the natural seed for an L-presentation.

The naive section endomorphism maps both generators to \(ab^2\),
because both have sections \((a,b,b)\). With the level-1 seed
\(a^3\), \(b^2\), \((ba)^2\), the level-2 truncation contains
\((ab^2)^2\) and \((ab^2)^3\), hence \(ab^2=1\), and the quotient
collapses to \(C_2\). The collapse is a failure of the naive
level-1 seed, not of the group. The section map is a cocycle, so a
correct L-presentation needs an endomorphism carrying the root
permutation action, as the Hanoi3 construction does with \(b^c\)
and \(c^b\). The level-2 seed is the input for that construction.

Finite presentability remains open. L6 stays open. The probe
removes the naive route and records the level-2 seed for the
correct one. The tables are `finite_presentation_probe`,
`finite_presentation_levels` and `finite_presentation_checks`. The
report is `data/FINITE_PRESENTATION_PROBE.md`.

## 80. Making the manifold structural: literature review and program

The atlas is a chart, not a moduli space. The coordinates alpha, iota
and q are finite-level statistics. The metric is estimated. The
curvature is metric-dependent. The q-alpha coincidence at level 3 is a
warning that the coordinates are not independent. A coordinate becomes
structural when it is a limit object, is invariant under the natural
equivalence, has a composition law, and is tied to a theorem.

Four bridges supply the invariants.

Representation growth. For a finite group, the number of classes is
the number of irreducible representations. The structural alpha is the
abscissa of the representation zeta function. Bartholdi (Groups Geom.
Dyn. 11 (2017) 29-56, arXiv:1303.1805) proves polynomial
representation growth, algebraic zeta functions and functional
equations for self-similar branched groups. The Grigorchuk abscissa is
3.293330470. The level alpha is a truncation. The q coordinate is the
second moment of the Plancherel measure of the Laplacian. The iota
coordinate is the induction and restriction structure.

Spectral measures. The level Schreier graphs form a covering tower.
The Benjamini-Schramm limit is an orbital Schreier graph. The spectral
measures converge to the KNS measure (Grigorchuk-Zuk, Bartholdi-
Grigorchuk, Grigorchuk-Sunic, Nagnibeda, Dang-Grigorchuk-Nagnibeda).
The q coordinate is the variance. The free energy is
\(F(\beta)=\log\mathrm{Tr}(e^{-\beta L})\), and q is the heat
capacity \(\beta^2 F''(\beta)\). The Ruppeiner geometry of the free
energy (Ruppeiner, Rev. Mod. Phys. 67 (1995) 605) has curvature
singularities at phase transitions. The KMS states of the self-similar
groupoid (Laca-Raeburn-Ramagge-Whittaker, Adv. Math. 331 (2018);
Laca-Larsen-Neshveyev, J. Geom. Phys. 136 (2019)) give the rigorous
operator-algebraic version.

Cost and L2-Betti. The extension information iota is a finite-level
shadow of the cost defect of the boundary action. Gaboriau's cost and
L2-Betti numbers are orbit equivalence and measure equivalence
invariants. Grigorchuk-Sunic connect the cost of the boundary
representation to the rank growth and the first L2-Betti number.
Carderi-Gaboriau-de la Salle give the non-standard limit version. The
cost-Betti inequality is the composition law.

The space. The space of marked groups is the Grigorchuk space, compact
and totally disconnected (Grigorchuk, Gromov, de la Harpe,
Champetier, Minasyan-Osin-Witzel). The information map is a function
on it. The boundary of the tree carries a self-similar Dirichlet form
(Kigami, Lau-Wang, Kaimanovich). The spectral dimension, the walk
dimension and the Hausdorff dimension satisfy the Einstein relation.
Nekrashevych's iterated monodromy groups identify many self-similar
groups with monodromy groups of rational maps, whose Julia sets are
the boundaries.

The unifying thesis is that the manifold is the thermodynamic geometry
of group extensions. The coordinates are extensive variables. The
curvature is the failure of extensivity, that is, the second
derivative of the composition defect. The flat core is the ideal gas.
The curved branch region is the interacting regime. The curvature
singularities are phase transitions of representation growth or of the
spectral measure. The conjecture is testable: vary N and Q in an
extension, compute the class numbers, spectra and costs, and measure
the curvature.

The five operations on the manifold are gauge (generating set), limit
(level to infinity), deformation (automaton or group), duality
(Legendre and Fisher-Rao), and composition (extension and wreath
product). Each turns a choice into an invariant or a defect.

The program is staged. Phase 0, feasible now: representation degree
distributions, full spectral measures, continuity tests on small
perturbations, and composition defects on metabelian extensions.
Phase 1: the KNS limit and spectral type, KMS states at low levels,
Ruppeiner curvature, and cost and L2-Betti of the boundary action.
Phase 2: the Dirichlet form on the boundary and its spectral
dimension, IMG identification, and the functoriality theorem that the
shape operator curvature is the second derivative of the composition
defect.

The literature review is `data/MANIFOLD_STRUCTURE_LITERATURE.md`. The
key sources are Bartholdi on representation zeta functions,
Grigorchuk-Zuk and Dang-Grigorchuk-Nagnibeda on KNS measures,
Grigorchuk-Sunic on cost and branching, Gaboriau and
Carderi-Gaboriau-de la Salle on orbit equivalence, Kigami and
Lau-Wang on Dirichlet forms, Nekrashevych on iterated monodromy
groups, Laca et al. on KMS states, Ruppeiner on thermodynamic
geometry, and Guba-Sapir on conjugacy growth.

## 81. Representation degree distributions: the first structural bridge

The first Phase 0 computation. For 24 named and channel levels, GAP
computes the irreducible characters and the degree distribution
\(r_n(d)\). The sum-of-squares check
\(\sum_d d^2 r_n(d)=|G_n|\) passes on 24 of 24 rows.

Grigorchuk level 4 gives
\(1^8 2^{10} 4^{13} 8^{20} 16^{10}\). Bartholdi's representation zeta
function begins
\[
f(q)=8+10q+29q^2+100q^3+413q^4+1990q^5+\cdots,
\]
with \(q=2^{-s}\). The degree-1 and degree-2 counts are exactly 8 and
10, matching the first two coefficients. The degree-4 count is 13
against 29, and the higher counts are much smaller than the infinite
coefficients. The low-degree representations of the infinite group
factor through level 4. The higher ones do not. The finite-to-infinite
bridge is the question of which coefficient first appears at which
level.

Hanoi3 and the 648 sibling both have order 648 and different degree
distributions. Hanoi3 is \(1^2 2^1 3^2 6^4 8^3 12^2\) with 14 classes.
The sibling is \(1^2 2^1 3^2 4^4 6^4 8^2 12^2\) with 17 classes. The
sibling has four degree-4 representations and one fewer degree-8
representation. The class-count difference is refined by the degree
distribution.

The six level-2 groups of order 1296 have the identical distribution
\(1^4 2^2 3^4 6^4 8^2 12^5 16^1\), with entropy 2.659. Their q values
range from 0.243 to 0.389. They are the same abstract group at level 2
with different generating sets. The degree distribution is
gauge-invariant. q is not. The named Hanoi3 and `auto_025434` also have
identical distributions, a consistency check between the FR group and
the automaton.

The degree entropy ranges from 0 at the abelian levels to 2.68. The
sibling has entropy 2.676, slightly above the 1296 groups at 2.659.
Hanoi3 has 2.468.

The structural conclusions: alpha is the total representation count,
and the degree distribution and its entropy are finer invariants that
do not depend on the generating set. The manifold should carry the
degree entropy or the zeta polynomial as a coordinate. q must be
treated as a generating-set-dependent statistic, to be replaced by a
gauge-invariant spectral object. The ledger has a new law L16 and a new
direction D9 for this bridge. The next steps are higher levels to
locate the first appearance of each Bartholdi coefficient, the zeta
polynomial at each level, and the full spectral measures. The tables
are `representation_zeta`, `representation_zeta_degrees` and
`representation_zeta_summary`. The report is
`data/REPRESENTATION_ZETA.md`.

## 82. Full spectral measures: q is one moment of a gauge-dependent measure

C116 keeps the complete eigenvalue list of the normalized
generating-set Laplacian for the 36 levels of the D4 sample. It
computes the free energy
\(F(\beta)=\log\operatorname{Tr}(e^{-\beta L})\), the heat capacity
\(C(\beta)=\beta^2\operatorname{Var}_\beta(L)\), the entropy
\(S=\beta U+F\), and the finite-size spectral dimension
\(d_s(t)=2t\langle L\rangle_t\). Thirty levels are connected and six
random actions are disconnected.

The connected spectra give q from the q pass, the gap and gap
exponent, and a heat capacity peak from 0.017 to 0.254 per vertex.
The finite-size spectral dimension peak ranges from 0.557 to 2.754.

The gauge test is decisive. The six level-2 groups of order 1296 have
the same representation degree distribution
\(1^4 2^2 3^4 6^4 8^2 12^5 16^1\), and different spectra. Their q
ranges from 0.243 to 0.389, their gap from 0.123 to 0.343, and their
spectral-dimension peak from 1.207 to 1.690. The finite-level
spectrum depends on the generating set. The representation
distribution does not.

The six disconnected random actions have spectral gap zero. Their
heat capacity and spectral dimension are still computed from the full
Laplacian, but the mixing interpretation does not apply. They are
excluded from the gap comparison, as in D4.

The structural conclusion: q is one moment of a much richer
finite-level measure, and the measure itself is not gauge-invariant.
The KNS measure of the Benjamini-Schramm limit and the spectral type
are the candidate replacements. The spectral dimension is a candidate
geometric coordinate, but it must be compared with the boundary
Dirichlet form before it can be called structural. The ledger has a
new law L17 and a new direction D10 for this bridge.

The next steps are the KNS limit, the spectral type, the KMS states of
the self-similar groupoid, and the Dirichlet form on the boundary. The
tables are `spectral_measures`, `spectral_measure_thermo` and
`spectral_measure_summary`. The report is
`data/SPECTRAL_MEASURES.md`.

## 83. Composition defect and curvature on the full tower

C117. The full level groups \(\mathrm{Aut}_n=\mathrm{Aut}_{n-1}\wr
S_3\) have the exact class recursion
\[
k_{n+1}=3k_n+2k_n(k_n-1)+\binom{k_n}{3}=3k_n+D(k_n).
\]
The linear part \(3k_n\) is the non-interacting composition. The
interaction is \(D(k_n)\). In the information coordinate,
\[
\alpha_{n+1}^{\mathrm{lin}}
=\frac{\log_2(3k_n)}{\log_2|\mathrm{Aut}_{n+1}|},
\qquad
\delta_n=\alpha_{n+1}-\alpha_{n+1}^{\mathrm{lin}}.
\]
The defect \(\delta_n\) is the information gained by the interaction.
It ranges from 0.1247 at level 1 to 0.1899 at level 5, with increments
shrinking from 0.0318 to 0.0029. The second difference of the defect
is the composition-defect curvature. It ranges from 0.0058 to 0.0132.
The alpha-sequence curvature ranges from 0.0072 to 0.0870. The
spectral curvature over levels 4 to 6 is 0.0053 to 0.0070.

The full-tower spectra use the natural wreath product generators.
q falls from 0.0642 at level 2 to 0.0240 at level 6. The gap exponent
settles near 1.10, and the spectral-dimension peak rises from 1.629
to 2.387. The heat-capacity peak per vertex falls from 0.1295 to
0.0014.

The atlas principal curvatures from C100 are 0.034, 0.234 and 0.783.
The exact tower curvature is of the same order as the smallest atlas
curvature. This is the first quantitative evidence that the atlas
curvature is a real composition effect rather than pure sampling
noise. It is not an identity. The tower is one dimensional, the atlas
shape operator is three dimensional, and the generating set changes
with the level. The next test is a two-parameter family of extensions
where the shape operator can be computed from the defect directly.

The class defect is the part of the manifold that can be made
structural immediately. The spectral part needs the KNS limit. The
ledger has a new law L18 and a new direction D11. The tables are
`composition_defect`, `composition_defect_curvature` and
`composition_defect_summary`. The report is
`data/COMPOSITION_DEFECT.md`.

## 84. Extended spectra: the spectral coverage gap closes

C118 extends the full spectra from 36 to 58 levels. The new rows are
the eight channel candidates at levels 3 and 4, Grigorchuk and
Basilica at levels 5 and 6, FG3 at level 4, and GS3 at level 4. The
channel q and gap values reproduce the channel follow-up exactly, so
the full spectra are consistent with the earlier q pass.

The channel class keeps its spectral ordering at levels 3 and 4.
The sibling `auto_011953` has q \(0.4275, 0.3747, 0.3503\), gap
\(0.1376, 0.0256, 0.0059\), gap exponent \(0.9026, 1.1123, 1.1662\)
and spectral dimension \(1.298, 1.604, 1.805\) at levels 2, 3, 4.
Hanoi3 `auto_025434` has q \(0.3889, 0.3519, 0.3395\), gap
\(0.2168, 0.0713, 0.0146\), exponent \(0.6957, 0.8012, 0.9611\) and
dimension \(1.460, 1.721, 1.783\). The dense group `auto_002498` has
q \(0.3858, 0.3367, 0.3059\), gap \(0.2292, 0.1359, 0.0823\),
exponent \(0.6705, 0.6055, 0.5682\) and dimension
\(1.418, 1.902, 2.383\). The sibling has the smallest gap and the
largest exponent. The dense group has the largest gap.

The named trends now run from level 1 to 6. Grigorchuk q goes
\(0.062, 0.250, 0.297, 0.309, 0.312, 0.312\), the gap exponent
\(1.00, 1.19, 1.44, 1.57, 1.66, 1.71\), and the spectral dimension
\(0.56, 0.82, 0.92, 1.00, 1.05, 1.08\). Basilica q goes
\(0.250, 0.437, 0.375, 0.344, 0.344, 0.344\), the exponent
\(0.00, 0.89, 1.11, 1.19, 1.27, 1.30\), and the dimension
\(0.56, 0.84, 1.08, 1.20, 1.27, 1.31\). FG3 and GS3 continue to
level 4.

The spectral coverage gap for the Guba-Sapir target is closed. The
finite spectra remain generating-set dependent. The KNS limit and
the spectral type are still the structural replacements. The tables
are extended in `spectral_measures`, and the summary is rebuilt.
The report is `data/SPECTRAL_EXTENSION.md`.

## 85. The iota gauge orbit and the maximal-merging correction

C119 varies the generating set of the quotient and the lifts in the
extension-action computation, for 90 variants on two level-2 groups.

The atlas iota is the normalized **action image**,
\(I_\alpha/\log_2|P|\). It varies:

* `auto_002498`: 0.4434 to 0.9033. The base generating set gives
  0.9033, the atlas value.
* `auto_011953`: 0.7859 to 1.0. The base set gives 1.0, the atlas
  value.

The **outer** iota \(I_\alpha^{\mathrm{out}}/\log_2|P|\) is invariant
in the sample: 0.25 for `auto_002498` and 0.2768 for `auto_011953`.
The outer action image is \(S_3\) in every variant. The variation of
the action image is entirely by inner automorphisms.

The channel class therefore has a generator-dependent iota near 1.
The invariant outer iota is much smaller. The consequences are
concrete.

* The maximal-merging feasibility changes. With the atlas iota,
  \(\alpha+2\iota\) is 2.238 and 2.437, outside the feasible region.
  With the outer iota it is 0.931 and 0.991, inside the region. The
  channel class is not a non-maximal exception. It is a
  maximal-merging point once the invariant iota is used.
* The level-2 q-margins with the outer iota are 0.2045 and 0.2666,
  against 0.8578 and 0.9898 with the atlas iota. The positive margin
  survives, but the claim that it is automatic at \(\iota=1\) is a
  gauge artifact.
* The sandwich lower bound must use the outer or cost defect, not
  the action image.

The structural replacement is the cost or the L2-Betti defect of the
boundary action, which are orbit equivalence and measure equivalence
invariants. The ledger has a new law L19 and a new direction D12.
The class defect of C117 does not use iota, so the exact part of the
composition-defect result is unaffected. The tables are `iota_gauge`
and `iota_gauge_summary`. The report is `data/IOTA_GAUGE.md`.

## 86. The naive cost bound is not iota

C120 computes the fixed-set measure of each channel generator. For a
Mealy automorphism with root permutation \(\pi_i\) and transition
table \(trans(i,a)\),
\[
\mu_i=\frac{1}{d}\sum_{a:\ a^{\pi_i}=a}\mu_{trans(i,a)}.
\]
The moved set has measure \(1-\mu_i\), and the natural generating set
gives the cost upper bound \(\sum_i(1-\mu_i)\).

All channel generators have measure-zero fixed sets. They move almost
every boundary point. The natural cost bound is therefore just the
number of generators: 2 for the 648 groups, 3 to 5 for the 1296
groups. The 648 groups give cost minus one equal to 1, which coincides
with their atlas iota 1.0. The 1296 groups give cost minus one from 2
to 4, against the atlas iota 0.9033. The sibling match is a
coincidence of the two-generator set.

The naive fixed-set cost bound is not the atlas iota. The cost is
still a distinct orbit equivalence invariant, but the bound needs the
infimum over generating sets, or the rank gradient of the level
stabilizer chain (Abért-Nikolov: cost equals one plus the rank
gradient under the chain conditions). The outer iota remains the
invariant extension datum, and the q-margin and maximal-merging
correction of C119 stand. The cost replacement is open.

The tables are `cost_bound` and `cost_bound_summary`. The report is
`data/COST_BOUND.md`.

## 87. Finite kernel ranks and the class-merging density

C121 computes the kernel \(N_n=\ker(G_n\to G_{n-1})\), its abelian
invariants, its minimal number of generators \(d(N_n)\), and the
finite kernel rank density
\[
\rho_n=\frac{d(N_n)-1}{|G_{n-1}|},
\]
for the eight channel candidates at levels 2 and 3 and the dense
group at level 4.

The kernels are direct products of copies of \(S_3\), with
abelianization \(C_2^d\). The ranks are \(2\) or \(3\) at level 2, \(6\)
to \(9\) at level 3, and \(26\) at dense level 4. The densities fall
from \(0.17\) to \(0.33\) at level 2, to \(0.004\) to \(0.008\) at
level 3, to \(1.9\times10^{-9}\) at level 4. The dense level-4 kernel
is an index-two subgroup of \(S_3^{27}\), rank 26, abelianization
\(C_2^{26}\).

The relation to the subexponential class-growth analysis is exact.
The orbit-counting lemma needs two inputs. The distortion \(L(n)\)
controls how far a class representative can be. The kernel rank
density controls how many classes can merge under the extension. The
extension builds the classes of \(G_n\) from the classes of \(N_n\)
and the action of \(G_{n-1}\). The outer iota measures the survival
and fusion of the classes. The kernel rank \(d(N_n)\) measures the
number of independent merging directions. The q-margin
\(\delta=q-\alpha+\iota\) is the finite-level survival margin. The
density \(\rho_n\) is the per-element merging cost.

The subexponential bound needs both. A small \(\rho_n\) means few
independent merging directions per group element, which is the
structural condition behind the subexponential orbit bound. It does
not replace \(L(n)\).

At the infinite level, the merging count becomes the rank gradient
of the level stabilizer chain, and the Abért-Nikolov theorem gives
cost equals one plus the rank gradient. If the rank gradient is
small, the cost is near one and the orbit count is small. The finite
kernel densities decay rapidly, which is consistent with this. But
the finite kernel is a quotient of the infinite level stabilizer.
The true rank gradient needs the minimal number of generators of the
infinite level stabilizers, which remains open.

The tables are `kernel_rank` and `kernel_rank_summary`. The report is
`data/KERNEL_RANK.md`.

## 88. The sandwich lower bound from the kernel ranks

C122. The class-information sandwich (L8) is
\(\alpha(N)-\iota\le\alpha(G)\). It was previously unchecked because
the kernel class count \(k(N)\) was missing. C121 supplies the finite
kernels.

The dense level-3 kernel is exactly \(S_3^9\). Therefore
\[
k(N)=3^9=19683,\qquad
\alpha(N)=\frac{\log_2 3^9}{\log_2 6^9}
=\frac{\log_2 3}{\log_2 6}=0.613147.
\]
The outer action image is a quotient of \(Q\), so
\(\iota\le\log_2|Q|/\log_2|G|\). For the dense level-3 extension,
\(Q\) has order 1296 and \(G\) has order 13060694016. Thus
\[
\iota_{\max}=\frac{\log_2 1296}{\log_2 13060694016}=0.30769,
\]
and the sandwich lower bound is
\[
\alpha(N)-\iota_{\max}=0.30546.
\]
The exact value is
\[
\alpha(G_3)=\frac{\log_2 2530}{\log_2 13060694016}=0.336411.
\]
The lower bound holds. This is the first exact level-3 check of the
sandwich, and it uses the outer iota of C119, not the gauge-inflated
action image.

The 648 sibling's level-3 kernel has order 1259712. Its exact
class number is \(k(N_3)=3375=15^3\), so
\(\alpha(N_3)=\log_2 3375/\log_2 1259712=0.5783\). The maximum outer
iota is 0.3155. The sandwich floor is 0.2628, positive. The actual
\(\alpha(G_3)\) is unknown, so this is a prediction. The dense case
is the verified inequality.

The sandwich is the quantitative bridge between the extension kernel
and the level class information. The kernel class count and the outer
iota give a lower bound on \(\alpha(G_n)\). The quotient gives the
upper bound. The previous orbit-counting lemma uses the class counts
and \(L(n)\). The sandwich supplies a computable floor when the full
class count is out of reach, as it is for the sibling. The kernel
rank density (C121) is the merging side, the outer iota (C119) is the
survival side, and \(L(n)\) is the distortion side. The subexponential
class-growth bound needs all three.

The tables are `sandwich_check` and `sandwich_check_summary`. The
report is `data/SANDWICH_CHECK.md`.

## 89. Level-4 kernel bounds

C123. The direct conjugacy class counts of the level-4 kernels are
out of reach. `NrConjugacyClasses` timed out at 300 seconds for both
the dense and the sibling kernel.

The kernels are subgroups of \(S_3^{27}\). The index is 2 for the
dense group and 512 for the sibling. The abelianization gives the
number of linear characters, hence a lower bound on \(k(N_4)\). The
index gives an upper bound, because each \(S_3^{27}\) class splits
into at most index classes. The ranks are 26 for the dense group
(\(C_2^{26}\)) and 18 for the sibling (\(C_2^{18}\)).

The class-number bounds are
\[
k(N_4)\in[2^{26},2\cdot3^{27}]
\quad\text{dense},
\]
\[
k(N_4)\in[2^{18},512\cdot3^{27}]
\quad\text{sibling}.
\]
The corresponding class-information bounds are
\([0.3779,0.6366]\) for the dense group and
\([0.2961,0.8520]\) for the sibling. The maximum outer iotas are
\(0.3282\) and \(0.3275\). The sandwich floors are
\[
[0.0498,0.3084]\quad\text{dense},
\qquad
[-0.0314,0.5245]\quad\text{sibling}.
\]
The dense floor is positive from the rank alone. The sibling's rank
floor is vacuous, exactly as at level 3 before the exact class count
3375 turned it positive. The exact level-4 class number is the
bottleneck.

The level-4 class-growth analysis is correspondingly limited. The
dense case has a positive sandwich floor and a class-information
bracket. The sibling has a bracket but no positive lower floor from
the rank. The finite kernel rank densities at level 4 are
\(1.9\times10^{-9}\) for the dense group and \(2.1\times10^{-8}\) for
the sibling. They continue to decay, which is consistent with cost
near 1 and subexponential orbit growth. The true rank gradient of the
infinite level stabilizers remains open.

The tables are `level4_bounds` and `level4_bounds_summary`. The
report is `data/LEVEL4_BOUNDS.md`.

## 90. Index-2 class numbers and the dense level-4 floor

C124. For an index-2 subgroup \(H\) of \(S_3^n\) defined by the
product of the signs on a support \(S\) of size \(k\),
\[
k(H)=\frac{(3^k+3)\,3^{n-k}}{2}.
\]
GAP checks the formula on \(S_3^3\): \(k=1\) gives 27 classes, \(k=2\)
gives 18, and \(k=3\) gives 15.

The dense level-4 kernel \(N_4\) is an index-2 subgroup of
\(S_3^{27}\). Therefore
\[
k(N_4)\in\left[\frac{3^{27}+3}{2},\ 3^{27}\right]
=[3812798742495,\ 7625597484987].
\]
The class information is in \([0.6075,0.6221]\). The maximum outer
iota is 0.3282. The sandwich floor is
\[
[0.2793,0.2939].
\]
The rank-based dense floor 0.0498 improves to at least 0.2793. The
exact value depends on the support size of the sign functional, but
the floor is positive for every support.

The sibling level-4 kernel has index 512 in \(S_3^{27}\). The
index-2 formula does not apply, and the exact value needs the
sibling's matroid. Section 91 gives the general index-\(2^m\)
formula and a rigorous positive floor.

The dense level-4 floor is now 0.2793 at worst, close to the level-3
floors 0.3055 (dense) and 0.2628 (sibling). The dense group's class
information is bounded below at level 4 without knowing its exact
class number. The sibling remains the bottleneck. The class-growth
analysis has a strong dense level-4 input and a positive but wide
sibling level-4 input.

The tables are `index2_class` and `index2_class_summary`. The report
is `data/INDEX2_CLASS.md`.

## 91. Matroid class formula and the sibling level-4 floor

C125. Let \(N=\ker\phi\) with \(\phi:S_3^{27}\to C_2^m\)
surjective, so that \(N\) contains \(A_3^{27}\) and has index
\(2^m\). The conjugacy classes of \(N\) are counted by
\[
k(N)=\sum_{T\subseteq[27]}2^{|T|+m-2r(T)},
\]
where \(r(T)\) is the rank of the sign vectors \(\phi(e_i)\) for
\(i\in T\). This is the rank generating function of the binary
matroid of the \(27\) sign vectors. For \(m=1\) the formula
reduces to the C124 index-2 formula.

The general-position matroid maximizes every \(r(T)\), so it
minimizes \(k(N)\). For the sibling, \(m=9\) and
\[
k(N_4)\ge 14904823581,\qquad \alpha(N_4)\ge 0.5559.
\]
The maximum outer iota is 0.3275, so the sibling level-4 sandwich
floor is at least
\[
0.5559-0.3275=0.2284.
\]
This replaces the vacuous rank floor \(-0.0314\).

The concentrated matroid gives \(3.813\times10^{12}\) classes and a
floor of 0.3600. That is the upper scale, not a proven upper bound.
The exact sibling matroid is not identified, so the exact class
number lies between.

Both level-4 kernels now have rigorous positive floors: the dense
group at least 0.2793 and the sibling at least 0.2284. The sibling
floor is below its level-3 floor 0.2628, so the finite-level class
information still weakens with level. The infinite rank gradient is
the remaining bridge.

The tables are `matroid_class` and `matroid_class_summary`. The
report is `data/MATROID_CLASS.md`.

## 92. Rank-gradient bracket for the sibling

C126. The infinite sibling \(G\) is 2-generated and acts on the
ternary tree with level groups of orders
\(6, 648, 816293376, 1.631774235698698\times10^{27}\). The level
stabilizers \(\mathrm{St}_G(n)\) form a Farber chain. The rank
gradient is
\[
\mathrm{rg}=\lim_n\frac{d(\mathrm{St}_G(n))-1}{|G_n|}.
\]
By Abert-Nikolov it equals \(\mathrm{cost}(E)-1\) for the boundary
orbit relation. The orbital graphing has two generators, so its
cost is at most 2. Since cost is at least 1,
\[
0\le\mathrm{rg}\le 1.
\]

The index of \(\mathrm{St}_G(1)\) is 6, so Schreier's lemma gives
\[
d(\mathrm{St}_G(1))\le 1+(2-1)6=7.
\]
The finite quotients have abelianization \(C_2^2\) at depth 1 for
levels 2, 3 and 4, and are 2-generated through level 4. At depth 2
the abelianization is \(C_2^6\) at levels 3 and 4. Hence
\[
2\le d(\mathrm{St}_G(1))\le 7,
\]
and the first-level ratio lies in \([1/6,1]\). If the observed
2-generation persists, the sharper bound is \(\mathrm{rg}\le1/6\).
The exact value is open. It needs the infinite presentation or the
abelianization recursion with the virtual endomorphism.

The tables are `rank_gradient` and `rank_gradient_summary`. The
report is `data/RANK_GRADIENT.md`.

## 93. Class fusion and the infinite bridge

C127. The sibling has exact class numbers
\[
k(G_1)=3,\qquad k(G_2)=17,\qquad k(G_3)=702.
\]
The level-3 number was previously recorded as out of reach. The
class information is
\[
\alpha_1=0.6131,\qquad \alpha_2=0.4376,\qquad \alpha_3=0.3194,
\]
so it falls with the level.

The class tower is a channel. For a random element let \(C_n\) be
its class. The class at level \(n\) determines the class at level
\(n-1\). The weighted class entropies are
\[
H(C_1)=1.459,\quad H(C_2)=3.446,\quad H(C_3)=6.872
\]
bits. The added information is
\[
H(C_2\mid C_1)=1.987,\qquad H(C_3\mid C_2)=3.426
\]
bits, with normalized rates 0.294 and 0.169. The 702 classes of
\(G_3\) map onto the 17 classes of \(G_2\) with fibers between 3
and 196. One parent class receives 196 of the 702 classes. The
tower is coherent rather than product-like.

The counting bound is
\[
c_G(R)\le\min_n\left\{k(G_n)\,N_n(R)\right\},
\]
where \(N_n(R)\) is the number of class portraits at depth \(n\)
reachable by words of length at most \(R\). The fusion entropy is
a diagnostic. Replacing \(k(G_n)\) by \(2^{H(C_n)}\) requires a
concentration or max-fiber theorem that controls the tail, which
is not proved. The structural counterpart is the section-coherence
cocycle: the finite merging schemes must agree on overlaps to
pass to the infinite group. That obstruction is what the earlier
constructions kept hitting.

The tables are `class_fusion`, `class_fusion_matrix` and
`class_fusion_summary`. The report is `data/CLASS_FUSION.md`.

## 94. Fusion family comparison

C128. The class-fusion channel is computed for Hanoi3, the 648
sibling and the dense group at levels 2 and 3. The exact class
numbers are
\[
\begin{array}{c|ccc}
 & \text{Hanoi3} & \text{sibling} & \text{dense}\\
\hline
k(G_2) & 14 & 17 & 22\\
k(G_3) & 427 & 702 & 2530
\end{array}
\]
The level-3 class information is \(0.2952, 0.3194, 0.3364\). The
added entropy at level 3 is \(3.408, 3.426, 4.309\) bits. The
maximum fiber is \(90, 196, 495\), with max/mean ratios
\(2.95, 4.75, 4.30\). The effective support share \(2^{H(C_3)}/k_3\)
is \(0.269, 0.167, 0.116\).

The statistics do not single out the sibling. Hanoi3 has almost
the same added entropy and a more uniform fiber distribution. The
dense group has the smallest effective share and the largest class
count. The sibling is the most skewed by max/mean, but the dense
group is close. Only that ordering puts the sibling first.

The q ordering is sibling, Hanoi3, dense, with \(q_3=0.3747,
0.3519, 0.3367\). It matches the max/mean ordering only in the
sibling's first place. It does not match the effective-share
ordering. So the finite fusion statistics do not give a clean
cross-axis law with q.

The negative result is informative. The level-3 fusion matrix is
not enough to separate the counterexample candidate from the known
L-presented branch group. The bridge must include the word-length
distortion and the section-coherence cocycle, not the fusion counts
alone.

The tables are `fusion_family` and `fusion_family_summary`. The
report is `data/FUSION_FAMILY.md`.

## 95. Axis separation across the channel family

C129. The class-fusion statistics of C128 do not separate the
sibling from Hanoi3 or the dense group. The spectral and mixing
axes do. At level 3:
\[
\begin{array}{c|ccc}
 & \text{Hanoi3} & \text{sibling} & \text{dense}\\
\hline
\alpha_3 & 0.2952 & 0.3194 & 0.3364\\
\text{effective share} & 0.269 & 0.167 & 0.116\\
q_3 & 0.3519 & 0.3747 & 0.3367\\
\text{gap}_3 & 0.0713 & 0.0256 & 0.1359\\
g_3 & 0.801 & 1.112 & 0.606
\end{array}
\]
The sibling is in the middle on both class axes. It is the
extreme on all three spectral and mixing axes, and the pattern
holds at levels 2, 3 and 4: the largest \(q\), the smallest gap
and the largest gap exponent.

The class information and the fusion share are shared family
properties. The spectral and mixing data are not. The candidate's
signal is geometric and dynamical, not class-theoretic.

The consequence for the infinite bridge is direct. The
class-fusion channel is a constraint that all three groups
satisfy, so it cannot by itself identify the counterexample
candidate. The distortion and mixing side is where the sibling
separates, and that side must carry the infinite passage.

The tables are `axis_separation` and `axis_separation_summary`.
The report is `data/AXIS_SEPARATION.md`.
