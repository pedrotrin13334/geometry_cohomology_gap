# Agent G1e report: G1-D′ residuals, m=11/13 certificates, sparse families

Date: 2026-12-17. Scope: continue G1-D′ (dihedral template), handle
m=11/13 low cases rigorously, and probe cyclic / affine rank-one /
monomial sparse templates. Status labels: PROVED /
PROVED UNDER HYPOTHESES / COMPUTATIONAL / GOAL. No shared docs edited.

Files added:
- `scripts/g1e_singleton_shift_check.py` ->
  `output/g1e_singleton_shift_check.json`
- `scripts/g1e_abelian_maq.py` -> `output/g1e_abelian_maq.json`
- `scripts/g1e_singleton_maq.py` -> `output/g1e_singleton_maq.json`
- `scripts/g1e_sparse_families_check.py` ->
  `output/g1e_sparse_families_check.json`

## 1. Analytic lemmas for the dihedral template

Template: alphabet `A=Z/m`, states `{I,R,S}` with `R` root `r(i)=i+1`,
sections `R` on `T` and identity elsewhere; `S` root reflection
`s(i)=-i`, root-only.

### Lemma G1e-A (general cycle-type formula for `S R^k`) — PROVED
Let `m` be an odd prime, `T subset Z/m`, write
`eps(a)=1_T(a)`, `N_k(a)=sum_{j=0}^{k-1} eps(a+j)`. For
`P_k=S R^k` (`0<=k<=8`, and assume `2k<m` when `T` is not a
singleton; this holds for `m>=17`), the depth-3 action satisfies
\[
 R^k(a,b,c)=(a+k,\ b+N_k(a),\ c+N_{N_k(a)}(b)),
\]
\[
 P_k(a,b,c)=(-a-k,\ b+N_k(a),\ c+N_{N_k(a)}(b)).
\]
Let `tau(a)=-a-k` and `a*=-k/2 mod m` (unique fixed letter). Put
- `delta_k = 1` if `N_k(a*)>0`, else `0`;
- `r_k` = number of root 2-cycles `{a,tau(a)}` with
  `N_k(a)+N_k(tau(a))>0`.
Then the depth-3 cycle type of `P_k` is completely determined by
`(delta_k,r_k)`; if `N_k(a*)>0` the fixed-root fiber is one `m^2`-cycle,
otherwise `m^2` fixed points; each of the `r_k` active root 2-cycle
fibers is one `2m^2`-cycle, and each of the remaining
`(m-1)/2-r_k` 2-cycles gives `m^2` 2-cycles.
Proof: on a root 2-cycle, two applications of `P_k` shift `b` by
`S=N_k(a)+N_k(tau(a))`; if `S != 0 mod m`, `b` runs over all residues
and after a full cycle the `c`-increment is `S*|T| != 0 mod m` (m prime,
`0<S<m`), giving one cycle of length `2m^2`; if `S=0`, both `N` are zero
and the fiber is fixed by `P_k^2` (2-cycles). On the fixed root, if
`N_k(a*)>0`, `b` translates by `N_k(a*)` and over a full `b`-cycle `c`
advances by `N_k(a*)|T| != 0 mod m`, giving one `m^2`-cycle; if
`N_k(a*)=0`, the fiber is fixed. QED.

For singleton `T={t}`, `N_k(a) in {0,1}`, `U_k={t-k+1,...,t}`,
`N_k(a)=1_{a in U_k}`, so `delta_k=1_{a* in U_k}` and
`r_k=(|U_k union tau U_k|-delta_k)/2` for all `k<=7` and `m>=13`
(no wrap because `2<=2` on fibers).

