# G2f fork report: q=9 binary structural bound, q=9 full P9 sections, q=11 extended extra-root scan, q=5 edge boundary

Date: 2026-12-17. Continuation of G2 after G2e. No shared docs were
modified. Files added:
- `scripts/g2f_q9_binary_structure.py`, `output/g2f_q9_binary_structure.json`
- `scripts/g2f_q9_full_sections.py`, `output/g2f_q9_full_sections.json`
- `scripts/g2f_q11_long_relators.py`, `output/g2f_q11_long_relators.json`
- `scripts/g2f_q5_edge_boundary.py`, `output/g2f_q5_edge_boundary.json`
- this report.

Labels used: `PROVED`, `PROVED BY EXHAUSTIVE FINITE COMPUTATION`,
`PROVED BY EXACT FINITE COMPUTATION` (exact certificate for a specific
finite object/listed family), `COMPUTATIONAL`, `GOAL`.

## 0. Summary

1. **q=9 binary H-section structural bound (goal 1)**:
   - `PROVED BY EXHAUSTIVE FINITE COMPUTATION`: all 117 root relators
     of length <=8 in `P_9` have zero linear functional on the binary
     H-section variables `e_H` (with `e_M=0`). Because all sections in
     that family lie in `<r>~=C_9`, `kappa` is injective on `J_2`;
     hence **every length-<=8 root relator is trivial in `G_2` for all
     `2^18` binary masks**.
   - **Lemma G2f-1 (`PROVED`)**: in the affine model
     `G_2 <= C_9^A semidirect P_9`, for each unit `d in {1,2,4,5,7,8}`
     the elements `H^d` and `H^{d-9}` lie in `B_8`, have the same
     `P_9`-root `r^d`, and are `G_2`-conjugate iff
     `c=kappa(H^9) in (1-r^d)J_2`. If `k` unit values satisfy
     `c notin (1-r^d)J_2`, then `E_cl(B_8) >= 13+k`; in particular
     `k>=4` forces `E_cl(B_8)>=17`.
   - Exact affine-module certificates on 14 sample masks (including the
     G2c and G2d near-tight masks, boundary masks, and 4 deterministic
     random masks): most have `k=6` (cleared by Lemma G2f-1 with
     `E_cl>=19`); the G2c mask `S={0,1,2,4,6,8,10,12,14}` has
     `cycle_type_LB=28`; the G2d near-tight mask
     `S={1,3,5,6,8,9,10,11,13}` has `LB=16` and an **explicit certified
     non-conjugate pair** in a 44-element root/cycle-type fiber
     (`d=2`, cycle type `(27,6)`), giving `E_cl>=17` (known exact 24).
     No candidate with `E_cl<=16` was found. The full universal proof
     for all `2^18` masks remains `GOAL`.
2. **q=9 full P9-valued section constraints (goal 4)**:
   - `PROVED BY EXHAUSTIVE FINITE COMPUTATION`: over all 117
     length-<=8 root relators (2106 section rows; 161 unique rotation
     rows), the H-rotation variables `e_H in (Z/9)^18` are completely
     unconstrained, while `e_M` satisfies a rank-16 primitive Z/9
     system (`M^2` alone already has rank 16); its kernel is the rank-2
     free Z/9 module `e_M(0)=-e_M(1)`, `e_M(6)=-e_M(7)`.
   - `COMPUTATIONAL` (10 exact F2 ranks): for all sampled rotation
     solutions (zero, binary g2c, and 8 random with nonzero kernel
     `e_M`), the V-part equation system on `2*18*6=216` F2 variables has
     exact rank **36** (kernel dimension 180). Thus full P9-valued
     sections are abundant and do not add rotation constraints beyond
     `M^2`; the remaining restrictions are discrete state-alphabet and
     class-budget conditions (`GOAL` for a complete classification).
3. **q=11 386 extra-root candidates (goal 2)**:
   - `PROVED BY EXHAUSTIVE FINITE COMPUTATION` over the 72
     `kappa(H^11)=0` roots: **every** tested long relator (H^11,
     comm1..comm10, modprod, S^11, offset_sq, min_word_rel) has
     identically zero restricted row on the short solution space `E`.
     Under the standard `P_11` presentation on the triple `{H,M,S}`
     (single extra state), this forces `kappa(J_2)=0` for any
     realization with rotation sections in `E`; hence `J_2` is an
     elementary abelian **2-group** (`ker kappa`). The q-primary kernel
     is eliminated in the linear relaxation; excluding a nontrivial
     delayed 2-kernel element under `E_cl<=16` remains `GOAL`.
   - `COMPUTATIONAL` over the 38 module-failure roots (two fresh
     deterministic trials): comm1..comm9 vanish identically on `E`;
     comm10 and modprod are nonzero on `E` but lie in the functional
     rowspace of `H^11|_E` for all 38. On the sampled solutions the
     P_11-module span of all standard long relators equals that of
     `H^11` alone (0/38 strictly larger). S-targets (`S^11`,
     `offset_sq`, `min_word_rel`) leave the standard module on 8/38
     roots in these fresh trials (G2e's 38 were selected from an
     earlier 2-trial hit; failures are solution-dependent).
