# Route C7 report: supercritical outer fusion, diameter/entropy reduction, inner-defect growth, and critical-depth ball growth beyond small levels

Date: 2026-12-17. Scope: continue Route C after C6, attacking the remaining
Route C gaps:
1. supercritical `n=Theta(R)` outer fusion control;
2. asymptotic bounds on inner class-size defect `M_N` for nonabelian
   derived layers;
3. finite-state structural upper bounds preventing `M_N/M_Q` exponential,
   or a collision/chief-layer term with subexponential max fibre;
4. critical-depth ball growth beyond small levels.

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** /
**COMPUTATIONAL** / **GOAL**. No shared docs were edited.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC7_asymptotic_bounds.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC7_diameter_entropy.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC7_inner_obstruction.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC7_asymptotic_bounds.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC7_diameter_entropy.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC7_inner_obstruction.json`
- this report.

Notation: fixed finite-state automaton with `r0` states and alphabet `a`,
level quotients `G_n <= W_n(a)`, symmetric ball `B_R=B_R(G_n)`,
`N normal in G_n`, `L_R=B_R cap N`, `d_N`, `c_N`, `F_N=d_N/c_N`,
`M_N=max N-class intersection with L_R`, `M_Q=max Q-class fibre in L_R`,
`o_N=[G_n:N C_{G_n}(N)]`.

## 1. Critical-depth ball growth: diameter/entropy criterion

### Theorem C7-1 (diameter + positive entropy => critical-depth growth) — PROVED
Let `G_n <= W_n(a)` and suppose along levels `n_j`:
- (D) `diam(G_{n_j}, S) <= C a^{n_j}` for an absolute `C>0`;
- (E) `log |G_{n_j}| >= gamma a^{n_j}` for a `gamma>0`.
Then with `R_j=C a^{n_j}` (geometric ratio `a`), we have
`a^{n_j}=R_j/C`, so the critical-depth condition `a^{n_j}<=C_0 R_j`
holds with `C_0=1/C`, and
\[
|B_{R_j}(G_{n_j})|=|G_{n_j}|\ge e^{(\gamma/C)R_j}.
\tag{1}
\]
Thus C5-2's critical-depth exponential ball hypothesis (4) holds with
`c=gamma/C`. Conversely, any critical-depth ball growth with
`a^{n_j}<=C_0 R_j` and `|B_{R_j}(G_{n_j})|>=e^{cR_j}` implies
`log|G_{n_j}|>=cR_j >= (c/C_0)a^{n_j}`, i.e. positive entropy (E).

Proof. A ball of radius at least the diameter is the whole group:
`|B_{C a^n}(G_n)|=|G_n|`. For the converse use
`B_{R_j} subset G_{n_j}`, so `log|G_{n_j}|>=log|B_{R_j}|>=cR_j`.
QED.

Equivalently, (D)+(E) is a sufficient structural package for C5-2; it
shows exactly what is needed beyond small levels: a diameter upper bound
linear in `a^n` and positive level-order entropy.

### Computational checks beyond small levels (`output/routeC7_diameter_entropy.json`)

**(a) Named branch levels 3,4 (exact full-radius BFS).**

| group | level | `a` | `|G_n|` | diameter | `a^n` | ball at `a^n` | entropy `ln|G|/a^n` | critical `log|B|/R` | `diam/a^n` |
|---|---|---|---|---|---|---|---|---|---|
| basilica | 3 | 2 | 64 | 8 | 8 | 64 | 0.520 | 0.520 | 1.00 |
| basilica | 4 | 2 | 4096 | 16 | 16 | 4096 | 0.520 | 0.520 | 1.00 |
| grig012 | 3 | 2 | 128 | 8 | 8 | 128 | 0.607 | 0.607 | 1.00 |
| grig012 | 4 | 2 | 4096 | 24 | 16 | 2936 | 0.520 | 0.499 | 1.50 |
| gs3 | 2 | 3 | 27 | 4 | 9 | 27 | 0.366 | 0.366 | 0.44 |
| gs3 | 3 | 3 | 2187 | 12 | 27 | 2187 | 0.285 | 0.285 | 0.44 |

Atlas entropy ratios (levels up to 6) remain positive for all named
families: basilica `0.347, 0.520, 0.520, 0.520, 0.498, 0.487`
(`n=1..6`), grig012 `0.347, 0.520, 0.607, 0.520, 0.477, 0.455`,
gs3 `0.366, 0.366, 0.285, 0.258, 0.249, 0.246`, hanoi3
`0.597, 0.719, 0.760, 0.774`.

**(b) A non-branch 2-state 3-letter finite-state automaton beyond small levels.**
`a2t_e18bc378b8` (`trans=[[1,2,1],[1,1,1]]`, `outs=['(1,2,3)','(2,3)']`)
has level orders `6, 324, 708588, 7412080755407364` for `n=1..4`
(recorded order bits `2, 8, 19, 52`; exact log2 approx. `2.585, 8.340, 19.435, 52.72`), growing like `exp(Theta(3^n))`. Exact BFS:
- `n=2`: order 324, diameter 10, critical radius `3^2=9`, ball at `R=9`
  is 323, entropy `0.642`, critical rate `0.642`;
- `n=3`: order 708588, diameter 21, critical radius `3^3=27`, ball at
  `R=27` is the full group 708588, entropy `0.499`, critical rate
  `0.499`; exact ball row at `R=21` already covers all 708588 elements;
- `n=4`: order entropy `ln|G_4|/3^4=0.451>0`; diameter not computed
  (would require BFS over `7.4e15` elements), so the diameter linearity
  condition (D) is the missing part for `n>=4`.

Thus critical-depth ball growth is not confined to small levels or to
branch groups: it holds exactly at `n=2,3` of a 2-state automaton with
positive entropy `~0.5`; extending it to all `n` reduces to the
diameter bound (D), which remains GOAL.

## 2. Supercritical `n=Theta(R)` outer fusion: unipotent rank bound

### Theorem C7-2 (unipotent rank bound for elementary abelian layers) — PROVED
Let `Q=G_n` be a finite `p`-group generated by `r0` elements and let
`N normal in Q` be elementary abelian of rank `m` over `F_p` with
`Q/N` abelian. Let `H=Q/(N C_Q(N))` be the conjugation action image on
`N`. Then `H` is an abelian `p`-group generated by `<=r0` elements, and
\[
|h|\ \big|\ p^{\lceil\log_p m\rceil}\le p m
\quad(h\in H),
\qquad
o_N=|H|\le(p m)^{r_0}.
\tag{2}
\]
Consequently
\[
F_N(R)\le o_N\le(p m)^{r_0}\qquad\text{for all }R.
\tag{3}
\]
In the supercritical scale `n=Theta(R)`, if the layer rank satisfies
`m=O(n)`, then
\[
F_N(R)\le O(R^{r_0}),
\tag{4}
\]
so supercritical outer fusion is polynomially controlled (subexponential
when `m=o(R)`).

Proof. Since `Q/N` is abelian and `N` is abelian, `N` acts trivially by
conjugation on `N` and the action factors through `H`, an abelian
quotient of `Q` generated by `r0` images of the state generators. `Q` is
a `p`-group, so `H` is an abelian `p`-group of linear automorphisms of
`N~=F_p^m`. Every `p`-element `h` in characteristic `p` is unipotent:
its only eigenvalue over `Fbar_p` is 1, so `(h-I)^m=0`. In characteristic
`p`, `h^{p^s}=I+(h-I)^{p^s}=I` for `p^s>=m`; therefore
`ord(h)<=p^{ceil log_p m}<=p m`. An abelian group generated by `r0`
elements of orders dividing `D` has order at most `D^{r0}`; hence
`|H|<= (p m)^{r0}`. C4-1(2) gives `F_N(R)<=o_N=|H|`. QED.

**Remarks and scope.** For `p=2` (binary tree quotient), `Q=G_n` is
always a 2-group; (2) applies whenever `N` is an elementary abelian
2-layer with abelian quotient. For general abelian `p`-groups of
exponent `p^e`, the automorphism-`p`-subgroup order is expected to
acquire an extra factor `p^{O(e)}`; under `e=o(n)` and `m=O(n)` this
would still be subexponential `exp(o(R))` at `n=Theta(R)`, but the
uniform Frattini-filtration bound is left as GOAL. For nonabelian `N`
the inner class-size defect `M_N` is not covered by C7-2.

**Checks** (`output/routeC7_asymptotic_bounds.json`):
- C3 lamplighter `Q_n`: `N=G_n'` elementary abelian 2-layer rank
  `m=n-1`, `r0=2`, exact `o_N=2^{ceil log2(n-1)}`; for `n=5..14` these
  are `4,8,8,8,8,16,16,16,16` and all satisfy
  `o_N <= (2m)^2` (`<=676` at `n=14`). In the supercritical regime
  `n~R`, the actual bound is `O(R^2)`.
