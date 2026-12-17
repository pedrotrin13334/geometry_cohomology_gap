# Route A26 report: GS3 CSP quotient reduction; binary slow-order candidates level 7; Basilica WB-R attempt (2026-12-17)

Scope: follow-up to Route A25.
Priorities:
(1) CSP structural: prove `St(3)≤G''` for GS3 (or FG/Grigorchuk)
using self-similar branching/level recursion;
(2) Basilica WB-R `ell_{n+3}≥ell_n+2` via weak branch/abelianization;
(3) classify binary slow-order candidates `a3_b6433869c4`,
`a3_cc0577ec6c` or compute more level data lightly;
(4) optional a3_cafed exact `|G_n|`/AB.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded checks.

New files:
- `scripts/routeA26_csp_candidates.py`
- `output/routeA26_results.json`
- this report.

---

## 0. Summary

1. **GS3 CSP — new finite quotient reduction; all-`n` structural proof
   still OPEN.**
   GAP computations give at levels 3 and 4:
   \[
   |G_3/G_3'|=3^2,\quad |G_3'/G_3''|=3^4,\quad
   |G_3/G_3''|=3^6=729;
   \]
   \[
   |G_4/G_4'|=3^2,\quad |G_4'/G_4''|=3^4,\quad
   |G_4/G_4''|=3^6=729.
   \]
   Thus `G'/G''` has constant finite-level order `3^4` and
   `G/G''` has order `729` at both levels; the level-4 containment
   `St(3)_4≤G_4''` is true (A13).
   **Reduction:** If `St(r)≤G''` for any finite `r`, then `G''` has
   finite index and every `|G_n/G_n''|` is bounded by `|G/G''|`. Since
   `|G_3/G_3''|=729`, proving `|G/G''|≤729` (equivalently, `G/G''` is
   a quotient of `G_3`) would force `St(3)≤G''`. No all-`n` proof of
   this bound was obtained; FG/Grigorchuk remain OPEN.
2. **Basilica WB-R — still GOAL.**
   Existing results C12-4 (weak-branch inclusion
   `ψ(G'∩St(1))⊇G'×G'`, PROVED from the Mealy recursion) and C11-3
   (`ψ(G'')⊇G''×G''`, `|G_n''|≥|G_{n-1}''|^2`,
   `log₂|G_n''|≥2^{n-2}`) were combined with the abelianization data
   `|B_n^{ab}|=2^n`. The weak-branch inclusion gives an embedding of
   `G_{n-1}''×G_{n-1}''` and monotone derived length, but a direct
   product has the **same** derived length as each factor, so it does
   not yield a `+1` layer increment, let alone `+2` per 3 levels. No new
   proof of `ell_{n+3}≥ell_n+2` was obtained.
3. **Binary slow-order candidates — extended to level 7;
   classification OPEN; D'-NF verdict refined.**
   New exact GAP data (degree128):
   - `a3_b6433869c4`: `log₂|G_7|=47`, derived logs
     `[47,44,35,20,0]`, so `ell_7=4`; orders through 7:
     `2,8,32,256,2^{14},2^{25},2^{47}`; `ell_n=1,2,2,3,3,4,4`
     (`=1+⌊n/2⌋` for `n=1..7`).
   - `a3_cc0577ec6c`: `log₂|G_7|=48`, derived logs
     `[48,44,34,17,0]`, so `ell_7=4`; orders through 7:
     `2,8,32,512,2^{15},2^{26},2^{48}`; same `ell_n` sequence.
   Both are **level-transitive 2-groups** (single orbit on levels
   `2..5`), `3`-generated with Frattini index `2^3` (`n3..6`).
   `a3_b` has `AB` acting as a full `2^n`-cycle (binary odometer) for
   levels `1..5`, with `ord_n(AB)=2^n` through `n=6`,
   `ord_n(A)=2^{n-2}` and `ord_n(B)=2^{n-1}` (`n≥2` through 6);
   `a3_b` abelianization is `C2^3` (`n=3..6`), `a3_cc` is
   `C2×C2×C4` (`n=4..6`). Solvable vs non-solvable vs virtually free
   remains OPEN.
   **D'-NF refinement:** the pattern `ell_n=1+⌊n/2⌋` is linear, so if
   it persists then `delta(k)≤2k+O(1)` and both groups are
   **D'-NF-compatible** even if non-solvable and non-virtually-free;
   they are not D'-NF failure candidates.
