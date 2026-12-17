# Route D11 report: `a3_cafed` structural recursions and kernels, D-C witness status, deeper a2t_a15 descriptor conflicts (2026-12-17)

Scope: Route D11 follow-up to D10.  Priorities: (1) finite-state
D-A′: attack `a3_cafed8347d` structurally and with further light data;
(2) D-C realizable GS3/Hanoi family or obstruction, Basilica
localization; (3) D-intrans/D6-D all-k parity/spike or alternate
tame-vs-type-rich argument.  Labels: **PROVED**, **CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**.  No shared doc modified.

New artifacts (only these were written):
- `scripts/routeD11_audit.py` -> `output/routeD11_audit.json`
- `docs/agent_routeD11_report.md` (this file)

All computations light and single-threaded.

---

## 1. Finite-state D-A′: structural reduction of `a3_cafed8347d`

### Claim D11-1 (exact recursions and structural simplification) — PROVED

Let `A,B,C` be the three states of `a3_cafed8347d`
(`trans=[[3,2],[1,1],[1,1]]`, `outs=['()','(1,2)','()']`), with root
permutations `id, sigma, id` and sections
\[
  A=(C,B),\qquad B=(A,A)\sigma,\qquad C=(A,A).
\]
The exact section-word checker (`output/routeD11_audit.json`) certifies
`A^2=B^2=C^2=(BC)^2=1`.  Consequently, putting `S=BC`:
1. `S^2=1` and the sections of `S` are `(A^2,A^2)=(1,1)`; hence `S`
   is the **pure root swap** `(1,1)σ`;
2. `B=SC` and `[C,S]=1` (exact check `(CS)^2=1`), so `B,C,S` generate
   `C2×C2` (with `S=BC`);
3. the recursion can be written using only `A,C,S`:
   \[
     C=(A,A),\qquad S=(1,1)\sigma,\qquad
     A=(C,SC),
   \]
   with `A²=C²=S²=1`, `[C,S]=1`.

This is a clean 3-generator involution recursion for the group: `C` is
the diagonal copy of `A` on both subtrees, `S` is the pure root swap,
and `A` has sections `(C,SC)`.  It is a structural normal form for
future solvability/finite-index analysis; it does **not** yet prove
`G'''=1` or virtual freeness.

### Claim D11-2 (extended light kernel data) — COMPUTATIONAL

Outside-block finite-level rigid kernels of `a3_cafed` at levels 2–9
(`output/routeD11_audit.json`):

| level | order | kernel at each first-level block |
|---|---|---|
| 2 | 8 | 2 |
| 3 | 64 | 4 |
| 4 | 128 | 1 |
| 5 | 512 | 2 |
| 6 | 1024 | 1 |
| 7 | 2048 | 1 |
| 8 | 4096 | 1 |
| 9 | 16384 | 2 |

The kernels are non-monotone (`2,4,1,2,1,1,1,2`), so they neither
prove nor refute infinite rigid stabilizers.  Combined with A18
(`ell=3` through level 11, orders `2^15,2^16`, syllable-13 search with
no new relators), the status is unchanged:
- `G` is a proper quotient of the virtually free amalgam
  `P=D8 *_C2 (C2×C2)` by exact relators `(ABC)^4`, `(ABCAB)^4`;
- if solvable length 3, `G` is virtually solvable and D-A′ holds;
- if non-solvable, non-virtually-free, with finite rigid stabilizers
  (kernels are often trivial), `G` would be a finite-state
  counterexample to D-A′;
- if its rigid stabilizers are infinite, it belongs to the D-C branch.
No decision is obtained.  **COMPUTATIONAL / GOAL.**

### D-A′ status — GOAL

The exact structural recursions D11-1 and the new level-9 kernel data
sharpen `a3_cafed` as the concrete finite-state test; D-A′ remains
open.

---

## 2. D-C: witnesses and Basilica (status)

### Claim D11-3 (no new GS3/Hanoi family; Basilica) — COMPUTATIONAL / GOAL

The explicit level-6 new-type witnesses (D9-1: 18 GS3 words, 12 Hanoi
words) still show no substitution/power parameterization; alternating
blocks give only polynomial families and mixed witnesses have no
evident scaling.  No realizable exponential-type family or all-R
obstruction is proved; D7-1's realizability obstruction stands.
Basilica retains the infinite-index `B'` distortion/localization
obstruction (D6-3/D7-2/D8-2/D9-2; A10-RA34).  D-C remains **GOAL**.

---

## 3. D-intrans/D6-D: deeper finite descriptor still fails to close

### Claim D11-4 (depth-2 descriptor closure fails beyond short words) — COMPUTATIONAL

A18's richer descriptor for a2t_a15,
\[
  \operatorname{desc}_1(w)
  = (D(w),D(\operatorname{Sec}_0 w),D(\operatorname{Sec}_1 w),
     D(\operatorname{Sec}_2 w)),\quad
  D(v)=(\operatorname{root}(v),C_a(v)\bmod2),
\]
had 1 conflict at length `≤6`.  Augmenting it with all depth-2 section
descriptors `D(Sec_b Sec_a w)` gives:
- length `≤6`: 63 words, 63 distinct descriptors, **0 conflicts**;
- length `≤7`: 127 words, 122 distinct descriptors, **4 conflicts**
  (`output/routeD11_audit.json`).

The zero conflict at `≤6` is simply injectivity on the small sample;
at length 7 conflicts reappear.  Hence no fixed depth-1 or depth-2
finite descriptor closes under the return map `F`; this is consistent
with A16's transducer hierarchy `3 → 9 → 27 → …` and D10's aggregate
profile conflicts (6 at length≤5, 14 at ≤6).

### Claim D11-5 (all-k Q_fixed and tame/type-rich status) — GOAL / CONDITIONAL

A17/A18 verify the aggregate parity profile period-2 and
`Q_fixed(w_k)=0` through `k=10`; D8/D9/D10 verified through `k=7` and
showed the profile itself is not closed.  D11-4 shows that adding the
next section layer only delays conflicts.  Therefore:
- no all-k proof via a fixed finite parity/descriptor invariant is
  available;
- no counterexample to period-2/`Q_fixed=0` is found;
- deciding `a2t_a15` as tame/solvable vs type-rich remains open, and
  D6-D (ternary persistent-spine split case is tame or type-rich) is
  **CONDITIONAL / GOAL**.

An alternate tame-vs-type-rich argument would need either an infinite
(transducer-level) identity on the specific return-word substitution
`w_{k+1}=F(w_k)`, or a direct group-theoretic proof that `a2t_a15` is
solvable/virtually free (or type-rich).  Neither is obtained.

---

## 4. Adversarial audit summary

1. **a3_cafed:** exact structural simplification
   `A=(C,SC), C=(A,A), S=(1,1)σ, [C,S]=1` PROVED; finite-level rigid
   kernels extended to level 9 (`2,4,1,2,1,1,1,2`) and remain
   non-monotone/inconclusive; status open (solvable VS vs finite-state
   D-A′ counterexample vs infinite-rigid branch).
2. **D-C:** level-6 new-type witnesses resist simple families; no
   realizable exponential-type proof/obstruction; Basilica localization
   open.  D-C OPEN.
3. **D-intrans/D6-D:** depth-2 augmented descriptor has 0 conflicts at
   length≤6 but 4 conflicts at length≤7, so it is not a closed finite
   invariant; finite-parity closure routes remain blocked.  All-k
   `Q_fixed=0` and D6-D stay GOAL/CONDITIONAL.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD11_audit.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD11_audit.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/docs/agent_routeD11_report.md`
