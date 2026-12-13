# Axis and geometric-construction audit

Date: 2026-12-12. This note audits the three-axis information
geometry and the geometric constructions in the atlas. Sources of
truth: `THEORY_NOTES.md`, `data/atlas_info.sqlite`,
`data/atlas_extended.sqlite`, `data/fisher_path.json`,
`data/site_information.json`, `data/CAMPAIGN_REPORT.md`,
`construction_inventory.md`, and the Paper A soundness report. Paper B
(`self_similar_information_geometry.tex`) is treated as superseded
where it disagrees with the atlas.

## 1. What has been built

The atlas records five finite measurement devices and their level-wise
application.

1. The conjugation cloud and the centralizer kernel
   \(d_H(\kappa_g,\kappa_h)^2=2-2|C_G(g^{-1}h)|/|G|\).
2. The extension summary, with the outer action defect
   \(I_\alpha=\log_2|A^{\mathrm{out}}|\) and the cocycle profile.
3. The canonical Fisher-colored orbital complex, its colored Betti
   number, and its barcode.
4. The Gibbs-filtered Schreier complex, the symmetrized Laplacian
   \(L_n(\theta)\), the heat capacity and the Gibbs relative entropy.
5. The level-growth coordinates, namely the order and the class
   number, which the centralizer spectrum determines.

The three axes are the cloud coordinate \(\alpha_n\), the extension
coordinate \(\iota_n\), and the Gibbs coordinate \(q_n\). The profile
is \(\mathcal P_n=(\alpha_n,\iota_n,q_n)\). The index is its Euclidean
norm. The five sites are cloud, extension, orbital, Gibbs and level
growth. The Fisher construction embeds the profile in a Gaussian
statistical manifold. The operator bridge compares the Gibbs state
with the KMS/Bernoulli state and separates the C*-algebraic
coordinates from the combinatorial ones.

Population. The extended atlas has 133 `tree_axis` rows, 269
`family_axis_correlation` rows, a balanced 37-row `stratified_sample`
with 24 infinite families and 13 automata, 100,848 decidable pairs in
the site-information layer, fixed towers for \(d=3,\dots,40\),
wreath profiles for \(A_4\) to \(A_7\), and the automata universes.

Main families with deepest three-axis data:

| family | level | \(\alpha\) | \(\iota\) | \(q\) | status |
|---|---:|---:|---:|---:|---|
| Grigorchuk | 5 | 0.4215 | 0.5455 | 0.3115 | data check out |
| Basilica | 4 | 0.5000 | 0.5000 | 0.3438 | data check out |
| GS3 | 3 | 0.5302 | 0.4286 | 0.2608 | data check out |
| Hanoi | 2 | 0.4076 | 0.2768 | 0.3210 | data check out |
| FG | 3 | 0.4669 | 0.4000 | 0.2423 | data check out |
| growing rank \(A_5\wr S_{20}\) | 20 | 0.1337 | 0.3408 | 0.0705 | data check out |
| \(A_4\) tower | 3 | 0.287 | 0.238 corrected | 0.0175 | \(\iota\) was wrong |
| \(A_5\) tower | 3 | 0.197 | 0.194 corrected | 0.0147 | \(\iota\) was wrong |
| \(A_6\) tower | 3 | 0.164 | 0.163 corrected | 0.0400 | \(\iota\) was wrong |
| \(A_7\) tower | 3 | 0.139 | 0.140 corrected | 0.0440 | \(\iota\) was wrong |

## 2. Checks that pass

Cloud axis. The centralizer kernel is exact. The class distribution
\(p_C=|C|/|G|\) and the class exponent are computed from the spectrum.
The domination \(q_n\le\alpha_n\) holds on every one of the 69
`tree_axis` rows with both coordinates positive, with maximum ratio
0.7874 at Hanoi. The stratified-sample correlations match the notes:
\(\alpha\)-\(\iota\) Pearson \(0.044\), \(\alpha\)-\(q\) Pearson
\(0.526\). The full 269-row atlas gives \(\alpha\)-\(\iota=-0.479\), so
the stratum dependence claimed in the ledger is real.

