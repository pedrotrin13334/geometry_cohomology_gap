# Agent G1f report: G1-D′ in full, exhaustive census, certificates, sparse extensions

Date: 2026-12-17. Scope: finish G1-D′ for all odd primes `m>=17` and all
nonempty proper supports `T`, run exhaustive algebraic census for
`m=11,13,17`, clear every census case with LB<17 rigorously, and extend
checks for cyclic / affine rank-one / monomial sparse templates.
Status labels: PROVED / PROVED UNDER HYPOTHESES / COMPUTATIONAL /
GOAL-CONJECTURE-HEURISTIC. No shared docs edited.

## Files added

Scripts:
- `scripts/g1f_algebraic_cycle.py` (exact symbolic depth-3 cycle-type
  evaluator for arbitrary words; self-test against direct permutations)
- `scripts/g1f_census_core.c` (exact algebraic pair-LB census over masks)
- `scripts/g1f_census_split_core.c` (root-id / reflection / rotation split)
- `scripts/g1f_run_census.py` (compile + run census/split outputs)
- `scripts/g1f_low_cases_maq.py` (parallel GAP `MaximalAbelianQuotient`
  certificates for all census supports with LB<17)
- `scripts/g1f_census_summary.py` (summary JSON + low-case clearing check)
- `scripts/g1f_structured_large_check.py` (larger-prime structured patterns)
- `scripts/g1f_sparse_families_ext.py` (monomial d=3..8 + root-class lemma
  arithmetic checks)
- `scripts/g1f_rootid_lemma_check.py` (finite check of Lemma G1f-B)

Outputs:
- `output/g1f_canonical_B8_words.txt` (730 nonempty canonical words length<=8;
  identity handled separately)
- `output/g1f_census_m11.tsv`, `g1f_census_m13.tsv`, `g1f_census_m17.tsv`
- `output/g1f_census_split_m11.tsv`, `g1f_census_split_m13.tsv`,
  `g1f_census_split_m17.tsv`
- `output/g1f_low_cases_maq.json` (503 GAP certificates)
- `output/g1f_census_summary.json` (summary + explicit low-case lists)
- `output/g1f_structured_large_check.json`
- `output/g1f_sparse_families_ext.json`
- `output/g1f_rootid_lemma_check.json`

## 1. Analytic lemmas

Template: alphabet `A=Z/m`, states `{I,R,S}`, `R` root `r(i)=i+1` with
sections `R` on `T` and identity elsewhere; `S` root reflection `s(i)=-i`,
root-only. Write `eps(a)=1_T(a)`, `C=A\T`.

### Lemma G1f-A (algebraic depth-3 cycle-type formula for arbitrary words) — PROVED

For any word `w` over `{R,r=R^{-1},S}` of length `<=8`, its root map is
affine `sigma_w(a)=alpha_w a+beta_w (mod m)`, `alpha_w in {+1,-1}`, and its
first-level section at letter `a` is `R^{e_w(a)}` with
\[
 e_w(a)=\sum_{(\mathrm{sl},\mathrm{sh},c)\in\mathcal T_w}
       c\,\varepsilon(\mathrm{sl}\,a+\mathrm{sh}\bmod m),
\]
stored symbolically by folding `cur:=cur*h` with
`e_{gh}(a)=e_g(sigma_h(a))+e_h(a)`, `sigma_{gh}=sigma_g sigma_h`,
where `R` contributes `(1,1)` with `+eps(a)`, `r` contributes `(1,-1)` with
`-eps(a-1)`, and `S` contributes `(-1,0)` with no term.

The depth-3 cycle type is then determined exactly by `m,e_w,sigma_w`:
- depth-2 action of `R^E` on `m^2` points: `E=0 mod m^2` gives `m^2`
  fixed points; `E=0 mod m, E!=0 mod m^2` gives `m` cycles of length `m`;
  otherwise one cycle of length `m^2`;