4. **Optional a3_cafed exact `|G_n|`/AB unchanged** (open auxiliary).

---

## 1. GS3 CSP: finite quotient reduction

Using the GS3 recursion `a=(1,1,1)σ`, `t=(a,a^{-1},t)`, exact
permutation-group computations at levels 3,4 give:

| `n` | `log₃|G_n|` | `log₃|G_n'|` | `log₃|G_n''|` | `log₃|G_n'/G_n''|` | `log₃|G_n/G_n''|` |
|---|---|---|---|---|---|
| 3 | 7 | 5 | 1 | 4 | 6 |
| 4 | 19 | 17 | 13 | 4 | 6 |

So `G_n'/G_n'' ≅` (order `3^4=81`) and `G_n/G_n''` order `3^6=729`
at both levels. The level-4 containment `π₄(St(3))≤G_4''` is true
(A13; sizes `3^12` vs `3^13`).

**Reduction argument (PROVED implication).** If there is a finite `r`
with `St_G(r)≤G''`, then `[G:G'']≤[G:St_G(r)]=|G_r|<∞`, and the
natural surjection `G/G'' ↠ G_n/G_n''` forces
`|G_n/G_n''|≤|G/G''|` for all `n`. Since `|G_3/G_3''|=729`, proving
`|G/G''|≤729` (or that the quotient map `G→G/G''` factors through
`G_3`) implies `St(3)≤G''`.

The missing ingredient is an all-`n` upper bound on `|G/G''|` (or a
structural proof that `St(3)` maps trivially to `G/G''`). The finite
constancy through level 4 does not prove it; a direct level-5
computation is heavy (`log₃|G_5|≈55`), and no light recursion proof
was found. FG/Grigorchuk remain OPEN as before.

---

## 2. Basilica WB-R: weak branch does not give the rate

Existing Route C results (imported read-only):

- **C12-4 (PROVED):** `ψ(G'∩St_G(1))⊇G'×G'`, from the Mealy recursion
  `a=(1,b)σ`, `b=(1,a)`.
- **C11-3:** consequently `ψ(G'')⊇G''×G''`,
  `|G_n''|≥|G_{n-1}''|^2` (`n≥5`) and
  `log₂|G_n''|≥2^{n-2}` (`n≥4`).
- Observed: `|B_n^{ab}|=2^n` (`n≤6`), `ell_n=1,2,2,3,4,4,5,6`
  (`n=1..8`), matching `ell_{n+3}=ell_n+2` for `n=1..5`.

**Why this does not prove WB-R.** The embedding
`G_{n-1}''×G_{n-1}''` into sections of `G_n''` gives
`ell(G_n'')≥ell(G_{n-1}'')`, i.e. monotone derived length, but the
derived length of a direct product of copies of a group is the same as
the factor's, not one higher. To get `+1` or `+2` derived layers one
needs a commutator calculation showing that elements of the new
derived subgroup escape the branched direct product, i.e. a
quantitative interaction between the abelianization growth `2^n` and
the commutator filtration. No such identity was found; WB-R remains
**GOAL**. (The weak-branch inclusion itself is PROVED in Route C12.)

---

## 3. Binary slow-order candidates: level 7 data and verdict

Automata:
- `a3_b6433869c4`: `A=(B,A)`, `B=(C,B)σ`, `C=(A,A)σ`.
- `a3_cc0577ec6c`: `A=(C,B)`, `B=(B,A)σ`, `C=(B,A)`.

Exact GAP level-7 computations (binary tree, degree `128`, light):

| record | logs n1..7 | derived logs at n7 | `ell_n` n1..7 |
|---|---|---|---|
| `a3_b6433869c4` | `1,3,5,8,14,25,47` | `[47,44,35,20,0]` | `1,2,2,3,3,4,4` |
| `a3_cc0577ec6c` | `1,3,5,9,15,26,48` | `[48,44,34,17,0]` | `1,2,2,3,3,4,4` |