Extension axis. The outer-action correction is implemented for Hanoi
(9.34 to 2.58 bits) and the fiber tower (12.81 to 1.00 bits). The
Grigorchuk, Basilica, GS3, Hanoi, FG and growing-rank extension
coordinates in `tree_axis` match the notes and the stored point tables.

Gibbs axis. The exact second-moment identities are correct. The
algebra checks: Grigorchuk \(m_2=7/8-3/2^{n+1}\) gives mean
\(3/4-1/N\) and variance \(5/16-1/N^2\), Basilica
\(m_2=29/32\) gives mean \(3/4\) and variance \(11/32\), and the
difference is \(1/32+1/N^2\). The `spectral_sums` table agrees with
\(\sum_s\mathrm{Fix}=N+4\) and \(N/2\). The KMS comparison is labelled
numerical, not theorem, which is correct.

Formal bounds. The projection bound \(k(Q)\le k(E)\le |K|k(Q)\) is
correct. The orbit-count lemma and the affine action
\(e\cdot k=\alpha_x(e)(eke^{-1})\) are correct. The \(D_{10}\)
counterexample to \(k(Q)k(K)/|A|\) checks: \(k(D_{10})=4\) and
\(2\cdot 5/2=5\). The corrected bound
\(k(E)\ge\lceil|K|/|A|\rceil+k(Q)-1\) is valid, and the tower form
with \(|Z(K_n)|/2^{I_\alpha(n)}\) follows.

Fixed-tower class data. The level-2 values reproduce the wreath
recursion: \(k(A_4\wr A_4)=78\), \(\alpha_2=0.3507\),
\(k(A_5\wr A_5)=337\), \(\alpha_2=0.2369\),
\(k(A_6\wr A_6)=2744\), \(\alpha_2=0.1922\), and the \(A_7\) profile
gives \(k(A_7\wr A_7)=22095\), \(\alpha_2=0.1597\). The level-3
exponents in the notes, \(0.287,0.197,0.164,0.139\), agree with the
exact wreath recursion, which predicts \(0.2864,0.1970,0.1644,0.1393\).

## 3. Findings

### F1. The fixed-tower extension coordinate is wrong (critical)

The theory notes and the profile table give \(\iota\approx0\) for the
\(A_4\) to \(A_7\) towers. The definition in Section 2.2 uses the outer
defect. For the fixed tower the level kernel is
\(K_n=A_d^{d^{n-1}}\) and the outer action image is the whole top
group \(G_{n-1}\). Hence
\[
I_\alpha(n)=\log_2|G_{n-1}|,
\qquad
\iota_n=
\frac{\log_2|G_{n-1}|}
{d^{n-1}\log_2|A_d|+\log_2|G_{n-1}|}
=
\frac{d^{n-1}-1}{d^n-1}\longrightarrow\frac1d.
\]
The error in the notes is the estimate
\(\log_2|G_n|\sim|G_{n-1}|\log_2|A_d|\). The correct order is
\(\log_2|G_n|=d^{n-1}\log_2|A_d|+\log_2|G_{n-1}|\). The atlas
already contains the correct level-2 values in `stratified_sample`:
\(\iota=0.2\) for \(A_4\), \(0.1667\) for \(A_5\), \(0.1429\) for
\(A_6\), namely \(1/(d+1)\).

Corrected level-3 profiles and indices:

| \(d\) | \(\alpha_3\) | \(\iota_3\) | \(q_3\) | index (corrected) | index (old, \(\iota=0\)) |
|---:|---:|---:|---:|---:|---:|
| 4 | 0.287 | 0.2381 | 0.0175 | 0.3733 | 0.2875 |
| 5 | 0.197 | 0.1935 | 0.0147 | 0.2766 | 0.1975 |
| 6 | 0.164 | 0.1628 | 0.0400 | 0.2345 | 0.1688 |
| 7 | 0.139 | 0.1404 | 0.0440 | 0.2024 | 0.1458 |

