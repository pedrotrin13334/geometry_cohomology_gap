# Route A6 report: effective L1', T_*(r,S,d), regular-action extremals,
# and elementary counting versus restricted Burnside (2026-12-17)

Scope: attack Route A open gate **A-O5** (effective `L1'` / quantitative
restricted Burnside / type lower bounds `T_*(r,S,d)`) and the request
for analytic bounds on cycle types and derived length in finite solvable
groups of bounded rank and prime support.  This extends Route A4
(p-group case) to general prime support `S`, makes the regular-action
extrema and the sharp form of `L1'` explicit, computes exact small
`T_*` cases, and separates what elementary counting can and cannot
replace in the automaton setting.

Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**.  No shared docs were edited.

New files:
- `scripts/routeA6_tables.py` -> `output/routeA6_tables.json`
- `scripts/routeA6_group_audit.py` -> `output/routeA6_group_audit.json`
- this report.

---

## 0. Findings in brief

1. **RA29 (PROVED):** for every finite group `H`, the minimum number of
   cycle types over all faithful permutation actions is exactly the
   number `o(H)` of distinct element orders, attained by the regular
   action.  Hence `L1'` over arbitrary faithful actions is *exactly* an
   element-order lower bound `o(H) >= f(ell(H))`.
2. **RA30 (PROVED):** `o(H)=2` iff `H` is a finite `p`-group of prime
   exponent `p`.  This gives the exact regular-action extremals
   `C_p` (ell 1, tau 2), order-`p^3` Heisenberg for odd `p`
   (ell 2, tau 2), `C_{p^a}` (ell 1, tau `a+1`), and `D_8`
   (`p=2`, ell 2, tau 3).  Any correct `L1'` must respect these values.
3. **RA31 (PROVED):** if a finite group has at most `T` element orders,
   then `Omega(exp H) <= T-1` (total prime factors with multiplicity).
   Thus the exponent lies in the much smaller set
   `Omega_S(T)={m S-smooth: Omega(m)<=T-1}`, not merely in RA7's
   `E_S(T)`.  For multi-prime `S` this is an exponential-size
   improvement; `T_*` is redefined from `M_{r,S}(T)=max_{m in Omega_S(T)}|R(r,m)|`.
4. **RA32 (PROVED):** for finite `p`-groups the RA21 lower bound
   `|P| >= p^{2^{ell-1}}` combined with the Route A4 Frattini bound
   `|P| >= p^{2 ell-1}` sharpens `T_*(r,p,d)`.  At `T=2` the allowed
   derived length drops, for example, from `4` to `2` for
   `(p,r)=(3,2)`, from `11` to `3` for `(3,3)`, and from `2` to `1`
   for `(2,2)` (all PROVED from exact `R(r,2),R(r,3)`).
5. **RA33/RA34 (PROVED):** explicit effective order bounds for finite
   metabelian groups (module argument) and for solvable groups of fixed
   derived length `d` (Schreier recursion).  Both are elementary and use
   no restricted Burnside, but the fixed-`d` recursion is a tower in `d`
   and cannot be inverted uniformly in `d`; this is exactly the
   restricted-Burnside obstruction.
6. **Census / COMPUTATIONAL:** among all solvable groups of order
   `<=200`, the minimum element-order counts for derived lengths
   `1,2,3,4` are `2,2,4,5`; in selected larger orders we found
   `o=6` at derived length `5` (order 432) and `o=8` at length `6`
   (order 1296).  All extremal examples have rank `2` and primes
   `{2,3}`.  This shows low-order-count high-derived-length groups are
   common and makes an `exp(c ell^2)` bound for all fixed-rank actions
   suspect; no asymptotic counterexample family is proved (GOAL).
7. **RA35 (PROVED):** in the `p`-group level-quotient case with a
   linear-radius Cover `R_n=O(n)`, RA21 plus the Cover order bound
   already gives `ell(G_n)=O(log n)`.  Under `D'-NF` this excludes
   non-solvable non-virtually-free towers **without using type-poorness
   or `p`-L1' at all**.  Thus `p`-`L1'` is unnecessary on the
   linear-Cover branch; the branch-group (nonlinear Cover) and
   multi-prime branches still need Step-1 or `L1'`/restricted Burnside.

---

## 1. Correct `L1'` and the regular-action obstruction

### Lemma RA29 (sharp regular-action reduction) — PROVED

Let `H` be a finite group acting faithfully on a finite set `X`.
Let `tau(H,X)` be the number of cycle types realized and
`o(H)=|{ord(h): h in H}|`.  Then
\[
o(H)\ \le\ \tau(H,X),
\]
and the regular action on `X=H` attains equality:
\[
\min_{X\ \text{faithful}}\ \tau(H,X)\ =\ \tau(H,\mathrm{reg})\ =\ o(H).
\]

Proof.  In a faithful action the permutation order of `h` equals
`ord(h)`, and it is the lcm of the cycle lengths in the cycle type of
`h`.  Different element orders therefore give different cycle types,
proving `o(H)<=tau(H,X)`.  In the regular action, an element of order
`n` decomposes `H` into `|H|/n` free cycles of length `n`; hence its
cycle type is determined by `n` alone, and distinct orders have
distinct types.  Thus `tau(H,reg)=o(H)`.  QED.

Consequences:

