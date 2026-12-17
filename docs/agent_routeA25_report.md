# Route A25 report: a2t_a15 classification after infinity; CSP/Basilica (2026-12-17)

Scope: follow-up to Route A24.
Priorities:
(1) a2t_a15 classification now that it is infinite: solvable / virtually
free / non-solvable / type-rich; derived lengths, quotients, subgroups,
and whether it is a D'-NF threat;
(2) CSP structural: GS3 `St(3)≤G''`, FG/Grigorchuk;
(3) Basilica WB-R `ell_{n+3}≥ell_n+2`;
(4) optional a3_cafed exact `|G_n|`/AB.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded checks.

New files:
- `scripts/routeA25_a2t_structure.py`
- `output/routeA25_structure.json`
- this report.

---

## 0. Summary

1. **a2t_a15 — PROVED facts retained/added.**
   - `G` is **infinite** (Route A24: all-k return-word root theorem +
     RA37).
   - `G^{(4)}≠1`: `|G_8^{(4)}|=4`, hence the derived length satisfies
     **`ell(G)≥5`** (so `G` is not solvable of length `≤4` and not
     metabelian/solvable-by-anything of length ≤4).
   - Finite quotients `G_n` are solvable groups of order
     `3·2^{3n-3}` (`n≥3`); level kernels
     `K_n=ker(G_n→G_{n-1})` are elementary abelian `C2^3` for
     `n=4,5` (and `C2^2` for `n=3`, `C2^3` for `n=2`), contained in
     `G_n'` for `n≥3`.
   - `G_n^{ab}` is bounded: `C2^2` for `n=2..5` (`C2` at `n=1`).
     `St(1)` finite quotients are 2-groups of order `2^{3n-4}` with
     Frattini quotient rank 3 and abelianization `C2^3` (`n=3..5`);
     for `n=4,5`, `Φ(St(1)_n)=St(1)_n'`.
   - Derived series tables through `n=8` fit
     `ell_n=2+⌊log₂ n⌋`, `delta=1,2,4,8`, `|G_n''|=2^{3n-5}`,
     `|G_n'''|=2^{3n-11}` (`n≥4`), and the observed shift
     `|G_n'''|=|G_{n-2}''|` for `n=5..8`.
   - `G_n'''` is abelian of minimal generator rank 3 for `n=5..7`
     with growing cyclic invariants `[2,2,4]`, `[4,4,8]`, `[8,8,16]`;
     at `n=8` it becomes nonabelian with commutator `G_8^{(4)}` order4.
2. **Classification verdict — OPEN.**
   - **Solvable vs non-solvable:** OPEN; finite quotients are all
     solvable, so no finite quotient certifies non-solvability.
     `ell(G)≥5` is proved; the observed logarithmic growth of `ell_n`
     would prove non-solvability if established for unbounded `n`.
   - **Virtually free vs non-VF:** OPEN. No finite-index free subgroup
     or proof of absence was obtained. Quick checks: `x^3` and `y^2`
     (both infinite order) do not commute (`[x^3,y^2]` has orders
     `2,4,8` at levels `3,4,5`), so no easy `Z^2` subgroup; the
     constant rank-3 Frattini/derived profile through `n≤7` is
     compatible with a finite-rank / pro-2-analytic group but is not a
     proof.
   - **Type-richness:** OPEN; orbits already split at level 2
     (`[3,6]`, COMPUTATIONAL), so `G` is not level-transitive.
3. **D'-NF threat — conditional only.**
   Because `G` is not level-transitive it does **not** threaten
   D'-NF-LT. If `G` were non-solvable and not virtually free and
   `ell_n=2+⌊log₂ n⌋` persisted, then `delta` is exponential and `G`
   would refute D'-NF-general. Since non-solvability and non-VF are
   both open, the threat remains conditional/GOAL.
4. **CSP / Basilica / optional a3.** No new proof: GS3 r=3 level-4
   containment only; FG/Grigorchuk open; Basilica WB-R open; optional
   a3 exact `|G_n|`/AB unchanged.

---

## 1. Finite-quotient structure of a2t_a15

Automaton: states `x,y`; root permutations `σ_x=(0 2 1)` (3-cycle),
`σ_y=(0 2 1)` as transposition `1↔2`; sections
`Sec_x=(x,x,y)`, `Sec_y=(y,y,x)`.

GAP permutation-group computations (degrees `3^n`, `n≤8`; levels
`≤7` light):

- Orders: `6,48,192,1536,12288,98304,786432,6291456` (`n=1..8`),
  `|G_n|=3·2^{3n-3}` for `n≥3`.
- Derived series sizes:
  - `n=1`: `[6,3,1]`
  - `n=2`: `[48,12,4,1]`
  - `n=3`: `[192,48,16,1]`
  - `n=4`: `[1536,384,128,2,1]`
  - `n=5`: `[12288,3072,1024,16,1]`
  - `n=6`: `[98304,24576,8192,128,1]`
  - `n=7`: `[786432,196608,65536,1024,1]`
  - `n=8`: `[6291456,1572864,524288,8192,4,1]`
  Hence `ell_n=2,3,3,4,4,4,4,5`; `|G_n''|=2^{3n-5}` (`n≥3`);
  `|G_n'''|=2^{3n-11}` (`n≥4`); `|G_n'''|=|G_{n-2}''|` for
  `n=5..8`. `G_8^{(4)}` has order4, proving `G^{(4)}≠1` and
  `ell(G)≥5`.

### Level kernels and stabilizers

- `K_n=ker(G_n→G_{n-1})`: `C2^3` elementary (`n=2`), `C2^2`
  elementary (`n=3`), `C2^3` elementary (`n=4,5`); for `n≥3`,
  `K_n≤G_n'`.
