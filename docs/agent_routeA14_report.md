# Route A14 report: a2t_a15 Q_fixed reduction, a3_cafed extra relator, CSP/Basilica updates (2026-12-17)

Scope: follow-up to Route A13:
(1) a2t_a15: prove `Q_fixed(w_k)=0` or find counterexample; refine
local-type obstruction;
(2) a3_cafed: longer/structured relators or injectivity of
`F=C2*(C2xC2)->G`;
(3) CSP: structural/lightweight checks for GS3/FG/Grigorchuk;
(4) Basilica WB-R via abelianization/commutator interaction.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded
computations.

New files:
- `scripts/routeA14_followup.py`
- `output/routeA14_followup.json`
- this report.

---

## 0. Summary

1. **a2t_a15 (COMPUTATIONAL / GOAL).**
   - **PROVED reduction:** the fixed-letter section parity satisfies
     \[
     Q_{\text{fixed}}(w) \equiv \#y(w) + \#\{j : r_j(f)=2\}\pmod 2,
     \]
     where `r_j` is the root permutation of the suffix after position
     `j` and `f` is the fixed letter of the root transposition. This is
     a 3-state suffix automaton (only the image `r_j(f) in {0,1,2}` is
     needed).
   - Computed through `k=7`: `Q_fixed(w_k)=0` for all `k=1..7`, and
     the formula matches `Q_fixed` computed directly from the sections.
     A proof for all `k` is still missing; no richer finite invariant
     closes (full suffix-root local type already had 11 conflicts in
     A13).
2. **a3_cafed8347d (PROVED non-injectivity).**
   - Extended the reduced-`F` search to total letter length `<=12`:
     1592 candidates; 4 hits in the level-8 quotient, and **all four
     are exact identities in the infinite group** (exact section-word
     BFS, 13 states each):
     - `(ABC)^4 = 1` (letters `012012012012`);
     - `BABCABCABCAC = 1` (`101201201202`);
     - `CABCABCABCAB = 1` (`201201201201`);
     - `BCABCABCABCA = 1` (`120120120120`).
   - Therefore the map `F=C2*(C2xC2) -> G` is **NOT injective**
     (PROVED). `G` is a proper quotient of `F`; the earlier injectivity
     hypothesis and any ping-pong proof for `F` are ruled out.
   - Status of `G`: infinite not proved for all levels (level orders
     `2^{n+4}` for `n=5..8` observed, growing), `ell=3` through
     `n=6`; whether `G` is infinite solvable length 3 or a non-solvable
     quotient (e.g. virtually free) remains **GOAL**. The extra
     relators beyond length 12 are unknown.
3. **CSP (PARTIAL, unchanged verdicts).**
   - GS3 r=3 passed the level-4 finite-quotient containment
     (`St(3)_4 <= G_4''`, true); no structural lift to infinite `G`
     is obtained.
   - FG r=3 and Grigorchuk r=4 remain OPEN (light-budget timeouts).
     A faster quotient-map approach (building `Q_n -> Q_{n-1}` from
     `PreImagesRepresentative`) also timed out on GS3, so no new
     verdict.
4. **Basilica WB-R (GOAL).** From the Route A13 derived sizes,
   `e_n=log2|B_n'|` satisfies `e_n - 2e_{n-1}=1,2,2,3` for `n=3..6`
   (matching `ceil((n-1)/2)` for `n=2..6`); `|B_n^{ab}|=2^n`
   (`n=1..6`) and `ell_{n+3}=ell_n+2` (`n=1..5`). No proof from the
   branching inclusion plus abelianization is obtained.

---

## 1. a2t_a15: Q_fixed and the 3-state suffix automaton

### Reduction — PROVED

