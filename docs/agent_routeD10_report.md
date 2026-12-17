# Route D10 report: finite-state D-A′ candidate `a3_cafed`, GS3/Hanoi witness obstruction, and non-closed aggregate parity profile (2026-12-17)

Scope: Route D10 follow-up to D9.  Priorities: (1) finite-state
D-A′ using finite-state/self-similar/fixed-alphabet; (2) D-C explicit
realizable GS3/Hanoi family or obstruction, Basilica localization;
(3) D-intrans/D6-D all-k aggregate parity via a linear recurrence
over `F2` or tame/type-rich decision.  Labels: **PROVED**,
**CONDITIONAL**, **COMPUTATIONAL**, **GOAL**.  No shared doc modified.

New artifacts (only these were written):
- `scripts/routeD10_audit.py` -> `output/routeD10_audit.json`
- `docs/agent_routeD10_report.md` (this file)

All computations light and single-threaded.

---

## 1. Finite-state D-A′: the `a3_cafed8347d` candidate

### Claim D10-1 (finite-state candidate data) — COMPUTATIONAL

`a3_cafed8347d` is a 3-state binary automaton
(`trans=[[3,2],[1,1],[1,1]]`, `outs=['()','(1,2)','()']`) with the
following properties:
- **level-transitive** at levels 2–6 (orbit sizes `4,8,16,32,64`);
- level orders `2,8,64,128,512,1024,2048,4096` (`n=1..8`;
  `2^{n+4}` for `n=5..8`), so level-order bits grow linearly;
- level abelianization `2`, `2,2`, `2,2,2`, `2,2,2` (rank 3 finite at
  these levels);
- derived length `1,2,2,3,3,3,3,3` through `n=8` (A10/A16);
- finite-level outside-block rigid kernels at levels 2–6 are
  `2,4,1,2,1` (symmetrically in both first-level blocks;
  `output/routeD10_audit.json`).

The finite-level kernels are non-monotone, so they do not prove or
refute infinite rigid stabilizers.  Route A14/A16 proved `G` is a
proper quotient of the virtually free amalgam
`P = D8 *_C2 (C2×C2)` (exact relators `(ABC)^4`,
`(ABCAB)^4`), and Route A10/A16 left open whether `G` is finite,
infinite solvable of derived length 3, or non-solvable.

Why this is a key finite-state D-A′ candidate:
- if `G` is infinite solvable, it is virtually solvable and satisfies
  D-A′;
- if `G` is non-solvable, non-virtually-free, and its rigid
  stabilizers are finite (the finite-level kernels are sometimes
  trivial), then `G` would be a **finite-state counterexample to
  D-A′** in the finite-abelianization class;
- if `G` has infinite rigid stabilizers, it lies in the D-C branch
  rather than refuting D-A′.

No decision (solvable vs non-solvable, finite vs infinite rigid
stabilizers) is obtained; `a3_cafed` is now the sharp concrete
finite-state test for D-A′.  **COMPUTATIONAL / GOAL.**

### Claim D10-2 (finite-state vs abstract coset tree) — PROVED (restated)

D9-3 showed that arbitrary residually finite groups (e.g. `SL(3,Z)`)
act level-transitively on coset trees with trivial rigid stabilizers;
thus purely abstract group theory cannot prove D-A′.  What remains is
precisely the finite-state self-similar/fixed-alphabet constraint.  No
new finite-state impossibility theorem is obtained here; D10-1
identifies the concrete candidate where that constraint must be
tested.  D-A′ remains **OPEN (GOAL)**.

---

## 2. D-C: GS3/Hanoi witnesses and Basilica

### Claim D10-3 (witness obstruction unchanged) — COMPUTATIONAL / GOAL

From D9-1 the explicit level-6 new-type witnesses for GS3 (18 words,
e.g. `02021203`, `02021312`, `02031213` with cycle-type summaries
`{9:21,27:20}`, `{3:6,9:67,27:4}`, `{1:87,3:166,9:16}`) and Hanoi3 (12
words) show no simple substitution/power family.  D9-1's alternating
blocks give at most polynomially many words for length `R`, and the
mixed words have no evident parameterization.  No realizable
exponential-type family or all-R obstruction is proved; D7-1's
realizability obstruction stands.  Basilica still lacks a
finite-index/distortion localization estimate (D7-2/D8-2/D9-2;
`B/B'≅Z²` infinite, A10-RA34 blocks `St(r)≤H≤B'`).

