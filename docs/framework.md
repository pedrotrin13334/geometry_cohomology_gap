---

## v1 framework summary text (also written to `framework_notes` and `meta`)

**Complexity-profile framework (effective geometry).** The atlas is augmented with a complexity profile per group: $(k_1, k_2^\theta, k_3)$ where $k_1$ is state complexity (size of the finite-state wreath recursion, or bounded shortest presentation length for finite groups), $k_2^\theta = \frac{1}{\log_2|G|}\sum_{i=1}^r ((1-\theta)+\theta\,k_1(Q_i))$ is weighted decomposition depth along a maximal subgroup chain with factors $Q_i = M_i/M_{i+1}$ (primary $\theta = 1/2$; endpoints $\theta = 0,1$ recorded), and $k_3 = 1 - 2^{-\ell}$ encodes the word-problem Turing level $\ell$ (0 = decidable, 1 = c.e. undecidable, 2 = $\Sigma^0_2$, $\infty$ = outside the arithmetical hierarchy). On the finite-state automaton class $k_3 = 0$ uniformly (Grigorchuk–Nekrashevych–Sushchanskii), so the working cloud is $(k_1, k_2^{1/2})$. The **effective moduli space** $\mathcal{M}$ is the closure of the cloud in $\mathbb{R}_{\ge 0} \times [0,1]$, stratified by structural type; it is **not** a manifold and **not** an algebraic moduli space—there is no deformation functor, no canonical metric, no immersion. Geometry is **effective**: computable points, computably enumerable regions, leave-one-out nearest-point projection under $d_w((a,b),(a',b')) = \sqrt{w_1(a-a')^2 + w_2(b-b')^2}$ with $w_1 = 1/\max k_1$, $w_2 = 1$, and enumerable fibers. **Fiber purity** is the requirement that each profile point's fiber lies in one structural type; mixed fibers flag region-separation failure. The **wreath-recursion layer** (branch depth, extension index, regular-branch / contracting / self-replicating booleans) is recorded in separate columns, not folded into the axes.

**The construction datum (currently: the automaton-group datum).** A profile point $p$ does not determine a group: the fiber $\Phi^{-1}(p)$ is a large class of non-isomorphic groups with the same profile. Realization of a group therefore requires a construction datum $d$ in addition to $p$: a profile-realization operator $\mathcal{R}(p, d) \to G$ is a function of the pair, never of $p$ alone (a $p$-only operator would be an arbitrary section and would not extrapolate). The datum used for this atlas is the **finite-state self-similar (automaton-group) datum** $d = (S, \Phi)$: a finite generating set $S$ and a finite-state wreath recursion $\Phi: S \to (F(S))^d \rtimes S_d$ with faithful induced action on the rooted tree $T_d$; the recursion is the presentation (no separate relator set). This datum is universal exactly over the **automaton groups**—the class on which the word problem is decidable (GNS), which is why Axis 3 collapses—and the atlas records are expected to be automaton groups in this sense. The datum carries the state count ($k_1$ proxy) and the recursion structure (branch depth, extension index, when the branch subgroup $K$ is supplied); it does **not** carry finite presentability (state complexity $\ne$ presentation length; an automaton group need not be finitely presentable) and does not carry the word-problem level (set by GNS). Groups whose datum is not a finite-state recursion (presentation-only records) are flagged and excluded from the 2-axis cloud, not silently converted. "Recover a group with the same profile" is achievable only as realization via $(p, d)$ or as fiber enumeration with a canonical representative (e.g., minimal state count), never as unique recovery; the structural intuition survives as region separation plus fiber purity, not as reconstruction. The **extrapolation** condition on $\mathcal{R}(p, d)$ is: defined on all $p$ in a region, profile preservation $\Phi(\mathcal{R}(p,d)) = p$ up to encoding slack, and image not contained in the seed set (varying datum parameters—state count, recursion type, branch subgroup, level—produces new groups). Only the generative-parameter seed table is produced in this task; the operator is a later task.

---

## v2 framework summary text (versioned revision; also written to `framework_notes` and `meta`)

