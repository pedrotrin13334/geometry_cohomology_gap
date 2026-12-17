# Agent G1m report: regular split exceptions, D5 generating pairs, O4 orbit reduction, monomial kernel reduction

Date: 2026-12-17. Scope: continue G1l on: (1) exceptional regular D_m
split supports d in {2,3,4,5,6,7,8,12}; (2) arbitrary generating
pairs/root outputs for nonabelian sparse P; (3) general O4 decorated
columns; (4) uniform monomial d=4,5 dichotomy. No shared docs edited.
Labels: **PROVED**, **CONDITIONAL**, **COMPUTATIONAL**, **GOAL**.
Audit in Section 6.

## Files added

Scripts:
- `scripts/g1m_regular_exceptions.py`
- `scripts/g1m_generating_pairs.py`
- `scripts/g1m_o4_orbit_reduction.py`
- `scripts/g1m_monomial_reduction.py`

Outputs:
- `output/g1m_regular_exceptions.json`
- `output/g1m_generating_pairs.json`
- `output/g1m_o4_projection.json`
- `output/g1m_monomial_reduction.json`

---

## 1. Exceptional regular D_m split supports — **COMPUTATIONAL / GOAL**

Setting: regular action of `D_m` on `A=D_m`, R self-sections on T,
S root-only. Let `t0,t1` intersect the two left r-orbits R and sR;
`g=gcd(m,t0,t1)`, `d=m/g`, `O=g d^2`. The Phi_2 order is
`d^2/gcd(d^2,a+b)` where `t_i=g a_i`, `gcd(d,a0,a1)=1`. Exceptions
(order <9) require `d<18`; complete list from
`output/g1m_regular_exceptions.json`:

| d | exception (a,b) pairs (k=a+b, order) |
|---:|---|
| 1 | (0,1),(1,0),(1,1) order1 (proper cases R/sR handled G1l) |
| 2 | (0,1),(1,0),(1,1),(1,2),(2,1) orders 4,4,2,4,4 |
| 3 | (1,2),(2,1) order3 |
| 4 | (1,1),(1,3),(3,1),(3,3) orders 8,4,4,8 |
| 5 | (1,4),(2,3),(3,2),(4,1) order5 |
| 6 | (1,5),(4,5),(5,1),(5,4) orders 6,4,6,4 |
| 7 | (1,6),...,(6,1) order7 |
| 8 | (1,7),(3,5),(5,3),(7,1) order8 |
| 12 | (7,11),(11,7) order8 |

No exceptions for `d>=18`.

### 1.1 Small-modulus quotient certificates — **COMPUTATIONAL**

Because `M | O` gives a quotient map
`G_3 -> (Z/M)^A semidirect P`, distinct quotient conjugacy classes
lift to distinct full classes. For representative initial-segment
supports the small quotients are enumerable and give:

| family | modulus M | m values | quotient G order / B8 | quotient E_cl |
|---|---:|---|---|---|
| d=2 (a,b=1,1) | 4 | 4,6,8,10,12 | 8m / 8m | 4m+4 = 20,24,28,32,36 |
| d=3 (1,2) | 3 | 3,6,9,12 | 54,108,54,216 | 18,31,18,31 |
| d=5 (2,3) | 5 | 5,10,15 | 250,500,750 | 44,49,44 |
| d=4 (1,3) | 4 | 4,8,12 | 64,64,192 | 22,22,35 |
| d=7 (4,3) | 7 | 7 | 686 | 56 |
| d=8 (1,7) | 4 | 8 | 128 / 116 | 35 |
| d=12 (7,11) | 2 | 12 | 3072 / 478 | 36 |

All quotient certificate values are `>=18>=17` (minimum 18). Exact full
`E_cl` for representative exception cases are all `>=38`: m3 d3=59,
m4 d2=38, m5 d5=65, m6 d2=45, m6 d3=65, m7 d7=65, m8 d2=52,
m8 d4_1_3=65, m8 d4_1_1=77, m9 d3=65, m10 d2=58 (see output exact
rows).

**Limitation / audit.** Random support shapes in these families give
much larger mod-M quotient groups (`>4000` at m8/m10) and are not
enumerated; exact full `E_cl` samples for random shapes are 75-93, but
a uniform proof over all shapes and all m remains **GOAL**. One
conjectural pattern from initial supports is the d=2 mod-4 formula
`E_cl_quot=4m+4`, but arbitrary support shapes can enlarge the mod-4
kernel (e.g. m8 random d2 mod4 group >4000), so this formula is not a
uniform proof.

---

## 2. Arbitrary generating pairs — exhaustive D5 two-reflection

