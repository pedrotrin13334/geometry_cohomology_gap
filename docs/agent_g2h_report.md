# G2h fork report: q=11 2-kernel/structure, q=5 cyclic edge probes, q=9 discrete state names

Date: 2026-12-17. Follow-up to G2g. No shared docs were modified. Files added:
- `scripts/g2h_q11_structure.py`, `output/g2h_q11_structure.json`
- `scripts/g2h_q5_cyclic.py`, `output/g2h_q5_cyclic.json`
- `scripts/g2h_q9_discrete.py`, `output/g2h_q9_discrete.json`
- this report.

Labels: `PROVED`, `PROVED CONDITIONAL`, `PROVED BY EXHAUSTIVE FINITE
COMPUTATION`, `COMPUTATIONAL`, `GOAL`. CPU-light: q11 structure 3.4 s
(12 sampled roots), q5 cyclic 4.4 s (four small GAP calls), q9
discrete 0.3 s. All single-threaded.

## 0. Summary

1. **Gate (1) q=11 derived-invisible 2-kernel and multiple extra states.**
   - `COMPUTATIONAL` (12 sampled zero roots, two per rotation `d`):
     every sampled `kappa(H^11)=0` root projects isomorphically to the
     **same 21-dimensional** `(e_H,e_M)` subspace `B_HM` (rank_HM =
     dimE = 21, projection kernel 0), so `e_S` is uniquely determined as
     a linear function of `(e_H,e_M)`. This explains why the G2g
     two-extra-root probes all kept dimE=21.
   - `COMPUTATIONAL` fail-root sample: fail roots have dimE 24/25 and
     HM projection rank 23, so `e_S` adds 1-2 independent directions.
   - `PROVED CONDITIONAL` 2-kernel visibility reduction: if a nontrivial
     2-kernel element is `H^11` or `S^11` for a rotation-root state and
     is visible in an abelian quotient, then the state image has order
     22 (`>=17`) and the 17-power tariff clears `E_cl>=17`. Only
     **derived-invisible** 2-kernel elements remain; excluding them
     under tight `E_cl=16` is `GOAL`.
   - G2g five exact two-extra-root probes (4 zero-zero, 1 zero-fail)
     all had rank 67 / dimE 21 and every tested long relator vanishing
     identically on `E`; together with the shared `B_HM` observation
     this supports a multi-state reduction but is not a theorem for all
     `C(386,2)` pairs / arbitrary state sets (`GOAL`).
2. **Gate (2) q=5 cyclic unsaturated non-finite order-2/10 edge.**
   - G2g's acyclic finite-tower theorem (`PROVED`) shows non-finiteness
     requires a cycle in the state-transition graph.
   - `COMPUTATIONAL` four cyclic perturbations of the order-10 edge
     (H self-section at one letter with M elsewhere, with I elsewhere,
     H self everywhere, H/M alternating): none yields an order-2/10
     edge with `E_cl<=16`. They either have `cycle_type_LB>=17`
     (22, 18, 26) and/or `Ab=[25]` with H image 25 (17-power cleared),
     or `Ab=[5]` (not the order-2/10 edge).
   - General cyclic-state non-finite unsaturated order-2/10 with
     `E_cl<=16` remains `GOAL`.
3. **Gate (3) q=9 discrete state names / general extra states.**
   - `COMPUTATIONAL` (9 sample masks, full 117-relator V-system): in the
     three-state alphabet `{I,H,M}` with roots `{1,r,m}`, M root-only,
     and H sections arbitrary among `{I,H,M}`, rotation constraints force
     `e_M=0` and binary `e_H`. At `e_H=0` letters, choosing state I
     versus state M introduces one F2 variable `y_a` with V-vector
     `v_m` (flips pairs 0,3). The exact length-<=8 V-equation system on
     `y` has **rank 0** for every sampled mask, so all `I/M` choices
     satisfy the short V equations at the linearized P9 level.
   - Full level-2 permutation sanity check (g2c mask with M section at
     letter 3): `M^2=1`, `[M,M^{H}]=1`, `B_8=494`, root classes 13,
     `cycle_type_LB=28>=17` (still cleared by cycle LB). The discrete
     state-name condition does not kill this sector; general extra
     states remain open (`GOAL`).
