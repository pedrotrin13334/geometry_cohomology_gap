# Route B5 report: global point fibers, shell-split obstructions, short-conjugator classification, and moving-level lift bounds

Date: 2026-12-17. Scope: Route B after Route B4. No shared docs were edited.
New files only:

- `scripts/routeB5_tower_metrics.py` and `output/routeB5_tower_metrics.json`
- `scripts/routeB5_short_conjugator.py` and `output/routeB5_short_conjugator.json`
- `scripts/routeB5_audit.py` and `output/routeB5_audit.json`

Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**, **GOAL**.
All permutation balls, point fibers, composite projections, and shell identities
below are exact at the stated finite models/radii. `W_m` invariant counts use
the recursive wreath invariant of prior Route B reports; if that invariant is
treated only as a class function rather than a complete class invariant, the
counts remain lower bounds and the class-level diagnostics are on invariant
fibers. Point-fiber and ball-size statements use exact permutation elements.

## Executive summary

1. **The correct tower-loss factor is the composite point fiber, not a
   product of per-step fibers (RB29, PROVED).** For a composite surjection
   `pi:G_0->G_s` on a ball `B`, let
   `N_{0,s}^{glob}(B)=max_q |B cap pi^{-1}(q)|`. Then directly from RB23,
   `F_{G_0}(g,B)<=min(r_{g,s}^{glob},N_{0,s}^{glob})F_{G_s}(pi g,B_s)` and
   `D_{G_0}(N_{0,s}^{glob}P)>=D_{G_s}(P)/N_{0,s}^{glob}`. One has the upper
   bound `N_{0,s}^{glob}<=prod_i N_i`, but it is often strongly strict:
   alternating `W_4->W_1` at `R=10` has `N_glob=2,053` versus product
   `1,452*32*1=46,464` (22.6x overcount); fixed-degree `d=5` has `1,484`
   versus `7,260` (4.9x). P3' should therefore use `N_{0,s}^{glob}`.

2. **The global class-lift maximum satisfies an exact class-mass bound
   (RB29, PROVED).** With `b_D=|B cap pi^{-1}(D)|` for a bottom quotient
   class `D`, every top class over `D` contributes at least one ball element,
   hence `M_{0,s}<=max_D b_D`; also
   `b_D<=|D cap B_s| N_{0,s}^{glob}`, so
   `M_{0,s}<=max_D |D cap B_s| N_{0,s}^{glob}`. At alternating `R=10`,
   `M=2,270<=39,416` and `N_glob=2,053`; at fixed-degree `R=10`,
   `M=701<=28,276` and `N_glob=1,484`. Thus `M` and global `N` are distinct
   objects: `M` can exceed the over-a-point fiber `N` because it sums over
   conjugate quotient elements in one class.

3. **No `A_split`-only or finite-state-only positive-density lower bound is
   possible (RB30, PROVED).** The binary odometer `C_{2^m}->C_{2^{m-1}}` is a
   finite-state single-generator automaton tower. At diagonal `R=2m`
   (`m>=6`), both balls and projection are cyclic intervals; all classes are
   singletons, so every shell has `Delta_f=Delta_Q=4`, `A_new=4`, and
   `A_split=0`, while `N_glob=M=1`. Shell ratio is `4/(2R+5)->1`. This proves
   that `A_split=0` can occur at every positive-density level, and that
   `A_new+A_split` alone is not a uniform `p>1` shell bound without an
   independent growth hypothesis. Thus the RB26.2 combined target remains a
   genuine GOAL, not a consequence of finite-state structure.

4. **Exact shell-split data sharpen the obstruction (RB30, COMPUTATIONAL).**
   At target shells `2m->2m+2`:
   - alternating `m=2,3,4`: `(A_split,A_new,A_split/f_old)` =
     `(39,0,2.44)`, `(355,384,2.04)`, `(1208,4350,1.09)`;
   - fixed-degree `d=5`: `(27,0,1.59)`, `(121,126,1.81)`, `(194,1153,0.58)`.
   In fixed-degree `m=4`, `A_split<f_old`, so `A_split` alone does not even
   give a ratio `>1` at the last computed target; growth is already carried
   mostly by `A_new`. A direct proof needs the combined shell bound, or a
   special structural mechanism forcing `A_split`.

