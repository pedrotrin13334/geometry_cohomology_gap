# Route C19 report: centralizer-of-subgroup inner-class bound, and status of quotient separation, `o_{Q'}=4`, H2 and deep strata

Date: 2026-12-17. Scope: Route C19 follow-up to C18. Light
single-threaded computations only; no shared docs edited.

Status labels: **PROVED** / **CONDITIONAL** / **COMPUTATIONAL** / **GOAL**.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC19_centralizer_cover.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC19_centralizer_cover.json`
- this report.

## 1. A new non-second-derived inner-class bound: centralizers of subgroups

### Proposition C19-1 (centralizer cover / subgroup-index bound) — PROVED
Let `Q` be finite, `N normal in Q`, `L_R=B_R(Q) cap N`. For any subgroup
`A<=N` and any `x in C_N(A)`, one has `A<=C_N(x)`, hence
\[
|x^N|=[N:C_N(x)]\le [N:A].
\tag{1}
\]
Therefore
\[
d_N(L_R)\ \ge\ \frac{|L_R\cap C_N(A)|}{[N:A]},
\tag{2}
\]
and consequently
\[
c_N(L_R)\ \ge\ \frac{d_N(L_R)}{o_N}
\ \ge\ \frac{|L_R\cap C_N(A)|}{[N:A]\,o_N}.
\tag{3}
\]
In particular, if `A` is abelian then `A<=C_N(A)` and (2) also gives
`d_N(L_R)>=|L_R cap A|/[N:A]`.

**Why this is a new route.** Bounds (2)-(3) use neither `|N'|` nor the
lower-central factors: the class-size control comes from a large
centralizer subgroup `C_N(A)`. If a single subgroup `A` has bounded
index `[N:A]` and `|L_R cap C_N(A)|` is exponential in `R`, then `d_N`
(and, at critical depth where `o_N=poly(R)`, `c_N`) is exponential in
`R` without any bound on `G_n''`. This directly bypasses the
second-derived obstruction of C9-3/C12-4 and the lower-central factor
obstruction of C16-2.

**Combining with earlier bounds.** One may take the maximum of (2), the
global `|L|/|N'|`, the C12-1 stratified sum, and the C13 refined
coset bound. No claim of disjointness between subgroups `A` is needed
for a single `A`; summing over several `A` would require controlling
`N`-classes meeting two subgroups.

### Computational check — COMPUTATIONAL
`routeC19_centralizer_cover.py` enumerates all abelian subgroups `A` of
the four small derived layers by bitmask centralizers and evaluates
both `A` and `C_N(A)` at selected radii
(`output/routeC19_centralizer_cover.json`):

| group | `N` | `N'` | `o_N` | max abelian | abelian subgroups | `R` | `|L_R|` | global `|L|/|N'|` | best `A` | best `C_N(A)` | c lower (`C_N(A)`/`o_N`) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| basilica L4 | 256 | 16 | 16 | 64 (idx4) | 3461 | 12 | 209 | 13.06 | 9.75 | 9.75 | 0.61 |
| basilica L4 |  |  |  |  |  | 16 | 256 | 16.00 | 16.00 | 16.00 | 1.00 |
| grig012 L4 | 512 | 32 | 8 | 128 (idx4) | 3444 | 12 | 153 | 4.78 | 8.75 | 8.75 | 1.09 |
| grig012 L4 |  |  |  |  |  | 16 | 382 | 11.94 | 24.75 | 24.75 | 3.09 |
| gs3 L3 | 243 | 3 | 9 | 81 (idx3) | 764 | 10 | 215 | 71.67 | 20.33 | 23.89 | 2.65 |
| gs3 L3 |  |  |  |  |  | 12 | 243 | 81.00 | 27.00 | 27.00 | 3.00 |
| a2t L2 | 81 | 9 | 4 | 27 (idx3) | 46 | 9 | 81 | 9.00 | 9.00 | 9.00 | 2.25 |

Interpretation at critical radii:
- grig012 L4, `R=16`: the abelian subgroup bound `d_N>=24.75` is
  **strictly better than both** the global `|N'|` bound (`11.94`) and
  the C16 lower-central stratified bound (`20.09`); exact `d_N=47`.
  The best subgroup `A` has order `128` (index `4`) and `|L cap A|=99`.
  Its `c_N` lower bound is `3.09` (vs global chief `1.49`, stratified
  `2.51`, exact `17`).
- basilica L4: max abelian order 64 (index 4); at `R=16` the bound
  `16` equals the global `|N'|` bound (exact `d_N=40`, stratified
  `23` best).
- gs3 L3: max abelian order 81 (index 3); using `A` of order 27
  (index 9) with `C_N(A)=N` gives `|L|/9=23.89` at `R=10`, beating the
  abelian-`A` value `20.33`; the global `|N'|` bound `71.67` is much
  stronger here because `|N'|=3` is tiny.
- a2t L2: max abelian index 3 gives `27/3=9`, equal to global `|N'|`
  bound `81/9=9`.

Small-level observations:
- The largest abelian subgroup has bounded index `3-4` in these four
  nonabelian derived layers (`|N|/64=4`, `|N|/128=4`, `|N|/81=3`,
  `|N|/27=3`).
- A single `A` or `C_N(A)` carries a positive fraction of the ball
  layer (e.g. grig012 R16: `99/382=26%` in an index-4 abelian
  subgroup), and the resulting `d_N` lower bound is exponential-order
  data at these tiny levels.
Whether a bounded-index abelian subgroup (or large centralizer) with
exponential ball mass persists all-`n` in branch towers is **GOAL**.
No all-`n` bound on `[N:A]` or on `|L_R cap C_N(A)|` is proved.

