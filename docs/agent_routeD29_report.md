# Route D29 report: three-route attack on D-C; pro-2 power collapse and quantitative multiset obstruction; D-C OPEN (2026-12-18)
Scope: Route D29, D-C only. Read D14/D15/D17/D18 reports and ledger D-C row only. No shared doc edited; only this report written. All computations inline/light/single-threaded. Labels: **PROVED**, **COMPUTATIONAL**, **GOAL/OPEN**.

## 1. Route 1: `a3_094aa47880`, `q_n` family, and pro-2 collapse
### Claim D29-1 (simpler rigid involution and reduced presentation) — PROVED
With `A=(C,A)`, `B=(B,A)σ`, `C=(B,A)`, put `T:=BC^{-1}`, `P:=CA^{-1}`. Exact formal sections give:
- `T` is the pure root swap `(1,1)σ`, hence `T²=1`;
- `P=(T,1)` (root trivial, section 0 `T`, section 1 `1`), hence `P²=1` and `P∈rist_G(0)` with exact support depth 2;
- `C=PA`, `B=TC`, and the recursion becomes `A=(PA,A)`, `P=(T,1)`, `T²=P²=1`.
All identities are immediate from the section product formula (root-id elements multiply sectionwise). Consequences: `A` has root trivial and sections `(PA,A)`, so `A^n` has sections `((PA)^n,A^n)`; `[A,P]=APA^{-1}P` is supported in branch 0. Finite-level orders of `A_n` for levels `1..15` are `1,1,2,4,8,8,16,32,32,64,64,128,128,256,256` (**COMPUTATIONAL**), evidence that `A` has infinite order; an all-`n` proof was not obtained. This presentation is simpler than the depth-9 word `w` and may help later classification, but gives no D-C type variety by itself: all conjugates of the involution `P` have the same cycle type, and disjoint copies again give only multisets.

### Claim D29-2 (pro-2 power collapse) — PROVED
Let `g` act on a level of a binary tree with 2-power order `2^e`. A cycle of length `2^j` under `g^k` splits into `2^{min(v2(k),j)}` cycles of length `2^{j-min(v2(k),j)}`. Hence the cycle type of `g^k` depends only on `v2(k)` (truncated at the largest occurring `j`). Thus all powers of one 2-element realize at most `e+1` cycle types; on binary level `d`, max element order of the Sylow 2-subgroup is `2^d`, so at most `d+1`. For `q_n`, D18 gives exact support depth `2n+9` and finite order, so **all powers of `q_n` give at most `2n+10` distinct cycle types**, regardless of whether `ord(q_n)` is unbounded. In particular, proving unbounded `ord(q_n)` would prove non-VF/infinite order data, but by itself cannot yield exponential type variety.

### Claim D29-3 (multiset obstruction for the explicit `q_n`-power family) — PROVED for this family; not a global obstruction
The lift `w_n=(q_n,1)=w(A^nwA^{-n})∈rist_G(0)` has an explicit word of length `<=2n+20` in the generators. A power realizing valuation `t` is `w_n^{2^t}`, explicit cost `<= (2n+20)2^t`. If such factors (or their conjugates) are placed on pairwise disjoint branches, they commute and their cycle type is the disjoint-union multiset of local types. The number of available item classes `(n,t,k valuation)` with construction cost `<=C` is `O(C)` (sum over `t` of `C/2^t`). By D29-5 below, these products have only `exp(O(R^{2/3}))=exp(o(R))` distinct cycle types among words of construction cost `<=R`. So the `q_n`-power independent-decoration strategy cannot prove D-C even if `ord(q_n)` is unbounded. Products on overlapping/nested supports or noncommuting commutators are not covered.

### Claim D29-4 (orders reproduced; unboundedness still OPEN) — COMPUTATIONAL / GOAL
An independent recursive section-order computation reproduced exactly `ord(q_n)=32,64,128,128,512,1024` for `n=1..6` (timeout at `n=7` under the light budget). No all-`n` lower bound on `ord(q_n)` was proved; it remains **OPEN**. Thus the `a3` infinite-torsion-rigid candidate still has no D-C resolution; if `G` is type-poor and not VS it would refute D-C, but neither side is decided.

