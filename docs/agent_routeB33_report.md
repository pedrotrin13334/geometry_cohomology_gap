# Route B33 report: linear first-failure bounds, short-relator stabilization, and conjugate fixed-point families

Date: 2026-12-17. Scope: Route B after Route B32. No shared docs were edited.
New files only:

- `scripts/routeB33_first_failure_bound.py` and
  `output/routeB33_first_failure_bound.json`
- `scripts/routeB33_conjugate_family.py` and
  `output/routeB33_conjugate_family.json`
- `scripts/routeB33_shell.py` and `output/routeB33_shell.json`
- `scripts/routeB33_audit.py` and `output/routeB33_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **COMPUTATIONAL CERTIFICATE**, **GOAL**.

## Executive summary

1. **RB117 (PROVED): every non-law reduced word has first failure at
   most linear in its length, and every kernel girth is at least linear
   in the level.** The proof combines three elementary facts:
   (a) parity-stability of short local words in `A_m` once
   `m > 2*len + 4`;
   (b) monotone refinement of the hit-block mask partitions across
   levels;
   (c) a lower bound on the exact-last-target-depth filtration
   `m(d) >= (d-1)/2`.
   Consequently, for every reduced word `w` of length `L` that is not a
   universal law,
   \[
   \boxed{\ J(w)\le 4L+4,\ }
   \tag{RB117.1}
   \]
   where `J(w)` is the first level at which `w != 1` in `W_j`. Therefore:
   - **Law decidability / relator stabilization:** `w` is a universal
     law iff `w=1` in `W_{4|w|+4}`. For fixed length `L`, the relation
     sets `Rel(W_j)` restricted to words of length `<=L` stabilize to the
     universal laws once `j>4L+4`.
   - **Kernel-girth lower bound:**
     \[
     \boxed{\ g_j\ge \left\lceil\frac{j-4}{4}\right\rceil,\qquad
     h_j\ge g_j\quad(j\ge5).\ }
     \tag{RB117.2}
     \]
     This is the first all-level asymptotic lower bound on `g_j`
     (linear, very far from the `e^j` upper cap at prime-power levels).
   - **Stabilization-depth upper bound:** `D_delta(R) <= 8R+5 = O(R)`
     (an explicit upper bound of this type; it is not `o(R)`).
   - **Short relators of `W_j`:** for every `j>=3`, the reduced relators
     of `W_j` of length `<=18` are exactly the 18 cyclic conjugates of
     `r_0` and `r_0^{-1}`.
   - **Singleton-mask obstruction (PROVED):** a local word with exactly
     one `X`-type letter is never the identity in `A_m` (`m>=5`); hence
     at any level where a word is trivial, every hit-block mask has size
     `>=2`.

2. **RB118 (PROVED construction + COMPUTATIONAL CERTIFICATE): short
   conjugates of one fixed-point split generate enormous commuting
   `K_j^alpha` families.** If `c in K_j^alpha` is a single-block split
   supported at a fixed point `u_0` of `X_{j-1}` (RB108/RB110, length
   `L_0=2L_j+2`), then for every word `g` of length `r`,
   `g c g^{-1}` is a single-block element of `K_j^alpha` of word length
   `<= 2r+L_0`, supported at `g(u_0)`; any single-block kernel element
   supported at a fixed point of `X_{j-1}` commutes with `X_j`.
   Exact Schreier-graph BFS on `Omega_{j-1}` gives:

   | `j` | `Omega_{j-1}` | fixed points | reachable | max dist | `L_0` | largest radius cost |
   |---:|---:|---:|---:|---:|---:|---:|
   | 3 | 30 | 12 | 12 | 5 | 12 | 22 |
   | 5 | 1,680 | 672 | 672 | 20 | 72 | 112 |
   | 7 | 151,200 | 60,480 | 60,480 | 59 | 632 | 750 |

   Products of subsets of `k` reachable fixed-point conjugates are
   distinct, commute pairwise, lie in `K_j^alpha`, and have word length
   `<=k(L_0+2r)`. This gives binomial lower bounds far beyond the
   RB108/RB110 single-orbit/two-orbit templates: e.g. at `j=5` all 672
   fixed points are activated by radius `112` (RB110 had 28 splits at
   radius `72`), and at `j=7` all 60,480 fixed points by radius `750`
   (RB110 had 252 splits at radius `632`). At `R=10^5`, the new log-count
   lower bounds are `465.8` vs `19.4` (`j=5`, factor 24) and `957.3` vs
   `174.0` (`j=7`, factor 5.5); at `R=10^6`, `j=7` gives `6464.7` vs
   `174.7` (factor 37). One conjugate at `j=5` is verified exactly in
   `W_5` on 15,120 points. These families are exponential in `k` at
   fixed level, but saturate for fixed `j` as `R->infinity`; they are not
   a counterexample to the desired `cR` product bound.

3. **Priority 2 upper bound / arbitrary `K_j^alpha` product rate remains
   open.** The singleton-mask obstruction and RB114 first-failure bound
   give new structural restrictions, but RB100-type counting is still not
   converted into a subexponential or `cR` upper bound on
   `|K_j^alpha cap B_R|`. No genuinely exponential (in unbounded `R`)
   commuting kernel family is obtained; no counterexample to the
   subexponential/`cR` upper-bound goal is proved.

4. **Priority 3 diagonal shell: no new counterexample.** Extending the
   B29 lamplighter data using the recorded diameters shows that the
   diagonal radii `(2n,2n+2)` are saturated with shell ratio `1` for all
   `n=5,...,10`. The B32 class-increment lower bound remains
   `Theta(sqrt R) = o(R)`. B-G1, RB53.2, and `D_f(R)=o(R)` remain open.

---

## RB117 — Local parity stability, mask refinement, and first-failure bounds

### Stability lemma — PROVED

Let `v` be a word in `{a^{±1},b^{±1}}` of length `l` (after free
reduction; raw length suffices). Let `m,m' >= 5` have the same parity and
satisfy `m,m' > 2l+4`. Then:

