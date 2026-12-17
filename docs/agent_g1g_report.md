# Agent G1g report: F8-G1res residual and shared G3e-O3 sparse large-orbit gates

Date: 2026-12-17. Scope: attack the residual F8 G1 gate (F8-G1res:
monomial/hyperoctahedral sparse family and small-prime/composite odd
support extensions) and the shared G3e-O3 sparse-large-orbit gate.
No shared docs were edited. Labels: **PROVED**, **PROVED UNDER
HYPOTHESES**, **COMPUTATIONAL / COMPUTATIONAL CERTIFICATE**, **GOAL**.
Every new claim is audited adversarially in Section 5.

## Files added

Scripts:
- `scripts/g1g_dihedral_lift.py`
- `scripts/g1g_monomial.py`
- `scripts/g1g_g3e_connection.py`
- `scripts/g1g_gap_small.py`

Outputs:
- `output/g1g_dihedral.json`
- `output/g1g_monomial.json`
- `output/g1g_g3e.json`
- `output/g1g_gap_small.json`

---

## 1. Dihedral template: lifted section-sum homomorphism and full odd residual

Template (as in G1e/G1f): alphabet `A = Z/m`, states `{I,R,S}`;
`R` has root rotation `r(a)=a+1` and sections `R` on `T` and identity
elsewhere; `S` has root reflection `s(a)=-a` and trivial sections.
For odd `m >= 3`, `emptyset != T subsetneq Z/m`, write `t=|T|`,
`g = gcd(m,t)`, `d = m/g`.

### Lemma G1g-A (lifted section-sum homomorphism) — PROVED

Let `G_2`, `G_3` be the level-2 and level-3 permutation groups of the
template. Put
\[
 O = \operatorname{ord}_{G_2}(R_2) = m\,d = m^2/g = g\,d^2 .
\]
For every `w in G_3`, its first-level sections are powers of `R_2`:
`w|_a = R_2^{e_w(a)}` with `e_w(a) in Z/O`, uniquely determined.
The map
\[
 \Phi_2 : G_3 \longrightarrow Z/O,\qquad
 \Phi_2(w)=\sum_{a\in Z/m} e_w(a)\pmod O
\]
is a group homomorphism, with `Phi_2(R)=t mod O` and `Phi_2(S)=0`.
The image of `R` under `Phi_2` has order `d^2`; explicitly,
\[
 \Phi_2(R^j)=j\,t \pmod O,\qquad
 O\mid (j-j')t \iff d^2\mid (j-j').
\]
Consequently, if `d^2 > 16` (equivalently `d >= 5`), the 17 words
`R^j`, `-8 <= j <= 8`, all lie in `B_8` and have pairwise distinct
abelian images; hence
\[
 E_{\mathrm{cl}}^{G_3}(B_8) \ge 17 .
\]
No primality of `m` is used.

**Proof.** (i) Sections are powers of `R_2`: the generators `R_3` and
`R_3^{-1}` have sections `R_2^{1_T(a)}` (respectively powers of `R_2^{-1}`
at preimages), and `S_3` has trivial sections; products of sections are
therefore in the cyclic subgroup `<R_2>` of `G_2`. (ii) `ord(R_2)=O`:
`R_2` has root order `m`; in `G_2`, `R_2^m` fixes the first letter and
translates the second letter by `t`, because the root orbit visits each
letter once and `|T|` letters carry an `R` section. Thus `R_2^m` has
order `d=m/gcd(m,t)`, so `ord(R_2)=m d=m^2/g=g d^2`. (iii) For `w,h in
G_3`, the section identity `(wh)|_a = w|_{sigma_h(a)} h|_a` and
commutativity inside `<R_2>` give
`e_{wh}(a)=e_w(sigma_h(a))+e_h(a) mod O`. Summing over `a` and using that
`sigma_h` permutes `Z/m` gives `Phi_2(wh)=Phi_2(w)+Phi_2(h)`. The map is
well-defined because `e_w(a)` is read from the actual section
permutation `w|_a in <R_2>`, whose order is `O`. (iv) For `R`, the
sections are `R_2` at the `t` letters of `T` and the identity elsewhere,
so `Phi_2(R)=t mod O`; `S` has trivial sections. (v) With `m=g d`,
`t=g t'` and `gcd(d,t')=1`, we have
`gcd(O,t)=gcd(g d^2,g t')=g`, so `t` has additive order `O/g=d^2` in
`Z/O`. The last equivalence follows. QED.