4. **q=5 unsaturated non-finite order-2/10 edge (goal 3)**:
   - `PROVED BY EXACT FINITE COMPUTATION` / `COMPUTATIONAL`: the known
     order-10 finite edge example (`|G_2|=160`, exact `E_cl=16`) is
     excluded by the F8 stage-1 unsaturated non-finite window on three
     independent grounds: `B_8=G_2=160` (saturation 1 >= 1/2),
     `B_8/B_7=160/158=1.0127 < 1.5`, and `G_3=G_2` (levels stabilize,
     finite). The even-letter variant passes ratio/saturation but has
     `cycle_type_LB=17` and exact `E_cl=18>16`. An 8-mask small batch
     of three-state H->M section patterns found no unsaturated
     order-10 mask with `E_cl<=16`; the one unsaturated low-LB mask
     (`two_alt`, LB14) has H image order 5, not the edge. Existence of
     a non-finite unsaturated order-2/10 realization with `E_cl<=16`
     remains `GOAL`.

## 1. Goal (1): q=9 binary H-section structural lower bound

Files: `scripts/g2f_q9_binary_structure.py`,
`output/g2f_q9_binary_structure.json`.

### 1.1 All short root relators are automatically trivial

Using the standard q=9 mask pair `{0,3}`, enumerate all 161 reduced
words of length <=4 in `H,h,M,m`; grouping by root in `P_9` gives 44
root classes and 117 root relators (pair differences, covering all
length-<=8 root relators). They produce 2106 section rows and 161
unique rows.

Exact result (`PROVED BY EXHAUSTIVE FINITE COMPUTATION`):
- Every unique row has **zero H-columns**; on the M-columns the
  Smith normal form has rank 16 over Z/9 (diagonal factors all units
  mod 9).
- In the binary H-section family `e_M=0`, so every root relator has
  `kappa=0`. All sections lie in `<r>~=C_9`, so `kappa` is injective
  on `J_2`; therefore every length-<=8 root relator evaluates to 1 in
  `G_2` for every one of the `2^18` binary masks.

This means the tight-budget short-relator condition of Lemma G2d-2
gives **no** mask restriction in this family; the lower bound must use
class splitting/cycle types, as done below.

### 1.2 Lemma G2f-1 (H-power pair splitting) — PROVED

Setup: `P_9 = V_9 semidirect C_9`, standard mask `{0,3}`; for a binary
mask `S, chi=1_S`, `H=(r,chi)`, `M=(m,0)` in the affine model
`G_2 <= C_9^A semidirect P_9` with elements `(p,f)`, multiplication
`(p,f)(q,g)=(p q, f o q + g)`. Let `c=kappa(H^9)`, constant on the two
parity classes with values `|S cap even| mod 9` and
`|S cap odd| mod 9`, and let `J=J_2` be the P_9-submodule generated by
the relator rotations (`H^9`, `[M,M^{H^k}]`, module products).

Proof of Lemma:
1. For `d in {1,2,4,5,7,8}` (units mod 9), `r^d` has centralizer
   `<r>` in `P_9`: `V_9^{r}=0`, so any `q` centralizing `r^d` has
   trivial V-component; hence only `q=r^s` (9 choices).
2. Every lift of `r^s` in `G_2` has the form `(r^s,f_s+j)` with
   `j in J`, where `H^s=(r^s,f_s)`. Since `r^9=1`,
   `H^d` and `H^{d-9}=H^d c^{-1}` have the same root `r^d`; both are
   words of length `d` and `9-d <= 8`, hence both lie in `B_8`.
3. Conjugating `(r^d,f_d)` by `(r^s,f_s+j)` and setting the result to
   `(r^d,f_d-c)` gives, using `c` invariant under `r` and
   `f_d o r^s - f_d = f_s o r^d - f_s` (both equal the telescoping
   sum `(r^s-1)(r^d-1)/(r-1) chi`), the equation
   `j o r^d - j = -c`.
4. Therefore `H^d` and `H^{d-9}` are `G_2`-conjugate iff
   `c in (1-r^d) J`.
