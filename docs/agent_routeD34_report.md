# Route D34 report: Fink conjugacy growth/width applied to named families; branching-recursion obstruction; literal D-C correction (2026-12-19)

Scope: Route D34, target gate D-C and its Route D closure relevance. Read only `agent_routeD31_report.md`, `agent_routeD33_report.md`, ledger rows D-C/D29/D31/D33 and the C36 report. No shared doc edited. Literature was checked via arXiv (citations below). Computations: light formal section calculus only; no heavy BFS/GAP. Labels: **PROVED** / **PROVED UNDER LITERATURE HYPOTHESES** / **COMPUTATIONAL** / **GOAL/OPEN**.

## 1. Literature audit (verified)

**E. Fink, "Conjugacy Growth and Conjugacy Width of Certain Branch Groups", arXiv:1409.8222v3 (16 Dec 2014), IJAC 24 (2014) 1213–1231.**
URLs: https://arxiv.org/abs/1409.8222 , https://arxiv.org/html/1409.8222v3 .

Exact statements used below (numbering in v3 is Lemma 4.2, Theorem 4.3, Lemma 4.4, Theorem 4.5; there is no separate Theorem 4.2):

- **Definition 2.1/2.3.** A branch group is level-transitive with finite-index rigid level stabilizers `rst_G(n)`. A branch group `G` on a regular `d`-ary rooted tree is **regular branch over its normal subgroup `H`** if `[G:H]<∞`, `(H,...,H)_1 ≤ H`, and this inclusion is finite index. (The notation means the level-1 product subgroup; equality is not asserted.)
- **Lemma 4.2.** Every branch group has infinitely many distinct conjugacy classes.
- **Theorem 4.3.** If `G` is a finitely generated regular branch group on a `d`-regular rooted tree, then `e^{n^σ} ≼ f(n)` for some explicit `0<σ<1`, where `f(n)` is the number of conjugacy classes meeting the radius-`n` ball. In the proof: let `(H,...,H)_1` be generated (as `d` copies of `(H,1,...,1)_1`) by `y_1,...,y_l` (`l=sd`) with `X`-length `≤M`; then
  `f(dMn) ≥ (1/(TK)) f(n)^d = (1/Q) f(n)^d`, `Q=TK`, and iteration gives
  `f((dM)^i n) ≥ (f(n)/Q)^{d^i}` and hence `σ = log d / log(dM)`.
  For the Grigorchuk group Fink computes `K=d=2`, `M=24`, so `σ=log2/log48≈0.179`.