**Complexity-profile framework v2.0 (effective geometry revision; additions only).** Version 2 revises the two coordinates that the v1 atlas audit found degenerate, without modifying any existing atlas record or v1 table: (a) $k_1^{v2}(G)$ is the number of nontrivial states of the minimal reduced Mealy automaton generating the finite-state datum (Mealy-equivalent states coalesced; the trivial identity fixed state replaced by the identity word of $F(S)$; $k_1^{v2}=0$ for the trivial group); (b) $k_2^{v2,\theta}$ keeps the maximal-normal-chain formula but assigns a prime-dependent description length $\ell(C_p)=\log_2 p$ (bits to name the exponent) to cyclic prime factors and $\ell(Q)=d(Q)$ (minimal generator number) to non-cyclic simple factors. For any finite solvable quotient with normal maximal chain of cyclic prime factors, $\sum_i \ell(C_{p_i})=\log_2|G_n|$, hence $k_2^{v2,\theta}=(1-\theta)\,\Omega(|G_n|)/\log_2|G_n|+\theta\in[0,1]$, which is non-degenerate in $\theta$ on mixed-prime quotients (61 atlas records here) while pure p-groups remain at $k_2=1$. Axis 3 is unchanged: $k_3=0$ by GNS on the 518 finite-state automaton records and $k_3$-level unknown for the 87 presentation-only records. The v2 atlas cloud (514 automaton records, 6-decimal fiber rounding) has 49 distinct profile points and 9 mixed fibers; region boxes still overlap, while the leave-one-out weighted residual maximum drops from 2.0 to 0.0178 (median 0, p95 0, p99 0.0114). Extrapolation pilots (39 newly generated finite-state trivial-section automata, all with $k_3=0$ and none in the atlas seed set) populate the previously empty simple stratum ($A_n$: $k_1^{v2}=2$, $k_2^{v2,1/2}=1.5/\log_2(n!/2)\in[0.014,0.254]$), low-$k_2$ finite-other ($A_n\times C_2^k$, $k_1^{v2}=k\in\{3,4\}$), and $k_1^{v2}=1$ solvable (cyclic $C_p$) points; a pilot realization operator $R(p,d)$ over these data reaches 15/23 target grid points within 0.01 in $k_2$ (median absolute residual 0.0041) and 23/23 outputs lie outside the seed set. The branch subgroup $K$ remains absent from the atlas schema: FR exposes a branching subgroup only for GS3 (index 9) and the global standard GrigorchukGroup (index 16), not for the generalized Grigorchuk/Basilica/Hanoi/FG constructors, so branch_depth and extension_index remain null and no branching depth is guessed. The effective moduli space M remains the stratified cloud/effective geometry, not a manifold or algebraic moduli space; realization/fiber enumeration is never unique recovery; only the generative seed table and pilot operator are produced, not a full extrapolation operator.

---

## Seed-ingestion / cross-study framework summary text (also written to `framework_notes` and `meta`)

**Seed ingestion and cross-study cloud (v2.1; effective complexity-profile space).** A seed-ingestion layer ingests explicit new finite-state automaton data (Mealy tables or finite permutation groups as trivial-section automata), computes the v2 profile (minimal reduced state count k1_v2; k2_v2^theta with factor cost l(C_p)=log2 p for cyclic prime factors and l(Q)=d(Q) for non-cyclic simple factors), structural certificates (finite/simple/solvable/metabelian from GAP level data), the prior-atlas growth-prefilter metrics (class_rate, alpha, alpha_g, alpha_trend, orbit_ratio, excluded_reason, may_be_subexponential, class_regime), and optional ball-census metrics (beta, gamma_max, margin, h_type) for candidate screening. GAP levels above the chain order bound are recorded ORDER_BOUND/TIMEOUT; prime-power levels use the exact p-group theorem; no row is silently dropped. The unified seed cloud combines the original 514 atlas cloud rows, 39 pilots, 2 direction groups, and ingested seeds; it writes additions-only tables seed_registry, seed_cloud, cross_study_profiles, class_regime_profile_stats, prior_candidates_profiles, candidate_aim_ranking, and candidate_direction_proposal. Cross-study join of profiles with prior atlas growth and sweep_fiber studies (112 automata with ball metrics) shows that profile coordinates alone correlate only weakly with type-poorness/margin and class_rate (|Spearman| <= 0.42 except k1_v2 vs alpha_trend/correlated order effects), while prior class-poor towers (tw_3_2 etc.) are presentation-only and have no v2 profile; there are 0 may_be_subexponential atlas automata, 36 type-poor (h_type<=0.35) automata and 2 combined candidate alerts (a3_af24d37a59, a2t_ef03468c01, the latter previously rejected at stage 4). Candidate-aiming therefore requires evaluating level-class and ball-census metrics explicitly on new explicit automata, not merely extrapolating profile coordinates. Initial ingested seed batch: 8 seeds including 2-state binary lamplighter (k1_v2=2, k2_v2^1/2=1, class-rich, ball h_type=0.243, margin=0.159), 2-state binary adding machine (k1_v2=1, k2=1, linear word growth boundary/class-rich levels), finite S3 trivial-section mealy table, and finite simple/solvable/non-solvable seeds A5, A6, A7, A5xC2^3, C7. The effective complexity-profile space remains a stratified cloud/effective geometry, not a manifold; realization/fiber enumeration, not unique recovery.