### D-C status — GOAL

No change; D-C remains open.

---

## 3. D-intrans/D6-D: aggregate parity profile is not closed

### Claim D10-4 (aggregate parity profile closure fails) — COMPUTATIONAL

The D8 aggregate parity profile of a word `w` is
\[
  P(w)=(\operatorname{root}(w),\,\#y(w)\bmod 2,\,
        C_a(w)\bmod 2\;(a=0,1,2)),
\]
where `C_a(w)=#{j : r_j(a)=2} mod2`.  For the `a2t_a15` return map
`F` (`w_{k+1}=F(w_k)`), `output/routeD10_audit.json` exhaustively
checks all short words with transposition root:

- length `≤5`: 31 words, 21 distinct profiles, **6 transition
  conflicts**;
- length `≤6`: 63 words, 24 distinct profiles, **14 transition
  conflicts**.

An explicit conflict: the profile `((0,2,1),1,(0,0,1))` maps under `F`
to both `((2,1,0),1,(0,1,1))` and `((2,1,0),1,(1,1,0))`.

Therefore the aggregate profile `P` is **not** a closed finite state
under `F`; an all-k proof cannot proceed by a finite linear recurrence
on `P` alone.  This matches A16's transducer hierarchy (3 states → 9 →
27 → …): evaluating the 3-state suffix formula on sections raises the
state dimension at each iteration.  No fixed-size `F2` linear
recurrence on `P` is available, and D8-4/D9-5 remain finite-window
verifications (`Q_fixed=0`, period-2 `C/Q` vectors through `k=7`).

Possible remaining all-k strategies:
1. an orbit-specific invariant richer than `P` (e.g. track a finite
   window of suffix-root states or a congruence on the return-word
   substitution), not yet found;
2. an infinite-dimensional/transducer identity that collapses only on
   the orbit `w_k`;
3. bypass the all-k root lemma and decide `a2t_a15` tame/solvable vs
   type-rich directly (both open).

### Claim D10-5 (Q_fixed=0 is not generically implied; D9 recap) — COMPUTATIONAL

D9-4 showed among short transposition-root words with odd `y` parity,
`Q_fixed` is balanced (63 zeros, 64 ones), so no global root/parity
lemma can prove `Q_fixed(w_k)=0`; the return-word structure is
essential.  Combined with D10-4, both the obvious global lemma and the
aggregate finite-profile induction are blocked.

### D6-D status — CONDITIONAL / GOAL

D6-D (ternary persistent-spine split case is tame/solvable or
type-rich) remains unproved.  For `a2t_a15`:
- orbit/spine structure is known (D6/D7: spine orbit size 3 through
  level 5; orbit counts `1,2,4,9,20`);
- `Q_fixed(w_k)=0` and period-2 aggregate parity hold through `k=7`
  (D8-4/D9-5), but the aggregate profile is not closed under `F`
  (D10-4);
- tame vs type-rich remains open.

D-intrans/D6-D remain **OPEN (GOAL)**.

---

## 4. Adversarial audit summary

1. **Finite-state D-A′:** `a3_cafed8347d` is the sharp concrete
   candidate: finite-state, level-transitive, finite abelianization,
   linear level-order bits, derived length 3 through n=8, non-monotone
   finite-level rigid kernels `2,4,1,2,1`.  Whether it is solvable
   (VS), non-solvable with finite rigid stabilizers (counterexample),
   or has infinite rigid stabilizers is open.  D9-3 shows abstract
   group theory alone is insufficient.  D-A′ OPEN.
2. **D-C:** no explicit GS3/Hanoi exponential-type family; witnesses
   resist simple parameterization; Basilica localization still lacks
   finite-index/distortion control.  D-C OPEN.
3. **D-intrans/D6-D:** aggregate parity profile `P` has 6 conflicts at
   length≤5 and 14 at length≤6 under `F`, so no finite `F2` recurrence
   on `P` closes; Q_fixed=0 is not a generic root/parity consequence;
   all-k root parity and tameness/type-richness of `a2t_a15` remain
   OPEN.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeD10_audit.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeD10_audit.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/docs/agent_routeD10_report.md`