- root rotation `alpha=1, beta!=0`: one top `m`-cycle, cycle-product
  exponent `E=sum_a e_w(a) mod m^2`; if `E=0` gives `m^2` cycles of length
  `m`, if `E=0 mod m, E!=0` gives `m` cycles of length `m^2`, otherwise
  one cycle of length `m^3`;
- root identity `alpha=1,beta=0`: each letter `a` independently has
  depth-2 cycle type of `R^{e_w(a)}`;
- root reflection `alpha=-1`: fixed letter `a*=beta/2 mod m` has fiber
  type of `R^{e_w(a*)}`; each root 2-cycle `{a,tau(a)}` with
  `tau(a)=-a+beta` has cycle-product exponent `E=e_w(a)+e_w(tau(a)) mod m^2`
  and gives `m^2` 2-cycles if `E=0`, `m` cycles of length `2m` if
  `E=0 mod m, E!=0`, otherwise one cycle of length `2m^2`.
All possible depth-3 cycle lengths are in
`{1,2,m,m^2,m^3,2m,2m^2}`; pairs are `(root D_m-class, cycle type)`.
QED.
Verification: `scripts/g1f_algebraic_cycle.py` self-test matches direct
level-3 permutation cycle types for random words at `m=11,13`. Lemma
G1e-A is the special case `w=S R^k`.

### Lemma G1f-B (root-identity geometric witness lemma) — PROVED

Let `m>=11` be an odd prime, `T` nonempty proper, `C=A\T`, and
`rho(u)=-u-1`. Consider the four words in `B_8`:
identity `1` and
- `w_A=RSRS`, with `e_A(a)=eps(-a)+eps(a-1)`;
- `w_C=RRSRRS`, with `e_C(a)=eps(-a)+eps(-a+1)+eps(a-2)+eps(a-1)`;
- `w_B=RSRSrSrS`, with `e_B(a)=d(-a)-d(a)`, where
  `d(x)=eps(x)-eps(x-1)`.

Let `z_w=#{a:e_w(a)=0}`. Then the four root-identity cycle types are
distinct in at least three values (indeed `z=0` and `1<=z<=m-1` give
distinct root-identity depth-3 cycle types, since `|e_w|<m`):
1. `w_A`: setting `v=-a`, `z_A=#{v: v in C and rho(v) in C}
   = |C\cap rho(C)|`, and `z_A<=|C|<m`.
2. `w_C`: `z_C=#{v: v,v+1,rho(v),rho(v+1) in C}`. Put
   `U={v:v,v+1 in C}` and `phi(v)=-v-2=rho(v+1)`. Then
   `z_C=#{v in U: phi(v) in U}`. The identity map injects this set into
   `C\cap rho(C)`: if `v,phi(v) in U`, then `v in C` and
   `rho(v)=phi(v)+1 in C`. Hence `z_C<=z_A`. If equality holds and
   `C\cap rho(C)` is nonempty, any `v` in it must be in `U`, giving
   `v+1 in C`, and `rho(v+1)=phi(v) in U` gives `rho(v+1) in C`;
   hence `v+1 in C\cap rho(C)` and induction forces `C=Z/m`,
   contradicting `T` nonempty. Thus equality holds iff `z_A=z_C=0`.
3. `w_B`: `z_B>=1` because `e_B(0)=0`. If `z_B=m`, then
   `d(-a)=d(a)` for all `a`. Putting `g(a)=eps(a)+eps(-a-1)`, one has
   `d(a)-d(-a)=g(a)-g(a-1)`, so `g` is constant `c in {0,1,2}` and
   `mc=sum_a g(a)=2|T|`. Since `m` is odd, `m|2|T|` implies
   `m||T|`, impossible for `0<|T|<m`. Hence `1<=z_B<=m-1`.
