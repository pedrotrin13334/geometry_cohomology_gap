# Route D14 report: small-sweep D-A′ candidates via rigid-stabilizer elements; GS3 explicit rigid element; a2t_a15 transient rigid stabilizers (2026-12-17)

Scope: Route D14 follow-up to D13.  Priorities: (1) finite-state
D-A′ general: classify `a3_6ca04abc9f`, `a3_8217003050`,
`a4b_60262579db` as solvable/VS or counterexample, or prove a
finite-state constraint; (2) D-C: explicit realizable exponential-type
family/obstruction and Basilica B′ localization; (3) D-intrans/D6-D
new idea.  Labels: **PROVED**, **CONDITIONAL**, **COMPUTATIONAL**,
**GOAL**.  No shared doc modified.

New artifacts (only these were written):
- `scripts/routeD14_audit.py` -> `output/routeD14_audit.json`
- `docs/agent_routeD14_report.md` (this file)

All computations light and single-threaded.

---

## 1. Finite-state D-A′: the remaining small-sweep candidates have infinite rigid stabilizers

### Claim D14-1a (`a3_6ca04abc9f` and `a4b_60262579db` have infinite rigid stabilizers) — PROVED

Decode the sweep representatives as binary Mealy automata.  For
`a3_6ca04abc9f` the states are
\[
  A=(C,A),\qquad B=(B,A),\qquad C=(A,A)\sigma ,
\]
where `σ` is the root swap.  Put `p=AB` and `q=CB` (products are
compositions of tree automorphisms).  The wreath recursion gives
\[
  p=(q,1),\qquad q=(p,1)\sigma .
\]
Consequences (all elementary from the recursion):
1. `q²=(p,p)` and `p²=(q²,1)`, hence for every `k≥0`
   \[
     p^{2^{k+1}}=((p^{2^k},p^{2^k}),1).
   \]
2. `p` is nontrivial on level 2 (`p=(q,1)` and `q` has root σ).
   If `p^{2^k}` is nontrivial on level `L`, then
   `p^{2^{k+1}}=((p^{2^k},p^{2^k}),1)` is nontrivial on level
   `L+2`.  Inductively `p^{2^k}` is nontrivial on level `2k+2` for
   every `k`.  Hence **`p` has infinite order**.
3. `p=(q,1)` has trivial root permutation and trivial section at
   input `1`; hence `p∈rist_G(0)` (it fixes the whole branch `1`
   pointwise).  Therefore `rist_G(0)` contains an infinite cyclic
   subgroup: **`G` has infinite rigid stabilizers**.

`a4b_60262579db` has decoded states
\[
  A=(C,A),\ B=(B,A),\ C=(A,A)\sigma,\ X_3=(A,A)
\]
(the last with trivial root permutation).  The first three states
generate the same `A,B,C` subgroup as above, so the same `p=AB` and
the same infinite-order element of `rist_G(0)` occur.  Its finite
levels are `|G_2|=8`, `|G_3|=128`, `|G_4|=16384`, with level-3
derived layers `128,16,2,1`; the extra state `X_3` doubles the
level-4 order relative to `a3_6ca`.

The pair `H=<p,q>` has the Basilica recursion
`p=(q,1), q=(p,1)σ` (up to the standard mirror of the binary tree),
so both groups contain a Basilica subgroup (a standard weakly branch,
non-solvable group); regardless of any further solvability question,
the infinite rigid stabilizer already excludes them from the
finite-rigid D-A′ class.

Finite-level audit (`output/routeD14_audit.json`): at levels
`2,4,6,8`, the elements `p^{2^k}` with `k=0,1,2,3` are nontrivial
(order 2 at that level); the recursion
`p²=(((p,p),1))` is verified at levels `2,3,4,5,6,8`.

**Verdict (PROVED):** both groups have infinite rigid stabilizers.
They do not satisfy the finite-rigid-stabilizer hypothesis of D-A′ and
are not counterexamples to D-A′.  (Their finite-level derived lengths
are not uniformly bounded; they are removed from the finite-rigid
candidate class before D-A′ applies.)

### Claim D14-1b (`a3_8217003050` has an infinite rigid stabilizer) — PROVED

Decode `a3_8217003050` as states `A,B,C` with
\[
  A=(C,B)\sigma,\qquad B=(B,A)\sigma,\qquad C=(B,A).
\]
Define
\[
  T=BC^{-1},\quad u=AB^{-1},\quad w=BA^{-1},\quad
  y=CA^{-1},\quad a=Tu.
\]
From the recursions:
- `T` is the pure root swap `σ` (trivial sections), `T²=1`;
- `u=(w,T)`, `w=(u,T)` (both root identity), and by induction on
  level `u²=w²=1`;
- `y=(u,T)σ=Tw`, `a=(w,T)σ=Tu`;
- conjugation by `T` swaps the two first-level coordinates, so
  \[
    y^2=(a,a^{-1}),\qquad a^2=(y,y^{-1}).
  \]
