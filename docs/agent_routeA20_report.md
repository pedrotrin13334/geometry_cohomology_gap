# Route A20 report: a3_cafed G′/G″ structure and [U,V] ∈ G″; status (2026-12-17)

Scope: follow-up to Route A19 using `A=(C,SC)`, `C=(A,A)`,
`S=(1,1)sigma`, `A'=SAS`, `U=[C,A]`, `V=[C,A']`:
(1) determine whether `G''` is abelian (`ell(G)=3`) or `G'''≠1` via
exact identities/symbolic commutators; check `[U,V]∈G''` and
triviality/nontriviality of `G'''`;
(2) prove `G` infinite or find a finite-quotient obstruction;
(3) a2t_a15 and CSP/Basilica unchanged/new idea.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded
computations.

New files:
- `scripts/routeA20_a3cafed_derived.py`
- `output/routeA20_a3cafed_derived.json`
- this report.

---

## 0. Summary

1. **`[U,V]∈G''` and is nontrivial (PROVED).**
   `U=[C,A]` and `V=[C,A']` are commutators of elements of `G`, hence
   `U,V∈G'`, so
   \[
   W:=[U,V]\in [G',G']=G''.
   \]
   Exact section-word BFS shows `W≠1` in the infinite group (witness
   root permutation; in finite levels `W` is trivial for `n<=4` and
   has order 2 for `n=5..8`). Thus `G''≠1` (consistent with
   `ell>=3`), but `[U,V]` is only one element of `G''`; its
   nontriviality does not decide whether `G''` is abelian.
2. **Finite-level structure of `G''`: elementary abelian.**
   - Exact GAP `AbelianInvariants`:
     `G_7'' ≅ C_2^4` (order 16), `G_8'' ≅ C_2^5` (order 32),
     `G_9'' ≅ C_2^6` (order 64);
   - `|G_n''|=2^{n-3}` for `n=4..11` (from derived series sizes), and
     `G_n'''=1` (`ell_n=3`) through `n=11`.
   - Orders of `U,V` at levels `4..8`: `2,4,4,4,4`; `W`:
     `1,2,2,2,2`.
   So all finite quotients through level 11 are consistent with
   `ell(G)=3`, with `G''` an elementary abelian normal 2-subgroup of
   rank growing linearly in `n`.
3. **Partial exact commutator checks for `G''` abelianity.**
   The exact word checker verifies `[W, SWS]=1` (states 175).
   Checks of `[W, AWA]` and `[W, CWC]` exceeded a small BFS cap of
   400 states without finding a witness for either identity or
   nonidentity; no conclusion. A proof that all conjugates of `W` (and
   the rest of `G''`) commute, or a nontrivial triple commutator
   witness, remains **GOAL**.
4. **Structure of `G'` (PROVED).**
   `[S,A]=S A S A=A'A=(S,S)=:T`. Since `[S,C]=1`,
   `G'` is the normal closure of `T=(S,S)` and `U` (with `V=SUS`).
   `T` acts first on level 2; `U,V` act first on level 3; hence
   `G''` lies in `St(2)` (and its nontrivial elements start at level
   ≥3; `W` starts at level 5).
5. **Infinite/finite status and D-A′ (GOAL).**
   Exact level orders `n=1..11` are
   `2,8,64,128,512,1024,2048,4096,16384,32768,65536` (log2
   `1,3,6,7,9,10,11,12,14,15,16`), growing through `n=11`; no all-`n`
   lower bound is proved, so infiniteness is still open. `G` is a
   proper quotient of `P` with exact relators `(ABC)^4`,
   `(ABCAB)^4`; reduced-P search both through syllable 13 found no
   >length-20 relator; `G=P2` unproved. D10 D-A′ candidate remains
   open.
6. **a2t_a15 / CSP / Basilica unchanged.** Profile period-2 and
   `Q_fixed=0` through `k=10`; richer descriptor conflict persists.
   GS3 r=3 finite level-4 containment only; FG/Grigorchuk open;
   Basilica WB-R open.

---

## 1. Derived subgroup logic

### Proven inclusions and identities

Generators: `A,C,S` with `A^2=C^2=S^2=1`, `[C,S]=1`,
`A=(C,SC)`, `C=(A,A)`, `S=(1,1)sigma`, `A'=SAS`, `B=SC`.
From Route A19:
- `[A,A']=1` and `A A'=(S,S)=T`;
- `U=[C,A]`, `V=[C,A']` are nontrivial; `[U,V]=W` nontrivial;
- `K=St(1)=<A,A',C>` is not metabelian (`K''≠1`).

Proof of `W∈G''`:
- `U=[C,A]` with `C,A∈G ⇒ U∈G'`; `V=[C,A']=SUS∈G'`;
- hence `W=[U,V]∈[G',G']=G''`.

Exact BFS verifies `W` is identity? **No**: the word checker finds a
section with nontrivial root permutation, so `W≠1` in the infinite
group.

### Relation to `G'''`