1. For any class `C` of finite groups and `d>=1`, the sharp universal
   lower bound over **all faithful actions** is
   \[
   \tau_*(C,d)=\min\{\tau(H,X): H\in C,\ \ell(H)\ge d,\ X
   \text{ faithful}\}
   =\min\{o(H): H\in C,\ \ell(H)\ge d\}.
   \]
   In particular, for
   `C(r,S)={H: d(H)<=r, primes(|H|) subset S}`,
   the sharp function is `O_*(r,S,d)=min\{o(H): H in C(r,S), ell(H)>=d\}`.
2. `L1'` ("every faithful action has `tau >= f(ell)`") is therefore
   **equivalent** to the element-order statement
   `o(H) >= f(ell(H))` on the same class.  The regular action is the
   worst case, not an exception to be removed.
3. This explains precisely why unqualified `L1` is false: regular
   actions of exponent-`p` groups have only two cycle types while the
   group can have large order/rank.  For the fixed-rank fixed-prime
   setting, bounded-exponent collapse (RA6/RA7/RA8) still rules out an
   infinite tower, but the quantitative rate is entirely controlled by
   how many distinct element orders are forced by derived length.

### Lemma RA30 (exact low-order-count extrema) — PROVED

1. `o(H)=2` iff `H` is a finite `p`-group of exponent `p` for some
   prime `p` (including abelian and nonabelian such groups).
2. Exact regular-action extrema:
   - `C_p`: `ell=1`, `tau=o=2`, rank 1.
   - `C_{p^a}`: `ell=1`, `tau=o=a+1`, rank 1 (so `tau` grows while
     `ell` stays fixed).
   - elementary abelian `C_p^r`: `ell=1`, `tau=o=2`, rank `r`.
   - nonabelian order-`p^3` Heisenberg group for odd `p`: `ell=2`,
     `tau=o=2`, rank 2 (verified for `p=3` and `p=5`:
     `SmallGroup(27,3)`, `SmallGroup(125,3)`).
   - `D_8` (`p=2`, exp 4): `ell=2`, element orders `{1,2,4}`,
     `tau=o=3`, rank 2.
   - `S_4`: `ell=3`, element orders `{1,2,3,4}`, `o=4`, rank 2.
3. For `p=2`, exponent-2 groups are abelian, so no group with `o=2`
   has `ell>=2`; the minimum for `ell>=2` is `3` (`D_8`).
4. For `p=3`, every exponent-3 group has nilpotency class `<=3`
   (classical free Burnside exponent-3 theorem), and RA21's inclusion
   `P^{(2)} <= gamma_4(P)=1` gives `ell<=2`.  Hence no exponent-3
   group has `o=2` and `ell>=3`.

Proof.  (1) If `o(H)=2`, there is a unique nonidentity order `n`.
For any element of order `n` and each divisor `d|n`, a power has
order `d`; hence `n` has no nontrivial proper divisor, so `n=p` is
prime.  All nonidentity elements have order `p`, proving `H` is a
`p`-group of exponent `p`; the converse is immediate.  (2) follows
from RA29 and direct order computation; the `p=3` class bound is the
Levi--van der Waerden theorem, and the class-3 to derived-length
claim follows from `H^{(2)}<=gamma_4=1`.  (3) Elementary: `x^2=1`
for all `x` implies `(xy)^2=1 => xy=(xy)^{-1}=y^{-1}x^{-1}=yx`.  QED.

Audit note.  The existence of exponent-`p` groups of derived length
`>=3` for larger `p` (and hence more `o=2` extrema) is exactly a
restricted-Burnside question; `o=2` alone cannot be used to force
`ell<=2` without a class/rank input.  The bounds in RA30 are sharp
only in the stated small cases.

### Correct statements of `L1'`

Two domains must be kept separate (as in Route A4):

- **`L1'-all(r,S)` (finite-group, all faithful actions):**
  `o(H) >= f_{r,S}(ell(H))` for all `H in C(r,S)`, equivalently
  `tau(H,X)>=f_{r,S}(ell(H))` for every faithful action.  By RA29 this
  is the exact condition used by RA7/RA10.1/RA11.  It is TRUE
  qualitatively with `f_{r,S}(d)->infinity` (RA7/RA8/restricted
  Burnside), and its sharp value is `O_*(r,S,d)`.  The requested
  quantitative `exp(c d^2)` is false without fixed `(r,S)` (A4's
  `W_n`, restated below); with fixed `(r,S)` it is equivalent to an
  effective restricted-Burnside derived-length bound (Section 3).
- **`L1'-auto` (automaton level actions):** only the compatible level
  actions `G_n` need satisfy the bound.  This can be strictly weaker
  than `L1'-all`, because regular actions need not arise compatibly
  from a fixed finite-state automaton.  Proving a bound here is the
  meaningful remaining Route A target, but finite-group reductions
  only give `L1'-all` unless compatibility is used.

---

## 2. Finite-group bounds: exponent refinement, p-groups, metabelian,
## fixed derived length

### Lemma RA31 (Omega-refined exponent bound) — PROVED

Let `H` be a finite group, `O(H)` its set of realized element orders,
and `o(H)<=T`.  Write `e_p=v_p(exp H)=max_{n in O(H)} v_p(n)`.  Then
\[
o(H)\ \ge\ 1+\sum_{p\mid |H|} e_p\ =\ 1+\Omega(\operatorname{exp} H),
\]
so
\[
\Omega(\operatorname{exp} H)\ \le\ T-1,\qquad
\operatorname{exp} H \in \Omega_S(T):=\{\,m\ S\text{-smooth}:
\Omega(m)\le T-1\,\}.
\]
Consequently, if `H` is generated by at most `r` elements with prime
support in `S`,
\[
|H|\ \le\ M_{r,S}(T):=\max_{m\in\Omega_S(T)}|R(r,m)|,
\qquad
\ell(H)\ \le\ \left\lfloor\log_2 M_{r,S}(T)\right\rfloor .
\]
Define
\[
T_*^{\Omega}(r,S,d):=\min\{\,T\ge1: M_{r,S}(T)\ge 2^d\,\}.
\]
Then every finite group `H in C(r,S)` of derived length `>=d` has, in
every faithful action,
\[
\tau(H,X)\ \ge\ T_*^{\Omega}(r,S,d).
\]

