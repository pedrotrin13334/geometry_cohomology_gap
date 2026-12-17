# Agent G1k report: two-orbit O4 closure, dihedral action classification, regular Rsub proof, monomial dichotomy screens

Date: 2026-12-17. Scope: continue G1j on the remaining F8-G1res/G3e-O3/O4
items: (1) monomial d=4,5 uniform dichotomy; (2) general generating
sets / non-regular transitive actions for nonabelian sparse P;
(3) tight non-finite O4 decorated orbit splitting via exact metabelian
conjugacy. No shared docs were edited. Labels: **PROVED**,
**CONDITIONAL**, **COMPUTATIONAL**, **GOAL**. Audit in Section 6.

## Files added

Scripts:
- `scripts/g1k_two_orbit_proof.py`
- `scripts/g1k_regular_rsub.py`
- `scripts/g1k_dihedral_actions.py`
- `scripts/g1k_monomial_dichotomy.py`

Outputs:
- `output/g1k_two_orbit.json`
- `output/g1k_regular_rsub.json`
- `output/g1k_dihedral_actions.json`
- `output/g1k_monomial.json`

---

## 1. Two-orbit decorated dihedral cases — **PROVED for all odd m>=5**

Template: `P=D_m` (m odd >=5) acts diagonally on two natural orbits
`O1,O2`, each of size m (alphabet `A=O1 union O2`, size 2m). State R
has root r on both orbits and self-sections on `T subset A`; state S
has root s and trivial sections. Write `t_i=|T cap O_i|`,
`g=gcd(m,t0,t1)`, `d=m/g`, `O=ord_{G_2}(R_2)=m*d=g*d^2`. Non-twin
decorated orbits occur when the supports on O1,O2 are not matched by
a P-equivariant bijection (e.g. `T=O1` vs empty, or different split
counts).

### Lemma G1k-A (orbit-wise section sums; d>=3) — **PROVED**

For each P-orbit `O_i` define
\[
 \Phi_{2,i}:G_3\to\mathbb Z/O,\qquad
 \Phi_{2,i}(w)=\sum_{a\in O_i} e_w(a)\pmod O,
\]
where `e_w(a)` is the first-level section exponent in `<R_2>`. Since
the root permutation of every `w in G_3` permutes each `O_i`, the
usual multiplication formula gives
`Phi_{2,i}(wh)=Phi_{2,i}(w)+Phi_{2,i}(h)`; hence each `Phi_{2,i}` is
a homomorphism and `Phi_{2,i}(S)=0`.

Let `chi:G_3 -> D_m^ab=C_2` (m odd) be the reflection character
(`chi(R)=0`, `chi(S)=1`), and set
`Psi=(Phi_{2,1},Phi_{2,2},chi)`. Writing `t_i=g a_i` we have
`gcd(d,a0,a1)=1`, and `(t0,t1)` in `(Z/O)^2` has order
\[
 \frac{O}{\gcd(O,t_0,t_1)} = \frac{g d^2}{g}=d^2.
\]
If `d>=3` (d odd), `d^2>=9`. The 18 words `R^j, S R^j` for
`j=-4,...,4` all lie in `B_5`, and their `Psi`-images
\[
 (j t_0,j t_1,0),\qquad (j t_0,j t_1,1)
\]
are pairwise distinct: pure images differ only if `d^2 | (j-j')`,
impossible for `1<=|j-j'|<=8<9<=d^2`, and the S-coset has `chi=1`.
Therefore
\[
 E_{\mathrm{cl}}^{G_3}(B_8)\ge E_{\mathrm{cl}}^{G_3}(B_5)\ge18.
\]
No transitivity of the root action or shape assumption on T is used
beyond the two P-orbit decomposition. QED.

(`output/g1k_two_orbit.json`: verified for 41,528 `(m,t0,t1)`
parameter pairs up to m<=61, with `order_{Z/O}(t0,t1)=d^2` and 18
distinct images in every case.)

### Lemma G1k-B (full-orbit d=1) — **PROVED**