**Status:** Lemma G1g-A is **PROVED**. The finite arithmetic checks (all
`m<=201` odd and all proper `t`, plus random-word homomorphism checks at
`m=3,5,7,9`) are in `output/g1g_dihedral.json`; all pass.

### Corollary G1g-A1 (all odd supports with `d>=5`) — PROVED

For every odd `m>=3` and every nonempty proper `T`, if
`d=m/gcd(m,|T|)>=5`, then `E_cl^{G_3}(B_8)>=17`.

This covers:
- every odd prime `m>=5` and every proper `T` (including `m=5,7,11,13`,
  not only `m>=17`; the G1f-C argument is sharpened, and the m=11,13 GAP
  certificates of G1f-F become consistent redundant evidence);
- every composite odd `m` whose support size `t` satisfies
  `m/gcd(m,t)>=5` (e.g. at `m=9`, `t` not divisible by `3`; at `m=15`,
  `t` with `gcd(15,t) in {1,3}`).

### Corollary G1g-A2 (exact residual for odd m) — PROVED

For odd `m`, `d=m/gcd(m,t)` is odd; for a nonempty proper `T`,
`d=1` is impossible, so the only residual `d<5` case is `d=3`. This is
equivalent to
\[
 m=3c\ (c\ \text{odd}),\qquad |T|=c\ \text{or}\ 2c,
\]
including `m=3` (`c=1`). The classification script verifies this for all
`m<=201` (10,032 of 10,100 odd supports have `d>=5`; exactly 68 residual
supports, all of the stated form).

### Residual `d=3`: stage-window and exact data

| `m` | support family | exact data | status |
|---:|---|---|---|
| 3 | all 6 nonempty proper supports | `B_8=265`, `B_8/B_7=1.4324<1.5`, `beta=0.6975`, cycle LB 13-14 | **COMPUTATIONAL**; excluded from F8 stage-1 by ratio |
| 5 | all 30 nonempty proper supports | `B_8=613`, ratio `1.7768`, `beta=0.8023`, cycle LB 15-19; `|G_3|=97,656,250`, `G_3^ab=[2,25]`, `ord(image R)=25` | **PROVED >=17** by G1g-A (`d=5`, order 25); GAP confirms all 30 |
| 7 | samples | `B_8=723`, ratio `1.928`, cycle LB 14-18 | **PROVED >=17** by G1g-A (`d=7`, order 49) for all supports |
| 9 (`d=3`) | 20 supports (incl. cosets `{0,3,6}`, intervals, random) | `B_8=483/731`, ratio `1.6047/1.9493`, cycle LB 21-30 | **COMPUTATIONAL** (all sampled >=17) |
| 9 (`d=3`) | 4 GAP samples (`{0,1,2}`, `{0,3,6}`, `{0,1,3}`, `{4,5,6}`) | `|G_3|=354,294` or `188,286,357,654`; `G_3^ab=[2,27]`, `ord(image R)=27>=17` | **COMPUTATIONAL** |
| 15 (`d=3`) | samples `{0..4}`, `{0,3,6,9,12}` | `B_8=731/483`, ratio `1.9493/1.6047`, cycle LB 39/27 | **COMPUTATIONAL** (>=17) |

For `m=5`, the cycle-type lower bound alone is `<17` for many supports,
but Lemma G1g-A proves `E_cl>=17` via the cyclic quotient of order
`d^2=25`; this is a warning against reading a low cycle-type LB as a
counterexample. GAP values are in `output/g1g_gap_small.json` (live
m=3/m=5 runs; m=9 recorded from the same construction earlier in the
session) and window/cycle data in `output/g1g_dihedral.json`.

