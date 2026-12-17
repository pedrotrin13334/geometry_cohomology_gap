# G2g fork report: universal q=9 binary bound, q=11 2-kernel/multi-state, q=5 edge finiteness

Date: 2026-12-17. Follow-up to G2f. No shared docs were modified. Files added:
- `scripts/g2g_q9_binary_universal.py`, `output/g2g_q9_binary_universal.json`
- `scripts/g2g_q11_twokernel_extras.py`, `output/g2g_q11_twokernel_extras.json`
- `scripts/g2g_q5_edge_finiteness.py`, `output/g2g_q5_edge_finiteness.json`
- this report.

Labels: `PROVED`, `PROVED CONDITIONAL` (under an explicitly stated
hypothesis), `PROVED BY EXHAUSTIVE FINITE COMPUTATION`, `COMPUTATIONAL`,
`GOAL`. CPU-light: all runs single-threaded; q9 0.7 s, q5 0.0 s, q11
9.5 s (five small two-extra-root exact linear systems).

## 0. Summary

1. **Gate (1) q=9 binary H-section family — UNIVERSAL PROOF.**
   - **Theorem G2g-1 (`PROVED`)**: every relator vector in `J_2` has
     constant pair-sums `v(2i)+v(2i+1)` independent of pair `i`
     (verified symbolically for all 12 base relator matrices; `P_9`
     action preserves the property). The functional
     `ell_0(v)=v(0)+v(1)` annihilates `(1-r^d)J_2` for every unit `d`,
     while `ell_0(c)=|S| mod 9` for `c=kappa(H^9)`. Thus if `|S|` is
     not divisible by 9 and `H^9!=1`, then `k=6` in Lemma G2f-1 and
     `E_cl^{G_2}(B_8)>=13+6=19`. This covers all 213,522 masks with
     `|S|` not divisible by 9.
   - **Size-9 exhaustive certificate (`PROVED BY EXHAUSTIVE FINITE
     COMPUTATION`)**: scanning all `C(18,9)=48,620` size-9 masks with a
     fixed 21-word subset of `B_8`, the 48,618 masks with `H^9!=1`
     split into 47,818 with subset root-class x cycle-type LB `>=17`
     and exactly 800 with subset LB `=16`. The 800 are exactly the two
     parity families `(6,3): E contains {0,1,2}, O subset of {3..8}`
     and its parity swap (20*20=400 each).
   - **800-mask pair certificate (`PROVED BY EXHAUSTIVE FINITE
     COMPUTATION`)**: for all 800, `J_2=(Z/3)^9` is constant within each
     parity type; the two `B_8` elements `HH` and `MHH` have the same
     `P_9` root class `('d',2)` and the same cycle type on all 800
     masks, but are non-`G_2`-conjugate for all 9 candidate conjugator
     roots in `P_9` (exact fixed-module F3 membership test). Hence
     `E_cl(B_8)>=16+1=17` for all 800.
   - **Conclusion**: `E_cl^{G_2}(B_8)>=17` for **all 262,140 binary
     H-section masks with `H^9!=1`** (analytic for 213,522; exhaustive
     finite computation for 48,618). The four `H^9=1` masks are
     empty/full (finite `G_2=P_9`, `E_cl=13`, excluded by the F8
     non-finite window) and all-even/all-odd (`LB=26` from G2e-5).
