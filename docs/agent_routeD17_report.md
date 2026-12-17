# Route D17 report: a2t_a15 exact commutator order 3 and HNN quotient; a3_094aa47880 finite-order rigid elements; D-C gate audit (2026-12-17)

Scope: Route D17 continuing D16. Priorities:
(1) `a2t_a15` classification attack via the exact `z,y` recursion;
(2) `a3_094aa47880` infinite/finite order, solvability, VF, rigid
stabilizers;
(3) D-C after D16-9/D16-10 (GS3/Basilica infinite rigid stabilizers).

Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**COMPUTATIONAL CERTIFICATE**, **GOAL/OPEN**.  Only Route D17 files
were written; no shared doc edited.

New artifacts (only these):
- `scripts/routeD17_a2t.py` -> `output/routeD17_a2t.json`
- `scripts/routeD17_a3.py` -> `output/routeD17_a3.json`
- `scripts/routeD17_dc.py` -> `output/routeD17_dc.json`
- `docs/agent_routeD17_report.md` (this file)

All computations light, single-threaded, `nice`, short timeouts.

---

## 1. `a2t_a15`: exact order-3 commutator and HNN quotient

States: `x,y` as in D16; generators `z=xy^{-1}` and `y` satisfy the
exact recursions
\[
  z=(z,z,z)\tau_z,\quad \tau_z=(0\,2),\qquad
  y=(y,y,zy)\tau_y,\quad \tau_y=(1\,2).
\]

### Claim D17-1 (`[z,y]` has exact order 3 for all levels) — PROVED

Let
\[
  c=[z,y]=z\,y\,z\,y^{-1}.
\]
Formal section computation in the exact product convention gives
\[
  c^3|_0=c^3,\qquad c^3|_1=z\,c^3\,z,\qquad c^3|_2=c^3,
  \qquad \rho(c^3)=\mathrm{id}.
\]
These are literal reduced-word equalities (checked in
`output/routeD17_a2t.json`, booleans all true).

**All-n proof.**  Suppose `c^3` acts nontrivially on some level, and
let `n>=2` be the first such level.  Since `rho(c^3)=id`, its action on
level `n` is determined by its three first-level sections acting on
level `n-1`.  Each section is a conjugate of `c^3` (`c^3`,
`z c^3 z`, `c^3`), and `z` preserves levels; by minimality `c^3` acts
trivially on level `n-1`, hence so do all its conjugates.  Therefore
`c^3` acts trivially on level `n`, a contradiction.  Faithfulness of
the tree action gives `c^3=1` in the infinite group.

The root permutation of `c` is a 3-cycle, so `c!=1`; hence `c` has
exact order 3.  Finite-level checks at levels 3-9 give `ord(c^3)=1`
for all, and `ord(z)=2` (`output/routeD17_a2t.json`).

### Claim D17-2 (`G` is a quotient of an HNN extension of `S3` over `C2`) — PROVED quotient / PROVED UNDER FAITHFULNESS HYPOTHESIS

Let `s=y z y^{-1}`.  Then `s^2=1` (conjugate of `z^2=1`) and
`c=z s`.  Since `z^2=s^2=1` and `(zs)^3=1`, the subgroup `<z,s>` is
`S3` (`z!=s` because `c!=1`).

Consequently `G=<z,y>` is a quotient of the HNN extension
\[
  H=\langle\, S_3,\ y\ \mid\ y\,z\,y^{-1}=s\,\rangle ,
\]
where `<z>` and `<s>` are two distinct order-2 subgroups of `S3`.
An HNN extension of a finite group along a finite subgroup acts on its
Bass-Serre tree with finite vertex/edge stabilizers and finite quotient
graph, hence is virtually free.

**Consequence (PROVED UNDER HYPOTHESIS).**  If the natural map
`H -> G` is injective (i.e. there is no further relation beyond
`z^2=1`, `[z,y]^3=1`), then `a2t_a15` is virtually free and
non-elementary, so it is non-solvable and satisfies D-A'.  In that case
the sharp D16 open test case is resolved positively for D-A'.

**What is not proved (OPEN).**  Injectivity of `H -> G` is not
established.  A quotient of a virtually free group need not be
virtually free (nor solvable).  No all-n proof of non-solvability,
virtual freeness, type-richness, or failure of virtual freeness is
obtained here.  Thus the D16-7/D16-8/D-A' status of `a2t_a15` remains
open, but the exact relation `[z,y]^3=1` is now a proved algebraic
constraint that any classification must incorporate.

---

## 2. `a3_094aa47880`: finite-order rigid elements and the `q_n` family

