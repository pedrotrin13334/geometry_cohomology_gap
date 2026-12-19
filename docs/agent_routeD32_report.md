# Route D32 report: D-A′ — M1, M2, L1 attempts (2026-12-18)

Scope: continuation of the general D-A′ gate in the binary finite-state/self-similar class. Read `docs/agent_routeD30_report.md`, `docs/agent_routeD28_report.md`, and the D-A′/D16/D17/D18/D27/D28/D30 ledger rows; no shared docs edited. All computations were light, single-threaded, inline Python (no scripts/files written, no heavy BFS/GAP). Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **PROVED + LEVEL-3 CERTIFICATE**, **COMPUTATIONAL**, **GOAL-HEURISTIC**.

**Headline.** General D-A′ remains **OPEN**. None of M1, M2, L1 closed. New negative/structural information: (1) Bellaterra is an exact binary VF non-elementary finite-rigid test with proper section group `K_0=K_1=H` of index 2, so M1 must allow proper `K_i`, not exclude it; (2) under `K_i=G` and trivial level-1 rigid stabilizers, `G` is isomorphic to its own index-2 subgroup and admits an injective non-surjective index-2 endomorphism, forcing vanishing of rational Euler characteristic and all L² Betti numbers (generalizing D30-1), but abstract countermodels such as `F_2×Z` show group theory alone is insufficient; (3) Bellaterra has nontrivial finite-level rigid stabilizers `R_n` through at least `n=10` while its discrete rigid stabilizers are trivial, confirming that finite-level persistence cannot decide L1; its inverse limit `\hat R` remains undecided.

---

## 1. Attempt 1 (M1): binary Goursat/Euler constraints and the Bellaterra sharp model

Let `G ≤ Aut(T_2)` be level-transitive and self-similar with finite rigid stabilizers. Put `S=St_G(1)`, `π_i:S→G` the section at vertex `i`, `K_i=π_i(S)`, and `R_i=rist_G(i)` (finite, `|R_i|=r_i`).

### Lemma D32-1 — **PROVED**

1. `ker π_0 = R_1`, `ker π_1 = R_0`; both finite.
2. `θ=(π_0,π_1):S↪K_0×K_1` is injective with subdirect image `L`. By Goursat, there are finite normal subgroups `P_0◁K_0`, `P_1◁K_1` (the coordinate-kernel images of `R_0,R_1`) with `K_0/P_0 ≅ K_1/P_1` and `L` the corresponding fiber product.
3. Each `K_i` is level-transitive. Conjugation by a root-swap `t=(a,b)σ∈G` sends `(x,y)∈L` to `(a y a^{-1}, b x b^{-1})`, so `aK_1a^{-1}=K_0`, `bK_0b^{-1}=K_1`; in particular `K_0,K_1` are conjugate. Also `t²=(ab,ba)∈S`, so `ab∈K_0`, `ba∈K_1`.
4. If `R_0=R_1=1` (trivial rigid stabilizers at level 1), then `P_0=P_1=1`, `L` is the graph of an isomorphism `α:K_0→K_1`, and `π_i` are isomorphisms `S≅K_i`. In particular, if `K_i=G`, then `S≅G`.
5. Suppose `G` is virtually free non-elementary and `K_i` has finite index `m=[G:K_i]`. Since `K_i` is infinite and finitely generated, `K_i` is virtually free, and `χ(K_i)=2 r_{1-i} χ(G)` (from `1→R_{1-i}→S→K_i→1` and `[G:S]=2`, using multiplicativity of rational Euler characteristic). Since also `χ(K_i)=mχ(G)` and `χ(G)≠0`, necessarily
   `m = 2 r_{1-i}`.
   In particular `m=1` (`K_i=G`) is impossible for every finite `r_{1-i}`, recovering D30-1 without assuming `r=1`. If `R_0=R_1=1`, any proper finite-index `K_i` in the non-elementary VF case must have index exactly `2`.
6. If `K_i` is virtually cyclic then `S` is finite-by-virtually-cyclic and `G` is virtually cyclic (hence VS), as recorded in D30 §2.

