# Agent G1-D report: dihedral template cycle splitting and sparse-orbit checks (2026-12-17)

Scope: continue priority G1 from `docs/no_automata_survives_proof_plan.md`
and `docs/agent_g1_sparse_orbit_report.md`. All labels use the standing
convention: **PROVED**, **PROVED UNDER HYPOTHESES**,
**COMPUTATIONAL/EMPIRICAL**, **GOAL/CONJECTURE**.

## Target template

States `{I,R,S}` on alphabet `A = Z/m`:
- `R` root rotation `r(i)=i+1 mod m`, transition section `R` on support
  `T subset Z/m` and identity elsewhere;
- `S` root reflection `s(i)=-i mod m`, root-only (all transition sections
  identity);
- `I` identity state.

Depth-3 cycle type plus root `P`-class (`P=D_m`) on `B_8` gives the lower
bound `#{ (P-class(root(g)), depth-3 cycle type(g)) : g in B_8(G_3) }`.

## New analytic lemmas (all PROVED)

### Lemma G1d-A (universal rotation-power cycle) — PROVED
Let `m` be an odd prime, `emptyset != T subsetneq Z/m`, and let
`1 <= k < m` (in particular `k=1,...,8` for `m>=11`). Then in the
level-3 action the word `R^k` is a single `m^3`-cycle.

Proof. Write `epsilon(a)=1` if `a in T`, else `0`; for integer `s>=0`
put `N_s(a)=sum_{j=0}^{s-1} epsilon(a+j)` (indices mod `m`). Direct
induction on `k` from the wreath recursion gives, on depth-3 words
`(a,b,c) in (Z/m)^3`,
\[
 R^k(a,b,c) = (a+k,\ b+N_k(a),\ c+N_{N_k(a)}(b)).
\]
Put `n = k|T|`. Since `m` is prime and `k,|T| not=0 mod m`, `n not=0 mod m`.
For the `m`-th iterate:
`N_{km}(a)=k|T|=n` is independent of `a`, so
\[
 R^{km}(a,b,c) = (a,\ b+n,\ c+N_n(b)).
\]
Thus on each fixed `a`, the second coordinate translates by `n not=0`,
so every `R^{km}`-orbit has length divisible by `m`; moreover
\[
 R^{km^2}(a,b,c)=(a,b,c+k|T|^2)
\]
because `N_{km^2}(a)=k m |T| = 0 mod m` and `N_{k m |T|}(b)` over an
interval of `k|T|` full periods of length `m` equals `k|T|^2 not=0 mod m`.
Hence `R^{km^2}` is a fixed-point-free translation of the third coordinate.
The action `R^{km}` has order dividing `m^2`: indeed
`R^{k m^3}=1` on depth-3 words because
`N_{k m^3}(a)=k m^2|T| =0`, `N_{k m^2|T|}(b)=k m |T|^2 =0 mod m`.
Since `R^{km}` has no fixed point (`b` translates by `n not=0`) and
`(R^{km})^m=R^{km^2}` has no fixed point, every `R^{km}`-orbit has length
exactly `m^2`. If `R^k` returns a point after `d` steps, the first
coordinate forces `m | d` (since `k` is invertible mod `m`), say `d=m e`;
then `(R^{km})^e` fixes the point, so `m^2 | e`, hence `m^3 | d`. As
`R^{k m^3}=1`, every `R^k`-orbit has length exactly `m^3`, so on `m^3`
points there is one orbit: a single `m^3`-cycle. QED.

### Lemma G1d-B (singleton support: cycle types of `S R^k`) — PROVED
Take `T={0}`, `m` an odd prime with `m>=11`, and `0<=k<=7`. Let
`P_k = S o R^k` (apply `R^k`, then `S`). Its depth-3 cycle type is:
- `k=0`: `m^2` fixed points and `m^2 (m-1)/2` cycles of length `2`;
- `k` odd (`k=1,3,5,7`):
  \[
  m^2\ \text{fixed points},\quad
  \frac{k+1}{2}\ \text{cycles of length }2m^2,\quad
  m^2\Bigl(\frac{m-1}{2}-\frac{k+1}{2}\Bigr)\ \text{cycles of length }2;
  \]