The fixed towers are therefore not cloud-dominated. The cloud and
extension coordinates are comparable. The claim in the notes that the
\(A_4\) tower is the opposite of the growing-rank example, with its
index dominated by class information, is false. The comparison is
roughly balanced.

### F2. The alternating \(L\)-presentation theorem is wrong (critical)

The status ledger says "Alternating tower L-presentation: theorem,
finite L-presentation proved, \(\Gamma_A\) finitely presented". The
theory notes repeat the claim in Section 25. The tower is the same
\(G_n=A_{n+4}\wr G_{n-1}\) as in the alternating-tower paper. The
paper proves that the direct limit and
\(\Gamma_A=G_\infty^A\rtimes_\psi\mathbb Z\) are not finitely
generated. The audit of the claimed proof found two errors:

- The shift adds new local generators at every level, so the proposed
  \(L\)-presentation is not a finite \(L\)-presentation. The seed
  endomorphisms are not endomorphisms of a fixed finitely generated
  free group.
- The wreath-product presentation lemma used in the proof forces
  \([x,y]=1\) and makes the local group abelian, which is false for
  \(A_m\). The correct presentation uses one copy per block and
  commutation only for distinct blocks.

Consequences. The rows "Simple alternating tower: finitely presented"
and "Simple alternating tower growth: exponential word growth
proved" are not standard statements, because the group is not finitely
generated. The free subsemigroup generated by \(z\) and \(xz\) proves
that the subgroup they generate is free, not that the group has
exponential word growth in the usual sense. The status ledger must
retract or qualify these rows and Section 25 must be rewritten or
removed.

### F3. The five-site unique-information numbers are stale (major)

The notes give Gibbs 0.831, extension 0.048, orbital 0.012, growth
0.0008, cloud 0.0002. The stored `site_information` table in both
databases, and `site_information.json`, give:

| site | notes | stored |
|---|---:|---:|
| Gibbs | 0.831 | 0.7945 |
| extension | 0.048 | 0.0380 |
| orbital | 0.012 | 0.2032 |
| growth | 0.0008 | 0.000795 |
| cloud | 0.0002 | 0.000187 |

The orbital discrepancy is a factor of 17. Orbital has the
third-largest unique information, not a negligible one. The largest
pairwise mutual information is extension-orbital at 0.373. The claim
"orbital rank is a shadow of extension or Gibbs" should read
"orbital is strongly coupled to extension", and the "or Gibbs" part is
not supported, since orbital-Gibbs mutual information is
\(2.4\times10^{-6}\).

### F4. The Fisher path numbers in the notes do not reproduce (major)

Recomputing the Gaussian lengths from `fisher_path_points` and
`fisher_metric` reproduces the stored `fisher_path` table exactly.
The table gives diagonal per-step lengths 1.841 (GS3), 2.155 (FG),
1.631 (Basilica), 1.443 (Grigorchuk), 0.254 (growing rank), and full
per-step lengths 3.199, 3.641, 2.061, 2.467, 0.324. The notes give
1.574, 1.542, 1.271, 1.050, 0.202, which match neither metric. The
notes' totals "3.63 against 3.15" also match neither stored total. The
numbers are from an earlier covariance.

The qualitative claim also depends on the metric. The diagonal total
for growing rank is 4.574 against 4.328 for Grigorchuk, a small gap.
The full total is 5.834 for growing rank against 7.401 for
Grigorchuk, so the claimed ordering reverses. The Fisher metric is a
Gaussian fit on six reference points, not the intrinsic product
manifold of Section 4.1. The path lengths should be reported as a
provisional Gaussian chart, not as geometric facts.

Minor bug: `fisher_path` records one step for `hanoi3` although the
path has one point. The step count should be zero.

### F5. The Gibbs axis has two incompatible coordinates (major)

