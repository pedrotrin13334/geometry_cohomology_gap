# Route A16 report: a3_cafed reduced-P search to syllable 10; a2t_a15 transducer hierarchy; CSP/Basilica status (2026-12-17)

Scope: follow-up to Route A15:
(1) a3_cafed8347d: extend reduced-P search to syllable length >=9,
look for structured relators, and assess whether `ell_n=3` all `n` /
what quotient of `P` is `G`;
(2) a2t_a15: prove `Q_fixed(w_k)=0` all k or find a counterexample;
(3) structural CSP for GS3/FG/Grigorchuk and Basilica WB-R.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded
computations.

New files:
- `scripts/routeA16_followup.py`
- `output/routeA16_followup.json`
- this report.

---

## 0. Summary

1. **a3_cafed8347d (COMPUTATIONAL / GOAL).**
   - Extended the reduced normal-form search in the amalgam
     `P=D_8 *_{C_2} (C_2 x C_2)` from syllable length 8 to 10:
     1210 candidates evaluated in the level-8 quotient; still exactly
     the same two length-20 hits `(ABCAB)^4` and `(BABCA)^4`, both
     already certified as exact identities in `G` (A15). No new
     relator of syllable length `<=10` / letter length `<=32` beyond
     those is found.
   - The quotient `P2=P/<(ABCAB)^4>` has presentation
     `<A,B,C | A^2,B^2,C^2,(BC)^2,(ABC)^4,(ABCAB)^4>`; a short GAP
     `Size`/`StructureDescription` attempt timed out (no
     finiteness/infiniteness verdict). `G` is a proper quotient of
     `P` (and of `P2` if `P2` is infinite or larger).
   - Exact levels 7 and 8 of `G`: orders 2048/4096, derived series
     `[2048,256,16,1]`, `[4096,512,32,1]`, so `ell=3` through `n=8`.
     Whether `ell_n=3` for all `n` (infinite solvable length-3
     quotient) or `ell` eventually grows remains **GOAL**.
2. **a2t_a15 (COMPUTATIONAL / GOAL).**
   - The exact 3-state suffix formula for `Q_fixed` remains verified
     through `k=7` (`Q_fixed=0` for `k>=1`, formula matches direct
     section parities). No all-k proof or counterexample.
   - The natural transducer hierarchy is explicit: `D(w)` lives on
     3 states, evaluating it on sections needs a 9-state composite
     `(section-input, suffix-state)`, then 27 states, etc.; no
     fixed-size finite closure is known. Combined with the A12/A13
     portrait/local-type conflicts, the all-k induction remains open.
3. **CSP / Basilica (unchanged).** GS3 r=3 level-4 finite-quotient
   containment still true but no structural lift; FG r=3 and
   Grigorchuk r=4 remain open after light timeouts; Basilica WB-R
   (`ell_{n+3}>=ell_n+2`) remains unproved.

---

## 1. a3_cafed8347d: P-word search and quotient status

### Reduced-P search to syllable 10 — COMPUTATIONAL

Recall `P = D8 *_C2 (C2 x C2)` with `h=BC`; `D8=<A,h | A^2=h^2=(Ah)^4>`
and `Q2=<B,h | B^2=h^2=[B,h]>`. Cosets:
- `D8/C2` has 4 cosets; 3 nonidentity representatives (rescaled to
  shortest words in `A,B,C`: `A`, `ABCA`, `ABCABCA`);
- `Q2/C2` has 2 cosets; the nonidentity one is represented by `B`.

Reduced normal forms alternate these nonidentity cosets. Enumerating
all alternating syllable sequences of length `<=10` gave 1210
candidates (letter length up to ~32). Evaluating in the level-8
quotient of `G` (order 4096), and restricting to letter length `>=13`:
- 2 hits, both length 20:
  `(ABCAB)^4` and its conjugate/cyclic variant `(BABCA)^4`;
- 0 new hits beyond length 20.

Together with A15's exact BFS certificate (31 states each), `G`
satisfies `(ABCAB)^4=1` and is a strict quotient of `P`. No further
relator of this reduced range is detected.

### Quotient status

- Known exact relators of `G`: `(ABC)^4=1`, `(ABCAB)^4=1` (and
  conjugates), in addition to `A^2=B^2=C^2=(BC)^2=1`.
- Presentation `P2=<A,B,C | A^2,B^2,C^2,(BC)^2,(ABC)^4,(ABCAB)^4>`
  was passed to GAP `Size`/`StructureDescription` with an 8s light
  timeout; it did not return (no verdict on finiteness or order).
