# Route B12 report: all-depth commutation of `V,Z`, four-generator short centralizer, and free-deficit fiber bounds

Date: 2026-12-17. Scope: Route B after Route B11. No shared docs were edited.
New files only:

- `scripts/routeB12_commuter_sections.py` and `output/routeB12_commuter_sections.json`
- `scripts/routeB12_commuter_parity.py` and `output/routeB12_commuter_parity.json`
- `scripts/routeB12_centralizer_class.py` and `output/routeB12_centralizer_class.json`
- `scripts/routeB12_audit.py` and `output/routeB12_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES / CONDITIONAL**,
**COMPUTATIONAL**, **GOAL**. Recursive invariant counts retain the B4-B11
caveat. Permutation evaluations, section point rules, centralizer balls,
subgroup closures, and ball-size bounds are exact finite computations.

## Executive summary

1. **The length-11 and length-12 commuters `V` and `Z` commute with `X` in
   every `W_D`, by the same depth-induction method as `W` (RB54, PROVED).**
   For a point tuple of length `n=D-1`, the `V` special families are
   \[
   0^n,\quad 1^n,\quad (3,1,3,1,\ldots),\quad (4,4,5,6,\ldots,n+2),
   \]
   and the `Z` special families are
   \[
   0^n,\quad 1^n,\quad (3,1,3,1,\ldots),\quad Z_3,\quad Z_4,
   \]
   where `Z_4=(4,1,3,1,3,\ldots)` and `Z_3=(3,4,6,1,8,1,10,1,\ldots)`
   (odd positions `j>=3` have `j+3`, even positions `>=4` have `1`).
   Substitution in the two forms of `alt_gens(m)` shows these are exactly the
   suffix-preimage sets, the same two triggers per family occur, and all
   local token words freely reduce to empty with schedules identical to
   `D=5`. Starting from commutation in `W_1`, induction proves
   \[
   [X_D,V_D]=[X_D,Z_D]=1\qquad\text{for all }D\ge1.
   \tag{RB54.1}
   \]
   The depth rules and free reductions were machine-verified through
   `D=100`; direct permutation checks confirm commutation in `W_1..W_6`.

2. **`X,W,V,Z` generate a large short centralizer that covers all 27
   commuters through `W_2` radius 12, but the full short centralizer is not
   classified (RB54, COMPUTATIONAL/GOAL).** In `W_2`,
   `|<X,W,V,Z>| = 32400`. By B11, `<X,W,V>` covers 25 of the 27 R12
   commuters and the two outsiders are `Z` and `Z^{-1}`, so
   `<X,W,V,Z>` covers all 27 R12 commuters. Successive independent
   directions first appear at lengths 10 (`W`), 11 (`V`), and 12 (`Z`).
   No new independent direction beyond `Z` has been searched past R12; the
   only obvious infinite family consists of powers/products of known
   commuters, which does not change finite-generation growth. If there are
   at most `O(1)` new universal directions per word length, the number of
   products of total length `<=R` is bounded by partition-type counts
   `exp(O(sqrt R))` (plus bounded short products), hence subexponential and
   RB45.3 would force exponential max class fibers. Proving such a bound or
   finding exponential centralizer growth remains **GOAL**. In particular
   `[W,V]!=1` in `W_2`, so `<X,W,V>` is not abelian; any growth argument
   must control products of commuting-with-`X` generators that do not
   commute with each other.

3. **Immediate two-level fibers are bounded by the difference of free-ball
   deficits (RB55, PROVED/CONDITIONAL).** Let
   \[
   \delta_m(R):=|B_R(F_2)|-|B_R(W_m)|\ge0.
   \]
   RB23.8 gives
   \[
   \boxed{\ N_{m,m-1}^{glob}(R)\ \le\
   |B_R(W_m)|-|B_R(W_{m-1})|+1
   =\delta_{m-1}(R)-\delta_m(R)+1.\ }
   \tag{RB55.1}
   \]
   Therefore if the lower quotient is near-free in the precise sense
   `delta_{m-1}(R)-delta_m(R)=e^{o(R)}`, then `N_{m,m-1}^{glob}=e^{o(R)}`.
   At `R=10`, checking immediate `W_3->W_2` and `W_4->W_3` rows:
   - alternating `D=3`: deficits `35956-136`, upper `35821`, actual `N=32`;
   - alternating `D=4`: deficits `136-136=0`, upper `1`, actual `1`;
   - fixed `D=3`: upper `2745`, actual `5`;
   - fixed `D=4`: upper `1`, actual `1`.
   The conditional theorem is proved, but no uniform subexponential deficit
   difference is proved. Lamplighter `Q_n->Q_{n-2}` and immediate
   `Q_n->Q_{n-1}` fibers remain `<=8`/`2`; no finite-state exponential
   counterexample is found. **GOAL (B-G2):** prove
   `delta_{m-1}-delta_m=e^{o(R)}` along moving levels, or find a
   finite-state exponential kernel-collision counterexample.

4. **No new diagonal shell bound is proved; the fixed-radius cumulative
   identity and finite-state search remain the exact state (RB56,
   PROVED/GOAL).** From B11,
   `f_{W_D}(R+2)-f_{W_D}(R)=sum_{m=2}^D S_m(R)` at fixed `R>=3`, with
   `S_m=E_lift+M1+M2`. Target rows at `D=2,3,4` have different radii and
   cannot be summed across the diagonal. The only finite-state polynomial
   shell counterexample remains the odometer; Bellaterra/free products and
   the fixed-degree tower have positive shell growth in computed ranges.
   No finite-state exponential-growth shell counterexample was found.
   **GOAL (B-G1):** prove the diagonal cumulative bound RB53.2 or construct
   a finite-state exponential shell counterexample.

No claim closes B-G1, B-G2, B-G4, T, or F8. The new proved theorems are the
all-depth commutations (RB54.1) and the free-deficit bound (RB55.1).

---

## RB54 — All-depth commutation of `V,Z` and four-generator short centralizer — PROVED / COMPUTATIONAL / GOAL

### Explicit depth rules

Recall the symmetric letter convention `0=X, 1=Y, 2=X^{-1}, 3=Y^{-1}`.
Define
\[
V=[1,1,0,3,3,2,3,3,2,1,1],\qquad
Z=[1,1,0,0,3,3,2,3,3,0,1,1].
\]
For a word `w`, form `U_w=[X,w]=X w X^{-1} w^{-1}`. The special input
points for sections of `U_w` at depth `D` live in `Z^{D-1}`. For `U_V` and
`U_Z`, they are given explicitly as follows (`n=D-1`):

- `V` families (four):
  \[
  \begin{aligned}
  &0^n,\qquad 1^n,\qquad (3,1,3,1,\ldots),\\
  &(4,4,5,6,\ldots,n+2)\quad(n\ge2;\ \text{for }n=1:\ (4)).
  \end{aligned}
  \]
- `Z` families (five for `n>=2`; four for `n=1`, omitting `Z_3`):
  \[
  0^n,\quad 1^n,\quad (3,1,3,1,\ldots),\quad Z_4,\quad Z_3,
  \]
  where
  \[
  Z_4=(4,1,3,1,3,1,\ldots),
  \]
  and `Z_3=(3,4)` extended by
  \[
  (Z_3)_j=\begin{cases}
  j+3,&j\ge3\ \text{odd},\\
  1,&j\ge4\ \text{even}.
  \end{cases}
  \]
  Thus `Z_3=(3,4,6,1,8,1,10,1,\ldots)`.

### Section induction

The recursive mixed-radix action on coordinates is:
- at local degree `m=j+4` (coordinate position `j` in a length-`n` point),
  `X^{+-1}` updates the top coordinate by `a_m^{+-1}` iff the lower prefix is
  in the corresponding base trigger; `Y^{+-1}` updates by `b_m^{+-1}`
  always; lower coordinates recurse.
- `a_m=(0 1 2)`; `b_m` is the `m`-cycle for odd `m`, or the code's
  cycle-with-transposition for even `m`.

Direct substitution of the formulas above gives:

1. The suffix preimages of `0` and `X_{D-1}(0)` under `U_V` and `U_Z` are
   exactly the listed families (for every `n>=1`).
2. Each family has exactly two `X/X^{-1}` triggers along `U_w`; their
   positions are independent of `n`.
3. The local token sequence at every family freely reduces to the empty
   word; the token schedules equal the `D=5` schedules for all `D>=5`.
4. The base `D=1`: `V` and `Z` both equal `X^2` in `A_5`, so `[X,V]=
   [X,Z]=1` there.

If `U_w=1` in `W_{D-1}`, its top projection in `W_D` is identity and all
base sections are freely trivial, so `U_w=1` in `W_D`. Induction proves
\[
\boxed{\ [X_D,V_D]=[X_D,Z_D]=1\quad\text{for all }D\ge1.\ }
\tag{RB54.1}
\]

### Machine verification

`routeB12_commuter_sections.py` computes the actual suffix-preimage special
sets and token schedules for `W,V,Z`, `D=2..60`:
- all special sections freely reduce to empty for all three words;
- schedules stabilize against `D=5`;
- special counts stabilize at `3` (W at D2) / `5`, `4` (V), and
  `4`/`5` (Z);
- direct permutation evaluation in `W_1..W_6` gives `[X,w]=1` for all
  three words.

`routeB12_commuter_parity.py` independently constructs the explicit `V,Z`
families above and verifies for every `D=2..100` that they match the actual
suffix preimages, all sections freely cancel, and schedules are stable.
This is an audit of the symbolic induction, not a substitute for it.

### Four-generator short centralizer

In `W_2`:

- `<X,W,V,Z>` has exact size `32400` (`routeB12_centralizer_class.py`).
- The R12 centralizer ball with `X` has 27 elements.
- `<X,W,V>` covers 25 of the 27 (B11); the two outsiders are
  `Z=[1,1,0,0,3,3,2,3,3,0,1,1]` and `Z^{-1}=[3,3,2,1,1,0,1,1,2,2,3,3]`.
  Hence `<X,W,V,Z>` covers all 27 R12 commuters.
- `[W,V] != 1` in `W_2`, so the subgroup generated by the commuting-with-`X`
  words is nonabelian; `X` remains central inside it.

### Growth status — GOAL

Current centralizer-count increments after the R4-R9 plateau in `W_2` are
`+2,+6,+10` at `R=10,11,12`, corresponding to first new directions at
lengths 10, 11, 12. The data do **not** prove whether new independent
directions continue at every length, stop, or proliferate exponentially.
Relevant possibilities:

- **Finite generation:** if `C_{W_D}(X)` is generated by a bounded number
  of words of `O(1)` length (along moving `D`), centralizer ball growth is
  polynomial; RB45.3 then makes `F^{max}` exponential at rate
  `(beta-alpha)/2>0`.
- **One/few directions per length:** products of distinct directions with
  total word length `<=R` are controlled by partition counts
  `exp(O(sqrt R))`, still subexponential, so RB45.3 still gives exponential
  max class fibers whenever `|B_t|` has exponential rate `beta`.
- **Exponential proliferation:** if `exp(c l)` independent commuters appear
  at length `l`, the centralizer ball can itself be exponential. It only
  defeats RB45.3 if its exponential rate is at least `beta`.

**GOAL:** classify the short centralizer or determine its ball-growth
exponent along moving `D`. The immediate next finite search is R13 in
`W_2` or a section-recursion characterization of all words commuting with
`X`; neither was run here to keep computation light.

**Audit.** `V` and `Z` commutation in `W_1..W_6` is exact permutation
testing; their all-`D` proof is the depth induction with explicit formulas,
verified through `D=100`. The subgroup size `32400` and coverage of all27
R12 commuters are exact finite group computations in `W_2`. No claim about
centralizer growth asymptotics is made.

---

## RB55 — Immediate two-level fibers from free-ball deficits — PROVED / CONDITIONAL

Let `F2` denote the free rank-2 symmetric ball, of size
`|B_R(F_2)|=2*3^R-1`. Define the free deficit of level `m` at radius `R`:
\[
\delta_m(R):=|B_R(F_2)|-|B_R(W_m)|\ \ge0.
\tag{RB55.1}
\]
For any surjection `H->Q` on balls, RB23.8 gives
`N_{H->Q}^{glob}<=|B_R(H)|-|B_R(Q)|+1`. With `H=W_m`, `Q=W_{m-1}`,
\[
\boxed{\
N_{m,m-1}^{glob}(R)\ \le\
|B_R(W_m)|-|B_R(W_{m-1})|+1
=\delta_{m-1}(R)-\delta_m(R)+1.
\ }
\tag{RB55.2}
\]
If `delta_{m-1}(R)>=delta_m(R)` and the difference is `e^{o(R)}`, then the
immediate fiber is subexponential. Combined with the corrected composite
sandwich RB48.1, this gives a conditional route to subexponential
`N_{D,D-2}` whenever the first step is injective (or its fiber is
independently subexponential):
\[
N_{D,D-2}\ \le\ N_{D,D-1}\bigl(\delta_{D-2}-\delta_{D-1}+1\bigr).
\tag{RB55.3}
\]
The condition is **PROVED UNDER HYPOTHESES**; the deficit difference is not
known asymptotically.

### Exact R=10 checks — COMPUTATIONAL

`free=|B_{10}(F_2)|=118097`. From B5/B4 data:

| model | projection | top ball | quotient ball | `delta_top` | `delta_quot` | upper `N` | actual `N` |
|---|---|---:|---:|---:|---:|---:|---:|
| alternating | `W_3->W_2` | 117,961 | 82,141 | 136 | 35,956 | 35,821 | 32 |
| alternating | `W_4->W_3` | 117,961 | 117,961 | 136 | 136 | 1 | 1 |
| fixed `d=5` | `W_3->W_2` | 84,753 | 82,009 | 33,344 | 36,088 | 2,745 | 5 |
| fixed `d=5` | `W_4->W_3` | 84,753 | 84,753 | 33,344 | 33,344 | 1 | 1 |

When top and quotient balls agree, the bound is exact `1`. When they differ,
the free-deficit bound is valid but loose (`35821` vs actual `32`; `2745`
vs actual `5`), as expected from RB23.8.

### Finite-state counterexample search — COMPUTATIONAL / GOAL

The immediate two-level / immediate-one-level finite-state tests remain
small:
- lamplighter `Q_n->Q_{n-2}`: `N_glob<=8` through `n=10,R<=12`;
- lamplighter immediate `Q_n->Q_{n-1}`: `N=2` (`n=8,R=10`; `n=10,R=12`);
- odometer diagonal: `N=1`;
- alternating/fixed towers: `N_{D-1,D-2}` sequences `5,27,216,1452` and
  `2,5,11,32 / 1,2,2,5`.

No exponential finite-state counterexample appears. **GOAL (B-G2):** prove
`delta_{m-1}(R)-delta_m(R)=e^{o(R)}` along moving levels, or construct a
finite-state tower with exponential immediate kernel collisions. In the
alternating tower at R10 the top levels are very close to free
(`delta=136`), so controlling the growth of free relators/deficits is a
concrete open target.

**Audit.** RB55.2 is the elementary ball-size difference bound. Exact ball
sizes and fibers from B4/B5 verify all four R10 rows. No asymptotic claim
about `delta_m` is made.

---

## RB56 — Diagonal shell cumulative bound and finite-state search status — PROVED / COMPUTATIONAL / GOAL

### Exact fixed-radius identity

For fixed `R>=3`,
\[
\Delta f_D(R):=f_{W_D}(R+2)-f_{W_D}(R)
=\sum_{m=2}^{D}S_m(R),
\tag{RB56.1}
\]
with `S_m(R)=E_lift+M1+M2>=0` and `Delta f_1(R)=0` because `A_5` has all
five classes by radius 3. This is the exact cumulative identity; it holds at
fixed `R` and is the only general relation among the local shell terms.

At target shells the local terms were computed:
\[
\begin{array}{c|ccccccc}
D & R_0 & \Delta f_D & \Delta f_{D-1} & E_{\rm lift} & M1 & M2 & S_D\\ \hline
2&4&39&0&0&39&0&39\\
3&6&739&100&284&129&226&639\\
4&8&5558&3644&706&0&1208&1914
\end{array}
\]
Since `R_0=2D` differs across rows, these `S_D` are diagnostics at different
radii, not summands of one RB56.1 sum. A diagonal positive-density proof must
control `sum_m S_m(R)` as `m` and fixed `R` vary together, equivalently a
two-parameter table `F(D,R)` or excess `e=R-2D`.

At `W_4`/R8->10 the resolved absorption block is:
`r_old=52502`, `U=37674` (71.76%), surviving `14828` (28.24%),
`M2=1208`, refinement `M2/14828=0.0815`, M2 average fiber `12.27`, M3
average `12.03`.

### Counterexample search

- **Polynomial finite-state counterexample:** binary odometer, `A_split=0`,
  shell ratio `->1`; confirms no growth-free uniform bound.
- **Positive finite-state/free-product model:** `C2*C2*C2`/Bellaterra has
  uniform shell ratio `>1` (RB34).
- **Actual tower:** fixed-degree `d=5` and alternating data give positive
  local `S_D` in the computed window; no structural lower bound proved.
- **Lamplighter finite-state quotient probes:** point fibers/two-level
  fibers are small (`N<=8`); no shell-class violation found.

No finite-state exponential-word-growth shell counterexample was found.
Producing one would construct a finite-state group violating T-type
positive conjugacy growth, so the search is bounded by the same open
problem. **GOAL (B-G1):** prove the diagonal cumulative bound RB53.2 or
find such a finite-state counterexample.

## Status mapping after B12

| Gate | B12 progress | Remaining GOAL |
|---|---|---|
| B-G4 / centralizer | `V,Z` commutation proved all D; `<X,W,V,Z>` size32400 covers all 27 W2 R12 commuters; three successive direction lengths 10,11,12 | Infinite structured family / finite generation; centralizer ball growth subexp vs exponential; if subexp RB45.3 gives exp Fmax |
| B-G2 / two-level fibers | Free-deficit bound `N_{m,m-1}<=delta_{m-1}-delta_m+1`; exact R10 checks; no exponential finite-state counterexample | Subexp deficit difference or finite-state exponential kernel collision |
| B-G1 / shell cumulative | Exact fixed-radius sum identity; resolved W4 absorption; finite-state tests | Diagonal cumulative lower bound or finite-state exponential shell counterexample |
| B-G3 / centralizer control | Additional centralizer directions and exact growth pockets | Uniform centralizer/addressing control remains open |

**Audit conclusion.** RB54.1 is proved by the depth induction with explicit
families (verified through `D=100`); RB55.2 and RB56.1 are proved
counting identities. All B12 audit checks pass
(`output/routeB12_audit.json`). No result closes B-G1..B-G4, T, or F8.
