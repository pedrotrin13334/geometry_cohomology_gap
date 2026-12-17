# Route A21 report: a3_cafed G″ ≤ St(3), diagonal depth-3 sections, and induction hypothesis (2026-12-17)

Scope: follow-up to Route A20.
Key observation: `π_n(G'')=G_n''`; proving `G_n''` abelian for all `n`
proves `G'''=1` and `ell(G)=3`. Priorities:
(1) inductive/section-recursion proof that `G_n''` is abelian
(elementary abelian) for all `n`, or a triple-commutator witness;
(2) prove `G` infinite for all `n`;
(3) a2t_a15 / CSP / Basilica unchanged.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs edited; light single-threaded
computations.

New files:
- `scripts/routeA21_a3cafed_diag.py`
- `output/routeA21_a3cafed_diag.json`
- this report.

---

## 0. Summary

1. **`G'' ≤ St(3)` — PROVED.**
   The level-3 quotient has order 64 and derived series `[64,8,1]`
   (exact small GAP/permutation computation), so `G_3''=1`. Since
   `π_3(G'') = (π_3(G))'' = G_3'' = 1`, one has
   \[
   G''\le \operatorname{St}_G(3).
   \]
   Hence the depth-3 section homomorphism `ψ_3: St(3) → G^8` is
   injective on `G''`.
2. **Finite-level diagonal depth-3 structure — COMPUTATIONAL.**
   For `n=7,8,9`, generators of `G_n''` were extracted by GAP; every
   such generator has all eight depth-3 sections equal to a single
   permutation `h` on level `n-3`. The common sections generate an
   **elementary abelian** subgroup `D_{n-3} ≤ G_{n-3}` of order
   `2^{n-3}`:
   - `n=7`: `D_4` order 16, rank 4;
   - `n=8`: `D_5` order 32, rank 5;
   - `n=9`: `D_6` order 64, rank 6.
   Note these `D_m` are **not** `G_m''` (depth-3 sections of `G_n''`
   generators were checked not to lie in `G_{n-3}''`); they are larger
   elementary abelian subgroups of `G_m`.
3. **Proposed induction `DIAG3` — CONDITIONAL / GOAL.**
   If for all `n>=4` one can prove:
   - `ψ_3(G_n'')` is diagonal `(h,...,h)` with `h` in an elementary
     abelian subgroup `D_{n-3} ≤ G_{n-3}`, and
   - the base subgroups `D_0,...,D_3` are abelian,
   then `G_n''` is isomorphic to `D_{n-3}` (via injective `ψ_3`), hence
   abelian for all `n`; therefore `G'''=1` and `ell(G)<=3`. Since
   `G_4''≠1` at level 4, `ell(G)=3`.
   The diagonal property is verified only at levels `n=7,8,9`
   (generators), not proved symbolically for all `n`. No triple
   commutator witness was found (`G_n'''=1` through `n=11`).
4. **[U,V] and commutator checks.** From A20, `U=[C,A]`, `V=[C,A']`
   lie in `G'`; `W=[U,V]∈G''` is **nontrivial** (exact BFS). Partial
   exact check `[W,SWS]=1` (175 states); `[W,AWA]`, `[W,CWC]` exceeded
   a small cap 400 (inconclusive). No witness of `G'''≠1`.
5. **Infiniteness / other status.**
   - Exact level orders `n=1..11`:
     `2,8,64,128,512,1024,2048,4096,16384,32768,65536`
     (log2 `1,3,6,7,9,10,11,12,14,15,16`), so growth continues through
     `n=11`, but no all-`n` recurrence/lower bound is proved. G still
     open finite vs infinite.
   - Exact relators `(ABC)^4=1`, `(ABCAB)^4=1`; reduced-P search
     through syllable 13 found no further relator at level 8; `G` is
     a proper quotient of the virtually free amalgam
     `P=D8 *_C2 (C2^2)`. `G=P2` unproved; D10 D-A' candidate open.
   - **a2t_a15 / CSP / Basilica** unchanged: profile period-2 and
     `Q_fixed=0` through `k=10`; GS3 r=3 level-4 containment only;
     FG/Grigorchuk open; Basilica WB-R open.

---

## 1. Proof that `G'' ≤ St(3)`

Exact finite quotient data: `G_3` has order `64` and derived series
`[64,8,1]` (`G_3''=1`, `ell_3=2`). The level projection
`π_3: G → G_3` is surjective and commutes with derived subgroups:
`π_3(G'') = (π_3(G))'' = G_3'' = 1`. Therefore
`G'' ≤ ker π_3 = St_G(3)`. QED.

Consequently every element of `G''` fixes all vertices of levels
`0,1,2,3`, and its action on level `n≥3` is determined by its eight
depth-3 sections `(g_v)_{v∈L_3} ∈ G^8`.

---

## 2. Diagonal depth-3 section observation

