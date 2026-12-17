# Route A15 report: a3_cafed amalgam P and extra length-20 relator; a2t_a15 Q_fixed; CSP/Basilica status (2026-12-17)

Scope: follow-up to Route A14:
(1) a3_cafed8347d: test whether `G=P` for
`P=<A,B,C | A^2,B^2,C^2,(BC)^2,(ABC)^4>` via reduced P-words / longer
quotients; determine P structure and G status;
(2) a2t_a15: prove `Q_fixed(w_k)=0` all k or find counterexample;
(3) CSP structural checks for GS3/FG/Grigorchuk and Basilica WB-R.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded
computations.

New files:
- `scripts/routeA15_followup.py`
- `output/routeA15_followup.json`
- this report.

---

## 0. Summary

1. **P is virtually free; G is a proper quotient of P (PROVED).**
   For `P=<A,B,C | A^2,B^2,C^2,(BC)^2,(ABC)^4>`, put `h=BC`; then
   `P` is the amalgamated free product
   \[
   P\cong D_8 *_{C_2} (C_2\times C_2),
   \]
   where `D_8=<A,h | A^2=h^2=(Ah)^4=1>` and `C_2^2=<B,h | B^2=h^2=[B,h]=1>`
   amalgamate over `C_2=<h>`. Both vertex groups are finite, so `P`
   is virtually free (Euler characteristic
   `chi=1/8+1/4-1/2=-1/8`) and non-solvable.
   - A reduced-word search in `P` (alternating nonidentity cosets of
     `C_2` in `D_8` and `C_2^2`, syllable length `<=8`; 400
     candidates) evaluated in the level-8 quotient of `G` found two
     length-20 hits:
     \[
     (ABCAB)^4=1,\qquad (BABCA)^4=1,
     \]
     and both are **exact identities in the infinite group** (exact
     section-word BFS, 31 states each). Since `(ABCAB)` is a reduced
     nonempty alternating word in the amalgam `P`, `(ABCAB)^4 != 1`
     in `P`; hence `G` is a **proper quotient of `P` as well**
     (PROVED).
   - Exact levels 7 and 8 of `G`: orders 2048 and 4096, derived
     series `[2048,256,16,1]` and `[4096,512,32,1]`, so `ell_n=3`
     through `n=8`. This is consistent with an infinite solvable
     length-3 quotient of `P`; not proved for all levels.
2. **a2t_a15 (COMPUTATIONAL / GOAL).**
   The 3-state suffix formula for `Q_fixed` remains exact and matches
   direct section parities through `k=7`; `Q_fixed(w_k)=0` for all
   `k=1..7`, all roots odd. No all-k proof or counterexample is
   obtained.
3. **CSP / Basilica (status unchanged).** GS3 r=3 level-4 containment
   passes (`St(3)_4<=G_4''`) but no structural lift; FG r=3 and
   Grigorchuk r=4 remain open after light timeouts. Basilica `e_n`
   excess pattern `1,2,2,3` (`n=3..6`) and WB-R remain GOAL.

---

## 1. a3_cafed8347d: P as an amalgam and extra relator

### Structural identification of P — PROVED

Let `h=BC` in `P`. Relations:
- `h^2=(BC)^2=1`;
- from `B^2=C^2=1`, `C = B h` and `[B,h]=1` (commutation of `B,C`
  is equivalent to `(BC)^2=1` plus involutions);
- `ABC = A h`; so `(ABC)^4=1` becomes `(Ah)^4=1`.
Conversely, any `A,B,h` with `A^2=B^2=h^2=1`, `[B,h]=1`, `(Ah)^4=1`
gives `C=Bh` satisfying `C^2=(BC)^2=1` and `ABC=Ah`.
Therefore
\[
P=\langle A,h\mid A^2=h^2=(Ah)^4=1\rangle *_{\langle h\rangle}
  \langle B,h\mid B^2=h^2=[B,h]=1\rangle
  = D_8 *_{C_2} (C_2\times C_2).
\]
Both vertex groups are finite (`|D_8|=8`, `|C_2^2|=4`, edge `C_2`)
so `P` acts on its Bass-Serre tree with finite stabilizers; hence `P`
is virtually free (with `chi(P)=1/8+1/4-1/2=-1/8`). It contains a free
subgroup of finite index of rank `>=2`, so it is non-solvable. `G` is
a quotient of `P` because the Route A14 exact relator `(ABC)^4=1`
holds.

### Reduced P-word search at level 8 and exact length-20 relator

Normal forms in the amalgam alternate elements of `D_8/C_2` and
`C_2^2/C_2`. There are 3 nonidentity cosets in `D_8/C_2` (the
nonidentity `C_2^2/C_2` coset is represented by `B`), so reduced
P-words of syllable length `<=8` were enumerated (400 candidates,
letter lengths up to 32) and evaluated in the level-8 quotient of `G`
(order 4096). Restricting to letter length `>=13`, two hits occurred:
- `(ABCAB)^4`, letter word `0 1 2 0 1` repeated 4 times (length 20);
- `(BABCA)^4`, letter word `1 0 1 2 0` repeated 4 times (conjugate).
Both were tested by the exact section-word BFS in the infinite group
and are **identities** (31 reachable states each).