4. The identity word has `z=m`. If `z_A!=z_C`, then `{m,z_A,z_C}` are
   three distinct values; if `z_A=z_C`, then both are `0` and `z_B`
   lies in `{1,...,m-1}`, so `{m,0,z_B}` are three distinct values.
QED.
Finite verification: `output/g1f_rootid_lemma_check.json` checks all 2046
supports at m=11, all 8190 at m=13, and 5000 seeded random supports at
m=17 with zero failures.

Explicit witness families in the G1-D′ direction (for context with the
G1e-A/root-rotation/`S R^k`/`W` language):
- Root rotations `R^j`, `j=1,...,8`: for prime `m>=17` and proper
  nonempty `T`, the cycle-product exponent is `j|T| !=0 mod m`, so each
  is a single `m^3`-cycle (Lemma G1d-A); their rotation `D_m`-classes are
  `j=1,...,8` (since `j<m-j`), giving 8 analytic pairs.
- Extra rotation words `RSrS`, `RRSrrS`, `RRRSrrrS` (lengths 4,6,8) have
  translation classes 2,4,6 and total section-exponent coefficient 0, so
  their cycle-product exponent is `E=0`; they give `m^2` cycles of length
  `m`, distinct from the `m^3` cycle of `R^j` in the same root class,
  adding 3 analytic pairs (11 rotation-root pairs total for `m>=17`).
- Lemma G1f-B supplies 3 distinct root-identity pairs (identity plus
  `RSRS`, `RSRSrSrS`, `RRSRRS`), bringing the uniform analytic total to
  14. The remaining 3 needed pairs in the cycle-type count come from
  reflection words (including `S R^k` of the G1e-A type and signed
  length-6/7/8 reflection words); reflection-pair count `>=3` is verified
  exhaustively for m=11,13,17 (split census) and Theorem G1f-C proves the
  final `>=17` bound directly without needing to case-split them.

### Theorem G1f-C (G1-D′ proved for all odd primes m>=17, all proper T) — PROVED

For every odd prime `m>=17` and every nonempty proper `T subset Z/m`, the
cycle-type/root-class lower bound on `B_8` is `>=17`, hence
`E_cl^{G_3}(B_8)>=17`.

Proof (uniform abelian section-sum quotient; independent of `T` shape).
Write the level-3 action on triples `(a,b,c) in (Z/m)^3`:
\[
 R(a,b,c)=(a+1,\ b+\varepsilon(a),\ c+\varepsilon(a)\varepsilon(b)),
\qquad
 S(a,b,c)=(-a,\ b,\ c).
\]
Truncation to the first two coordinates is a well-defined homomorphism
`tau:G_3 -> G_2` onto the level-2 group (the generators and their inverses
preserve the prefix property; `tau(G_3)` is the group generated by
`tau(R),tau(S)`). Every element `g in G_2` acts uniquely in the form
\[
 g(a,b)=(\sigma(a),\ b+e_g(a)), \qquad \sigma\in D_m,\ e_g:Z/m\to Z/m.
\]
Define `Phi(g)=sum_{a in Z/m} e_g(a) mod m`. This is a group homomorphism:
for `g circ h`, `e_{gh}(a)=e_h(a)+e_g(sigma_h(a))`, so summing over `a`
and using that `sigma_h` is a permutation gives
`Phi(gh)=Phi(g)+Phi(h)`. Now `Phi(R_2)=sum_a eps(a)=|T| mod m` and
`Phi(S_2)=0`. Therefore
\[
 \varphi_T=\Phi\circ\tau : G_3\longrightarrow Z/m
\]
is a group homomorphism with `varphi_T(R)=|T| mod m`, `varphi_T(S)=0`.
Since `m` is prime and `0<|T|<m`, `|T|` is invertible mod `m`; thus
`varphi_T(R)` generates `Z/m`, and the image has order `m>=17`.
The 17 words `R^j`, `-8<=j<=8,` lie in `B_8` (length `<=8`; 17-power
abelian tariff, Lemma G2b-2), and their images
`varphi_T(R^j)=j|T| mod m` are pairwise distinct because any nonzero
difference `1<=|j-j'|<=16` is strictly less than `m` (`m>=17`) and
therefore not divisible by the prime `m`.
Distinct elements in an abelian quotient cannot be conjugate in `G_3`,
so these 17 words occupy 17 distinct `G_3`-conjugacy classes. Hence
`E_cl^{G_3}(B_8)>=17`. QED.

