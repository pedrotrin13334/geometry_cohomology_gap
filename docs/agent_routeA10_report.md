# Route A10 report: tame tower classification and branch recurrence obstructions (2026-12-17)

Scope: follow-up to Route A9 on D'-NF:
(1) classify `a2t_a15d2e5ada` further (infinite / solvable / virtually
free / non-VF; test the pattern `ell_n=2+floor(log2 n)`, `delta=1,2,4,8`);
(2) survey other linear-order `a2t`/`a3t` (and adjacent automata3)
records;
(3) attempt the CSP/density condition `St(r)<=K'` for Grigorchuk/GS3/FG
and a weak-branch recurrence for Basilica.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; all computations light and
single-threaded.

New files:
- `scripts/routeA10_tame_and_branch.py`
- `output/routeA10_tame_and_branch.json`
- this report.

---

## 0. Summary

1. **a2t_a15d2e5ada (COMPUTATIONAL + CONDITIONAL proof mechanism).**
   Exact data through level 8 remain: `|G_n|=3*2^{3n-3}` (`n>=3`),
   `ell_n=2,3,3,4,4,4,4,5`, matching `ell_n=2+floor(log2 n)` and
   `delta(1..4)=1,2,4,8`; `ord_n(y)=2^n` through `n=8`.
   New: let `w_0=y` and let `w_{k+1}` be the return product of `w_k`
   around its transposition root cycle. Then:
   - if every `w_k` has nontrivial root permutation (equivalently
     order 2 at level 1), then `ord_n(y) >= 2^n` for all `n`, hence
     `y` has infinite order and `G` is infinite;
   - computationally, `w_k` has alternating transposition root
     permutations and word length `2^k` for `k=0..6` (lengths 1 to
     128). Proving this for all `k` is a self-similar transducer
     iteration statement; not yet proved. So infinity is conditional
     on that root-permutation lemma (verified computationally to
     `k=6`), not yet unconditional.
   Solvability / virtual freeness remains open; if `ell_n` keeps
   growing like `2+floor(log2 n)`, `G` is a non-level-transitive tame
   tower violating D'-NF unless it is virtually free or solvable.
2. **Other slow-order records (COMPUTATIONAL survey).** Among 144
   automata2t/3t/3/4b records, 34 have slow (last slope `<=8`) level
   order growth and some `derived2>1`. Notable newly computed tiny
   tables:
   - binary `automata3` records `a3_cafed8347d`, `a3_b6433869c4`,
     `a3_cc0577ec6c` have `ell=(1,2,2,3)` through levels 1-4, matching
     `1+floor(log2 n)`, with near-linear/polynomial order bits;
   - `a3t_d50e0cd179` and `a3t_22a0fb4116` have `ell=(2,3,3)` through
     level 3 (same early pattern as a2t_0a03); `a2t_d9454a4d19` has
     level derived length 2 (metabelian through level 3);
     `a3t_23245363e4` is atlas-finite.
   These are additional tame candidates; exact infinite/solvable/VF
   status is open.
3. **RA34 (PROVED) infinite-abelianization obstruction.** If
   `[G:G']=infinity`, then no subgroup `H<=G'` can contain any
   finite-index level stabilizer `St_G(r)`. Consequently RA33's
   hypothesis `St(r)<=K'` (with `K<=G'`) is structurally impossible
   whenever `G/G'` is infinite. In particular Basilica
   (`B/B' ~ Z^2`) is **obstructed**, not merely unverified: no
   derived-subgroup containment in `B'` can give RA32 H1/H2; a
   genuinely different weak-branch recurrence is required.
4. **Grigorchuk/GS3/FG (PROVED UNDER HYPOTHESES).** Their abelianizations
   are finite (`8,9,9`), so RA34 does not obstruct them. Standard
   regular branch `K` has `K'` nontrivial and finite index (just
   infinite), so RA33 applies **if** the CSP/density statement
   `St(r)<=K'` for some finite `r` is proved; no explicit `r` was
   obtained under the light computation budget. Hanoi3 remains open
   because `K` is unidentified and it is not just infinite.

---

## 1. a2t_a15d2e5ada: return-word mechanism and status

Automaton states:
\[
x=(x,x,y)\rho,\qquad y=(y,y,x)\tau,
\]
`rho=(1 3 2)`, `tau=(2 3)`.

### Exact data through level 8 (COMPUTATIONAL)

