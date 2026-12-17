# Route A24 report: a2t_a15 all-k Q_fixed=0 proved; a2t_a15 infinite (2026-12-17)

Scope: follow-up to Route A23.
Priorities:
(1) a2t_a15 all-k: prove `Q_fixed(w_k)=0` / aggregate parity
period-2, or find a counterexample;
(2) CSP structural proof for GS3 `St(3)≤G''` or FG/Grigorchuk;
(3) Basilica WB-R `ell_{n+3}≥ell_n+2` proof attempt;
(4) optional exact `|G_n|` formula / `AB` auxiliary if quick.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded checks.

New files:
- `scripts/routeA24_a2t_proof.py`
- `output/routeA24_a2t_proof.json`
- this report.

---

## 0. Summary

1. **a2t_a15 all-k theorem — PROVED.**
   For the return words `w_0=y`, `w_{k+1}=T_{s_k}(w_k^2)` (where `s_k`
   is a letter moved by the root transposition of `w_k`), one has for
   all `k≥1`:
   - `root(w_k)` is a transposition;
   - `#y(w_k)` is odd;
   - the unique fixed letter is `f_k=1` for odd `k`, `f_k=0` for even
     `k` (alternating root transpositions `(2,1,0)` and `(0,2,1)`);
   - **`Q_{f_k}(w_k)=0` for all `k≥1`.**
   Consequently, by the proved parity conservation law (A13) and RA37
   (A10, PROVED), `ord_n(y)≥2^n` for all `n`, so `y` has infinite
   order and the a2t_a15 group is **infinite** (this was the remaining
   RA37 hypothesis; now proved).
2. **Proof structure: two finite lemmas plus induction.**
   - **Lemma 1 (PROVED).** For every word `w` over `{x,y}` and every
     `a∈{0,1,2}`, the section transducer `T_a(w):=Sec_a(w)` satisfies
     `T_a²(w)=w`. Proved by a 6-case check of the state transition:
     with `v=s⊕[q=2]`, `σ_v(q)=σ_s(q)` and `Sec_s(q)=v`, so the
     second pass retraces the first state sequence and recovers `w`.
   - **Lemma 2 (PROVED, finite-state certificate).** If `root(w)` is a
     transposition fixing `f`, and some first-level section `T_a(w)`
     has trivial root permutation, then `a=f`. Proved by the exact
     finite transition on depth-1 root portraits `(ρ;R_0,R_1,R_2)`:
     all `48` reachable states (under letter appending) were verified,
     with 0 violations; the transition rule was checked against direct
     computation for all words of length `≤6`.
   - **Induction.** At step `k→k+1`, `w_{k+1}=T_s(w_k²)`, so
     `T_s(w_{k+1})=T_s²(w_k²)=w_k²` (Lemma 1) has trivial root.
     Using the parity law (`sum_a Q_a(w_k)=#x(w_k)=#y(w_k)=1 mod2` for
     even length) and the induction hypothesis `Q_f(w_k)=0`, the two
     moved-letter section parities sum to `1`, so
     `sign(root(w_{k+1}))=1` and `root(w_{k+1})` is a transposition.
     Lemma 2 then forces the new fixed letter `f_{k+1}=s`, and
     `Q_{f_{k+1}}(w_{k+1})=sign(root(T_s(w_{k+1})))=sign(root(w_k²))=0`.
     Base `k=1`: `w_1=xy`, root fixes `1`, `Q_1(w_1)=0`, `#y=1`.
3. **Computational confirmation through k=16.**
   An O(L) section routine generated `w_k` through `k=16` (length
   `65536`) and verified `Q_fixed(w_k)=0` for every `k=1..16`, odd
   `#y` and alternating transposition roots. The full aggregate
   profile `(root, ypar, C mod2)` is period-2 from `k=2` through
   `k=16` (see table); the `C mod2` part remains COMPUTATIONAL for all
   `k`, while its `root`/`ypar` parts and `Q_fixed` are now PROVED.