- **Lemma 4.4 / Theorem 4.5 (Grigorchuk).** `(B_Γ(n),B_Γ(m))_1 ⊆ B_Γ(2(n+m))`; consequently `f(4n)≥f(n)^2/(2T)` and
  `e^{n^{0.5}} ≼ f(n) ≼ e^{n^{0.767}}` (upper bound from Bartholdi's word-growth bound).
- **Section 5.** BCW = bounded conjugacy width (every element is a product of boundedly many conjugates of generators). Prop. 5.1: BCW `N` ⇒ finite commutator width `≤3N`. Lemma 5.2: BCW ⇒ finite abelianization. Lemma 5.4: finitely many conjugacy classes ⇒ BCW. Thm. 5.3: infinite nilpotent groups have finite commutator width but not BCW. Thm. 5.5: BCW passes to finite extensions; Example 5.6: BCW does **not** pass to finite-index subgroups (infinite dihedral). Thm. 5.9: just-infinite branch + rooted element + finite commutator width ⇒ BCW. Cor. 5.12: the Grigorchuk group has BCW. Cor. 5.11: non-just-infinite branch groups can fail BCW.

**Branching hypotheses for named families (literature-checked).**
- Gupta–Sidki 3-group (GS3) `G=<a,t>`, `a=(1,1,1)(123)`, `t=(a,a^{-1},t)`: regular branch over `G'`, `[G:G']=9`; branching quotient `G'/ψ^{-1}(G'^3)≅C_3^2` (Bartholdi–Grigorchuk survey; arXiv:1310.0493; arXiv:1703.05852). For `p=3`, arXiv:1303.1805v2 §5.2 gives the one-coordinate section identity
  `ψ([t t^a, t^a t^{a^2}]) = ([t^{-1},a^{-1}],1,1)`.
  The commutator word has bounded length (14 letters in reduced `a,t` normal form in the convention checked here; ≤16 in the paper's expansion with cancellation).
- Hanoi 3-peg group `H=<a,b,c>`, generators the root transpositions with unique self-section on the fixed peg: regular branch over `H'`, `[H:H']=8` (Grigorchuk–Šunić, arXiv:math/0601592 abstract; Šunić thesis; Garrido–Šunić arXiv:2310.06581). Explicit branch witnesses (section calculus verified here in `C_2*C_2*C_2` with `a=(1,1,a)(01)`, `b=(1,b,1)(02)`, `c=(c,1,1)(12)`):
  `(abac)^2=((bc)^2,1,1)` length 8, `(babc)^2=((ac)^2,1,1)` length 8, `(acacba)^2=((ab)^2,1,1)` length 12. (Here `(bc)^2=[b,c]` since `b^2=c^2=1`.) This **COMPUTATIONALLY** verifies the displayed identities; the regular-branch claim itself is literature.
- Grigorchuk group `Γ`: regular branch over `K=⟨(ab)^2⟩^Γ`, index 16; intermediate word growth `e^{n^α}` with `α≤0.767<1` (Fink 2014 and Bartholdi 1998, as cited in Fink).
- Basilica `B`: **weakly** branch over `B'` of infinite index (`B/B'≅Z^2`); it is **not branch** and hence not regular branch over any finite-index subgroup (its level rigid stabilizers have infinite index). `B'=<c,d,e>` is 3-generated (D33-5) with `B'×B'≤ψ(B'∩St(1))` (C12-4), but this is weak branching; `B'` fixes level 1 and is not a branch group on the full binary tree. Fink Thm. 4.3 is **not applicable** to `B` or `B'`.
- `a3_094aa47880`: pro-2 self-similar group with infinite torsion `rist(0)` (D18-5); branch / finite-index regular-branch structure is **not proved**, so Fink Thm. 4.3 is not applicable.

## 2. Applicability table for Fink Theorem 4.3

| family | branch / regular branch | `d`, branching `H` | Thm 4.3? | explicit `σ` / remark |
|---|---|---|---|---|
| Grigorchuk `Γ` | yes; regular branch | `d=2`, `K=⟨(ab)^2⟩^Γ`, index 16 | **yes (literature)** | Fink: `M=24`, `σ=log2/log48≈0.179`; Thm 4.5 improves to `e^{n^{0.5}}≼f≼e^{n^{0.767}}` |
| GS3 | yes; regular branch | `d=3`, `H=G'`, index 9 | **yes (literature)** | `σ=log3/log(3M_G)` with finite `M_G`; explicit supported word above of length ≤16 gives one branch generator, so `M_G` is finite. Numeric minimal `M_G` not computed here; `σ<1` since `(G',1,1)_1` contains no letter. |
| Hanoi3 | yes; regular branch | `d=3`, `H=H'`, index 8 | **yes (literature)** | `σ=log3/log(3M_H)` with finite `M_H`; explicit branch-supported words lengths 8,8,12. If `[b,c],[a,c],[a,b]` generate `H'` as a group (only checked in the depth-2 quotient, **COMPUTATIONAL**; not proved all-`n`), then the three conjugates give `M_H≤14` and `σ≥log3/log42≈0.294`. Without that all-`n` generation check, only finiteness of `M_H` is asserted. |
| Basilica `B`, `B'` | weak branch over infinite-index `B'`; not branch | — | **no** | Fink hypotheses fail; no Fink conjugacy-growth bound here. |
| `a3_094aa47880` | not proved branch/regular branch | — | **no (unknown)** | only pro-2, infinite torsion rigid stabilizers known. |

Audit: all `σ` quoted for GS3/Hanoi3 are conditional on the cited regular-branch theorems (not reproved here) and on the finite constant `M_G`/`M_H`; only Grigorchuk has a published numerical `M` and `σ`.

## 3. Fink recursion versus cycle-type variety: rigorous obstruction

Let `f_G(R)` be conjugacy growth and let `T_G(R)` (or `τ_m(R)` at level `m`) count distinct cycle types realized in `B_G(R)`. Conjugation preserves every level cycle type, so
`sup_m τ_m(R) ≤ f_G(R) ≤ |B_G(R)|`.
In particular a lower bound on `f_G(R)` does **not** lower-bound cycle-type variety, because many conjugacy classes may share one cycle type.

### Claim D34-1 (Fink branching cannot amplify subexponential cycle-type supply) — **PROVED UNDER HYPOTHESES**

Let `G` be level-transitive, regular branch over finite-index normal `H`, with branching lift budget `M` (generators of `(H,...,H)_1` have `X`-length `≤M`), and suppose `H` has type-poor ball vocabulary, `T_H(R)=exp(o(R))` uniformly in the level. Then every element of `(H,...,H)_1` of `G`-length `≤M n` has sections `g_1,...,g_d∈H` (after finitely many coset representatives from `H/(H,...,H)_1`), and its level-`(m+1)` cycle-type vector is the sum of the `d` branch cycle-type vectors. Hence its cycle type depends only on the **unordered multiset** `{ctype_m(g_1),...,ctype_m(g_d)}`; the number of possibilities is at most
`binom(T_H(Cn)+d-1,d) = exp(o(Cn))`.
Since `H` is finite index in `G`, `G`-balls are covered by finitely many cosets of `(H,...,H)_1` with linear distortion. Therefore `T_G(R)=exp(o(R))`: **type-poor `H` implies type-poor `G`** (under the stated finite-index regular-branch decomposition; this recovers D5-2/D3-6).

The proof shows exactly where Fink's recursion differs from cycle types: Fink's `d`-th power `f(n)^d` counts **ordered** `d`-tuples of conjugacy classes (distinct branch labels are separated by conjugacy invariants), whereas the global cycle type forgets the ordering and even the multiset-to-sum map can only decrease the count. Iterating Fink's recursion from a subexponential local type vocabulary therefore yields only `exp(o(R))` types, never exponential type variety. Connection to D31/D33: D31-6 reduces ordered-orbit scramblers to local product words; D31-7 collapses moved-support commutators to duplicated local types; D31-8 leaves only same-vertex/local words. D33-1/2 make level cycle types depend only on orders in regular coset actions; D33-8 shows top-level commutators only see parity sums over lower cycles. All point to the same missing base: **local H5**, i.e. exponential cycle-type variety in the branching subgroup `K` (GS3 `K=G'`; Basilica `K=B'`; Hanoi `K=H'`), not a consequence of Fink's recursion.

### Claim D34-2 (exponent bottleneck `dM`; matched-cost branching needed) — **PROVED**

Iterating `F(a n)≥F(n)^d/Q` with `a=dM` gives, for `k=(dM)^i N`,
`F(k) ≥ (F(N)/Q)^{d^i} = exp(d^i log(F(N)/Q))`. Since `d^i = k^σ / N^σ` with `σ=log d/log(dM)`, this is only `F(k)≥exp(C k^σ)`, never `exp(c k)` when `σ<1`. Thus:
1. If `M>1`, then `σ<1`: this recursion can never yield exponential (`e^{c n}`) growth, even if `G` has exponential word growth; the recursion uses only the finite base value `F(N)` and the fixed branching data, never the ambient word-growth rate.
2. To obtain `σ=1` from a branching recursion one needs a **matched-cost** branching/addressing lemma: a constant `C` with `F(Cn)≥F(n)^C` at the same exponent, ideally `M=1` (`(H,...,H)_1` generated by letters) or, for binary Grigorchuk, `(B_Γ(n),B_Γ(n))_1 ⊆ B_Γ(2n+O(1))` instead of Fink's Lemma 4.4 bound `2(n+n)=4n`. Fink's improved Grigorchuk recursion has `a=4,b=2` (factor-2 overhead), giving `σ=1/2`, still short of `1`. No cost-free `d`-branch product lemma is proved for any named group; exponential word growth counts elements, not cheap independent branch coordinates.

### Claim D34-3 (literal D-C without exponential-growth hypothesis is false; D-C needs the T hypothesis) — **PROVED (literature)**

The Grigorchuk group is f.g., branch (hence infinite rigid stabilizers), not virtually solvable, and regular branch over `K` (index 16), but has intermediate word growth `|B_Γ(R)| ≤ e^{R^{0.767}}`. Therefore
`s_R ≤ |B_Γ(R)| ≤ e^{R^{0.767}}`, so `log s_R / R ≤ R^{-0.233} → 0`: **the Grigorchuk group is type-poor**, while Fink Thm. 4.5 gives `e^{n^{0.5}} ≼ f_Γ(n) ≼ e^{n^{0.767}}` (intermediate conjugacy growth). The same cardinality argument applies to its finite-index subgroup `G'` (still non-VS, same subexponential growth), so the literal local-H5 statement "non-VS ⇒ exponential ball cycle types" is also false without a growth hypothesis.

Consequences:
- The ledger row D-C ("infinite rigid stabilizers + not VS ⇒ type-rich"), read literally without an exponential-word-growth hypothesis, is **refuted by the Grigorchuk group**. It must be stated for exponential-word-growth groups (as in T) or with an explicit exclusion of intermediate growth. With that restriction it remains **OPEN**.
- Fink's lower bound on conjugacy growth is fully compatible with type-poorness: many conjugacy classes can share a cycle type. Thus no Fink theorem can close D-C.

## 4. Connection to C36 tree-wreath orbit lemma

C36-2/3 proves that in a tree-aligned chief layer with a ball-addressable two-colour product cube on `m^r` leaves, outer fusion by `T≤W_{m,r}` still leaves `A_{m,r}(2)=exp(c_m m^r+o(m^r))` orbits, whereas full `Sym(k)` fusion collapses to `k+1`. This is the only known mechanism overcoming the global **multiset wall** for conjugacy classes. Its link to D-C is limited and must not be overclaimed:

- C36-3 counts `H`-**conjugacy classes** in a chief layer, not cycle types. For an element supported at the bottom `S_m`-coordinates, its cycle type on the next tree level depends only on the global multiset of coordinate cycle types (sum of cycle-count vectors), so `A_{m,r}` distinct `W_{m,r}`-orbits can collapse to only `O(k)` cycle types. A separate "tree-orbit separates cycle type" lemma is missing.
- C36-3 assumes a ball-addressable product cube and a nonabelian-simple or full `F_p^k` chief layer; the named branch towers' finite level quotients are `p`-groups whose minimal normal subgroups are central of order `p` (`k=1`), so C36-3 does not apply to GS3/Grigorchuk/Hanoi towers.
- To adapt C36 to D-C one needs either (i) a ball-addressable product cube whose tree-wreath orbits survive the cycle-type map (e.g. via non-bottom/upper-level permutation effects, cf. D33-8 parity sums), or (ii) local H5 in `K`. Neither is proved.

## 5. Bounded conjugacy width and infinite conjugacy classes: no Route D closure

- **Lemma 4.2 (infinite classes).** Applies to every branch group, hence to Grigorchuk, GS3 and Hanoi3; it rules out finitely many total conjugacy classes for these. It does **not** apply to Basilica (`B` not branch) or `a3_094` (branch not proved). It does not touch D-C: a type-poor non-VS group can have infinitely many conjugacy classes (Grigorchuk itself, Fink `f(n)≥e^{n^{0.5}}`).
- **BCW / finite commutator width.** Cor. 5.12 gives BCW for Grigorchuk; Prop. 5.1 gives finite commutator width `≤3N`; Lemma 5.2 gives finite abelianization. BCW is not inherited by finite-index subgroups (Example 5.6), so it does not pass to branching subgroups or cancel the index issues for Basilica. For GS3, Thm. 5.9 would require just-infiniteness, a rooted element and finite commutator width; the last is not supplied by Fink, so BCW for GS3 is not established here. Hanoi3 is a regular branch group that is not just infinite, so Cor. 5.11/Thm. 5.9 does not apply; Fink only notes such branch groups can fail BCW.
- **Route D-A'.** D6-4/D7-3 already force any just-infinite finite-rigid counterexample to have finite abelianization and non-solvable branching subgroup; BCW's finite-abelianization consequence adds nothing. Finite commutator width does not imply BCW (Thm. 5.3, nilpotent groups) nor VF/VS, so no D-A' exclusion follows.
- **Route D-C.** BCW cannot imply type-richness: the Grigorchuk group has BCW, is non-VS, has infinite rigid stabilizers and infinite conjugacy classes, yet is type-poor (D34-3). Conversely finitely many classes imply BCW (Lemma 5.4) but are already excluded for branch groups by Lemma 4.2; that exclusion is far weaker than type-richness. Hence Fink's Section 5 results do not close D-C or D-A'.

## 6. Adversarial audit and exact open remainder

**Audit points.**
1. Fink Theorem 4.3 hypotheses (`finitely generated`, `branch`, finite-index regular over `H`) were checked against literature for Grigorchuk (index 16), GS3 (index 9), Hanoi3 (index 8); all pass. Basilica fails branch/finite-index regular branching; `a3_094` has no proof of branch/regular branch. No numerical `σ` is claimed for GS3/Hanoi3 without a computed `M`.
2. Fink's bounds are on **conjugacy growth**, not cycle-type variety. The implication `t≤f` is one-way; D34-3 exhibits a concrete group (Grigorchuk) where `f` is intermediate/lower `e^{n^{0.5}}` while `t` is subexponential by word growth. No overclaim that Fink implies type-richness.
3. D34-1 uses only the multiset upper bound on cycle-type vectors; different multisets can further collide under vector addition, so the upper bound is valid and conservative (no injectivity claim). Exponential transfer from local H5 still needs D3-5/localization or a collision-free encoding, not reproved here.
4. The explicit Hanoi branch identities were verified symbolically in `C_2*C_2*C_2`; the claim that the three section commutators generate `H'` was checked only in the depth-2 finite quotient (`|H_2|=648`, derived subgroup order 324 generated by the three pairwise commutators; **COMPUTATIONAL**, not all-`n`). Hence `M_H≤14` is labelled conditional.
5. D34-3 is a genuine correction to the literal ledger/local-H5 wording, not a failure of the exponential-growth programme `T`: Grigorchuk/Fabrykowski–Gupta are already excluded from `T` by growth (D5 growth correction), and the named exponential candidates GS3/Basilica/Hanoi are not touched.

**Exact open remainder.**
1. State and prove D-C only for exponential-word-growth groups (or add an exponential-growth hypothesis to local H5); as literally written, D-C and local H5 are refuted by Grigorchuk / `G'`.
2. Prove local H5 in exponential-growth branching subgroups: GS3 `K=G'` (index 9), Basilica `K=B'` (3-generated, bilipschitz transfer D33-6), Hanoi `K=H'` (index 8), and settle whether `a3_094` is branch/non-VS/type-rich.
3. Strengthen Fink's recursion to exponential conjugacy growth/type variety: needs a matched-cost branching lemma (`M=1` or cost-free `d`-branch product cube) or a non-multiset tree-orbit-to-cycle-type separation lemma; neither is known. Exponential-word growth alone does not supply either; whether GS3/Hanoi have exponential conjugacy growth is open (no literature found).
4. C36-3 cannot be applied to D-C as stated (classes vs cycle types; p-group towers; missing product cube).
5. No Route D gate closes from Fink's BCW / infinite-conjugacy-class results; Grigorchuk is a BCW, non-VS, type-poor control.

## 7. Reproducibility

Light inline Python only: formal sections in `C_3*C_3` for the GS3 `p=3` supported commutator (reduced length 14) and in `C_2*C_2*C_2` for the three Hanoi branch witnesses; depth-2 Hanoi permutation check (`|H_2|=648`). No files or shared docs written; no heavy BFS/GAP.