| n | order | `ell_n` | derived series sizes |
|---|---|---|---|
| 1 | 6 | 2 | 6,3,1 |
| 2 | 48 | 3 | 48,12,4,1 |
| 3 | 192 | 3 | 192,48,16,1 |
| 4 | 1536 | 4 | 1536,384,128,2,1 |
| 5 | 12288 | 4 | 12288,3072,1024,16,1 |
| 6 | 98304 | 4 | 98304,24576,8192,128,1 |
| 7 | 786432 | 4 | 786432,196608,65536,1024,1 |
| 8 | 6291456 | **5** | 6291456,1572864,524288,8192,4,1 |

Through `n=8`: `|G_n|=3*2^{3n-3}` (`n>=3`),
`ell_n=2+floor(log2 n)`, `delta(1..4)=1,2,4,8`,
`ord_n(y)=2^n`, `ord_n(y^2)=2^{n-1}`,
`ord_n(x^3)=2^{n-2}` (`n>=3`). The second derived subgroup is a
2-group of order `2^{3n-5}` (`n=3..8`), the third has exponent
`3n-11` (`n=4..8`), and the fourth first appears at `n=8` with order
`4`.

### Return-word sequence (PROVED CONDITIONAL / COMPUTATIONAL)

For a word `w` with root permutation a transposition, let `w'` be the
return product around the 2-cycle:
`w' = w|_{p} w|_{q}` (equivalently the section of `w^2` at a cycle
letter; computed by the exact section-word recursion). Starting from
`w_0=y`:
\[
w_1=xy,\quad w_2=x^3y,\quad w_3=y x^5 y^2,\quad w_4=\dots
\]
(lengths `1,2,4,8,16,32,64,128` for `k=0..6`).

**Lemma RA37 (PROVED):** if for a family `w_0=y, w_1, w_2, ...` each
`w_k` has nontrivial root permutation (hence root order `>=2`), then
\[
\operatorname{ord}_n(y)\ge 2^n\qquad\text{for all }n\ge1.
\]
Proof. If `w` has root permutation a transposition whose 2-cycle
return product is `w'`, then the order of `w` on level `n` is
divisible by `2 * ord_{n-1}(w')` (the cycle length `2` times the
order of the return product on the remaining depth `n-1`). Applying
this recursively:
`ord_n(w_0) >= 2 ord_{n-1}(w_1) >= 2^2 ord_{n-2}(w_2) >= ... >=
2^{n-1} ord_1(w_{n-1})`. `w_{n-1}` has nontrivial root permutation
on level 1, so `ord_1(w_{n-1}) >= 2`. Hence
`ord_n(y) >= 2^n`. QED.
Consequently, if the root-permutation hypothesis holds for all `k`,
then `y` has infinite order and `G` is infinite.

**Computational check:** for `k=0..6`, the root permutations of `w_k`
alternate between the two transpositions `(0,2,1)` and `(2,1,0)`, and
`|w_{k+1}|=2|w_k|`; all observed root permutations are transpositions
(`all_root_permutations_nontrivial_observed=true` in the JSON). This
certifies the hypothesis for the first seven steps; the all-`k` step
remains an open finite-transducer invariant problem (GOAL).

### Status of solvability / virtual freeness / D'-NF

- **Infinite:** CONDITIONAL on RA37 root-permutation lemma (verified
  computationally to `k=6`); also strongly supported by the unbounded
  orders `2^n` through `n=8`.
- **Solvable?** Open. If `ell_n` stabilizes at some constant `D` for
  all large `n`, then `G` is solvable of derived length `<=D` (RA1);
  the current data only show `ell_8=5`.
- **Virtually free?** Open. If `G` is virtually free (non-solvable),
  it is excluded from D'-NF, like Bellaterra. No finite-level
  invariant separates this.
- **If non-solvable and not virtually free:** the pattern
  `ell_n=2+floor(log2 n)` (logarithmic `ell`, exponential `delta`)
  violates D'-NF; the group is non-level-transitive (orbits split at
  level 2), so it would refute D'-NF-general and force either the
  level-transitive restriction D'-NF-LT or an explicit tame exclusion.
  Note also `G_n''` is a 2-group of order `2^{3n-5}`; if that order
  bound persists, RA21 gives `ell(G_n'')=O(log n)` and hence
  `ell_n=O(log n)` inevitably, so no polynomial-rate D'-NF can hold.

Exact next tests: prove the root-permutation lemma for all `k`
(possibly via a finite transducer invariant on `w_k`), compute
`G_9`..`G_16` derived lengths (pattern predicts `ell=5` through
`n=15`, jump to 6 at `n=16`), and decide virtual freeness/solvability
(e.g. find a finite-index free subgroup or a finite-index solvable
subgroup, or a non-solvable section).

---

## 2. Other slow-order automata records