- Finite-level data: orders `2,8,64,128,512,1024,2048,4096` (`n=1..8`;
  `2^{n+4}` for `n=5..8`); `ell=1,2,2,3,3,3,3,3` through `n=8`.
- A solvable length-3 infinite quotient remains natural, but no proof
  of `G'''=1` in the infinite group or of `ell_n=3` all `n` is
  obtained; no proof of infiniteness for all `n` either (level orders
  could theoretically stabilize at a larger finite group). Further
  quotient structure (virtually free quotient, finite quotient,
  additional relators of syllable `>=11`) remains **GOAL**.

---

## 2. a2t_a15: Q_fixed and transducer hierarchy

### Exact 3-state suffix formula (PROVED)

For a word `w` and letter `f`,
\[
Q_f(w)=\#y(w)+\#\{j:r_j(f)=2\}\pmod2,
\]
where `r_j` is the root permutation of the suffix after position `j`.
This is a 3-state automaton on `r_j(f) in {0,1,2}`.

### Computed values — COMPUTATIONAL

Through `k=7` (from Route A15):
- the formula matches direct section y-counts in all rows;
- `Q_fixed(w_k)=0` for `k=1..7` (base `k=0` has `Q_fixed=1`);
- all root permutations are odd transpositions.

### Transducer hierarchy obstruction

To evaluate `D(Sec_q(w))` (where `D(w)` is the 3-state suffix
transformation) one must scan `w` while tracking both:
- the section input letter `b in {0,1,2}` (updated by root
  permutations of letters of `w`), and
- the suffix-automaton state `a in {0,1,2}` fed by the section output
  letters.
This is a 9-state transformation `E(w)`. Evaluating `E(Sec_q(w))`
requires the next level (27 states), and so on. The return recursion
`w_{k+1}=Sec_q(w_k) Sec_p(w_k)` therefore increases the required
transducer state depth by one per iteration; no fixed finite closure
is known. Combined with the A12 depth-2 portrait collision and A13
local-type conflicts, the all-k proof of `Q_fixed=0` remains
**GOAL / COMPUTATIONAL**; no counterexample exists through `k=7` (and
SLP root oddness through `k=16/24`).

---

## 3. CSP and Basilica status

- **GS3 r=3:** level-4 finite-quotient containment `St(3)_4<=G_4''`
  is true (sizes `3^12 <= 3^13`); structural lift to the infinite
  group is not proved. Regular branching over `G'`/`G''` gives
  branching inclusions, not level-stabilizer containment.
- **FG r=3:** order permits containment; light pc containment tests
  timed out; OPEN.
- **Grigorchuk r=4:** `K_5'` vs `pi_5(St(4))` (`2^{10}`) not
  computed; OPEN.
- **Basilica:** `|B_n^{ab}|=2^n` (`n=1..6`), `e_n=log2|B_n'|` excess
  `e_n-2e_{n-1}=1,2,2,3` (`n=3..6`), `ell_{n+3}=ell_n+2` (`n=1..5`).
  WB-R remains **GOAL**; branching inclusion alone gives no rate.

---

## 4. Adversarial audit

1. **Reduced-P search is partial.** Only alternating normal-form words
   of syllable length `<=10` were evaluated; longer syllables and
   non-reduced presentations could reveal more relators. The two
   length-20 hits are exact, not finite-level artifacts.
2. **`P2` is not classified.** The GAP `Size` timeout is not a
   finiteness or infiniteness result; `G` remains a quotient of `P2`
   with at most the listed exact relators.
3. **`ell=3` through level 8 does not prove solvability.** Bounded
   `ell` at finitely many levels is compatible with eventual growth.
4. **a2t_a15 transducer hierarchy:** 3-state formula is exact but not
   closed under sectioning; values `Q_fixed=0` through `k=7` are
   finite-level evidence only.
5. **CSP/Basilica** statuses are unchanged; timeouts are not negative
   results; WB-R is unproved.
6. **CPU light:** all computations single-threaded and bounded; the
   GAP `P2` order check and earlier pc checks used short timeouts and
   are not used as verdicts.

---

## 5. Reproducibility pointers

- `scripts/routeA16_followup.py` ->
  `output/routeA16_followup.json`: reduced-P search syllable `<=10`
  (1210 candidates, same 2 length-20 hits, 0 new), level data and
  quotient status, Q_fixed/transducer hierarchy summary, CSP/Basilica
  statuses.
- Read-only inputs: `output/routeA15_followup.json`,
  `results/atlas/automata3_sweep.json`,
  `results/atlas/automata2t_sweep.json`.