This closes the entire G1-D′ residual: **no exceptions** for any odd prime
`m>=17` and every nonempty proper `T`. (For composite odd `m`, the same
homomorphism gives image order `m/gcd(m,|T|)`; the 17-word conclusion holds
whenever `gcd(m,|T|)=1` and `m>=17`.)

### Lemma G1f-D (cyclic sparse template, m>=17) — PROVED

For the cyclic template on `A=Z/m` with root group `C_m=<r>` and the state
`R` having root `r` and sections on any `T` (properness irrelevant for
root classes), the 17 words `R^j`, `-8<=j<=8`, lie in `B_8` and have
pairwise distinct root permutations `r^j` because `0<|j-j'|<=16<m`. Since
`C_m` is abelian, every singleton is its own root `P`-conjugacy class, so
the pairs `(root P-class, depth-3 cycle type)` are automatically distinct
for all 17 words. Hence the root-class/cycle-type LB is `>=17` for every
`T` and every `m>=17`. QED.
Arithmetic check `m=17,19,23,29,31`:
`output/g1f_sparse_families_ext.json`.

### Lemma G1f-E (affine rank-one sparse template, p>=17) — PROVED

For the affine template on `A=F_p`, root group `P=AGL(1,p)` generated by
multiplication `x->a x` (`a` primitive mod `p`) and translation `x->x+1`,
consider words `H^j`, `-8<=j<=8`, where `H` is the state with root
multiplication by `a` (sections arbitrary on `T`). In `AGL(1,p)`:
- the identity `x->x` is a class by itself (the `u=1,j=0` word);
- any affine map with multiplier `u!=1` is conjugate by a translation to
  `x->u x`; hence maps with the same `u!=1` form a single `P`-conjugacy
  class, and different `u` give different classes;
- the nonzero translations form one further conjugacy class, distinct
  from all multiplier classes and from the identity.
For `p=17`, `a` has order `16`; `j=-8..8` hits all 16 residues mod 16,
giving 16 distinct multiplier-type classes (including identity), and the
translation state supplies the 17th distinct root `P`-class.
For `p>=19`, `p-1>=18>16`, so `j=-8..8` gives 17 distinct residues mod
`p-1` (17 distinct multiplier classes), and the translation class supplies
an 18th. Thus in all cases there are at least 17 distinct root
`P`-classes realized by words in `B_8`; adding cycle types is unnecessary.
Hence the pair LB is `>=17` for every `T`. QED.
Arithmetic check primes `17,19,23,29,31`:
`output/g1f_sparse_families_ext.json`.

## 2. Exhaustive algebraic support census (m=11,13,17) — COMPUTATIONAL

C core `scripts/g1f_census_core.c` evaluates the exact algebraic formula of
Lemma G1f-A on the 730 nonempty canonical shortest `B_8` words
(`output/g1f_canonical_B8_words.txt`) plus the identity word, for every
nonempty proper mask `1..2^m-2`, and deduplicates exact
`(root D_m-class, cycle-type)` pairs. This is a valid lower bound because
every listed word has length `<=8` and lies in `B_8`.

Results (`output/g1f_census_summary.json`, TSVs):

| m | supports | min LB | max LB | LB<17 cases | histogram LB<17 |
|---|---:|---:|---:|---:|---|
| 11 | 2,046 | 14 | 22 | 273 | 14:16, 15:20, 16:237 |
| 13 | 8,190 | 15 | 24 | 230 | 15:4, 16:226 |
| 17 | 131,070 | 17 | 28 | 0 | — |