1. `v` acts trivially in `A_m` iff it acts trivially in `A_{m'}`;
2. for `eps,eta in {0,1}`, `v` maps `eps` to `eta` in `A_m` iff it maps
   `eps` to `eta` in `A_{m'}`.

**Proof.** Work with the two infinite permutation models
\[
P_{\rm odd}=\langle a,b\rangle\text{ on }\mathbb Z,\qquad
b(j)=j+1,\quad a=(0\,1\,2);
\]
\[
P_{\rm even}=\langle a,b\rangle\text{ on }\mathbb Z\sqcup\{\star\},
\quad b(j)=j+1,\ b(\star)=\star,\quad a:0\mapsto\star\mapsto1\mapsto0.
\]
For odd `m`, identify `j in Z` with `j mod m`. A word of length `l`
starting from `0,1` (or any point in a bounded window) moves by at most
`l` in the `b`-cycle and by the `a`-permutation inside `{0,1,2}`; if
`m>2l+4`, the trajectory range `[-l-1,l+1]` contains no other residues
congruent to `0,1,2 mod m`, so the finite action is exactly the model
action modulo `m`, and an endpoint congruent to `eta in {0,1}` must equal
`eta`. For even `m`, use cycle coordinates: `z=0,1,...,m-2` correspond
to values `0,2,3,...,m-1` and `star` corresponds to value `1`; again a
trajectory of length `l` stays within `[-l-1,l+1]`, which is free of
wrap-around and of unintended residues in `{0,1}` when `m>2l+4`. Thus
identity and point mapping to `{0,1}` depend only on parity of `m` in
this range. (If the net `b`-exponent is nonzero, points far from the
special window detect it in the model and in every large `m`; if it is
zero, the model action on a bounded window determines identity.)
QED.

**Computational check.** `routeB33_first_failure_bound.py` checks all
1,457 reduced local words of length `<=6` over `m=5..34`; for all
118,586 same-parity pairs above `2l+4`, identity and the membership of
images of `0,1` in `{0,1}` agree (`failures=0`).

### Exact-last target depth — PROVED lower bound

For a reduced word `q` in `X,Y` and `eps,eta in {0,1}`, let
\[
E_d(q;\eps,\eta)\iff q(\eps^d)=\eta^d\quad\text{in }\Omega_d,
\]
with `E_0` vacuous. Compatibility of the tower action gives
`E_{d+1} => E_d`. Say `d` is the *exact last depth* of `(q,\eps,\eta)`
if `E_d` holds and `E_{d+1}` fails. Let
\[
m(d):=\min\{|q|: q\text{ reduced has exact last depth }d\text{ for some }\eps,\eta\}.
\]
Then
\[
\boxed{\ m(d)\ \ge\ \frac{d-1}{2}\qquad(d\ge1).\ }
\tag{RB117.3}
\]