- Fixed-alphabet metabelian atlas presentations: across 115
  fixed-alphabet metabelian presentations (levels `<=6`), the largest
  observed ratio `log2|G_n'|/n` is `1.58496` (`=log2 3`), i.e.
  `log2|N_n|=O(n)` uniformly in the sampled fixed-alphabet family; if
  `N_n` is elementary this gives rank `m=O(n)`. The growing-degree
  `wreath_tower` records have ratios `14–37` but are not fixed-alphabet
  finite-state automata. This supports `m=O(n)` as an empirical
  structural fact, not an asymptotic theorem for all fixed alphabets.

## 3. Inner class-size defect `M_N`: critical data, centers, asymptotics

### Computational data (`output/routeC7_inner_obstruction.json` and C6 outputs)
- **High-order a2t level 2** (`a2t_e18bc378b8`, order 324, `N=G'` order
  81 nonabelian, 17 `N`-classes, 8 `Q`-orbits on `N`):
  at critical radius `R=3^2=9`, `L_R=N` (81), `d_N=17`, `c_N=8`,
  `F_N=2.125`, average `M_N=4.76`, max `M_N=9`, max `Q`-fibre `36`
  (44% of the layer in one class). Thus the nonabelian inner defect and
  uneven max fibre appear also outside branch groups, in a 2-state
  finite-state automaton with fast level-order growth.