The three-axis profile uses the generating-set heat capacity
`heat_capacity` in `tree_axis`. For Grigorchuk level 4 this is 0.309.
The theory notes Section 11 says the canonical color-layer value
`q_layers_mean` is the one to use in the Gibbs axis. For Grigorchuk
level 4 that is 0.447. The two differ by 45 percent. The trends also
differ: for Grigorchuk the canonical values decrease over levels 2 to
4 (0.667, 0.545, 0.447) while the generating-set values increase
(0.250, 0.297, 0.309).

The `canonical_gibbs` table contains three different scalars:
`q_canonical` (the union-weight scalarization), `q_layers_mean` (the
dimension-weighted average), and `q_layers_union`. The notes' table
uses `q_layers_mean` under the name \(q^{\mathrm{can}}\), while the
column named `q_canonical` is a different quantity. The vocabulary
must be fixed.

The choice changes the cloud-Gibbs domination conjecture. With the
generating-set \(q\) the inequality \(q\le\alpha\) holds on all 69
comparable rows. With the canonical \(q\) it fails at Basilica level
3: \(q^{\mathrm{can}}=13/21=0.6190\) against \(\alpha=0.6167\). The
conjecture is coordinate-dependent and must be restated for a named
coordinate.

### F6. The class-dual formula in the operator bridge is wrong (moderate)

The notes state that the centralizer size of the class dual to an
irreducible \(\pi\) is \(|G_n|/d_\pi^2\). This is false in general.
For \(S_3\) and the two-dimensional irreducible, \(|G|/d_\pi^2=3/2\),
and no class has centralizer \(3/2\). The non-identity class carrying
the character is the 3-cycle class with centralizer 3. The correct
identity is
\[
|C_G(g)|=\sum_{\pi}|\chi_\pi(g)|^2.
\]
The C*-algebraic conclusion survives, because the character table,
hence the centralizer spectrum, is recoverable from
\(C^*(G_n)\). The displayed formula should be replaced by this sum.

### F7. Status-ledger hygiene (moderate)

The status ledger mixes current results with stale and retracted ones.
The rows that conflict with the record are:

- "Alternating tower L-presentation" and "Simple alternating tower"
  (F2).
- "Simple alternating tower growth" (F2).
- "Orbital rank is a shadow of extension or Gibbs": the data support
  extension, not Gibbs (F3).
- "Fixed alternating tower bound": true but not sharp, and the
  profile's \(\iota\approx0\) is wrong (F1, F8).
- "A4 tower class exponent bounded below by 0.1684": true but weak.
  The exact limit gives 0.2662 (F8).

The ledger should separate proved, computed-provisional, retracted and
open rows, with a date for each.

### F8. The fixed tower has an exact positive limit, and \(A_{10}\)
data are new (improvement)

The exact wreath recursion gives
\(k(A_{10}\wr A_{10})=341\,341\,920\), hence
\(\alpha_2=0.1239459\). The identity-top dominance gives the exact
limit
\[
\alpha_n\longrightarrow
\alpha_\infty(d)=\frac{(d^2-1)\alpha_2(d)-1}{d^2}
\]
for each fixed \(d\). The values are:

| \(d\) | \(\alpha_2\) | \(\alpha_\infty\) | atlas lower | atlas upper |
|---:|---:|---:|---:|---:|
| 4 | 0.350654 | 0.266238 | 0.168414 | 0.557886 |
| 5 | 0.236916 | 0.187439 | 0.114470 | 0.393088 |
| 6 | 0.192152 | 0.159036 | 0.087004 | 0.330594 |
| 7 | 0.159651 | 0.135985 | 0.070105 | 0.280544 |
| 10 | 0.123946 | 0.112706 | 0.043799 | 0.220526 |

The exact limit is a stronger lower bound than the atlas's
`lower_alpha` and a sharper upper bound than \(\alpha(A_d)\). It also
settles the fixed-tower question: for every fixed \(d\) the level
exponent has a positive limit, so no \(V_d(A_d)\) gives
\(\alpha_n\to0\). The atlas says this in Section 17 with a two-sided
bound. The exact limit replaces the bound and adds the \(A_{10}\) row.

## 4. Data impact

