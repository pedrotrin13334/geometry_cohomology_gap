# Route A13 report: a2t_a15 parity/transducer obstruction, a3_cafed length-10 search, CSP r=3/r=4 checks (2026-12-17)

Scope: follow-up to Route A12:
(1) a2t_a15 all-k root invariant via orbit-specific SLP/transducer
congruence;
(2) a3_cafed8347d longer/structured relator search / injectivity;
(3) CSP at r=4 Grigorchuk and r=3 GS3/FG, and Basilica WB-R.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; all computations light and
single-threaded.

New files:
- `scripts/routeA13_followup.py`
- `output/routeA13_followup.json`
- this report.

---

## 0. Summary

1. **a2t_a15 (COMPUTATIONAL / GOAL).**
   - SLP period-2 root alternation remains verified through `k=16`
     (and `k=24` exploratory); no counterexample.
   - New **PROVED parity conservation law** for any word `w` in the
     a2t_a15 automaton:
     \[
     \sum_{a\in\{0,1,2\}}\#y(\operatorname{Sec}_a(w))
     \equiv \#x(w)\pmod 2.
     \]
     For `|w|` even (`w_k`, `k>=1`), `#x(w) ≡ #y(w)`, so
     `#y(w_{k+1}) ≡ #y(w_k) + #y(Sec_fixed(w_k)) (mod 2)`.
     Computed root signs and section parities through `k=6` are all
     odd (`root_sign=1`), matching the transposition root; the
     fixed-letter section parity is even for `k>=1`. A proof that the
     fixed-letter section parity stays even is missing.
   - **Obstruction:** the local position type
     `(letter state, suffix root permutation, k parity)` is not closed:
     23 observed types and 11 conflicts in the transition to
     `w_{k+1}`. Together with the A12 depth-2 portrait collision, no
     finite-depth or local-state closure is available; the all-k proof
     remains GOAL.