4. **CSP / Basilica / optional a3 auxiliary.** No new proof idea
   succeeded: GS3 r=3 still level-4 containment only; FG/Grigorchuk
   open; Basilica WB-R open; a3_cafed exact `|G_n|` formula/AB all-k
   remains open auxiliary (A23 already settled infinity, `G''`
   abelian, `ell(G)=3`).

---

## 1. a2t_a15 automaton and section transducers

States `x=0,y=1`; alphabet/inputs `{0,1,2}`.
\[
\sigma_x=(2,0,1)= (0\,2\,1),\qquad
\sigma_y=(0,2,1)=(1\,2),
\]
\[
\Sec_x=(x,x,y)=(0,0,1),\qquad
\Sec_y=(y,y,x)=(1,1,0).
\]
Thus for a positive word `w` and input `a`,
\[
T_a(w):=\Sec_a(w),\qquad
\Sec_s(q)=s\oplus[q=2],\qquad
q_{\mathrm{new}}=\sigma_s(q).
\]
The root sign of a word equals `#y(w) mod 2` (`σ_x` is even, `σ_y`
is odd), so the parity `Q_a(w)` of the y-count of `T_a(w)` is the
sign of the root permutation of `T_a(w)`.

---

## 2. Lemma 1: `T_a²=id` — PROVED

Scan `w` from right to left maintaining state `q` (starting `a`).
At a letter `s∈{x,y}` the output letter is
\[
v=\Sec_s(q)=s\oplus[q=2]
\]
and the next state is `σ_s(q)`. The six-case check
(`s∈{x,y}`, `q∈{0,1,2}`) gives the identity
\[
\sigma_v(q)=\sigma_s(q)\qquad\text{for all }s,q.
\]
Since the output letter `v` of the first pass is exactly the input
letter of the second pass, the second pass `T_a` starts with the same
state `a`, and by induction over positions has the same state
sequence `q_j` as the first pass. Its output at that position is
`v⊕[q_j=2]=s`, recovering `s`. Hence `T_a(T_a(w))=w`.

The script verifies all 6 cases (`six_case_ok=True`) and checks
`T_a²(w)=w` for every word of length `≤5` (0 failures).

---

## 3. Lemma 2: transposition-root trivial-section lemma — PROVED

Define the depth-1 root portrait of a word `w`:
\[
\Pi(w)=(\rho(w);\,R_0(w),R_1(w),R_2(w)),\qquad
R_a(w)=\mathrm{root}(T_a(w)).
\]
Appending a letter `l∈{x,y}` updates
\[
\rho(wl)=\rho(w)\circ\sigma_l,
\]
\[
R_a(wl)=R_{\sigma_l(a)}(w)\circ\sigma_{\Sec_l(a)}
\qquad(a=0,1,2).
\]
This transition was checked against direct computation for all `127`
words of length `≤6` (0 mismatches). Starting from
`(id; id,id,id)` for the empty word, breadth-first exploration reaches
exactly **48 states** (6 possible `ρ` times 8 possible section-root
patterns). Exhaustive check over all 48 reachable states gives **0
violations** of:
> If `ρ` is a transposition with unique fixed letter `f`, and
> `R_a=id` for some `a`, then `a=f`.

This is a finite-state proof valid for all words over `{x,y}`.

---

## 4. All-k theorem for `Q_fixed(w_k)`

Recall `w_0=y`, `w_{k+1}=T_{s_k}(w_k²)`, where `s_k` is a cycle
letter of the root transposition of `w_k` (the return recursion uses
`Sec_{s_k}(w_k²)`, with `s_k` the first letter of the transposition
cycle found by the recursion). Write `T_a=T_{\cdot}` for `Sec_a`.

**Parity law (A13, PROVED).** For every word `w`,
\[
\sum_{a=0}^2 \#y(T_a(w)) \equiv \#x(w) \pmod2
\]
and hence `∑_a Q_a(w) ≡ #x(w) mod2`. For `k≥1`, `|w_k|=2^k` is
even, so `#x(w_k)≡#y(w_k) mod2` and
\[
\sum_{a=0}^2 Q_a(w_k)\equiv \#y(w_k)\pmod2.
\]