---

## Adaptation to this atlas (documented, not silent)

- **Atlas chosen**: `results/atlas/atlas.sqlite` (605 presentation rows).
  All 605 rows are represented in `complexity_profiles`; 518 have a
  finite-state automaton-group datum reconstructed from the atlas's
  `family`/`params` plus its stored JSON representatives and FR
  constructors, and 87 are presentation-only tower records flagged in
  `output/non_automaton_records.csv` and excluded from the 2-axis cloud.
- **Datum encoding**: the atlas stores recipes rather than an explicit
  `(S, Phi)` column.  Extraction details are in
  `docs/atlas_notes_summary.md` and `docs/schema_mapping.md`.  The
  generalized Grigorchuk and named FR groups use the FR generator/state
  recursion; sweep automata use the explicit `trans`/`outs` JSON; champions
  use their full 8/16-state transducer JSON.  The raw FR MixerMachine
  auxiliary state count is recorded but not used as k1.  No finite
  presentability is claimed from state complexity.
- **Branch subgroup K**: not supplied by the atlas database.  Consequently
  `branch_depth` and `extension_index` are `null` for every record and the
  branch booleans are filled only where atlas notes explicitly state them
  (named groups); no values are guessed.  The wreath-recursion layer remains
  separate from the axes.
- **Structural labels under evidence-only policy**: `finite-other`
  (`growth.finite=1`), documented named groups (`structural_ledger`/notes,
  propagated only over explicit `symmetry` classes), `solvable`
  (`growth.metabelian=1` level-wise flag plus meta lamplighter/metabelian
  identifications), and `other` for unlabelled infinite automaton groups.
  `simple` has zero atlas cloud records; this is reported, not filled.
- **Axis 2 audit**: numeric k2 uses normal maximal subgroup chains because
  an arbitrary maximal subgroup need not be normal and then
  `M_i/M_{i+1}` is not a group.  All automaton level quotients in this
  atlas are finite solvable (degree-2 binary tree 2-groups; degree-3 tree
  {2,3}-groups), so normal maximal chains have cyclic prime factors and
  `k1(Q_i) = min generator number = 1` (per user decision), making
  `k2^theta = Omega(|G_n|)/log2|G_n|` independent of theta on this atlas.
  This degeneracy is reported explicitly as an atlas/definition finding,
  not hidden; GAP `MaximalSubgroups` verification and alternative
  non-normal chains are recorded in `data/gap_maximal_chains.json`.
- **Axis 3**: 518 finite-state automaton records have `l=0`, `k3=0` by GNS;
  87 flagged presentation-only records have `k3_level=unknown` and are
  excluded from the collapse claim (no atlas metadata gives a Turing level).
- **Non-claims**: the geometry is effective geometry only; no manifold,
  Riemannian, symplectic, algebraic moduli space, deformation functor,
  canonical metric or immersion is claimed.  Realization/fiber enumeration,
  never unique recovery.  Only the generative-parameter seed table is
  produced; the operator R(p,d) is left for a later task.