Why this refutes `G=P`: `ABCAB = (AhA) B` with `h=BC`; `AhA` is a
nonidentity coset representative in `D_8/C_2` and `B` is the
nonidentity coset in `C_2^2/C_2`. Thus `(ABCAB)^4` is a reduced
nonempty alternating word of 8 syllables in `P`, hence nontrivial in
the amalgamated free product by normal form. It is trivial in `G`.
Therefore `G` is a **strict quotient of `P`**.

### Current status of G

- Exact data: orders `2,8,64,128,512,1024,2048,4096` (`n=1..8`;
  `2^{n+4}` for `n=5..8`); `ell=1,2,2,3,3,3,3,3` through `n=8`;
  level-7/8 derived series `[2048,256,16,1]`, `[4096,512,32,1]`.
- `G` is not `F` and not `P` (both proved by exact relators).
- Since `ell=3` through `n=8`, an infinite solvable length-3 quotient
  is a natural candidate; however boundedness of `ell_n` is not proved
  for all `n`, and level orders grow through `n=8` without an all-`n`
  growth proof. Virtually-freeness of a further quotient is also not
  decided (quotients of virtually free groups need not be virtually
  free). Status **GOAL/COMPUTATIONAL**.
- Remaining tests: reduced P-word search for syllable length `>=9` /
  relators length `>20`; structural derivation of additional relations
  from the automaton; prove or refute `ell_n=3` all `n`.

---

## 2. a2t_a15 Q_fixed

The exact 3-state suffix formula from Route A14 remains:
\[
Q_f(w)=\#y(w)+\#\{j:r_j(f)=2\}\pmod2,
\]
where `r_j` is the root permutation of the suffix after position `j`
and `f` is the fixed letter of the root transposition. Scanning
right-to-left tracks only `r_j(f) in {0,1,2}`.

Computation `k=0..7`:
- formula matches direct section parity in all rows;
- `Q_fixed(w_k)=0` for all `k=1..7` (base `k=0` has 1);
- all roots are odd/transpositions.

No proof for all `k` is obtained. The finite-type/local-state closures
remain obstructed (depth-2 root-portrait collision, depth-3
parity-portrait conflicts, 11 conflicts for the full suffix-root local
type). Status **COMPUTATIONAL/GOAL**.

---

## 3. CSP and Basilica updates

- **GS3 r=3:** level-4 finite quotient containment
  `St(3)_4 <= G_4''` (sizes `3^12`, `3^13`) remains true. No
  structural lift to `St_G(3)<=G''` is proved; the regular-branch
  inclusions over `G'`/`G''` do not yield level-stabilizer containment.
- **FG r=3:** order allows containment; pc containment computations
  timed out under light budget; OPEN.
- **Grigorchuk r=4:** `K_5'` vs `pi_5(St(4))` (`2^{10}`) remains
  uncomputed; OPEN.
- **Basilica:** `e_n=log2|B_n'|` excess `e_n-2e_{n-1}=1,2,2,3`
  (`n=3..6`) matches `ceil((n-1)/2)` for `n=2..6`;
  `|B_n^{ab}|=2^n` (`n=1..6`); `ell_{n+3}=ell_n+2` (`n=1..5`).
  WB-R remains unproved (**GOAL**); branching inclusion alone is
  monotone.

---

## 4. Adversarial audit

1. **P amalgam proof:** validated by equivalence of presentations
   (`h=BC`, `C=Bh`, `[B,h]=1`); both vertex groups finite; `P`
   virtually free non-solvable. Do not infer `G=P`: the exact length-20
   reduced word `(ABCAB)^4` is trivial in `G` but reduced nonempty in
   `P`.
2. **Level-20 relator search scope:** only reduced P-words of
   syllable length `<=8` evaluated at level 8; two hits, both exact.
   Longer relators remain possible; the search does not prove `G` is
   solvable or classify its full kernel.
3. **Level 7-8 `ell=3` is finite-level evidence.** It suggests
   solvable length 3 but does not prove boundedness for all `n`.
4. **a2t_a15:** `Q_fixed=0` through `k=7` and exact 3-state formula;
   no all-k proof or counterexample. Root sign oddness all-k is still
   conditional on `Q_fixed=0` all k.
5. **CSP/Basilica:** finite-level GS3 containment is not infinite CSP;
   timeouts are not negative results; WB-R remains a hypothesis.
6. **CPU light:** all computations were bounded/single-threaded; GAP
   level-7/8 derivation was on tiny groups (orders 2048/4096).

---

## 5. Reproducibility pointers

- `scripts/routeA15_followup.py` ->
  `output/routeA15_followup.json`: P amalgam description, reduced
  P-word search (400 candidates, 2 exact length-20 hits), a3_cafed
  level 1-8 order/ell table, a2t_a15 Q_fixed table, CSP/Basilica
  status.
- Read-only sources: `output/routeA14_followup.json`,
  `results/atlas/automata3_sweep.json`,
  `results/atlas/automata2t_sweep.json`.
- GAP level-7/8 derived lengths for a3_cafed from a short tiny-group
  run.
