# Agent G1l report: even two-orbit closure, multi-orbit projection/O4, regular-action scope, monomial search

Date: 2026-12-17. Scope: continue G1k on remaining F8-G1res/G3e-O3/O4
items: (1) even-m two-orbit decorated residual d=2 and even d=1;
(2) arbitrary regular D_m action/general T and generating pairs;
(3) general decorated-column O4 beyond two-orbit; (4) uniform monomial
d=4,5 all-table dichotomy. No shared docs were edited. Labels:
**PROVED**, **CONDITIONAL**, **COMPUTATIONAL**, **GOAL**. Audit in
Section 6.

## Files added

Scripts:
- `scripts/g1l_even_two_orbit_proof.py`
- `scripts/g1l_projection_o4.py`
- `scripts/g1l_regular_scope.py`
- `scripts/g1l_monomial_search.py`

Outputs:
- `output/g1l_even_two_orbit.json`
- `output/g1l_projection_o4.json`
- `output/g1l_regular_scope.json`
- `output/g1l_monomial.json`

---

## 1. Even-m two-orbit decorated residual — **PROVED closed (m>=4)**

Template: even `m>=4`, `P=D_m` on two natural orbits `O1,O2` (size m
each), state R self-sections on `T subset A`, S root-only. Write
`t_i=|T cap O_i|`, `g=gcd(m,t0,t1)`, `d=m/g`, `O=m*d=g*d^2`.

### 1.1 d>=3 — **PROVED**

The orbit-wise section sums `Phi_{2,1},Phi_{2,2}:G_3->Z/O` of
Lemma G1k-A exist for even m as well (root permutations preserve each
`O_i`; `Phi_{2,i}(S)=0`). For even m, `chi_s:D_m^ab->C_2` with
`chi_s(R)=0`, `chi_s(S)=1` is a homomorphism (relations
`r^m=s^2=1`, `srs=r^{-1}` hold mod2 since m is even). Hence
`Psi=(Phi_{2,1},Phi_{2,2},chi_s)` is a homomorphism. Writing
`t_i=g a_i`, `gcd(d,a0,a1)=1`, the element `(t0,t1)` in `(Z/O)^2`
has order `O/gcd(O,t0,t1)=d^2`. For `d>=3`, `d^2>=9` and the 18 words
`R^j, S R^j` (`j=-4,...,4`) are pairwise distinct in `B_5`: pure
images `(j t0,j t1,0)` are distinct since differences `<=8<9<=d^2`,
and the S-coset has `chi_s=1`. Thus `E_cl>=18`.
(`output/g1l_even_two_orbit.json`: verified 39,440 parameter pairs for
even m<=60.)

### 1.2 d=2 — **PROVED by projection to single-orbit G1i**

If `d=2`, then `g=m/2` and `t0,t1` are multiples of `m/2`, hence in
`{0,m/2,m}`. Since `gcd(m,t0,t1)=m/2`, at least one of `t0,t1` equals
`m/2`. On that orbit `O_i`, restriction of the level-3 action is the
single-orbit natural `D_m` template with `|T_i|=m/2`, which is closed
by G1i Lemma G1i-A/B (`E_cl>=17` for all even m>=4). Restriction
`pi_i:G_3(A)->G_3(O_i)` is surjective with
`pi_i(B8(A))=B8(O_i)`; conjugation descends to conjugation, so
distinct quotient classes lift to distinct full classes:
`E_cl^{G3(A)}(B8(A)) >= E_cl^{G3(O_i)}(B8(O_i)) >=17`.
Checked: the condition `m/2 in {t0,t1}` holds in all 145 arithmetic
cases up to m=60; exact examples m4,6,8 all give `E_cl=38,45,52>=17`.

### 1.3 d=1 (even full-orbit) — **PROVED m>=6; m=4 stage fail**

`d=1` means `t_i in {0,m}`; proper nonempty T is a union of whole
P-orbits. `O=m`, `x^m=1`, `y^2=1`, and `yxyx=2*1_T` is central;
`exp_x mod m` (`x=R -> 1`, `y=S -> 0`) is a homomorphism
`G_3 -> Z/m` (relations consistent: `x^m`, `y^2`, `yxyx=b` with
`exp_x(b)=2`, `b^m=1`). Hence `(D_m conjugacy class of root,
exp_x mod m)` is a conjugacy invariant, and distinct pairs realized
by words of length<=8 give distinct classes.