### Lemma G1e-B (singleton shifts: eight distinct `S R^k` cycle types) — PROVED
For every odd prime `m>=13`, every `t in Z/m`, the eight cycle types of
`S R^k`, `k=0,...,7`, are pairwise distinct.
Proof: by Lemma G1e-A, `(delta_k,r_k)` determines the cycle type and
two `k` collide iff both `delta` and `r` coincide. Writing
`U_k={t-k+1,...,t}` and `tau_k U_k={-t-k,...,-t-1}`, a direct finite
interval-intersection check (`k<=7`, `m>=13`) gives the following eight
possible parameter sequences for `delta_k,r_k` (`k=0..7`) as `t` varies:
1. `[(0,0),(0,1),(1,1),(0,2),(1,2),(0,3),(1,3),(0,4)]`
2. `[(0,0),(0,1),(0,2),(0,3),(1,3),(0,4),(1,4),(0,5)]`
3. `[(0,0),(0,1),(0,2),(0,3),(0,4),(0,5),(1,5),(0,6)]`
4. `[(0,0),(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7)]`
5. `[(0,0),(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(1,6)]`
6. `[(0,0),(0,1),(0,2),(0,3),(0,4),(1,4),(0,5),(1,5)]`
7. `[(0,0),(0,1),(0,2),(1,2),(0,3),(1,3),(0,4),(1,4)]`
8. `[(0,0),(1,0),(0,1),(1,1),(0,2),(1,2),(0,3),(1,3)]`.
In each sequence the eight pairs are pairwise distinct (verify directly:
`r` is nondecreasing and whenever `r` repeats the `delta` flips; no
non-consecutive repeats occur). Hence the eight cycle types are
distinct. The interval check was also reproduced computationally for
all `t` and `m=13,17,19` and sampled `t` up to `m=37`
(`scripts/g1e_singleton_shift_check.py`). QED.
Remark: at `m=11` the sequences are not always distinct (t=2,8 have a
collision at k=6,7 as found earlier), which is why `m=11` is separated.

### Lemma G1e-C (singleton `W_k=(S R^k)^2` cycle type) — PROVED
For singleton `T={t}`, odd prime `m>=13`, `k=1,2`, `W_k=(S R^k)^2`
has root identity and depth-3 cycle type
\[
 m^2(m-A_k)\ \text{fixed points},\quad A_k\ \text{cycles of length }m^2,
\]
where `A_k=|U_k union tau_k U_k|`; in particular `W_1,W_2` are
nonidentity with distinct cycle types.
Proof: on each root letter `a`, `W_k` maps
`(b,c)|->(b+S_a,\ c+eps_k(a)1_{b=t}+eps_k(tau a)1_{b+eps_k(a)=t})`
with `S_a=eps_k(a)+eps_k(tau a) in {0,1,2}`. If `S_a=0`, the fiber is
fixed (`m^2` fixed points). If `S_a=1` or `2`, `b` cycles through all
of `Z/m` and over a full `b`-cycle `c` advances by `1` respectively `2`
(nonzero mod `m` for `m>=13`), so the fiber is one `m^2`-cycle. Thus the
number of `m^2`-cycles is `|U_k union tau_k U_k|`.
For singletons `A_1 in {1,2}`: `A_1=1` iff `2t=-1 mod m`, in which
case `U_2=tau_2 U_2` so `A_2=2`; if `A_1=2` then `U_2 != tau_2 U_2`
(the equality forces `2t=-1` or impossible congruences), so
`A_2 in {3,4}`. Hence `A_1 != A_2` always, giving distinct fixed-point
counts/cycle counts, and `A_k>0` makes them nonidentity. QED.

### Theorem G1e-D (singleton supports cleared for all odd primes m>=13) — PROVED
For every odd prime `m>=13` and every `t in Z/m`, the dihedral template
with `T={t}` has at least 17 distinct `(root D_m-class, depth-3
cycle-type)` pairs on `B_8`:
- `R^k`, `k=1,...,8`: by G1d-A each is a single `m^3`-cycle; their
  rotation `D_m`-classes number 6 for `m=13` and 8 for `m>=17`;
- `S R^k`, `k=0,...,7`: 8 distinct cycle types (Lemma G1e-B, all in
  the single reflection root class);
- for `m=13`, add `W_1,W_2` (Lemma G1e-C; 2 distinct nonidentity
  root-identity types) and the identity word;
- for `m>=17`, the identity word already gives the 17th pair.
Totals: `6+8+2+1=17` (m=13), `8+8+1=17` (or 20 with `W_1,W_2`)
(m>=17). All words have length <=8 and lie in `B_8`. QED.
This extends the `T={0}` result of G1d-D to all singleton shifts for
`m>=13`; at `m=11`, the same computation is covered by the GAP
abelianization certificates below.

## 2. m=11 and m=13 low-bound cases: GAP abelianization certificates

### Theorem G1e-E (exact computational certificates; PROVED via GAP + G2b-2)
For each of the 19 low-cycle-type-LB cases at `m=11,13` found in scans
(all m=11 cosingleton shifts + original low patterns; the six m=13
cosingleton shifts), and for every singleton shift `T={t}` at
`m=11,13`, GAP's `MaximalAbelianQuotient(G_3)` constructs an actual
epimorphism `G_3 -> Ab` with:
- `m=11`: `AbelianInvariants=[2,121]`, `Order(Range)=242`,
  `ord(image R)=121`, `ord(image S)=2`;
