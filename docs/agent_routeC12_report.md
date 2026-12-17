# Route C12 report: lower-central stratified inner bounds, second-moment H2-o criterion, an `o_N=2` solvable family, and the Basilica weak-branch proof

Date: 2026-12-17. Scope: Route C12 follow-up to C11. Only light
single-threaded computations were used. No shared docs were edited.

Status labels: **PROVED** / **CONDITIONAL** / **COMPUTATIONAL** / **GOAL**.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC12_basilica_wb.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC12_lower_central.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC12_semidirect_o2.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC12_basilica_wb.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC12_lower_central.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC12_semidirect_o2.json`
- this report.

Notation as in C8-C11: `Q=G_n`, `N=G_n'`, `N'=G_n''`, lower central
series `gamma_1(Q)=Q`, `gamma_{i+1}(Q)=[Q,gamma_i(Q)]`; `L_R=B_R(Q) cap N`,
`d_N(L_R)` number of `N`-classes meeting `L_R`, `c_N(L_R)` number of
`Q`-classes, `o_N=[Q:N C_Q(N)]`.

## 1. A non-second-derived mechanism for nonabelian layers

Since C9-3/C11-3 show `|G_n''|` is not subexponential for
Grigorchuk/GS3/Basilica, the chief bound via `|N'|=|G_n''|` cannot close
them. The following stratifies the inner class size by the lower central
series of `Q` instead of the derived subgroup `N'`.