**Inductive claim.** For every `k≥1`, `root(w_k)` is a
transposition with fixed letter `f_k`, `#y(w_k)` is odd, and
`Q_{f_k}(w_k)=0`.

**Base `k=1`.** `w_1=xy`, root `(2,1,0)` (transposition fixing
`1`), `#y(w_1)=1`, and direct computation gives `T_1(w_1)=yy` whose
root is identity, so `Q_1(w_1)=0`.

**Step.** Assume the claim at `k≥1`. Let `f=f_k` and let `{p,q}`
be the two moved letters of `ρ_k`. Let `s=s_k∈{p,q}` and let `r` be
the other moved letter. By the concatenation formula,
\[
w_{k+1}=T_s(w_k^2)=T_r(w_k)\,T_s(w_k)
\]
(up to the fixed composition convention; root signs of products add),
so
\[
\operatorname{sign}(\rho_{k+1})=Q_r(w_k)+Q_s(w_k)\pmod2.
\]
By the parity law and induction,
\[
Q_p(w_k)+Q_q(w_k)=\sum_a Q_a(w_k)-Q_f(w_k)
\equiv 1-0=1\pmod2.
\]
Thus `sign(ρ_{k+1})=1`, so `ρ_{k+1}` is an odd permutation in `S3`,
i.e. a transposition. In particular `#y(w_{k+1})` is odd.

By Lemma 1 applied to the word `w_k²`,
\[
T_s(w_{k+1})=T_s(T_s(w_k²))=T_s²(w_k²)=w_k².
\]
The root permutation `.root(w_k²)` is `ρ_k²=id`, so the section
`T_s(w_{k+1})` has trivial root. Since `ρ_{k+1}` is a transposition,
Lemma 2 forces `s=f_{k+1}` (the unique fixed letter of `ρ_{k+1}`).
Therefore
\[
Q_{f_{k+1}}(w_{k+1})
=\operatorname{sign}(\operatorname{root}(T_s(w_{k+1})))
=\operatorname{sign}(\operatorname{root}(w_k²))
=0,
\]
because `w_k²` has an even number of `y` letters (`2#y(w_k)`).
This proves the claim for `k+1`.

The fixed letter alternates:
`w_1` fixes `1`; if `w_k` fixes `1`, its cycle is `{0,2}` so
`s_k=0` and `f_{k+1}=0`; if `w_k` fixes `0`, its cycle is `{1,2}`
so `s_k=1` and `f_{k+1}=1`. Thus roots alternate between `(2,1,0)`
(odd `k`) and `(0,2,1)` (even `k`) for `k≥1` (as observed).

**Consequence for infinity (RA37).** Since every `w_k` has a
nontrivial root permutation (a transposition), RA37 (A10, PROVED) gives
\[
\operatorname{ord}_n(y)\ge 2^n\quad\text{for all }n,
\]
hence `y` has infinite order and the a2t_a15 group is infinite.
(The RA37 hypothesis was the missing all-`k` root-permutation input;
it is now PROVED.)

---

## 5. Extended computational profile through `k=16`

Using an O(L) exact section-at-letter routine (`w_k` length `2^k`),
verified `k=0..16`:

| k | root | ypar | `C mod2` | fixed | `Q_fixed` |
|---|---|---|---|---|---|
| 0 | `(0,2,1)` | 1 | `(0,0,1)` | 0 | 1 |
| 1 | `(2,1,0)` | 1 | `(0,1,1)` | 1 | 0 |
| 2 | `(0,2,1)` | 1 | `(1,1,0)` | 0 | 0 |
| 3 | `(2,1,0)` | 1 | `(0,1,1)` | 1 | 0 |
| 4 | `(0,2,1)` | 1 | `(1,1,0)` | 0 | 0 |
| 5 | `(2,1,0)` | 1 | `(0,1,1)` | 1 | 0 |
| 6 | `(0,2,1)` | 1 | `(1,1,0)` | 0 | 0 |
| 8 | `(0,2,1)` | 1 | `(1,1,0)` | 0 | 0 |
| 10 | `(0,2,1)` | 1 | `(1,1,0)` | 0 | 0 |
| 12 | `(0,2,1)` | 1 | `(1,1,0)` | 0 | 0 |
| 14 | `(0,2,1)` | 1 | `(1,1,0)` | 0 | 0 |
| 15 | `(2,1,0)` | 1 | `(0,1,1)` | 1 | 0 |
| 16 | `(0,2,1)` | 1 | `(1,1,0)` | 0 | 0 |

