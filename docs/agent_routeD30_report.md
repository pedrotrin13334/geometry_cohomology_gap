# Route D30 report: general D-A′ — three attempts (2026-12-18)

Scope: continuation of the general D-A′ gate (finite rigid stabilizers ⇒ virtually free or virtually solvable for finite-state/self-similar/fixed-alphabet level-transitive groups). Read only `docs/agent_routeD28_report.md`, `docs/agent_routeD16_report.md`, `docs/agent_routeD14_report.md`, and the D-A′/D-intrans ledger rows. No shared docs edited. Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL**.

**Headline.** General D-A′ remains **OPEN**. No counterexample was found. A conditional structural lemma (**D30-1, PROVED**) eliminates the non-elementary virtually-free alternative in the binary, section-surjective, finite-top-rigid class. A light 2/3-state binary scan (**COMPUTATIONAL**) found only the a3_094-type large-growth profile among persistent-rigid profiles, and found genuinely section-nonsurjective finite-level examples. A finite-level rigid-stabilizer filtration reduction is recorded as **GOAL** with its lifting gap isolated.

New artifact: `scripts/routeD30_scan.py` (light, single-threaded, no GAP/BFS; temporary output under `/tmp`).

## 1. Attempt 1: small binary automaton sweep — COMPUTATIONAL

**Method.** Enumerate raw binary Mealy automata with `m=2` (64) and `m=3` states (each state: root perm ∈ `{id,swap}`, section pair in `{0,...,m-1}^2`, so `18^3=5832`). Check level-transitivity at levels 1–4 by orbit closure on words; for transitive profiles compute group closures at levels 2,3 (orders ≤24,≤128), and for one representative per level-3 profile level 4 (≤32768) and level 5 when `|G4|≤512`. At level 4 compute top-branch rigid stabilizer `R4` (fixing branch 1 pointwise), its orders, whether it acts trivially on level 3 (“transient”), and whether branch-0 sections of root-id elements generate `G3` (“K=G” test). Raw counts are not isomorphism/faithfulness classes.

**Results.**

| states | raw | L1–4 transitive | orders (|G2|,|G3|,|G4|) | `|R4|` | rigid L4 | `K=G3` | count | G5 |
|---|---|---|---|---|---|---|---|---|
| 2 | 64 | 24 | (4,8,16) | 1 | trivial | yes | 8 | 32 |
| 2 | | | (8,16,32) | 1 | trivial | yes | 8 | 64 |
| 2 | | | (8,32,64) | 1 | trivial | yes | 8 | 256 |
| 3 | 5832 | 3684 | (8,128,8192) | 32 | persistent | yes | 912 | — |
| 3 | | | (8,32,64) | 1 | trivial | yes | 588 | 256 |
| 3 | | | (8,16,32) | 1 | trivial | yes | 492 | 64 |
| 3 | | | (4,8,16) | 1 | trivial | yes | 468 | 32 |
| 3 | | | (8,64,4096) | 32 | persistent | yes | 876 | — |
| 3 | | | (4,16,64) | 4 | persistent | **no** | 240 | 256 |
| 3 | | | (8,32,128) | 8 | persistent | **no** | 96 | 512 |
| 3 | | | (8,32,128) | 4 | persistent | **no** | 12 | 256 |

**Patterns and checks.**
1. The `(8,128,8192), |R4|=32` profile matches the a3_094 finite-level table in D16-4 (`|G3|=128`, `|G4|=8192`, `|R4|=32`) and has persistent rigid elements (orders 2,4). This validates the encoding; 912 raw variants are symmetric/redundant encodings, not 912 new groups.
2. Every profile with trivial branch-0 rigid stabilizer at level 4 has `|G4|≤64` and `|G5|≤256`. No profile with `|R4|=1` has large level-4 order. This is a raw finite-level pattern only; it is not a proof of solvability or of infinite triviality of rigid stabilizers.
3. **Section-surjectivity is not automatic:** 348 raw 3-state automata (240+96+12) fail `K=G3` at level 4, despite being level-transitive through level 4. Since `K_i=G` in the infinite group would force its level-4 sections to cover `G3`, these examples have `K_i≠G`. This directly matters for Attempt 2.
4. Caveats: raw enumeration includes identity/redundant states and no faithfulness or isomorphism quotient; finite-level trivial rigid is not infinite triviality, and persistent finite-level rigid elements need not lift to discrete infinite rigid elements (see §3). No counterexample to D-A′.

