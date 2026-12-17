# Agent G1n report: monomial kernel-branch reduction, random-shape regular quotient certificates, decorated D5 candidate and level-truncation lifting

Date: 2026-12-17. Scope: continue G1m on: (1) monomial d=4,5
root-kernel length<=16 branch; (2) exceptional regular split all-shape
uniform proof; (3) general transitive-orbit decorated O4 with arbitrary
sections/generating pairs. No shared docs edited. Labels: **PROVED**,
**CONDITIONAL**, **COMPUTATIONAL**, **GOAL**. Audit in Section 5.

## Files added

Scripts:
- `scripts/g1n_monomial_kernel.py`
- `scripts/g1n_regular_linear.py`
- `scripts/g1n_decorated_d5.py`

Outputs:
- `output/g1n_monomial_kernel.json`
- `output/g1n_regular_linear.json`
- `output/g1n_decorated_d5.json`

---

## 1. Monomial d=4,5 root-kernel length<=16 branch

### Lemma G1n-A (B8 inflation equivalence and reduction) — **PROVED**

For the standard monomial root pair `(r,f)` at d=4,5, let
`pi_3:G_3->P` be the root map. Since `pi_3(B_8(G_3))=B_8(P)` as sets
(root images depend only on word roots), the following are equivalent:
1. `pi_3` is injective on `B_8(G_3)`;
2. `|B_8(G_3)| = |B_8(P)|` (`64` for d=4, `146` for d=5);
3. there is no nonidentity root-kernel word of length `<=16`
   (splitting a kernel word into two length<=8 words gives a same-root
   pair in B8; conversely a same-root pair `x,y in B8` gives
   `x y^{-1}` of length<=16).

If (1) holds, `pi_3` is also injective on `B_7`, so
`|B_8(G_3)|/|B_7(G_3)| = |B_8(P)|/|B_7(P)|`, namely:
- d=4: `64/62 = 1.0323 < 1.5`;
- d=5: `146/123 = 1.1870 < 1.5`.
Therefore **any F8-window monomial d=4,5 table (`ratio>1.5`) must have
`|B_8(G_3)|>|B_8(P)|` and a root-kernel word of length `<=16`.** This
is the exact reduced kernel branch.

### G3f/G3g structural constraints and evidence

- Under the tight zero-excess budget (G3f-1), a kernel word length
  `9..16` is equivalent to `pi` noninjective on B8 / strict ball
  inflation; G3g-1 gives Mealy section descent and girth monotonicity;
  G3g-2 bounds the depth of a new short kernel inside a tight level by
  `|B_4(P)|^2-|B_8(P)|`. In the non-tight/general F8 window these
  bounds do not by themselves force `E_cl>=17` (the q11 pure-V example
  satisfies all numerical/spectral conditions with `E_cl=16` but is
  finite-stabilizing).
- **Stored/screened kernel-branch tables
  (`output/g1n_monomial_kernel.json`)**: all stored low pair-LB tables
  with `|B8|>|B8(P)|` are d=4 with `B8=128`, `G3` order 128, exact
  `E_cl=26>=17`; the level-2 quotient `pi_2:G_3->G_2` already has 26
  conjugacy classes of B8 images. GAP/Python check gives `|G_4|=128=G_3`
  (finite stabilization). No stored d=5 low table has `B8>146`.
  Tables with `B8=|B8(P)|` are in the root-ball branch and have
  `ratio <=1.187<1.5`.
- Fresh searches and prior G1h/G1j/G1k/G1l/G1m screens found no
  kernel-branch table with pair-LB<17 and `beta>0.6, ratio>1.5`
  except d=4 `H0_THfull`-type tables, all of which have exact
  `E_cl=26`.
- **GOAL:** prove over all `3^{16}`/`3^{20}` tables that every
  `|B8|>|B8(P)|` table either has `E_cl>=17` (observed: kernel-branch
  low tables have 26; level-2 quotient often already >=17) or is
  finite-stabilizing/fails another stage condition. The exact
  reduction isolates this kernel branch; no counterexample was found.

---

## 2. Exceptional regular split supports: random-shape quotient certificates

`output/g1n_regular_linear.json` implements the linear-algebra
conjugacy counter in the mod-M quotient
`G_M <= (Z/M)^A semidirect D_m` for `M | O` (no enumeration of the
possibly huge quotient group): canonicalize roots to P-class reps,
quotient base vectors by `(sigma0-1)K_M` via SNF keys, count
centralizer orbits.

For random support shapes (uniformly sampled counts on the two
left r-orbits) across every exception family, all quotient class
counts are `>=17`:

| family | m, M | B8 mod M | K_M cols | E_cl mod M |
|---|---|---:|---:|---:|
| d=2 (1,1) | 8, 4 | 64 | 2 | 28 |
| d=2 | 10, 4 | 729 | 11 | 67 |
| d=4 (1,3) | 8, 4 | 728 | 9 | 62 |
| d=4 (1,1) | 8, 4 | 726 | 9 | 66 |
| d=3 | 6, 3 | 664 | 8 | 43 |
| d=3 | 9, 3 | 635 | 10 | 51 |
| d=5 | 10, 5 | 731 | 12 | 85 |
| d=7 | 7, 7 | 723 | 9 | 61 |
| d=8 | 8, 4 | 729 | 10 | 66 |
| d=12 | 12, 2 | 490 | 13 | 36 |

Minimum tested quotient class count = 28. Since distinct quotient
classes lift, these certify `E_cl^{G_3}(B_8)>=17` for all tested
random shapes (and earlier initial-segment shapes). Together with G1m
exact rows (all >=38), there is strong arbitrary-shape computational
support. A uniform all-shape (T arbitrary placement) and all-m proof
remains **GOAL**; the linear quotient calculation itself is exact for
each input.