## 2. The `p=2` `o_{Q'}=4` residual cocycle: status

No new structural exclusion or 2-group example was found in this pass.
The state is C17-1/C18-1:
- if `o_{Q'}=4`, the module `M=N/(Z(N)Phi(N))` is the unique `dim 2`
  `F_2[V_4]`-module with `u z=v z=w`, `uw=vw=0`, and the square lifts
  `n_1,n_2` lie in `z+Z(N)Phi(N)` or `z+w+Z(N)Phi(N)`;
- no contradiction or construction; the full order-256 scan (C16) found
  no example, and no order `512+` search was attempted. `o_{Q'}=4` and
  `o_{Q'}>=8` both remain **GOAL**.

## 3. H2/H2-o and exact quotient separation: status

No new H2/H2-o proof or non-product obstruction was obtained in this
pass. The quotient-separation caveat of C17/C18 remains:
- Basilica `|B_8(G_M)|` at quotient depths `8,9,10,11` is
  `7543,7544,7545,7545` (C17/C18 data).
- Exact identification of `B_8(G)` requires a depth `M` with shortest
  nonzero word in `St_G(M)` exceeding `2R=16` (C17-2), not merely
  equal sizes at two depths. Under the unproved C5-5 shortest-kernel
  pattern `2^{floor((n-1)/2)}`, depth 11 would have bound `~32>16` and
  would separate, while depths 9-10 (`~16`) would not be certified;
  the pattern itself is open.
- C11-1/C12-2 remain conditional criteria; C13-3 remains quotient data
  (now stable through depth 11 at `7545`), not a certified infinite
  ball computation. No explicit tower is known satisfying C11-1/C12-2.

**H2/H2-o remain GOAL.**

## 4. Deep lower-central strata and C12-3 realization: status

- Lower-central stratification: C16-2 requires some lower-central
  factor of exponential size; C19-1 now offers an alternative route
  that does not use lower-central factors if a bounded-index abelian
  subgroup/centralizer carries exponential ball mass. No all-`n` proof
  of either condition; **GOAL**.
- C12-3 `o_N=2` family: still no finite-state realization; C14-1/C16-1
  p-group exclusions and the C10/C11 all-states-generate/alphabet-dilution
  barriers remain; **GOAL**.
- C-MH coverage unchanged; C-MH1'/C-MH2a/C-MH2b remain open.

## 5. Status summary

- **PROVED:** C19-1 centralizer-of-subgroup bound
  `d_N(L_R)>=|L_R cap C_N(A)|/[N:A]` and
  `c_N(L_R)>=|L_R cap C_N(A)|/([N:A]o_N)` for every subgroup `A<=N`;
  it uses neither `|N'|` nor lower-central factors.
- **CONDITIONAL:** C19-1 yields SD/T at critical depth if for some
  sequence of levels/radii a single subgroup `A` (e.g. a bounded-index
  abelian subgroup) satisfies `|L_R cap C_N(A)|=exp(Omega(R))` with
  `[N:A] o_N` subexponential; neither condition is proved all-`n`.
- **COMPUTATIONAL:** exhaustive abelian-subgroup enumeration and
  centralizer-cover bounds for basilica L4, grig012 L4, gs3 L3, a2t L2;
  best new bound grig012 L4 R16 `d_N>=24.75` (vs 11.94 global, 20.09
  stratified, exact 47).
- **GOAL:** bounded-index abelian subgroup/centralizer exponential ball
  mass all-`n`; H2/H2-o; `o_{Q'}=4` exclusion/construction; deep
  lower-central exponential factor; finite-state realization of C12-3;
  closure of C-MH gates.

## 6. Adversarial audit

1. **C19-1 is a one-subgroup bound; summation is not automatic.** The
   inequality (2) counts classes meeting `L_R cap C_N(A)` and divides
   by the class-size bound `[N:A]`. Summing over several subgroups
   `A_i` can double-count classes that meet more than one `A_i`; no
   cover/partition argument is proved. The small-level bound uses only
   one `A` or one `C_N(A)`.
2. **`[N:A]` is not proved bounded asymptotically.** The observed
   maximal abelian indices `3-4` are at levels `<=4`; no all-`n`
   theorem says the derived layer `N=G_n'` has an abelian subgroup of
   bounded index, and no theorem says its ball intersection is
   exponential. If indices grow exponentially, (3) loses the gain.
3. **Exact class-size bound vs ball intersection.** (1)-(2) use the
   global class size `<=[N:A]` and global index; they do not require
   `A` normal or classes to stay in `A`. This is valid; however the
   denominator is global `[N:A]` even if only a small ball piece meets
   `C_N(A)`, so the bound is weak unless the intersection is large.
4. **gs3/a2t comparisons.** For gs3 the global `|N'|=3` bound beats
   the abelian-subgroup bound; the maximum over mechanisms must be taken.
   For basilica L4 the abelian bound does not improve the global bound
   at R16; improvement is grig-specific at these small levels. No
   uniform claim across families.
5. **No new H2/o4/deep/C12-3 results beyond C19-1.** The quotient
   depth-11 stabilization `7545` is not a certified infinite ball; the
   `>2R=16` kernel condition remains open. No order-512+ search and no
   new cocycle exclusion. All such items remain GOAL.
6. **Small-level computations.** Enumeration of 3461/3444/764/46
   abelian subgroups at orders `256/512/243/81` took ~8.5 s total;
   exact but tiny levels only. No asymptotic conclusion is drawn.