Proof.  For each prime `p` choose `n_p in O(H)` with
`v_p(n_p)=e_p`.  If `g` has order `n_p`, then
`g^{n_p/p^{e_p}}` has order `p^{e_p}`, and its powers realize
`p,p^2,...,p^{e_p}`.  These elements are distinct across primes and
distinct from `1`, giving the displayed count.  The order bound is
then restricted Burnside applied to `exp(H)` itself, and the final
lower bound follows because `ell(H)>=d` implies `|H|>=2^d`.  QED.

Comparison with RA7.  RA7 proved `exp(H) | E_S(T)` where `E_S(T)` is
the lcm of all `S`-smooth `n` with `tau(n)<=T`; for multi-prime `S`
that lcm combines prime powers that cannot occur together in one
group's order set.  Example `S={2,3}`, `T=2`: RA7 gives
`E_S(2)=6` (hence needs `R(r,6)`), while RA31 gives
`Omega_S(2)={1,2,3}` and `exp(H)=p in {2,3}`.  At `T=3`:
`E_S(3)=36` (`Omega=4`), while `Omega_S(3)` has max numeric
`9` and only `{1,2,3,4,6,9}`.  Exact tables for
`S={2},{3},{2,3},{2,3,5}` and `T<=8` are in
`output/routeA6_tables.json` under `E_vs_Omega_tables`.

Limitation.  `M_{r,S}(T)` still uses the restricted-Burnside orders
`|R(r,m)|`; RA31 sharpens the *set of exponents that must be
considered*, not their non-effectivity.  For `r=1`, `R(1,m)=C_m` so
the table is fully explicit; for `r>=2` exact values are known only
for small exponents (`m=2,3` below).

### Lemma RA32 (p-group RA21/Frattini sharpening) — PROVED

Let `P` be a finite `p`-group of order `p^m` and derived length
`ell(P)=d`.  Then
\[
m\ \ge\ \max\bigl(2d-1,\ 2^{d-1}\bigr),
\qquad\text{so}\qquad
|P|\ \ge\ p^{\max(2d-1,\,2^{d-1})}.
\]
Proof.  `m>=2^{d-1}` is RA21 (`P^{(k)}<=gamma_{2^k}(P)`, and a
nontrivial lower-central factor needs at least one `p`);
`m>=2d-1` is Route A4 Lemma A4-2 (nonabelian `p`-group needs Frattini
rank `>=2`, and `P'<=Phi(P)`).  Taking the maximum gives the claim.  QED.

Consequently, if `tau(P,X)<=T`, then `exp(P)|p^{T-1}` and
`|P|<=|R(r,p^{T-1})|`, so
\[
\ell(P)\ \le\ d_{r,p}(T)
\]
where `d_{r,p}(T)` is the largest `d` with
\[
\max(2d-1,2^{d-1})\ \le\ \log_p|R(r,p^{T-1})|.
\]
In particular, defining
\[
T_*^{p,\mathrm{comb}}(r,p,d):=
\min\{\,T\ge1:\log_p|R(r,p^{T-1})|\ge\max(2d-1,2^{d-1})\,\},
\]
we have `tau(P,X)>=T_*^{p,comb}(r,p,ell(P))`.  This is at least as
strong as both the Route A4 T_* (`|R|>=2^d`) and the pure-RA21
version (`log_p|R|>=2^{d-1}`); for `d>=4` RA21 dominates the Frattini
bound, while at `d=3` the Frattini bound is slightly stronger
(`2d-1=5>4=2^{d-1}`).

Exact `T=2` comparison (PROVED from `R(r,2)=C_2^r` and the
Levi--van der Waerden order `R(r,3)=3^{r+C(r,2)+C(r,3)}`):

| p | r | `log_p|R(r,p)|` | max d, order bound `|R|>=2^d` | max d, RA21 | max d, Frattini | max d, combined |
|---|---|---|---|---|---|---|
| 2 | 2 | 2 | 2 | 2 | 1 | 1 |
| 2 | 3 | 3 | 3 | 2 | 2 | 2 |
| 2 | 4 | 4 | 4 | 3 | 2 | 2 |
| 2 | 5 | 5 | 5 | 3 | 3 | 3 |
| 3 | 2 | 3 | 4 | 2 | 2 | 2 |
| 3 | 3 | 7 | 11 | 3 | 4 | 3 |
| 3 | 4 | 14 | 19 | 4 | 7 | 4 |
| 3 | 5 | 25 | 19 | 5 | 13 | 5 |

For `(p,r)=(2,2)`, the combined bound says a `T=2` group (exponent
2) has `ell<=1`, exactly right; for `(3,2)`, `T=2` gives `ell<=2`,
also exact (order-27 Heisenberg attains it).  For larger `r` the
order bound still overestimates because `R(r,3)` has class 3 and
hence derived length `<=2` for all `r`; this shows why derived-length
information, not just order, is needed beyond small `r`.