### Bellaterra realizes the remaining proper-`K` case — **PROVED** (using D9 group identification)

For the Bellaterra automaton `a=(c,c)σ`, `b=(a,b)`, `c=(b,a)`, `G≅C_2*C_2*C_2` (virtually free, non-elementary, non-solvable), with `rist_G(v)=1` for all `v` (D9). Both first-level rigid stabilizers are trivial (`r_0=r_1=1`). Write `χ_a,χ_c:G→C_2` for the parities of `a`- and `c`-letters. Then `S=ker χ_a`, and the four Schreier generators `b,c,aba,aca` have section pairs
`b↦(a,b)`, `c↦(b,a)`, `aba↦(cbc,cac)`, `aca↦(cac,cbc)`.
Hence
`K_0 = <a,b,cbc,cac> = ker χ_c =: H`,
and `K_1 = <b,a,cac,cbc> = H` as well. Thus `K_0=K_1=H` is a proper index-2 normal subgroup of `G`, while `K_i≠G`. Its index is `2=2r_{1-i}`, saturating Lemma D32-1(5). By Lemma D32-1(4), `S≅H`.

Consequence for M1: a proof cannot try to show “proper `K_i` implies contradiction/VS”; Bellaterra is a finite-state binary level-transitive virtually-free non-elementary group with trivial rigid stabilizers and proper `K_i`. Any M1 treatment must include this VF realization. The genuinely open proper-`K` cases are: VF with `K_i` of infinite index, and non-VF/non-VS groups with `K_i<G`. **M1 remains OPEN/GOAL.**

---

## 2. Attempt 2 (M2): consequences of `K_i=G`; endomorphism and L²-Betti obstruction

Assume binary level-transitive self-similar `G` with finite rigid stabilizers and section-surjectivity `K_0=K_1=G`. From Lemma D32-1(1), there are exact sequences
`1→R_0→S→G→1` and `1→R_1→S→G→1` with `R_i` finite, and `[G:S]=2`.

### Lemma D32-2 — **PROVED**

Assume additionally `R_0=R_1=1` (trivial rigid stabilizers at level 1). Then:

1. `π_0:S→G` and `π_1:S→G` are isomorphisms, and `θ(S)` is the graph of an automorphism `α∈Aut(G)`: `S={(g,α(g)):g∈G}`.
2. The composition `G --π_0^{-1}--> S ↪ G` is an injective non-surjective endomorphism `θ:G→G` with image `S` of index 2. Hence `G` is not co-Hopfian, has a finite-index self-isomorphic subgroup, and `G≅S`.
3. Rational Euler characteristic (when defined) satisfies `χ(G)=0`. More generally, for every `k≥0`, L² Betti numbers satisfy `β_k^{(2)}(S)=[G:S]β_k^{(2)}(G)=2β_k^{(2)}(G)` (finite-index scaling), while `S≅G` gives `β_k^{(2)}(S)=β_k^{(2)}(G)`; hence
   `β_k^{(2)}(G)=0` for all `k`.
   In particular `G` cannot be non-elementary virtually free (where `β_1^{(2)}>0`), recovering D30-1, and cannot be any group with nonzero L² Betti number.
4. The condition is not contradictory in abstract f.g. group theory: `F_2×Z` is non-solvable and not virtually free, residually finite and f.g., and its index-2 subgroup `F_2×2Z` is isomorphic to `F_2×Z`; it therefore also satisfies the L²-Betti vanishing forced by (3). Thus M2 cannot be closed by abstract endomorphism/Euler/L²-Betti arguments alone; the finite-state self-similar action must be used.

When `R_0` or `R_1` is nontrivial but finite, D30's Euler contradiction still excludes non-elementary VF, but the finite-kernel analogue does not give `S≅G`; the L²-Betti scaling needs an additional argument to pass through a finite kernel. No contradiction to non-VF non-solvable groups is obtained.