**Proof.** Induct on `d` (base `d=0,1` trivial: `m(0)=0` for the empty
word with cross targets, `m(1)>=0`). Let `q` of length `L` have exact
last depth `d>=2` for `(eps,eta)`. Apply `q` to the constant tuple
`eps^{d+1}` and consider coordinate `i=1,...,d+1` (modulus
`m_i=i+4`). Let `S_i` be the set of `X`-type positions that twist
coordinate `i`: for an `X` letter, the input lower prefix `1..i-1` must
be all zero; for an `X^{-1}` letter, it must be all one (from the
inverse coordinate rule). These conditions become stricter as `i`
increases, so
\[
\{1,\ldots,n_X\}=S_1\supseteq S_2\supseteq\cdots\supseteq S_{d+1}.
\]
The local word `v_i=L_{S_i}(q)` (keep all `Y` letters and the `X` letters
in `S_i`) maps `eps` to `eta` in `A_{m_i}` for `i<=d`, and fails in
`A_{m_{d+1}}`.

*Case 1:* `S_{d-1}=S_d=S_{d+1}`. Then `v=L_S(q)` (`|v|<=L`) maps `eps`
to `eta` in `A_{m_{d-1}}` but not in `A_{m_{d+1}}`. Since
`m_{d-1}=d+3` and `m_{d+1}=d+5` have the same parity, the stability
lemma forces `d+3 <= 2|v|+4 <= 2L+4`, hence `L >= (d-1)/2`.

*Case 2:* the chain is not constant on `{d-1,d,d+1}`. Then for some
`j in {d,d+1}`, `S_j` is a proper subset of `S_{j-1}` (for `d=1` the
statement is the base case). Choose an `X`-type letter `t in S_{j-1} \ S_j`
and let `P` be its prefix (length `<=L-1`). Before `t`, the first `j-2`
coordinates are all `0` (if `t=X`) or all `1` (if `t=X^{-1}`), because
`t in S_{j-1}`; but coordinate `j-1` is not the corresponding target
value, because `t not in S_j`. Therefore `P` has exact last depth
`j-2`, so `L-1 >= |P| >= m(j-2)`. By induction,
`L >= 1 + (j-3)/2`: for `j=d` this is `(d-1)/2`, and for `j=d+1` it is
`d/2 >= (d-1)/2`. QED.

**Computational diagnostic.** BFS in the 14-coordinate truncation up to
radius 28 (`routeB33_first_failure_bound.py`) gives shortest nonempty
exact-last-depth lengths
\[
d: 1,2,3,4,5,6,8 \quad\longmapsto\quad 1,2,4,7,14,12,26
\]
(and length `1` at depth `0`; no depth `7` was attained within radius
28). All satisfy (RB117.3); the observed values are far above the
bound and are not monotone in `d` (depth 8 is reached more cheaply than
depth 7 in this radius). This is a diagnostic only; (RB117.3) is proved
analytically.

### Hit-block mask refinement — PROVED

For a reduced word `w` and level `J>=2`, the hit block of the `t`-th
`X`-type letter is
\[
H_t^{(J)}=\bigl(P_t^{(J-1)}\bigr)^{-1}(\eps_t^{J-1})\in\Omega_{J-1},
\]
where `eps_t=0` for `X` and `eps_t=1` for `X^{-1}` (since
`X_{J-1}(0^{J-1})=1^{J-1}`), and `P_t` is the prefix before `t`. Let
`P_J` be the partition of the `X`-position set into the nonempty masks
`{t:H_t^{(J)}=u}`. The projection `Omega_{J-1}->Omega_{J-2}` is
equivariant with the generator actions and sends `0^{J-1}->0^{J-2}`,
`1^{J-1}->1^{J-2}`; hence
\[
H_t^{(J-1)}=\pi\bigl(H_t^{(J)}\bigr).
\]
Therefore `P_J` refines `P_{J-1}`: equality at level `J` implies equality
at level `J-1`. A strict refinement at level `J` means there are two
`X`-type positions `t,u` with
\[
q:=P_uP_t^{-1}\quad\text{(reduced length }\le 2|w|-2\text{)}
\]
mapping `eps_t^{J-2}` to `eps_u^{J-2}` but failing to map
`eps_t^{J-1}` to `eps_u^{J-1}`; i.e. `q` has exact last depth `J-2`.
Similarly a strict refinement at level `J-1` produces a word `q` of
length `<=2L-2` with exact last depth `J-3`. (Equivalently one may use
`q^{-1}`; exact-last-depth is invariant under inversion because `E_d`
is.)