- The 17-word witness W17 from G1k is distinct for every m>=7 (all
  nonzero symbolic collision differences are <=6, so no even m>=8
  divides one; direct checks confirm for even m=8..201).
- For m=6, `W18 = W17 + ['RRR']` gives 17 distinct pairs (all word
  counts give 18).
- Exact `E_cl` for m=4,6,8,10 equals the combinatorial pair count
  `10,18,28,40` (verified).
- m=4 has `E_cl=10<17`, but `B8=16`, `beta=0.347<0.6`, `ratio=1`
  (outside the F8 window). m=2 is degenerate (`S_3=1`, cyclic).

Thus all even-m two-orbit decorated cases with nonempty T are closed
for m>=6, and the only m=4 low case (`d=1`, `E_cl=10`) fails the stage
window; all other m=4 cases are closed (`d>=2`). T=empty is
twin/root-only and stage-failing.

---

## 2. Multi-orbit projection lemma and O4 — **PROVED (orbit-preserving class)**

### Lemma G1l-A (orbit restriction projection) — **PROVED**

Let a template have root group P acting on alphabet A with P-orbits
`O_1,...,O_r`, and suppose every state root and every section at a
letter of `O_j` preserves `O_j` (standard dihedral self-sections are
of this type). Restricting permutations of `A^3` to triples in `O_j^3`
gives a surjective homomorphism
\[
 \pi_j:G_3(A)\longrightarrow G_3(O_j),\qquad
 \pi_j(B_8(A))=B_8(O_j).
\]
If two elements of `B_8(A)` have non-conjugate images under `pi_j`,
they cannot be conjugate in `G_3(A)`. Hence
\[
 E_{\mathrm{cl}}^{G_3(A)}(B_8(A))\ge
 E_{\mathrm{cl}}^{G_3(O_j)}(B_8(O_j)).
\]
QED.

### Corollary G1l-B (standard dihedral decorated multi-orbit closure) — **PROVED**

For `P=D_m`, m>=4, acting on any disjoint union of natural and
regular P-orbits, with standard roots and state R self-sections on
each orbit support `T_j`, state S root-only:
1. **Any natural orbit with partial support `0<|T_j|<m`** gives
   `E_cl>=17` by projection to the single-orbit natural template
   (PROVED all odd m>=3 via G1h-A, all even m>=4 via G1h-B+G1l
   even d=2 of G1i).
   This covers all support patterns containing a partial natural orbit,
   including mixed natural+regular configurations.
2. **All supports full/empty with T nonempty** (union of whole
   P-orbits): the central invariance `(D_m root class, exp_x mod m)`
   gives `E_cl>=17` via the W17/W18 witness for odd m>=5 and even
   m>=8, m6 direct pair count; m4 has `E_cl=10` and fails beta/ratio.
   This holds for any number r of orbits (the presentation and pair
   invariant are orbit-count independent).
3. **A regular orbit with support equal to the rotation subgroup or
   reflected coset** gives closure by G1k-E (odd m>=5) and G1l regular
   scope (even m>=6).
4. **All supports empty** is the root-only twin case; it has finite
   stabilization and fails the stage window/compresses by G3e-5.

Verified category coverage for natural multi-orbit configurations at
m=5,7,9 and r=2,3 orbits: all `3^r-1` nonempty category patterns are
closed (by projection or full/empty union); only the all-empty pattern
is stage-failing/twin (`output/g1l_projection_o4.json`).

**Remaining O4 open scope:** decorated orbit-preserving templates in
which **every partial support is on a regular orbit with arbitrary
(non-subgroup/coset) support**, and decorated columns that do not
preserve P-orbits (non-orbit-separated columns; G3e-O4 general).

---

## 3. Regular D_m action scope and general T — **PROVED partial + GOAL**