- **Branch levels**: C6 data give critical `M_N` jumps from level 3 to
  level 4:
  basilica `1 -> 16` (critical radius `8 -> 16`), full `N` class max
  `1 -> 16`; grig012 `2 -> 27` at critical radius `16` and full max
  `2 -> 32`.
- **Centers of nonabelian derived layers** (level 4/3): basilica4
  `|N|=256`, `|Z(N)|=4` (`log ratio 0.25`); grig012 level4 `|N|=512`,
  `|Z(N)|=4` (`0.222`); gs3 level3 `|N|=243`, `|Z(N)|=27` (`0.6`).
  Small centers show that derived layers are far from abelian, but do
  not by themselves force large `M_N` (large class counts could keep
  max class size small).

### Asymptotic status
No general upper or lower asymptotic bound on `M_N` is proved.
The measured growth (`1->16`, `2->32` level 3 to 4) is consistent with
exponential `M_N(R_crit)` at critical depth, which would make C5-2(ii)
fail in nonabelian branch layers; it could also be a small-level
transient. Proving `M_N(R_crit)=exp(o(R_crit))` would close C5-2 for
nonabelian derived layers; constructing a finite-state family with
provably exponential `M_N` would show the layer-mass-to-class route
cannot work without a chief-series refinement. **GOAL.**

## 4. Max-fibre/collision status and finite-state obstructions

- C6-2's exact criterion remains:
  `c_N(L_R) >= |L_R|/M_Q(R) >= |L_R|^2/Sigma_Q(R)`, where
  `M_Q(R)=max Q-class fibre`. C6 data at critical radius:
  basilica4 max fibre `64/256` (25%), grig012 level4 `98/382` (26%),
  a2t_e18bc378b8 level2 `36/81` (44%). Large max fibres make the
  collision/chief-layer lower bound weak; no exponential collision term
  with subexponential max fibre is proved in general.
- C6-1 (Zsigmondy/prime smoothness) still gives the finite-state
  obstruction to the cyclotomic transitive-action mechanism
  (`r<=a-1` or `r=6,a>=7`), and C7-2 gives a supercritical polynomial
  bound for elementary abelian abelian layers when `m=O(n)`.
- Combining C6-1 + C7-2: for fixed-alphabet finite-state automata, the
  cyclotomic C4/C5 phenomenon is blocked at both ends:
  * small-rank elementary abelian abelian layers cannot act transitively
    on `N\{0}` at unbounded rank (Zsigmondy);
  * at supercritical `n=Theta(R)` with rank `m=O(n)`, the unipotent
    action image has order only `poly(R)`;
  * at critical depth `a^n=O(R)`, C5-1 bounds `o_N` polynomially.
  The remaining escape for exponential outer fusion is a supercritical
  layer whose rank is superlinear in `n` (or non-elementary exponent
  growing with `n`), plus nonabelian inner defect `M_N/M_Q`.