### First-failure bound (RB117.1) — PROVED

Let `w` be reduced of length `L`, not a universal law, and let `J` be
its first failure (`w=1` in `W_1,...,W_{J-1}`, `w!=1` in `W_J`). For
`J<=8` the bound `J<=4L+4` is automatic since `L>=1`. Suppose
`J>=9` and, for contradiction, `J>4L+4`. Then `L<J/4` and
`|Omega_{J-3}|>=|Omega_6|=151200>L`, so the untouched mask `empty` is
realized at levels `J-2,J-1,J`, and all `X` hit blocks number at most
`L<|Omega_{J-3}|`.

At any level `l`, `w=1` in `W_l` iff all realized masks `S` (including
possibly `empty`) have local word `L_S(w)` equal to `1` in `A_{l+4}`.

- If `P_{J-2}=P_{J-1}=P_J` (partitions equal), the set of realized
  masks is identical at these three levels. Since `w=1` in `W_{J-1}`
  implies `w=1` in `W_{J-2}`, every mask local word `v=L_S(w)`
  (`|v|<=L`) is trivial in `A_{J+2}`. Since `w!=1` in `W_J`, some mask
  local word is nontrivial in `A_{J+4}`. But `m_{J-2}=J+2` and
  `m_J=J+4` have the same parity; the stability lemma gives a
  contradiction whenever `J+2>2L+4`, i.e. `J>2L+2`, which holds under
  `J>4L+4`.
- Otherwise the partition strictly refines at level `J-1` or `J`. Then
  there is a reduced word `q` of length `<=2L-2` with exact last depth
  `d in {J-3,J-2}`. By (RB117.3),
  `(d-1)/2 <= |q| <= 2L-2`, so `d <= 4L-3`, hence `J <= d+3 <= 4L`.
  This contradicts `J>4L+4`.

Thus `J<=4L+4`. QED.

### Consequences — PROVED

- **Law decidability.** If `w=1` in `W_{4L+4}`, then `w` cannot have a
  finite first failure `J<=4L+4` (otherwise its image in `W_{4L+4}`
  would be nontrivial), so `w` is a law. Conversely a law is trivial in
  `W_{4L+4}`. Hence the inverse system's laws are decidable for each
  word by testing the single finite level `4L+4`; `Rel(W_j)` truncated to
  length `L` stabilizes to universal laws for `j>4L+4`.
- **Kernel girth.** A nonidentity element of `K_j` represented by a
  reduced word `w` of length `L` has first failure `J(w)=j`. Hence
  `j<=4L+4`, proving (RB117.2): `g_j >= ceil((j-4)/4)`. Since
  `K_j^alpha subset K_j`, also `h_j>=g_j>=ceil((j-4)/4)`.
- **Stabilization depth upper bound.** By RB107.3, the deficit at depth
  `j` drops at radius `R` only if `g_j<=2R`. With (RB117.2), drops can
  occur only for
  \[
  j\le 4(2R)+4=8R+4,
  \]
  so `D_delta(R)<=8R+5=O(R)`. This is much weaker than the desired
  `O(log R)` or `o(R)` and does not improve the RB105 rate threshold.
- **Short relators of `W_j`.** Projections give
  `Rel(W_j) subset Rel(W_3)` for `j>=3`. The B32 meet-in-the-middle
  enumeration of `W_3` (`routeB32_law18.py`) found exactly 18 reduced
  relators of length `<=18`, all of length 18 and all cyclic conjugates
  of `r_0^{±1}`; all 18 are consequences of the universal law `r_0=1`
  (RB113), hence hold in every `W_j`. Therefore for every `j>=3`, the
  reduced relators of `W_j` of length `<=18` are exactly those 18.
  (The script re-verifies all B32 certificate flags and checks
  `r_0=1` through level `4*18+4=76`; the level-76 scan returns trivial.)