## 2. Attempt 2: structural proof in the binary section-surjective case — PROVED conditional

Let `G ≤ Aut(T_2)` be level-transitive and self-similar (sections of elements of `G` lie in `G`), with finite rigid stabilizers. Let `S=St_G(1)`, and for `i∈{0,1}` let `π_i:S→G` be the section maps and `K_i=π_i(S)≤G`. Say `G` is **section-surjective** if `K_0=K_1=G`.

**Lemma D30-1 (PROVED).** Under these hypotheses, if `G` is section-surjective and virtually free, then `G` is finite or virtually cyclic; in particular `G` is virtually solvable.

*Proof.* Binary level-transitivity forces `root(G)=C_2`, hence `[G:S]=2`. By section-surjectivity `π_1:S→G` is onto, with kernel `ker π_1 = rist_G(0)` finite; thus there is an exact sequence `1→R_0→S→G→1` with `R_0` finite normal (similarly `R_1`). If `G` is virtually free and non-elementary, it contains a finite-index free subgroup of rank `r≥2`, so its rational Euler characteristic `χ(G)` exists and is nonzero (`χ(G)=(1-r)/[G:F]`), and `S` (finite index in `G`) is virtually free with `χ(S)=[G:S]χ(G)=2χ(G)`. For a finite normal kernel `R_0` with virtually free quotient `G`, the same finite-index-free-subgroup argument gives `χ(S)=χ(G)/|R_0|`: a torsion-free finite-index subgroup of `S` injects into `G/R_0` and has index multiplied by `|R_0|`. Hence `2χ(G)=χ(G)/|R_0|`, i.e. `2|R_0|=1`, impossible. Thus no non-elementary virtually-free case occurs; only finite or virtually cyclic remains, both virtually solvable. ∎

**Corollary D30-2 (PROVED UNDER D30-1 HYPOTHESES).** For binary level-transitive self-similar groups with finite rigid stabilizers and `K_i=G`, D-A′ reduces to “finite rigid stabilizers ⇒ virtually solvable”: any non-solvable member cannot be virtually free. Equivalently, a non-elementary virtually-free finite-state example must be non-binary (as a2t_a15 is, ternary VF) or fail `K_i=G`. This is consistent with a2t_a15 (ternary; D16-7/D28) and with binary VS examples (a3_cafed); no contradiction was found in the scan.

**Exact missing lemmas (GOAL).**
- `M1 (section projection).` Handle `K_i<G`. For binary `G`, `K_i=π_i(S)` is itself level-transitive: given suffixes `u,v`, level-transitivity gives `g(iu)=iv`; binary root permutation fixes `i`, so `g∈S` and `g|_i∈K_i` maps `u→v`. Thus a proper `K_i` is a proper level-transitive subgroup. Needed: show either `K_i` virtually cyclic (then `S` finite-by-virtually-cyclic, so `G` virtually cyclic/VF and VS) or `K_i` non-elementary and forces a contradiction/VS/infinite rigid. The scan shows proper `K_i` occurs, so this is not vacuous.
- `M2 (non-VF non-solvable exclusion).` Even with `K_i=G`, D30-1 only kills non-elementary VF; it gives no control over a hypothetical non-solvable non-VF group. Needed: prove finite-state + binary level-transitive + finite rigid stabilizers + `K_i=G` cannot be non-solvable non-VF (e.g. force infinite rigid stabilizers or bounded derived length). This remains the core of D-A′.

## 3. Attempt 3: infinite- vs finite-rigid boundary and profinite rigid filtration — GOAL

For a vertex `v` and level `n>|v|`, let `R_n(v)≅rist_{G_n}(v)` be the elements of `G_n` fixing all level-`n` vertices outside branch `v` pointwise, and let `ρ_n:R_n(v)→R_{n-1}(v)` be truncation. Define the profinite rigid kernel `\hat R(v)=lim_n R_n(v)`.