Generators `A=(C,A), B=(B,A)\sigma, C=(B,A)`; `T=BC^{-1}` is the pure
root swap; `x=AC^{-1}=(T,1)`; `w=(g,1)` with
`g=CBABBC^{-1}B^{-1}A^{-1}B^{-2}` in the exact standard convention.
Let `u=[g,C^3gC^{-3}]`, and `[w,A^3 w A^{-3}]=(u,1)`.

### Lemma D17-3 (finite section truncation criterion) — PROVED general lemma

Let `h` be a word over signed generators of a rooted-tree group acting
on the binary tree.  If every depth-`r` formal section of `h` freely
reduces to the empty word, then `h` acts trivially on every subtree
below every vertex of level `r`.  Hence `h` maps a word `u.v`
(`|u|=r`) to `\pi(u).v`, where `\pi` is the permutation induced by `h`
on level `r`.  Therefore the order of `h` in the infinite tree group
equals the order of `\pi` in the level-`r` quotient.

This is a rigorous finite certificate: checking all `2^r` section
paths (deduplicated in the script) verifies all-n behaviour of the
fixed element.

### Claim D17-4 (`g` has exact order 16 and `u` has exact order 128) — COMPUTATIONAL CERTIFICATE

Exact section truncation (`output/routeD17_a3.json`):

- `g`: section-set sizes by depth are
  `[2,4,7,13,21,13,7,3,1]`; depth 9 has only the empty word.  Direct
  level-9 permutation order is `16`.  Hence **`g^16=1` exactly** in
  `G`, and `g` has exact order 16.
- `u`: section-set sizes by depth are
  `[2,4,8,16,32,64,111,150,152,123,74,27,9,3,1]`; depth 15 has only
  the empty word.  Direct level-15 permutation order is `128`.  Hence
  **`u^128=1` exactly** and `u` has exact order 128.

Thus `w=(g,1)` is an explicit rigid element of finite order 16 in
`rist_G(0)`, and `R=[w,A^3wA^{-3}]=(u,1)` is an explicit rigid element
of finite order 128 in `rist_G(0)`.  This corrects the D16-5
interpretation: the growth of finite-level orders of `u` through level
16 (8,16,32,64,128) was approaching a finite plateau, not proving
infinite order.  The finite-level data of D16 remain valid as finite
quotient data, but infinite order of `g` or `u` is now **refuted**.

### Claim D17-5 (the `q_n` family lifts into `rist(0)`; finite support and finite order for `n<=6`) — PROVED lift / COMPUTATIONAL CERTIFICATE n<=6

For `n>=1` define
\[
  q_n = g\,(C^n g C^{-n}).
\]
Because `w=(g,1)` and `A=(C,A)` with root identity,
`A^n w A^{-n}=(C^n g C^{-n},1)`.  Therefore
\[
  w\,(A^n w A^{-n})=(q_n,1)\in \mathrm{rist}_G(0)
  \qquad\text{for every }n\ge1 .
\]
(The section identity is checked formally for `n=1,2,3` in the JSON.)

Exact section truncation for `n=1,...,6` gives:

| n | exact support depth `2n+9` | deepest root-swap section | exact order `q_n` |
|---|---|---|---|
| 1 | 11 | depth 10, witness `CB^{-1}` | 32 |
| 2 | 13 | depth 12, `CB^{-1}` | 64 |
| 3 | 15 | depth 14, `CB^{-1}` | 128 |
| 4 | 17 | depth 16, `CB^{-1}` | 128 |
| 5 | 19 | depth 18, `CB^{-1}` | 512 |
| 6 | 21 | depth 20, `CB^{-1}` | not computed |

For each row all depth-`(2n+9)` sections are empty, while a
depth-`(2n+8)` section is `C B^{-1}` (a pure root swap, nonidentity).
Hence the exact support depth is `2n+9` (so the `q_n` are pairwise
distinct for `n=1..6`) and the order on level `2n+9` is the exact
infinite-tree order.  In particular `rist_G(0)` contains finite-order
elements of orders `32,64,128,128,512`.

**Open (GOAL).**  It is not proved that the orders of `q_n` are
unbounded for all `n` (nor that there are infinitely many distinct
`q_n`); consequently infinite vs finite `rist_G(0)` remains **OPEN**.
If the support-depth/order pattern persisted with unbounded orders,
then `rist_G(0)` would be infinite and G would fail to be virtually
free (virtually free groups have bounded finite-subgroup order), but
neither conclusion is currently all-n.

**Classification of `a3_094aa47880`.**  All-n pro-2 (D16-1) and exact
`TgT=g^{-1}` remain.  New: exact finite orders of `g` and `u`; explicit
finite torsion in `rist(0)` up to order 512.  Whether `G` is infinite,
solvable vs non-solvable, virtually free, or has infinite rigid
stabilizers remains **OPEN/GOAL**.