4. **Gate (4) q=11 exact class implications.**
   - `PROVED CONDITIONAL` on tight `E_cl^{G_2}(B_8)=16`: Lemma 27 fiber
     conjugacy forces all `B_8` elements with `P_11`-conjugate roots to
     be `G_2`-conjugate (same order and level-2 cycle type). Every
     effective extra state `S` is conjugate to a standard word lift `w`
     of its root in `B_8`; `minlen(p)<=7` forces `S=w` exactly,
     `minlen(p)>=8` forces only conjugacy. Remaining 386 roots have
     minlen distribution `8:94, 9:96, 10:88, 11:56, 12:36, 13:14, 14:2`.
   - The `H^11 = H^6 H^{-5}` split satisfies the Corollary 27.1
     cycle-type condition automatically in the pure-rotation section
     model (`6 E_b = -5 E_b mod 11`); V-components could distinguish and
     are not controlled.
   - Exact conjugacy-class enumeration for the `~10^{15}`-order q11
     level-2 groups remains infeasible; the fiber-conjugacy and
     root-injection statements above are the available exact
     consequences.

## 1. Gate (1): q=11 2-kernel and multi-state structure

File: `scripts/g2h_q11_structure.py`,
`output/g2h_q11_structure.json`.

### 1.1 Shared HM solution space on sampled zero roots — COMPUTATIONAL

For 12 of the 72 `kappa(H^11)=0` roots (two roots for each rotation
value `d`), the script computes the exact short constraint space `E` on
the triple `{H,M,S}` (all reduced words length <=4; root relators
length <=8) and projects `E` to the 44-dim `(e_H,e_M)` variables.

All 12 roots:
- have `dim E = 21`;
- have HM projection dimension 21 (equal to `dim E`);
- have zero projection kernel (no nonzero element with `e_H=e_M=0`),
  so `e_S` is a unique linear function of `(e_H,e_M)`;
- project to the **same** 21-dimensional subspace `B_HM` of
  `F_11^{44}` (verified by exact rowspace equality).

This is consistent with the G2g two-extra-root probes: adding a second
zero root `T` introduced 22 new variables and 22 new constraints,
keeping dimE=21. In four fail-root samples, `dim E` is 24/25, HM
projection rank 23, and `e_S` contributes 1-2 independent directions.

**Audit.** Only 12 of 72 roots are checked, and the equality is at the
linear rotation level; a symbolic proof that all 72 share `B_HM` and
that pairwise/full multi-state short constraints remain compatible is
`GOAL`. The five two-extra-root probes in G2g are also only samples.

### 1.2 Two-kernel visibility and exact-class reductions

- `PROVED CONDITIONAL`: For `H^11` or `S^11` (rotation-root state)
  nontrivial in `ker(kappa)` and visible under an abelian quotient
  `chi`, `chi(H)^11` (or `chi(S)^11`) has order 2 while the root maps
  onto `P_11^ab ~= C_11`; hence the state image order is 22, and the 17
  powers clear `E_cl>=17` by G2b-2. This leaves derived-invisible
  2-kernel elements.
- Under tight `E_cl=16`, `ker(kappa) <= V_11^A` is an elementary
  abelian 2-group; a nontrivial element lies outside `B_8` (length>=9).
  No class tariff for such delayed involutions is proved.
- Exact class consequences: Lemma 27 fiber conjugacy and root-state
  injection (as listed in §0 item 4). The 386 remaining roots'
  minlen distribution is recorded; roots with minlen<=7 (229) are
  word-redundant, minlen>=8 (386) are only forced conjugate to standard
  words.

## 2. Gate (2): q=5 cyclic order-2/10 edge probes

File: `scripts/g2h_q5_cyclic.py`, `output/g2h_q5_cyclic.json`.

G2g proved the acyclic family `H->{M,I}`, `M->I` has levels bounded
by a fixed finite group of order <=81,920, hence is never non-finite.
Non-finite q=5 examples must have a state-transition cycle. The four
small cyclic perturbations tested here (all states `I,H,M`, M
root-only, H root `r`, H self-section present) give:

| pattern | `|G_2|` | `B_7` | `B_8` | `LB` | `Ab` | `ord chi(H)` | edge? |
|---|---:|---:|---:|---:|---|---:|---|
| H self at 0, M elsewhere | 1.37e18 | 367 | 710 | 22 | `[25]` | 25 | no (25 cleared) |
| H self at 0, I elsewhere | 1250000 | 367 | 710 | 18 | `[25]` | 25 | no (cleared) |
| H self everywhere | 80 | 80 | 80 | 8 | `[5]` | 5 | no (`H_ab` order5) |
| H even, M odd | 2.75e17 | 351 | 666 | 26 | `[5]` | 5 | no |

No tested cyclic perturbation yields an order-2/10 edge with
`E_cl<=16`; the first three have `LB>=17` or image order 25, and the
fourth has `Ab=[5]` with H image order 5. These are computational
samples; the general cyclic unsaturated non-finite order-2/10
question remains `GOAL`.

## 3. Gate (3): q=9 discrete state names and general extra states

File: `scripts/g2h_q9_discrete.py`, `output/g2h_q9_discrete.json`.

### 3.1 Discrete `{I,H,M}` section V-system — COMPUTATIONAL