- `m=13`: `AbelianInvariants=[2,169]`, `Order(Range)=338`,
  `ord(image R)=169`, `ord(image S)=2`.
In every case the image of the state `R` in an abelian quotient has
order `m^2 >= 121 >= 17`. By the 17-power abelian tariff (Lemma G2b-2),
the 17 words `R^j`, `-8<=j<=8`, lie in `B_8` and have 17 distinct
images in the abelian quotient, hence occupy 17 distinct `G_3`-classes.
Therefore `E_cl^{G_3}(B_8) >= 17` for these cases.
Data: `output/g1e_abelian_maq.json` (19 low cases) and
`output/g1e_singleton_maq.json` (24 singleton shifts). This replaces
the earlier unproved `C_{121} x C_2` hypothesis G1d-E by an actual GAP
homomorphism certificate for the listed cases and closes all known low
cases at m=11,13. Scope: these are exact computations for the listed
tables (not a proof of a uniform abelianization formula for all T).
QED/COMPUTATIONAL CERTIFICATE.

## 3. Cyclic, affine rank-one, monomial sparse templates (computational)

Script `scripts/g1e_sparse_families_check.py` ->
`output/g1e_sparse_families_check.json`. It builds B_8 and computes
root P-class + depth-3 cycle-type LB for partial-self-section
templates, cap 4000.

- **Cyclic template** `C_m` on `A=Z/m`, states `{I,R,T}` with roots
  `r`, `r^{-1}` and `R`-sections `R` on support `T`, `T` root-only:
  - `m=5`: all three tested supports (`singleton0`, `half`,
    `cosingleton_missing0`) have `B_8=3111` and LB `18,17,19` (>=17).
  - `m=7,11`: all tested supports exceed the cap 4000 by radius <=8
    (ball explodes); no low-class controlled candidate.
- **Affine rank-one** `AGL(1,p)` on `A=F_p`, states `{I,H,T}` with roots
  multiplication by primitive `a` and translation `+1`, `H`-sections on
  support:
  - `p=5` (`a=2`): `singleton0` `B_8=2027` LB20;
    `cosingleton_miss0` `B_8=2027` LB18; `half` capped >4000.
  - `p=7` (`a=3`): all three tested supports capped >4000.
- **Monomial/hyperoctahedral** `C_2^d semidirect C_d` on `2d` letters,
  states `{I,H,T}` with roots pair-rotation and single-pair flip,
  `H`-sections on pair supports:
  - `d=3` (`A=6`): `B_8=112`, LB12 for all three tested supports;
    note `beta=log112/8=0.590<0.6`, so it fails the stage-1 beta
    threshold (not a survivor).
  - `d=4` (`A=8`): `B_8=203/204`, LB19 (all three supports).
  - `d=5` (`A=10`): `B_8=333`, LB19 (all three supports).
Conclusion: these CPU probes extend the sparse-orbit evidence to three
more root families; the cyclic/affine tested non-capped cases are
cleared by cycle-type LB >=17, while larger degrees ball-explode or
cap. Monomial d>=4 sampled templates give LB19; d=3 gives LB12 but
fails stage-1 beta. No analytic general theorem for these three
families is proved here (GOAL).

## 4. Residual G1-D′ status after this pass
- **PROVED:** all singleton supports `T={t}` for odd primes `m>=13`
  (Theorem G1e-D); plus `m=11,13` low cases and singleton shifts
  cleared by GAP abelianization certificates (Theorem G1e-E).
- **Revised GOAL G1-D′:** for every odd prime `m>=17` and every
  nonempty proper `T`, the cycle-type/root-class LB is `>=17`. The
  general multi-support case remains open; computations support it for
  sampled patterns and all cosingleton shifts at m=17,19.
- **Open:** all proper T at m=17+ (multi-support), full exhaustive
  m=11,13 (only scanned low cases certified), and general cyclic /
  affine rank-one / monomial sparse families (only probes above).

## Audit notes
- Lemma G1e-A/B/C/D are analytic proofs; the finite interval case table
  in G1e-B is also verified by script (`g1e_singleton_shift_check`).
- Theorem G1e-E rests on exact GAP `MaximalAbelianQuotient` outputs
  (not a hypothesis) plus Lemma G2b-2 (17-power tariff, audited).
- The earlier G1d-E conditional statement is upgraded only for the
  listed cases; no unproved assertion of a uniform `C_{m^2}` formula
  for arbitrary T is made.