2. **Gate (2) q=11 delayed 2-kernel, multiple extra states, exact-class
   implications.**
   - The G2f reduction (`PROVED BY EXHAUSTIVE FINITE COMPUTATION` for
     the 72 roots): in a single-extra-state triple `{H,M,S}`, all tested
     long relators have `kappa=0` on the short solution space `E`, so
     `J_2 <= ker(kappa)` is an elementary abelian 2-group.
   - **2-kernel visibility reduction (`PROVED CONDITIONAL`)**: if a
     nontrivial 2-kernel element is visible as `H^11` or `S^11` for a
     rotation-root state and is detected in an abelian quotient `chi`,
     then `ord(chi(H))` (or `ord(chi(S))`) is 22 (`>=17`) and the
     17-power tariff (G2b-2) clears `E_cl>=17`. Only derived-invisible
     2-kernel elements remain in the tight window (`GOAL`).
   - **Multiple extra states (`COMPUTATIONAL`, 5 exact probes)**:
     four two-extra-root pairs among the 72 vanishing roots and one
     zero+failure mixed pair were solved exactly for all reduced words
     of length `<=4` on 4 states (88 rotation variables). Every probe
     has rank 67 / solution dimension 21, and every tested relator
     (`H^11`, `comm1..comm10`, `modprod`, `S-rel`, `T-rel`) vanishes
     identically on `E`. This extends the 2-kernel reduction to the
     sampled two-extra-state cases; all pairs/multi-state remainder is
     `GOAL`.
   - **Exact-class implications (`PROVED CONDITIONAL` on tight
     `E_cl(B_8)=16`)**: Lemma 27 tight fiber conjugacy forces any two
     `B_8` elements with `P_11`-conjugate roots to be `G_2`-conjugate.
     Hence each effective extra state `S` is conjugate to a standard
     word lift `w` of its root `p` in `B_8` (same order and level-2
     cycle type); `minlen(p)<=7` forces equality `S=w` (word-redundant),
     while `minlen(p)>=8` (94/96/88/56/36/14/2 roots in lengths
     8/9/10/11/12/13/14) allows only conjugacy. Exact q11 class
     enumeration of order `~10^15` groups remains infeasible.
3. **Gate (3) q=5 order-2/10 edge.**
   - **Finite-tower theorem (`PROVED`)**: the acyclic three-state family
     `I,H,M` with `H` root `r`, `H`-sections in `{M,I}`, `M` root `m`
     root-only has all first-level sections of every word in `{I,M}`;
     with `M^2=1`, `G_n` embeds in the fixed finite group of order at
     most `|P_5|*2^10=81,920` for all `n>=2`, so levels stabilize and
     such realizations are never non-finite. This includes the known
     order-10 edge examples (all-M and even-letter variants) and the
     eight-mask G2f batch.
   - Known order-10 edge (`|G_2|=160, E_cl=16`) is excluded by the F8
     window on three independent counts: saturation `1>=1/2`,
     `B_8/B_7=1.0127<1.5`, and finiteness (`G_3=G_2`). The even variant
     passes ratio/saturation but has `LB=17` and `E_cl=18>16`. No
     unsaturated non-finite order-2/10 example with `E_cl<=16` was
     constructed; any such non-finite candidate must have a cycle in
     its state-transition graph (`GOAL`).

## 1. Gate (1): universal q=9 binary H-section theorem

File: `scripts/g2g_q9_binary_universal.py`,
`output/g2g_q9_binary_universal.json`.

### 1.1 Theorem G2g-1 (pair-sum obstruction) — PROVED

Let `chi=1_S`, `H=(r,chi)`, `M=(m,0)` in the affine model
`G_2 <= C_9^A semidirect P_9`, `J=J_2`. For each of the 12 base
relator matrices (`H^9`, `[M,M^{H^k}]` for `k=1..8`, and the three
`modprod_r` module products), the script checks symbolically that
`v(2i)+v(2i+1)` is independent of `i in Z/9` for all mask choices.
The `P_9` coordinate action preserves this property:
- `r` shifts pair indices, permuting the pair-sums;
- `V_9` flips bits at selected pairs, leaving each pair-sum unchanged.
Therefore every `j in J` has all pair-sums equal to a common value.
For any unit `d`, `(1-r^d)j` has pair-sum at pair `i` equal to
`sum(j on pair i+d) - sum(j on pair i) = 0`. Hence
`ell_0(v)=v(0)+v(1)` annihilates `(1-r^d)J` for all six units
`d in {1,2,4,5,7,8}`. But `c=kappa(H^9)` is constant on parity
classes with values `|S cap even|, |S cap odd|`, so
`ell_0(c)=|S| mod 9`. If `|S| not≡0 mod9`, then `c notin (1-r^d)J`
for all six units; Lemma G2f-1 gives `k=6` and
`E_cl(B_8) >= 13+6 = 19` (and in particular `>=17`).

This covers 213,522 masks (`|S| in 1..17`, `|S|!=9`). The remaining
`|S|=9` masks are handled by exact finite computation below. Note the
16 H^9=1 cases are exactly `|S| in {0,9,18}` with both parity counts
in `{0,9}`: empty/full (size 0/18) and all-even/all-odd (size 9).

