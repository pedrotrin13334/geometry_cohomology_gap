# Route A18 report: a3_cafed level 10/11 data and syllable-13 search; a2t_a15 richer descriptor; CSP/Basilica (2026-12-17)

Scope: follow-up to Route A17:
(1) a3_cafed8347d: light level-10/11 orders and derived series,
syllable-13 reduced-P search, assessment of `G=P2` / solvable vs
non-solvable / D-A′ candidate;
(2) a2t_a15: further attempt at an all-k parity / `Q_fixed` proof;
(3) CSP structural and Basilica WB-R.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded
computations.

New files:
- `scripts/routeA18_followup.py`
- `output/routeA18_followup.json`
- this report.

---

## 0. Summary

1. **a3_cafed8347d (COMPUTATIONAL / GOAL).**
   - Exact light level-10 and level-11 data (tiny 2-group GAP runs):
     - `n=10`: order `32768=2^15`, derived series
       `[32768,4096,128,1]`, `ell=3`;
     - `n=11`: order `65536=2^16`, derived series
       `[65536,8192,256,1]`, `ell=3`.
     Complete log2 orders `n=1..11`:
     `1,3,6,7,9,10,11,12,14,15,16` (exponent jump +2 at `n=9`, then
     +1 at `n=10,11`); `ell=3` through `n=11`.
   - Reduced-P normal-form search extended to syllable length `<=13`:
     6556 candidates; still only the same two length-20 hits
     `(ABCAB)^4`, `(BABCA)^4` (exact identities from A15). Zero new
     relators beyond length20.
   - Status: `G` is a proper quotient of `P`; no evidence against
     `G=P2` up to syllable13, but `G=P2` is not proved and the `P2`
     order query still times out. `ell=3` through `n=11` strongly
     suggests a solvable length-3 quotient, but boundedness for all
     `n`, infinitude, and D-A′ status (finite/infinite rigid
     stabilizers) remain **GOAL**.
2. **a2t_a15 (COMPUTATIONAL / GOAL).**
   - The aggregate parity profile
     `(root, #y mod2, (C_0,C_1,C_2) mod2)` is period-2 through `k=10`
     (A17) and `Q_fixed(w_k)=0` for `k=1..10`; no counterexample.
   - Tested a richer finite descriptor: `D(w)` and the four 3-state
     suffix transformations `D(w), D(Sec_0 w), D(Sec_1 w), D(Sec_2 w)`,
     where `D(v)=(root(v), C_mod2(v))`. On all words of length `<=6`
     with transposition root there are 55 distinct descriptors and
     **1 residual conflict** under `F`. Thus this richer finite
     descriptor also does not close; no all-k proof obtained.
3. **CSP / Basilica:** unchanged. GS3 r=3 level-4 containment true
   (finite quotient only); FG r=3 and Grigorchuk r=4 open after light
   timeouts; Basilica WB-R `ell_{n+3}>=ell_n+2` remains GOAL.

---

## 1. a3_cafed8347d: level 10/11 and syllable-13 search

### Exact level-10/11 data — COMPUTATIONAL

GAP tiny 2-group runs (strict 10s timeout, both completed):
| n | order | log2 = | derived series | ell |
|---|---|---|---|---|
| 8 | 4096 | 12 | `[4096,512,32,1]` | 3 |
| 9 | 16384 | 14 | `[16384,2048,64,1]` | 3 |
| 10 | 32768 | 15 | `[32768,4096,128,1]` | 3 |
| 11 | 65536 | 16 | `[65536,8192,256,1]` | 3 |

Full log2 orders `n=1..11`:
`1,3,6,7,9,10,11,12,14,15,16`. After the `+2` jump at `n=9`, the
exponent increases by 1 at `n=10,11`; `ell=3` throughout.

Interpretation: the data remain consistent with an infinite solvable
length-3 quotient (level orders grow, derived length stays 3), but
finite-level `ell=3` through `n=11` does not prove
`G^{(3)}=1` in the infinite group. Conversely, a non-solvable quotient
of `P` could still have `ell=3` at these levels; no conclusion.

### Reduced-P search syllable 13 — COMPUTATIONAL