5. `B_8(P_9)` meets 13 `P_9`-classes (G2d-2), and these lift to at
   least 13 `G_2`-classes in `B_8`. The rotation root class of `r^d`
   is distinct for each `d` and is met by `B_8`. Each `d` with
   `c notin (1-r^d)J` splits its root class into at least two
   `G_2`-classes, adding one class. Hence
   `E_cl^{G_2}(B_8) >= 13 + k`, where
   `k = #{d in {1,2,4,5,7,8} : c notin (1-r^d)J}`. In particular
   `k>=4` proves `E_cl>=17`. QED.

**Audit.** (i) The centralizer computation uses only `V_9^r=0` for the
standard mask `{0,3}`; for masks with `V` having fixed vectors (none for
this mask because orbit vectors `e_i+e_{i+3}` have even parity in each
mod-3 class, so the constant vector is not in V), this is fine.
(ii) The identity `f_d o r^s - f_d = f_s o r^d - f_s` is checked in the
derivation; signs are irrelevant for membership in the image of
`1-r^d`. (iii) The lemma clears masks only when `k>=4`; masks with
`k=0` (both G2c and near-tight) need cycle-type LB or other pairs.

### 1.3 Exact sample certificates

For 14 masks (g2c, near_g2d, S33, S11, size1, full/empty, even5,
odd5, pairs_random, 4 deterministic random masks), the script computes
the exact Z/9 module `J` (Smith normal form of the HNF lattice basis),
the unit membership table, and the affine `B_8` root/cycle-type
counts.

| mask | H^9 | log_3 |J| | k split | LB | clearance |
|---|---:|---:|---:|---:|---|
| g2c | yes | 18.0 | 0 | 28 | cycle LB |
| near_g2d | yes | 9.0 | 0 | 16 | extra nonconj pair -> >=17 |
| S33 (0..5) | yes | 1.0 | 6 | 13 | Lemma G2f-1 (`>=19`, exact 21) |
| S11 | yes | 2.0 | 6 | 13 | Lemma G2f-1 |
| size1 | yes | 20.0 | 6 | 20 | Lemma G2f-1 |
| even5/odd5 | yes | 20.0 | 6 | 34 | Lemma G2f-1 |
| pairs_random | yes | 19.0 | 6 | 26 | Lemma G2f-1 |
| rand0 | yes | 11.0 | 6 | 13 | Lemma G2f-1 |
| rand1/2/3 | yes | 19/20/20 | 6 | 26/23/34 | Lemma G2f-1 |
| empty/full | no | - | - | - | out of sector (`H^9=1`) |

All entries except near_g2d with `H^9!=1` are cleared by either
Lemma G2f-1 or cycle-type LB>=17. For near_g2d, the exact affine
conjugacy test checks all `q in P_9` mapping root `p` to `p'` and
solves `j o p - j = rhs` in `J` by exact SNF lattice order comparison;
it finds a non-conjugate pair in the root class `d=2` and cycle-type
fiber `((27,6))` of size 44 (all 9 conjugator roots fail). Thus
`E_cl(B_8) >= LB+1 = 17` for that mask, consistent with the exact GAP
value 24 reported in G2d.

**Audit of sample scope.** These are 14 masks out of `2^18`; the script
does not exhaust the family. The random masks happened to all have
`k=6`; a universal proof that every derived-invisible mask either has
`k>=4`, cycle LB>=17, or an extra non-conjugate pair is still `GOAL`
(the near-tight mask shows the third mechanism is needed).
Adversarial note: the lemma does not require knowing whether `H^9` is
derived-visible, so it applies uniformly when `c!=0` and `k>=4`.

## 2. Goal (4): q=9 full P9-valued section-level constraints

Files: `scripts/g2f_q9_full_sections.py`,
`output/g2f_q9_full_sections.json`.

Model: two states `H,M` with root outputs `r,m` generating `P_9`
(standard mask `{0,3}`), arbitrary sections
`sigma_H(a), sigma_M(a) in P_9` (a in A=18). For all 117 root
relators of length <=8, impose that section products at every letter
equal 1 in `P_9` (2106 section equations).

### 2.1 Rotation layer — PROVED BY EXHAUSTIVE FINITE COMPUTATION
- All 161 unique rotation rows have **zero H-columns**: `e_H` in
  `(Z/9)^18` is completely free.
- The M-column matrix has rank **16** over Z/9 (all SNF factors are
  units mod 9); its kernel is the rank-2 free Z/9 module
  `e_M(0)=-e_M(1)`, `e_M(6)=-e_M(7)`, all other entries zero.
  (M^2 alone already has rank 16 and the same kernel; the other short
  root relators add no further rotation constraints.) The kernel basis
  was verified on four parameter pairs.