## 5. Adversarial audit

1. **Diameter condition (D) is unproved in general.** C7-1's equivalence
   reduces critical-depth ball growth to `diam(G_n)<=C a^n` plus positive
   entropy. Exact diameters are verified only for small levels (`n<=4`)
   and `a2t_e18bc378b8` levels 2,3. Level-4 `a2t` and all higher branch
   levels lack exact diameter computation; the atlas entropy ratios are
   short-level data, not an asymptotic lower bound.
2. **C7-2 scope.** It needs `Q=G_n` to be a `p`-group and `N` elementary
   abelian with `Q/N` abelian. For non-binary alphabets `W_n(a)` is not a
   `p`-group though specific automaton quotients may be (e.g. GS3);
   non-elementary abelian `N` needs an extra Frattini/exponent bound
   which is only sketched; nonabelian `N` is outside its scope.
3. **Supercritical rank hypothesis `m=O(n)`.** Verified only in the
   sampled fixed-alphabet metabelian atlas levels (`<=6`) and the
   C3 lamplighter; a general proof that derived layers of fixed
   finite-state metabelian groups have linear rank is not given.
   Growing-degree wreath towers violate it and are not fixed-state.
4. **n=Theta(R) vs n>>R.** C7-2 gives polynomial in `R` only when
   `n=Theta(R)` (and `m=O(n)`). For `n>>R` it gives `poly(n)`, which may
   exceed `poly(R)`; metric-access/depth could still limit fusion, but
   that is not proved here.
5. **Inner defect data are non-asymptotic.** Level 3->4 jumps in `M_N`
   may be transient; center sizes alone do not imply large max classes
   (extraspecial-type examples have small max class despite small
   center). No asymptotic `M_N` theorem is claimed.
6. **Max fibre versus average.** C7-2/C5-1 control outer fusion `F_N`
   (number of `N`-classes per `Q`-class), not max `Q`-fibre `M_Q`;
   C6-2 examples show `M_Q` can exceed `\bar M_N F_N` (e.g. a2t level2
   max fibre 36 vs `M_avg F_N ~4.76*2.125=10.1`). Collision bounds need
   `M_Q` itself subexponential.
7. **a2t_e18bc378b8 level 4.** Only order entropy is computed; no
   diameter/ball data at `n=4`. The order `7412080755407364` is taken
   from the atlas level table (order_text), not recomputed.
8. **No closure.** C-MH1', C-MH2a, C-MH2b remain open; in particular
   supercritical `m` superlinear, asymptotic `M_N/M_Q`, and max-fibre
   collision terms are unresolved.

## 6. Status summary

- **PROVED:** Theorem C7-1 diameter+positive-entropy => critical-depth
  ball growth (and converse entropy necessity); Theorem C7-2 unipotent
  rank bound `o_N<= (p m)^{r0}`, polynomial supercritical outer fusion
  `O(R^{r0})` when `n=Theta(R)` and `m=O(n)`.
- **PROVED UNDER HYPOTHESES:** C7-2 supercritical corollary under
  `G_n` p-group, `N` elementary abelian, `Q/N` abelian, rank `m=O(n)`;
  potential exponent-`p^{o(n)}` extension under a Frattini-filtration
  hypothesis (not fully written).
- **COMPUTATIONAL:** exact small-level diameters/critical balls and
  atlas entropy ratios (levels up to 6); exact level-2,3 balls and
  diameters of the 2-state 3-letter high-order automaton
  `a2t_e18bc378b8`; its level-4 order entropy; atlas fixed-alphabet
  metabelian derived-log2/n slopes (`<=1.585`); exact critical inner
  defect and max fibre for `a2t_e18bc378b8` level 2; branch derived
  centers.
- **GOAL:** general diameter upper bound `diam(G_n)=O(a^n)`; asymptotic
  bounds on `M_N` and `M_Q`; max-fibre collision/chief-layer term with
  subexponential `M_Q`; supercritical layers with rank superlinear in
  `n` or growing exponent; closure of C-MH1'/C-MH2a/C-MH2b.