### 2.1 Exhaustive D5 natural two-reflection pair (`output/g1m_generating_pairs.json`)

Two reflections `s0(a)=-a`, `s1(a)=-a+1` generate `D5` in the natural
action on `A=Z/5`. Over all 30 nonempty proper supports T, exact
group/conjugacy computation gives:
- **24 window-passing supports** (`beta>0.6`, `ratio>1.5`): exact
  `E_cl in {23,31,35}`, all `>=17`, minimum **23**;
- **6 low cases** (`E_cl in {4,7}`): all have `B8 in {10,17}`,
  `beta<=0.354<0.6`, `ratio<=1.133<1.5`, outside the F8 window;
- no counterexample found.

Generating-pair classification for D5 natural:
- 30 unordered generating pairs total: 20 rotation+reflection,
  10 two-reflection, 0 two-rotation.
- All 10 two-reflection pairs are affinely conjugate on Z/5 to
  `(s0,s1)`, so the exhaustive table covers that whole pair class.
- For rotation+reflection pairs (any generator rotation root `r^k`,
  `gcd(k,m)=1`, plus reflection root), the lifted `Phi_2` proof of
  G1h-A/G1h-B still applies when R has standard self-sections on a
  proper support and S is root-only: sections lie in cyclic `<R_2>`,
  `R_2` root rotation has order m and one m-cycle per natural orbit,
  `Phi_2(R)=t` has order `d^2>=9`, and chi separates the S-coset.
  Thus these standard self-section rotation+reflection pairs are
  **PROVED** closed for all odd m>=5 and even m>=4 (same proof as
  natural template; no unit exponent assumption beyond generating).
- Remaining GOAL: two-reflection pairs for general m>5 with arbitrary
  sections, other generating pairs, and non-dihedral sparse P.

### 2.2 Other sparse P — **GOAL**

Affine `AGL(1,p)` standard roots, cyclic/abelian general, and monomial
standard d>=6 remain as in prior reports. Arbitrary generating sets /
root outputs for affine, monomial, and other nonabelian sparse groups
are not covered.

---

## 3. General O4 decorated columns — automatic orbit preservation

### Lemma G1m-A (automatic orbit preservation) — **PROVED**

Let an automaton have finite state set S whose state roots lie in a
permutation group `P` acting on alphabet A, and let `O subset A` be a
P-orbit. Then every state action at every level k preserves
`O^k subset A^k`.
Proof by induction on k: at level k, the root permutation of a state
lies in P and preserves O on the first coordinate; every section at a
letter a in O is a state action at level k-1, which by induction
preserves `O^{k-1}` on the remaining coordinates. QED.

**Consequences.**
1. In the self-similar Mealy automaton model, every depth-(m-1)
   decorated column is automatically orbit-preserving; the category
   "non-orbit-preserving decomposed columns" is empty.
2. For every P-orbit `O_j`, restriction to triples in `O_j^3` gives a
   surjective homomorphism
   `pi_j:G_3(A)->G_3(O_j)` with `pi_j(B_8(A))=B_8(O_j)`, hence
   `E_cl^{G_3(A)}(B_8(A)) >= E_cl^{G_3(O_j)}(B_8(O_j))`.
   This holds for **arbitrary** state roots/sections in P, without the
   earlier self-section assumption.
3. Therefore general O4 reduces to transitive-orbit restrictions. For
   dihedral P (G1k-D) each transitive orbit is natural or regular of a
   dihedral quotient; standard self-section natural/regular Rsub cases
   are proved closed (G1h/G1i/G1k/G1l). The remaining general O4 case
   is a **single transitive orbit with arbitrary decorated sections
   and arbitrary generating roots** (no longer a non-orbit-mixing
   issue).

Computational verification: 10 random multi-orbit decorated tables
(m=4,5; arbitrary transitions into 3 states) all had every level-3
state permutation preserve each `(O_j)^3` block
(`output/g1m_o4_projection.json`).

---

## 4. Monomial d=4,5 dichotomy — **PROVED reduction + COMPUTATIONAL**

### Lemma G1m-B (root-ball ratio reduction) — **PROVED**