Both extend `ell_n=1+⌊n/2⌋` from `n≤6` to `n=7`.

Additional exact observations:

- **Level-transitive:** orbits on levels `n=2..5` are single orbits of
  size `2^n` for both groups.
- **`a3_b` odometer:** `AB` acts on level `n` as a single `2^n`-cycle
  for `n=2..5` (and at `n=1` trivially on the single level-1 point;
  `ord_n(AB)=2^n` for `n=1..6`). `ord_n(A)=2^{n-2}` (`n≥2`),
  `ord_n(B)=2^{n-1}` (`n≥2`) through `n=6`.
- **Abelianization/Frattini:** `a3_b` has `G_n^{ab}=C2^3`
  (`n=3..6`), `a3_cc` has `C2×C2×C4` (`n=4..6`); both have Frattini
  index `2^3` and `3` generators (`n=3..6`).

**Classification:** solvable vs non-solvable and virtually free vs
non-VF both remain **OPEN**. The orders grow rapidly through `n=7`
(infinite strongly suggested; `a3_b` has odometer-like `AB` behavior)
but no all-`n` proof or finite-quotient classification was obtained.

**D'-NF verdict (updated):** since both have linear derived length
growth `ell_n=1+⌊n/2⌋` through `n=7` (and are level-transitive), if
this persists they satisfy D'-NF with linear `delta(k)≤2k+O(1)`
regardless of solvability/virtual-freeness. They are therefore **not**
D'-NF counterexample candidates, unlike the logarithmic-edge
`a2t_a15` pattern.

---

## 4. Optional a3_cafed and CSP/Basilica final status

- `a3_cafed` exact `|G_n|` formula/all-k `AB`: unchanged open
  auxiliary (A23 already settled infinity, `G''` abelian, `ell=3`).
- GS3 CSP: level-4 containment only plus quotient reduction above;
  structural proof OPEN.
- FG r=3, Grigorchuk r=4: OPEN.
- Basilica WB-R: GOAL; weak branch proved (C12), rate unproved.

---

## 5. Adversarial audit

1. **GS3 quotient constancy is COMPUTATIONAL through n=4 only.**
   The reduction `(|G/G''|≤729) ⇒ St(3)≤G''` is a proved implication,
   but no all-`n` bound on `|G/G''|` is proved. Level-5 GS3 was not
   computed (`log₃|G₅|≈55` is too heavy for the light budget; not a
   negative result).
2. **Basilica weak-branch results are PROVED in Route C12/C11, but
   they do not imply WB-R.** A direct product copy has the same
   derived length, not one more; monotone growth is insufficient for
   `+2` per 3 levels.
3. **Binary candidates level-7 data are exact GAP computations**, but
   all-`n` growth/classification is unproved. `ell_n=1+⌊n/2⌋` is a
   pattern through `n=7`, not a theorem.
4. **D'-NF verdict for binary candidates is conditional on the linear
   ell pattern persisting.** If ell slowed to `o(√n)` later, the verdic
   would change; the current data strongly suggest linear, but no
   theorem.
5. **Odometer claim for `a3_b` AB** is verified as full-cycle action
   on levels `1..5` and word orders through 6; no all-`n` proof of
   odometer recursion was written.
6. **CPU light:** GAP level-7 binary groups are degree 128 order
   `2^{47}`/`2^{48}`; Size/DerivedSubgroup were fast. No heavy jobs.

---

## 6. Reproducibility pointers

- `scripts/routeA26_csp_candidates.py` ->
  `output/routeA26_results.json`: GS3 quotient data/reduction, Basilica
  WB-R status using C11/C12, binary candidates level-7 data and D'-NF
  verdict, optional notes.
- Read-only sources: `docs/agent_routeC11_report.md`,
  `docs/agent_routeC12_report.md`, `docs/agent_routeA11_report.md`,
  `results/atlas/automata3_sweep.json`.
