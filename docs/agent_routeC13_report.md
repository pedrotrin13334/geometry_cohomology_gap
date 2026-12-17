# Route C13 report: lower-central stratum masses at small levels, a Basilica kernel-ball test, and small `p`-group outer-index search

Date: 2026-12-17. Scope: Route C13 follow-up to C12. CPU kept light and
single-threaded; no shared docs were edited.

Status labels: **PROVED** / **CONDITIONAL** / **COMPUTATIONAL** / **GOAL**.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC13_strata_masses.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC13_kernel_test.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC13_pgroup_search.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC13_strata_masses.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC13_kernel_test.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC13_pgroup_search.json`
- this report.

Notation as in C12: `Q=G_n`, `N=G_n'`, lower central series
`gamma_1(Q)=Q`, `gamma_{i+1}=[Q,gamma_i]`; `S_j=gamma_j\setminus
gamma_{j+1}`; `B_j=min(|N'|,|gamma_{j+2}|)`; `L_R=B_R(Q)\cap N`.

## 1. Lower-central strata for branch towers

### C13-1 (fixed-stratum scaling obstruction for just-infinite groups) — PROVED conditional on lower-central terms being nontrivial
Let `G` be finitely generated just infinite and let `G_n` be level
quotients with `pi_n(G)=G_n`. For every `j>=1` with `gamma_j(G) != {1}`,
the normal subgroup `gamma_j(G)` has finite index `C_j=[G:gamma_j(G)]`
in `G`. Since `pi_n(gamma_j(G))=gamma_j(G_n)` (lower central words map
onto lower central words), we have
\[
|\gamma_j(G_n)|\ \ge\ \frac{|G_n|}{C_j}.
\tag{1}
\]
Hence for each fixed `j>=2`,
\[
B_j=\min\bigl(|G_n''|,\ |\gamma_{j+2}(G_n)|\bigr)
\ \ge\ \frac{|G_n|}{\max(C'',C_{j+2})},
\tag{2}
\]
where `C''=[G:G'']<infinity` (C9-3). Therefore a fixed early stratum
`S_j` contributes at most
\[
\frac{|L_R\cap S_j|}{B_j}\ \le\ \max(C'',C_{j+2})
\ \frac{|L_R\cap S_j|}{|G_n|}
\ \le\ \max(C'',C_{j+2}),
\tag{3}
\]
which is **independent of `n`** (or bounded by the constant index, not
exponentially growing in `R`). Since `a^n=Theta(R)` at critical depth,
the contribution of any fixed stratum to the C12-1 stratified sum is at
most a constant in `R`, not exponential. Exponential growth of the
stratified lower bound could only come from summing many deep strata
(or from a non-just-infinite group where lower-central terms have
infinite index; Basilica has abelianization `Z^2`).

Consequence: for Grigorchuk-type and GS3-type just-infinite branch
towers, the C12-1 lower-central mechanism has the same obstruction as
the second-derived route at fixed strata: both stratum mass and class
bound scale like `|G_n|=exp(Theta(R))`, leaving only constant-order
`d_N` contributions. Whether the growing number of deeper strata can
escape to exponential order is open. **CONDITIONAL** on nontrivial
`gamma_j(G)` and the stated finite-index/level-image identities; the
number of strata is not controlled here. **GOAL.**

### C13-2 computational stratum masses and fractions — COMPUTATIONAL
From `output/routeC13_strata_masses.json`, exact small levels
(`S_j = gamma_j\setminus gamma_{j+1}` in `L_R`; `B_j` theoretical class
bound; `maxact` exact max full `N`-class size over stratum elements):

**basilica L4** (`|Q|=4096`, `|N|=256`, `|N'|=16`; lower central orders
`4096,256,64,32,16,8,4,2,1`):

| `R` | `|L|` | `S_2` | `S_3` | `S_4` | `S_5+` | deeper frac `j>=3` | global `|L|/|N'|` | strat lower | ratio |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 209 | 160 (76.6%) | 28 (13.4%) | 12 (5.7%) | 9 (4.3%) | 0.230 | 13.06 | 17.25 | 1.32 |
| 16 | 256 | 192 (75.0%) | 32 (12.5%) | 16 (6.2%) | 16 (6.2%) | 0.246 | 16.00 | 23.00 | 1.44 |

At `R=16`: `S_2` has `B_2=16`, max actual class `16` (tight); `S_3`
mass 32, `B_3=16`, max actual 8; `S_4` mass16, `B_4=8`, max4; `S_5`
mass8, `B_5=4`, max2; `S_6` mass4, `B_6=2`, max2; `S_7` mass2,
`B_7=1`, max1; `S_8` mass1, `B_8=1`, max1.

