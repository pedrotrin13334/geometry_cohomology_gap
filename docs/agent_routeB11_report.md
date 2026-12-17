# Route B11 report: parity proof of `[X,W]=1`, successive short centralizer directions, and shell-cumulative status

Date: 2026-12-17. Scope: Route B after Route B10. No shared docs were edited.
New files only:

- `scripts/routeB11_TI_proof.py` and `output/routeB11_TI_proof.json`
- `scripts/routeB11_centralizer_extras.py` and `output/routeB11_centralizer_extras.json`
- `scripts/routeB11_audit.py` and `output/routeB11_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Recursive invariant counts retain the B4-B10
caveat. Section coordinates/permutations, centralizer balls, subgroup
closures, and token schedules are exact finite computations.

## Executive summary

1. **The transducer invariant TI is proved by a parity induction, making
   `[X,W]=1` unconditional in every alternating level `W_D` (RB51,
   PROVED).** The five special suffix-preimage points at depth `D` obey the
   explicit rule:
   - base at `D=3`: `(1,1),(3,0),(3,1),(4,1),(4,5)`;
   - to pass to depth `D>=4`, append one coordinate at local degree
     `m=D+3`:
     - if `m` is even, append `1` to all five families;
     - if `m` is odd, append `(1,m-1,0,m-1,0)` to families `0..4`.
   Direct substitution in the two parity forms of `alt_gens(m)` shows that
   (i) this reproduces the suffix-preimage set for all five families, (ii)
   no additional `X`/`X^{-1}` section trigger appears, and (iii) the five
   local token sequences for `U=[X,W]` are unchanged from `D=4` and freely
   reduce to the empty word. Induction on `D`, starting from `W_1` where
   `W=1`, therefore proves `[X_D,W_D]=1` for all `D>=1`. The explicit rule
   and resulting token schedules were independently machine-verified for
   every `D=3..100`.

2. **`<X,W>` is not the whole short centralizer; there are successive
   universal commuting directions at lengths 10, 11, and 12 (RB52,
   COMPUTATIONAL).** Exact `W_2` enumeration through radius 12 gives
   centralizer counts `1,3,5,7,9,9,9,9,9,9,11,17,27` at `R=0..12`.
   The subgroup `<X,W>` has order 27 in `W_2`, and only 19 of the 27
   commuters through R12 lie in it. A length-11 word
   \[
   V=Y Y X Y^{-1}Y^{-1}X^{-1}Y^{-1}Y^{-1}X^{-1}Y Y
   \quad([1,1,0,3,3,2,3,3,2,1,1])
   \]
   commutes with `X` in `W_3..W_6` but `[W,V]!=1` in `W_2`. The subgroup
   `<X,W,V>` has order `6480` and covers 25 of the 27 R12 commuters;
   the remaining two are length-12 words that also commute with `X` in
   `W_3..W_6`. Thus a finite list must contain at least `X,W,V` and further
   length-12 words, and no proof that the list terminates has been found.
   Of the 27 R12 commuters, 8 lie outside `<X,W>` and 2 lie outside
   `<X,W,V>`. The total centralizer-count increments after the R4-R9
   plateau are `+2,+6,+10` at `R=10,11,12`. If the number of new directions is `O(1)` per length,
   choosing directions with total word-length `<=R` has `exp(O(sqrt R))`
   possibilities from distinct lengths (plus short products), i.e.
   subexponential; proving this or finding exponential centralizer growth is
   **GOAL**. Either subexponential or lower-rate exponential centralizer
   growth would, via RB45.3, force exponential max class fibers in the actual
   tower; only centralizer growth matching the full group ball rate would
   avoid that.

3. **The shell recurrence is exact at fixed shell radius; diagonal target
   rows have different radii and cannot be summed directly (RB53,
   PROVED clarification / GOAL).** For fixed `R>=3`,
   \[
   \boxed{\ f_{W_D}(R+2)-f_{W_D}(R)
   =\sum_{m=2}^{D} S_m(R,R+2),\qquad
   S_m(R,R+2)=E_{\rm lift}+M1+M2\ge0,\ }
   \tag{RB53.1}
   \]
   because `W_1=A_5` is class-saturated for `R>=3` (`Delta f_1=0`). The
   `D=2,3,4` target rows in B10 occur at `R0=4,6,8`, so their `S_D` values
   (`39,639,1914`) are local shell diagnostics at different radii, not
   summands of one cumulative sum. A diagonal proof must control a
   two-parameter family `F(D,R)` (or excess `e=R-2D`) and bound its
   cumulative local contributions along positive-density diagonals.
   Finite-state tests still show only the polynomial odometer counterexample
   to a growth-free lower bound; no finite-state exponential-growth shell
   counterexample is found.

No claim closes B-G1, B-G2, B-G4, T, or F8. The main new proved theorem is
`[X,W]=1` for all `D` via the parity section induction; centralizer
enumeration and the fixed-radius cumulative identity are exact.

---

## RB51 — Parity-induction proof of `[X,W]=1` for all levels — PROVED

### Recursion and local generators

The alternating tower recursion at level `D` uses local degree `m_D=D+4`
and local generators `(a_m,b_m)=\mathrm{alt\_gens}(m)`:
\[
a_m=(0\ 1\ 2),\qquad
b_m=\begin{cases}
(i\mapsto i+1\bmod m),&m\ \text{odd},\\
b_m(0)=2,\ b_m(1)=1,\ b_m(i)=i+1\bmod m\ (i\ge2),&m\ \text{even}.
\end{cases}
\]
(The even formula is the code's long cycle composed with the transposition
`(0 1)`.) In a point tuple of length `D-1` (coordinates at lower levels
`1,...,D-1`), the top coordinate at level `j` is updated by `a_j^{+-1}` when
the lower coordinates form the base point and the letter is `X^{+-1}` (with
the inverse trigger `X_{j-1}^{-1}(u)=0`), by `b_j^{+-1}` for every `Y^{+-1}`
letter, and is unchanged otherwise. Lower coordinates evolve recursively.

Let `W=[3,3,0,1,0,3,0,1,0,1]` and `U=X W X^{-1} W^{-1}`. For the sections of
`U` at depth `D`, the only input points at which an `X/X^{-1}` local token
can occur are the special suffix-preimage set `S_D` (at most one point for
each `X/X^{-1}` occurrence in `U`). In exact computations, `S_D` has five
points for all `D>=3`.

### Explicit five-family rule

At `D=3`, the five points are
\[
(1,1),\ (3,0),\ (3,1),\ (4,1),\ (4,5).
\]
To get depth `D>=4`, append one new coordinate at local degree `m=D+3`:
\[
\begin{array}{ll}
m\ \text{even}: & \text{append }1\text{ to all five families},\\[2mm]
m\ \text{odd}: & \text{append }(1,m-1,0,m-1,0)\text{ to families }0,1,2,3,4.
\end{array}
\tag{RB51.1}
\]

### Parity check and induction

Substituting `a_m=(0 1 2)` and the two forms of `b_m` into the right-to-left
section scan of `U`:

1. **Preimages.** Applying the suffix-inverse words of the `X/X^{-1}`
   occurrences to the targets `0` and `X_{D-1}(0)` gives exactly the five
   tuples in (RB51.1). The only wrap-around arithmetic is `m-1 + 1 = 0 mod
   m` in the odd case and the fixed `0,2` and `1,1` action of `b_m` in the
   even case; both hold uniformly for every even/odd `m`.
2. **Triggers.** For every one of the five families, the projected
   `(D-2)`-coordinate trajectory under the prefixes of `U` hits an `X`
   trigger condition exactly twice (once for `X^{-1}`, once for `X`), and
   the appended coordinate in (RB51.1) is zero at precisely those two
   moments. No other prefix triggers occur. Thus every `D` has the same
   two-trigger-per-family schedule.
3. **Free cancellation.** At each family the recorded local token word is
   the same sequence of `A,A^{-1},B,B^{-1}` tokens; each sequence freely
   reduces to the empty word with no use of relations in `A_m`.

Thus, if `U=1` in `W_{D-1}`, then in `W_D` the top projection of `U` is
identity and every local section is freely trivial, so `U=1` in `W_D`.
At `D=1`, `W` evaluates to identity in `A_5`, so `U=1`. Induction proves

\[
\boxed{\ [X_D,W_D]=1\qquad\text{for all }D\ge1.\ }
\tag{RB51.2}
\]

The computation `routeB11_TI_proof.py` constructs the five points by
(RB51.1) and checks, for every `D=3..100`, that:
- the constructed set equals the actual suffix-preimage set;
- all local section words freely reduce to empty;
- all token schedules equal the `D=4` schedule.

All three checks pass. The parity induction is the proof; the `D<=100` run
is an independent audit of the formulas and is not used as a finite-window
substitute for it.

**Audit.** The only arithmetic cases are `m` odd/even in the explicit
definition of `alt_gens(m)`; no bounded-radius assumption enters. The five
families are distinct and closed under the append rule. The previous B10
conditional status of TI is therefore upgraded to proved.

---

## RB52 — Centralizer beyond `<X,W>`: successive universal directions — COMPUTATIONAL / GOAL

Exact BFS in `W_2` through radius 12 yields cumulative centralizer counts
with `X`:

| R | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `|C(X) cap B_R|` | 1 | 3 | 5 | 7 | 9 | 9 | 9 | 9 | 9 | 9 | 11 | 17 | 27 |

(RB51 gives `X` order `3^D`; in `W_2`, `ord(X)=9`, explaining the R4-R9
plateau of the nine powers `X^{-4},...,X^4`.)

Subgroup and outsider checks in `W_2`:

- `|<X,W>| = 27`; it contains 19 of the 27 commuters through R12.
- A shortest outside word has length 11:
  \[
  V=[1,1,0,3,3,2,3,3,2,1,1].
  \]
  It commutes with `X` in every tested `W_D`, `D=3..6`, and `[W,V]!=1` in
  `W_2`.
- `|<X,W,V>| = 6480`, and it contains 25 of the 27 R12 commuters.
- The remaining two R12 commuters outside `<X,W,V>` are the length-12
  words
  \[
  v_1=[1,1,0,0,3,3,2,3,3,0,1,1],\quad
  v_2=[3,3,2,1,1,0,1,1,2,2,3,3].
  \]
  Both also commute with `X` in `W_3..W_6`.

Thus `<X,W>` plus any fixed small initial list does not exhaust the radius-12
short centralizer. New commuter directions appear at consecutive lengths
10, 11, 12. At R12, 8 of the 27 commuters lie outside `<X,W>`; adding `V`
brings 6 of those 8 into `<X,W,V>`, leaving the two length-12 outsiders.
The total centralizer-count increments after the R4-R9 plateau are
`+2,+6,+10` at `R=10,11,12`.

### Growth interpretation

Let `g_D(R)=|C_{W_D}(X) cap B_R|`. Current facts:
- `g_D(R)` contains the powers of `X` (`O(R)` until order wraps) and the
  successive longer commuters.
- If there are at most `O(1)` new independent commuters of each word length
  `l`, then a product of distinct-length commuters of total word length
  `<=R` corresponds to a partition of `R`, giving `exp(O(sqrt R))` elements;
  adding bounded products of short fixed generators still gives
  subexponential growth. Then RB45.3 forces exponential max class fibers in
  `W_D` whenever the word ball is exponential.
- If the number of new commuters grows exponentially in their length, or
  they generate a free subgroup of rank growing linearly with `R`, the
  centralizer ball could be exponential. Only if its rate matches the full
  group-ball rate `beta` can RB45.3 fail to give exponential max fibers.

No asymptotic growth classification is proved. **GOAL:** determine the
full short centralizer / its word-length growth, extend the `W_3..W_6`
commutation tests symbolically via section recursion (as done for `W`), and
decide whether successive universal commuters yield polynomial/subexp
growth or an exponential centralizer.

**Audit.** The BFS counts and subgroup closures use exact permutation
matrices in `W_2`; the cross-depth tests evaluate words directly in
`W_3..W_6`. `[W,V]!=1` invalidates any assumption that `<X,W,V>` is
abelian. No inference from `W_2` finite behavior to all `D` is claimed.

---

## RB53 — Shell recurrence cumulative clarification and counterexample search — PROVED / COMPUTATIONAL / GOAL

### Fixed-radius cumulative identity

Let
\[
\Delta f_D(R):=f_{W_D}(R+2)-f_{W_D}(R)
\]
for a fixed radius `R>=3`. For each `m`, define `S_m(R)` by RB50.1:
\[
S_m(R)=E_{\rm lift}(R)+M1(R)+M2(R)\ge0,\qquad
\Delta f_m(R)=\Delta f_{m-1}(R)+S_m(R).
\]
Because `W_1=A_5` is class-saturated at radius `R` for `R>=3`,
`Delta f_1(R)=0`. Iterating gives
\[
\boxed{\ \Delta f_D(R)=\sum_{m=2}^{D} S_m(R)\quad(R\ge3).\ }
\tag{RB53.1}
\]
This is the exact cumulative shell formula. Note carefully that the B10
target rows `D=2,R0=4`, `D=3,R0=6`, `D=4,R0=8` have different shell radii;
their `S_D` values `39,639,1914` are local diagnostics, not consecutive
terms of one sum. To study diagonal growth `f_{W_D}(2D)` one must retain the
two-parameter table `F(D,R)=f_{W_D}(R)` (equivalently the excess
`e=R-2D`) and control `sum_m S_m(R)` at fixed `R` along moving `D`.

At the three target shells the local contributions were:
- `D=2`: `S_2=39=M1`, `E_lift=M2=0`;
- `D=3`: `S_3=639=284(E_lift)+129(M1)+226(M2)`;
- `D=4`: `S_4=1914=706(E_lift)+0(M1)+1208(M2)`.
At `W_4`, the M2 absorption details are `U/r_old=0.7176`, survival
`0.2824`, refinement factor `M2/14828=0.0815`, average fibers
`M2:12.27`, `M3:12.03`.

### Structural lower-bound obligation

A positive-density diagonal shell bound is now precisely:

> **GOAL (B-G1):** find `p>1` and a positive-density set of levels `D` such
> that
> \[
> f_{W_D}(2D+2)-f_{W_D}(2D)=\sum_{m=2}^{D}S_m(2D)\ \ge\ (p-1)f_{W_D}(2D),
> \tag{RB53.2}
> \]
> or equivalently bound the cumulative two-parameter contributions along
> those diagonals.

Any proof must control all three local mechanisms `E_lift,M1,M2` (or their
sum) without assuming positivity at a saturated base level. At `D=4`,
`S_4=1914` is `1.73 f_old`, so the target magnitude is plausible in the
window, but no asymptotic lower bound is proved.

### Finite-state shell-counterexample search

Checked finite-state families:
- binary odometer: `A_split=0`, shell ratio `->1` (polynomial counterexample
  to any growth-free uniform bound);
- free product `C2*C2*C2`/Bellaterra: uniform shell class growth (positive
  model; RB34);
- fixed-degree `d=5` finite-state tower: exact heights/`S`-analogues sold
  positive in computed radii;
- lamplighter finite quotients `Q_n`: exact point-fiber balls and two-level
  fibers small (`N<=8`; RB49); no shell-class counterexample found.

No finite-state exponential-word-growth tower violating (RB53.2) was found.
Constructing one would require a finite-state group with subexponential
conjugacy growth (T-failure), which is the central open problem, so the
search is structurally limited by the same gap. **GOAL (B-G1):** either
prove (RB53.2) from wreath/local refinement, or find a new finite-state
exponential-growth shell counterexample.

**Audit.** RB53.1 is the fixed-radius version of the exact recurrence from
B10. The lamplighter/free-product probes are small exact computations from
prior reports; the odometer is an exact polynomial control. No numerical
extrapolation is asserted.

## Status mapping after B11

| Gate | B11 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer | `[X,W]=1` proved all D by parity induction; word `V` length11 commutes with `X` in `W_3..W_6`; `<X,W,V>` covers 25/27 W2 R12 commuters; two length12 universal commuters remain | Classify full short centralizer/finite generating set and ball growth; if subexp, RB45.3 gives exponential Fmax |
| B-G2 / two-level fibers | Correct B10 sandwich retained; no change | Subexp `N_{D-1,D-2}` or finite-state exponential counterexample |
| B-G1 / shell cumulative | Fixed-radius cumulative identity `Delta f_D(R)=sum S_m(R)`; diagonal two-parameter requirement stated; exact local data | Prove diagonal cumulative bound (RB53.2) or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Centralizer direction/growth probes and section parity method | Uniform centralizer/addressing control remains open |

**Audit conclusion.** RB51.2 is proved by induction using the explicit
parity rule (RB51.1); the script checks the rule and schedules through
`D=100`. RB52 centralizer data and RB53 finite-state probes are exact
computations. All B11 audit checks pass (`output/routeB11_audit.json`).
None of the results closes B-G1..B-G4, T, or F8.