Audit.  The RA21 input proof is `H^{(k)}<=gamma_{2^k}` and
`|P|>=p^{class}`, both proved in Route A3.  The Route A4 Frattini
bound is quoted but not needed for the asymptotic strength.  No
implicit effectivity of `R(r,p^a)` is claimed.

### Lemma RA33 (explicit metabelian order bound) — PROVED

Let `H` be finite metabelian (derived length `<=2`), generated by `r`
elements, with `exp(H)|m`.  Then
\[
|H|\ \le\ m^{\,r+\binom r2 m^r}.
\]
More precisely, with `q=|H/H'|<=m^r`,
\[
|H|\ \le\ q\,m^{\binom r2 q}.
\]

Proof.  `H/H'` is abelian, generated by `r` images of exponent
dividing `m`, so `q<=m^r`.  If `x_1,...,x_r` generate `H`, then
`H'` is normally generated by the `C(r,2)` commutators `[x_i,x_j]`.
Since `H'` is abelian, conjugation by `H` on `H'` factors through
`H/H'`, so the orbit of each commutator has size at most `q`.
Thus `H'` is an abelian group generated by at most `C(r,2)q`
elements, each of order dividing `m`, whence
`|H'|<=m^{C(r,2)q}`.  Multiply by `q`.  QED.

This makes the `d<=2` universe fully effective from the exponent
alone (no restricted Burnside).  With RA31, if `tau(H,X)<=T` then
`m=exp(H) in Omega_S(T)` and the bound is explicit.  It does not give
a growing-`d` rate because derived length is capped at 2.

### Lemma RA34 (explicit solvable bound for fixed derived length) — PROVED

Let `H` be finite solvable of derived length `<=d`, generated by at
most `r` elements, with `exp(H)|m`.  Define
\[
s_0=r,\qquad s_{i+1}=s_i\,m^{s_i}\quad(0\le i<d),
\]
and
\[
B_d(r,m):=m^{\,\sum_{i=0}^{d-1}s_i}.
\]
Then `|H|<=B_d(r,m)`.

Proof.  Write `H^{(i)}` for the derived series and suppose
`H^{(i)}` is generated by `s_i` elements.  Then
`A_i=H^{(i)}/H^{(i+1)}` is abelian generated by `s_i` images of
exponent dividing `m`, so `q_i=|A_i|<=m^{s_i}`.  The subgroup
`H^{(i+1)}` has index `q_i` in `H^{(i)}`; Schreier's lemma gives a
generating set of size at most `q_i s_i <= s_i m^{s_i}=s_{i+1}`.
Finally `|H|=prod_{i=0}^{d-1}q_i <= m^{sum s_i}` since
`H^{(d)}=1`.  QED.

Audit / limitation.  `B_d` is a tower in `d` (already `s_1=r m^r`,
`s_2=s_1 m^{s_1}`, ...).  It is effective for **fixed** `d,r,m`,
but it cannot close A-O5 uniformly: plugging the trivial lower bound
`|H|>=2^d` into `2^d<=B_d(r,E_S(T))` yields no restriction on `T`
for large `d`.  Any bound uniform in `d` from exponent and rank is a
restricted-Burnside statement (Zelmanov non-effective in general).
This is the precise obstruction to replacing restricted Burnside by
elementary counting in the arbitrary finite-solvable-group universe.

---

## 3. Can `tau >= exp(c ell^2)` (or a weaker rate) be proved?

### Unbounded rank/S: no

Route A4 already proves (and our wreath checks reproduce) that
`W_n`, the Sylow `p`-subgroup of `S_{p^n}`, has:
- rank `n`, order `p^{(p^n-1)/(p-1)}`, derived length `n`;
- element orders `1,p,...,p^n`, so regular action has `n+1` cycle
  types;
- natural level action on `p^n` points has `b_p(p^n)` cycle types
  with `log tau = Theta(n^2)`.
Thus:
- over all finite `p`-groups (unbounded rank), `tau >= exp(c ell^2)`
  is FALSE for the regular action (`tau=ell+1`), and even
  `tau >= ell^{1+delta}` fails;
- the same group in its natural action has `exp(Theta(ell^2))`, showing
  the action/domain distinction is essential;
- fixed rank is unavoidable.

COMPUTATIONAL check (`output/routeA6_group_audit.json`,
`wreath_product_checks`): `(p,n)=(2,1..3),(3,1..2)` verify rank `n`,
derived length `n`, exponent `p^n`, element orders
`1,p,...,p^n`; Route A4 additionally verified `tau(W_n)=b_p(p^n)` to
`n=4` (p=2) and `n=2` (p=3).

### Fixed `r,S`, all faithful actions: controlled by restricted Burnside

By RA31/RA32, for `S={p}`:
- `tau(P,X)<=T` forces `exp(P)|p^{T-1}` and
  `ell(P)<=d_{r,p}(T)` with
  `max(2d-1,2^{d-1}) <= log_p|R(r,p^{T-1})|`.
- `L1'-all` with rate `tau>=exp(c ell^2)` is therefore equivalent to
  an effective upper bound (schematically)
  \[
  d_{r,p}(T)=O(\sqrt{T})\quad\Longleftrightarrow\quad
  \ell(R(r,p^a))\le O(\sqrt{\log a})
  \]
  (Route A4's reformulation, now sharpened by the `2d-1`/`2^{d-1}`
  order lower bound: at small `a` it can force a smaller derived
  length, e.g. `R(2,2)` has `ell=1`).