**M2 remains OPEN/GOAL.** Exact remaining content: rule out a binary finite-state self-similar `G` with `K_i=G`, finite `R_i`, all `β_k^{(2)}=0`, and non-solvable non-virtually-free type (e.g. amenable/torsion-type or `F_2×Z`-like) — in particular no existing obstruction distinguishes it from solvable lamplighter-type examples.

---

## 3. Attempt 3 (L1): profinite rigid filtration vs discrete rigid lifting

For binary level-1, `R_n(i)=rist_{G_n}(i)` denotes elements of the level-`n` quotient fixing every level-`n` vertex outside the branch of vertex `i` pointwise, and `\hat R(i)=lim_n R_n(i)` (trivial connecting maps may occur). The discrete image is `rist_G(i)↪\hat R(i)`.

### Lemma D32-4 — **PROVED** (trivial-level criterion)

If `R_N(i)=1` for infinitely many (unbounded) `N`, then `\hat R(i)=1`.
Proof: any compatible sequence `(x_n)` has `x_N=1` at such `N`; projection to any fixed `m<N` gives `x_m=1`. Hence every coordinate is trivial. ∎
Thus a counterexample to L1 (infinite `\hat R` with finite discrete `rist`) must have `R_n(i)≠1` cofinally in `n`, and finite-level decoys with occasional trivial levels can be ignored. (For the 2-state lamplighter we computed `|R_n|=1,2,2,1,2,1,1,1,2` for `n=1..9`; the zeros at `n=4,6,7,8` are finite-range only and do not prove the cofinal hypothesis.)

### Bellaterra finite-level rigid data — **COMPUTATIONAL** + **PROVED formula**

For Bellaterra (`rist_G(v)=1` discrete for all `v`, D9; proper `K_i=H` index 2, §1):

| `n` | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| `|G_n|` | 2 | 8 | 32 | 128 | 1024 | 8192 | 65536 |
| `|R_n(0)|=|R_n(1)|` | 1 | 2 | 2 | 4 | 8 | 8 | 8 |

Exact projection data (computed in the level quotients):
- `R_3→R_2` has image 1 (kernel 2); `R_4→R_3` onto (image 2); `R_5→R_4` onto (image 4); `R_6→R_5` image 4 (kernel 2); `R_7→R_6` image 4 (kernel 2).
- Images of `R_7` at levels 4,5,6 have sizes `1,2,4` respectively; the images at fixed low levels shrink as `N` grows, so `R_n≠1` for `n≤7` does not show a compatible nontrivial element.

**Formula (PROVED with a level-3 certificate).** Here `S→H` is an isomorphism (`K_1=H`), and `|G_n|/|G_{n-1}|` is the kernel size of `G_n→G_{n-1}`. In the level-`n` quotient, `S_n` has order `|G_n|/2`; the image of section at 1 is the image `H_{n-1}` of `H` in `G_{n-1}`, and `ker(π_1:S_n→G_{n-1})=R_n(0)`. The level-3 quotient computation (`|R_4|=4`, `|G_4|=128`, `|G_3|=32`) gives `|H_3|=16=|G_3|/2`, so `St_G(3)⊆H` and hence `|H_m|=|G_m|/2` for all `m≥3`. Therefore, for every `n≥4`,
`|R_n(0)| = (|G_n|/2)/(|G_{n-1}|/2) = |G_n|/|G_{n-1}|`.
Observed values `4,8,8,8` at `n=4,5,6,7` match.

**Explicit persistence and non-lifting to level 10 — COMPUTATIONAL.**
A BFS in `G_7` gives a shortest nontrivial `R_7` word `w=abacbabcbcbabc` (length 14, order 8 at level 7). Direct word evaluation shows:
- `w^4` fixes outside branch 0 through level 9 and first fails at level 10;
- `w^8` fixes outside branch 0 through level 10 and first fails at level 11;
- `w, w^2, w^4, w^8` act nontrivially inside branch 0 at levels `7,8,9,10`, respectively.
Thus `R_n(0)≠1` for every `n≤10`, even though `rist_G(0)=1`. This rules out any finite-level lifting heuristic based on persistent nontrivial `R_n`, and Bellaterra is a concrete finite-rigid VF example where finite-level rigid stabilizers never die in the computed range.