`Q_fixed(w_k)=0` for every `k=1..16`; full aggregate profile
`(root,ypar,C mod2)` is period-2 for `k≥2` through 16. The `root` and
`ypar` alternation and `Q_fixed=0` are now PROVED for all `k`; the
`C mod2` vector period-2 statement remains COMPUTATIONAL for all `k`
(not needed for the infinity proof).

---

## 6. CSP, Basilica, optional a3 auxiliary

No new proof was obtained:
- **CSP:** GS3 r=3 still has only the level-4 finite-quotient
  containment `St(3)_4≤G_4''`; no structural lift to infinite `G`.
  FG r=3 and Grigorchuk r=4 remain OPEN after prior light timeouts.
- **Basilica WB-R:** `ell_{n+3}≥ell_n+2` remains GOAL; the
  abelianization data `|B_n^{ab}|=2^n` (`n≤6`) was not converted into
  a depth increment.
- **a3_cafed optional:** A23 already proved `D_m=<<S>>` normal
  elementary abelian order `2^m`, `G` infinite, `G''` abelian,
  `G'''=1`, `ell(G)=3`; exact `|G_n|` formula and all-k `AB` order
  remain open auxiliary.

---

## 7. Adversarial audit

1. **Lemma 1 (`T_a²=id`) is exact and universal** for positive words
   over `{x,y}`; the six-case check covers all `s∈{x,y}`, `q∈{0,1,2}`
   and gives both output and state identity. No negative letters
   occur in `w_k` or its positive sections.
2. **Lemma 2 is a genuine finite-state proof.** The portrait
   transition rule was verified directly for all words length `≤6`
   and is exact by induction on word length; BFS reaches all 48
   possible reachable portraits from the empty word. Checking the
   stated property on all 48 states proves it for every word, not just
   small lengths.
3. **Induction uses parity law only for even-length words.** For
   `k≥1`, `|w_k|=2^k` is even, so `#x≡#y mod2`. The base `k=0`
   (`w_0=y`, length 1) has `Q_fixed=1` and special parity; the
   induction starts at `k=1`, where the claim is checked directly.
   The recursion's choice of `s_k` as a moved letter is valid because
   `ρ_k` is proved to be a transposition at every `k≥1`.
4. **RA37 consequence** uses the PROVED RA37 lemma from Route A10;
   it gives `ord_n(y)≥2^n` and hence `G` infinite. No additional
   hypothesis remains on the root-permutation sequence.
5. **What is NOT proved:** full aggregate profile `C mod2` period-2
   for all `k` (only `root`, `ypar`, and `Q_fixed` are proved; `C`
   verified through `k=16`). CSP/Basilica unchanged; finite-level
   containment is not infinite CSP; WB-R unproved.
6. **CPU light:** all Route A24 computations are pure Python on words
   of length at most `2^16=65536`; no heavy jobs.

---

## 8. Reproducibility pointers

- `scripts/routeA24_a2t_proof.py` ->
  `output/routeA24_a2t_proof.json`: Lemma 1 six-case check and
  small-word test; 48-state portrait automaton and Lemma 2 check;
  proof-step record; extended `k=0..16` profile rows and period-2
  check; CSP/Basilica/optional notes.
- Read-only sources: `results/atlas/automata2t_sweep.json`,
  `docs/agent_routeA10_report.md` (RA37),
  `docs/agent_routeA13_report.md` (parity law).