Template: regular action of `D_m` on `A=D_m` (2m letters), R
self-sections on T, S root-only. Let `t0,t1` be the intersections of T
with the two left r-orbits R and sR; `g=gcd(m,t0,t1)`, `d=m/g`,
`O=g d^2`.

### 3.1 Phi_2 closure (non-exceptional order) — **PROVED**

The lifted section-sum `Phi_2:G_3->Z/O` (sum over all letters) plus the
reflection character `chi` (odd m: `D_m^ab=C_2`; even m: `chi_s`
component of `C_2^2`) gives 18 distinct images on `R^j, S R^j`
(`|j|<=4`) whenever `ord_{Z/O}(t0+t1)>=9`. Writing `t_i=g a_i`,
`gcd(d,a0,a1)=1`, this order is `d^2/gcd(d^2,a+b)`. Therefore every
regular support with `d^2/gcd(d^2,a+b)>=9` has `E_cl>=18`
(**PROVED**, all odd/even m).

### 3.2 Arithmetic exceptions and d=1 — **PROVED partial**

If `ord<9`, then `gcd(d^2,k)>d^2/9` with `k=a+b<=2d`, forcing
`d<18`. Enumerating all `d<=17` (`output/g1l_regular_scope.json`)
gives exceptions only for
`d in {1,2,3,4,5,6,7,8,12}`; none for `d>=18`.
- For `d=1` (proper nonempty T is `R` or `sR`): `O=m`, `x^m=1`,
  `yxyx=(1;1_A)` verified directly for odd and even m=4..9. The
  invariant `(D_m root class, exp_x mod m)` and the W17/W18 witness
  (same pair formula as Section 1.3) give `E_cl>=17` for all odd
  m>=5 and all even m>=6. m=4 has exact `E_cl=14<17` but `B8=32`,
  `beta=0.433<0.6`, `ratio=1` (outside F8 window).
- Exact computations extended to even regular m=4,6,8:
  Rsub `E_cl=14,27,41` (m4 stage fails; m6,8 >=17), mixed d=2
  `E_cl=38,45,52`; odd rows m=5..17 from G1j/G1k all `>=20`.

### 3.3 Residual regular and generating-set scope — **GOAL**

- Exceptional regular split supports `d in {2,3,4,5,6,7,8,12}`
  (specific proportions `a,b`): exact counts m<=17 all `>=18`
  (e.g. m5 d5 split `E_cl=65`; m7 d7 split `E_cl=90`), but no uniform
  proof yet.
- Arbitrary generating pairs/root outputs (e.g. two reflections beyond
  the tested D5 natural pair; alternative root pairs for affine /
  monomial sparse groups) remain **GOAL**. The transitive-action
  classification of G1k-D (natural/regular quotients) still applies as
  a structural reduction for standard roots.

---

## 4. Monomial d=4,5 all-table dichotomy — **COMPUTATIONAL / GOAL**

`output/g1l_monomial.json` adds an adversarial search:
- 100 random mixed tables per d (arbitrary/bit-constant/pair-constant)
  and 120 single/double mutations around six degenerate seeds per d.
- d=4: 220 tested, 205 reach pair-LB>=17 early, 15 low all
  `ratio=1.032<1.5`; d=5: 220 tested, 217 reach17, 3 low all
  `ratio=1.187<1.5`.
- Overall: no table with pair-LB<17 and `beta>0.6, ratio>1.5`.
Combined with G1h/G1j/G1k screens (bit-constant exhaustive,
pair-index-constant exhaustive, random arbitrary, mutations,
level-4 finite-stabilization checks for all low bit-constant tables),
the dichotomy holds in all screened families. A structural proof over
all `3^{16}`/`3^{20}` tables remains **GOAL** (no counterexample
found).

---

## 5. Conditional tight-window read

Under G3e-1 tight zero-excess `E_cl^{G_m}(B8)=E_P<=16` with non-finite
growth, level 3 is tight; any template with proved level-3 bound
`>=17` in its decoration scope is excluded. G1l expands the proved
scope to:
- even-m two-orbit decorated templates (all m>=4; m4 d1 stage fail is
  outside the window anyway);
- multi-orbit standard dihedral decorated templates with a partial
  natural orbit, full/empty union support, or regular Rsub/coset orbit;