**Known boundary data (from D14/D16/ledger).**
- **a2t_a15 (VF, finite-rigid):** all infinite rigid stabilizers trivial (D16-7); finite-level branch-0 `R_n` has order 2 and lies in the projection kernel for `n=4..7` (D14-3), with connecting maps trivial in the verified range.
- **a3_094 (infinite rigid, outside class):** `|R_n|=2,8,32,2048` at `n=2,3,4,5`, `R_5→R_4` surjective (D16-4); finite-level supported elements have growing orders (D16-5); the ledger records infinite torsion `rist(0)`. Its scan profile is the `(8,128,8192), |R4|=32` row above.
- **a3_cafed (VS, finite-rigid/D-A′ positive):** finite-level rigid kernel sequence is non-monotone (`2,4,1,2,1`, ledger D10), while D13 proves solvability of derived length ≤3. This warns that finite-level rigid sizes alone are not monotone diagnostics.
- **GS3/Basilica:** infinite rigid stabilizers (D16-9/D16-10), outside the finite-rigid hypothesis.

**Candidate reduction property P (GOAL, not proved).** For finite-state level-transitive `G`, either `\hat R(v)` has finite/trivial eventual core and `G` is VF/VS, or `\hat R(v)` is infinite and forces `rist_G(v)` infinite. The examples are consistent: a2t collapses in the verified range and is VF; a3_094 has nontrivial `\hat R` and infinite discrete rigid.

**Exact gaps (GOAL).**
- `L1 (discrete lifting).` Show under finite-state/level-transitivity that infinite `\hat R(v)` yields an actual infinite discrete `rist_G(v)`. D16 explicitly warns that surjectivity of `R_5→R_4` only produces a profinite/compatible element, not a word in `G`. A priori `\hat R(v)` can be larger than the closure of the discrete rigid subgroup, since its elements are limits of finite-level supported elements whose lifts may move outside the branch at deeper levels. No counterexample to L1 is asserted here, but no proof is available.
- `L2 (finite-\hat R structure).` Even a finite or trivial `\hat R(v)` does not by itself prove VF/VS; one still needs the D-A′ structure theorem (or a finite-state contracting/abelianization argument) from the finite-rigid assumption. Thus P organizes the boundary but does not reduce D-A′ to a solved statement.

## 4. Adversarial audit

1. **No general D-A′ claim.** General theorem remains OPEN; no new counterexample or proof. D30-1 is conditional on binary degree, self-similarity, finite top rigid stabilizers, and `K_i=G`; its conclusion is only “VF ⇒ VS”, not D-A′.
2. **D30-1 proof audit.** `[G:S]=2` uses binary level-transitivity; `ker π_1=rist_G(0)` is finite by hypothesis, and `π_1(S)=G` is exactly section-surjectivity. `S` finite index in VF `G` is VF. The Euler formula for a finite normal kernel was checked via finite-index free subgroups; the only subtle case is `χ(G)=0`, which occurs exactly for virtually cyclic `G`, already VS. No f.g./Hopfian/Goursat assumption is hidden.
3. **Scan audit.** The scan is raw, includes redundant/inactive states, checks only finite levels (≤4, or 5 for small groups), and uses L3 profiles as deduplication only. The `K=G3` failure does give genuine infinite-level `K_i≠G` for those raw automata (if `K_i=G`, level-4 root-id sections would cover `G3`), but finite-level trivial/persistent rigid data are not all-n conclusions. The a3_094 profile match is a check on encoding, not a new classification of a3_094.
4. **Filtration audit.** `\hat R(v)` is an inverse limit of finite-level images, not automatically the closure of `rist_G(v)`; D16’s profinite-vs-discrete caveat is essential. No claim that non-monotone finite-level sequences (a3_cafed) are explained.
5. **CPU/compliance.** Only `scripts/routeD30_scan.py` and this report were written; scan is single-threaded, bounded, no GAP, completed under a 90 s timeout cap; temporary JSON output was left in `/tmp` only.

**Status summary.** D30-1/D30-2: **PROVED** (conditional structural lemma). Scan results: **COMPUTATIONAL** only. General finite-state D-A′ and the lifting/structure gaps M1, M2, L1, L2: **GOAL/OPEN**. Stopped after three attempts; no rigorous route to the general theorem was found.
