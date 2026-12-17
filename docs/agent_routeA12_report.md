# Route A12 report: a2t_a15 invariant obstruction, a3_cafed relator search, CSP/Basilica checks (2026-12-17)

Scope: follow-up to Route A11:
(1) prove the all-k return-word root-permutation period for a2t_a15
via an orbit-specific transducer invariant/induction;
(2) resolve `a3_cafed8347d` (injectivity of `F->G`, extra relator,
lower bound, solvable/VF/infinite status);
(3) test r=4 Grigorchuk / r=3 GS3 / r=3 FG CSP containments at higher
finite quotients and attempt a Basilica WB-R recurrence.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; all computations light and
single-threaded.

New files:
- `scripts/routeA12_followup.py`
- `output/routeA12_followup.json`
- this report.

---

## 0. Summary

1. **a2t_a15 return words (COMPUTATIONAL / GOAL).**
   - The SLP computation (Route A11) was re-recorded: root
     permutations alternate between `(0,2,1)` and `(2,1,0)` through
     `k=16` (length `65536`), and an earlier exploratory SLP run
     matched through `k=24` (length `2^24`). No counterexample found.
   - Root portraits at depths 1-3 stabilize for `k>=2` (even) and
     `k>=3` (odd), but **depth-2 is not a closed finite invariant**:
     explicit short words `xxyyxy` and `yxyyxx` have the same depth-2
     root portrait, while their `F`-images have different depth-2 root
     portraits. This certifies the obstruction to a fixed-depth
     portrait-state proof; an orbit-specific induction on a richer
     transducer state remains GOAL.
2. **a3_cafed8347d (PROVED quotient; no short extra relator;
   classification OPEN).**
   - Exact identities prove `G` is a quotient of `F=C2*(C2 x C2)`.
   - Search over all 228 reduced normal-form words of `F` with total
     letter length `<=8` found **zero** words trivial in the level-8
     quotient (order 4096). This gives no short extra relator and
     supports (does not prove) injectivity `F->G`.
   - Finite-level orders `2,8,64,128,512,1024,2048,4096` (`n=1..8`,
     `2^{n+4}` for `n>=5`), `ell=1,2,2,3,3,3` through `n=6`; word
     `AB` has order 16 at `n=8` and grows slowly. Whether `G` is
     virtually free/non-solvable (`G=F`), an infinite solvable
     quotient, or a proper non-VF quotient remains OPEN.
3. **Small-r CSP (partially progressed; still OPEN).**
   - Previously proved exclusions: Grigorchuk `St(3) not<=K'` (so
     `r>=4`), GS3 `St(2) not<=G''` (`r>=3`), FG `St(2) not<=G''`
     (`r>=3`).
   - At higher levels, order comparisons do **not** exclude the next
     candidates:
     - GS3 at level 4: `|G_4''|=3^13=1,594,323` vs
       `|pi_4(St(3))|=3^12=531,441` (so order allows containment);
     - FG at level 4: `|G_4''|=3^22=31,381,059,609` vs
       `|pi_4(St(3))|=3^18=387,420,489` (order allows containment).
   - Direct pc containment tests using FR `EpimorphismPcGroup` and
     `LevelStabilizer` exceeded the strict light-budget timeout; no
     containment verdict is claimed. Grigorchuk r=4 needs `K_5'` vs
     `pi_5(St(4))` and was not completed.
   - No structural obstruction to finite `r` is known (RA34 only
     blocks infinite-abelianization groups like Basilica); explicit
     `St(r)<=K'` remains GOAL.
4. **Basilica WB-R (GOAL).** Exact derived series through level 6:
   - orders `2,8,64,4096,8388608,35184372088832`;
   - derived sizes as in table below; abelianization exponent is
     exactly `n` for `n=1..6` (`|B_n/B_n'|=2^n`);
   - `ell_n=1,2,2,3,4,4` for `n=1..6` (and `5,6` at `n=7,8`),
     satisfying `ell_{n+3}=ell_n+2` for `n=1..5`.
   The branching inclusion `(B_{n-1}')^2 <= B_n'` gives monotonicity
   only; no proof of `ell_{n+3}>=ell_n+2` from abelianization
   interactions is obtained.