## 4.1 Stored numbers that are wrong

`campaign_bits`, fixed-tower rows at level 3. The rows for
`A4_tower`, `A5_tower`, `A6_tower` and `A7_tower` have
`extension_information=0.0` and `iota=0.0`, with status
`partial_spectrum`. The zero is a placeholder, not a computation. The
correct outer extension is \(\log_2|G_2|\):

| row | stored extension | correct extension | stored \(\iota\) | correct \(\iota\) | correct \(\alpha\) |
|---|---:|---:|---:|---:|---:|
| A4 level 3 | 0.0 | 17.925 | 0.0 | 0.2381 | 0.2865 |
| A5 level 3 | 0.0 | 35.441 | 0.0 | 0.1935 | 0.1970 |
| A6 level 3 | 0.0 | 59.443 | 0.0 | 0.1628 | 0.1644 |
| A7 level 3 | 0.0 | 90.392 | 0.0 | 0.1404 | 0.1393 |

The level-2 rows are correct: \(3.585/0.2\), \(5.907/0.1667\),
\(8.492/0.1429\). The `partial_spectrum` status is correct, but the
notes' profile table read the placeholder zeros as values. The fix is
to fill the four rows or to exclude them and use level 2 in the
profile table.

`fisher_path`, `hanoi3`. The row has `n_points=1` and `steps=1`.
The step count should be zero. The lengths are zero either way.

`alternating_lpresentation`, level 3. The row says
`induction proved`. That status must be retracted. The level-1 and
level-2 rows are verified and stand.

`free_subsemigroup`. The rows claiming theorem status for
"\(\Gamma_A\) has exponential word growth" and for the orbit-counting
lemma as a statement about conjugacy growth must be qualified. The
free subsemigroup generated by \(z\) and \(xz\) is a subgroup
statement. Since \(\Gamma_A\) is not finitely generated, word growth
and conjugacy growth in the standard sense are not defined for it.

## 4.2 Stored numbers that are correct and prose that is stale

`site_information`. The stored values are orbital 0.2032, Gibbs
0.7945, extension 0.0380, growth 0.000795, cloud 0.000187. The notes'
0.012, 0.831 and 0.048 are stale. No table change is needed.

`fisher_path` lengths. The stored diagonal and full lengths
reproduce exactly from `fisher_path_points` and `fisher_metric`. The
notes' section 6.2 is stale. No table change is needed except the
Hanoi step count.

`canonical_gibbs`. The stored `q_layers_mean` values are correct. The
column naming is not. If the canonical coordinate is adopted for the
Gibbs axis, one row violates \(q\le\alpha\): Basilica level 3, with
\(q^{\mathrm{can}}=13/21=0.6190\) and \(\alpha=0.6167\). Under the
generating-set \(q\), all 69 comparable `tree_axis` rows satisfy
\(q\le\alpha\).

`stratified_sample` and `campaign_family`. The tower rows are the
level-2 profiles, the deepest level with a complete coordinate
vector. The values are correct. The `max_` labels are misleading,
because the level-2 \(q\) is not the maximum over levels (A4 level 1
has \(q=0.3125\)) and the level-2 \(\iota\) is not the limit
(A4 has \(\iota\to0.25\)). The correlations use the deepest-complete
convention. The \(\alpha\)-\(q\) correlation is 0.526 under this
convention and 0.136 under a true-maximum convention. The
\(\alpha\)-\(\iota\) correlation is 0.044 with the stored level-2
values, 0.0155 with the corrected level-3 values, and 0.0081 with the
level limits. The qualitative claim (small \(\alpha\)-\(\iota\)
correlation) survives, and the exact value depends on the convention.

`fixed_alternating_bounds`. The `lower_alpha` values are valid but
weak. The `level2_classes` column is filled only for \(d=4,5\), while
the data exist for \(d=6\) (2744, in `a_tower_spectrum`), \(d=7\)
(22095, in the A7 profile files) and \(d=10\) (341,341,920, new).
The exact limit can replace `lower_alpha` for these \(d\). No views
depend on the table.