**Residual obligation (GOAL):** prove `E_cl^{G_3}(B_8)>=17` for the
infinite `d=3` family `m=3c` (`c>=3` odd), `|T|=c` or `2c`.
Sufficient candidates: (a) prove the full abelianization image of `R`
has order `O=m d=3m` (observed in GAP at `m=9`: order `27=3m`), or
(b) prove a uniform cycle-type/root-class bound (samples give LB>=21 at
`m=9` and >=27 at `m=15`). At present this is a genuine open residual
inside F8-G1res, though no counterexample was found.

---

## 2. Monomial / hyperoctahedral sparse family (all `d>=4`)

Template (as in G1e/G1f): alphabet `A = 2d` indexed by pairs
`(i,b) in Z/d x {0,1}`; states `{I,H,T}` with roots
- `H`: pair rotation `r(i,b)=(i+1 mod d,b)`, sections `H` on both letters
  of pairs in a nonempty proper support `S subsetneq Z/d`, identity
  elsewhere;
- `T`: single-pair flip `f(i,b)=(i,b xor 1)` for `i=0`, identity on other
  pairs, all sections identity.

Root group `P = C_2^d semidirect C_d` (order `2^d d`). For a root element
`(h,f)` (`h in Z/d`, `f in F_2^d`), conjugation by `P` preserves `h` and
acts on `f` by rotation shifts and even additions on each cycle of
shift-by-`h`; hence the `P`-conjugacy class is determined by `h` and the
cyclic necklace of the parity vector
`p_j = sum_{i equiv j mod gcd(d,h)} f_i` (`j=0..gcd(d,h)-1`).

### Theorem G1g-B (monomial root-class lower bound, all `d>=6`) — PROVED

For the monomial template above, the root map of a word in `B_8` depends
only on the state roots `r,f` (not on the section support or on deeper
sections). The number of distinct `P`-conjugacy classes realized by root
images of `B_8` is:
- `d>=17`: at least 17. **Proof (PROVED):** the words `H^j`,
  `-8<=j<=8`, lie in `B_8` and have root rotations `r^j`; `P`-conjugation
  preserves the rotation exponent `h in Z/d`, and the 17 residues `j mod d`
  are distinct since `d>=17`.
- `12<=d<=16`: at least `d+5>=17`. **Proof (PROVED):** the pure rotations
  `H^j` realize all `d` residues mod `d` (shortest `|j|<=8`), giving `d`
  classes. The five words
  `T`, `THTh`, `HHThhT`, `ThTHHTh`, `hhhTHHHT` (lengths `1,4,6,7,8`) have
  net rotation `0` and pairwise distinct nonzero flip necklaces for every
  `d>=6` (verified symbolically for `d=6..60`); together with the
  rotation classes they give at least `d+5` classes.
- `6<=d<=11`: exact symbolic enumeration of the length-8 root word ball
  gives `P`-classes `{6:20, 7:18, 8:26, 9:26, 10:32, 11:26}` (all `>=18`),
  with explicit 17-word witness sets recorded in `output/g1g_monomial.json`.
  **COMPUTATIONAL CERTIFICATE** for these six finite values, hence
  unconditional for all `d>=6` when combined with the analytic ranges.

Consequently `E_cl^{G_3}(B_8)>=17` for every `d>=6`, every support `S`,
and every choice of sections (the root-class argument is
section-independent).

**Audit note.** The proof uses only root conjugacy classes, so it is
stronger than the standard 3-state pair-support template for `d>=6`:
arbitrary letter-level supports and arbitrary state sections do not
change the root images of words in the two root states.

### `d=4,5`: exhaustive pair-support cycle-type certificate — COMPUTATIONAL CERTIFICATE

For the standard template with `H` self-sections on both letters of a
nonempty proper pair support `S subsetneq Z/d`, exact level-3 cycle-type
plus root-class lower bounds over all supports:
- `d=4`: 14 supports, `B_8 in {203,204}`, LB `=19` for all; ratio
  `B_8/B_7 <= 1.2289 < 1.5`; `P_classes=13`.