- **Presentation note.** No nontrivial endomorphism of `W_j` into itself
  was found. The concrete presentation consequence of RB113 is the
  above length-uniform stabilization/decidability; `r_0` can also be
  deleted from shortest kernel representatives whenever one of its 18
  cyclic-conjugate patterns occurs as a contiguous subword.

### Singleton-mask obstruction — PROVED

If a local word has exactly one `X`-type letter, it has the form
`b^p a^{±1} b^q` in `A_m` (all `Y` letters combine to a power of `b`).
If this were `1`, then `a^{±1}=b^{-(p+q)} in <b>_m`, impossible for
`m>=5`: `a_m` is a 3-cycle supported on `{0,1,2}`, while any nonidentity
power of `b_m` moves the full `b_m`-cycle support of size
`m` (odd `m`) or `m-1 >= 4` (even `m`). Hence such a local word is
never trivial. Consequently, if `w=1` in `W_J` (`J>=2`), every
hit-block mask `S` realized at level `J` has `|S|>=2`; in particular the
number of hit blocks at a trivial level is at most `#X(w)/2`.

Audit: `routeB33_first_failure_bound.py` checks all 226 reduced
singleton-`X` local words of total length `<=8` in `A_m` for `m=5..30`;
all are nonidentity in every tested group.

---

## RB118 — Conjugating a fixed-point split: large short commuting `K_j^alpha` families

### General mechanism — PROVED

Let `j>=2` and let `c in K_j^alpha` be a nonidentity single-block base
element supported at a fixed point `u_0` of `X_{j-1}`, with a reduced
word of length `L_0`. (RB108/RB110 provide such `c` at every odd
prime-power level `j`, with `L_0=2L_j+2`; at `j=7` the verification was
on `W_6` orbits plus the local commutator, and at `j=3,5` exact.)

For any word `g` of length `r` with image `u=g(u_0)` on `Omega_{j-1}`:

1. `g c g^{-1} in K_j`, since `K_j=ker(W_j->W_{j-1})` is normal in `W_j`.
2. As a base element it is single-block supported at `u` (the base
   sections of `g,g^{-1}` merely conjugate the local value in `A_{m_j}`;
   the block permutation sends `u_0` to `u`).
3. Any single-block kernel element supported at a fixed point `u` of
   `X_{j-1}` commutes with `X_j`: the commutation equation requires the
   section to be constant on `X_{j-1}`-orbits and, on the base orbit of
   `0`, to lie in `C_{A_m}(a_m)`; a fixed point `u` is not `0` (fixed
   points are exactly `c_1 in {3,4}`), so its 1-point orbit is nonbase
   and every local value is allowed. Thus `g c g^{-1} in K_j^alpha`.
4. Its word length is at most `2r+L_0`. Distinct fixed points `u` give
   distinct elements (different supports). Elements supported at
   pairwise distinct fixed points commute (base group coordinatewise)
   and their products have support equal to the union of supports, so
   products over distinct `k`-subsets are distinct.

Therefore, if `N_j(r)` is the number of fixed points of `X_{j-1}` in
`Omega_{j-1}` reachable from `u_0` by words of length `<=r`, then
\[
\boxed{\ |K_j^\alpha\cap B_R|
\ \ge\ \sum_{i=0}^{\min(N_j(r),\lfloor R/(L_0+2r)\rfloor)}
\binom{N_j(r)}{i}. }
\tag{RB118.1}
\]
In particular for `k=floor(R/(L_0+2r))` one has
`log|K_j^alpha cap B_R| >= log C(N_j(r),k)` when `k<=N_j(r)/2`, and
`>= N_j(r) log 2 - log 2` once `k>=N_j(r)/2`.

### Exact Schreier-graph counts — COMPUTATIONAL CERTIFICATE

Using direct mixed-radix generators on `Omega_D` (exact permutations;
no approximation), `routeB33_conjugate_family.py` computes `N_j(r)` by
BFS from `u_0=Y_{j-1}^3(0)`, which is fixed because its first coordinate
is `3`. The action is transitive on `Omega_{j-1}` (all fixed points are
reached), and the seed lies in the `Y_{j-1}`-orbit of `0`, so an RB108
split supported at `u_0` exists at each tested prime-power level.

