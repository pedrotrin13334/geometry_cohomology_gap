# Route C18 report: residual `o_{Q'}=4` cocycle analysis, depth-11 Basilica ball stability, and status

Date: 2026-12-17. Scope: Route C18 follow-up to C17. Light
single-threaded computations only; no shared docs edited.

Status labels: **PROVED** / **CONDITIONAL** / **COMPUTATIONAL** / **GOAL**.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC18_ball_depth11.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC18_ball_depth11.json`
- this report.

## 1. `p=2`, `o_{Q'}=4`: residual `dim M=2` extension cocycle

### C18-1 (exact square-commutator constraints on the dim-2 module) — PROVED partial reduction
Assume C17-1's unique setting: `Q` finite `2`-group, `N=Q'` nonabelian,
`H=Q/(N C)=V_4` (`C=C_Q(N)`), lifts `t_1,t_2`,
`t_i^2=n_i c_i` (`n_i in N`, `c_i in C`), `z=[t_1,t_2] in N`.
In the unique `dim M=2` module
`M=N/(Z(N)Phi(N))=span{z,w}`, one has
\[
u z=v z=w,\qquad u w=v w=0
\tag{1}
\]
(where `u=alpha_1-1`, `v=alpha_2-1`).

The exact group commutator identities
\[
[t_1^2,t_2]=z^{t_1}z,\qquad [t_1^2,t_2]=[c_1,t_2]^{n_1}[n_1,t_2]
\tag{2}
\]
reduce modulo `W=image Z(N)` to
\[
w=v(\bar n_1),\qquad \text{hence}\quad
\bar n_1\in z+\ker v = z+\mathrm{span}\{w\}
\]
in `M` (using `v(z)=w`, `v(w)=0`). Swapping `1,2` gives
\[
w=u(\bar n_2),\qquad
\bar n_2\in z+\ker u = z+\mathrm{span}\{w\}.
\tag{3}
\]
Thus the square lifts `n_1,n_2` must satisfy
`n_1,n_2 in z + Z(N)Phi(N)` or `z+w+Z(N)Phi(N)` modulo central-
Frattini directions. No contradiction is obtained: both cosets are
nonempty and compatible with `t_i^2 in N C`, and the central terms
`[c_i,t_j] in Z(N)` remain free to absorb the exact commutator values.

**Residual obstruction status.** The `dim M=2` transvection module and
the square constraints (3) do not by themselves exclude an extension of
`V_4` by `N` with `N=Q'`. Trying the full cocycle equations in
`Aut(N)` modulo inner automorphisms (including `[alpha_1,alpha_2]=Inn z`
and `alpha_i^2=Inn n_i`) did not yield a contradiction within the light
budget. No order-512+ search was attempted (and full SmallGroups scans
at order 512 are infeasible: ~1e9 groups). The status remains:
\[
o_{Q'}=4\ \text{not excluded and not constructed};\qquad
o_{Q'}\ge8\ \text{not proved}.
\]
**GOAL.**

## 2. Exact quotient separation for BFS balls; Basilica depth 11

### C18-2 (depth-11 quotient ball check) — COMPUTATIONAL
Extending C17's depth `8,9,10` computation (`7543,7544,7545`) with
2-byte packed permutations (`routeC18_ball_depth11.py`, ~3.5 s) gives
the radius-8 ball in the depth-11 quotient of Basilica:

| depth `M` | `|B_8(G_M)|` | capped |
|---|---|---|---|
| 8 | 7543 | false |
| 9 | 7544 | false |
| 10 | 7545 | false |
| 11 | 7545 | false |

Thus the quotient ball sizes have stopped increasing between depths
10 and 11 at `7545`, unlike depth 8→9→10. However, as established in
C17-2, **injectivity of `B_8(G)` in `G_M` requires**
`St_G(M) cap B_{16}(G)={1}` (shortest nonzero kernel word `>16`), not
merely equality of radius-8 ball sizes at two depths. Equal sizes at
depths 10 and 11 show that no new identification among the *sampled*
radius-8 ball appears when passing from `G_10` to `G_11`, but do not
exclude a kernel word of length `<=16` whose two length-8 factors lie in
the ball (which would require going to a deeper quotient to separate,
or could make the infinite ball strictly larger than 7545).

Consequently the C13-3 depth-10 numbers remain **quotient lower
approximants**; they are now stable through depth 11 (`7545`), which
makes them plausible exact infinite-ball values but still does not
certify exactness. No H2/H2-o conclusion is drawn from this.

### Compactness note (restated)
For each radius `R`, the balls `B_R(G_M)` form a monotone inverse system
eventually stabilizing at a separating depth `M_R` (since
`intersection_M St_G(M)={1}`). The stabilization depth is not bounded
effectively by `R` or by the number of quotient observations; observing
equal sizes at two consecutive depths is not a certificate of
separation. BFS computes each finite-quotient ball exactly (up to caps);
Dijkstra would be the weighted analogue; neither turns quotient lower
approximants into exact infinite-group balls without the `>2R` kernel
condition.

## 3. H2/H2-o, deep lower-central factors, and C12-3 realization

- **H2/H2-o:** no new proof or non-product obstruction. The finite-state
  section-structure attempt in C17 did not produce uniform kernel-ball
  or collision estimates; the depth-11 run reinforces that C13-3 is a
  quotient observation only. C11-1/C12-2 remain reliable conditional
  criteria, and no explicit tower satisfies them. **GOAL.**
- **Deep lower-central strata:** C16-2 still reduces exponential
  stratified `d_N` to exponentially large lower-central factors and
  superlogarithmic depth (`j>=log_{r0}R+omega(1)`). No new factor-size
  bound or example was obtained. **GOAL.**
- **C12-3 realization:** no finite-state realization of the `o_N=2`
  non-`p`-group family was constructed; C14-1/C16-1/C17-1 p-group
  exclusions and the C10/C11 standard automaton barriers remain.
  **GOAL.**
- **C-MH coverage:** unchanged; C-MH1'/C-MH2a/C-MH2b remain open.

## 4. Status summary

- **PROVED:** C18-1 exact square-commutator constraints `n_1,n_2 in
  z+Z(N)Phi(N)` or `z+w+...` for the unique `dim M=2` case (still no
  exclusion of `o_{Q'}=4`); C18-2 clean statement of the quotient
  separation caveat.
- **CONDITIONAL:** residual `dim M=2` cocycle extensions of `V_4` by `N`
  remain possible; all p-group statements remain conditional on the
  hypotheses stated in C14-C17.
- **COMPUTATIONAL:** depth-11 Basilica `B_8` quotient calculation
  `7545` (same as depth 10); full depth 8-11 sequence `7543,7544,7545,
  7545`.
- **GOAL:** exclude or construct `o_{Q'}=4` in a 2-group; H2/H2-o;
  exponential lower-central factor; finite-state realization of C12-3;
  closure of C-MH gates.

## 5. Adversarial audit

1. **C18-1 does not close `o=4`.** The exact identities only constrain
   the residues of `n_1,n_2` mod `Z(N)Phi(N)` to a two-element coset;
   the central terms and extension cocycle remain unconstrained. The
   unique `dim M=2` module is compatible so far. No new search at order
   512+ was made; order-256 scan (C16) was complete but negative.
2. **Depth-11 equality is not separation.** Equal `B_8` sizes at depths
   10 and 11 are compatible with a kernel word of length `<=16`
   identifying two length-8 words; the C17-2 condition requires
   `>16`. Thus C13-3's exact-infinite-ball claim remains unproved, only
   plausible after stabilization at 10-11. No asymptotic or H2 claim is
   based on it.
3. **Compactness is non-effective.** Stabilization at some finite depth
   is guaranteed by faithful action (`intersection St(M)={1}`), but no
   bound `M(R)` is known; finite quotient experiments cannot rule out
   deeper identifications. BFS/Dijkstra caps yield lower bounds only.
4. **No H2/deep/C12-3 progress.** H2/H2-o, exponential lower-central
   factors and finite-state realization of C12-3 remain open; no shared
   docs were edited.