- `d=5`: 30 supports, `B_8=333`, LB `=19` for all; ratio
  `333/236=1.4110 < 1.5`; `P_classes=14`.
- `d=3` (for completeness): 6 supports, `B_8=112`, LB `=12`, beta
  `log(112)/8=0.5898<0.6`, ratio `<=1.1667`; outside stage-1 beta.

Thus, for the standard monomial pair-support family:
- every `d>=4` and every nonempty proper support has either
  `E_cl>=19` (`d=4,5` computationally; `d>=6` root classes / finite
  certificates) or `E_cl>=17` (`d>=6`), so **no** template can have
  `E_cl(B_8)<=16`;
- `d=4,5` also fail the F8 last-ratio condition `>1.5` in the tested
  standard family, and `d=3` fails `beta>0.6`.

**Scope/audit limitation.** For `d=4,5` the LB=19 certificate is only for
the standard 3-state pair-support template with `T` root-only. Wider
`d=4,5` variants (arbitrary letter-level supports, nontrivial `T`
sections, alternative root generator pairs) are not exhaustively screened
here; for `d>=6` the root-class proof covers arbitrary sections/supports
with the root outputs `r,f`. This is recorded as an exact residual below.

---

## 3. Connection to G3e-O3 (sparse large `P`-orbit families)

Under tight zero excess (`E_cl^{G_m}(B_8)=E_P<=16`), G3e-1 gives
`g_m=g_1` and injective root outputs; G3e-5 reduces unbounded alphabet at
bounded `g_m` (after level-m twin compression) to unbounded `P`-orbit
size. The G1g splitting results give the following large-orbit closures.

### 3.1 Abelian root groups — PROVED (from L7/Cor 69.2)

If `P` is abelian and `E_cl^P(B_8(P))<=16`, then all `P`-conjugacy
classes are singletons, so `|B_8(P)|<=16`; Lemma 7 / Cor 69.2 forces
every state root image to have order `<=16`. If `g_m<=g_0` is bounded,
`P` is generated by `<=g_0` elements, and its order is bounded by a
function of `g_0` (in fact their orders divide `lcm(1..16)=720720` when
cyclic). Hence a regular abelian orbit (in particular cyclic `C_m` with
`m->infinity`) cannot remain under budget at bounded `g_m`.
Equivalently, if some root output has order `>=17`, its 17 powers
`j=-8..8` are 17 distinct singleton classes. This directly handles cyclic
large-orbit actions.

### 3.2 Cyclic and affine rank-one templates — PROVED for standard roots

- **Cyclic `C_m` on `Z/m`, `m>=17`:** root classes are singletons; the
  17 powers `R^j` (`-8<=j<=8`) have distinct roots `r^j` since
  `0<|j-j'|<=16<m`. **PROVED** (already G1f-D; arithmetic verified for
  `m=17..50` in `output/g1g_g3e.json`, including small `m=5` probes
  `LB=17..19` from G1e).
- **Affine rank-one `AGL(1,p)`**, standard root states multiplication by
  primitive `a` and translation `+1`: **PROVED** (G1f-E) that `H^j`,
  `-8<=j<=8`, plus the translation state give at least 17 root
  `P`-classes for `p>=17` (16+1 at `p=17`, 17+1 for `p>=19`). Arithmetic
  checked for primes `17..47` in `output/g1g_g3e.json`; small `p=5`
  probes `LB=18..20` from G1e.

### 3.3 Monomial large orbit — PROVED (`d>=6`, arbitrary sections)

The monomial group `P=C_2^d semidirect C_d` acts with orbit size `2d` on
`A=2d`; Theorem G1g-B gives `>=17` root classes already for `d>=6` and
in particular for every unbounded `d>=17` family, independent of sections
and support. **PROVED** for the standard root outputs `r,f`.

### 3.4 Dihedral large orbit — PROVED except `d=3`