**L1 status.** The inverse limit `\hat R` of the Bellaterra `R_n` is **not determined** by the data: the images at low levels shrink toward 1, which is consistent with `\hat R=1` (continuity/closed-graph of `α`), but no compatible trivialising level or compatible nontrivial element was found. Equivalently, in the profinite closure `\bar G`, `\hat R(0)=ker(\bar π_1:\bar S→\bar K_1)`; `\hat R=1` would follow if the section isomorphism `α` extends continuously to `\bar G`, but no proof/counterexample is available. **L1 remains OPEN.** No claim that Bellaterra refutes L1 is made.

---

## 4. Adversarial audit

1. **No general D-A′ or gate closure.** M1, M2, L1 all remain open; only conditional lemmas D32-1/2/4 and finite computations are new. D-A′ itself is unchanged.
2. **Lemma D32-1 audit.** Goursat applies to the finite kernels `R_0,R_1`; `K_i` are finitely generated (images of finitely generated `S`; finite-state `G` is f.g.). Rational Euler characteristic is used only when `G` is virtually free and `K_i` non-elementary; if `K_i` is virtually cyclic, the separate finite-by-virtually-cyclic argument applies. The index formula `m=2r_{1-i}` uses `χ(G)≠0`, valid for non-elementary virtually free f.g. groups. No claim is made when `K_i` has infinite index.
3. **Bellaterra audit.** The identification `G≅C_2*C_2*C_2` is imported from prior D/atlas records. `K_0=K_1=H=ker χ_c` follows explicitly from the four Schreier generators and their sections; its index is 2. The conclusion `rist_G(v)=1` uses Claim D9 (virtually free + no `C_2×C_2`). Our numerical level orders at `n=3,4` (`32,128`) and outside-block kernel order 4 at level 4 agree with D4-5, validating the evaluator convention.
4. **Computation audit.** Level quotients were enumerated only up to `n=7` for Bellaterra (`|G_7|=65536`) and `n≤9` for the lamplighter (`|G_9|=8192`), single-threaded and memory-light; word checks at levels up to 11 used direct word evaluation, not group BFS. No all-`n` conclusion is drawn from finite-level data. The formula `|R_n|=|G_n|/|G_{n-1}|` is proved for all `n≥4` conditional on the level-3 check; the observed growth of `|G_n|` was not proved beyond `n=7`, so `|R_n|` unbounded all `n` is not claimed.
5. **L1 audit.** Persistent `R_n≠1` does not imply `\hat R≠1`; conversely absence of a found compatible element does not imply `\hat R=1`. Bellaterra is used only as a counterexample to finite-level intuition and as the exact M1 test, not as an L1 counterexample.
6. **CPU/compliance.** No shared docs modified; no new script files; computations small and single-threaded.

---

## 5. Exact open remainder

- **M1.** Given binary finite-state self-similar `G` with finite rigid stabilizers and proper `K_i=π_i(St(1))<G`, prove `G` VF or VS (or force infinite rigid). Bellaterra (`K_i=H` index 2, VF) must be included; open subcases: proper infinite-index `K_i` in VF groups, and all non-VF proper-`K_i` groups.
- **M2.** Given binary finite-state self-similar `G` with finite rigid stabilizers and `K_0=K_1=G`, rule out non-solvable non-VF `G`. Trivial level-1 rigid reduces `G` to `S≅G` index 2, forcing zero Euler characteristic/all L² Betti vanish and an injective index-2 endomorphism; `F_2×Z` shows abstract obstructions stop there. Finite nontrivial `R_i` cases need a separate finite-kernel argument.
- **L1.** For finite-state level-transitive `G`, prove or refute: infinite `\hat R(v)` implies infinite discrete `rist_G(v)`. Need either a cofinal compatible-lifting theorem or a finite-state group with finite discrete rigid and infinite `\hat R` (Bellaterra has trivial discrete rigid and `R_n≠1` through `n=10`, but its inverse limit is undecided; lamplighter has infinite trivial levels in range `n≤9`, consistent with `\hat R=1`).