With roots `1,r,m` and M root-only, the full length-<=8 rotation
constraints force `e_M=0` and `e_H(a) in {0,1}`. At `e_H(a)=1` the
H-section must be state H (rotation 1, V=0); at `e_H(a)=0` it can be I
(V=0) or M (rotation 0, V vector `v_m` flipping pairs 0 and 3).
Each zero-rotation slot gives one binary variable `y_a`. Building the
exact F2 V-part equations for all 117 root relators (2106 section
equations) on 9 sample masks gives:

- `V_equation_rank_F2 = 0` on every mask (g2c, near-tight, sizes 1, 2,
  6, and four random size-9 masks); kernel dimension equals the number
  of zero-rotation letters.
- Hence arbitrary I/M choices at zero-rotation letters satisfy every
  length-<=8 root relator at the linearized P9 V-level.

Full level-2 permutation check for the g2c mask with an M section at
letter 3:
- `M^2=1` and `[M,M^H]=1` hold exactly at level 2;
- `B_8=494`, root classes 13, distinct cycle types 11,
  `cycle_type_LB=28>=17` (vs binary mask LB=28, distinct cycle types
  10); still cleared by cycle-type lower bound.

**Audit.** Only 9 masks are tested; rank 0 is observed on all of them
and may reflect an algebraic cancellation in the short relator set for
this discrete subspace, not yet proved for all masks. Full level-2
permutation check is done only for one M-section mask. The pure P9
relaxation from G2f (e_H free, e_M rank-2 kernel, V rank 36 sampled)
already showed the section equations are weak; adding discrete
`{I,H,M}` names does not remove the sector. General extra-state
alphabets (additional roots from the root-class tariff) are even less
constrained; their exclusion remains `GOAL`.

## 4. Gate (4): q=11 exact class implications

File: `output/g2h_q11_structure.json` (section
`two_kernel_and_exact_class_status`).

Under tight `E_cl^{G_2}(B_8)=16` (forced by G2d-2 for q=11):
1. All root relators of length <=8 trivialize in `G_2`; root map is
   injective on `B_4` and `ker(rho) cap B_8={1}`.
2. Lemma 27 fiber conjugacy: any two elements of `B_8` with
   `P_11`-conjugate roots are `G_2`-conjugate; in particular all
   elements in a root-ball fiber share order and level-2 cycle type.
3. Each effective extra state `S` (word length 1) is conjugate in `G_2`
   to any standard word lift `w` of its root `p` of length <=8; for
   `minlen(p)<=7`, `S w^{-1}` has length <=8 so `S=w` exactly; for
   `minlen(p)>=8` only conjugacy/same order/cycle type follows.
4. For the split `H^{11}=H^6 H^{-5}`, Corollary 27.1 requires equality
   of cycle type of `H^6` and `H^{-5}`; in the pure-rotation section
   model rotation cycle sums are `6 E_b` and `-5 E_b = 6 E_b mod11`,
   so this necessary condition is automatically satisfied; V components
   are not restricted by this computation.
5. Exact conjugacy-class enumeration for q11 groups of order `~10^{15}`
   remains infeasible. No further exact-class obstruction beyond the
   above is obtained.

## 5. Adversarial audit and open goals

- **Gate 1.** Shared 21-dim `B_HM` is verified on 12 of 72 roots; the
  full 72-root symbolic/structural statement and all multi-extra-state
  pairs/more than 2 states are not proved. Derived-invisible 2-kernel
  elements remain unexcluded under tight `E_cl=16`. The visibility
  reduction covers only powers `H^11`/`S^11` of rotation-root states,
  not general products.
- **Gate 2.** Only four cyclic perturbations tested; a general
  non-finite cyclic order-2/10 realization with `E_cl<=16` may still
  exist. The GAP orders in the table are exact level-2 values but do
  not establish non-finiteness; the finite-tower theorem only covers
  the acyclic family.
- **Gate 3.** The rank-0 discrete V system is sampled (9 masks) and
  linearized; V-components of section products were checked at the
  P9 linear level and full permutation only for one mask. General
  extra-state alphabets with roots outside `{1,r,m}` are not classified.
- **Gate 4.** All exact-class statements are conditional on tightness
  or restricted to the linear/pure-rotation model; no new exact class
  count for q11 large groups was computed.
- No computational sample is promoted to a universal theorem; the
  only universal statements cited (acyclic q5 finite tower, q9 binary
  G2g theorem) retain their original proof/certificate scopes.

## 6. Reproducibility

```
python3 scripts/g2h_q11_structure.py    # ~3.4 s
python3 scripts/g2h_q5_cyclic.py        # ~4.4 s, four small GAP calls
python3 scripts/g2h_q9_discrete.py      # ~0.3 s
```
All deterministic, single-threaded. Shared docs untouched by this fork.