5. **Free products of finite groups supply genuine positive P3 examples
   (RB31, PROVED/COMPUTATIONAL).** For `G=*_{j=1}^k F_j` with finite factors,
   reduced normal forms and cyclic reduction give the same short-conjugator
   density as free groups: a `1-O(1/R)` fraction of `B_R` lies in conjugacy
   fibers `O(R^3)`. The Bellaterra `3`-state binary automaton group is
   isomorphic to `C2*C2*C2` (generators verified involutions; finite level 7
   ball matches the free-product ball through radius 8). Exact infinite-group
   counts through `R=12`: ball `12,286`, classes `793`, max fiber `64`, mass
   in fibers `<=4R=48` equal to `0.9534`. The binary odometer is a second
   positive example in the weaker class-fiber sense (all conjugacy classes
   singleton). Hence finite-state nonabelian examples do satisfy short-
   conjugator control, but not all finite-state towers do.

6. **Ball injectivity/girth does not give short-conjugator control
   (RB32, PROVED/COMPUTATIONAL).** In `W_3`, the ball of radius 8 equals the
   free rank-2 ball (`13,121`), yet `X` and `X^{-1}` are genuinely conjugate
   (exact GAP `IsConjugate=true`; no unbounded representative search) and no
   conjugator of word length `<=10` exists. Thus `X` and `X^{-1}` (length 1,
   not free-conjugate) require conjugator length `>10`, giving a relation of
   length `>22` despite the ball being free through radius 8. `W_4` has the
   same free radius-8 ball, merges `X` and `X^{-1}` in the recursive wreath
   invariant, and also has no conjugator of length `<=10`. This is a concrete
   refutation of any attempt to infer short-conjugator control from girth or
   ball injectivity alone.

7. **Point-fiber control at moving levels remains open but is localized
   (RB32, COMPUTATIONAL/GOAL).** Exact composite fibers at `R=10`:
   alternating `W_4->W_3->W_2->W_1` gives `(N_point)=(1,32,2053)` for
   `W_4->W_3`, `W_4->W_2`, `W_4->W_1`; fixed-degree gives `(1,5,1484)`.
   The deepest projections are injective on the computed balls (`N=1`) while
   shallow `W_2->W_1` already has `N=1,452`. Finite-state degree does not
   force `N=1`: fixed-degree reproduces the shallow exponential fibers. No
   uniform bound beyond `N_i(R)<=|K_i cap B_{2R}|` or the ball-injectivity
   criterion is proved.

No claim below proves B-G1..B-G4, T, or F8. The proved new content is RB29 and
the counting obstructions in RB30/RB32; RB31 is a free-product theorem with a
finite-state realization; all tower and witness numbers are exact finite
computations or exact finite-group checks at the stated radii.

---

## RB29 — Composite point-fiber refinement and global class-mass bounds — PROVED