When `d=1`, `gcd(m,t0,t1)=m`, so `t0,t1 in {0,m}`: T is a union of
whole P-orbits (`T=O1`, `O2`, or `O1 union O2`). Then `O=m`, `x^m=1`,
`y^2=1`, and `yxyx=(1;2*1_T)` is a central element; since m is odd,
`1_T` is a multiple of it, so `G_3 ~= D_m x C_m` (for `T=O1`, `1_T`
is the indicator of an invariant orbit; for `T=A` it is constant).
Conjugacy classes in `D_m x C_m` are pairs
`(D_m class of root, n mod m)` with `n=exp_R-exp_r`. Conjugacy classes
of B8 elements are therefore counted by the distinct pairs
`(D_m-class(root of w), exp_R-exp_r mod m)` over words `w` of
length<=8.

The following 17 words of length<=5 have pairwise distinct such pairs
for every odd `m>=5`:
```
'', R, S, r, RR, RS, Sr, rr, RRS, Srr, RSRS, RSrS, SrSr,
RRSRS, RRSrS, RSrrS, SrSrr
```
Symbolic check: all collision conditions require an odd `m>=7` to
divide a nonzero difference among `{2,4,6}` (forbidden odd divisors
`{1,3,5}`), impossible; m=5 is checked directly (17 distinct pairs;
more generally all odd m=5..201 are checked in the output). Hence
`E_cl^{G_3}(B_8)>=17` for every odd m>=5 in the d=1 cases. QED.

### Corollary G1k-C (odd two-orbit decorated closure) — **PROVED**

For every odd `m>=5` and every nonempty `T subset O1 union O2`, either
`d=m/gcd(m,t0,t1)>=3` (18 classes via Lemma G1k-A) or `d=1` (17
classes via Lemma G1k-B). Thus all non-twin two-orbit decorated
dihedral cases are closed with `E_cl>=17`. The twin/root-only case
`T=empty` has `E_cl=(m+3)/2` on the root ball (at most 10 for
`m>=17`) but finite stabilization and fails the stage window.

Audit: the exact metabelian counts of G1j (m5..13) match this proof:
e.g. m5 singleton O1 exact `E_cl=83`, m7 mixed `E_cl=90`, full-orbit
m5..13 exact `E_cl=20,35,47,55,59` equal the 17-word pair counts.

**Even-m status:** For even m, orbit-wise sums still pair with
`chi_s` in `D_m^ab=C_2^2`; the argument closes `d` odd>=3 and `d>=4`
even, and requires separate treatment for `d=2` and even `d=1`
(where `2` is not invertible and `D_m x C_m` splitting fails). These
even residual two-orbit cases are **GOAL**.

---

## 2. General generating sets / non-regular transitive actions

### Lemma G1k-D (classification of odd D_m transitive actions) — **PROVED**

For odd m, every transitive action of `D_m` is isomorphic to one of:
- natural action of `D_e` on e vertices (degree e), for some `e | m`;
- regular action of `D_e` on `D_e` (degree 2e), for some `e | m`.
Proof: classify the stabilizer `H<=D_m`. The subgroups of `D_m` are
`1`, reflection subgroups order2, rotation subgroups `<r^e>` (normal),
dihedral subgroups `<r^e,s>` of order `2(m/e)`, and `D_m` itself.
Taking cosets gives respectively regular `D_m`; natural `D_m`;
regular `D_e` with `e` the index of the rotation subgroup; natural
`D_e` of index e; and degree1. QED.

Verified computationally by enumerating all subgroups generated by
element pairs for m=5,7,9,15 (`output/g1k_dihedral_actions.json`):
all subgroup types have degree/quotient matching natural or regular
`D_e` (e.g. m=15 has rotation subgroups of indices 2,6,10 and
dihedral subgroups of indices 3,5 plus reflections and trivial).

### Lemma G1k-E (regular Rsub case, all odd m>=5) — **PROVED**

Take the regular action of `D_m` on `A=D_m`, state R sections R on the
rotation subgroup `T=<r>` (even letter indices), S root-only. Then:
- `O=ord_{G_2}(R_2)=m`; `x=R` has `x^m=1`, `y=S` has `y^2=1`, and
  `c=yxyx=(1;1_A)` is central of order m;
- every element has normal form `x^a y^e c^b`; conjugation by `x`
  sends `(a,b) -> (a+2,b-1)` for reflections and acts trivially on
  rotations; conjugation by `y` sends `x^a c^b -> x^{-a} c^{a+b}`;
- `n=exp_x mod m = a+2b mod m` is conjugacy invariant, and conjugacy
  classes in `G_3` are in bijection with
  `(D_m-conjugacy class of root r^a s^e, n mod m)`;
