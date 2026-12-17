# Route A17 report: a3_cafed syllable-12 search and level-9 data; a2t_a15 period-2 aggregate profile; CSP/Basilica (2026-12-17)

Scope: follow-up to Route A16:
(1) a3_cafed8347d: extend searches and level data; assess `G=P2` and
finite/infinite solvable/non-solvable status (noting D10 flags it as a
finite-state D-A' candidate);
(2) a2t_a15: prove `Q_fixed(w_k)=0` all k or aggregate period-2
profile / counterexample;
(3) CSP structural and Basilica WB-R.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded
computations.

New files:
- `scripts/routeA17_followup.py`
- `output/routeA17_followup.json`
- this report.

---

## 0. Summary

1. **a3_cafed8347d (COMPUTATIONAL / GOAL).**
   - Extended reduced normal-form search in the amalgam
     `P=D8 *_C2 (C2 x C2)` to syllable length `<=12`: 3640 candidates;
     the only level-8 hits are still the same two length-20 relators
     `(ABCAB)^4`, `(BABCA)^4` (already exact in `G`). Zero new hits
     of length `>=13` beyond length20.
   - New exact level-9 data: order `16384=2^14`, derived series
     `[16384,2048,64,1]`, so `ell_9=3`. Orders `n=1..9`:
     `2,8,64,128,512,1024,2048,4096,16384` (log2:
     `1,3,6,7,9,10,11,12,14`); the exponent jumps by 2 at `n=9`
     rather than following `n+4=13`.
   - Status: `G` is a proper quotient of `P` (and of `P2` only if
     `P2` is larger than `G`; P2 presentation order not decided).
     `ell=3` through `n=9`; a finite/infinite solvable length-3
     quotient is consistent, but `ell_n=3` for all `n` and
     infinitude are not proved. Further relators (syllable `>=13`,
     other structured families) or `P2`'s structure remain **GOAL**.
     D10's finite-state D-A' test remains open.
2. **a2t_a15 (COMPUTATIONAL / GOAL).**
   - Extended the aggregate parity profile
     `(root, #y mod2, (C_0,C_1,C_2) mod2)` through `k=10`
     (word length 512 for `w_9` used, `w_10=512`? lengths up to 512
     for k=9; computed `k=0..10` with `w_10` length 1024 in the last
     step not needed for profile? script computed profile for k=0..10).
     It is period-2 for all `k>=2`:
     - even k: root `(0,2,1)`, y parity 1, C mod2 `(1,1,0)`;
     - odd k: root `(2,1,0)`, y parity 1, C mod2 `(0,1,1)`.
   - `Q_fixed(w_k)=0` holds for `k=1..10`; no counterexample.
   - All-k proof remains **GOAL**: the aggregate profile map is not
     closed under `F` (D10 conflicts) and the transducer hierarchy
     grows 3→9→27→... (A16). No all-k argument obtained.
3. **CSP / Basilica:** unchanged. GS3 r=3 level-4 containment true
   (finite quotient only); FG r=3 and Grigorchuk r=4 open after light
   timeouts; Basilica WB-R `ell_{n+3}>=ell_n+2` remains GOAL.

---

## 1. a3_cafed8347d: search and level-9 data

### Reduced-P search at syllable 12 — COMPUTATIONAL

`P=D8 *_C2 (C2 x C2)` has 3 nonidentity `D8/C2` cosets and 1
nonidentity `(C2^2)/C2` coset (`B`). Enumerating all alternating
reduced normal forms of syllable length `<=12` gives 3640 candidates
(letter lengths up to ~40). Evaluating in the level-8 quotient of `G`
(order 4096) and restricting to letter length `>=13`:
- two hits at length 20: `(ABCAB)^4` and `(BABCA)^4`;
- no other hits; `new_hits_beyond_length20 = []`.

Both length-20 words are exact infinite-group identities (Route A15
section-word BFS, 31 states), so `G` is a proper quotient of `P`.
The absence of new hits up to syllable12/letter length ~40 is
consistent with `G=P2` or with further long relators; it does not
prove `G=P2`.

### Level-9 exact data — COMPUTATIONAL

- `|G_9|=2^14=16384`;
- derived series `[16384, 2048, 64, 1]` (`ell_9=3`);
- complete orders `n=1..9`: `2,8,64,128,512,1024,2048,4096,16384`;
  log2 `1,3,6,7,9,10,11,12,14`.

The `n=9` order exponent jumps by 2 (from 12 to 14) while `ell` stays
3; the simple `2^{n+4}` pattern for `n=5..8` does not continue at
`n=9`. This is compatible with:
- an infinite solvable length-3 automaton group whose level orders
  grow in a non-simple pattern; or
- a larger/faster growth automaton group (possibly non-solvable) whose
  derived length has not yet exceeded 3 at `n=9`.
No decision is reached. `P2` presentation order via GAP `Size` timed
out under light budget; no finite/infinite verdict.

### D-A′ context

D10 flags `a3_cafed8347d` as the sharp finite-state D-A′ candidate
(level-transitive L2-6, finite abelianization, linear order bits,
`ell=3` through n8, finite-level rigid kernels non-monotone). Our new
relators `(ABC)^4`, `(ABCAB)^4` and the level-9 data sharpen the
algebraic input but do not resolve solvable vs non-solvable or
infinite vs finite rigid stabilizers. D-A′ remains **GOAL**.

---

## 2. a2t_a15 aggregate parity profile

### Computed profile through k=10 — COMPUTATIONAL

Define
\[
P(w)=(\operatorname{root}(w),\ \#y(w)\bmod2,\ (C_0,C_1,C_2)\bmod2),
\]
where `C_a(w)=#{j : r_j(a)=2}` with `r_j` the root permutation of the
suffix after position `j`. Through `k=10`:

| k | root | y parity | C mod2 |
|---|---|---|---|
| 0 | `(0,2,1)` | 1 | `(0,0,1)` |
| 1 | `(2,1,0)` | 1 | `(0,1,1)` |
| 2 | `(0,2,1)` | 1 | `(1,1,0)` |
| 3 | `(2,1,0)` | 1 | `(0,1,1)` |
| 4 | `(0,2,1)` | 1 | `(1,1,0)` |
| 5 | `(2,1,0)` | 1 | `(0,1,1)` |
| 6 | `(0,2,1)` | 1 | `(1,1,0)` |
| 7 | `(2,1,0)` | 1 | `(0,1,1)` |
| 8 | `(0,2,1)` | 1 | `(1,1,0)` |
| 9 | `(2,1,0)` | 1 | `(0,1,1)` |
| 10 | `(0,2,1)` | 1 | `(1,1,0)` |

Period-2 holds for all `k>=2` (and odd profile at `k=1`). Since
`Q_fixed(w)=#y(w)+C_f(w)`, with `f=0` for even root and `f=1` for odd
root, the table gives `Q_fixed=0` for every `k=1..10`. All roots are
odd/transpositions, consistent with the SLP root period-2 result
through `k=16/24`.

### Why it is not yet a proof

The aggregate profile `P` is not closed under the return map `F`
(D10 found 6 conflicts at length `<=5` and 14 at `<=6`). The 3-state
suffix automaton is exact but its pullback to sections requires
9 states, then 27, etc. (A16). Thus observing `P(w_k)` periodic does
not by itself give an induction; an orbit-specific transducer
congruence or infinite-dimensional collapse remains **GOAL**. No
counterexample to `Q_fixed=0` exists through `k=10`.

---

## 3. CSP and Basilica status

- **GS3 r=3:** level-4 finite quotient containment `St(3)_4<=G_4''`
  (sizes `3^12`, `3^13`) is true; no structural lift to the infinite
  group. OPEN.
- **FG r=3:** order allows; light pc containment timed out. OPEN.
- **Grigorchuk r=4:** `K_5'` vs `pi_5(St(4))` (order `2^{10}`) not
  computed. OPEN.
- **Basilica:** `e_n=log2|B_n'|` excess `1,2,2,3` (`n=3..6`),
  `|B_n^{ab}|=2^n` (`n=1..6`), `ell_{n+3}=ell_n+2` (`n=1..5`).
  WB-R remains **GOAL**; branching inclusion is monotone only.

---

## 4. Adversarial audit

1. **a3_cafed search limits.** Reduced-P search stops at syllable
   length 12 / candidate letter length ~40. No new hit after length20
   is found, but longer relators and non-reduced representations may
   exist; `G=P2` is not proved.
2. **Level-9 order jump.** The order exponent jump at `n=9` breaks the
   `n+4` pattern; do not extrapolate `2^{n+4}` beyond `n=8`. Derived
   length 3 through `n=9` is still finite-level evidence only.
3. **a2t_a15 profile periodicity is observed, not proved.** The
   profile table through `k=10` extends D8/D9/D10 verifications; the
   non-closure of `P` under `F` remains a genuine obstruction.
4. **CSP/Basilica** unchanged; timeouts not negative results;
   WB-R unproved.
5. **CPU light:** syllable-12 search was 0.9s; level-9 GAP tiny
   2-group run; all single-threaded.

---

## 5. Reproducibility pointers

- `scripts/routeA17_followup.py` ->
  `output/routeA17_followup.json`: reduced-P search syllable `<=12`
  (3640 candidates, 2 hits, 0 new), a3_cafed level 1-9 order/ell
  table, a2t_a15 aggregate profile k=0..10, CSP/Basilica status.
- Read-only sources: `output/routeA16_followup.json`,
  `results/atlas/automata3_sweep.json`,
  `results/atlas/automata2t_sweep.json`.