Full histograms (m=11: 14:16,15:20,16:237,17:377,18:587,19:431,20:278,
21:92,22:8; m=13: 15:4,16:226,17:697,18:1346,19:2183,20:1839,21:1178,
22:552,23:156,24:9; m=17: 17:198,18:1150,19:6153,20:16567,21:29693,
22:29891,23:25223,24:14947,25:5592,26:1344,27:270,28:42) are stored in
`output/g1f_census_summary.json`. All 503 `LB<17` masks for m=11,13 are
listed explicitly there (`below_17_cases`) and in
`output/g1f_low_cases_maq.json`; m=17 has none.

Split census (`g1f_census_split_core.c`) for m=11,13,17 shows the
algebraic decomposition is exact (`LB = rot + id + refl`): every support
has `id_count>=3` and `refl_count>=3`; rotation-pair count is exactly 8
(m=11), 9 (m=13), and 11 (m=17) for every support. At m=17:
`min_id=3, min_refl=3, min_rot=11, min_total=17`; `rotcnt=11` for all
131,070 supports; the joint minimum `(id,refl)=(3,3)` occurs for 198
supports, exactly the 198 supports with LB=17. `id_hist` is
`3:10960, 4:64597, 5:55513`, and `refl_hist` is
`3:226, 4:3315, 5:20985, 6:40982, 7:36447, 8:19735, 9:7104, 10:1846,
11:388, 12:42`. This matches the analytic root-id lemma G1f-B and the
explicit rotation/reflection witness decomposition above.

## 3. Rigorous clearing of all census LB<17 cases — GAP certificates

### Theorem G1f-F (all 503 low census cases cleared) — COMPUTATIONAL CERTIFICATE

For every support among the 273 m=11 and 230 m=13 census cases with
algebraic pair-LB `<17`, `scripts/g1f_low_cases_maq.py` ran GAP's
`MaximalAbelianQuotient(G_3)` on the level-3 permutation group and
recorded an actual epimorphism `G_3 -> Ab`:
- m=11: all 273 cases have `AbelianInvariants=[2,121]`,
  `Order(Range)=242`, `ord(image R)=121`, `ord(image S)=2`;
- m=13: all 230 cases have `AbelianInvariants=[2,169]`,
  `Order(Range)=338`, `ord(image R)=169`, `ord(image S)=2`.
In every case `ord(image R)=m^2>=17`. By the 17-power abelian tariff
(Lemma G2b-2), the 17 words `R^j`, `-8<=j<=8`, have 17 distinct images in
this abelian quotient and hence 17 distinct `G_3`-conjugacy classes;
therefore `E_cl^{G_3}(B_8)>=17` for every one of these supports as well.
No failures; data `output/g1f_low_cases_maq.json` and summary check
`output/g1f_census_summary.json` (`below_17_uncleared=0`).
Combined with the census, this clears **all nonempty proper supports for
m=11 and m=13** (cycle-type LB clears the others directly), in addition
to Theorem G1f-C for all m>=17. QED/COMPUTATIONAL CERTIFICATE.

## 4. Larger structured supports — COMPUTATIONAL check

`scripts/g1f_structured_large_check.py` evaluated the algebraic pair LB on
structured near-full and interval/periodic/random supports at larger
primes using the canonical B8 words:

| m | patterns tested | min LB | max LB | below17 |
|---|---:|---:|---:|---:|
| 19 | 52 | 17 | 25 | 0 |
| 23 | 56 | 17 | 28 | 0 |
| 29 | 63 | 17 | 28 | 0 |
| 31 | 65 | 17 | 27 | 0 |