For a word `w=l_1...l_L`, let `r_j` be the root permutation of the
suffix `l_{j+1}...l_L` (`r_{L-1}=id`). The section of `w` at letter
`a` has at position `j` the state `l_j|_{r_j(a)}`. In the a2t_a15
automaton the section-state transition depends only on whether
`r_j(a)=2` (since state `x` has sections `(x,x,y)` and state `y` has
`(y,y,x)`): a state flips `x<->y` exactly when the input letter is 2.
Hence for a fixed letter `f`:
\[
Q_f(w):=\#y(\operatorname{Sec}_f(w))
\equiv \#y(w)+\#\{j: r_j(f)=2\}\pmod2.
\]
The `r_j(f)` values are tracked by a 3-state automaton scanning `w`
from right to left: state `r_j(f) in {0,1,2}`, update
`r_{j-1}(f)=sigma_{l_j}(r_j(f))`, output `[r_j(f)=2]`. QED.

Combined with the A13 parity conservation law, `Q_fixed(w_k)=0` would
prove `#y(w_{k+1})≡#y(w_k)`, hence by induction all `#y(w_k)` odd and
all `w_k` have nontrivial (odd) root permutation.

### Computation `k=0..7` — COMPUTATIONAL

For `k=0..7`, the direct `Q_fixed` and the 3-state formula match
exactly, and `Q_fixed(w_k)=0` for every `k=1..7` (base `k=0` has
`Q_fixed=1` but the recursion starts at `k=0 -> 1`). All root signs
are odd. No counterexample to `Q_fixed=0`.

### Obstruction status

- Full suffix-root type `(letter, r_j, parity)` has 11 transition
  conflicts (A13).
- The 3-state suffix formula is exact but to iterate it on `w_{k+1}`
  one needs the suffix images of `w_k` at two levels deep; no finite
  closure of this 3-state automaton under the return-word recursion is
  established.
- All-k proof remains **GOAL**; computational evidence supports
  `Q_fixed(w_k)=0`.

---

## 2. a3_cafed8347d: new exact relators, non-injectivity

### Relator search length 12 — PROVED non-injectivity

Enumerated all reduced normal-form words of `F=C2*(C2 x C2)` with
alternating `A` and `{B,C,BC}` syllables, total letter length `<=12`:
- 1592 candidates;
- evaluated in the level-8 quotient (order 4096): 4 identity hits;
- each hit was then tested in the infinite group by the exact
  section-word BFS (terminating, 13 reachable states each); all four
  are exact identities:
  1. `(ABC)^4 = 1`, letter word `0 1 2 0 1 2 0 1 2 0 1 2`;
  2. `B A B C A B C A B C A C = 1`,
     `1 0 1 2 0 1 2 0 1 2 0 2`;
  3. `C A B C A B C A B C A B = 1`,
     `2 0 1 2 0 1 2 0 1 2 0 1`;
  4. `B C A B C A B C A B C A = 1`,
     `1 2 0 1 2 0 1 2 0 1 2 0`.

Hits 3 and 4 are conjugates of `(ABC)^4` by `C` and `B`; the four are
in the normal closure of `(ABC)^4`. In particular,
\[
\ker(F\to G)\ne 1,
\]
so `G` is a **proper quotient** of `F=C2*(C2 x C2)`. Any proof of
injectivity or ping-pong freeness for `F` is therefore refuted; the
true kernel contains at least the normal closure of `(ABC)^4`.

### What this does not settle

- The presentation `P=<A,B,C | A^2,B^2,C^2,(BC)^2,(ABC)^4>` admits an
  infinite dihedral quotient (A->reflection t, B=C->reflection s;
  then `ABC->t s s=t`, order2, and `<t,s>=D_infty`), so `P` is
  infinite. But `G` is a quotient of `P`, not conversely; this does
  not prove `G` infinite.
- Finite-level orders `2,8,64,128,512,1024,2048,4096` (`n=1..8`,
  `2^{n+4}` for `n=5..8`) and `ell=1,2,2,3,3,3` through `n=6` leave
  three possibilities:
  - `G` infinite non-solvable quotient (possibly virtually free or
    not; further relators of length >=13 unknown);
  - `G` infinite solvable quotient of derived length 3 (consistent
    with `ell=3` through `n=6`),
  - `G` finite (level orders grew through `n=8`, but no all-`n`
    growth proof).