- `k` even (`k=2,4,6`):
  \[
  \text{one cycle of length }m^2,\quad
  \frac{k}{2}\ \text{cycles of length }2m^2,\quad
  m^2\Bigl(\frac{m-1}{2}-\frac{k}{2}\Bigr)\ \text{cycles of length }2.
  \]
In particular the eight cycle types for `k=0,...,7` are pairwise distinct.

Proof. With `T={0}`, `epsilon_k(a)=1` iff `a in A_k:={-k+1,...,0}`
(size `k` for `k>=1`; `A_0=empty`), and
\[
 P_k(a,b,c)=(-a-k,\ b+\epsilon_k(a),\ c+\epsilon_k(a)\,1_{b=0}).
\]
The root permutation `tau(a)=-a-k` is a reflection on `Z/m` with one
fixed point `a*` satisfying `2a*=-k mod m`, and `(m-1)/2` two-cycles.
For `k` even `k>=2`, `a*=-k/2` is an integer in `A_k` (so
`epsilon_k(a*)=1`); for `k` odd or `k=0`, `a* notin A_k` (for
`m>=11, k<=7`, `2j=k` or `k+m` has no integer solution `0<=j<=k-1`).
On a root 2-cycle `{a,tau(a)}`, put `s=epsilon_k(a)+epsilon_k(tau(a))`.
- `s=0`: `P_k^2=id` on that fiber; there are `m^2` cycles of length 2
  per root pair.
- `s=1`: after each 2-step round `b` increases by 1; over `m` rounds
  `b` returns and `c` increases once, so all `2m^2` points form one
  cycle of length `2m^2`.
- `s=2`: after each 2-step round `b` increases by 2 (`2` invertible mod
  odd prime `m`); over `m` rounds `b` returns and `c` increases by 2
  (one carry at each of the two steps); hence one cycle of length
  `2m^2` covers all `2m^2` points.
The number of root 2-cycles meeting `A_k` is `p_k=ceil(k/2)` for `k>=1`
(and 0 for k=0): `A_k union tau(A_k) = {-k,...,0}` has size `k+1`; for
even `k` it contains the fixed point `a*`, leaving `k/2` 2-cycles, while
for odd `k` it consists of `(k+1)/2` 2-cycles.
On the fixed root `a*`:
- if `epsilon_k(a*)=0`, all `m^2` fiber points are fixed;
- if `epsilon_k(a*)=1`, the map `(b,c)|->(b+1,c+1_{b=0})` is a single
  cycle of length `m^2` (after `m` steps `b` returns and `c` increases
  by 1).
Substituting `epsilon_k(a*)=1` for even `k>=2`, and `0` for `k=0` or
`k` odd, gives exactly the displayed cycle counts. Distinctness follows
immediately from the distinct `(number of 2m^2-cycles, fixed-point flag,
m^2-cycle flag)` values. QED.

### Lemma G1d-C (singleton support: identity-root witness `W_k`) — PROVED
With `T={0}`, `m` odd prime `>=11`, and `k=1,2,3`, let
`W_k = S o R^k o S o R^k`. Then `W_k` has root permutation identity, and
its depth-3 cycle type is
\[
 m^2(m-k-1)\ \text{fixed points},\qquad
 k+1\ \text{cycles of length }m^2.
\]
In particular `W_1,W_2,W_3` are nonidentity with pairwise distinct cycle
types.

Proof. Applying the coordinate formula twice (with `tau(a)=-a-k`) gives
\[
 W_k(a,b,c)=\Bigl(a,\ b+\epsilon_k(a)+\epsilon_k(\tau(a)),\
 c+\epsilon_k(a)\,1_{b=0}
  +\epsilon_k(\tau(a))\,1_{b+\epsilon_k(a)=0}\Bigr).
\]
Thus the first coordinate is fixed. On the fiber over `a`:
- if `epsilon_k(a)=epsilon_k(tau(a))=0`: `W_k` is the identity on the
  fiber (`m^2` fixed points);
- if exactly one of them is 1: the fiber map is
  `(b,c)|->(b+1,c+1_{b=0})`, a single `m^2`-cycle;