`tree_axis`. The tower \(\iota\) rows are empty, not wrong. If the
extension coordinate is recorded for the towers, the corrected values
in the table above should be inserted.

## 4.3 Derived-statistic sensitivity

| statistic | stored | corrected level-3 \(\iota\) | limit \(\iota\) or max-\(q\) convention |
|---|---:|---:|---:|
| \(\alpha\)-\(\iota\) Pearson, 37-row sample | 0.0440 | 0.0155 | 0.0081 |
| \(\alpha\)-\(q\) Pearson, 37-row sample | 0.5257 | 0.5257 | 0.1362 under true max \(q\) |
| \(q\le\alpha\), generating-set \(q\) | 69/69 pass | 69/69 pass | max ratio 0.787 |
| \(q\le\alpha\), canonical \(q\) | 10/11 pass | 10/11 pass | Basilica level 3 fails |

The headline \(\alpha\)-\(q\) correlation is the one statistic whose
value is materially convention-dependent. The \(\alpha\)-\(\iota\)
correlation is robust in sign and small size.

## 4.4 Verdict on the data

One numeric field cluster is wrong: the four level-3 tower rows in
`campaign_bits`. Two status blocks are wrong: the level-3
`alternating_lpresentation` row and the `free_subsemigroup` theorem
rows. One minor bug: the Hanoi step count. The aggregate tables used
for the correlations (`campaign_family`, `stratified_sample`,
`family_landscape`) are at level 2 and correct. The fixed-tower bounds
table is incomplete rather than wrong. The remaining discrepancies
are prose in the theory notes.

## 5. What checks out and what does not

Checks out:

- the cloud axis definitions, the centralizer kernel, and the
  class-entropy computations,
- the exact spectral second moment and the heat-capacity separation,
- the projection bound, the orbit-count lemma, the \(D_{10}\)
  counterexample, and the corrected extension bound,
- the non-tower three-axis profiles and the growing-rank family,
- the fixed-tower level-2 and level-3 class data.

Does not check out:

- the fixed-tower extension coordinate \(\iota\approx0\) (F1),
- the finite \(L\)-presentation and finite presentability of
  \(\Gamma_A\) (F2),
- the five-site unique-information numbers (F3),
- the Fisher path numbers and the metric-independent ranking (F4),
- the class-dual centralizer formula (F6).

Needs a decision:

- which Gibbs coordinate defines the axis, the generating-set \(q\)
  or the canonical \(q^{\mathrm{can}}\) (F5),
- whether the Gaussian Fisher chart is reported as provisional or
  replaced by the intrinsic product metric (F4).

## 6. Recommended fixes

1. Fill or exclude the four level-3 tower rows in `campaign_bits`.
   Recompute the profile table in Section 6.1 with the outer extension
   coordinate. Update the indices, the partial order and the
   information-conservation examples.
2. Mark Section 25, the level-3 `alternating_lpresentation` row, and
   the `free_subsemigroup` growth rows as retracted and align them
   with the alternating-tower paper.
3. Regenerate Section 6.2 from `fisher_path`. State the metric and
   remove the metric-dependent ordering claim. Fix the Hanoi step
   count.
4. Replace the five-site numbers with the `site_information` values
   and rewrite the orbital paragraph.
5. Rename the Gibbs scalars, choose one for the axis, and restate
   \(q\le\alpha\) for that choice.
6. Correct the class-dual formula with the character-sum identity.
7. Add the \(A_6\), \(A_7\) and \(A_{10}\) level-2 rows to
   `fixed_alternating_bounds` and add the exact fixed-tower limit. Use
   the limit in place of `lower_alpha` where the level-2 class number
   is known.
8. State the level convention of `stratified_sample` in the column
   names or in the documentation, and report the correlation under the
   chosen convention.

## 7. Expansion run 2026-12-12