---

## 3. D-C after O-decorations: audit of the remaining gate

### Claim D17-6 (C12-4 identities and multiset/localization obstructions) — PROVED formal / GOAL for D-C

`routeD17_dc.py` re-verifies all six exact Basilica formal-section
identities used in C12-4 (`all_ok=true`): `c=(bab^{-1},a^{-1})`,
`d=(1,c^{-1})`, `a^{-1}da=(c^{-1},1)`, `a^{-1}ca=(a^{-1},a)`,
`a^2=(b,b)`, `b=(1,a)`.  Together with D16-10 this confirms the
explicit weak-branch source of infinite rigid stabilizers in Basilica.

Two rigorous obstructions remain relevant:

1. **Multiset wall.**  For independent rigid decorations on disjoint
   branches, the cycle type of the product is the disjoint union
   (multiset) of the local cycle types (supports are disjoint and
   commute).  Under type-poorness the number of such multisets with
   total cost `<=R` is `exp(o(R))`; free ordered assignments are not
   realizable.  Thus the D3-6 obstruction still blocks the naive
   independent-decoration route for GS3/Basilica.
2. **Basilica `B'` localization.**  `B/B'` is infinite (`~=Z^2`),
   while every level stabilizer has finite index; hence no level
   stabilizer lies in `B'` (or any subgroup of `B'`).  The D3-5
   finite-index depth-1 localization hypothesis for `K=B'` therefore
   fails.  C12-4 gives infinite rigid stabilizers but not finite-index
   localization.

No realizable exponential sphere-type family and no general
type-poorness obstruction beyond the multiset wall is proved here.
**D-C remains GOAL/OPEN.**

---

## 4. Adversarial audit

1. **a2t `[z,y]^3=1`.**  The formal sections of `c^3` were computed
   in the exact recursion; the minimal-level argument uses only root
   triviality, conjugacy of sections, and faithfulness.  It does not
   assume a finite-level stabilization.  Finite checks through level 9
   corroborate but are not used in the proof.  `[z,y]` has root
   3-cycle, so order is exactly 3, not a collapse to identity.
2. **HNN quotient is only a quotient.**  `H` virtually free does not
   imply `G` virtually free; injectivity is not proved.  We do not
   claim solvable/VF/type-rich classification of `a2t_a15` or a
   resolution of D-A'/D-intrans/D6-D.  The HNN presentation also shows
   why `C2*Z` (only `z^2=1`) is not the right model.
3. **a3 finite-section certificates.**  For a fixed word, exhaustive
   depth-`r` section reduction to empty proves the element is
   determined by its level-`r` action (Lemma D17-3); exact finite
   permutation order then equals infinite-tree order.  For `g` depth 9
   has 512 paths (deduplicated to the single empty word) and level
   order 16; for `u` depth 15 has 32768 paths (deduplicated to empty)
   and level order 128.  This is a genuine proof of finite order 16
   and 128, correcting D16's infinite-order conjecture.  It does not
   prove any general bound on all elements.
4. **`q_n` family.**  The lift `w(A^n w A^{-n})=(q_n,1)` is proved
   all `n`; the support/order claims are certified only for `n<=6`
   (`q_n` orders computed for `n<=5`; `q_4` is 128, not 256; `q_5` is
   512).  Distinctness is certified only for `n=1..6` via distinct
   exact support depths.  No unbounded-order/all-n conclusion is
   claimed; infinite `rist(0)`, non-VF, solvability, and infiniteness
   of `G` remain OPEN.
5. **D-C.**  D16-9 (GS3) retains the standard regular-branch input
   hypothesis; D16-10 (Basilica) uses C12-4.  Neither provides the
   required realizable exponential new-cycle-type family; the multiset
   and infinite-index obstructions are proved, but D-C itself stays
   GOAL.  No new type-richness or type-poorness theorem is claimed.
6. **CPU.**  All runs are pure Python on small formal words, finite
   permutations of degree at most 3^9 (a2t check) and 2^15 (a3 order
   checks), with short timeouts; no large permutation degree or heavy
   GAP run.

---

## 5. Reproducibility pointers

- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD17_a2t.py`
  -> `output/routeD17_a2t.json` (exact `c^3` sections; finite-level
  orders of `c^3`, `z`).
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD17_a3.py`
  -> `output/routeD17_a3.json` (section-truncation certificates for
  `g`, `u`; `q_1..q_6` support depths/orders; lift checks).
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD17_dc.py`
  -> `output/routeD17_dc.json` (Basilica C12 identity re-check;
  multiset toy counts; D-C status).