- if both are 1: `(b,c)|->(b+2,c+1_{b=0}+1_{b=-1})`; `b` translates by
  `2` (invertible mod odd prime `m`), and over `m` steps `c` increases
  by 2 (`not=0 mod m`), so it is a single `m^2`-cycle.
The set of `a` with at least one of `a,tau(a)` in
`A_k={-k+1,...,0}` is `A_k union tau(A_k)={-k,...,0}`, of size `k+1`.
Those `k+1` fibers each give one `m^2`-cycle; the remaining
`m-(k+1)` fibers contribute `m^2(m-k-1)` fixed points. QED.

### Theorem G1d-D (singleton support T={0} is cleared for all odd primes m>=11) — PROVED
For every odd prime `m>=11`, the `{I,R,S}` dihedral template with
singleton support `T={0}` has at least 17 distinct values of
`(root P-class, depth-3 cycle type)` on `B_8(G_3)`. Explicitly, the
following words of length `<=8` are all in `B_8` and give distinct pairs:
- `R^k`, `k=1,...,8` (Lemma G1d-A: each a single `m^3`-cycle; their
  root rotation `D_m`-classes `{r^{+-k}}` number `5` for `m=11`, `6` for
  `m=13`, and `8` for `m>=17`);
- `S R^k`, `k=0,...,7` (Lemma G1d-B: 8 distinct cycle types in the
  reflection root class);
- `W_1,W_2,W_3` (Lemma G1d-C: 3 distinct cycle types in the identity
  root class, each nonidentity);
- the identity word (1 further identity-class pair with the all-fixed
  cycle type).
Total distinct pairs: `5+8+3+1=17` (`m=11`), `6+8+3+1=18` (`m=13`),
`8+8+3+1=20` (`m>=17`). QED.

**Consequence:** the dihedral template with support exactly the
reflection fixed letter `0` is completely cleared by depth-3 cycle types
for all odd primes `m>=11` (including `m=11`). Computational checks show
the same generic bound holds for all singleton shifts `{t}` for
`m=11,13,17` (LB 19..24), but the analytic proof above is stated for
`T={0}`.

### Lemma G1d-E (m=11 abelianization screen, conditional) — PROVED UNDER HYPOTHESIS
For `m=11`, let `G_3` be the level-3 group of the template. Suppose
there is a homomorphism `Phi : G_3 -> C_{121} x C_2` with
`Phi(R)=(1,0)`, `Phi(S)=(0,1)` (equivalently the raw `R`-exponent mod
121 and `S`-parity are well-defined on `G_3`). Then the class-function
tuple `(root P-class, depth-3 cycle type, Phi)` takes at least 17 values
on `B_8` for every low-cycle-type case tested: the original
`complement_singleton`, `rand_k8_1`, `rand_k9_0` patterns and all
cosingleton shifts with cycle-type LB `<17` (computed tuple counts
`67..69`). This follows from the class-function tuple bound (Lemma 40 in
the main worklog) applied to the abelian quotient `C_{121} x C_2`.
Status of the hypothesis: GAP computes `AbelianInvariants(G_3)=[2,121]`
for the complement `T=Z/11\{0}`; the candidate assignment was checked
conflict-free on all words of length `<=12` (no same permutation received
two different exponent pairs); a full GAP `GroupHomomorphismByImages`
check did not finish within 180s. So the hypothesis is supported
computationally but not proved here.

## Extended computational checks

### Scripts and outputs
- `scripts/g1d_sparse_orbit_check.py`
  -> `output/g1d_sparse_orbit_check.json` (104 records, 254s total):
  dihedral template `{I,R,S}`, B8 BFS, P-class + depth-3 cycle-type LB.
- `scripts/g1d_cosingleton_shifts.py`
  -> `output/g1d_cosingleton_shifts.json` (36 records: all cosingleton
  shifts for `m=17,19`).
- `scripts/g1d_singleton_witness_check.py`
  -> `output/g1d_singleton_witness_check.json` (formula verification for
  the witness set `R^k`, `SR^k`, `W_k`, identity; all formulas checked
  true for `m=11,13,17,19,23,29,31,37`).