- therefore `E_cl^{G_3}(B_8)` equals the combinatorial number of
  distinct pairs `(D_m-class(root w), exp_R-exp_r mod m)` over words
  length<=8, and the same 17-word witness as Lemma G1k-B shows
  `E_cl>=17` for all odd m>=5.

Comparison (`output/g1k_regular_rsub.json`): presentation relations
`x^m=1`, `yxyx` constant/central verified for m=5,7,9; combinatorial
pair counts and exact `E_cl` match exactly for m=5,7,9,11,13,15,17:
`20,35,47,55,59,63,65`. The reflected-coset support `T=sR` is
isomorphic via right multiplication by s (commutes with left P action).

### Computational extensions (outputs `g1k_dihedral_actions.json`, `g1j_*`)

- Exact regular-action rows extended to m=15,17 (Rsub and mixed):
  m15 Rsub `E_cl=63`, m15 mixed `65`, m17 Rsub/mixed `65`; all
  `B8/B7<=1.347`, `beta<=0.664`.
- G1j rows m5..13 regular actions: all exact `E_cl>=20` (up to 90 for
  m7 N=7-like support with pair-LB13, ratio1.949, beta0.824).
- Alternative generating pair D5 natural (two reflections): all
  window-passing supports exact `E_cl>=23` (e.g. T={0,1} E_cl31,
  saturation0.108); only small T={0} low E_cl7 outside beta/ratio.

### Remaining GOAL for item (2)

- Regular action with arbitrary `T` (not Rsub/reflected coset) for
  general odd m: exact counts m<=17 all large; structural lower bound
  and non-finite/stage exclusion not proved in general.
- Arbitrary generating pairs/root outputs of nonabelian sparse P beyond
  the tested D5 pair and standard roots; general O3 structural theorem
  remains **GOAL**.

---

## 3. Monomial d=4,5 dichotomy — **COMPUTATIONAL / GOAL**

Adds sharper finite-stabilization and new exhaustive subfamilies
(`output/g1k_monomial.json`):

- **Level-4 stabilization** for every low bit-constant table from
  G1j: all 18 d=4 lows have `|G_4|=|G_3|` in `{64,128}`; all 6 d=5
  lows have `|G_4|=|G_3|=160`. Together with G1i exact counts
  (`E_cl=13/26/14`) and ratios `<=1.187`, these are genuine finite
  (root-like) branch tables, not hidden delayed-kernel growers.
- **New exhaustive pair-index-constant families** (sections depend
  only on pair index i, same target on both bits; one state root-only;
  both orientations): d=4 162 tables -> 136 reach pair-LB>=17 early,
  26 low all `ratio=1.032<1.5`; d=5 486 tables -> 437 reach17, 49 low
  all `ratio<=1.187<1.5`; none passes the numerical stage.
- **Random pair-index-constant tables both states** (50 per d): d4
  49/50 reach17 with 1 low ratio1.032; d5 50/50 reach17.
- Prior G1j evidence remains: exhaustive 81 bit-constant tables per d,
  random arbitrary 150 per d all pair-LB>=17, mutations only low ratio
  cases; exact obstructions root-only/invariant `E_cl=13/14/16<17`
  and `H0_THfull` pair-LB16 / exact `E_cl=26`.

**Status:** still no table with pair-LB<17 and
`beta>0.6, ratio>1.5`; the uniform dichotomy over all arbitrary tables
remains **GOAL**. The finite branch is now supported by level-4
equality on every low bit-constant table.

---

## 4. Conditional tight-window read

Under G3e-1 tight zero-excess `E_cl^{G_m}(B_8)=E_P<=16` with
non-finite growth, level 3 is tight and any template with proved
level-3 bound `>=17` in its covered scope is excluded. G1k extends
that covered scope for standard-root odd two-orbit D_m decorated
templates (Lemma G1k-A/B) and regular Rsub/reflected-coset templates
(Lemma G1k-E); it does not cover arbitrary regular T or arbitrary
generating pairs.

---

## 5. Failed/abandoned exploratory computations

A large-m SNF check of `N=O` for regular exceptional split supports
(m>=21) was started and terminated after exceeding 120s; no result
from it is used. All reported computations are small or completed
well within limits (G1k scripts total a few seconds each).

---

## 6. Adversarial audit