### 2.2 V-component equations — COMPUTATIONAL (exact F2 ranks)
Fix a rotation solution e; each section's V-component lies in the
6-dimensional V subspace of F2^9, giving `2*18*6=216` F2 variables.
Each relator-letter equation is F2-linear in these variables. For 10
rotation solutions (zero, binary g2c mask, and 8 deterministic random
`e_H in (Z/9)^18` with nonzero kernel `e_M`), the raw F2 system
(18954 rows) has **exact rank 36 and kernel dimension 180 in every
case**. Pure-rotation solutions (`V=0`) always exist; the large kernel
shows the P9-valued section relaxation is far from rigid and adds no
rotation restrictions beyond `M^2`.

**Audit / limitation.** Allowing arbitrary P9-valued sections is a
relaxation of an actual Mealy automaton, where each section must be the
root of one of the finitely many states (an alphabet/discreteness
condition ignored here); it also checks only relators of length <=8,
not longer presentation relators. The rank-36 constancy is observed on
10 sampled rotations, not proved symbolically for all
`(e_H,e_M)`. Complete classification of full P9-valued sections with
state-name constraints remains `GOAL`.

## 3. Goal (2): q=11 extra-root scan extension to all long relators

Files: `scripts/g2f_q11_long_relators.py`,
`output/g2f_q11_long_relators.json`.

Recompute the exact short-relator solution space `E` (all length-<=8
root relators on three roots `{H,M,S}`, i.e. all reduced words length
<=4 paired by equal root, on 66 rotation variables) for exactly the
72 roots with `kappa(H^11)=0` on `E` and the 38 roots with a G2e
module failure (110 roots total, 26.9 s single-threaded). For each,
test the four G2e S/H relators plus the previously missing standard
long `P_11` relators `[M,M^{H^k}]` (k=1..10) and the module product
`prod_i H^i M H^{-i}`.

### 3.1 The 72 vanishing roots — PROVED BY EXHAUSTIVE FINITE COMPUTATION
For every one of the 72 roots:
- all 15 tested relator functionals (`H11`, `comm1..comm10`,
  `modprod`, `S11`, `offset_sq`, `min_word_rel`) have identically zero
  restriction to `E` (checked on full 22x dimE matrices, not just
  random points);
- hence, for any actual realization whose rotation sections lie in
  `E` (necessary by tightness), `kappa` vanishes on every
  normally-generating relator of the triple `{H,M,S}`. Since `P_11`
  is generated by `H,M` with the standard presentation and
  `S w^{-1}` is a defining relation for the extra root, the rotation
  part of `J_2` is zero: `J_2 <= ker(kappa)` is an **elementary
  abelian 2-group** (G2b-3(c)).
- The 72 roots are precisely those with rotation `d in {2,3,4,7,8,9}`
  (three ± pairs; no `d=0,1,5,6,10`; all nonzero rotation, minlen 8..12).

**Audit.** This is a reduction, not a contradiction: a nontrivial
element of `ker(kappa) <= V_11^A` is a 2-element; under tightness
`E_cl=16` it cannot lie in `B_8`, so it would have to be a delayed
2-kernel element. Whether such a 2-kernel element is compatible with
the class budget is `GOAL`. Scope is the single-extra-state triple
`{H,M,S}`; if more extra states are present, relators involving them
are not covered by this three-state linear system.

### 3.2 The 38 module-failure roots — COMPUTATIONAL (2 deterministic trials)
- For all 38: `comm1..comm9` vanish identically on `E`; `H11`,
  `comm10`, and `modprod` are nonzero on `E` (and `H11|_E` has rank 2);
  every standard long relator functional lies in the functional
  rowspace of `H11|_E` (0 roots failing rowspace inclusion).
- For each root, on two fresh deterministic random solutions in `E`,
  the P_11-module span of all standard long relators has the same
  dimension as the span of `H11` alone (0/38 strictly larger). Thus
  the missing commutator/module-product relators do not supply new
  module directions beyond `H^11` on these samples.
- S-targets (`S^11`, `offset_sq`, `min_word_rel`) fail containment in
  the standard module on 8/38 roots in the fresh trials (g2e's set of
  38 was selected by an earlier pair of trials; failure is
  solution-dependent and probabilistic, so the count 8 vs 38 reflects
  selection bias rather than a contradiction).

**Audit.** Module containment is linear-relaxation sampling only; it
does not construct a section assignment or rule out a full
realization. The difference between g2e's 38/38 failure selection and
our 8/38 fresh-trial count is expected from selection on the same
binary event; a symbolic all-solution module proof remains `GOAL`.