Since `y` and `a` have root `σ`, they are nontrivial at level 1.
The mutual recurrences give, by induction on `k`,
`y^{2^k}` and `a^{2^k}` are both nontrivial at level `k+1`:
for example `y^{2^{k+1}}=(a^{2^k},a^{-2^k})` is nontrivial on level
`k+2` whenever `a^{2^k}` is nontrivial on level `k+1`, and
symmetrically for `a`.  Hence **`y` has infinite order**.

Now express the supported element
\[
  x=(C,B)(A,B)^{-1}=(CA^{-1},BB^{-1})=(y,1).
\]
Here `(C,B)=TA` and `(A,B)=TCT`, both in `G`, so `x∈G`; it has
trivial root permutation and section `1` at input `1`, hence
`x∈rist_G(0)` and `x^n=(y^n,1)` is nontrivial for every power
nontrivial on the finite-level projections.  Thus `rist_G(0)` is
infinite.

Finite-level audit (`output/routeD14_audit.json`): all identities
above hold at levels `2,3,4,5,6`; `x` fixes branch `1` pointwise and
has orders `2,4,8,16,32` at levels `2..6`; `y^{2^k}` is nontrivial
at level `k+1` for `k=0..4`.

**Verdict (PROVED):** `a3_8217003050` has an infinite rigid
stabilizer and is not a finite-rigid D-A′ candidate/counterexample.

### Finite-state D-A′ status

All three named small-sweep candidates from D12 are now classified
as **infinite-rigid-stabilizer** groups (with explicit infinite-order
supported elements).  No finite-state counterexample to D-A′ is
found.  The general finite-state D-A′ statement (`finite rigid
stabilizers => virtually free or virtually solvable`) remains
**OPEN/GOAL**; D14 does not prove a new general finite-state
constraint, it removes these candidates from the hypothesis class.

---

## 2. D-C: an explicit rigid element in GS3 and the decoration bottleneck

### Claim D14-2 (GS3 has an exact rigid element `h=(aaTAAt,1,1)`) — PROVED

In GS3 (`a=(1,1,1)σ` pure root 3-cycle, `t=(a,a^{-1},t)`), consider
\[
  h = t A T A T A T A t A t A
    \quad\text{(word in states `t,t^{-1},a,a^{-1}`; here `A=a^{-1}`,
    `T=t^{-1}`).}
\]
Formal section computation using the GS3 recursions gives
\[
  h|_0 = g_0=aaTAAt,\qquad h|_1=h|_2=1,\qquad \rho(h)=1 .
\]
Thus `h=(g_0,1,1)` exactly, so **`h∈rist_{GS3}(0)` is a nontrivial
rigid element supported in the first branch**.  The formal section
calculation is recorded in `output/routeD14_audit.json`
(`GS3_D_C_rigid_section.formal_sections`: section words
`['aaTAAt','1','1']`).

Finite-level checks (`h` evaluated in the level-`n` quotient):
- `h` fixes branches 1 and 2 pointwise and is nontrivial at levels
  `3,4,5,6,7,8`;
- `ord_n(h)=3` at levels 3,4 and `ord_n(h)=9` at levels 5,6,7,8;
- the section word `g_0=aaTAAt` has orders `3,9,9,9,9,9` at levels
  `3..8`.

This is the first explicit rigid-stabilizer element exhibited in
GS3.  It confirms concretely that GS3 has nontrivial torsion in its
rigid stabilizers (order 3/9 at these levels); it does not by itself
prove that GS3's rigid stabilizer is infinite or that its sphere-type
variety is exponential.

### Status of the exponential-type family / obstruction — GOAL

The natural attempt to turn `h` (and its conjugates by the pure
root-3-cycle `a`) into an exponential family of distinct cycle types
runs into the D6-2 assignment-multiplicity wall: placing copies of
a fixed finite set of local elements on disjoint vertices produces
cycle-type vectors that add coordinatewise, so with `M` decorated
vertices and `k` distinct local cycle-type vectors the number of
sums is at most `poly(M)` (in the cycle-length coordinates), not
`e^{cM}`; with word length `R` and depth `O(log R)` the number of
such sums is subexponential in `R`.  Making a genuine exponential
family requires local elements whose cycle-type vectors themselves
have exponential variety with local word length, which is the
original D-C problem.  No explicit realizable exponential-type
family for GS3/Hanoi3 is proved in D14, and no general obstruction
beyond the D6-2 multiplicity argument is proved.  Basilica `B′`
localization remains blocked by `B/B′≅Z²` infinite index (D6-3,
D7-2, D8-2, D9-2, A10-RA34); no new localization lemma is obtained.

**D-C status (GOAL):** new explicit GS3 rigid element; no
exponential-type family or obstruction closed; Basilica B′
localization unchanged.