### Proposition C12-1 (lower-central stratified inner-class bound) — PROVED
Let `Q` be finite, `N=gamma_2(Q)=Q'`. For `j>=2` and `x in gamma_j(Q)`,
\[
[x,N]\subseteq[\gamma_j(Q),\gamma_2(Q)]\subseteq\gamma_{j+2}(Q),
\tag{1}
\]
so every `N`-conjugacy class of `x` has size
\[
|x^N|\ \le\ \min\bigl(|N'|,\ |\gamma_{j+2}(Q)|\bigr).
\tag{2}
\]
Moreover the strata `S_j:=gamma_j(Q)\setminus gamma_{j+1}(Q)` (`j>=2`)
are unions of `N`-conjugacy classes: `x^N subset x N'` with
`N'=[gamma_2,gamma_2] subset gamma_4 subset gamma_{j+1}` for all
`j>=2`. Hence, putting
\[
B_j:=\min\bigl(|N'|,\ |\gamma_{j+2}(Q)|\bigr)
\quad(j\ge2),
\tag{3}
\]
and treating a stabilised nontrivial lower-central term separately with
`B=min(|N'|,|gamma_j|)` (finite `Q` can have lower central series
stabilise nontrivially when `Q` is not nilpotent), we have
\[
d_N(L_R)\ \ge\ \sum_{j\ge2}\frac{|L_R\cap S_j|}{B_j},
\qquad
c_N(L_R)\ \ge\ \frac{d_N(L_R)}{o_N}
\ \ge\ \frac{1}{o_N}\sum_{j\ge2}\frac{|L_R\cap S_j|}{B_j}.
\tag{4}
\]
Proof. Equation (1) is the standard commutator weight formula
`[\gamma_a,\gamma_b] subset gamma_{a+b}`. Since `N' subset gamma_4`, an
`N`-conjugate `z of x` satisfies `z x^{-1} in N' subset gamma_{j+1}`, so
if `x in S_j` then `z in x gamma_{j+1} subset gamma_j\setminus gamma_{j+1}`;
classes cannot cross strata. Each class in `S_j` has size `<=B_j`, giving
the first bound in (4). The second is `c_N=d_N/F_N` with `F_N<=o_N`
(C4-1(2)). QED.

**Consequence / mechanism.** At critical depth `a^n<=C R`, C5-1 already
gives `o_N<=L_a^{nr0}=poly(R)`. Thus if the stratified lower-central sum
in (4) is exponential in `R`, SD/T follows **without any bound on
`|G_n''|`**. This is a genuine non-second-derived route: it uses deeper
lower-central terms `gamma_3,gamma_4,...` whose classes are more central.
The price is that one must prove exponential ball mass in the strata
`gamma_j\setminus gamma_{j+1}` and control the `1/o_N` loss.

### Computational check of C12-1 — COMPUTATIONAL
From `output/routeC12_lower_central.json`:

| group | lower central orders `(|gamma_2|,|gamma_3|,...)` | `|N'|` | `o_N` | `R` | `|L_R|` | exact `d_N` | exact `c_N` | strat `d_N` lower | strat `c_N` lower |
|---|---|---|---|---|---|---|---|---|---|
| basilica L4 | `256,64,32,16,8,4,2,1` | 16 | 16 | 8 | 94 | 26 | 9 | 6.63 | 0.41 |
| basilica L4 |  |  |  | 16 | 256 | 40 | 15 | 23.00 | 1.44 |
| grig012 L4 | `512,128,32,16,8,4,2,1` | 32 | 8 | 8 | 36 | 20 | 9 | 1.34 | 0.17 |
| grig012 L4 |  |  |  | 16 | 382 | 47 | 17 | 20.09 | 2.51 |
| gs3 L3 | `243,81,9,3,1` | 3 | 9 | 8 | 91 | 67 | 15 | 30.00 | 3.33 |
| gs3 L3 |  |  |  | 12 | 243 | 99 | 23 | 86.00 | 9.56 |
| a2t L2 | `81,81(stable)` | 9 | 4 | 9 | 81 | 17 | 8 | 9.00 | 2.25 |

All inequalities (4) hold. The stratification improves the inner `d_N`
bound over the global `|L_R|/|N'|` significantly at binary level 4:
grig012 `R=16`: global `382/32=11.94`, stratified `20.09` (vs exact
`47`); basilica `R=16`: global `16`, stratified `23` (vs exact `40`).
After dividing by `o_N` the resulting `c_N` lower bounds (`2.51` and
`1.44`) improve on the global chief bounds (`1.49` and `1.00`) but
remain far below exact `17` and `15`. For a2t L2 the lower central
series stabilises at `N=gamma_2` (`gamma_3=N`), so only the global
`|N'|` bound is available (`9.00`). These are tiny-level checks; whether
the strata carry exponential ball mass at large levels is **GOAL**.

**Other mechanisms.** The non-derived layer option (`N_n` a level
kernel or another non-derived normal subgroup) does not fit C8-3/C8-4
because `Q/N` is then typically nonabelian; the C11-2 solvable
constraint `o_{Q'}>1` also applies only to derived layers. The
supercritical Hsuper branch is unchanged and remains the only other
general alternative to the blocked second-derived route. No new proof
of Hsuper is obtained here.

## 2. H2/H2-o: second-moment criterion and testing status

### Proposition C12-2 (second-moment collision H2-o criterion) — PROVED
Let `beta=lim_R log|B_R(G)|/R>0`, `R=C a^{n_j}` at levels with bounded
gaps, and let `pi_n:B_R(G)->B_R(G_n)` be the level projection. For
`y in B_R(G_n)` put `f_y=|pi_n^{-1}(y) cap B_R(G)|`, and define the
collision count
\[
\mathrm{Col}_n(R):=\sum_y f_y^2
=\#\{(x,x')\in B_R(G)^2:\pi_n(x)=\pi_n(x')\}.
\tag{5}
\]
If
\[
\log\mathrm{Col}_{n_j}(R_j)\le
\log|B_{R_j}(G)|+o(a^{n_j})
\quad\text{and}\quad
\frac{\log|G_{n_j}|}{a^{n_j}}\le \beta C+o(1),
\tag{6}
\]
then
\[
|B_{R_j}(G_{n_j})|\ \ge\
\frac{|B_{R_j}(G)|^2}{\mathrm{Col}_{n_j}(R_j)}
\ \ge\ e^{(\beta C-o(1))a^{n_j}},
\tag{7}
\]
so H2-o and H3 at radius `R_j` hold.

Proof. Cauchy-Schwarz on the fibres gives
`|B_R(G_n)| = #{y:f_y>0} >= (sum f_y)^2/sum f_y^2 =
|B_R(G)|^2/Col`. Use `sum f_y=|B_R(G)|>=e^{(\beta-o(1))R}` and (6).
QED.

This weakens C11-1's uniform fibre bound: C11-1 gives
`Col <= |B_R(G)| * max_y f_y`; C12-2 allows rare large fibres as long as
the second moment is small. It is a genuinely weaker finite-state
condition, but still a conditional sufficient criterion.

**Testing C11-1/C12-2 on explicit towers.** Not done in this pass:
computing `B_{2R}(G) cap St_G(n)` (or the collision count) for the
infinite Basilica/Grigorchuk groups at the critical radius `R=C a^n`
requires infinite-group word balls much larger than the light budget
(the finite level quotients collapse exactly the relevant kernel
information). C11 already showed C10-2 injectivity fails for Basilica;
whether the *number* of short kernel elements (C11-1) or collision
second moment (C12-2) is subexponential remains **GOAL**. No
non-product obstruction to H2 was found; C10-1, C11-2 and the C12
arithmetic remain the only structural barriers.

## 3. Solvable derived-layer family with `o_N=2` and exponential inner defect

### Theorem C12-3 (sharpness of `o_{Q'}>1`) — PROVED; small certificate COMPUTATIONAL
Let `p` be an odd prime, `m=p^e`, and `W=C_p wr C_m=C_p^m rtimes C_m`
with shift `sigma`. Define the involution `alpha` on `W` by
\[
\alpha(v,k)=(-R v,-k),\qquad (Rv)_i=v_{-i}\ \ (i\in\mathbb Z/m),
\tag{8}
\]
where `R sigma R=sigma^{-1}`, `R^2=1`. Then `alpha` is an automorphism
of `W` of order 2. Let `Q=W rtimes_alpha C_2`. Then:
1. `Q` is finite solvable, generated by 3 elements (the two generators
   of `W` plus `t`), of order `2 p^m m`.
2. `Q'=W` is nonabelian.
3. `o_W=[Q:W C_Q(W)]=2`.
4. The maximum inner class size in `W` is `p^{m-1}` (C8-6), so
   \[
   o_W=2\quad\text{but}\quad M_W=p^{m-1}=|W|/p^{e+1},
   \tag{9}
   \]
   exponential in `log_p|W|=m+e` and nearly linear in `W`.

Proof. On `W` coordinates, `alpha((v,k)(w,l))=(-R(v+sigma^k w),-k-l)`
and using `R sigma^k=sigma^{-k}R`, `L=-R` satisfies
`L sigma^k=sigma^{-k}L`; hence `alpha` is a homomorphism; `alpha^2=1`
since `R^2=1` and `(-1)^2=1`. `W/W'~=C_p x C_m` and `W'=B_0` (C8-6).
`alpha` induces `-1` on the `C_p` lamp-sum coordinate (because `-R`
reverses signs and permutes coordinates) and `-1` on the `C_m` shift
coordinate. Hence `alpha-1=-2` is invertible on `W/W'` (p odd, m odd).
Therefore
\[
Q'=W'[W,\alpha]=W
\]
(the commutator formula for a semidirect product by `C_2`).
Since `alpha` acts nontrivially on the abelianization while inner
automorphisms act trivially there, `alpha` is outer; hence
`C_Q(W)=C_W(W)=Z(W)` and `W C_Q(W)=W`, giving
`o_W=[Q:W]=2`. The maximum inner class `p^{m-1}` is the C8-6
calculation: conjugation by the base on `(v,sigma)` sweeps the coset
`v+B_0` of size `p^{m-1}=|W'|`. QED.

**Comparison with C11-2.** C11-2 proved `o_{Q'}>1` for finite solvable
`Q` with nonabelian `Q'`. Theorem C12-3 shows this cannot be improved
to `o_{Q'}>2` even in finite solvable groups, and that a small outer
index `o_N=2` does **not** control the inner defect in a derived layer.
This is a genuine abstract derived-layer analogue of the C8-6 wreath
obstruction. It is still a family of finite solvable groups, not (so
far) level quotients of a fixed finite-state automaton; notice `Q` has
order `2 p^m m` (not a `p`-group), so a possible stronger `p`-group
constraint is not addressed.

### Computational certificate — COMPUTATIONAL
`output/routeC12_semidirect_o2.json`, `p=3,m=3`:
`|Q|=162`, `|W|=81`, `Q'=W` (order 81), `C_Q(W)=Z(W)` of order 3,
`o_W=2` exactly, maximum inner `W`-class `9=3^{3-1}`, maximum
`Q`-class in `W` `18`, `W` has 17 `W`-classes and 10 `Q`-classes
(`F_W=17/10=1.7`), certificate ok (`Q'=W`, `o_W=2`, max class 9).

## 4. Basilica weak-branch inclusion from the Mealy recursion

### Theorem C12-4 (Basilica weak branch over `G'`) — PROVED
With the Basilica recursion `a=(1,b)sigma`, `b=(1,a)` (sections at
inputs `0,1`; root permutation of `a` swaps `0,1`, of `b` is trivial),
one has
\[
\psi(G'\cap St_G(1))\ \supseteq\ G'\times G'.
\tag{10}
\]
Consequently the C11-3 conclusions are unconditional:
\[
|G_n''|\ge |G_{n-1}''|^2\quad(n\ge5),\qquad
\log_2|G_n''|\ge 2^{n-2},\qquad
\frac{\log_2|G_n''|}{2^n}\ge\frac14\quad(n\ge4).
\tag{11}
\]
Proof. Write `c=[a,b]=a b a^{-1} b^{-1}` and `d=[a^2,b]`. Direct
section calculation from the recursion gives
\[
c=(b a b^{-1},\ a^{-1}),\qquad
d=(1,\ c^{-1}),\qquad
a^{-1} d a=(c^{-1},\ 1),
\tag{12}
\]
\[
a^{-1} c a=(a^{-1},\ a),\qquad
a^2=(b,b),\qquad b=(1,a).
\tag{13}
\]
All six identities are exact free-word reductions; they are verified in
`output/routeC12_basilica_wb.json` (`all_ok=true`). In particular
`(c^{-1},1)` and `(1,c^{-1})` lie in `psi(G')`.
Now conjugate these pairs by root-fixing elements of `G`:
- `a^2=(b,b)` conjugates `(h,1)` to `(b h b^{-1},1)` and `(1,h)` to
  `(1,b h b^{-1})`;
- `(a^{-1} c a)^{-1}=(a,a^{-1})` conjugates first coordinates by `a`,
  and `b=(1,a)` conjugates second coordinates by `a`.
Because `G'` is normal in `G`, these conjugates lie in `psi(G')`.
Since `G'` is the normal closure of `c=[a,b]` in the 2-generated group
`G=<a,b>`, it follows that `(g,1)` and `(1,g)` lie in `psi(G')` for
every `g in G'`; multiplying gives `(g_1,g_2) in psi(G')` for all
`g_1,g_2 in G'`, proving (10). Then the branching argument of C11-3
(lifting coordinatewise commutator factors) gives
`psi(G'') contain G'' x G''` and (11). QED.

This removes the C11-3 literature hypothesis for Basilica. Combined
with C9-3 (Grigorchuk/GS3), the second-derived chief route is now
refuted/proved unavailable all-`n` for all three named nonabelian
branch towers.

## 5. C-MH coverage and status summary

- **C-MH2a/b derived second-order route:** unavailable all-`n` for
  Grigorchuk/GS3 (C9-3) and Basilica (C12-4/C11-3). New non-second-
  derived alternative: C12-1 lower-central stratification; computational
  small-level improvements only. Supercritical Hsuper unchanged.
- **H2/H2-o:** C12-2 second-moment collision criterion (weaker than
  C11-1); no explicit tower test due light budget; no non-product
  obstruction; remains GOAL.
- **Outer small vs inner large:** C12-3 gives finite solvable derived
  layer `Q'=W` with `o_N=2` and inner class `p^{m-1}`, sharpening
  C11-2 to optimal constant and showing small outer index cannot
  control inner defect even in derived layers; finite-state realization
  remains GOAL.

Status summary:
- **PROVED:** C12-1 lower-central stratified bound; C12-2 second-moment
  H2-o criterion; C12-3 abstract family `o_{Q'}=2` with exponential
  inner defect; C12-4 Basilica weak-branch inclusion from the Mealy
  recursion and unconditional all-`n` second-derived lower bound.
- **CONDITIONAL:** C12-2 applied to any tower satisfying (6); C12-1
  yielding SD if its stratified sum is exponential at critical depth.
- **COMPUTATIONAL:** exact lower-central strata/class bounds for
  basilica L4, grig012 L4, gs3 L3, a2t L2; exact semidirect certificate
  `p=3,m=3` (`|Q|=162`, `Q'=W`, `o_W=2`, max inner class 9); exact
  free-word section certificate for C12-4.
- **GOAL:** finite-state realization of the `o_N=2` large-inner family
  (or stronger `p`-group constraint); exponential mass in lower-central
  strata for branch towers; H2/H2-o proof/obstruction; closure of
  C-MH1'/C-MH2a/C-MH2b.

## 6. Adversarial audit

1. **C12-1 is a conditional mechanism, not a closure.** The exact
   small-level `d_N` improvements are modest (grig012 R16 `20.1` vs
   exact `47`; after `/o_N=8` gives `c_N>=2.5` vs exact `17`). No
   asymptotic lower bound on ball mass in lower-central strata is
   proved; for non-nilpotent quotients (a2t L2) the lower central series
   stabilises at `N`, so only the global `|N'|` bound remains. The
   `1/o_N` loss is polynomial at critical depth but may still be large.
2. **C12-2 testing gap.** Neither C11-1's kernel-ball bound nor C12-2's
   collision second moment is tested on an explicit infinite tower;
   finite level quotients do not capture `St_G(n) cap B_{2R}(G)`. The
   criterion is weaker than C11-1 but unverified and may fail on
   branch towers with many short kernel elements. No non-product H2
   obstruction is found.
3. **C12-3 family scope.** `Q=W rtimes_alpha C_2` is finite solvable
   but not a `p`-group (order has factor 2) and is not shown to be a
   level quotient of a fixed finite-state automaton. It sharpens the
   solvable constraint `o_{Q'}>1` to the exact constant 2 and shows
   that in derived layers outer index 2 does not control inner size;
   it does not settle whether finite-state towers can realize it, nor
   whether `p`-group quotients admit `o_{Q'}=2` with large inner
   defect. The general max-class formula `p^{m-1}` is proved by the
   C8-6 coset argument; only `p=3,m=3` is verified computationally.
4. **C12-4 conventions.** The section identities (12)-(13) depend on
   the convention `a=(1,b)sigma, b=(1,a)` with sections ordered
   `(input 0, input 1)`. The free-word calculator verified all six
   identities, but group relations are not applied beyond free
   reduction; an identity reducing to empty in the free group is exact
   in `G`. The conjugation argument uses root-fixing conjugators
   `a^2`, `c^{a^{-1}}`, `b`; normality of `G'` supplies the rest. The
   proof shows `G' x G' <= psi(G')`, not that `G'` is finitely
   generated or regular branch (it is only weak branch).
5. **C11-3 upgraded, not new recurrence.** The recurrence
   `|G_n''|>=|G_{n-1}''|^2` and base `|G_4''|=16` are from C11; C12-4
   only removes the weak-branch literature assumption. Level 6 remains
   uncomputed; the lower bound gives `log2|G_6''|>=16`, actual unknown.
6. **Small-level bias.** All exact lower-central, semidirect and section
   certificates are at small orders (`<=4096`, `162`, or symbolic
   words); no asymptotic claim beyond the proved recurrences is made.
7. **No closure.** C-MH1', C-MH2a and C-MH2b remain open. C12 supplies a
   lower-central alternative mechanism with small-level checks, a
   second-moment H2-o criterion, an optimal solvable `o_N=2` inner-defect
   family, and an unconditional all-`n` Basilica weak-branch proof.