---

## 1. a2t_a15 all-k invariant: evidence and obstruction

### SLP periodicity (COMPUTATIONAL)

For `w_0=y` and `w_{k+1}` the section return product around the
transposition root cycle, the SLP evaluation gives:
- root alternation `(0,2,1)` (even k) / `(2,1,0)` (odd k) for
  `k=0..16` (word length `2^16`), matching the earlier exploratory run
  to `k=24`;
- all roots are transpositions, so no counterexample to the all-k
  root-permutation lemma.

### No fixed-depth portrait invariant (COMPUTATIONAL obstruction)

Root of `F(w)` is a product of root permutations of the two first-level
sections of `w`; similarly depth `d` requires depth `d+1`. A concrete
failure of depth 2 is found:
- `word_a = xxyyxy`, `word_b = yxyyxx` have the **same depth-2 root
  portrait**;
- their `F`-images have **different depth-2 root portraits**.
Thus depth-2 portrait is not a well-defined state for the return map;
depth `d` never closes without an orbit-specific finer invariant. This
rules out the naive finite-depth-state proof strategy. An SLP-based
orbit invariant (e.g. a finite congruence on the generated SLP
subterms) remains **GOAL**.

---

## 2. a3_cafed8347d: relator search and status

### Established facts

- **PROVED:** exact finite-state identities
  `A^2=B^2=C^2=(BC)^2=1`, hence `G` is a quotient of
  `F=C_2*(C_2 x C_2)` (virtually free).
- **COMPUTATIONAL:** finite-level data:
  - orders `2,8,64,128,512,1024,2048,4096` (`n=1..8`; `2^{n+4}`
    for `n=5..8`);
  - derived lengths `1,2,2,3,3,3` through `n=6`;
  - `AB` order sequence `2,4,4,8,8,8,8,16` (`n=1..8`).
- **COMPUTATIONAL relator search:** all 228 reduced normal-form words
  of `F` of total letter length `<=8` (alternating `A` and
  `B,C,BC` syllables) were evaluated in the level-8 quotient (order
  4096); **zero** are trivial there. Hence no extra relator of letter
  length `<=8` is detected at level 8. (If an extra relator of length
  <=8 existed in `G`, it would be trivial in every level quotient in
  particular level 8, so the test is a valid exclusion for short
  relators.)

### Interpretation and open possibilities

- If the map `F->G` is injective, `G=F` is non-solvable and virtually
  free (since `F=C2*(C2 x C2)` is a free product of finite groups);
  its derived length could then eventually grow (currently bounded at
  3 through level 6, but that does not contradict eventual growth).
- If the kernel is nontrivial, `G` could be an infinite solvable
  quotient of derived length 3 (consistent with `ell=3` through
  `n=6`) or another non-VF quotient.
- Deciding injectivity would require either a proof via the action
  (ping-pong/free-product normal form) or an extra relator at length
  >=9, or a lower bound on `|G_n|` matching a presentation quotient of
  `F`. All remain **GOAL**.

---

## 3. CSP at higher finite quotients and Basilica WB-R

### CSP order checks (PROVED arithmetic; containment OPEN)

Using exact pc level quotient derived orders (FR package):
- **GS3 level 4** (`|G_4|=3^19`):
  `|G_4'|=3^17`, `|G_4''|=3^13=1,594,323`;
  `|pi_4(St(3))|=|G_4|/|G_3|=3^{19}/3^7=3^12=531,441`.
  Since `3^13 > 3^12`, order does not exclude `St(3)<=G_4''`.
- **Fabrykowski-Gupta level 4** (`|G_4|=3^28`):
  `|G_4'|=3^26=2,541,865,828,329`, exact
  `|G_4''|=3^22=31,381,059,609`;
  `|pi_4(St(3))|=3^{28}/3^{10}=3^18=387,420,489`.
  Since `3^22 > 3^18`, order does not exclude `St(3)<=G_4''`.
- **Grigorchuk r=4:** would need `K_5'` vs `pi_5(St(4))`
  (`|pi_5(St(4))|=|G_5|/|G_4|=2^{22}/2^{12}=2^{10}=1024`); not
  computed under the light budget (level-5 permutation derived
  subgroup exceeded timeout).