## 2. Route 2: GS3 and Basilica rigid copies
### Claim D29-5 (GS3: exact reduction to a local H5 statement) — PROVED reduction / missing implication GOAL
GS3 is regular branch over `K=G'` with `[G:K]=9` (standard input, D16-9), and `h=(g_0,1,1)∈rist(0)` with `h∈K`. Thus copies of every `k∈K` occur as arbitrarily deep rigid elements, and D3-5 depth-1 localization is linear in word length. Consequently type-poorness of `G` forces type-poorness of `K`; proving D-C for GS3 reduces to proving that an infinite/non-VS `K` has exponentially many cycle types in its own balls (**local H5**). The data do not provide this: `h` is torsion (order 3 or 9 at computed levels), its powers realize at most `O(depth)` cycle types by the p-group analogue of D29-2, and the top-three-branch power decoration collapses to multisets (D15-2: 10 types for 729 words). No new local cyclic or decoration family gives exponential variety.

### Claim D29-6 (Basilica: branching inside `B'` but localization in `B` still fails) — PROVED obstruction / no new lemma
D16-10/C12-4 gives `B'×B'<=ψ(B'∩St(1))`, so `L:=B'∩St(1)`, which has finite index in `B'`, is itself branching. However `B/B'≅Z²` is infinite while `St(1)` has finite index in `B`; hence no level stabilizer (nor `L`) has finite index in `B`. Linear word-metric transfer from `L` to `B` therefore fails, and even proving `B'` type-rich in its intrinsic metric would not embed its balls into `B`-balls with linear distortion. `B'` localization remains blocked by the established infinite-index obstruction; no new localization route was found.

## 3. Route 3: general reduction and quantitative multiset lemma
### Claim D29-7 (quantitative multiset lemma) — PROVED
Suppose local types of construction cost `c` number `N(c)=O(c^d)` (cumulative; `d>=0`). The generating function for multisets of total cost `<=R` is `prod_c (1-x^c)^{-N(c)}`. Saddle-point near `x=e^{-t}` gives `log F ~ const*t^{-(d+1)}` and degree `~t^{-(d+2)}`; setting `t=R^{-1/(d+2)}` yields
\[
  \log \#\{\text{multisets cost}\le R\}=O\bigl(R^{(d+1)/(d+2)}\bigr)=o(R).
\]
For `N(c)=O(c)` (`d=1`) this is `exp(O(R^{2/3}))`. Thus even polynomial-in-cost local vocabularies only give subexponential global cycle-type variety under independent rigid decoration.

### Claim D29-8 (precise missing implication for D-C) — PROVED formal reduction / GOAL
Assume `G` level-transitive, regular branch over finite-index `K`, with linear depth-1 localization (`D3-5`). Then:
1. `G` type-poor `<=>` `K` type-poor (at least `G` type-poor implies `K` type-poor).
2. Infinite rigid stabilizers give only unbounded support depth/order/infinite subgroup in `K`; by D29-2/D29-5/D29-7 these yield only subexponential global type variety through powers or disjoint copies.
3. Therefore the missing implication is precisely: **if `K` is not virtually solvable, then the local cycle-type vocabulary of `K` is exponential in word cost** (local H5). Equivalently type-poor `K` (and hence `G`) must be virtually solvable whenever `rist` is infinite in this finite-index branch setting.
No proof of (3) was obtained; it is essentially D-C localized. Without finite-index/linear localization (Basilica), even step (1) fails, so D-C cannot follow from infinite rigid stabilizers alone by current multiset technology.

## 4. Adversarial audit
1. **D29-1.** Exact root/section algebra checked from the stated recursions; `CA^{-1}=(T,1)` uses only root-id componentwise section multiplication. `P²=1` follows because `T²=1`; `A` infinite order is **not** proved (only finite-level orders through 15 shown).
2. **D29-2.** Valid for all finite-level actions of a pro-2 group; cycle splitting under powers is exact. It does not say arbitrary products of 2-elements have few types — only cyclic powers.
3. **D29-3/D29-7.** Counting covers only independent disjoint-support products and uses explicit construction cost; overlapping supports and commutators are outside the count. No global type-poor theorem is claimed.
4. **D29-4.** Orders `q_1..q_6` match D18 exactly; timeout at `q_7` is reported, not hidden. Unbounded orders remain OPEN.
5. **GS3/Basilica.** GS3 reduction uses the standard regular-branch input; Basilica obstruction `B/B'≅Z²` is unchanged. Neither yields a realizable exponential family or a type-poor non-VS example.
6. **D-C status.** **GOAL/OPEN.** Three distinct attempts (a3 pro-2 `q_n`, GS3/Basilica rigid copies, general reduction/counting) were made; none closes D-C. No overclaim.

## 5. Reproducibility
Only inline Python was used (no new scripts/output written): section recursion for `A,B,C`, verification of `T=BC^{-1}`, `P=CA^{-1}=(T,1)`, and recursive order computation reproducing `q_1..q_6` orders and `A_n` orders through level 15. All computations single-threaded, `nice`, short timeouts.