GAP extracted `GeneratorsOfGroup(G_n'')` for `n=7,8,9` (small
2-groups of orders `2048, 4096, 16384`). For each generator, the
actions on the eight depth-3 subtree blocks (each a permutation of
level `n-3`) were computed:
- all eight sections of a generator are equal;
- hence every element of `G_n''` has the form `(h,h,...,h)` for a
  single `h ∈ G_{n-3}`;
- the set of common sections generates a subgroup `D_{n-3}` of
  `G_{n-3}` of order `2^{n-3}` and elementary abelian type:
  `D_4 ≅ C_2^4`, `D_5 ≅ C_2^5`, `D_6 ≅ C_2^6`.

Independent check: the sections do **not** lie in `G_{n-3}''`
(0 out of 32/40/48 generator-sections were in `G_4''`, `G_5''`,
`G_6''` respectively). Thus `D_m` is a distinct, larger elementary
abelian subgroup of `G_m`.

This matches the finite-level ranks `|G_n''|=2^{n-3}` and
`G_n'''=1` through `n=11` (e.g. level 10-11 derived series
`[32768,4096,128,1]`, `[65536,8192,256,1]`).

---

## 3. Induction hypothesis and obstruction to proof

**DIAG3 (CONDITIONAL/GOAL).** For all `n≥4`, the image
`ψ_3(G_n'')` is diagonal with common section in an elementary abelian
subgroup `D_{n-3} ≤ G_{n-3}`.

If DIAG3 holds for all `n` and base `D_0..D_3` are abelian, then
`G_n'' ≅ D_{n-3}` is abelian for all `n`; hence `π_n(G''')=G_n'''=1`
for all `n`, so `G'''≤∩_n St(n)=1` by faithfulness. Since `G_4''≠1`,
`ell(G)=3`, i.e. `G` is solvable of derived length 3.

What is missing for a proof:
- `ψ_3` is a homomorphism only on `St(3)`; to show diagonalness for
  all commutators generating `G''`, one needs control of depth-3
  sections of conjugates of `T=(S,S)` and `U`, which are not in
  `St(3)`. The finite diagonal pattern has no symbolic derivation yet.
- The exact identity `[W,SWS]=1` supports commutativity among some
  conjugates of `W=[U,V]`, but `[W,AWA]` and `[W,CWC]` did not
  terminate under cap 400, so no complete commutator check of `G''`
  is available.
- No triple commutator witness (for `G'''≠1`) was found.

---

## 4. Infiniteness and quotient status

- Level orders through `n=11`: `2,8,64,128,512,1024,2048,4096,
  16384,32768,65536`. The log2 exponent sequence is
  `1,3,6,7,9,10,11,12,14,15,16`; growth continues through `n=11` but
  no all-`n` lower bound/proof of infinitude is obtained.
- Exact relators in the amalgam presentation:
  `(ABC)^4=1` and `(ABCAB)^4=1`; `G` is a strict quotient of
  `P=D8 *_C2 (C2^2)`. Reduced-P word search through syllable 13
  (6556 candidates) finds no additional relator of letter length
  >20 visible at level 8. The presentation `P2` with both relators has
  no light GAP order verdict. `G=P2` unproved.
- D10 D-A′ candidate: if `G` is infinite solvable length 3 it is
  virtually solvable (satisfies D-A′); if non-solvable and finite
  rigid stabilizers it would refute D-A′. Both remain open.

---

## 5. Adversarial audit

1. **`G''≤St(3)` is proved unconditionally** from the exact level-3
   quotient (`|G_3|=64`, `G_3''=1`). This is stronger than the earlier
   `G''≤St(2)` observation.
2. **Diagonal depth-3 sections are a finite-level observation**
   (`n=7,8,9` generators), not an infinite-group theorem. In
   particular, equality of sections as permutations on level `n-3`
   does not by itself prove equality as elements of `G`.
3. **`D_m ≠ G_m''`:** sections do not lie in `G_{m}''`; do not
   identify the two. `D_m` appears to be a new elementary abelian
   subgroup whose defining relations are not yet written down.
4. **No triple commutator witness:** cap-limited checks are
   inconclusive; `G_n'''=1` through `n=11` is finite-level evidence
   only.
5. **Infinitude unproved; `G=P2` unproved; D-A′ open.**
6. **CPU light:** all computations were tiny GAP groups
   (`order≤65536`, degree≤2048) and small Python checks; no heavy
   background jobs.

---

## 6. Reproducibility pointers

- `scripts/routeA21_a3cafed_diag.py` ->
  `output/routeA21_a3cafed_diag.json`: G''≤St3 proof note,
  finite-level G_n'' abelian types and diagonal depth-3 section data,
  DIAG3 hypothesis, exact checks inherited from Route A20, level data,
  statuses.
- Read-only sources: `output/routeA20_a3cafed_derived.json`,
  `results/atlas/automata3_sweep.json`.