| `j` | `D=j-1` | `|Omega_D|` | fixed pts `N_j(infty)` | max dist | `L_0=2L_j+2` |
|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 30 | 12 | 5 | 12 |
| 5 | 4 | 1,680 | 672 | 20 | 72 |
| 7 | 6 | 151,200 | 60,480 | 59 | 632 |

Selected `N_j(r)` values:

| `j` | `r` | `N_j(r)` | `L_0+2r` |
|---:|---:|---:|---:|
| 5 | 5 | 25 | 82 |
| 5 | 10 | 195 | 92 |
| 5 | 15 | 537 | 102 |
| 5 | 20 | 672 | 112 |
| 7 | 5 | 26 | 642 |
| 7 | 10 | 344 | 652 |
| 7 | 15 | 2,068 | 662 |
| 7 | 20 | 6,178 | 672 |
| 7 | 30 | 20,494 | 692 |
| 7 | 50 | 57,661 | 732 |
| 7 | 59 | 60,480 | 750 |

For sample radii, the script optimises (RB118.1) over all tested `r`.
Natural-log lower bounds (`ln |K_j^alpha cap B_R|` at least) compared
with the exact B31/RB110 commuting-split baselines (`4, 28, 252` splits
at radius `L_0`):

| `j` | `R` | best `r` | cost | `N_j(r)` | `k` | new log bound | old template log | factor |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1,000 | 14 | 100 | 473 | 10 | 46.39 | 17.44 | 2.66 |
| 5 | 10,000 | 18 | 108 | 661 | 92 | 263.59 | 19.41 | 13.6 |
| 5 | 100,000 | 20 | 112 | 672 | 672 | 465.79 | 19.41 | 24.0 |
| 7 | 1,000 | 59 | 750 | 60,480 | 1 | 11.01 | 5.53 | 1.99 |
| 7 | 10,000 | 41 | 714 | 42,214 | 14 | 123.91 | 54.62 | 2.27 |
| 7 | 100,000 | 51 | 734 | 58,537 | 136 | 957.27 | 173.98 | 5.50 |
| 7 | 1,000,000 | 53 | 738 | 59,713 | 1,355 | 6,464.68 | 174.67 | 37.0 |

(At `j=3`, all 12 fixed points are reached at `r=5`, cost 22, giving
log `12 ln 2` vs old `4 ln 2`.)

**Exact `W_5` certificate.** At `j=5`, the RB108 split word
`Y^{32} X Y^{-35} X^{-1} Y^{3}` (length 72) acts on `Omega_5`
(`15,120` points) with block projection identity, single support block
`1260` (fixed by `X_4`, first coordinate in `{3,4}`), and commutes with
`X_5` (exact permutation equality on 15,120 points). A shortest BFS path
of length 20 from `u_0=1260` to a far fixed point `1051` produces a
conjugate word of length `112` with block projection identity, single
support block `1045` (different fixed point), commuting with `X_5`.
All flags pass (`exact_j5_verification.*_ok = true`).

### What this does and does not do for Priority 2 — audit

- It is a **genuine exponential family in the support parameter `k`**:
  for fixed `j=7` and `R` up to about `60,480*750/2 ≈ 2.3e7`, choosing
  `k≈R/750` fixed points gives `C(60,480,k)` distinct commuting
  elements of `K_7^alpha` in `B_R` (log count roughly linear in `R` over
  this vast finite range). It strictly supersedes the RB108/RB111
  template counts and shows that template-subgroup upper bounds cannot
  be promoted to arbitrary `K_j^alpha` without accounting for short
  conjugators.
- It does **not** prove an asymptotic exponential-in-`R` family: at
  each fixed `j` the count saturates at `2^{N_j(infty)}`. To keep a
  positive rate as `R->infty` one must let `j` grow, while the active
  levels satisfy `L_j <= O(R)` (indeed `j <= 4R+4` by RB117.2); the
  associated `1/L_j` decay is consistent with a subexponential/`cR`
  product bound.
- It is **not a counterexample** to the desired product bound
  `sum_j log|K_j^alpha cap B_{2R}| <= cR`; it also gives no lower bound
  on arbitrary `K_j^alpha` elements with non-fixed orbit supports or
  multiple local values per support.

---

## RB119 — Diagonal shell diagnostics (Priority 3)