### 1.2 Size-9 exhaustive scan — PROVED BY EXHAUSTIVE FINITE COMPUTATION

Using the corrected symbolic affine model (494 distinct symbolic
elements from reduced words of length <=8), the fixed 21-word subset
`['',H,h,M,HH,hh,HHH,hhh,HHHH,HMhM,hhhh,HHHMHM,HHMhhM,hhhMhM,
HHMhMhM,HHHMhhhM,HM,HHM,hhM,HHHHHM,HHHHM]` was evaluated on all
48,620 size-9 masks. For each word, the root `P_9` class is mask-
independent and the cycle type is computed from the linear cycle-sum
function of the mask; each key is a distinct (root class, cycle type)
pair among elements of `B_8` (all words have length <=6), so the key
count is a valid lower bound on `cycle_type_LB` and hence on
`E_cl(B_8)`.

Exact results:
- `H^9=1`: 2 masks (all-even and all-odd; `LB=26` from G2e-5).
- `H^9!=1`: 48,618 masks.
  - **47,818** have subset LB >=17 (distribution: 17:35,686; 18:2,142;
    21:9,990; true LB can be larger).
  - **800** have subset LB =16.

The 800 masks are verified to be exactly:
```
(6,3): |E|=6, |O|=3, E contains {0,1,2}, O subset of {3,...,8},
(3,6): parity swap.
```
With `E/O` denoting pair-index sets (`letter = 2i+b`), there are
`20*20=400` masks of each type. No other size-9 mask has subset
LB<17.

### 1.3 800-mask pair certificate — PROVED BY EXHAUSTIVE FINITE COMPUTATION

For all 800 masks:
- The relator vectors (`H^9`, `comm3`, `modprod0..2`) are constant
  within each parity type; `J_2` has Smith factors `3^9` and `9^9`,
  so `J_2 ~= (Z/3)^9` and is generated by vectors with entries
  multiples of 3. The image `(1-r^2)J_2` has F3-dimension 8 in the
  fixed F3 module (`dim J_F3=9`).
- `HH=(r^2,f_2)` and `MHH=(m r^2,f_2)` both lie in `B_8`, have the
  same `P_9` root class `('d',2)` and the same cycle-type signature on
  all 800 masks.
- Conjugacy of `HH` and `MHH` requires a root `q in P_9` mapping `r^2`
  to `m r^2`; there are exactly 9 such roots. For each root, the
  affine conjugacy equation reduces to `rhs_q in (1-r^2)J_2` with
  `rhs_q` a fixed linear function of the mask; the script checks for
  all 800 masks and all 9 roots that the mod-3 divisibility and the
  fixed F3 image-subspace membership fail. Thus **0 of 800** have
  `HH` conjugate to `MHH`.
- Since `cycle_type_LB=16` (all 494 symbolic elements give exactly 16
  keys for these masks) and `HH`/`MHH` sit in the same (root class,
  cycle type) key but are distinct `G_2`-classes, we obtain
  `E_cl(B_8) >= 16+1 = 17`.

Combined with Theorem G2g-1, this proves the universal binary
H-section lower bound for all 262,140 `H^9!=1` masks.

**Audit.** (i) The 21-word scan uses words of length <=6, all in
`B_8`; its cycle-type formula for `(p,f)` (second coordinate rotated
by cycle sums `S` in `Z/9`, giving `gcd(9,S)` cycles of length
`l*9/gcd(9,S)`) matches the full affine BFS exactly on sample masks
(including the near mask: 16 keys). (ii) The fixed-module check uses
the exact `P_9` action and all 9 conjugator roots; canonical lifts
differ by `J_2`, which does not affect membership. (iii) `all-even`
and `all-odd` are already cleared by G2e-5 `LB=26`; empty/full have
`E_cl=13` but are finite `P_9`, so they do not enter the F8
non-finite window. (iv) The pair-sum theorem uses only the standard
`P_9` relator list; it is independent of the finite size-9 scan.

## 2. Gate (2): q=11 delayed 2-kernel and multiple extra states

File: `scripts/g2g_q11_twokernel_extras.py`,
`output/g2g_q11_twokernel_extras.json`.