Patterns include all cosingleton shifts (near-full complement size 1),
near-full complements of intervals length 2..4 and pairs at distances 1..3,
intervals, periodic mod 2/3 supports, parity-even, and 12 seeded random
supports per prime. Minimum 17 occurs at cosingleton missing 1.
Data: `output/g1f_structured_large_check.json`. This is redundant
consistency evidence alongside the proof of Theorem G1f-C.

## 5. Sparse monomial / hyperoctahedral extension — COMPUTATIONAL

`scripts/g1f_sparse_families_ext.py` extends the G1e probes to monomial
templates `d=3..8` (alphabet `2d`, pair-rotation and single-pair-flip
roots, state sections on pair supports), with six nonempty proper pair
supports each (deduplicated). Results in
`output/g1f_sparse_families_ext.json`:
- `d=3`: `B_8=112`, `P_classes=8`, `LB=12` for all supports; beta
  `log(112)/8=0.590<0.6`, so below the stage-1 threshold (not a survivor).
- `d=4`: `B_8=203/204`, `P_classes=13`, `LB=19` for all tested supports.
- `d=5`: `B_8=333`, `P_classes=14`, `LB=19`.
- `d=6`: `B_8=438`, `P_classes=20`, `LB=25` (`pair0_pair1`) or `33`.
- `d=7`: `B_8=482`, `P_classes=18`, `LB=20`.
- `d=8`: `B_8=490`, `P_classes=26`, `LB=27`.
All `d>=4` tested cases have LB>=19 and beta>=0.66. No general analytic
theorem for the monomial family is proved here (GOAL); cyclic and affine
rank-one large-degree cases are covered analytically by Lemmas G1f-D/E.

## 6. Status ladder after G1f

- **PROVED:** Lemma G1f-A (arbitrary-word algebraic depth-3 cycle-type
  formula); Lemma G1f-B (root-id geometric witness lemma, 3 distinct
  root-id pairs for all odd primes m>=11); **Theorem G1f-C = G1-D′ for
  all odd primes m>=17 and all nonempty proper T via the uniform
  section-sum homomorphism `Phi circ tau: G_3 -> Z/m`**; Lemma G1f-D
  cyclic template m>=17; Lemma G1f-E affine rank-one p>=17.
- **COMPUTATIONAL / RIGOROUS COMPUTATION:** exhaustive census m=11,13,17
  with all LB<17 cases listed; GAP abelianization certificates clearing
  all 503 low m=11/13 cases (`ord(image R)=m^2`); structured larger-prime
  checks m=19,23,29,31 all >=17; monomial d=3..8 probes.
- **CLEARED OUTCOMES:** G1-D′ has no exceptions and is proved for every
  prime `m>=17`; all proper supports for primes 11,13 are cleared by
  census + GAP certificates; all proper supports for primes >=17 cleared
  analytically by Theorem G1f-C (17-power tariff).
- **GOAL / OPEN:** general analytic lower bound for monomial sparse
  templates (all d>=4 computational >=17, d=3 below beta threshold);
  small-prime cyclic/affine cases below p,m=17 not covered by Lemmas
  G1f-D/E (only probes inherited from G1e, some capped); no uniform
  closed-form abelianization formula for all composite m beyond the
  order-`m/gcd(m,|T|)` consequence of Theorem G1f-C.

## Audit notes

- The proof of Lemma G1f-B was checked for every support at m=11,13 and
  5000 random supports at m=17 (`output/g1f_rootid_lemma_check.json`).
- GAP outputs in `output/g1f_low_cases_maq.json` are actual
  `MaximalAbelianQuotient` epimorphisms (not hypothesized invariants);
  each certificate is checked for `ord_R>=17` and counted in
  `output/g1f_census_summary.json`.
- The main new theorem G1f-C uses only group homomorphism properties
  (truncation + sum of first-level translation exponents), the prime
  support-size nonvanishing `|T|!=0 mod m`, and the previously audited
  17-power abelian tariff G2b-2. No heuristic step is used.