## 4. Goal (3): q=5 small-order edge vs the F8 window

Files: `scripts/g2f_q5_edge_boundary.py`,
`output/g2f_q5_edge_boundary.json`.

Recall F8's stage-1 unsaturated non-finite window requires
`beta>0.6`, `|B_8|/|B_7|>1.5`, saturation `|B_8|/|G|<1/2`, and
non-finite level growth. From G2e-6 and exact GAP checks:

| example | `|G_2|` | `B_8` | `B_8/B_7` | sat. | `E_cl` | F8 window |
|---|---:|---:|---:|---:|---:|---|
| H-sections=M all, order10 | 160 | 160 | 1.013 | 1.0 | 16 | excluded (ratio, sat, finite G3=G2) |
| even-letter variant | 2560 | 440 | 1.679 | 0.172 | 18 | budget fails (LB=17) |
| root-identity extra state | 160 | 160 | - | 1.0 | 16 | excluded (saturated finite) |

An additional 8-mask small batch (`S` in {all, even, odd, first2pairs,
pair0, singleton0, two_alt, all_but0}) for three-state H->M section
patterns (`PROVED BY EXACT FINITE COMPUTATION` for the listed 8, no
exhaustive sweep):
- `all`, `pair0`: `|G_2|=B_8=160`, `Ab=[2,5]`, `ord_H=10` (order-10
  edge), `LB=16`, saturation 1 -- excluded by saturation/ratio;
- `even`, `odd`, `singleton0`, `all_but0`: `|G_2|=2560`, `Ab=[2,5]`,
  `ord_H=10`, `LB=17>=17` -- unsaturated/ratio pass but cycle LB
  clears 17 (and exact even is 18);
- `first2pairs`: `Ab=[5]`, not a small-order edge;
- `two_alt`: `|G_2|=160`, `B_8=146` unsaturated, `LB=14`, but
  `ord chi(H)=5` (`H` image order 5), so it is not the order-2/10 edge
  for the rotation generator `H`.

**Verdict.** The known finite saturated q=5 order-10 edge examples are
not F8 counterexamples: saturation, ratio, and finiteness each exclude
them independently. No unsaturated non-finite order-2/10 presentation
with `E_cl(B_8)<=16` was constructed or proved impossible in general;
closing that residual is `GOAL`. (The general class-budget argument
for q=5 has slack `16-E_P=8` and does not force tightness, so a
universal structural obstruction is not yet available.)

## 5. Adversarial audit and open goals

- **q=9 binary family (goal 1).** The universal statement over all
  `2^18` masks is not proved. The short-relator vanishment is complete
  (all 117 relators), and Lemma G2f-1 is a general algebraic criterion,
  but the module memberships `c in (1-r^d)J` were evaluated only on 14
  sample masks. Masks with `k<4` (e.g. both g2c-type and near-tight
  masks) require additional splitting or cycle-type arguments; the
  near-tight mask has an explicit certificate, but a uniform
  classification of all `k<4` masks remains `GOAL`.
- **q=9 full sections (goal 4).** Rotation constraints are exact for
  all length-<=8 root relators, but V-rank 36 is sampled (10 cases,
  not a symbolic rank proof over all `e`), and arbitrary P9-valued
  sections are a strict relaxation of finite-state Mealy sections.
  Longer relators and discrete state-name constraints are not
  included.
- **q=11 (goal 2).** Linear rotation constraints only; no V-part or
  full-permutation test. The 72-root reduction assumes the standard
  `P_11` presentation and a single extra state triple; multiple extra
  states can introduce additional kernel relators. The 38-root module
  tests use 2 deterministic random solutions per root, so counts are
  statistical probes; `kappa(H^11)` constant-vector solutions show the
  failure is solution-dependent.
- **q=5 edge (goal 3).** Known examples are finite/saturated; the
  non-finite unsaturated residual is open. The 8-mask batch is not
  exhaustive over all 1024 subsets or over extra states.
- No claim in this report upgrades a `COMPUTATIONAL` statement to a
  proof over an infinite family.

## 6. Reproducibility

```
python3 scripts/g2f_q9_binary_structure.py     # ~0.9 s
python3 scripts/g2f_q9_full_sections.py        # ~0.8 s
python3 scripts/g2f_q11_long_relators.py       # ~27 s, single-threaded
python3 scripts/g2f_q5_edge_boundary.py        # ~7.4 s, tiny GAP calls
```
All scripts deterministic, single-threaded, small finite computations.
Shared docs untouched by this fork.