### 2.1 Two-kernel reduction and visibility — PROVED / CONDITIONAL
- For the 72 `kappa(H^11)=0` roots, G2f showed all tested long
  relators (`H11, comm1..comm10, modprod, S11, offset_sq,
  min_word_rel`) restrict identically to zero on `E`. For a single
  extra-state triple `{H,M,S}`, the standard `P_11` presentation is
  generated by these relators, so any realization with rotation
  sections in `E` has `kappa(J_2)=0`; by G2b-3(c),
  `J_2 <= ker(kappa)` is an elementary abelian 2-group.
- **Visibility lemma (PROVED CONDITIONAL on the 2-kernel element
  being `H^11` or `S^11` for a rotation-root state)**: suppose a
  nontrivial 2-kernel element `H^11 !=1` is detected in an abelian
  quotient `chi`. Since `H` maps onto `P_11^ab ~= C_11`, `chi(H)` has
  order divisible by 11, while `chi(H)^11=chi(H^11)` has order 2;
  hence `ord(chi(H))=22 >= 17`, and the 17 powers `H^e`
  (`-8<=e<=8`) clear `E_cl(B_8)>=17` by G2b-2. The same argument
  applies to `S^11` for any extra state with rotation root of order
  11. Only **derived-invisible** 2-kernel elements remain. Excluding
  those under the class budget is `GOAL`.
- A 2-kernel element has sections in `V_11^A` and is an involution;
  under tightness it must lie outside `B_8` (length >=9). No class
  tariff for such delayed involutions is proved here.

### 2.2 Multiple extra states — COMPUTATIONAL (5 exact probes)

For four pairs among the 72 vanishing roots plus one mixed
zero-root/fail-root pair, the script solves the exact short-relator
linear system for all reduced words of length <=4 on 4 state roots
`{H,M,S,T}` (88 rotation variables; 3201 words). Results:

| probe | pair type | minlen1/2 | rank | dim E | all 15 relators zero on E |
|---|---|---:|---:|---:|---|
| 0 | zero-zero | 8/8 | 67 | 21 | yes |
| 1 | zero-zero | 8/8 | 67 | 21 | yes |
| 2 | zero-zero | 8/8 | 67 | 21 | yes |
| 3 | zero-zero | 9/9 | 67 | 21 | yes |
| 4 | zero-fail | 8/8 | 67 | 21 | yes |

Here "all 15" = `H11, comm1..comm10, modprod, S_rel, T_rel`. All
are root-identity and restrict identically to zero on `E_4`. Thus in
these sampled four-state cases the 2-kernel reduction persists: the
short solution space still has dimension 21 and all tested long
relators vanish on it. This is a 5-pair sample only; exhaustiveness
over all `C(386,2)` pairs and arbitrary multi-state sets is `GOAL`.

### 2.3 Exact-class implications under tightness — PROVED CONDITIONAL

Assume q=11 `E_cl^{G_2}(B_8)=16` (forced by G2d-2). Then:
1. Lemma 27 (`E_cl=8` tight fiber conjugacy) says any two elements of
   `B_8` whose roots are `P_11`-conjugate are `G_2`-conjugate, hence
   have equal order and level-2 cycle type.
2. Every effective extra state `S` has root `p` and is a word of
   length 1, so `S in B_8`; any standard word lift `w` of `p` of
   length `<=8` is also in `B_8` with the same root. Therefore
   `S ~_{G_2} w`; in particular `S` has the same order/cycle type as
   `w`. For `minlen(p)<=7`, `S w^{-1}` has length `<=8` and root 1,
   so tightness gives `S=w` exactly (word-redundant). For
   `minlen(p)>=8`, only conjugacy is forced.
3. The 386 remaining roots have minimal standard lengths
   `8:94, 9:96, 10:88, 11:56, 12:36, 13:14, 14:2`; roots with
   `minlen<=7` (229) are forced word-redundant. Tight root injection
   (Lemma 26(b)) prevents duplicates.
4. Exact class enumeration for the corresponding q=11 level-2 groups
   (orders `~10^{15}`) remains infeasible; the above conjugacy/
   cycle-type equalities are the available exact class consequences.

## 3. Gate (3): q=5 unsaturated non-finite order-2/10 edge

File: `scripts/g2g_q5_edge_finiteness.py`,
`output/g2g_q5_edge_finiteness.json`.