`G'''=[G'',G'']`. Knowing `W=[U,V]≠1` only shows `G''` contains a
nontrivial element; it does not imply `G'''≠1` (which needs two
noncommuting elements of `G''`). Conversely, all finite quotients
through `n=11` have `G_n'''=1`, consistent with `G''` abelian.
Both outcomes remain open:
- `G'''=1`: would prove `ell(G)=3` (and, with an infinity proof,
  solvable length-3 quotient);
- `G'''≠1`: a witness commutator `[W, gWg^{-1}]` or another
  triple commutator would refute `ell=3`.

### Exact commutator checks

The script verifies `A^2,C^2,S^2,[C,S],[A,A']` identities and
`[U,V]` nonidentity. Additional exploratory exact checks:
- `[W, S W S]=1` (terminating BFS, 175 states);
- `[W, A W A]`, `[W, C W C]`: BFS hit cap 400 without a root witness;
  unresolved (not false, not true).

No triple commutator witness is obtained.

---

## 2. Finite-level data supporting `ell=3`

| n | `|G_n|` | log2 | derived series | `G_n''` type |
|---|---|---|---|---|
| 4 | 128 | 7 | `[128,16,2,1]` | C2 |
| 5 | 512 | 9 | `[512,64,4,1]` | C2? order4 |
| 6 | 1024 | 10 | `[1024,128,8,1]` | order8 |
| 7 | 2048 | 11 | `[2048,256,16,1]` | `C2^4` |
| 8 | 4096 | 12 | `[4096,512,32,1]` | `C2^5` |
| 9 | 16384 | 14 | `[16384,2048,64,1]` | `C2^6` |
| 10 | 32768 | 15 | `[32768,4096,128,1]` | order128 |
| 11 | 65536 | 16 | `[65536,8192,256,1]` | order256 |

`|G_n''|=2^{n-3}` for `n=4..11`; `G_n'''=1` throughout. `G_n''` is
elementary abelian at `n=7,8,9`; extrapolating suggests a coherent
elementary abelian normal subgroup of rank growing linearly in level,
which would give `G'''=1`, but no infinite-group proof is obtained.

Finite-level orders of elements:
- `ord_n(U)=ord_n(V)=2` at `n=4`, `4` at `n=5..8`;
- `ord_n(W)=1` at `n=4`, `2` at `n=5..8`.

---

## 3. Infiniteness and finite-quotient obstruction

Level orders strictly grow through `n=11` (log2
`1,3,6,7,9,10,11,12,14,15,16`), so if the growth continues `G` is
infinite. No all-`n` lower bound is proved; a finite quotient of order
at least `2^16` is not excluded. Exact relators known:
`(ABC)^4=1` (`(AS)^4=1`), `(ABCAB)^4=1` (`((AS)^2 C)^4=1`); reduced-P
search through syllable 13 (6556 candidates) finds no further relator
at level 8. `G` is a proper quotient of the virtually free amalgam
`P=D8 *_C2 (C2^2)`.

No finite-quotient obstruction (e.g. contradictory relator forcing
finiteness of bounded order) is found.

---

## 4. a2t_a15, CSP, Basilica status

- **a2t_a15:** aggregate parity profile period-2 through `k=10`;
  `Q_fixed=0` through `k=10`; richer descriptor
  `(D(w),D(Sec_0..2 w))` still has 1 conflict at length<=6; no
  all-k proof or counterexample.
- **CSP:** GS3 r=3 level-4 finite-quotient containment true; no
  structural infinite lift. FG r=3, Grigorchuk r=4 open.
- **Basilica WB-R:** `ell_{n+3}>=ell_n+2` verified `n=1..5`;
  `|B_n^{ab}|=2^n` (`n=1..6`); proof GOAL.

---

## 5. Adversarial audit

1. **`[U,V]∈G''` is exact logic**, but `G''` abelianity is not implied
   by `W≠1`. Do not present the finite-level `G_n'''=1` as proof of
   `G'''=1`.
2. **Cap-limited identity checks** (`[W,AWA]`, `[W,CWC]`) returned
   `None`; they are inconclusive, not evidence of non-
   commutativity.
3. **`G''≤St(2)`** follows from `T∈St(1)\St(2)` and `U,V∈St(2)\St(3)`
   with `St(2)/St(3)` abelian; no stronger containment in `St(3)`
   should be claimed from the data (`W` starts at level 5, but other
   `G''` elements act at level 4).
4. **Infinitude not proved**; level-order growth is finite-level data.
5. **D-A′** unresolved; no rigid-stabilizer proof.
6. **CPU light:** all checks were small-BFS or tiny GAP groups
   (orders ≤65536, degrees ≤2048); no heavy jobs.

---

## 6. Reproducibility pointers

- `scripts/routeA20_a3cafed_derived.py` ->
  `output/routeA20_a3cafed_derived.json`: exact identity checks
  (`A^2,C^2,S^2,[C,S],[A,A']` true; `[U,V]` false), level data,
  G_n'' abelian types, element orders, status notes.
- Read-only sources: `output/routeA19_a3cafed_structure.json`,
  `results/atlas/automata3_sweep.json`.