For the standard monomial template roots `r,f` at d=4,5, let
`pi_3:G_3->P` be the root map. If `pi_3` is injective on `B_8`
(equivalently there is no nonidentity root-kernel word of length
`<=16`, since any such word splits into two length<=8 words / the
difference of two B8 elements has length<=16), then `pi_3` is also
injective on `B_7` and
\[
 |B_8(G_3)|/|B_7(G_3)| = |B_8(P)|/|B_7(P)|.
\]
The root-ball values are:
- d=4: `B7(P)=62`, `B8(P)=64`, ratio `1.0323<1.5`;
- d=5: `B7(P)=123`, `B8(P)=146`, ratio `1.1870<1.5`.
Therefore **any monomial d=4,5 table satisfying the F8 last-ratio
condition `>1.5` must have `pi_3` noninjective on `B_8`, hence a
nonidentity root-kernel word of length `<=16`**. This is a genuine
structural reduction: the remaining branch is the delayed-kernel
(`length 9..16`)/(short-kernel) branch, connecting to G3e-O6 and the
G2 gates.

### Adversarial search — **COMPUTATIONAL**

`output/g1m_monomial_reduction.json`: 245 fresh tables per d (120
random arbitrary/bit/pair-constant mixtures + 125 mutations around
degenerate seeds):
- d=4: 232 reach pair-LB>=17 early; 13 low all `ratio=1.032<1.5`
  (max beta 0.607 but ratio fails);
- d=5: 239 reach17; 6 low all `ratio=1.187<1.5`;
- no table with pair-LB<17 and `beta>0.6, ratio>1.5`.

Combined with G1h/G1j/G1k/G1l screens, the dichotomy holds in all
screened cases. Uniform proof remains **GOAL**, now reduced to the
kernel length<=16 branch by Lemma G1m-B.

---

## 5. Audit

- **Regular exceptions.** Arithmetic exception enumeration uses
  `ord=d^2/gcd(d^2,a+b)<9`; direct enumeration for d<=17 and `d>=18`
  bound `d^2/9<2d => d<18` are exact. Small-modulus quotient maps
  exist because M|O and reduction of section exponents mod M commutes
  with the twisted product; distinct quotient classes lift to distinct
  full classes. The table only certifies the stated initial-segment
  supports; random shapes are explicitly not certified (their quotient
  groups can exceed the enumeration cap). Exact full E_cl rows are
  independent computations; all >=38.
- **D5 two-reflection.** Exact full group conjugacy (state generators
  positive conjugation suffices to generate conjugacy orbits; inverse
  generators included in group closure) over all 30 supports; low E_cl
  values genuinely fail beta/ratio, no low window-passing case.
- **Orbit preservation.** Proof by induction uses only that all state
  roots lie in P (true by definition of root group G1=P); sections at
  a letter are states, whose roots are in P. Projection `pi_j` is
  surjective on generated groups and maps B8 onto B8(O_j); no reverse
  inequality claimed. Random checks confirm block preservation.
- **Monomial reduction.** The equivalence injective on B8 <=> no
  nonidentity kernel word length<=16 uses symmetric ball splitting;
  if such a kernel word gives two elements of B8 with same root, they
  may still be conjugate (delayed), so the reduction is to the
  kernel-branch, not a proof of E_cl>=17. Root-ball ratios computed
  directly in P. Search is finite sample only.
- **No overclaim.** All remaining items (general regular arbitrary T,
  exceptional regular all-shape proof, arbitrary generating pairs
  beyond D5/rotation-reflection, general transitive decorated O4,
  monomial kernel branch) are labeled **GOAL**.

---

## 6. Status summary

**PROVED**
- Lemma G1m-A: every self-similar state action preserves every
  `O^k`; projection `E_cl(A)>=E_cl(O_j)` reduces general O4 (including
  "non-orbit-preserving columns", which cannot occur) to transitive
  orbit restrictions.
- Lemma G1m-B: monomial d=4,5 with `pi_3` injective on B8 has
  `B8/B7` equal to root-ball ratio `<1.5`; any F8-window table must
  have a nonidentity kernel word of length<=16.
- Rotation+reflection generating pairs with standard self-sections
  closed by the lifted `Phi_2` argument (any generator rotation).

**COMPUTATIONAL**
- Regular exception list and mod-M quotient certificates (all
  initial-segment cases quotient E_cl>=18); exact full E_cl exception
  rows all>=38.
- D5 two-reflection exhaustive: 24 window-passing supports exact
  E_cl in {23,31,35}; 6 low cases fail beta/ratio.
- Random multi-orbit O4 block-preservation checks; monomial fresh
  adversarial search 490 tables with no numerical counterexample.

**GOAL / OPEN**
- Uniform all-shape/all-m proof for exceptional regular splits
  (d in {2,3,4,5,6,7,8,12}).
- Arbitrary generating pairs/root outputs for nonabelian sparse P
  beyond D5 two-reflection and standard rotation+reflection.
- General transitive-orbit decorated O4 with arbitrary sections.
- Monomial d=4,5 kernel length<=16 branch uniform dichotomy.