---

## 3. D-intrans/D6-D: transient finite-level rigid stabilizers in a2t_a15

### Claim D14-3 (a2t_a15 branch-0 rigid stabilizers at levels 4-7 are order 2 and project trivially below) — COMPUTATIONAL

For the ternary automaton `a2t_a15d2e5ada`,
\[
  x=(x,x,y)\rho,\qquad y=(y,y,x)\tau ,
\]
let `G_n` be its level-`n` quotient.  Using GAP (exact permutation
groups; levels 4-7), compute the branch-0 rigid stabilizer
\[
  R_n=\{g\in G_n: g \text{ fixes every level-}n\text{ vertex outside branch }0\}.
\]
The exact results (`output/routeD14_audit.json`,
`a2t_a15_D_intrans_gap`) are:

| `n` | `|G_n|` | `|R_n|` | order of generator | generator projects trivially to `G_{n-1}`? |
|---|---|---|---|---|
| 4 | 1536 | 2 | 2 | yes |
| 5 | 12288 | 2 | 2 | yes |
| 6 | 98304 | 2 | 2 | yes |
| 7 | 786432 | 2 | 2 | yes |

The crucial point is the last column: the unique nontrivial element of
`R_n` lies in the kernel of the projection `G_n→G_{n-1}` (it acts
trivially on all words of length `n-1` and only appears at depth
`n`).  Thus the connecting maps `R_{n+1}→R_n` (for the verified range
`n=4,5,6`) are trivial.  Consequently the inverse limit of the
`R_n` over the verified range contains no nonidentity compatible
element whose first nonzero level is `≤6`: the finite-level
order-2 rigid elements are **transient level-`n` kernels**, not
projections of a non-Archimedean rigid element.  (A compatible
element could first appear at level `≥7`; level 8 is not checked
here, so this is computational evidence, not an all-`n` proof.)

### New D6-D idea

The D6-D persistent-spine dichotomy did not specify whether the
split case has non-trivial rigid stabilizers.  D14 proposes the
**projection-kernel rigid-stabilizer test** for the split case:

- If along a spine branch the finite-level rigid stabilizers are
  eventually trivial (or have trivial connecting maps, as seen for
  `a2t_a15` at levels 4-7), then no D-C infinite-rigid-stabilizer
  argument can apply to that branch; the group is in a
  Bellaterra-like "fake finite-level kernel" regime instead.
- Then one should analyze the persistent spine via the
  projection-kernel (transient) filtration rather than via rigid
  stabilizers, or prove an all-`n` statement that these kernels are
  eventually zero.

This is a genuinely different angle from the D10-D13 parity/profile
closures and D12 cycle-type periodicity: it tests the architecture
of rigid stabilizers rather than word parity.  It does not yet prove
all-`n` triviality or decide tame vs type-rich for `a2t_a15`; D6-D
remains **CONDITIONAL / GOAL**, and this proposal is **GOAL**.

---

## 4. Adversarial audit summary

1. **D-A′ candidates.**  D14-1a/D14-1b are proofs from exact
   wreath recursions, not just finite-level orders.  The only
   computational inputs are the sweep representative decoding and
   the finite-level identity/power checks in
   `output/routeD14_audit.json`.  Important audit point: an infinite
   rigid stabilizer only removes a group from the finite-rigid D-A′
   hypothesis; it does not classify the group as solvable.  In fact
   `a3_6ca`/`a4b_602` contain the non-solvable Basilica subgroup
   `<p,q>` (standard), while the solvability/VS status of `a3_821`
   is not needed for the removal and is left undecided; all three are
   outside the finite-rigid class regardless.
2. **GS3 D-C.**  The formal sections of `h` are exactly `(aaTAAt,1,1)`
   in the free-tree recursion, so the support claim is exact, not a
   finite-level accident.  The order data (`3,3,9,9,9,9`) are finite
   level data; no claim that `h` has order 9 in the infinite group is
   made.  The D-C exponential-family gate remains open; the
   multiplicity argument is the D6-2 obstruction, not a new proof
   that no family exists.
3. **a2t_a15 rigid stabilizers.**  The GAP computation was
   cross-checked by the D14 observation that the level-5 Python BFS
   element in `rist` has identity projection to level 4 (the raw
   permutation support test alone is insufficient; the projection
   kernel check is essential).  The corrected projection formula
   truncates the last ternary digit (`QuoInt(i-1,3)+1`).  The result
   is recorded as COMPUTATIONAL for levels 4-7, not as an all-`n`
   proof; the new D6-D idea is consequently GOAL.
4. **Labels.**  D14-1a, D14-1b, D14-2: PROVED (with finite-level
   COMPUTATIONAL checks).  D14-3: COMPUTATIONAL.  D-C, D-A′ general,
   and D6-D: GOAL/OPEN.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD14_audit.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD14_audit.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/docs/agent_routeD14_report.md`