- `scripts/g1d_m11_abelianization_check.py`
  -> `output/g1d_m11_abelianization_check.json` (exponent tuple counts
  and radius-12 consistency check for m=11 low cases).

### Key numerical findings (COMPUTATIONAL)
1. **All singleton shifts** `T={t}`:
   - `m=11`: LB 19..21 (min 19; original report only tested t=0 LB20);
   - `m=13`: LB 21..22;
   - `m=17`: LB 23..24.
   No singleton shift falls below 17.
2. **All cosingleton shifts** `T=Z/m\{t}`:
   - `m=11`: LB 15..18 (10 of 11 shifts have LB 15 or 16 — the low
     exceptions);
   - `m=13`: LB 16..19 (six shifts with LB 16:
     `t in {1,2,3,9,10,11}`; missing0 gives 17, missing6 gives 19);
   - `m=17`: LB 17..21, min 17 (all 17 shifts);
   - `m=19`: LB 17..21, min 17 (all 19 shifts).
3. **Larger primes / structured patterns** (`m=19,23,29,31,37`):
   singleton LB 23; cosingleton/comp-pair/comp-triple LB 17..18; half
   interval LB 21; random near-full k=m-2,m-4 LB 17..21; no sampled
   nonempty proper pattern at `m>=17` fell below 17.
4. **Correction to the earlier G1-D statement:** the reported claim
   "for every odd prime `m>=13` and every nonempty proper `T`, LB>=17"
   is **FALSE** as a cycle-type-only statement: at `m=13` the
   cosingleton supports missing `t in {1,2,3,9,10,11}` have LB=16
   (e.g. missing1 gives 16). At `m=11` many cosingleton shifts have
   LB 15/16. Therefore the revised cycle-type goal must start at
   `m>=17` or include an exceptional `m=11,13` list handled by
   abelianization/exact class screens.
5. **m=11 abelianization-augmented tuples:** with candidate raw
   `R`-exponent mod121 and `S`-parity, the tuple count on `B_8` is
   67..69 for the low cases (original `complement_singleton`,
   `rand_k8_1`, `rand_k9_0` and all cosingleton shifts), and the
   assignment is conflict-free through word radius 12 for these cases.
   `AbelianInvariants(G_3)=[2,121]` was computed by GAP for `T=`
   complement missing0 (full GAP homomorphism check timed out at 180s).

## Residual sparse-orbit statements after these results

1. **G1-D' (revised GOAL):** for every odd prime `m>=17` and every
   nonempty proper `T subset Z/m`, the pair
   `(root D_m-class, depth-3 cycle type)` on `B_8(G_3)` has at least 17
   values. This remains unproved analytically; computationally supported
   for many patterns (`m=17,19,23,29,31,37`; all cosingleton shifts at
   m=17,19).
2. **m=11,13 low cases (GOAL):** handle the cycle-type LB 15/16 cases
   by abelianization / exact class count / a finer class function; for
   m=11 the candidate exponent-mod121 tuple has huge margin (67+) but
   its homomorphism well-definedness needs proof (or a presentation
   check of `G_3`).
3. **General singleton shifts:** analytically proven for `T={0}`
   (Theorem G1d-D); computational LB>=19 for all shifts at m=11,13,17;
   analytic proof for arbitrary `t` remains open (the proof above uses
   `A_k={-k+1,...,0}` aligned with the reflection center).
4. **Beyond the dihedral template:** cyclic, affine rank-one and monomial
   sparse large-orbit templates were not analysed in this pass; they
   remain part of the G1 bridge.

## Files created (no shared docs modified)
- `scripts/g1d_sparse_orbit_check.py`
- `scripts/g1d_cosingleton_shifts.py`
- `scripts/g1d_singleton_witness_check.py`
- `scripts/g1d_m11_abelianization_check.py`
- `output/g1d_sparse_orbit_check.json`
- `output/g1d_cosingleton_shifts.json`
- `output/g1d_singleton_witness_check.json`
- `output/g1d_m11_abelianization_check.json`
- `docs/agent_g1d_report.md`
