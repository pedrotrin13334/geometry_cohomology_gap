# Route D35 report: corrected D-C / local H5 for GS3, Basilica B', Hanoi3/a3; partition-like type-vocabulary signal for Basilica B (2026-12-19)

Scope: focused Route D35 push on the corrected D-C gate (exponential-word-growth groups with infinite rigid stabilizers and not VS => type-rich), specifically local H5 for GS3, Basilica `B=<a,b>`/`B'=<c,d,e>`, Hanoi3 and `a3_094`. Read only D31/D33/D34 reports, the D-C/D31/D33/D34 ledger rows and C36 report; no shared doc edited. Labels: **PROVED** / **PROVED UNDER LITERATURE** / **COMPUTATIONAL** / **COMPUTATIONAL CERTIFICATE** / **REFUTED** / **GOAL/OPEN**.

## 0. Headline finding (must not be overclaimed)

Exact finite-depth cycle-type counts for **Basilica `B`** now match integer-partition growth (`exp(Theta(sqrt R))`), not exponential `exp(cR)`. Basilica `B` is known to have exponential word growth (Grigorchuk-Zuk, Prop. 4), infinite rigid stabilizers (D16-10/C12-4) and is not virtually solvable (Grigorchuk-Zuk). Therefore **if these counts persist asymptotically (`T_B(R)=exp(o(R))`), corrected D-C is REFUTED by Basilica `B` itself**. The asymptotic upper bound is **not proved** here; this is the highest-value open item. Also: literature search shows the word-growth type of Gupta-Sidki 3 (intermediate vs exponential) is **currently open** (Rajeev thesis), so GS3 is not presently a confirmed exponential-growth D-C instance.

## 1. Attempt 1: GS3 regular branch over `G'`; explicit branch commutator

Convention `a=(1,1,1)(012)`, `t=(a,a^{-1},t)` (both order 3), sections left-to-right; verified `t^3=a^3=1`.

### D35-1 (explicit localized `G'` element) — PROVED (symbolic section calculus; checked against level-6 permutations)
With `y=[t t^a, t^a t^{a^2}]` (`y=taTatATATATATA`, length 14) one has
`psi(y)=(z,1,1)`, `z=aTAt=[a,t^{-1}]` (length 4). `z` is a conjugate of `[t,a]`, hence normal-generates `G'=gamma_2(G)` (quotient by `[a,t]` is `C_3^2`). Conjugating by `a,a^2` gives `(1,z,1),(1,1,z) in G'`; regular branching over `G'` localizes copies of every `g in G'` in subtrees.

### D35-2 (GS3 section budget and root-cycle recursion) — PROVED
Each letter's depth-`v` section is at most one letter (`a/A`: empty; `t/T`: `a,A,t` or `A,a,T`). Hence every depth-`v` section of a word of syllable length `R` has length `<=R`. For `g in Aut(T_3)` with root perm identity: `ctype_n(g)` is the multiset union of the three section cycle types at level `n-1`; with root perm a 3-cycle: `ctype_n(g)=3*ctype_{n-1}(s_2s_1s_0)` (cycle lengths multiplied by 3, counts unchanged). This confirms D34-1/D31-6: top 3-cycle "ordered-tuple scrambling" only returns the cycle type of one ordinary product word; branch copies contribute multisets, not ordered tuples. No non-multiset exponential family was obtained.

### D35-3 (exact stable GS3 type counts) — COMPUTATIONAL
Using the exact recursive section formula (verified against direct level-6 permutations on samples), canonical reduced syllables in `C_3*C_3` were enumerated up to length 18 at level `n=40`. Stabilization checked: levels `n=20,40,80` give identical cumulative counts for `L<=12`. Cumulative distinct cycle types excluding identity (identity adds 1):

`L=1..18: 2,3,3,6,6,10,10,18,18,27,27,59,59,89,89,185,185,276.`

Adding identity: `3,4,4,7,7,11,11,19,19,28,28,60,60,90,90,186,186,277`. Compare `p(12)=77, p(14)=135, p(16)=231, p(18)=385` (ratios ~0.7): partition-like, **not** visibly exponential. Level `n=7` had underestimated L16 (162 vs 185) and L18 was not computed there; the deep recursive computation fixes that.

**Outcome:** No type-richness proof; explicit branch commutator retains only local/multiset structure. Data weakens (not proves) type-richness for GS3. Literature check: GS3 exponential vs intermediate word growth is open (Rajeev dissertation, URL below), so a type-poor GS3 would not immediately refute corrected D-C unless exponential growth is also proved.