- For multi-prime `S`, the analogous sufficient condition is
  \[
  \max_{m\in\Omega_S(T)}\ell(\text{all }r\text{-generated groups of
  exponent dividing }m)\ = O(\sqrt{\log T}).
  \]
  No such effective bound is known; restricted Burnside supplies only
  existence of `R(r,m)`.

No unconditional `exp(c ell^2)` or even polynomial-in-`ell` lower
bound is proved here for fixed `(r,S)`.  The elementary RA29/RA31
lower bound is only `2` (and `1+Omega(exp)<=o`), because the census
below gives many low-`o` high-`ell` groups.  For p-groups the
quantitative content is exactly the effective restricted-Burnside
derived-length rate; for multi-prime the same is true a fortiori.

### Low-order-count extremal census (COMPUTATIONAL)

GAP SmallGroups audits (`output/routeA6_group_audit.json`):

| ell | min o recorded | order | id | rank | exp | primes | derived series | scope |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 2 | 1 | 1 | 2 | {2} | 2,1 | all order<=200 |
| 2 | 2 | 27 | 3 | 2 | 3 | {3} | 27,3,1 | all order<=200 |
| 2 | 3 | 8 | 3 | 2 | 4 | {2} | 8,2,1 | all order<=200 |
| 3 | 4 | 24 | 12 | 2 | 12 | {2,3} | 24,12,4,1 | all order<=200 |
| 4 | 5 | 192 | 1491 | 2 | 12 | {2,3} | 192,96,32,2,1 | all order<=200 |
| 5 | 6 | 432 | 734 | 2 | 24 | {2,3} | 432,216,72,18,9,1 | selected orders |
| 6 | 8 | 1296 | 2891 | 2 | 72 | {2,3} | 1296,648,216,54,27,3,1 | selected orders |

Exact element orders:
- `SmallGroup(192,1491)`: `{1,2,3,4,6}`, `exp=12`, `o=5`;
- `SmallGroup(432,734)`: `{1,2,3,4,6,8}`, `exp=24`, `o=6`;
- `SmallGroup(1296,2891)`: `{1,2,3,4,6,8,9,12}`, `exp=72`, `o=8`.

All have rank 2.  For the last three, `Omega(exp)=3,4,5`
respectively, matching `ell-1`, and RA31's lower bound
`1+Omega(exp)` is `4,5,6 <= o=5,6,8`.  The selected-order scans cover
the listed orders in `output/routeA6_group_audit.json`; only the
order-`<=200` block is exhaustive.  In particular, a group with
`o=3` and `ell=4` at an unscanned larger order is not excluded by the
census.

Interpretation / GOAL.  These examples do not prove an asymptotic
counterexample to `L1'-all`, but they show:
- fixed `r=2`, fixed `S={2,3}` already admits derived length 6 with
  only 8 element orders;
- any proposed `exp(c ell^2)` bound with moderate `c` is violated at
  these finite points unless `c` is tiny, and linear/polynomial
  growth of `O_*(2,{2,3},d)` is consistent with the data;
- constructing an infinite rank-2 `{2,3}` family with `o(H_d)<=poly(d)`
  (or proving `o` must grow exponentially) is an explicit open GOAL.
  Any solution would decide the finite-group rate `L1'-all` and hence
  A-O5 for the all-actions version.

---

## 4. Exact small `T_*(r,S,d)` and comparison with finite groups

We use three notions:

- `T_*^{\Omega}(r,S,d)=min{T: M_{r,S}(T)>=2^d}` from RA31 (order-based
  restricted-Burnside threshold).
- `T_*^{p,comb}(r,p,d)` from RA32 (p-group derived-length sharpened
  threshold).
- Sharp actual `O_*(r,S,d)=min{o(H): H in C(r,S), ell(H)>=d}` from
  RA29, which is the optimal constant over all faithful actions.

### Exact `r=1` (PROVED)

`R(1,m)=C_m`, so `M_{1,S}(T)=max_{m in Omega_S(T)}m = (max S)^{T-1}`.
Hence `T_*^{\Omega}(1,S,d)=min\{T: (max S)^{T-1}>=2^d\}` exactly.
For `S={2,3}` this gives
`d=1..10: T_*=2,3,3,4,5,5,6,7,7,8`; RA7's `E_S`-based threshold gives
`2,2,3,3,3,4,4,5,...` (larger `E` yields smaller `T`, but is weaker).
No 1-generated group has derived length `>=2`, so the `d>=2` entries
are threshold-definition values only, not realized extremals.

### Exact `T=2` thresholds for `r>=2` (PROVED for S subset {2,3})

At `T=2`, `Omega_S(2)={1,p:p in S}`; when `S subset {2,3}`, both
`R(r,2)` and `R(r,3)` are known exactly:
\[
|R(r,2)|=2^r,\qquad
|R(r,3)|=3^{\,r+\binom r2+\binom r3}.
\]
Thus `M_{r,S}(2)=max(2^r, 3^{r+C(r,2)+C(r,3)})` (when `3 in S`; or
`2^r` when `S={2}`).  Results (`output/routeA6_tables.json`):
- `S={2,3}`:
  - `r=2`: `M=27`, so `T_*^{\Omega}=2` for `d<=4`, and `>=3` for
    `d>=5`; exact `>=3` values require `R(2,4),R(2,6),R(2,9)`.
  - `r=3`: `M=3^7=2187`, `T_*=2` for `d<=11`, `>=3` for `d>=12`.
  - `r=4`: `M=3^{14}=4,782,969`, `T_*=2` for `d<=22`, `>=3` for
    `d>=23`.