Using the amalgam `P=D8 *_C2 (C2 x C2)` and the three nonidentity
coset representatives of `D8/C2` and `B` in `C2^2/C2`, all alternating
reduced normal forms of syllable length `<=13` were enumerated:
- 6556 candidates (letter length up to ~44);
- evaluated in the level-8 quotient of `G` (order 4096);
- hits with letter length `>=13`: exactly 2, both length 20:
  `(ABCAB)^4` and `(BABCA)^4`;
- zero new hits beyond length20.

No new relator is detected. Combined with A15/A17 exact certificates,
`G` satisfies at least `(ABC)^4=1`, `(ABCAB)^4=1` and is a strict
quotient of `P`; whether the kernel is exactly the normal closure of
these (i.e. `G=P2`) remains unproved. The GAP `Size` check of `P2`
still has no light verdict (timed out).

### D-A′ candidate status

D10 flags `a3_cafed8347d` as the sharp finite-state D-A′ candidate
(level-transitive L2-6, finite abelianization, linear order bits,
`ell=3` through n8, finite-level rigid kernels non-monotone). The new
level-9/10/11 data (`ell=3` through n11, order growth continuing) and
the new exact relator sharpen the evidence for a solvable length-3
quotient, but do not prove solvability; if `G` were non-solvable with
finite rigid stabilizers it would be a counterexample to D-A′. Open.

---

## 2. a2t_a15: richer finite descriptor test

We tested whether the 3-state suffix transformation of the word *and*
its first-level sections closes under the return map `F`:
\[
\text{desc}(w) = \bigl(D(w), D(\operatorname{Sec}_0 w),
D(\operatorname{Sec}_1 w), D(\operatorname{Sec}_2 w)\bigr),
\]
where `D(v)=(root(v), C_0(v),C_1(v),C_2(v) mod2)`.
On all 63 words of length `<=6` with transposition root:
- 55 distinct descriptors;
- under `F`, descriptors map to sets of next descriptors with
  **1 conflict** (same descriptor, two different next descriptors).

Therefore this richer finite descriptor is still not closed. Together
with D10's aggregate-profile conflicts (6 at length<=5, 14 at <=6)
and the 3→9→27 transducer hierarchy (A16), no finite fixed-order
invariant is available for an all-k proof.

Observed facts (A17): aggregate profile period-2 through `k=10`,
`Q_fixed=0` for `k=1..10`, all roots odd. No counterexample.
Status: **COMPUTATIONAL / GOAL**.

---

## 3. CSP and Basilica status

- **GS3 r=3:** level-4 finite quotient containment `St(3)_4<=G_4''`
  remains true; no structural lift to infinite `G`.
- **FG r=3:** order allows; light pc containment timed out. OPEN.
- **Grigorchuk r=4:** `K_5'` vs `pi_5(St(4))` (`2^{10}`) not
  computed. OPEN.
- **Basilica:** `|B_n^{ab}|=2^n` (`n=1..6`),
  `e_n=log2|B_n'|` excess `1,2,2,3` (`n=3..6`),
  `ell_{n+3}=ell_n+2` (`n=1..5`). WB-R remains **GOAL**.

---

## 4. Adversarial audit

1. **a3_cafed search:** reduced-P search is exhaustive only up to
   syllable13 (letter length ~44) at level8; longer relators remain
   possible. The two length-20 relators are exact infinite-group
   identities; the absence of further hits does not prove `G=P2`.
2. **Level 10/11:** group orders 2^15 and 2^16; `ell=3` finite-level
   data. Do not infer `G'''=1` for the infinite group from
   `ell_11=3`.
3. **a2t_a15 descriptor:** one conflict at length<=6 is enough to rule
   out closure; the positive period-2 profile through `k=10` and
   `Q_fixed=0` remain finite-level/computational observations.
4. **CSP/Basilica:** timeouts are not negative results; finite-quotient
   GS3 containment is not infinite CSP; WB-R unproved.
5. **CPU light:** level-10/11 GAP groups are tiny degree 1024/2048
   permutation 2-groups with strict timeouts; syllable-13 search
   ~2s; all single-threaded.

---

## 5. Reproducibility pointers

- `scripts/routeA18_followup.py` ->
  `output/routeA18_followup.json`: syllable-13 reduced-P search
  (6556 candidates, same 2 length-20 hits), a3_cafed level 1-11 data,
  a2t_a15 richer descriptor conflict test, CSP/Basilica status.
- Read-only sources: `output/routeA17_followup.json`,
  `results/atlas/automata3_sweep.json`,
  `results/atlas/automata2t_sweep.json`.