## 2. Attempt 2: Basilica `B` and `B'=<c,d,e>`

Convention `a=(1,b)sigma`, `b=(1,a)` (matches D33); `c=[a,b]`, `d=[a^2,b]`, `e=a^{-1}da`.

### D35-4 (unique-ray section structure and total section budget) — PROVED
Section table: `a -> (1,b)`, `a^{-1}->(b^{-1},1)`, `b->(1,a)`, `b^{-1}->(1,a^{-1})`. Every generator has exactly one nonidentity section and total section length 1; each letter occurrence follows one child ray with lowercase/uppercase sign preserved (`a<->b`, `A<->B` alternate by depth). Consequently for every word `w` of length `R` and every depth `d`, the `2^d` sections `w_v` are reduced subwords partitioning occurrences and satisfy `sum_v |w_v| <= R`. Exact cycle-type recursion: root perm identity => multiset union of the two child section cycle types at `n-1`; root swap => `2 * ctype_{n-1}(s_0 s_1)` (cycle lengths doubled). Verified against direct level-8 permutations on samples.

### D35-5 (exact stable Basilica type counts) — COMPUTATIONAL
Cycle type is invariant under conjugacy and inversion (cyclic rotations `uv -> vu` and word reversal/inversion). Enumerating cyclically reduced dihedral-canonical words in `B` at level `n=32` gives cumulative nonidentity cycle types:
`L=1..14: 2,5,7,11,17,24,40,58,86,118,177,254,393,541`
(exact-by-length representatives: `2,3,4,6,10,12,26,29,54,61,113,136,252,285`). Level-dependence: `n=14,18,22` agree for `L<=8`; `n=24` and `n=32` agree for `L<=12`; deeper-level checks at `n=80` are not yet done for L14. Increments at `L=11..14` are `59,77,139,148` versus `p(11..14)=56,77,101,135`: again partition-like `exp(Theta(sqrt L))`, far below `exp(cL)` (total reduced words at L14 are ~`4*3^13`).

For `B'` in the intrinsic metric generated by `{c,d,e}` (D33 B-lengths 4,6,6), level-10 exact counts up to intrinsic length 7 give cumulative `2,4,6,14,22,42,68`. `B'` ball `R` maps into `B` ball `<=6R` (D33-6), so a subexponential upper bound for `B` transfers to `B'`.

### D35-6 (Basilica growth/rigidity inputs) — PROVED UNDER LITERATURE + COMPUTATIONAL
- Exponential word growth: Grigorchuk-Zuk Prop. 4 (also cited in Petschick-Rajeev, arXiv:2103.05452). Finite-level check: BFS of distinct images in the level-8 quotient of `B` gives exact new/cumulative counts `4,12,36,100,268,704,1820,4598,11416,27932,67560,161638,382992,899542` up to length 14 (growth factor ~2.4); distinct quotient images are <= infinite ball elements.
- Infinite rigid stabilizers: D16-10/C12-4 (`B' x B' <= psi(B')`, `B'` infinite).
- Not virtually solvable: B is just-non-solvable/not elementary amenable (Grigorchuk-Zuk; D33-7 for `B'`).

**Outcome:** No type-richness proof. Instead the data point strongly toward type-poorness of Basilica `B` (`exp(Theta(sqrt R))`), which would refute corrected D-C. The exact upper bound is still missing.

## 3. Attempt 3: general reduction / potential counterexample

### D35-7 (conditional refutation of corrected D-C) — PROVED
Let `G` be finitely generated with exponential word growth, infinite rigid stabilizers and not virtually solvable. If its ball cycle-type vocabulary satisfies `T_G(R)=exp(o(R))`, then the corrected D-C statement is false. Basilica `B` satisfies all non-type hypotheses (D35-6); `B'` satisfies non-VS and infinite-rigid, and `B'`-type-poorness transfers to `B` via D33-6 only if `B'` is exponential-growth, whereas `B` itself is already an exponential-growth counterexample candidate. Hence the two mutually exclusive closures of D-C for Basilica are:
1. prove `T_B(R) >= exp(cR)` (type-rich; local H5), or
2. prove `T_B(R) <= exp(o(R))` (type-poor) — then D-C is **REFUTED** and Route D must remove Basilica (and re-examine the D-C bridge theorem).