### 3.1 Finite-tower theorem for the acyclic family — PROVED

Consider the q=5 standard seed `P_5=V_5 semidirect C_5` on A=10
letters and a three-state presentation `I,H,M` with:
- roots `1,r,m`;
- transitions `I->I`, `M->I` everywhere, and `H->M` on a subset `S`,
  `H->I` otherwise (no `H->H` self-section).
Then every first-level section of every word in `{H,M,H^{-1},M^{-1}}`
lies in `{I,M}` (sections of `H` are `M` or `I`; sections of `M` are
`I`; `M^{-1}=M`). Since `M` has root `m` and all sections `I`,
`M^2=1`. Hence for every level `n>=2`, `G_n` is determined by root
permutation in `P_5` and first-level sections in the 10-letter set
`{I,M}`; `G_n` embeds in a fixed finite group of order at most
`|P_5| * 2^{10} = 80*1024 = 81,920`. Levels stabilize; no such
presentation is non-finite.

This covers the known q=5 order-10 edge example (`H` sections `M`
everywhere, `M` root-only; `|G_2|=160`), the even-letter variant
(`|G_2|=2560`), and all eight masks in the G2f batch, including
`two_alt`.

### 3.2 F8-window metrics and residual

- `H` sections `M` all: `|G_2|=160`, `B_8=160` (saturation 1 >= 1/2),
  `B_8/B_7=160/158=1.0127 < 1.5`, `E_cl=16`, and `G_3=G_2` (finite,
  levels stabilize). It is excluded by saturation, ratio, and
  finiteness independently.
- Even-letter variant: `|G_2|=2560`, `B_8=440`, ratio `1.679>1.5`,
  saturation `0.172<1/2`, but `cycle_type_LB=17` and exact `E_cl=18`
  (budget fails); it is also in the acyclic finite family.
- Root-identity extra-state example: `E_cl=16`, `B_8=160` saturated.
- In the eight-mask G2f batch the only unsaturated mask with `LB<=16`
  (`two_alt`) has `H` abelian image order 5, not the order-2/10 edge.

**Residual (`GOAL`).** A non-finite unsaturated q=5 presentation with
abelian image order 2 or 10 and `E_cl(B_8)<=16` has neither been
constructed nor proved impossible in general. The finite-tower theorem
shows any such candidate must have a cycle in the state-transition
graph (e.g. a self-section `H->H` or a cyclic set of extra states);
the acyclic edge family is completely finite.

## 4. Adversarial audit and open goals

- **Gate 1.** The finite computation covers all 2^18 masks only
  through: analytic pair-sum theorem for `|S|` not divisible by 9, and
  exhaustive finite checks for the 48,618 size-9 `H^9!=1` masks
  (47,818 21-word LB, 800 fixed-module pair certificates). The
  pair-sum property and 21-word cycle-type formula were independently
  cross-checked against the full affine BFS on sample masks. The
  empty/full masks (`H^9=1`) still have `E_cl=13<17` but are finite
  `P_9`, excluded by the F8 non-finite hypothesis; they are not
  claimed to satisfy `E_cl>=17`.
- **Gate 2.** Two-extra-root probes are only 5 samples, length<=4
  (covering root relators length<=8); no multi-extra-root theorem or
  full 386-root pair sweep is done. The 2-kernel visibility reduction
  covers powers of rotation-root states, not general products of
  kernel elements or 2-kernel directions generated by `M`-images.
  Exact q11 class enumeration remains infeasible.
- **Gate 3.** The finite-tower theorem applies only to the acyclic
  family; non-finite cyclic-state candidates remain open. The known
  finite edge examples are excluded by the F8 window, not by class
  budget alone (they meet `E_cl=16`).
- No `COMPUTATIONAL` sample is promoted to a universal proof; every
  universal claim above is either a deterministic algebraic proof or
  an exhaustive finite scan over the stated finite set.

## 5. Reproducibility

```
python3 scripts/g2g_q9_binary_universal.py      # ~0.7 s
python3 scripts/g2g_q11_twokernel_extras.py     # ~9.5 s, single-threaded
python3 scripts/g2g_q5_edge_finiteness.py       # ~0.0 s
```
All scripts deterministic. Shared docs untouched by this fork.