- `G_n^{ab}=C2` (`n=1`), `C2^2` (`n=2..5`) — bounded.
- `St(1)_n=ker(G_n→G_1)`: orders `2^5,2^8,2^{11}` (`n=3,4,5`);
  Frattini quotient rank `3` for all three; `St(1)_n^{ab}=C2^3`;
  at `n=4,5`, `Φ(St(1)_n)=St(1)_n'`.
- `G_n'/Φ(G_n')` has order 12 with abelianization `C3` for `n=3..6`
  (the quotient's exact group structure was not identified).
- `G_n'''` for `n=4..7`: order `2,16,128,1024`; abelian for
  `n≤7` with invariants `[2]`, `[2,2,4]`, `[4,4,8]`, `[8,8,16]`
  and `RankPGroup=3` for `n=5..7`. At `n=8`, `G_8'''` has order
  `8192` and nontrivial commutator `G_8^{(4)}` of order4.

The constant rank-3/Frattini behavior of the 2-group layers
(`St(1)_n`, `G_n'''`) and the linear-in-`n` order exponents resemble a
3-dimensional pro-2-adic/analytic profile; this is an observation, not
a proof, and does not by itself settle virtual freeness (free groups
also have rank-2 subgroups).

### Level action / non-level-transitivity

Orbit sizes at level 2 are `[3,6]` (`n=2`), immediately showing `G` is
not level-transitive (COMPUTATIONAL; stable for `n=2..5`).

---

## 2. Classification status

### Solvable vs non-solvable — OPEN

- Every finite quotient `G_n` is solvable (order `3·2^m`), so no finite
  quotient can witness non-solvability.
- `G^{(4)}≠1` gives `ell(G)≥5` (PROVED).
- The pattern `ell_n=2+⌊log₂ n⌋` through `n=8` predicts unbounded
  derived length `ell(G)=∞`, hence non-solvability, and exponential
  derived depth `delta(k)∼2^{k-1}`. It is only COMPUTATIONAL through
  `n=8`; no all-`n` proof was obtained. Conversely no finite-level
  stabilization or solvability proof exists.

### Virtually free vs non-virtually-free — OPEN

- No finite-index free subgroup was found, and no proof of absence.
- Simple obstructions tested:
  - `x^3` and `y^2` both have infinite order (A9) but their
    commutator is nontrivial already at level 3 (`ord [x^3,y^2] =
    2,4,8` at `n=3,4,5`), so they do not produce an obvious `Z^2`.
  - `G_n'''` has bounded generator rank 3 through `n=7`; high derived
    subgroups do not show unbounded generator count in the data, so
    the usual "finite-index subgroup needs unbounded generators" route
    has not produced a contradiction (and a virtually free group can
    have finite-rank free derived subgroups only for finite-index
    subgroups; higher derived subgroups need not be finite index).
  - Center computation at small levels was not obtained (attempt
    produced no output and was abandoned under the light budget; not a
    negative result).
- Thus virtual freeness remains **OPEN**.

### D'-NF threat — CONDITIONAL

`G` is non-level-transitive (level-2 orbits `[3,6]`), so it is
excluded from D'-NF-LT. For D'-NF-general, the threat requires:
(i) `G` non-solvable, (ii) `G` not virtually free, and (iii) the
logarithmic `ell_n` pattern all `n`. All three remain open; at present
`a2t_a15` is a conditional failure family only.

---

## 3. CSP, Basilica, optional a3

- **GS3 r=3:** only the level-4 finite containment
  `St(3)_4≤G_4''` is known; no structural proof of `St(3)≤G''`.
- **FG r=3 / Grigorchuk r=4:** OPEN; previous light attempts timed
  out.
- **Basilica WB-R:** `ell_{n+3}≥ell_n+2` remains GOAL; no new proof
  from `|B_n^{ab}|=2^n`.
- **Optional a3_cafed:** exact `|G_n|` formula and all-k `AB` order
  remain open auxiliary; A23 already proved infinity, `G''` abelian,
  `G'''=1`, `ell(G)=3`.

---

## 4. Adversarial audit

1. **`G^{(4)}≠1` is PROVED** from the exact level-8 quotient
   computation (`|G_8^{(4)}|=4`), since `π_8(G^{(4)})=G_8^{(4)}`.
   This is a genuine lower bound `ell(G)≥5`, not an extrapolation.
2. **All other `ell_n` patterns are COMPUTATIONAL through n=8.**
   Do not present `ell_n=2+⌊log₂ n⌋` or `delta(k)=2^{k-1}` as proved.
3. **Finite quotients are solvable.** Non-solvability of `G` cannot be
   inferred from any single `G_n`; the constant rank-3 data is
   suggestive, not a proof of either solvability or non-solvability.
4. **Virtual freeness is open.** No free subgroup or non-VF proof was
   obtained; commutator tests and rank data are only partial
   obstructions, and a center attempt produced no result (not a
   disproof of anything).
5. **D'-NF threat is conditional** and only for the general
   (non-level-transitive) variant, not D'-NF-LT.
6. **CPU light:** GAP permutations of degree `3^n≤6561` (levels up to
   8 for derived data; most checks levels ≤7); no heavy jobs remain.

---

## 5. Reproducibility pointers

- `scripts/routeA25_a2t_structure.py` ->
  `output/routeA25_structure.json`: finite-quotient orders/derived
  tables, level kernels, `St(1)` Frattini/abelianization data,
  `G_n'''` ranks, classification verdicts and D'-NF threat notes.
- Read-only sources: `output/routeA24_a2t_proof.json`,
  `output/routeA9_ra32_and_tame.json`,
  `results/atlas/automata2t_sweep.json`.