- **Orbit-wise sums.** `Phi_{2,i}` is well-defined because root
  permutations preserve each P-orbit; the multiplication identity
  `e_{wh}(a)=e_w(sigma_h(a))+e_h(a)` summed over `a in O_i` gives
  additivity since `sigma_h` permutes `O_i`. For `m` odd and
  `g=gcd(m,t0,t1)`, `t_i=g a_i` with `gcd(d,a0,a1)=1`, so
  `gcd(O,t0,t1)=g` and `(t0,t1)` has order `d^2`. The 18-word
  distinctness uses only differences `<=8<9<=d^2`; `chi` separates the
  S-coset. Verified for 41,528 parameter pairs. No transitivity or T
  shape assumption is used for Lemma G1k-A.
- **Full-orbit 17-word witness.** Pairs `(D_m-class, n modm)` were
  computed from the explicit affine action of words; symbolic
  collision conditions are divisibility by nonzero differences
  `<=6`, whose only odd divisors are 1,3,5. For odd `m>=7` no
  collision; m=5 directly checked (17 distinct); direct checks up to
  m=201 all pass. The words have length<=5<=8. `T=O1/O2/both` all
  have `G_3 ~= D_m x C_m` because the orbit indicator is P-invariant
  and m odd makes 2 invertible.
- **Regular Rsub presentation/conjugacy.** `O=m`; `x^m=1` and
  `yxyx=(1;1_A)` were checked directly in the model for m=5,7,9;
  `c` central under x,y verified. Normal-form conjugation formulas
  give invariant `n=a+2b=exp_x` and class bijection to
  `(D_m root class,n)`; the combinatorial count matches exact
  independent `E_cl` for all seven m=5..17 where exact rows exist,
  which is a strong check of both derivations. Reflection coset
  support is isomorphic via right multiplication by s (left P action
  commutes with right multiplication).
- **Action classification.** Subgroup enumeration for m=5,7,9,15 is
  computational support; the proof itself is the elementary subgroup
  list of `D_m` with normal rotation subgroups. No claim about
  arbitrary generating pairs on these actions.
- **Monomial gap.** Pair-index-constant and bit-constant families are
  tiny subsets of all `3^{16}`/`3^{20}` tables. Level-4 equality is
  checked on low bit-constant tables only; it is not a proof that all
  low exact tables stabilize, nor that all remaining tables split.
  Labeled COMPUTATIONAL/GOAL; no unconditional dichotomy claimed.
- **Even-m two-orbit.** Lemma G1k-A works whenever `d` is odd>=3 or
  even>=4 (with appropriate chi); the `d=2`, even `d=1` cases are
  explicitly left GOAL and not claimed closed.

---

## 7. Status summary

**PROVED**
- Lemma G1k-A: odd m two-orbit D_m decorated cases with `d>=3` have
  `E_cl>=18` via orbit-wise section sums + reflection character.
- Lemma G1k-B: odd m two-orbit d=1 full-orbit cases have `E_cl>=17`
  via `G_3 ~= D_m x C_m` and the explicit 17-word witness.
- Corollary G1k-C: all odd-m nonempty-T two-orbit decorated cases
  closed; T=empty is finite/twin stage-failing.
- Lemma G1k-D: classification of transitive odd-dihedral actions into
  natural/regular quotients.
- Lemma G1k-E: regular D_m action with T=<r> (or reflected coset) has
  `E_cl>=17` for all odd m>=5 via central presentation and the same
  17-word pair argument; exact counts match m=5..17.
- Recap: natural dihedral standard all m>=4 closed; abelian general;
  monomial d>=6 root classes section-independent.

**COMPUTATIONAL**
- Verified presentation/conjugacy counts m=5..17; regular exact rows
  extended to m=15,17 (all `E_cl>=63`); transitive action subgroup
  enumeration m=5,7,9,15.
- Monomial level-4 stabilization for all 18+6 low bit-constant tables;
  exhaustive pair-index-constant families d4/d5 and random tables;
  no high-ratio low-pair case.

**GOAL / OPEN**
- Uniform monomial d=4,5 dichotomy over all tables.
- Regular dihedral arbitrary T; arbitrary generating sets/root outputs
  for nonabelian sparse P.
- Even-m two-orbit d=2/even d=1 residual; general decorated-column O4
  beyond two-orbit and standard-root scope.