- `S={2}`: `r=2` gives `M=4`, so `T_*^{\Omega}=2` for `d<=2`,
  `>=3` for `d>=3`.
- `S={3}`: `r=2` gives `M=27`, `T_*=2` for `d<=4`, `>=3` for `d>=5`.

All `T>=3` exact values require unknown restricted-Burnside orders
(`R(r,4),R(r,6),R(r,9),...`) and remain GOAL.

### `T_*^{p,comb}` at `T=2` (PROVED)

From the Lemma RA32 table:
- `(2,2)`: `T=2` allows `ell<=1`, so `d>=2` forces `T_*^{p,comb}>=3`;
  `D_8` has `o=3, ell=2`, hence the sharp actual value
  `O_*(2,{2},2)=3` and `T_*^{p,comb}(2,2,2)=3` (the condition at
  `T=3` is met because `D_8` has exponent 4 and embeds in `R(2,4)`).
  Compare `T_*^{\Omega}=2`, which was too weak.
- `(3,2)`: `T=2` allows `ell<=2` and order-27 Heisenberg attains it;
  `T_*^{p,comb}=2=O_*(2,{3},2)`.
- `(3,3)`: order bound gave `d<=11` at `T=2`, but class-3 exponent-3
  groups have `ell<=2` for all ranks; `T_*^{p,comb}` plus the
  classical class bound gives max `ell=2`, a dramatic correction.
- `(2,3)`: `T_*^{p,comb}` allows `ell<=2` at `T=2`, while actual
  exponent-2 groups are abelian (`ell=1`); order-based bounds still
  overestimate because they do not use the identity `x^2=1` beyond
  order.

### Comparison with recorded finite groups for `r=2, S={2,3}`

| d | recorded min o (scope) | `T_*^{\Omega}(2,{2,3},d)` | p/combined lower bound | comment |
|---|---|---|---|---|
| 1 | 2 (exhaustive <=200) | 2 | 2 | matches |
| 2 | 2 (exhaustive <=200) | 2 | 2 | order-27 Heisenberg exact |
| 3 | 4 (exhaustive <=200) | 2 | >=3 | order bound too weak; no o=2/3 found |
| 4 | 5 (exhaustive <=200) | 2 | >=3 | gap 2 vs 5 |
| 5 | 6 (selected) | >=3 | >=3 | exact unknown |
| 6 | 8 (selected) | >=3 | >=3 | exact unknown |

The table illustrates both the strength and the remaining gaps:
RA31 at `T=2` only uses `|R(2,3)|=27` and cannot see that its derived
length is 2; RA32's p-group bound repairs this at `T=2`, but at
`T>=3` the exponents are `4,6,9` and no exact derived-length data for
`R(2,m)` is available.  The census minimum `o=4,5,6,8` is far above
the current proven lower bounds `3` at `d=3,4` and unknown at `d>=5`.

---

## 5. Can effective restricted Burnside be replaced by elementary
## counting in the automaton setting?

### 5.1 What works: p-group level towers with linear Cover (RA35) — PROVED

Let `G` be a finite-state automaton group with `r` states whose level
quotients `G_n` are all `p`-groups for one fixed prime `p`.
Suppose a linear-radius Cover holds:
`pi_n(B_{R_n}(G))=G_n` with `R_n<=C n` for all large `n`.
Then RA17 gives
\[
|G_n|\ \le\ |B_{R_n}(G)|\ \le\ (2r+1)^{R_n}\ \le\ (2r+1)^{Cn},
\]
so `log_p|G_n|=O(n)`.  RA21 then gives
\[
\ell(G_n)\ \le\ 1+\left\lfloor\log_2\log_p|G_n|\right\rfloor
=O(\log n)=o(\sqrt n).
\]
Consequently:

- **Theorem (PROVED):** in the p-group-level-quotient case, linear
  Cover + `D'-NF` (non-virtually-free non-solvable implies
  `ell(G_n)>=c sqrt n` infinitely often) implies `G` is virtually free
  or solvable; if `G` has exponential word growth, RA4 gives
  exponential conjugacy growth.  **No type-poorness, no `L1'`, and no
  restricted Burnside is used.**
- Scope/audit: `p`-group level quotients include the binary tree
  (`p=2`, every `G_n<=Aut(T_2^n)` is a 2-group) and any ternary
  automaton with all quotients 3-groups.  Virtually free Bellaterra
  (`log_2|G_n|=3n-5`) is exempt from `D'-NF`.  Branch `p`-groups with
  branch-kernel growth fail linear Cover by RA18, so this theorem does
  not touch the hard Grigorchuk/GS3 branch case; they remain under
  Step-1/O1/O2.
- This upgrades Route A4's conditional theorem A4-11: in the
  linear-Cover p-group case, the hypothesis `p-L1'` can be removed.

### 5.2 What fails: general solvable level groups

For fixed alphabet `d` and general (non-`p`-group) level groups, the
elementary bounds available are:

- `G_n<=Aut(T_n)` gives `log|G_n|=O(d^n)` (exponential in `n`);
- RA22 gives `ell(G_n)<=n M_d` (linear in `n`);
- under linear Cover, RA17 gives `log|G_n|=O(n)`, and the trivial
  derived-series bound gives `ell(G_n)<=log_2|G_n|=O(n)`.
None is `o(sqrt n)`.  For metabelian level groups RA33 gives an
explicit bound, but derived length is capped at 2.  For fixed derived
length `d`, RA34 is explicit but a tower in `d`; inverting it is
useless as noted.