### D35-8 (strand-tree reduction; missing subexponential bound) — PROVED reduction / GOAL
D35-4 turns every Basilica word of length `R` into a rooted forest of at most `R` letter strands (each with one continuing child per level, sign preserved, sections subwords of total length `<=R`). The cycle type at level `n` is computed on this forest. The remaining problem is to show the cycle-type map collapses forest shapes to an object of size `exp(o(R))` (data suggest partitions of `R` with bounded colors; would give `exp(O(sqrt R))`). Equivalently, arbitrary binary forests have Catalan `exp(Theta(R))` shapes, so the budget lemma alone is insufficient; one must prove either a partition/coloring collapse or refute it by an exponential family. For GS3 the analogous object is a set of `t`-strands with no branching and terminal `a/A` side-cycles; same missing collapse theorem.

Hanoi3 and `a3_094` were not reached because Attempts 1-2 already produced the counterexample lead above.

## 4. Adversarial audit

1. **Exact recursion.** Both GS3 and Basilica recursive cycle-type calculators were checked against direct finite permutations (level 6 for GS3, level 8 for Basilica) on sample words; base case `n=0` is one fixed vertex `((1,1))`.
2. **Conjugacy/inversion invariance.** Cycle type at every level is invariant under group conjugation (permutation conjugacy) and inversion (same cycle lengths), justifying cyclic-rotation and dihedral canonicalization; for GS3 canonical reduction is in `C_3*C_3` (only `a^3=t^3=1`), additional group relations are automatically respected by evaluation in `Aut(T_n)`.
3. **Stabilization caveat.** Counts are at a fixed level `n`; for GS3 stabilization checked for `L<=12` (`n=20,40,80`) and `n=40` used at L18; for Basilica stabilization checked for `L<=8` (`n=14..22`) and `L<=12` (`n=24,32`), not for L14 at much deeper levels. It remains possible that deeper levels separate additional types, but this would have to happen for most pairs at depth much larger than 2R.
4. **Partition heuristic is not a proof.** Matching p(L) at L<=18/14 is suggestive only; no asymptotic upper bound `exp(o(R))` is proved. Do not label Basilica/GS3 type-poor as PROVED.
5. **Growth literature correction.** GS3 word growth (intermediate vs exponential) is explicitly open in the literature (Rajeev dissertation); Basilica `B` exponential growth is known (Grigorchuk-Zuk Prop. 4). Finite-quotient BFS alone certifies only finite ranges, not asymptotic growth.
6. **No overclaim.** No exponential family was constructed; no rigorous refutation of corrected D-C was completed. Basilica remains a live counterexample candidate; GS3 data are conditional on its growth being exponential.

## 5. Exact open remainder

1. **Decisive Basilica test:** prove an upper bound `T_B(R)=exp(o(R))` (via strand/partition collapse) or exhibit `exp(cR)` distinct level cycle types in `B` ball `R`. The former refutes corrected D-C; the latter closes local H5 for Basilica (hence `B'` via D33-6).
2. **GS3:** settle exponential vs intermediate word growth; if exponential, settle whether its cycle-type vocabulary is partition-like (subexponential) or exponential; exploit `y=(z,1,1)` only gives localized/multiset structure.
3. **Hanoi3 / `a3_094`:** not tested in this push; same strand/forest reduction applies to Hanoi (binary with one self-section per generator); `a3_094` still lacks all-`n` support-depth/type analysis.
4. **Route D consequence:** if Basilica type-poorness is proved, corrected D-C is false and the Route D package S'' must exclude weakly branch/exp-growth type-poor groups or be restated with an additional hypothesis separating Grigorchuk/Basilica from type-rich candidates.

## 6. Sources and reproducibility

- Rajeev dissertation (GS3 word growth open statement): https://docserv.uni-duesseldorf.de/servlets/DerivateServlet/Derivate-65046/Dissertation_Karthika%20Rajeev.pdf
- Petschick-Rajeev, "On the Basilica Operation", Groups Geom. Dyn. 17 (2023) 331-384 / arXiv:2103.05452 (Basilica exponential growth, citing Grigorchuk-Zuk Prop. 4): https://ar5iv.labs.arxiv.org/html/2103.05452
- Grigorchuk-Zuk, "On a torsion-free weakly branch group defined by a three state automaton" (Basilica amenability/non-elementary amenability): Int. J. Algebra Comput. 12 (2002) 223-246.

All computation was inline, single-threaded Python (numpy for finite permutation checks; recursive symbolic section cycle-type calculators with `lru_cache`; level degrees: GS3 `3^6=729` verification and symbolic depth 40; Basilica `2^8=256` verification and symbolic depth 32; no GAP, no heavy BFS beyond level-8 quotient up to word length 14). No shared docs edited; only this report written.