---

## 3. General decorated O4: D5 candidate and level-truncation lifting

### Lemma G1n-B (level-truncation class lifting) — **PROVED**

For any level homomorphism `pi_{m,k}:G_m->G_k` (`k<=m`, restriction of
actions to depth k), conjugation descends: if `x,y in B_8(G_m)` are
conjugate in `G_m`, then `pi(x),pi(y)` are conjugate in `G_k`. Hence
distinct `G_k`-conjugacy classes of `pi_{m,k}(B_8)` lift to distinct
`G_m`-classes, and
\[
 E_{\mathrm{cl}}^{G_m}(B_8)\ge
 E_{\mathrm{cl}}^{G_k}(\pi_{m,k}(B_8)).
\]
This applies to arbitrary state roots/sections and arbitrary generating
pairs (no orbit-preservation or tightness hypothesis). QED.

### Candidate table on natural D5 — **COMPUTATIONAL**

General decorated sections on natural D5 (`A=Z/5`, roots
`R:a->a+1`, `S:a->-a`; targets 0=I,1=R,2=S):
\[
 \mathrm{SH}=[2,1,2,1,1],\qquad \mathrm{ST}=[2,1,1,1,1].
\]
Exact computations (`output/g1n_decorated_d5.json`):
- `|B_8|=3361`, `|B_7|=1391`, ratio `2.416>1.5`, `beta=1.015>0.6`;
- `pair-LB = 16 < 17` (root P-class + depth-3 cycle type);
- `|G_3| = 2*5^18 = 7.629e12`, saturation `~4e-10 < 1/2`;
- `G_3^ab = [2,5]` (only 10 abelian classes; `imR=5`, `imS=10`);
- `|G_4| >> |G_3|` (non-finite tower);
- **level-2 quotient**: `|G_2|=6250`, B8 image size 1848, and the
  images fall into **61 `G_2`-conjugacy classes** (112 total classes
  in `G_2`).
By Lemma G1n-B, `E_cl^{G_3}(B_8) >= 61 >= 17`. This table is **not**
a counterexample despite defeating pair-LB and abelianization and
passing beta/ratio/saturation/growth. It shows general O4 decorated
tables require nonabelian level-truncation quotient bounds.

An exploratory random scan of 800 arbitrary decorated tables on
natural D5 found 6 pair-LB<17 cases: five had ratio <=1.187 (staged
failing) and the candidate above; the candidate is closed by the
level-2 quotient. No O4/F8 counterexample was found.

**GOAL:** general transitive-orbit decorated O4 with arbitrary
sections and arbitrary generating pairs beyond D5/D5 natural; uniform
proof that some level-truncation quotient or other invariant yields
`E_cl>=17` or stage failure.

---

## 4. Audit

- **G1n-A equivalence.** `pi_3(B8)=B8(P)` because root images of words
  are independent of sections and every root word of length<=8 is
  realized. Kernel word length<=16 ⇔ same-root pair in B8 via
  splitting and difference; matches G3f-1 in the tight subcase without
  assuming tightness. Root-ball sizes computed directly in P.
- **G3g constraints.** G3g-1/2 bound *new* short kernels in tight
  levels; the kernel branch for monomial is not automatically tight,
  so no false exclusion is claimed. Stored kernel-branch tables are
  finite-stabilizing (`G4=G3=128`) and exact `E_cl=26`; level-2
  quotient class count independently gives 26.
- **Linear mod-M quotient counter.** Uses the semidirect quotient by
  M|O; exact conjugacy key derivation validated in G1j against brute
  groups. Quotient classes lift; values >=28 in random-shape tests.
  Only finitely many shapes were tested; uniform proof remains GOAL.
- **Level-truncation lifting.** Homomorphism property follows directly
  from level restriction; conjugation descends because pi is a
  homomorphism. The D5 candidate has verified `G2` order/B8 image and
  class count by direct enumeration; GAP sizes/abelianization recorded.
  G4 growth confirms non-finite tower (though a single level already
  suffices for class lower bound).
- **No overclaims.** Monomial kernel branch, exceptional regular
  all-shape/all-m, and general decorated O4 are explicitly **GOAL**.

---

## 5. Status summary

**PROVED**
- Lemma G1n-A: monomial d=4,5 root-kernel length<=16 branch equivalent
  to `B8>B8(P)`; if not in that branch, `B8/B7` equals root-ball ratio
  `<1.5`, so F8 window forces the kernel branch. Any B8 same-root pair
  gives a kernel word length<=16.
- Lemma G1n-B: level-truncation class lifting
  `E_cl^{G_m}(B8) >= E_cl^{G_k}(pi_{m,k}(B8))` for arbitrary templates.

**COMPUTATIONAL**
- Stored low kernel-branch tables: d4 B8=128, G3=128, G4=128, exact
  E_cl=26, level-2 quotient classes=26; no d5 low B8>146.
- Random-shape mod-M linear quotient certificates across all exception
  families d=2,3,4,5,7,8,12: all >=28 classes.
- D5 decorated candidate: B8=3361, ratio2.416, beta1.015, pairLB16,
  abelian [2,5], G3=2*5^18, non-finite G4; level-2 quotient has 61
  classes, closing it. Exploratory 800-table random scan no
  counterexample.

**GOAL**
- Uniform all-table proof for monomial d=4,5 kernel branch.
- All-shape/all-m proof for exceptional regular splits.
- General decorated transitive O4 with arbitrary sections/generating
  pairs (and monomial/affine/other sparse P).