- regular-action non-exceptional `Phi_2` order supports (`>=18`).
Not covered: regular exceptional splits, arbitrary generating pairs,
non-orbit-preserving decorated columns.

---

## 6. Adversarial audit

- **Even orbit sums.** Additivity of `Phi_{2,i}` uses only that root
  permutations permute each `O_i`; for even m `chi_s` is the
  homomorphism `D_m -> C_2` with `r->0,s->1` (relations hold mod2).
  The order calculation `O/gcd(O,t0,t1)=d^2` uses
  `gcd(d^2,a0,a1)=1`. Verified on 39,440 parameter pairs.
- **d=2 projection.** For `gcd(m,t0,t1)=m/2`, multiples of m/2 in
  `[0,m]` are `{0,m/2,m}`; gcd=m/2 forces at least one to be m/2.
  Restriction `pi_i(B8)=B8(O_i)` holds because B8 is exactly the set
  of images of words of length<=8, and the single-orbit even d=2
  theorem G1i is proved for all proper T of size m/2. Exact examples
  agree.
- **Even d=1.** `exp_x modm` well-defined relies on presentation
  `x^m=1,y^2=1,yxyx=2*1_T` central; verified in the model. W17
  distinctness for m>=7 is symbolic (all collision differences <=6);
  direct checks cover even m=8..201 and m=6 with W18 (17 distinct).
  Exact E_cl matches combinatorial pair counts 10/18/28/40. m4 low
  `E_cl=10` is genuinely stage-failing (beta .347, ratio 1).
- **Projection lemma.** `pi_j` is a homomorphism because every state
  root and every section preserves `O_j`; it does not apply to
  decorations whose sections mix different P-orbits, and that
  limitation is stated in the residual. The class injection argument
  uses `pi_j(B8)=B8_j` and conjugation equivariance; no reverse
  inequality is claimed.
- **Regular scope.** `ord<9 => d<18` proof:
  `d^2/9 < gcd(d^2,k) <= k <= 2d => d<18`; exact enumeration then
  covers all exceptions. Regular Rsub `exp_x` homomorphism and pair
  invariant were checked via presentation relations; exact match to
  `E_cl` on m5..17 is a strong sanity check. m4 Rsub `E_cl=14<17`
  but fails beta/ratio; not a counterexample to F8.
- **Monomial.** Still finite samples; no all-table proof. Low counts
  are pair-LB, not exact E_cl; however all low found have
  `ratio<=1.187<1.5`, so cannot satisfy the F8 window regardless of
  exact E_cl. Labels COMPUTATIONAL/GOAL.

---

## 7. Status summary

**PROVED**
- Lemma G1l-A orbit projection and Corollary G1l-B multi-orbit standard
  dihedral decorated closure (partial natural orbit, full/empty union,
  regular Rsub/coset).
- Even-m two-orbit closure: d>=3 via orbit sums (18 classes); d=2 via
  projection to single-orbit G1i; even d=1 via exp_x/root-class
  invariant + W17/W18 for m>=6 (m4 stage fail). All even m>=4
  nonempty-proper two-orbit decorated templates are F8-closed.
- Regular-action Phi_2 closure whenever `ord_{Z/O}(t0+t1)>=9`
  (E_cl>=18, all m), and regular d=1 Rsub/sRcoset via the same
  invariant for odd m>=5 / even m>=6.

**COMPUTATIONAL**
- 39,440 even orbit-sum parameter checks; 145 d=2 projection cases;
  exact d1 even rows m4/6/8/10 matching pair counts; regular exceptions
  enumeration; even regular exact rows m4/6/8; monomial adversarial
  search 440 tables (no high-ratio low case).

**GOAL / OPEN**
- Exceptional regular split supports (`d in {2,3,4,5,6,7,8,12}`).
- Arbitrary generating pairs/root outputs for nonabelian sparse groups
  (beyond tested D5 two-reflection and standard roots).
- Decorated columns that do not preserve P-orbits; regular-orbit
  arbitrary partial supports in multi-orbit templates.
- Uniform monomial d=4,5 all-table dichotomy.