**grig012 L4** (`|Q|=4096`, `|N|=512`, `|N'|=32`; orders
`4096,512,128,32,16,8,4,2,1`):

| `R` | `|L|` | `S_2` | `S_3` | `S_4` | `S_5+` | deeper frac | global | strat lower | ratio |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 153 | 118 (77.1%) | 24 (15.7%) | 10 (6.5%) | 1 (0.6%) | 0.222 | 4.78 | 6.44 | 1.35 |
| 16 | 382 | 291 (76.2%) | 64 (16.8%) | 16 (4.2%) | 11 (2.8%) | 0.236 | 11.94 | 20.09 | 1.68 |

At `R=16`: `S_2` `B_2=32`, max actual 32 (tight); `S_3` `B_3=16`,
max actual16 (tight); `S_4` `B_4=8`, max4; `S_5` `B_5=4`, max2;
`S_6` `B_6=2`, max2; `S_7` `B_7=1`, max1.

**gs3 L3** (`|Q|=2187`, `|N|=243`, `|N'|=3`; orders
`2187,243,81,9,3,1`): at `R=12` (`|L|=243`), `S_2` 162 (66.7%),
`S_3` 72 (29.6%), `S_4` 6 (2.5%), `S_5` 2 (0.8%); global `81.00`,
strat `86.00`, ratio `1.06`. `B_2=B_3=3` (same as global `|N'|`), so
only the tiny `S_4,S_5` strata improve the bound.

**a2t_e18bc378b8 L2** (`|Q|=324`, `|N|=81`, `|N'|=9`; lower central
`324,81,81` stabilises at `N`): all 81 elements at `R=9` lie in the
stabilised term, giving global and stratified bound `9.00`.

**Findings.** (i) The deeper strata `j>=3` do carry a positive constant
fraction of the ball layer at these small levels (`22-33%`), so they are
not negligible in mass. (ii) However the class bounds `B_j` shrink
roughly in tandem with the stratum masses (mass halves, `B_j` halves),
so the weighted stratified lower bound relative to the global
`|L|/|N'|` is only `1.00-1.68`; no exponential gain is observed.
(iii) This matches the C13-1 scaling obstruction for fixed strata in
just-infinite groups. No proof of exponential stratum mass or
exponential `d_N` lower bound is obtained; **GOAL**.

## 2. H2/H2-o: explicit small-level kernel-ball and collision test

### C13-3 Basilica `n=2` test of C11-1/C12-2 — COMPUTATIONAL
`output/routeC13_kernel_test.json`. Exact BFS in the depth-10 quotient
of Basilica (`a=2`, `r0=2`), which under the C5-5 pattern has shortest
nonzero level-10 kernel word `~16>8`, so it separates `B_8(G)`:

| `R` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| `|B_R|` | 1 | 5 | 17 | 53 | 153 | 421 | 1125 | 2945 | 7545 |

For levels `n=2` (`a^n=4`) and radius `R=4`/`8`:
- all 8 elements of `Q_2=G_2` occur as depth-2 images of `B_8`;
- `|B_8 cap St(2)|=1329` (log `7.19`), compared with `a^2=4`;
- fibres of `pi_2:B_8->G_2` have second moment
  `Col_2(8)=8,469,281`, so `Col/|B_8|=1122.50`, `log(Col/|B_8|)=7.02`,
  and max fibre `1368`.

Thus at this small level the kernel-ball loss and collision second-moment
loss are both of order `log ~7`, larger than `a^2=4`; the C11-1
condition `log|B_{2R} cap St(n)|=o(a^n)` and the C12-2 condition
`log(Col/|B_R|)=o(a^n)` are **not** satisfied in this small window
(they would require a loss much smaller than `a^n=4`). This is only
`n=2`, `R=4`; it is not an asymptotic refutation, and the depth-10
separation uses the C5-5 shortest-kernel pattern (not proved all `n`).
It does show that the kernel-ball loss is non-negligible already at the
first nontrivial critical-radius window, consistent with C11's finding
that C10-2 injectivity fails for Basilica. No non-product obstruction
to H2 is obtained; H2/H2-o remain **GOAL**.

## 3. `p`-group constraint on `o_{Q'}`: small search

### C13-4 Small `p`-group search — COMPUTATIONAL
Using GAP's `SmallGroups` library (`output/routeC13_pgroup_search.json`),
scanning all groups of orders `16,32,64,128` (p=2) and `27,81,243`
(p=3) for `N=Q'` nonabelian:
- no group of order `<=64` (p=2) or `<=243` (p=3) has `Q'` nonabelian
  with `o_N<=4`; in fact no such nonabelian-derived groups were found
  below order 128 at all in the scanned orders;