Reading B29 lamplighter data and using the recorded diameters
(`f` is constant after the diameter), all diagonal pairs
`(R,R+2)=(2n,2n+2)` for `n=5,...,10` are saturated:

| `n` | order `Q_n` | diameter | `R=2n` | `f(R)` | `f(R+2)` | shell ratio |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 256 | 8 | 10 | 28 | 28 | 1 |
| 6 | 512 | 8 | 12 | 32 | 32 | 1 |
| 7 | 1,024 | 10 | 14 | 40 | 40 | 1 |
| 8 | 2,048 | 12 | 16 | 56 | 56 | 1 |
| 9 | 8,192 | 16 | 18 | 128 | 128 | 1 |
| 10 | 16,384 | 16 | 20 | 160 | 160 | 1 |

This fills the missing `n>=8` entries noted in B32 by diameter
saturation; all ratios are 1, i.e. no counterexample to RB53.2. The
known nilpotent/solvable polynomial-growth obstruction remains, and no
new finite-state exponential-growth shell counterexample is constructed.
`D_f(R)=o(R)`, RB53.2, and B-G1 remain open.

---

## Status after B33

| Gate | B33 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer rate | RB118 much larger short commuting `K_j^alpha` lower bounds (60480 fixed-point conjugates at `j=7` length ≤750; log bounds up to 6465 at `R=1e6`); RB117 singleton-mask and `g_j` linear bound | Bound arbitrary `|K_j^alpha cap B_{2R}|` subexponentially or by `cR` with `c<β/2`; RB100 counting obstruction remains |
| B-G2 / kernel fibers | RB117 PROVED first-failure bound `J(w)<=4|w|+4`; kernel girth `g_j>=ceil((j-4)/4)`; law decidability and short-relator stabilization; `D_delta(R)<=8R+5=O(R)`; `D_delta(R)>= (1-o(1))ln(2R)` retained | Prove `g_j>=c^j` (exponential), `D_delta(R)=O(log R)` or `o(R)`; linear bound is far below the `e^j` prime-power caps |
| B-G1 / diagonal shell | Lamplighter `Q_5..Q_10` diagonal table completed, all ratio 1; B32 class increment `Theta(sqrt R)` still `o(R)` | Prove `D_f(R)=o(R)`, RB53.2, or construct finite-state exponential shell counterexample |
| B-G3 / centralizer control | RB118 fixed-point conjugacy mechanism; no uniform moving centralizer/addressing control | Uniform moving centralizer/addressing/residual-loss control |
| T / F8 | No closure; all structural results local to the alternating tower | Same open gates |

**Audit conclusion.** The only heavy-looking BFS is on `Omega_6` (151,200
vertices, ~2 s in Python/numpy) and exact permutation checks in `W_5`
(15,120 points); `routeB33_first_failure_bound.py` runs in <3 s and the
others in <1 s, single-threaded. No shared docs were edited. RB117 and
RB118's mechanism are proved; the finite checks are exact certificates;
RB119 and the BFS tables are diagnostics.

---

## Adversarial audit and limitations

1. **RB117 gives only linear `g_j >= ceil((j-4)/4)`.** It does **not**
   prove `g_j>=c^j`, does not close B-G2, and is far weaker than the
   known small values `g_4,g_5,g_6>20` and the prime-power upper caps
   `g_j<=L_j ~ e^j`. Its value is structural: it gives the first
   all-level lower bound, law decidability, and `D_delta(R)=O(R)` upper.
   The constant `1/4` is not optimized; a more careful stability
   threshold/combinatorial refinement could improve constants but not
   the exponential gap.
2. **Stability lemma threshold and proof scope.** The proof uses
   infinite models `P_odd,P_even` and bounded trajectories; `m>2l+4` is a
   sufficient uniform threshold. The computational check covers all
   reduced local words length `<=6` and moduli `5..34`; it is a
   certificate for that range, not a substitute for the proof. The
   statement compares identity and membership of images of `0,1` in
   `{0,1}` (not equality of raw residues near `m-1`, which is not
   parity-stable).