- Next steps: extend exact relator search (length 13-16 or structured
  families), test whether `P` itself is virtually free and whether
  `G=P`; compute level-9 order / derived length.

---

## 3. CSP checks

- **GS3 r=3 level 4:** `St(3)_4 <= G_4''` (true; sizes `3^12` and
  `3^13`). This is a finite-quotient necessary condition only. The
  structural lift to `St_G(3)<=G''` was not obtained: branching over
  `G'` and `G''` gives branching inclusions but no level-stabilizer
  containment; a genuine all-level/GS3-CSP argument is required.
- **FG r=3:** order allows containment; direct `LevelStabilizer`
  pc test timed out at 8s; a quotient-map approach using
  `PreImagesRepresentative` on FR epimorphisms also timed out (tested
  on GS3; FR preimage evaluation is the bottleneck). OPEN.
- **Grigorchuk r=4:** `K_5'` vs `pi_5(St(4))` (order `2^{10}=1024`)
  remains uncomputed under light budget. OPEN.
- Previously proved exclusions: `r>=4` Grigorchuk, `r>=3` GS3/FG.

---

## 4. Basilica WB-R status

Route A13 exact derived sizes yield `e_n=log2|B_n'|`:
- `e_2=1, e_3=3, e_4=8, e_5=18, e_6=39`;
- excess `e_n - 2 e_{n-1} = 1,2,2,3` for `n=3..6`, matching
  `ceil((n-1)/2)` for `n=2..6`;
- `|B_n^{ab}|=2^n` (`n=1..6`);
- `ell=1,2,2,3,4,4` (`n=1..6`), `5,6` (`n=7,8`);
- `ell_{n+3}=ell_n+2` for `n=1..5`.

The excess over the branching lower bound `e_n>=2e_{n-1}` is positive
and slowly growing, but no argument converts it into a derived-depth
increment: `WB-R` (`ell_{n+3}>=ell_n+2`) remains **GOAL**.

---

## 5. Adversarial audit

1. **a2t_a15 Q_fixed:** exact 3-state formula is proved, and
   `Q_fixed=0` through `k=7`; not all `k`. The formula does not close
   on itself under the return recursion. Do not claim infiniteness of
   a2t_a15 from this pass.
2. **a3_cafed relator hits:** exact section-word BFS certifies
   `(ABC)^4=1` and its three relatives in the infinite group, so
   non-injectivity is proved. Only length-12 reduced words were
   searched; many longer relators may exist. The fact that `P` has an
   infinite dihedral quotient does not imply `G` is infinite.
3. **CSP level-4 containment is not infinite CSP.** GS3 level-4
   `contained=true` is a finite-quotient computation; timeouts for
   FG/Grigorchuk are not negative results.
4. **Basilica excess pattern is computed through n=6 only** and does
   not prove WB-R; branching alone is monotone.
5. **CPU light:** all computations bounded/single-threaded; the GAP
   presentation-order attempt and quotient-map attempt timed out under
   short timeouts and are discarded.

---

## 6. Reproducibility pointers

- `scripts/routeA14_followup.py` ->
  `output/routeA14_followup.json`: Q_fixed table/formula k=0..7;
  a3_cafed length-12 search (1592 candidates, 4 exact infinite-group
  hits with section-word BFS certificates); CSP/Basilica status.
- Read-only sources: `output/routeA13_followup.json`,
  `results/atlas/automata2t_sweep.json`,
  `results/atlas/automata3_sweep.json`.
- Short GAP checks: GS3 level-4 pc containment (A13, `contained=true`);
  a short 8s attempt at the presentation order and FR preimage
  quotient-map timed out and is not used.