- at order 128, exactly 14 groups have `Q'` nonabelian (`Q'` order 16),
  and all have `o_N=8` (e.g. ids 134,135,136,137,928,...).

This is consistent with a possible stronger `p`-group lower bound
`o_{Q'}>2` or even `o_{Q'}>=8` for `p=2`, but it is **COMPUTATIONAL**
evidence on small orders only. C12-3's `o_N=2` family has order
`2 p^m m` (even factor 2 and odd `p`), so it is not a counterexample to
a p-group lower bound. No proof of `o_N>=p^3` (or `o_N>2`) for finite
`p`-groups with nonabelian `Q'` is obtained. **GOAL.** The finite-state
realization of C12-3's `o_N=2` family also remains **GOAL**.

## 4. C-MH coverage and status summary

- **C-MH2a/b:** C12-1 lower-central stratification gets positive-fraction
  deeper strata at small levels (`22-33%`), but the weighted bound only
  improves by factor `<=1.68`; C13-1 shows fixed strata in just-infinite
  towers are bounded by constant indices, so exponential `d_N` cannot
  come from finitely many fixed strata. The second-derived route remains
  blocked all-`n` (C9-3/C12-4). No closure.
- **C-MH1' / H2:** C11-1 kernel ball and C12-2 collision loss at
  Basilica `n=2` are order `log ~7 > a^2=4`; conditions unverified and
  small-window adverse. No non-product obstruction; H2/H2-o **GOAL**.
- **Outer/inner mechanism:** C12-3 sharp `o_{Q'}=2` family remains
  solvable non-p-group; small p-group scan finds min `o_N=8` at order
  128; finite-state realization and p-group lower bound **GOAL**.

Status summary:
- **PROVED:** C13-1 fixed-stratum scaling obstruction for just-infinite
  groups (conditional on nontrivial lower-central terms and finite
  indices; class-number control left open).
- **CONDITIONAL:** C13-1 applied to Grigorchuk/GS3; C13-3 depth-10
  separation under C5-5 shortest-kernel pattern.
- **COMPUTATIONAL:** exact lower-central stratum masses/fractions/max
  actual classes for four small groups; exact Basilica `B_8` kernel-ball
  and collision second-moment data; GAP small `p`-group scan.
- **GOAL:** exponential stratum mass / stratified `d_N` for branch
  towers; H2/H2-o proof or non-product obstruction; `p`-group lower
  bound on `o_{Q'}` beyond `>1`; finite-state realization of C12-3;
  closure of C-MH1'/C-MH2a/C-MH2b.

## 5. Adversarial audit

1. **C13-1 scaling obstruction assumes finite-index lower-central
   terms and does not control the number of strata.** For just infinite
   `G`, fixed `gamma_j(G)` have finite index, but the lower-central
   depth of `G_n` can grow with `n`; summing many constant-order strata
   could in principle still grow exponentially. No upper bound on the
   number/indices of strata is proved; Basilica is not just infinite
   (`G/G'=Z^2`). The theorem only rules out exponential gain from any
   finite collection of fixed strata.
2. **Stratum mass data are tiny-level only.** Levels `<=4`; fractions
   `22-33%` for `j>=3` and ratio `1.0-1.68` may change. Exact max
   classes are often strictly below `B_j` (`S_3` basilica max 8 vs
   `B_3=16`), so the theoretical stratified bound is loose; no asymptotic
   identity `M_N=|N'|` is claimed.
3. **C13-3 is one small window with a separation assumption.** The
   depth-10 quotient separation of `B_8` uses the C5-5 shortest-kernel
   pattern (`~16>8`), whose all-`n` proof is open. The tests are at
   `n=2`, `R=4` and `R=8`; `log 1329=7.19` and `log(Col/|B_8|)=7.02`
   exceed `a^2=4`, but one cannot extrapolate to `o(a^n)` or to
   exponential `R`; they only show the loss is not tiny at the first
   critical window. No H2 obstruction or proof is claimed.
4. **p-group search scope.** Only orders `<=128` (p=2) and `<=243`
   (p=3) were scanned. The absence of `o_N=2` examples is not a proof;
   larger p-groups or p=3 order `>=729` may contain smaller indices.
   GAP `SmallGroups` availability is local; the search is reproducible
   but not a mathematical bound.
5. **C12-3 finite-state realization not advanced.** The `o_N=2`
   solvable family is still abstract; the standard all-states-generate
   convention and C10/C11 barriers remain the only constraints. The
   C12-3 family is not a p-group, consistent with the small search but
   not proving a p-group lower bound.
6. **Small-level bias and light budget.** No level 5/6 branch lower
   central or ball data were computed; no heavy infinite-group balls
   beyond `B_8` Basilica were attempted.
7. **No closure.** C-MH1', C-MH2a and C-MH2b remain open.