Direct pc containment tests via `EpimorphismPcGroup` and
`LevelStabilizer` timed out at 15 seconds; no verdict on
`St(3)<=G_4''` (GS3/FG) or `St(4)<=K'` (Grigorchuk) is claimed.
RA34 still obstructs only infinite-abelianization groups; for
Grigorchuk/GS3/FG the only known statement is the finite-level lower
bound `r>=4` / `r>=3` and the open CSP obligation.

### Basilica derived series and abelianization (COMPUTATIONAL)

Exact pc derived series through level 6:
| n | `|B_n|` | derived series sizes | `ell_n` | `log2|B_n/B_n'|` |
|---|---|---|---|---|
| 1 | 2 | 2,1 | 1 | 1 |
| 2 | 8 | 8,2,1 | 2 | 2 |
| 3 | 64 | 64,8,1 | 2 | 3 |
| 4 | 4096 | 4096,256,16,1 | 3 | 4 |
| 5 | 8388608 | 8388608,262144,4096,4,1 | 4 | 5 |
| 6 | 35184372088832 | 35184372088832,549755813888,4294967296,262144,1 | 4 | 6 |

Thus `|B_n/B_n'|=2^n` exactly for `n=1..6`; `ell_n=1,2,2,3,4,4`
(`n=1..6`) and `ell_7=5, ell_8=6` from Route A8, matching
`ell_{n+3}=ell_n+2` for `n=1..5`.
The working hypothesis **WB-R** is `ell_{n+3}>=ell_n+2` for all `n`,
which would give linear `delta` and D'-NF. Proof status: **GOAL**.
The branching inclusion `(B_{n-1}')^2<=B_n'` is monotone in `ell` and
does not force a rate; what is missing is a quantitative
commutator/abelianization interaction (the growth `|B_n^{ab}|=2^n`
alone has not been converted into a derived-depth increment).

---

## 4. Adversarial audit

1. **No all-k proof of a2t_a15 root period.** SLP periodicity through
   `k=16`/`24` is strong computational evidence only. The depth-2
   collision proves not just lack of proof but that depth-2 portraits
   cannot serve as the finite invariant; depth `d` is shifted up under
   `F`.
2. **a3_cafed relator search is limited.** Only reduced words of
   total letter length `<=8` were checked, and only at level 8. Zero
   hits support injectivity but do not establish it; long relators
   and higher-level relations remain possible.
3. **Do not infer solvability from `ell=3` through n=6.** A virtually
   free non-solvable quotient could have low derived lengths at small
   levels; conversely the growth at higher levels might stabilize or
   continue. Infinite/solvable/VF status is genuinely open.
4. **CSP order checks are not containments.** `|G4''|>|St3|` does not
   test subgroup inclusion; the timed-out pc computation is not a
   negative result. The proved statements remain `r>=4` (Grigorchuk)
   and `r>=3` (GS3/FG).
5. **Basilica WB-R remains hypothetical.** The recurrence matches
   `n<=5` only; the abelianization `2^n` pattern through `n=6` is
   finite-level data. The branching inclusion alone gives no rate.
6. **CPU constraint.** The timed-out containment call was restricted
   to 15 seconds single-threaded and terminated; no heavy background
   jobs remain.

---

## 5. Reproducibility pointers

- `scripts/routeA12_followup.py` ->
  `output/routeA12_followup.json`: a2t_a15 previous SLP evidence and
  depth-2 collision (`xxyyxy` vs `yxyyxx`); a3_cafed reduced-word
  relator search (228 words, 0 level-8 hits); CSP higher-level order
  checks; Basilica derived-series table and WB-R status.
- Exact GAP pc data for GS3/FG level 4 and Basilica levels 1-6 were
  produced by short single-threaded FR `SelfSimilarLevelQuotient`
  runs; the timed-out containment attempt is not used.
- Read-only inputs: `output/routeA11_tame_proofs.json`,
  `results/atlas/automata2t_sweep.json`,
  `results/atlas/automata3_sweep.json`,
  `results/atlas/automata_3_3_sweep.json`.