For `P=D_m` regular on `Z/m` with the standard template, Lemma G1g-A
closes every proper support with `m/gcd(m,|T|)>=5`, in particular every
odd prime `m>=5` and most composite supports. The only residual is the
`d=3` family `m=3c`, `|T|=c,2c` (Section 1). For `m=3` the stage-1
ratio fails; for `m>=9` samples are `>=17`, but the general `d=3`
splitting remains **GOAL** (G3e-O3 residual).

### 3.5 Counterexamples / non-window cases found

- Monomial `d=3`: `E_cl` cycle LB `12<17`, `B_8=112`, `beta=0.590<0.6`
  (outside F8 stage window).
- Dihedral `m=3`: cycle LB `13-14<17`, ratio `1.432<1.5` (outside
  window).
- Dihedral `m=5`: cycle-type LB `15-18<17` can occur even inside the
  stage window (`ratio=1.777`, `beta=0.802`), but G1g-A proves
  `E_cl>=17` via the order-25 cyclic quotient; GAP agrees. No actual
  stage-window counterexample was found.
- Existing root-only finite boundary `D_29` (`E=16`, saturation 1) remains
  outside the non-finite/unsaturated window (G3e).

---

## 4. F8 scope audit and exact remaining obligations

### 4.1 What G1g closes relative to F8

- **Dihedral odd template:** all proper supports with
  `d=m/gcd(m,|T|)>=5` (all odd primes `m>=5`; most odd composites) satisfy
  `E_cl^{G_3}(B_8)>=17` — **PROVED**. For the residual `d=3` family:
  `m=3` has ratio `<1.5` for all 6 supports (**COMPUTATIONAL**, excluded
  from F8 window); `m=9,15` samples have cycle LB `>=21,27` and m=9 GAP
  samples `ord(image R)=27` (**COMPUTATIONAL**); general `m=3c>=9` is
  **GOAL**.
- **Monomial standard pair-support family:** for every `d>=4` and every
  nonempty proper support, `E_cl>=19` (`d=4,5` exhaustive
  **COMPUTATIONAL CERTIFICATE**) or `>=17` (`d>=6` root classes; finite
  `d=6..11` certificate). `d=3` is outside beta; `d=4,5` also fail the
  ratio condition. **No monomial counterexample in the F8 window** for
  this family.
- **G3e-O3:** cyclic (abelian/root powers), affine rank-one standard
  roots, monomial `d>=6`, and dihedral `d>=5` are **PROVED**; residual
  dihedral `d=3` and arbitrary decorated/general generating-set variants
  remain **GOAL**.

### 4.2 Exact remaining obligations (not silently closed)

1. **G1g-O1 (dihedral `d=3` infinite family).** Prove
   `E_cl^{G_3}(B_8)>=17` for all odd `m=3c` (`c>=3`), `|T|=c` or `2c`.
   Candidate routes: full abelianization image of `R` of order `O=3m`
   (observed `27` at `m=9`), or uniform cycle-type splitting. Until this
   is proved, F8-G1res is not fully closed for the dihedral template,
   even though all tested supports have LB>=17.
2. **Exact `E_cl` at dihedral `m=3`.** Currently only cycle LB 13-14 and
   ratio `<1.5`; exact class count not required to exclude the F8 window
   but remains an open finite template question.
3. **Monomial `d=4,5` wider variants.** The LB=19 certificate covers the
   standard pair-support template; arbitrary letter-level supports,
   nontrivial `T` sections, or alternative root generator pairs at
   `d=4,5` are not screened. For `d>=6` the root-class proof is robust.
4. **G3e-O3 general generating-set/decorated variants.** The cyclic
   bounded-order argument is general for abelian `P`; affine/monomial/
   dihedral proofs are stated for the standard root outputs (plus
   arbitrary sections for `d>=6` monomial root classes). Arbitrary
   generating subsets and decorated orbit columns remain shared with
   G3e-O4/O5.
5. **Even `m` / even-alphabet sparse extensions** were not in the G1g
   scope (task specified small-prime/composite odd extensions).

