# Route A22 report: a3_cafed exact diagonal depth-3 sections, finite structural formulas, and AB infinite-order evidence (2026-12-17)

Scope: follow-up to Route A21.
Priorities:
(1) attack DIAG3 / `G''` abelianity by deriving symbolic depth-3
section behavior of conjugates of `T=(S,S)`, `U=[C,A]`,
`V=[C,A']`, `W=[U,V]`; prove `G_n''` diagonal abelian all `n` or find
a triple-commutator witness `G'''≠1`;
(2) try to prove `G` infinite all `n` from structural recursion /
level orders;
(3) a2t_a15 all-k only if new idea; CSP/Basilica unchanged.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. Light single-threaded computations; no shared docs
edited.

New files:
- `scripts/routeA22_a3cafed_sections.py`
- `output/routeA22_a3cafed_sections.json`
- this report.

---

## 0. Summary

1. **Exact infinite-group diagonal depth-3 sections — PROVED.**
   With `X=[T,U]` and `W=[U,V]`, exact section-word BFS proves all
   eight depth-3 sections of each of
   \[
   X,\ W,\ X^A,\ X^C,\ X^S,\ W^A,\ W^C,\ W^S
   \]
   are equal as **elements of the infinite group** (not merely as
   permutations at finite levels). For example the section-difference
   checks for `W` and `X` terminate with 4–192 states, all identity.
   Thus `X,W` and these conjugates lie in the diagonal subgroup
   `D_3={g∈St(3): all eight depth-3 sections equal}`.
2. **Exact commutator identities — PROVED / bounded.**
   - `[T,A]=[T,S]=1`, `[T,C]≠1`, `[T,T^C]=1` (so `T` commutes with
     its `A`,`S`, and `C`-conjugates);
   - `[W,X]=1`, `[W,[W,U]]=1`, `[X,[X,A]]=[X,[X,C]]=[X,[X,S]]=1`;
   - common sections `sW,sX` satisfy `[sW,sX]=1` and
     `[sW,sW^S]=1` exact; `[sW,sW^A]`, `[sW,sW^C]` hit cap 400
     (inconclusive, not false).
   No nontrivial triple commutator (`G'''` witness) was found.
3. **Finite-level structural pattern through level 13 — COMPUTATIONAL.**
   GAP permutation groups give
   \[
   |G_n|=2^{n+2+\lfloor\log_2(n-1)\rfloor}\quad(3\le n\le 13),
   \]
   equivalently `log2|G_n| = 1,3,6,7,9,10,11,12,14,15,16,17,18`;
   \[
   |G_n''|=2^{n-3},\qquad
   \log_2|G_n'/G_n''|=2+\lfloor\log_2(n-1)\rfloor,\qquad
   |G_n/G_n'|=2^3
   \]
   for the same range; `G_n'''=1` for `n≤13`.
   At `m=4,5,6`, the diagonal common-section subgroup
   `D_m≤G_m` is normal elementary abelian of order `2^m`, contains
   `G_m''`, and `G_m/D_m` is dihedral of order `8,16,16`
   (`SmallGroup(8,3)`, `SmallGroup(16,7)`). For `m=4,5`,
   `D_m=<S>^G` (normal closure of `S=BC`, order `16,32`, index `8,16`);
   `D_m` contains `S,T` but not `A,B,C,U`, with
   `log2|D_m∩G_m'|=m-1`.
4. **Infinitude via `AB`: strong evidence, not yet proved.**
   `ord_n(AB)=2^{1+\lfloor\log_2 n\rfloor}` verified for `n=1..16`
   (values `2,4,4,8,8,8,8,16,16,16,16,16,16,16,16,32`). At level
   `2^k`, `(AB)^{2^k}` flips the last bit of every word (all
   `2^{2^k-1}` depth-`(2^k-1)` sections have swap root) for `k=1,2,3`,
   and the root-parity profiles are affine in the vertex bits at
   depths tested. This would prove `AB` infinite order, hence `G`
   infinite, if proved for all `k`; the all-`k` induction is **GOAL**.
   Equivalently, the structural conjecture above (unbounded `|G_n|`,
   `G_n'''=1` all `n`) remains CONDITIONAL/GOAL.
5. **`G''` abelianity — still OPEN** (no triple witness, no all-`n`
   diagonal proof). a2t_a15 / CSP / Basilica unchanged.

---

## 1. Exact depth-3 diagonal sections

The structural form is `A=(C,SC)`, `C=(A,A)`, `S=(1,1)σ`,
`A'=SAS=(SC,C)`, `T=AA'=(S,S)`, `U=[C,A]`, `V=[C,A']=SUS`,
`W=[U,V]`, `X=[T,U]`. Since `T,U∈G'`, both `X,W∈G''`, and from A21
`G''≤St(3)`.