Atlas survey (read-only, `output/routeA10_tame_and_branch.json`):
- 144 automata2t/3t/3/4b records;
- 34 have last-difference `order_bits` slope `<=8`, at least two
  levels, and `max derived2 > 1`.

Selected tiny exact derived lengths (GAP, orders `<=512`,
COMPUTATIONAL):

| record | family | levels | orders | `ell_n` | derived series sizes |
|---|---|---|---|---|---|
| `a3_cafed8347d` | automata3 (binary) | 1..4 | 2,8,64,128 | 1,2,2,3 | `[2,1]`, `[8,2,1]`, `[64,8,1]`, `[128,16,2,1]` |
| `a3_b6433869c4` | automata3 (binary) | 1..4 | 2,8,32,256 | 1,2,2,3 | `[2,1]`, `[8,2,1]`, `[32,4,1]`, `[256,32,2,1]` |
| `a3_cc0577ec6c` | automata3 (binary) | 1..4 | 2,8,32,512 | 1,2,2,3 | `[2,1]`, `[8,2,1]`, `[32,4,1]`, `[512,32,2,1]` |
| `a3t_d50e0cd179` | automata3t | 1..3 | 6,24,96 | 2,3,3 | `[6,3,1]`, `[24,12,4,1]`, `[96,48,16,1]` |
| `a3t_22a0fb4116` | automata3t | 1..3 | 6,24,48 | 2,3,3 | `[6,3,1]`, `[24,12,4,1]`, `[48,12,4,1]` |
| `a2t_d9454a4d19` | automata2t | 1..3 | 6,54,486 | 2,2,2 | `[6,3,1]`, `[54,9,1]`, `[486,27,1]` |
| `a3t_23245363e4` | automata3t | 1..3 | 6,24,24 | 2,3,3 | atlas-finite (`orders` stabilize at 24) |

Observations:
- The binary records `a3_cafed8347d`, `a3_b6433869c4`,
  `a3_cc0577ec6c` match `ell_n=1+floor(log2 n)` through `n=4`
  (values `1,2,2,3`). Since binary level groups are 2-groups, RA21
  bounds `ell_n<=1+floor(log2 log_2|G_n|)`; if their order bits grow
  polynomially/linearly, logarithmic `ell` is again the maximal tame
  regime and would violate D'-NF if the infinite group is
  non-solvable and not virtually free. They are additional candidate
  failure families requiring classification.
- `a3t_d50e0cd179` has the same early orders/derived series as
  `a2t_0a03c6c6c6` (`6,24,96`; `ell 2,3,3`) but a different
  transducer (one trivial root-id state and a root 3-cycle with
  trivial sections); solvability length 3 is suggested by the data
  but not proved.
- `a2t_d9454a4d19` is metabelian at levels 1-3 (`ell=2`), so its
  growing `derived2` does not force higher derived length.
- `a3t_23245363e4` is finite by atlas stabilization.

Exact obligation: for each slow-order record, decide (i) finite vs
infinite; (ii) solvable with bounded `ell` vs unbounded `ell`;
(iii) virtually free vs non-VF; in particular for the binary
candidates, if non-solvable the RA21 order-bit constraint forces
`ell_n=O(log n)`, so D'-NF fails.

---

## 3. Branch recurrence: RA34 obstruction and remaining CSP obligations

### RA34 (infinite abelianization obstruction) — PROVED

Let `G` be any group with `[G:G']=infinity`. Then for every `r>=1`
and every subgroup `H<=G'`, one has `St_G(r) not<= H` (for any finite
index level stabilizer `St_G(r)`).
Proof. `St_G(r)` has finite index in `G`. If `St_G(r)<=H<=G'`, then
`[G:H]<=[G:St_G(r)]<infinity`, contradicting `[G:G']=infinity` since
`H<=G'` implies `[G:H]>=[G:G']=infinity`. QED.

Consequences:
- RA32 H1 (`G'>=St(m0)`) is impossible whenever `G/G'` is infinite.
- RA33's condition `St(r)<=K'` with `K<=G'` is impossible in the same
  situation.
- **Basilica:** `B/B' ~ Z^2` is infinite (standard; atlas structural
  ledger records only weak regular branch over `B'`). Hence no
  subgroup of `B'` (including `B''`) can contain any level stabilizer;
  RA32/RA33 are structurally obstructed. A weak-branch recurrence must
  use the growing finite-level abelianization, not a
  level-stabilizer containment in `B'`.
- **Grigorchuk/GS3/FG:** their abelianizations are finite (`8,9,9`
  from level/standard data), so RA34 does not apply. With
  `K'` nontrivial normal in a just-infinite group, `K'` has finite
  index; the remaining gap is exactly the CSP/density input
  `St(r)<=K'` for some finite `r` (or an explicit construction of
  `r`). No explicit `r` was obtained within the light budget.