Thus elementary counting does **not** replace `L1'`/restricted
Burnside for multi-prime solvable level actions: one needs a
type-count lower bound `tau(G_n) >= f(ell_n)` with
`f(d) >> exp(O(n))` when `d` is at the `D'-NF` scale `sqrt n`, or an
effective derived-length bound from exponent/rank.  The only apparent
elementary route is to prove a strong lower bound on the minimal order
of solvable groups of derived length `d` (census suggests roughly
`exp(c d^2)` at best) and combine it with linear-Cover order bounds;
this would yield at most `ell_n=O(sqrt n)` with a fixed constant, not
`o(sqrt n)`, so it cannot replace the arbitrary-`epsilon` type-poor
argument.  Proving such a minimal-order bound or a type lower bound
remains GOAL.

### 5.3 What cannot be replaced at all

At the level of arbitrary finite groups `C(r,S)`, an explicit uniform
order/derived-length bound for `r`-generated groups of exponent
dividing `m` would be an effective restricted Burnside theorem.  The
non-effective step in RA7/RA10.1/RA31 is exactly `|R(r,m)|`; no
elementary counting argument in this report avoids it for unbounded
derived length or exponent.  The census examples with
`o=5,6,8` at `ell=4,5,6` quantitatively explain why naive lower
bounds on `o` cannot be strong.

---

## 6. Adversarial audit

1. **RA29 (`tau_reg=o(H)` minimum).**  Requires faithfulness for
   "cycle type determines element order"; all actions in the report
   are faithful.  In the regular action all elements of order `n`
   indeed have cycle type `n^{|H|/n}`; different orders differ.
   Nonfaithful actions are excluded and can have tau smaller.  PROVED.
2. **`o(H)=2` classification.**  A subtle point: `o(H)=2` does NOT
   imply `H` abelian; nonabelian exponent-`p` `p`-groups qualify.
   Conversely a composite unique order would force divisor orders, so
   the unique order is prime.  Correct.  For `p=3`, the class-3 bound
   relies on the classical free exponent-3 theorem; the derived length
   `<=2` step is self-contained from `H^{(2)}<=gamma_4`.  For `p>=5`,
   `o=2` groups of `ell>=3` are not excluded here.