Using the exact section-word checker on the infinite group (states are
reduced words; a root-permutation witness disproves identity; BFS
exhaustion proves identity):

- For each of `X, W, X^A, X^C, X^S, W^A, W^C, W^S`, all seven
  section-difference words `s_0 s_i^{-1}` (`i=1..7`) return
  `identity=True` (state counts at most 192 for `W^A`, much less for
  `X`). Hence all eight depth-3 sections are equal as elements of `G`
  and each listed element belongs to the diagonal subgroup `D_3`.
- These are exact infinite-group identities, unlike A21's finite-level
  permutation observation. They concern only the listed elements, not
  all of `G''`.

The common depth-3 sections `sW,sX` (words of lengths 32 and 20) are
distinct and satisfy `[sW,sX]=1` exact (255 states) and
`[sW,sW^S]=1` exact (255 states). Checks `[sW,sW^A]`,
`[sW,sW^C]` hit cap 400 without a witness; they are inconclusive.

---

## 2. Exact commutator checks

The script records (caps 400/1000):

| identity | result | states |
|---|---|---|
| `[T,A]` | True | 13 |
| `[T,S]` | True | 13 |
| `[T,C]` | False | 7 |
| `[T,T^C]` | True | 31 |
| `[W,X]` | True | 415 |
| `[W,[W,U]]` | True | 895 |
| `[X,[X,A]]` | True | 415 |
| `[X,[X,C]]` | True | 175 |
| `[X,[X,S]]` | True | 79 |
| `[sW,sX]` | True | 255 |
| `[sW,sW^S]` | True | 255 |
| `[sW,sW^A]` | None (cap) | 401 |
| `[sW,sW^C]` | None (cap) | 401 |

Here `[W,[W,U]]∈G'''` since `W∈G''` and `[W,U]∈G''` (normality of
`G''`), and `[X,[X,g]]∈G'''`; all tested candidates are trivial. No
nontrivial triple commutator was found. `[T,A]=[T,S]=1` is exact
(hence `T^A=T^S=T`), while `[T,C]≠1`.

The normal structure of `G'` (A20) is `G'=normal closure(T,U)`. A
complete normal-generator proof of `G''≤D_3` still requires control
of all `[T^g,U^h]`, `[U^g,U^h]`, etc.; checking the `A,C,S`-conjugates
of `X,W` is necessary evidence but does not close the induction,
especially since `D_3` is not proved normal in `G`.

---

## 3. Finite-level structure (GAP, levels ≤ 13)

Exact permutation-group computations (small 2-groups, degrees
`2^n≤8192`, single-threaded, light) give:

- `log2|G_n|` for `n=1..13`:
  `1,3,6,7,9,10,11,12,14,15,16,17,18`.
  For `3≤n≤13`, this fits `n+2+⌊log2(n-1)⌋`.
- Derived series logs `[G_n, G_n', G_n'', ...]`:
  - `n=3`: `[6,3,0]`;
  - `n=4..13`: `G_n''` logs `1,2,3,4,5,6,7,8,9,10` (`=n-3`);
  - `G_n'/G_n''` logs `3,3,4,4,4,4,5,5,5,5,5` (`=2+⌊log2(n-1)⌋`);
  - `|G_n/G_n'|=8` for `n≥3`; `G_n'''=1` for all `n≤13`.
- `G_n''` is elementary abelian (`C2^{n-3}` verified at `n=7,8,9` in
  A20/A21; order recurrence `|G_n''|=8|G_{n-3}''|` fits through 13).

### Diagonal subgroup `D_m`

GAP extraction of `G_{m+3}''` generators and their common depth-3
sections gives, for `m=4,5,6`:

- `D_m` is elementary abelian of order `2^m`, **normal** in `G_m`;
- `G_m''≤D_m`, and `log2|D_m∩G_m'|=m-1`;
- `G_m/D_m` has order `8,16,16` and is dihedral:
  `SmallGroup(8,3)=D8`, `SmallGroup(16,7)=D16`;
- `D_m` contains `S` and `T`, but not `A,B,C,U`;
- `D_m` is not contained in `St(1)` or `G_m'`;
- at `m=4,5`, `D_m` equals the normal closure `<<S>>` of `S=BC`
  (orders `16,32`, indices `8,16`); `m=6` normal-closure computation
  was not run.

The quotient identification `G_m/D_m≈D_{2^{2+⌊log2(m-1)⌋}}` and
`D_m=<<S>>` suggest the structural recursion: killing `S=BC` imposes
`B=C`, leaving two involutions `A,B` whose quotient is dihedral; the
normal closure of `S` is an elementary abelian 2-group containing
`G_m''`. If proved for all `m`, this gives:

- derived length ≤3 for all `G_m` and `G` (since dihedral quotients
  are metabelian and `D_m` abelian), hence `G'''=1`, and `G4''≠1`
  gives `ell(G)=3` if `G` infinite;
- unbounded `|G_m|` (via unbounded dihedral quotient or diagonal
  orders), hence `G` infinite.

**Status: COMPUTATIONAL for m≤6 / n≤13; structural conjecture is
CONDITIONAL/GOAL for all n.**

---

## 4. Infiniteness evidence: element `AB`

Permutation orders in `G_n` computed for `n=1..16` (degree up to
`2^16=65536`, still light):

\[
\operatorname{ord}_{G_n}(AB)=2^{1+\lfloor\log_2 n\rfloor}
\]

(values `2,4,4,8,8,8,8,16,16,16,16,16,16,16,16,32`).

At `n=2^k`, `(AB)^{2^k}` acts on level `2^k` as the permutation
flipping the last bit of every word (`2^{2^k-1}` disjoint
transpositions). Equivalently all `2^{2^k-1}` depth-`(2^k-1)`
sections have swap root permutation; verified exactly for `k=1,2,3`
(vertices 2,8,128). Root-parity vectors of depth-`d` sections of
`(AB)^m` are affine-linear in the vertex bits in the small-depth
tables checked, and `x=AB` has sections `BA,CA`, with `x²` root
identity and sections `q0=CABA`, `q1=BACA`; powers of `x²` square
their sections.

If one proves for all `k` that `(AB)^{2^k}` is nontrivial at level
`2^k` (e.g. by an induction on the section recursion), then `AB` has
infinite order and `G` is infinite. The all-`k` induction was not
completed in this route; status **CONDITIONAL / GOAL**, with
COMPUTATIONAL verification through `k=3` / `n=16`.

---

## 5. a2t_a15, CSP, Basilica

No new all-k idea was pursued for a2t_a15; status unchanged:
aggregate profile period-2 and `Q_fixed=0` through `k=10`; richer
descriptor conflict persists. CSP and Basilica WB-R unchanged (GS3
r=3 level-4 containment only; FG/Grigorchuk open; Basilica WB-R
GOAL).

---

## 6. Adversarial audit

1. **Exact diagonal results are exact but partial.** They establish
   `X,W` and their `A,C,S`-conjugates lie in `D_3`. They do **not**
   show all of `G''` lies in `D_3`: `D_3` was not proved normal in
   `G`, and the full normal closure of `X,W` includes further
   conjugates/commutators. Do not state `G''≤D_3` as proved.
2. **`D_3` subgroup claim:** if `g,h∈D_3` with common sections `x,y`,
   then `(gh)_v=x y` for all `v` (both fix level 3), so `D_3` is a
   subgroup; diagonal equality is preserved under product when both
   factors are diagonal, but not automatically under conjugation by
   arbitrary `G` (conjugating permutes vertices and twists by varying
   sections). This is the obstruction to normality.
3. **Finite-level formulas are empirical.** `|G_n|`, derived series
   logs and `G_n'''=1` are computed only through `n=13`; the
   `floor(log2)` formula is a pattern, not a theorem. `G_m/D_m`
   dihedral identification is computed only `m=4,5,6`.
   `D_m=<<S>>` checked only `m=4,5`; `m=6` was skipped.
4. **Cap-limited checks are inconclusive.** `[sW,sW^A]`,
   `[sW,sW^C]` returned `None` at cap 400; not evidence of
   noncommutativity. No triple-commutator witness was found, and
   `G_n'''=1` through 13 is finite-level evidence only.
5. **An earlier exploratory GAP `NormalClosure` batch at levels 6,7
   timed out (exit 143) and was abandoned**; it produced no result
   and is not used. Subsequent GAP runs were small DerivedSubgroup /
   permutation computations (levels ≤13, degree ≤8192) and the
   `m=4,5` normal-closure checks (degrees 16,32).
6. **`ord_n(AB)` formula** verified through `n=16`;
   `(AB)^{2^k}` flip-last-bit verified `k=1,2,3`. Full induction for
   all `k` is still missing; no claim of proved infinity.
7. **CPU light:** all scripts are pure single-threaded Python plus
   small GAP calls; no heavy background jobs remain.

---

## 7. Reproducibility pointers

- `scripts/routeA22_a3cafed_sections.py` ->
  `output/routeA22_a3cafed_sections.json`: exact section-word BFS
  checks (diagonal depth-3 sections, commutator identities),
  permutation-order table for `AB` through `n=16`, root-parity profile
  checks `k=1,2,3`, hardcoded GAP finite-level and `D_m` data.
- Read-only sources: `results/atlas/automata3_sweep.json`,
  `output/routeA21_a3cafed_diag.json`.