The run added 56 records over 27 families and 14 fixed-tower limits.
Tables written: `tree_axis`, `campaign_bits`, `campaign_family`,
`fixed_alternating_bounds` (updated), and the new
`fixed_tower_limits`. The insertion is reproducible from
`data/family_expansion.json` through
`scripts/build_family_expansion.py`, now the last step of
`scripts/build_all.py`.

What was computed:

- \(V_d(G)\) fixed towers at level 2 and level 3 for \(G=A_d,S_d\)
  with \(d=4,\dots,10\), and for the regular groups \(D_8,Q_8,S_3,V_4,C_4\).
  Level 2 has class, extension and Gibbs data. Level 3 has class and
  extension data.
- Generating-set realizations at level 2: minimal (top generators plus
  one base block) against all-blocks, for \(A_4,A_5,A_{10},S_4,S_{10}\).
- The growing alternating tower \(A_6\wr A_5\) at level 2:
  \(k=1036\), \(\alpha=0.2071\).
- The 648 sibling, levels 1 to 6.
- The standard GS(3) recursion \(b=(a,1,b)\), levels 1 to 6.

Findings:

1. The exact fixed-tower limit is now in `fixed_tower_limits`. For
   \(A_d\) the limits run \(0.2662,0.1874,0.1590,0.1360,0.1326,0.1202,0.1127\)
   for \(d=4,\dots,10\). For \(S_d\) they run
   \(0.2471,0.2054,0.1893,0.1673,0.1565,0.1445,0.1369\). Each is
   stronger than the old `lower_alpha` and below the local exponent
   \(\alpha(A_d)\) or \(\alpha(S_d)\). The fixed towers are not
   class-poor for any fixed \(d\).
2. The cloud-Gibbs domination conjecture fails. The 648 sibling has
   \(q_3=0.3747\) against \(\alpha_3=0.3194\). This is the first
   observed violation. The ratio \(q/\alpha\) rises from 0.84 at level
   1 to 0.98 at level 2 and 1.17 at level 3. The conjecture is false
   for the atlas's generating-set \(q\).
3. The Gibbs coordinate is strongly generating-set dependent. At level
   2 the minimal and all-blocks realizations give \(q=0.1006\) against
   \(0.0250\) for \(A_4\), \(0.0642\) against \(0.0036\) for \(A_{10}\),
   \(0.1865\) against \(0.0350\) for \(S_4\), and \(0.0930\) against
   \(0.0044\) for \(S_{10}\). Group comparisons need the canonical
   color-layer coordinate, not this heat capacity.
4. On the 27 complete new profiles the axis correlations are
   \(\alpha\)-\(\iota=-0.089\), \(\alpha\)-\(q=0.429\),
   \(\iota\)-\(q=0.031\), and \(\alpha\)-index \(=0.978\). The
   \(\alpha\)-\(q\) coupling is weaker than the atlas's 0.526 and the
   \(\alpha\)-\(\iota\) coupling is near zero.
5. The local group controls the fixed-tower exponent. The regular
   local groups are class-rich, with
   \(\alpha_2=0.6459,0.6728,0.5782,0.5772,0.4113\) for
   \(C_4,V_4,D_8,Q_8,S_3\). The simple groups \(A_d\) and \(S_d\) have
   \(\alpha_2=0.124\) to \(0.351\). The \(S_d\) towers sit at
   \(q/\alpha\approx0.62\), while the \(A_d\) ratio rises from 0.29 at
   \(d=4\) to 0.52 at \(d=10\).
6. The standard GS(3) recursion \(b=(a,1,b)\) has level orders
   \(3,81,59049\), distinct from the atlas's FR GS3 orders
   \(3,27,2187,3^{19}\). This confirms the convention warning in the
   GS3 audit. The standard family is stored as `gs3_std` and must not
   be conflated with `gs3`.

Open for the overnight run: the sibling level-3 extension coordinate,
the standard GS(3) level-2 extension and level-3 class number, the
all-blocks realizations for the remaining \(V_d(G)\) families, the
level-3 Gibbs coordinate for the fixed towers, and the canonical
color-layer Gibbs coordinate for the new families.