3. **RA31 Omega bound.**  The counts `p,p^2,...,p^{e_p}` come from
   powers of a single element of order divisible by `p^{e_p}`; powers
   preserve membership in the group, and orders are distinct.  The
   sets for distinct primes are disjoint and avoid `1`.  Therefore
   `o(H)>=1+sum e_p`.  This improves RA7's `E_S(T)` for multi-prime
   `S`; it does not contradict RA7 because `exp(H)` still divides
   `E_S(T)` (indeed `Omega_S(T)` elements all divide `E_S(T)`?  Check:
   if `tau(n)<=T`?  An element with `Omega<=T-1` need not have
   `tau(n)<=T` (e.g., `6` has `Omega=2` and `tau=4`, while `T=3`
   allows `Omega<=2`; `6` does not divide `E_S(3)=36`? it does!  In
   general does every `m in Omega_S(T)` divide `E_S(T)`?  For `T=3`,
   `m=6` divides36 yes; is it always true?  If `m=prod p^{e_p}` with
   `sum e_p<=T-1`, `tau(m)=prod(e_p+1)` can exceed `T`; e.g.,
   `T=5`, `Omega<=4`, `m=2*3*5*7` has tau=16>T, and does it divide
   `E_S(5)`?  `E_S(5)` includes max exponents individually?  `N_S(5)`
   includes `2^4` and `3^4` etc?  `tau(2^4)=5<=5`, so `E_S(5)`
   contains `p^4` for each `p`, lcm product all `p^4` with
   `Omega=4|S|`; so yes each `p^{e_p}` with `e_p<=T-1` divides
   `E_S(T)`, so `m` divides `E_S(T)`.  Good: `Omega_S(T)` is a subset
   of divisors of `E_S(T)`, so no contradiction and the `M` maximum
   is finite.)  Audit pass.
4. **RA32 combined bound.**  RA21 (`m>=2^{d-1}`) and Frattini
   (`m>=2d-1`) are both proved; for `d=1,2,3` Frattini can dominate
   (e.g. `d=3`:5>4), for `d>=4` RA21 dominates.  Do not drop the
   max and claim `2^{d-1}` alone is always stronger.  The `T=2` table
   uses only exact `R(r,2),R(r,3)`; no unknown `R` value is asserted.
5. **Metabelian RA33.**  The key step is that `H'` abelian makes
   `H`-conjugation on `H'` factor through `H/H'`, so each commutator
   has orbit of size `<=q`.  The normal generators `[x_i,x_j]` and
   their `H`-conjugates do generate `H'`.  The bound is very loose for
   large `m` but valid and elementary.  For `r=1`, `C(1,2)=0` yields
   `|H|<=m`, correct.
6. **Solvable RA34.**  Schreier's lemma used in the safe form
   `d(N)<=[G:N] d(G)`; this is valid without the sharper `q(s-1)+1`
   refinement.  The recurrence depends on `d`; the audit warns against
   presenting it as a uniform effective restricted-Burnside bound.
   The claim "inverting `2^d<=B_d` gives no T restriction" is because
   `B_d` is a tower in `d`; checked for small `d` and asymptotically
   obvious from `s_{i+1}=s_i m^{s_i}`.
7. **Census scope.**  `solvable_group_count=6058` and the minima for
   `ell=1..4` come from an exhaustive GAP scan of all SmallGroups of
   order `<=200` (skipping non-solvable groups).  The `ell=5,6`
   examples come from selected orders listed in the JSON, not all
   orders up to 1296.  In particular, a lower-order `ell=5` or `ell=6`
   group or an `o<8` `ell=6` group at an unscanned order is not
   excluded.  The order-256 binary census (56092 groups) was NOT run
   (Route A4 audit note also applied).  Do not cite the table as a
   global classification.
8. **`T_*` exactness.**  The entries marked `exact` in
   `output/routeA6_tables.json` follow directly from exact
   `R(1,m)=C_m`, `R(r,2)=C_2^r`, `R(r,3)`; `at_least` entries mean the
   first unknown exponent `m=4,6,9,...` lies at that T.  They are not
   exact values of `T_*`.  `T_*` uses `|R|`, not actual derived
   lengths; the RA32 correction at `T=2` and the census `o=4,5,6,8`
   show the size of the remaining gap.
9. **RA35 linear Cover elimination.**  Requires (i) all level
   quotients are `p`-groups for a **single fixed** `p`; (ii) a linear
   Cover `R_n<=C n` sequence; (iii) RA17 cardinality bound; (iv) RA21;
   (v) `D'-NF`.  It does not apply to Bellaterra only because
   Bellaterra is virtually free (exempt); it does not apply to
   Grigorchuk/GS3 because their branch-kernel growth violates linear
   Cover (RA18).  It does not show the branch case closed.  Also note
   `ell_n=O(log n)` does not itself imply solvability; the
   contradiction uses `D'-NF` with a fixed positive `c`.
10. **Wreath product rank barrier.**  Route A4's proof that
    `d(W_n)=n` is via abelianization/Frattini; our GAP checks to
    `n=3` (p=2) and `n=2` (p=3) confirm rank `n`, derived length `n`,
    exponent `p^n`, and orders `1,p,...,p^n`.  Exact equality
    `dl(W_n)=n` for all `n` is cited from A4's standard wreath theorem;
    only the rank/regular-tau barrier is used here.
11. **No overclaim on replacing restricted Burnside.**  We do not
    claim an effective restricted-Burnside bound, nor a proof that
    one is impossible.  What is proved is: exact small exponents; an
    explicit metabelian and fixed-`d` solvable bound; the `p`-group
    linear-Cover elimination; and the exact equivalence between
    `L1'-all` and derived-length rate of restricted Burnside groups.
    The asymptotic fixed-`(r,S)` rate remains **GOAL A6-G1**.

---

## 7. Remaining open gates after Route A6

- **A6-G1 (rate of `O_*(r,S,d)` / `L1'-all`).**  Decide whether
  `min{o(H): H in C(2,{2,3}), ell(H)>=d}` grows polynomially or
  exponentially; prove a lower bound of the form needed by RA5
  (`exp(c d^2)` would require effective derived-length bounds of
  restricted-Burnside groups; the census suggests polynomial is
  plausible).  Equivalently prove effective
  `ell(R(r,p^a)) <= O(sqrt(log a))` (p-groups) or the multi-prime
  `Omega_S(T)` analogue.
- **A6-G2 (multi-prime `T>=3` finite-group data).**  Exact
  `T_*(r,S,d)` at `T>=3` requires `|R(r,4)|,|R(r,6)|,|R(r,9)|` or at
  least their derived lengths; no exact values are currently known in
  this report.  Even `R(2,4)` was not used beyond the lower bound
  coming from explicit exponent-4 groups.
- **A6-G3 (automaton-specific `L1'`).**  For multi-prime level
  quotients without linear Cover (branch groups) and for
  unbounded-exponent `p`-branch groups, the elementary order bounds
  give only `ell=O(n)` or `O(log n)`; the branch case still needs the
  Route A5 ball-local type supply (O1/O2) or a new compatibility
  argument.  The linear-Cover p-group case is closed modulo `D'-NF`
  (RA35).
- **A6-G4 (minimal-order and low-order-count families).**  Prove a
  lower bound on the order of solvable groups of derived length `d`
  (beyond the trivial `2^d`) and/or construct a fixed-rank
  fixed-prime-support family with `o(H_d)<=poly(d)`, to decide the
  finite-group `L1'` rate.

---

## 8. Reproducibility

- `scripts/routeA6_tables.py` -> `output/routeA6_tables.json`:
  exact `E_S(T)` vs `Omega_S(T)` tables for
  `S={2},{3},{2,3},{2,3,5}`, `T<=8`; exact `T_*` values for `r=1`;
  partial exact / `at_least` `T_*` values for `r=2,3,4` and
  `S subset {2,3}` via `R(r,2),R(r,3)`; `T=2` p-group comparison
  (order vs RA21 vs Frattini vs combined) for `p=2,3`, `r<=8`;
  metabelian log-order bound table.
- `scripts/routeA6_group_audit.py` -> `output/routeA6_group_audit.json`:
  live GAP verification of the extremal groups
  `SmallGroup(2,1),(8,3),(27,3),(125,3),(24,12),(48,28),
  (192,1491),(432,734),(1296,2891)` (order, derived series, derived
  length, rank, exponent, element orders, count `o`);
  small wreath-product checks; recorded aggregate of the exhaustive
  order-`<=200` solvable census (6058 groups) and the selected-order
  scans (run again with `--full-census` to recompute the order-`<=200`
  block).