Let `pi:H->Q` be any surjection (e.g. a composite of a finite-level tower),
let `B subset H` be finite, `B'=pi(B)`, and put
\[
n_B(q)=|B\cap\pi^{-1}(q)|,\qquad
N_B^{\rm glob}=\max_{q\in B'}n_B(q).
\tag{RB29.1}
\]
Let `r_g^{glob}` denote the RB14 residual-loss ratio for the same surjection
`pi` (number of `H`-classes over `pi(g)` divided by the centralizer index in
the kernel quotient). Applying RB23 directly to `pi` gives, for every `g`,
\[
\boxed{\ F_H(g,B)\le
\sum_{q\in[\pi g]_Q\cap B'}\min(r_g^{glob},n_B(q))
\le\min(r_g^{glob},N_B^{\rm glob})F_Q(\pi g,B').\ }
\tag{RB29.2}
\]
Consequently
\[
\boxed{\ D_H(N_B^{\rm glob}P)\ge
\frac{D_Q(P)}{N_B^{\rm glob}}\quad(P\ge1).\ }
\tag{RB29.3}
\]
For a tower `G_0->...->G_s` with balls `B_i`, each composite fiber embeds
into a tuple of intermediate fibers, so
\[
\boxed{\ N_{0,s}^{\rm glob}\le\prod_{i=1}^s N_i^{\rm glob}.\ }
\tag{RB29.4}
\]
The composite hypothesis `N_{0,s}^{glob}<=e^{o(R)}` is therefore strictly
weaker than the product hypothesis `prod_i N_i<=e^{o(R)}` and yields the
P3'' package:
if `D_{G_s}(P(R))>=e^{-delta R}` and
`N_{0,s}^{glob}(R)<=e^{o(R)}`, then
\[
D_{G_0}\bigl(P(R)N_{0,s}^{glob}(R)\bigr)\ge e^{-(\delta+o(1))R}.
\tag{RB29.5}
\]
This is PROVED UNDER HYPOTHESES (RB23 density transfer plus RB9).

### Global class-lift maximum versus class ball mass

Let `M_{0,s}=max_D N_D` be the RB24 global class-lift maximum over bottom
classes `D` met by `B_s`. For each such `D`, let
\[
b_D(B):=\bigl|B\cap\pi_s^{-1}(D)\bigr|.
\tag{RB29.6}
\]
Every top class over `D` meets `B` in at least one element, and these subsets
are disjoint, so `N_D<=b_D(B)`. Hence
\[
\boxed{\ M_{0,s}\le \max_D b_D(B)\ \le\
\max_D |D\cap B_s|\,N_{0,s}^{\rm glob}.\ }
\tag{RB29.7}
\]
In particular, for finite `Q`, the class size `|D\cap B_s|` entering
(RB29.7) is at most the class size in `Q`. Thus global `M` is bounded both
by a quotient-class ball mass and by a class-size multiple of the point
fiber; neither controls the other pointwise (`M` can be smaller or larger
than `N` depending on how quotient elements distribute among classes).

### Exact composite-fiber data — COMPUTATIONAL

Target radius `R=10`, tower `W_4->W_1` (levels `j=1` is bottom `W_1=A_5`):

| model | level `j` | quotient classes | `M_{4,j}` | max class ball mass | `N_glob` |
|---|---:|---:|---:|---:|---:|
| alternating | `W_1` | 5 | 2,270 | 39,416 | 2,053 |
| alternating | `W_2` | 312 | 298 | 6,000 | 32 |
| alternating | `W_3` | 4,557 | 35 | 690 | 1 |
| fixed `d=5` | `W_1` | 5 | 701 | 28,276 | 1,484 |
| fixed `d=5` | `W_2` | 176 | 64 | 5,088 | 5 |
| fixed `d=5` | `W_3` | 1,375 | 16 | 2,906 | 1 |

Composite-vs-product point fibers for `W_4->W_1`:

| R | alternating product `prod N_i` | composite `N_glob` | overcount | fixed product | fixed composite | overcount |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 135 | 37 | 3.65x | 54 | 27 | 2.00x |
| 8 | 2,376 | 255 | 9.32x | 432 | 216 | 2.00x |
| 10 | 46,464 | 2,053 | 22.63x | 7,260 | 1,484 | 4.89x |

All 198 `M<=max class mass` checks and all 22 composite `N<=product N`
comparisons pass (`output/routeB5_audit.json`).

**Audit.** RB29.1-RB29.4 are finite counting. In (RB29.7), `b_D` counts ball
elements whose projection lies in the quotient conjugacy class `D`, whereas
`N_glob` counts over fixed quotient elements; no equality is claimed. The
composite point counts in the table use exact repeated permutation block
projection, not invariant fibers.

---

## RB30 — Shell-split counting refinement and finite-state/odometer obstructions — PROVED / COMPUTATIONAL

Retain `pi:H->Q`, `B subset B'`, `t_D(B)=#` top classes meeting `B` over
quotient class `D`, and the RB26 split `Delta f=A_new+A_split`.

### Exact formulas and bounds

Define
\[
\mathcal Q(B)=\{D\in{\rm Cl}(Q):D\cap\pi(B)\ne\varnothing\},\quad
\Delta_Q=|\mathcal Q(B')\setminus\mathcal Q(B)|.
\]
Then exactly
\[
\boxed{\
A_{\rm split}=\sum_{D\in\mathcal Q(B)}\bigl(t_D(B')-t_D(B)\bigr),\qquad
A_{\rm new}=\sum_{D\in\mathcal Q(B')\setminus\mathcal Q(B)}t_D(B').
\ }
\tag{RB30.1}
\]
In particular
\[
A_{\rm split}\ge \bigl|\{D\in\mathcal Q(B):t_D(B')>t_D(B)\}\bigr|.
\tag{RB30.2}
\]
Let
\[
\Lambda_{\rm new}(B'):=
\max_{D\in\mathcal Q(B')\setminus\mathcal Q(B)}t_D(B').
\]
Then `A_new<=Lambda_new Delta_Q`, hence
\[
\boxed{\ A_{\rm split}\ge \Delta f-\Lambda_{\rm new}\Delta_Q.\ }
\tag{RB30.3}
\]
For a wreath tower whose exact invariant has the recursive form
`I_H=(I_Q, L)` with `L` the multiset of `(cycle length, local A_m class)` of
return products, `A_split` is precisely the number of new `L`-profiles over
old `I_Q`-values. Thus every direct `A_split` proof must construct distinct
local return-product profiles; a mere quotient-class or fixed-suffix count
cannot suffice (RB26 suffix data).

### Binary odometer counterexample — PROVED

The binary odometer is a one-state? finite-state binary automaton
(`a=(1,a)sigma`, state set `{1,a}`) whose level-`m` finite action is the
cyclic group `C_{2^m}` generated by `a`. Take diagonal `R=2m`, `m>=6`.
Since `2R+2<2^{m-1}`, both balls `B_R(Q_m)` and the projection
`B_{R+2}(Q_m)->B_{R+2}(Q_{m-1})` are injective on cyclic intervals around
zero. Every element is a singleton conjugacy class. Therefore each shell
`R->R+2` has
\[
\Delta_Q=\Delta f=A_{\rm new}=4,\qquad A_{\rm split}=0,
\]
with `f(R)=2R+1`, shell ratio `(2R+5)/(2R+1)->1`, and
`N_glob=M=1`. This happens at every `m>=6` (positive density). Consequences:

- `A_split>=c f` at positive-density levels is false for finite-state towers
  even with injective balls and singleton classes.
- `A_new+A_split>= (p-1)f` with uniform `p>1` is false for finite-state
  towers without an exponential-growth/rate hypothesis.
- The class-fiber density P3'' condition is trivial here (`D_P=1`), showing
  density alone does not supply the shell growth needed for B-G1.

### Exact computed shell splits — COMPUTATIONAL

Targets `2m->2m+2`, `m=2,3,4` (alternating from RB26, fixed-degree newly
computed):

| model | m | `f_old->f_new` | `Delta_Q` | `A_new` | `A_split` | `A_split/f_old` | touched old classes |
|---|---:|---|---:|---:|---:|---:|---:|
| alternating | 2 | 16->55 | 0 | 0 | 39 | 2.44 | 5 |
| alternating | 3 | 174->913 | 100 | 384 | 355 | 2.04 | 49 |
| alternating | 4 | 1,107->6,665 | 3,644 | 4,350 | 1,208 | 1.09 | 317 |
| fixed `d=5` | 2 | 17->44 | 0 | 0 | 27 | 1.59 | 5 |
| fixed `d=5` | 3 | 67->314 | 67 | 126 | 121 | 1.81 | 37 |
| fixed `d=5` | 4 | 337->1,684 | 1,061 | 1,153 | 194 | 0.58 | 84 |

In fixed-degree `m=4`, `A_split=194<337=f_old`, so an `A_split`-only route
fails to give ratio `>1` at the last computed target; the growth is carried
by `A_new` (`1,153`). The RB30.3 upper/lower bounds are valid but vacuous at
`m=3,4` (`Lambda_new=20,11` alternating; `6,5` fixed), since the crude
`Lambda_new Delta_Q` vastly exceeds `Delta f`. Exact `A_split` remains the
only sharp shell quantity. **GOAL:** prove a positive-density lower bound for
`A_new+A_split`, or a structural lower bound for `A_split` in the wreath
model not contradicted by the odometer because it uses exponential growth of
the quotient/local layers.

---

## RB31 — Free-product conjugacy theorem and finite-state positive examples — PROVED / COMPUTATIONAL

### Free products of finite groups

Let `G=*_{j=1}^k F_j`, where each `F_j` is finite with finite symmetric
generating set and word length is the reduced normal-form factor length.
Every element `g in B_R(G)` has a unique reduced normal form
`g=u c u^{-1}` with `c` cyclically reduced (first and last syllables in
different factors) and `t=|u|`, `ell=|c|+2t<=R`. By the normal form theorem
for free products, conjugacy between cyclically reduced elements is by cyclic
permutation of syllables up to conjugacy inside a factor. For `C2*C2*C2`
(the factor groups have order 2, so no internal conjugacy remains):

- the number of reduced words of length `ell=m+2t` with reduced core length
  `m` is at most `C 2^{ell-t}` (choose prefix `u` and cyclically reduced
  core);
- the shell count is `3*2^{ell-1}`, so the fraction with `t>=L` contributes
  `O(R 2^{-L})` to the ball;
- choosing `L=ceil(2 log_2 R)` makes the exceptional mass `O(1/R)`. For a
  typical `g`, the cyclically reduced core has length `>=R-O(log R)`, so
  every conjugate in `B_R` has a conjugator of reduced length `O(log R)`.
  There are at most `C 2^{O(log R)}=poly(R)` such conjugators and at most
  `R` cyclic rotations, hence
  \[
  \boxed{\ |B_R(G)\cap[g]|\le O(R^3)\ }
  \tag{RB31.1}
  \]
  for a `1-O(1/R)` fraction of `B_R`.

Thus (RB31.1) is the free-product analogue of RB27. It is **PROVED** for all
free products of finite groups. Exact `C2*C2*C2` counts (**COMPUTATIONAL**):

| R | ball | classes | max fiber | `E[1/F]` | mass `<=4R` |
|---:|---:|---:|---:|---:|---:|
| 8 | 766 | 89 | 16 | 0.1162 | 1.000 |
| 10 | 3,070 | 255 | 32 | 0.0831 | 1.000 |
| 12 | 12,286 | 793 | 64 | 0.0645 | 0.9534 |

### Finite-state realization: Bellaterra

The 3-state binary Bellaterra automaton
`a=(c,c)sigma`, `b=(a,b)`, `c=(b,a)` is finite-state. Its three level
permutations are involutions (checked at levels 4-7). It is the standard
finite-state realization of `C2*C2*C2` (Route D/RB D9 uses this
identification). Finite-level balls match the free-product reduced-word ball
through radius 8 at level 7 (`766` elements); lower levels collapse earlier
(level 6 matches free through R=6, level 5 through R=4, level 4 through R=4).
Hence the Bellaterra group is a concrete nonabelian finite-state automaton
group satisfying short-conjugator/free-product conjugacy control at **all**
radii, and its conjugacy-ball fibers are `poly(R)`. The infinite binary
odometer is a second finite-state example in the weaker class-fiber sense:
all its conjugacy classes are singletons, so class-fiber density is 1 even
after word relations appear.

**Audit.** RB31.1 uses unique free-product normal forms, not a quotient
reflection assumption. In a quotient of `C2*C2*C2`, additional long relations
can still destroy short-conjugator control; the theorem applies to the
infinite Bellaterra group itself, not to arbitrary finite level quotients.

---

## RB32 — Long-conjugator witnesses and point-fiber control — PROVED / COMPUTATIONAL / GOAL

### Injective ball does not imply short conjugators

For `W_3` at radius 8, the exact ball size is `13,121`, equal to the free
rank-2 symmetric ball `1+4(3^8-1)/2`. The equality of radius-8 balls implies
that no two distinct reduced words of length `<=8` collide (girth exceeds 8;
the radius-9 ball is the first deficit). Exact GAP check:
\[
\mathrm{IsConjugate}(G_{W_3},X,X^{-1})=\texttt{true},
\]
with `|W_3|` approximately `3.9965e65`. Yet exhaustive BFS over the exact
`W_3` ball through depth 10 (`117,961` elements) finds no `h` satisfying
`h X = X^{-1} h`. Thus `X` and `X^{-1}` are `W_3`-conjugate, are not free-
conjugate, and every conjugator has word length at least 11 (in fact depth
<=12 also found none in the exploratory run). Writing the conjugator as a
reduced word of length `L>=11` gives a conjugacy relation whose unreduced
length is `2L+2`; regardless of possible boundary cancellation, no control
by a short conjugator is available. The free radius-8 ball therefore does
not supply short-conjugator control even for elements of length 1.

For `W_4`, the radius-8 ball is also the free ball (`13,121`); the exact
recursive wreath invariant identifies `X` and `X^{-1}`, and no conjugator of
length `<=10` exists in the exact radius-10 ball (`117,961`). This part is
subject to the general invariant-completeness caveat, whereas the `W_3`
conjugacy itself was independently verified by GAP.

The free rank-2 benchmark already had `1,387` conjugacy classes at `R=8`,
versus `913` for `W_3` and `1,107` for `W_4` invariants (B4 data). Hence
class merging happens without any word collision at radius 8.

### Point-fiber `N_i` criteria and diagnostics

The following are **PROVED** directly from RB23/RB29:

1. `N_i(R)=1` iff the projection is injective on `B_R`; equivalently, for a
   surjection on balls, `|B_R(G_{i-1})|=|B_R(G_i)|`.
2. If `girth(K_i)>2R`, then `N_i(R)=1` (RB23.7).
3. `N_i(R)<=|K_i cap B_{2R}(G_{i-1})|`.
4. Composite `N_{0,s}^{glob}<=prod_i N_i`, strictly in the table of RB29.

**COMPUTATIONAL** at `R=10`:
- alternating step `W_2->W_1`: `N=1,452`; `W_3->W_2`: `N=32`; `W_4->W_3`:
  `N=1*`; composite `W_4->W_1`: `2,053`.
- fixed-degree `d=5` step `W_2->W_1`: `N=1,452`; `W_3->W_2`: `N=5`;
  `W_4->W_3`: `N=1*`; composite `W_4->W_1`: `1,484`.
  (`*` equality of the two radius-10 balls certifies injectivity.)

Thus fixed finite degree and finite-state recursion do not prevent
exponential shallow point fibers; injectivity at the two deepest computed
adjacent levels is verified only through `R=10` and does not prove
asymptotic injectivity. **GOAL:** show `N_i(2m)=1` (or subexponential
composite `N_{0,i}^{glob}`) at positive-density moving levels in the tower,
or formulate the P3'' bottom density hypothesis directly at an intermediate
level where the moving quotient retains enough class rate. RB22's fixed-
window obstruction still blocks extrapolation from radius-10 data.

---

## RB33 — Moving-level global lift maxima and status of RB24/RB25 bounds — PROVED / COMPUTATIONAL / GOAL

RB24's global `M_{0,s}=max_D N_D` remains the exact worst-case class-lift
object. New structural bounds from RB29:
\[
\boxed{\ M_{0,s}\le \max_D b_D(B)
\le \max_D |D\cap B_s|\,N_{0,s}^{glob},\qquad
N_{0,s}^{glob}\le\prod_i N_i^{glob}.\ }
\tag{RB33.1}
\]
So both `M` and the product can be replaced by the single composite point
fiber / bottom class mass on the right. At `R=10`:
- alternating `W_4->W_1`: `M=2,270`, max class mass `39,416`,
  `N_glob=2,053`; shallow per-step product `N=46,464`.
- fixed-degree `d=5`: `M=701`, max class mass `28,276`, `N_glob=1,484`;
  product `N=7,260`.

These bounds are tight enough to show `M` is not controlled by `N` alone:
alternating `M=2,270>2,053=N_glob`. The quotient class-size factor is
essential.

Moving target maxima (global to `W_1`):

| model | `m=2,R=4` | `m=3,R=6` | `m=4,R=8` | `W_4,R=10` |
|---|---:|---:|---:|---:|
| alternating `M` | 5 | 62 | 355 | 2,270 |
| fixed `d=5` `M` | 5 | 27 | 125 | 701 |

Both grow exponentially in the computed window; the finite-degree tower is a
genuine finite-state recursion, reinforcing RB25 that finite-state/bounded-
degree axioms do not force subexponential moving `M`. `M` is bounded above
by class ball mass here, but that mass is itself exponential. Conversely the
odometer shows a finite-state moving tower with `M=1` at diagonal levels,
because its class growth is polynomial; so neither finite-state nor
small-`M` alone produces exponential top growth.

**Status.** P2_global (RB24) and the refined P3'' (RB29.5) remain **PROVED
UNDER HYPOTHESES**. The moving-level assertions needed for closure are
**GOAL**:
- B-G1: direct wreath/local positive-density shell-split bound (not supplied
  by odometer/`A_split` data).
- B-G2: short-conjugator/free-product control for the actual tower quotients
  or subexponential composite `N_{0,s}^{glob}`; Bellaterra shows such
  families exist, W3/W4 show injectivity alone does not imply it.
- B-G4: structural finite-state bound on moving `M` (or bottom class mass);
  current exact data grow and no general theorem follows from finite-state
  hypotheses.

## Explicit obstruction checklist (B5 additions)

1. **Composite vs product.** The product `prod N_i` overcounts global point
   fibers by 22.6x at alternating R=10 and 4.9x fixed; use `N_{0,s}^{glob}`
   in RB23/P3''.
2. **`M` is not `N`.** Alternating `M=2,270>N_glob=2,053`; the class mass
   bound (RB29.7) is the correct one.
3. **Odometer `A_split=0`.** Positive-density `A_split` lower bound is false
   for finite-state towers; uniform combined shell increment also fails
   without exponential-growth input.
4. **Fixed-degree `A_split` collapse.** At target `m=4`,
   `A_split=194<f_old=337`; growth is driven by `A_new=1,153`.
5. **Girth/conjugacy reflection.** `W_3` has a free radius-8 ball yet
   `X~X^{-1}` with no conjugator of length `<=10`; `W_4` has the same
   injective-ball/invariant-merge behavior. Fixed-radius girth data cannot
   bound conjugators.
6. **Point-fiber non-control.** Deep projections are injective through R=10
   in both towers, but shallow `N` reaches 1,452; fixed degree does not
   prevent this. Injectivity through finite R is not asymptotic.
7. **Free-product positive boundary.** `C2*C2*C2` (Bellaterra) satisfies
   poly-fiber short-conjugator control unconditionally, so a proof cannot
   rule out every finite-state group; it must separate free-product/virtually-
   free behavior from the non-virtually-free tower case.

## Audit conclusion

RB29, RB30.1-30.3, RB31.1, and the odometer statements are finite algebra,
normal-form, or counting proofs. The tower tables and shell splits are exact
computations of permutation balls and the recursive wreath invariant; all 54
shell identities and RB29 bounds pass (`output/routeB5_audit.json`). Point
fibers and composite projections use exact permutation arrays and do not rely
on invariant completeness. The `W_3` conjugacy of `X` and `X^{-1}` was checked
by an exact GAP `IsConjugate` query; no unbounded GAP representative search
was run. The `W_4` conjugator statement relies on the recursive invariant
being class-separating as in prior reports; if treated only as a class
function, it remains a diagnostic. No numerical or conditional package is
promoted to a proof of B-G1..B-G4, T, or F8.