2. **a3_cafed8347d (COMPUTATIONAL search; classification OPEN).**
   - Extended reduced normal-form search of `F=C2*(C2 x C2)` to total
     letter length `<=10`: 605 candidates, **0** identity hits in the
     level-8 quotient (previous length `<=8`: 228 candidates, 0 hits).
     No short extra relator is detected.
   - This supports (does not prove) injectivity `F->G`. If injective,
     `G=F` is virtually free non-solvable (thus excluded from D'-NF);
     if not, `G` might be an infinite solvable length-3 quotient (data
     `ell=3` through `n=6`). Status stays OPEN.
3. **CSP r=3/r=4 (PARTIAL COMPUTATIONAL).**
   - **GS3 r=3 passes the level-4 finite-quotient containment:**
     `|G_4''|=3^13=1,594,323`, `|pi_4(St(3))|=3^12=531,441`, and
     `St(3)_4 <= G_4''` is **true** (short pc computation). This is a
     necessary level-4 test only; it does not prove
     `St_G(3)<=G''` in the infinite group (deeper levels / structural
     proof still needed).
   - **FG r=3:** order allows containment
     (`|G_4''|=3^22 > 3^18=|pi_4 St3|`), but the direct pc containment
     call timed out at 8s; OPEN.
   - **Grigorchuk r=4:** requires `K_5'` vs `pi_5(St(4))` (order
     `2^{10}=1024`); not computed under the light budget; OPEN.
   - Previously proved exclusions remain: Grigorchuk `r>=4`, GS3
     `r>=3`, FG `r>=3`.
4. **Basilica (GOAL).** The exact derived-series table through level
   6 and `|B_n/B_n'|=2^n` (`n=1..6`) are recorded; `ell=1,2,2,3,4,4`
   matches `ell_{n+3}=ell_n+2` for `n=1..5`. The branching inclusion
   `(B_{n-1}')^2<=B_n'` is only monotone; no proof of WB-R from
   `|B_n^{ab}|=2^n` is obtained.

---

## 1. a2t_a15 all-k invariant: parity law and closure obstruction

### Parity conservation law — PROVED

For any word `w` in the a2t_a15 Mealy automaton (states `x`, `y`),
consider the three first-level sections `Sec_a(w)`, `a=0,1,2`. When
scanning positions, the input letter to the section of a fixed letter
runs bijectively through `{0,1,2}`. The single-state section y-counts
are:
- state `x` has sections `(x,x,y)`: total y-count over inputs `=1`;
- state `y` has sections `(y,y,x)`: total y-count over inputs `=2`.

Therefore `sum_a #y(Sec_a(w)) ≡ #x(w) (mod 2)`. QED.
For `w=w_k` (`k>=1`, `|w_k|=2^k` even) this is
`sum_a Q_a(w_k) ≡ #x(w_k) ≡ #y(w_k) (mod 2)`, where `Q_a` is the
parity of the y-count of `Sec_a(w_k)` (also the sign of its root
permutation). Since `w_{k+1}=Sec_q(w_k) Sec_p(w_k)` for the two
transposition-cycle letters `p,q`,
\[
\#y(w_{k+1}) \equiv Q_p(w_k)+Q_q(w_k)
\equiv \#y(w_k)+Q_{\text{fixed}}(w_k)\pmod2.
\]
Thus odd parity of `#y(w_k)` (hence nontrivial root permutation, which
would prove RA37 and infiniteness of `a2t_a15`) follows by induction
as soon as `Q_fixed(w_k)=0` for all `k`.

### Computed parities (`k=0..6`) — COMPUTATIONAL

| k | root sign | `#y mod 2` | section y-counts mod2 `(0,1,2)` | fixed section parity |
|---|---|---|---|---|
| 0 | 1 | 1 | (1,1,0) | letter0: 1 |
| 1 | 1 | 1 | (1,0,0) | letter1: 0 |
| 2 | 1 | 1 | (0,0,1) | letter0: 0 |
| 3 | 1 | 1 | (1,0,0) | letter1: 0 |
| 4 | 1 | 1 | (0,0,1) | letter0: 0 |
| 5 | 1 | 1 | (1,0,0) | letter1: 0 |
| 6 | 1 | 1 | (0,0,1) | letter0: 0 |

All roots are odd (transpositions), matching the SLP period-2 result
(through `k=24`). The fixed-letter section parity is 0 for all `k>=1`;
proving it stays 0 would complete the all-k argument, but no closed
invariant is known.

### Closure obstructions — COMPUTATIONAL

- **Depth-2 portrait collision (A12):** `xxyyxy` and `yxyyxx` have the
  same depth-2 root portrait but different depth-2 `F`-portraits.
- **Depth-3 parity portrait fails too:** the parity-only portrait is
  also not a function of the previous parity portrait (4 conflicts at
  depth 3 on words of length `<=6`).
- **Local position type fails:** annotate a letter position by
  `(letter state, suffix root permutation, k parity)` (48 possible
  values). Across `k=0..5`, 23 types occur, with **11 transition
  conflicts** (same type giving different child types in `U` and `V`).
  Thus the desired finite-state closure needs more context; no
  candidate finite invariant is proved.

Status: all-k root-permutation lemma remains **GOAL/COMPUTATIONAL**.

---

## 2. a3_cafed8347d: extended relator search

### Facts retained

- **PROVED:** `A^2=B^2=C^2=(BC)^2=1`, so `G` is a quotient of
  `F=C2*(C2 x C2)`.
- **COMPUTATIONAL:** finite-level orders
  `2,8,64,128,512,1024,2048,4096` (`n=1..8`, `2^{n+4}` for
  `n>=5`); `ell=1,2,2,3,3,3` through `n=6`.

### New search — COMPUTATIONAL

Enumerated all reduced normal-form words of `F` with alternating `A`
and `{B,C,BC}` syllables and total letter length `<=10`:
- 605 candidates;
- evaluated in the level-8 quotient (order 4096);
- **0 identity hits**.

Combined with Route A12 (228 candidates for length `<=8`, 0 hits),
there is no detected extra relator of length `<=10`. This is consistent
with injectivity `F->G`, but does not prove it.

### Status

- If injective: `G=F` is virtually free non-solvable (since
  `C2*(C2 x C2)` is a free product of finite groups containing a free
  subgroup of finite index), hence excluded from D'-NF.
- If non-injective: `G` is a proper quotient; the level-6 data
  `ell=3` are consistent with an infinite solvable length-3 quotient
  (e.g. a nilpotent/metabelian-by-finite model), but no extra relator
  is known.
- Remaining proof routes (**GOAL**): find a relator of length `>=11`
  or structural family; prove a ping-pong/free-product normal-form
  action for `F` on the tree; or prove a level-7/8 derived-length
  jump (which would rule out solvable length 3).

---

## 3. CSP checks at next candidates r=3 / r=4

### GS3 r=3 at level 4 — COMPUTATIONAL (finite quotient, passes)

Short GAP pc computation:
- `|G_4|=3^19=1,162,261,467`;
- `|G_4''|=3^13=1,594,323`;
- `|pi_4(St(3))|=|G_4|/|G_3|=3^{19}/3^7=3^12=531,441`;
- `IsSubgroup(G_4'', pi_4(St(3))) = true`.

Thus the level-4 finite quotient is consistent with `St(3)<=G''`.
This is **not** a proof of the infinite-group containment: the image of
`St_G(3)` in `G_4` could lie in `G_4''` while `St_G(3)` is not in
`G''` (its elements could differ from `G''` by deeper level kernel).
A structural proof or all-level check is still required.

### FG r=3 at level 4 — OPEN (timeout)

`|G_4|=3^28`, `|G_4''|=3^22=31,381,059,609`,
`|pi_4(St(3))|=3^18=387,420,489`. Order allows containment; the direct
pc `LevelStabilizer` containment computation exceeded the 8s
light-budget timeout. No verdict.

### Grigorchuk r=4 at level 5 — OPEN (not computed)

Would need `K_5'` versus `pi_5(St(4))` of order
`|G_5|/|G_4|=2^{22}/2^{12}=2^{10}=1024`. Computing `K_5'` and the
stabilizer image in the level-5 pc quotient exceeded light budget in
the combined test. No verdict; previously proved exclusions:
`r>=4` (Grigorchuk), `r>=3` (GS3/FG).

---

## 4. Basilica WB-R status

Exact pc derived series (levels 1-6):
- orders `2, 8, 64, 4096, 8388608, 35184372088832`;
- derived series sizes:
  `[2,1]`, `[8,2,1]`, `[64,8,1]`, `[4096,256,16,1]`,
  `[8388608,262144,4096,4,1]`,
  `[35184372088832,549755813888,4294967296,262144,1]`;
- `log2|B_n/B_n'| = n` for `n=1..6`;
- `ell=1,2,2,3,4,4` for `n=1..6` (and `5,6` at `n=7,8`),
  satisfying `ell_{n+3}=ell_n+2` for `n=1..5`.

The inclusion `(B_{n-1}')^2 <= B_n'` (from weak regular branching over
`B'`) implies order growth of each fixed derived layer but is monotone
in `ell`; it does not force a rate. The growth `|B_n^{ab}|=2^n` has
not been converted into a derived-depth increment. WB-R remains
**GOAL**.

---

## 5. Adversarial audit

1. **a2t_a15 parity law is not enough.** It reduces the all-k root
   parity to `Q_fixed(w_k)=0`, observed for `k<=6` but unproved; the
   depth-2 portrait collision and local-type conflicts rule out the
   natural finite-state closures.
2. **a3_cafed search is only length<=10 at level 8.** Zero hits
   support injectivity; they do not prove it (long relators remain
   possible, and level-8 invisibility of a relator would imply the
   relator is in the level-8 kernel, not that it is absent).
3. **GS3 r=3 level-4 containment is finite-level only.** It is a
   necessary condition, not the infinite CSP; do not upgrade it to
   PROVED CSP. FG/Grigorchuk timeouts are not negative results.
4. **Basilica WB-R** remains unproved; `|B_n^{ab}|=2^n` through `n=6`
   is finite-level data and the branching inclusion alone gives no
   rate.
5. **CPU light:** all computations were single-threaded and bounded;
   timed-out pc calls were short (8-15s) and are not used as results.

---

## 6. Reproducibility pointers

- `scripts/routeA13_followup.py` ->
  `output/routeA13_followup.json`: parity table and conservation law
  check, local-type conflict counts, a3_cafed length-10 search
  (605 candidates, 0 hits), CSP r=3/r=4 status, Basilica status.
- Short GAP pc computations used FR `EpimorphismPcGroup` and
  `LevelStabilizer` (GS3 level-4 result `contained=true`); FG r=3 and
  Grigorchuk r=4 attempts timed out under strict light budget.
- Read-only sources: `output/routeA11_tame_proofs.json`,
  `output/routeA12_followup.json`,
  `results/atlas/automata2t_sweep.json`,
  `results/atlas/automata3_sweep.json`,
  `results/atlas/automata_3_3_sweep.json`.