3. **`m(d)` proof indexing and edge cases.** Mask chains `S_i` include
   both `X` (zero-prefix twist) and `X^{-1}` (one-prefix twist); each
   twist condition is nested, so their union is decreasing. Strict
   decrease at coordinate `j` produces a prefix with exact last target
   depth `j-2` toward `0` or `1`; `m(0)=0` for the empty cross-target
   word handles `j=2`. Base cases `d=0,1` are trivial. The BFS table is
   on a 14-coordinate truncation and radius 28; it confirms the lower
   bound and shows the exact values are nonmonotone, so no monotonicity
   or asymptotic extrapolation is claimed.
4. **First-failure theorem uses `J>=9` and the untouched mask `empty`.**
   For `J>=9` and `J>4L+4`, `|Omega_{J-3}|>=|Omega_6|=151200>L`, so the
   complement of the hit blocks is nonempty at all three relevant
   levels; small `J<=8` satisfy `J<=4L+4` for `L>=1`. The refinement
   step produces a prefix-difference word `q` of length `<=2L-2`
   (unreduced `P_uP_t^{-1}`, hence reduced length at most that). The
   theorem covers non-law reduced words; universal laws are excluded by
   definition and are decidable at level `4L+4`.
5. **Consequence `D_delta(R)<=8R+5` is not `o(R)`.** By RB105, a linear
   upper on `D_delta` gives only the trivial `O(R^2)` product bound and
   does not establish `γ<β/2`. No claim is made about `D_f(R)` or
   RB53.2 from this bound.
6. **Short-relator persistence relies on B32's `W_3` enumeration.** Our
   script verifies the B32 JSON flags rather than re-running the
   radius-9 collision enumeration from scratch. The mathematical
   deduction `Rel(W_j) subset Rel(W_3)` and the persistence of the 18
   laws is proved; the exhaustiveness of the 18 length-18 relators of
   `W_3` is the B32 computational certificate.
7. **Singleton-mask obstruction is at trivial levels, not failure
   levels.** For `w=1` in `W_J`, every mask at level `J` has size `>=2`.
   At the first failure level `J+1`, the refined partition may have
   singleton masks (indeed `X^3` at level `2` has singleton masks). The
   lemma is used only in structural discussion and the proof audit; it
   is not by itself an upper count.
8. **RB118 seed split at `j=7` is cited, not re-verified in `W_7`.**
   `W_7` has degree 1,663,200; we did not construct its permutations.
   The seed's existence/nonidentity follows from RB108/RB110 (proved;
   `j=7` exact orbit counts verified in B31 on `W_6`), while the BFS
   `N_j(r)` is exact on `Omega_6` (151,200 points). At `j=5` the full
   split and a conjugate are verified exactly on all 15,120 points of
   `W_5`. The algebraic conjugation lemma itself is proved for all `j`.
9. **The `j=7` lower bound at `R=1000` uses `r=59` because a single
   conjugate at distance 59 costs 750<1000; at larger `R` the optimal
   `r` is smaller (cost ~714-738). The `k` in the binomial table is
   capped at `N_j(r)`; saturation and the conservative `2^(N-1)` branch
   for `k>=N/2` are accounted for in the JSON table.**
10. **RB118 does not refute the product-bound goal.** The constructed
    families saturate at fixed level; the active-level count is bounded
    by `4R+4` (RB117), and no asymptotic `exp(cR)` lower bound with
    fixed `c>0` follows. No upper bound for arbitrary `K_j^alpha` is
    proved.
11. **Diagonal-shell diagnostic uses diameter saturation.** The B29
    json stores `f_ball_r` only up to radius 16; for `n=8,9,10` the
    diagonal radii exceed 16 and we read them using the recorded
    diameter `dmax` (after which the ball is the whole finite group).
    This is a saturation inference from the recorded diameters, not new
    BFS data; it supplies no counterexample.
12. **Reproducibility.**
    ```
    nice -n 10 python3 scripts/routeB33_first_failure_bound.py
    nice -n 10 python3 scripts/routeB33_conjugate_family.py
    nice -n 10 python3 scripts/routeB33_shell.py
    nice -n 10 python3 scripts/routeB33_audit.py
    ```
    `output/routeB33_audit.json` has `all_checks_ok: true` (16 checks
    pass), including stability pairs, exact-depth lower bound, singleton
    obstruction, zero short laws length `<=6`, `r_0` trivial through
    level 76, B32 certificate flags, conjugate fixed counts, exact `W_5`
    seed/conjugate checks, and lamplighter saturation.