- **Hanoi3:** `K` is not identified in the ledger, and Hanoi3 is not
  just infinite (maps onto `D_infinity`); remains open.

No weak-branch recurrence for Basilica is proved here; the exact
missing statement would be a depth inequality for the images
`B_n'`/`B_n''` using the growing abelianization instead of
`St(r)<=B'`.

---

## 4. All-k vs subsequence and rate update

- `a2t_a15` (if the logarithmic pattern persists) has exponential
  `delta` and cannot satisfy D'-NF under any rate; `a2t_0a03` has
  bounded `ell=3`, so its `delta(k)` is finite only for `k<=2`.
- Binary slow-order candidates `a3_cafed...` etc. would likewise have
  `delta` superpolynomial (at least exponential in `k` if
  `ell_n=O(log n)`), while their `ell_n` could grow linearly in `n`
  (then `delta(k)<=k` linear and D'-NF would hold). This is why
  deciding solvability/VF matters: the same order-bit constraint
  allows opposite outcomes depending on whether `ell` is bounded or
  grows.
- RA36 recap remains valid: subsequence D'-NF suffices for the Route A
  bridge; all-k upgrade needs bounded index gap ratios; RA33/RA32
  gives all-k linear for the branch case once CSP is supplied.
- Refined gates after A10:
  - **D'-NF-branch:** RA33 conditional on CSP/density; Basilica needs
    a new weak-branch mechanism (RA34 obstruction);
  - **D'-NF-LT:** level-transitive non-VF non-solvable; excludes
    a2t_a15 and Bellaterra;
  - **D'-NF-general:** threatened by tame slow-order towers
    (`a2t_a15`, binary a3 candidates) if any is non-solvable and
    non-VF; classification is the exact obligation.

---

## 5. Adversarial audit

1. **Conditional infinity of a2t_a15.** RA37 proves infinity only if
   all `w_k` have nontrivial root permutations. Only `k=0..6` are
   verified; the words are produced by a section transducer whose
   length doubles, so the all-`k` invariant is a genuine open finite
   transducer problem, not an automatic consequence of the first
   seven values.
2. **`ell_n=2+floor(log2 n)` is a finite-level pattern through `n=8`.**
   `ell` could stabilize at 5 (solvable length at most 6) or change
   rate later; `G_8` order 6291456 and `ell_8=5` are exact, but no
   all-`n` characterization is proved.
3. **Non-level-transitivity is a structural fact, not a defect.**
   `a2t_a15` and `a2t_0a03` are root-transitive but split at level 2;
   any theorem restricted to level-transitive groups excludes them.
   Do not conflate them with branch/level-transitive families.
4. **RA34 is strict.** Any attempt to prove RA32 for Basilica by
   finding `H<=B'` with `St(r)<=H` is impossible; the hypothesis must
   be replaced, not weakened in that direction.
5. **CSP remains unproved for Grigorchuk/GS3/FG.** Just infiniteness
   gives `K'` finite index only; it does not give a level stabilizer
   containment. No explicit `r` is known from this pass.
6. **Other tiny records are not classified.** `a3_cafed8347d` etc.
   only have levels 1-4 exact; `a3t_d50e0cd179` may be solvable like
   a2t_0a03 but its transducer is different and no proof is given.
   `a2t_d9454a4d19` being metabelian through level 3 does not prove
   bounded derived length, though it suggests it.
7. **RA21 order constraint is p-group-specific.** Binary `automata3`
   level groups are 2-groups, so it applies; ternary `{2,3}` records
   like a2t_a15 do not satisfy its hypothesis, though their derived
   layers may be 2-groups and give separate bounds.
8. **Finite-level derived lengths do not prove infinite derived
   length.** For a2t_a15, `ell_8=5` proves `ell(G)>=5` only; an
   unbounded sequence is not established.

---

## 6. Reproducibility pointers

- `scripts/routeA10_tame_and_branch.py` ->
  `output/routeA10_tame_and_branch.json`: atlas slow-order survey
  (144 records, 34 linear-ish), selected tiny derived tables,
  a2t_a15 return-word sequence (lengths 1..128, root permutations),
  RA34 obstruction table, CSP status table.
- Read-only inputs: `output/routeA9_ra32_and_tame.json`,
  `results/atlas/atlas.sqlite`,
  `results/atlas/information/data/atlas_extended.sqlite`.
- Selected tiny derived tables came from one short GAP run
  (orders <=512); a2t_a15 level-8 data from the recorded Route A9 GAP
  run (single-threaded, short timeout).