---

## 5. Adversarial audit

- **G1g-A:** The proof does not assume `m` prime. Section exponents are
  taken modulo `O=ord_{G_2}(R_2)`, not modulo `m`; using mod `m` would
  lose the `m^2` factor. The image order `d^2` is computed as
  `O/gcd(O,t)` with `O=g d^2`, `t=g t'`, `gcd(d,t')=1`. The 17-power
  tariff applies to distinct elements of an abelian quotient, which
  cannot be conjugate; no assumption on exact `E_cl` of the full group is
  made. For `d=3`, `d^2=9<17`, so G1g-A genuinely does not close the
  residual; we did not claim it does.
- **G1g-B root conjugacy invariant:** The invariance of the rotation
  exponent `h` under `P=C_2^d semidirect C_d` conjugation is checked: the
  quotient `P/C_2^d` is abelian, and conjugation by rotations shifts `f`
  while flips add `g+shift_h(g)` preserving per-cycle parity; hence
  `(h, necklace)` is a complete invariant, and distinct `h` alone already
  separate conjugacy classes. For `d>=17` the words `H^j` have shortest
  length `|j|<=8`, so they are in `B_8`; no inverse-state convention
  issue (negative `j` uses `H^{-1}` within the symmetric ball).
- **Root classes vs cycle types:** For `d>=6` we use root classes only;
  for `d=4,5` the root class count is only 13/14 (<17), so the LB=19
  genuinely uses depth-3 cycle types. The exhaustive `d=4,5` computation
  uses exact level-3 permutations and all nonempty proper pair supports
  (`14` and `30`); support `{0,1}` at `d=4` gives `B_8=203` (not 204),
  and the ratio remains `<1.5`.
- **Small m=5 warning:** Cycle-type LB can be 15 inside the stage
  window; only the lifted abelianization proves `>=17`. This is why
  low cycle LB values are not counterexamples.
- **GAP data:** `output/g1g_gap_small.json` contains live GAP runs for
  m=3 all supports and selected m=5 supports (`1.2s` single-threaded);
  m=9 sample outputs were computed earlier in the same session and are
  labeled recorded rather than rerun; m=5 all-30 identical observation is
  also labeled earlier observation. G1g-A analytically covers all m=5
  and m>=5 prime supports regardless of GAP.
- **F8 window nuance:** The stage window also requires saturation
  `<1/2` and non-finite level growth. Our verdicts do not rely on
  assuming saturation for the closed families; where they are needed
  (e.g. m=5), GAP orders (`|G_3|=97,656,250`) and the standard prime-m
  odometer order-growth argument are consistent. The residual `d=3`
  family can satisfy beta/ratio/saturation (m=9 samples), so it is the
  one place where an actual F8 window gap remains.

## 6. Status summary

- **PROVED:** Lemma G1g-A (lifted section-sum homomorphism; cyclic
  quotient of order `d^2`, 17 classes for `d>=5`); Corollary G1g-A1/A2
  (all odd dihedral supports with `d>=5` closed; residual exactly
  `m=3c, |T|=c,2c`); Theorem G1g-B analytic ranges `d>=17` and
  `12<=d<=16` (monomial root classes); cyclic/abelian large-orbit bound
  from L7/Cor69.2; affine/monomial standard-root large-orbit closures.
- **COMPUTATIONAL CERTIFICATE:** monomial root-class enumeration
  `d=6..11` (`>=18` classes, explicit 17-word witnesses); monomial
  `d=3,4,5` exhaustive pair supports (LB 12,19,19).
- **COMPUTATIONAL:** small-prime dihedral window/sample data
  (`m=3,5,7,9,15`), GAP small-order/abelianization records.
- **GOAL / OPEN:** dihedral `d=3` infinite family `m=3c>=9`,
  `|T|=c,2c`; exact `E_cl` at `m=3`; wider monomial `d=4,5` variants;
  general G3e-O3 decorated/arbitrary-generating-set variants; even-`m`
  sparse extensions.
