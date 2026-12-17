# Route C8 report: diameter obstruction and saturation-avoiding criteria, abelian/nonabelian layer fusion, and the second-derived chief-layer criterion

Date: 2026-12-17. Scope: Route C follow-up to C7 on the three open gates
C-MH1' (metric access / saturation-avoiding levels), C-MH2a (ball-local
fusion and nonabelian inner defect / max `Q`-fibre), and C-MH2b
(collision/chief-layer term and subexponential fusion). Only light
single-threaded finite computations were used. No shared docs were edited.

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** /
**COMPUTATIONAL** / **COMPUTATIONAL CERTIFICATE** / **GOAL**.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC8_metric_growth.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC8_abelian_layers.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC8_collision_criterion.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC8_metric_growth.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC8_abelian_layers.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC8_collision_criterion.json`
- this report.

Notation as in C5-C7: fixed finite-state Mealy automaton with `r0` states
and alphabet `a`, font of infinite group `G`, level quotients `G_n<=W_n(a)`
with level map `pi_n:G->G_n`, symmetric ball `B_R(G_n)`, `Q=G_n`,
`N normal in Q`, `L_R=B_R(Q) cap N`, `d_N`, `c_N`, `F_N=d_N/c_N`,
`M_N(R)=max` inner `N`-class intersection with `L_R`,
`M_Q(R)=max` `Q`-class fibre in `L_R`,
`Sigma_Q(R)=sum_C |C cap L_R|^2`, `o_N=[Q:N C_Q(N)]`,
`H_V=[Q:C_Q(V)]` for an abelian quotient `V` of `N`, and
`Q''=(Q')'`, `N'=[N,N]`.

## 1. C-MH1': obstruction to a diameter bound and saturation-avoiding criteria

### Lemma C8-1 (level ball domination) — PROVED
For every `n,R>=0`,
\[
B_R(G_n)=\pi_n(B_R(G)),\qquad |B_R(G_n)|\le |B_R(G)|.
\tag{1}
\]
Proof. Every word of length `<=R` in the images of the state generators
of `G_n` lifts to the same word in `G`, so `B_R(G_n) subset pi_n(B_R(G))`;
the reverse inclusion follows from the homomorphism and length
non-increase. QED.

Consequently, if `G` has subexponential word growth
(`log|B_R(G)|=o(R)`), then uniformly in `n` and as `R->infinity`,
\[
\log |B_R(G_n)|\le \log |B_R(G)|=o(R).
\tag{2}
\]
Hence the critical-depth ball-growth hypothesis C5-2(4)
`log|B_{R_j}(G_{n_j})| >= c R_j` with `c>0`, `R_j->infinity` cannot hold
for any subexponential-growth group, at any levels or radii.

### Corollary C8-1a (obstruction to `diam(G_n)<=C a^n`) — PROVED (literature input)
Let `G` have subexponential word growth and positive level entropy along
unbounded levels `n_j`:
`log|G_{n_j}| >= gamma a^{n_j}`, `gamma>0`. Then for every constant `C>0`,
\[
\operatorname{diam}(G_{n_j},S_n) > C a^{n_j}
\quad\text{for all sufficiently large }j.
\tag{3}
\]
Indeed, if `diam(G_{n_j})<=C a^{n_j}`, then
`|G_{n_j}|=|B_{diam}(G_{n_j})|<=|B_{C a^{n_j}}(G)|`. Since
`diam>=log|G_{n_j}|/log(2r0+1)->infinity`, (2) with any
`c<gamma/(2C)` contradicts `log|G_{n_j}|>=gamma a^{n_j}>= (gamma/C) diam`.
QED.

**Explicit obstruction: the first Grigorchuk group.** The first
Grigorchuk group has intermediate (subexponential) word growth
(Grigorchuk 1984; recorded in the Route D correction D5), and is a
regular branch group over a finite-index subgroup, so its level quotients
have positive entropy `log|G_n| = Theta(2^n)=Theta(a^n)`. Atlas data
confirm the positive ratio `log|G_n|/2^n` at levels `1..6`:
`0.347, 0.520, 0.607, 0.520, 0.477, 0.455` (natural log). By (3),
`diam(G_n)/2^n` is unbounded along infinitely many levels and C7-1's
diameter hypothesis (D) fails for this finite-state automaton with
positive level entropy. **Status: PROVED under the standard literature
facts (intermediate growth; regular branch/positive level entropy); the
subexponential growth alone already proves the failure of C5-2(4).**

This does **not** refute C7-1 as a sufficient criterion nor Route C for
exponential-growth groups: the obstruction uses `beta=0`. It shows that
no diameter bound `diam(G_n)=O(a^n)` follows from finite-state structure
plus positive level entropy alone; a proof for exponential-growth groups
must use exponential growth quantitatively.

### Theorem C8-2 (saturation-avoiding hierarchy) — PROVED
For a fixed `0<theta<=1`, define the quantile radius
\[
r_\theta(G_n):=\min\{R:|B_R(G_n)|\ge \theta |G_n|\}.
\]
Consider the following sufficient hypotheses for SD (all along levels
`n_j` with bounded gaps, equivalently after passing to consecutive
levels when they hold for all large `n`):

- **(H1 = C7-1 D+E)** `diam(G_{n_j})<=C a^{n_j}` and
  `log|G_{n_j}|>=gamma a^{n_j}`.
- **(H2 = theta-ball + entropy)** `r_theta(G_{n_j})<=C a^{n_j}` and
  `log|G_{n_j}|>=gamma a^{n_j}` for some fixed `theta>0`.
- **(H3 = critical ball growth)** there are geometric radii `R_j`
  (`R_{j+1}<=C_0 R_j`) with `a^{n_j}<=C R_j` and
  `log|B_{R_j}(G_{n_j})|>=kappa R_j`.
- **(H4 = layer mass)** as in H3, for some normal `N_j normal in G_{n_j}`,
  `log|B_{R_j}(G_{n_j}) cap N_j|>=kappa R_j`.

Then
\[
(H1)\Longrightarrow(H2)\Longrightarrow(H3),\qquad (H4)\Longrightarrow(H3),
\tag{4}
\]
and each of H3/H4 (with the fusion control of C5-2/C8-8) gives SD.

Proof. H1 is H2 with `theta=1`. For H2, take `R_j=C a^{n_j}`; then
`|B_{R_j}(G_{n_j})|>=theta|G_{n_j}|>=theta e^{gamma a^{n_j}}`, so
`log|B_{R_j}|>= gamma a^{n_j}+log theta >= (gamma/2)a^{n_j}
=(gamma/(2C))R_j` for `a^{n_j}` large. H4 implies H3 because the layer
ball is contained in the full ball. H3 is exactly C5-2(4). QED.

H2 is the **saturation-avoiding** replacement for H1: it requires only a
fixed positive fraction `theta` of the level group inside radius `C a^n`,
not full saturation `R>=diam`. It is strictly weaker than H1 already at
finite levels (see the computational table: `grig012` level 4 has
`diam=24>a^n=16`, so H1 with `C=1` fails, while `|B_16|=2936=0.717|G|`,
so H2 holds with `theta=1/2`). H3/H4 are weaker still and need no group
fraction or saturation at all.

**Audit correction to C7-1 wording.** C7-1 writes `R_j=C a^{n_j}` as
having geometric ratio `a`. That requires `n_{j+1}-n_j` bounded (or
consecutive levels); for arbitrary unbounded gaps the ratio is
`a^{n_{j+1}-n_j}`. The geometric-radius condition must be stated
explicitly, or H1/H2 assumed for all large consecutive `n`. The proof
otherwise is unchanged.

### Computational metrics at critical depth — COMPUTATIONAL
From `output/routeC8_metric_growth.json` (exact BFS):

| group | level | `a` | `|G|` | diam | `a^n` | `|B_{a^n}|` | fraction | `log|B|/a^n` | diam/`a^n` |
|---|---|---|---|---|---|---|---|---|---|
| basilica | 3 | 2 | 64 | 8 | 8 | 64 | 1.000 | 0.520 | 1.00 |
| basilica | 4 | 2 | 4096 | 16 | 16 | 4096 | 1.000 | 0.520 | 1.00 |
| grig012 | 3 | 2 | 128 | 8 | 8 | 128 | 1.000 | 0.607 | 1.00 |
| grig012 | 4 | 2 | 4096 | 24 | 16 | 2936 | 0.717 | 0.499 | 1.50 |
| gs3 | 2 | 3 | 27 | 4 | 9 | 27 | 1.000 | 0.366 | 0.444 |
| gs3 | 3 | 3 | 2187 | 12 | 27 | 2187 | 1.000 | 0.285 | 0.444 |
| a2t_e18bc378b8 | 2 | 3 | 324 | 10 | 9 | 323 | 0.997 | 0.642 | 1.111 |

Thus `grig012` level 4 and `a2t_e18bc378b8` level 2 both have
`diam>a^n` (H1 with `C=1` fails) yet H2/H3 hold with positive rate.
The scan of the other atlas `automata2t` representatives at small levels
found no unsaturated case beyond these (`output/routeC8_metric_growth.json`,
`a2t_scan_small`, cap 3000); this is a small-group scan only.

**Remaining status.** A proof of H1, H2, H3 or H4 for exponential-growth
finite-state groups is **GOAL**. Lemma C8-1 also gives a necessary bound
on the diameter constant: if `G` has growth rate `beta=lim log|B_R(G)|/R`
and level entropy `gamma a^n`, then D+E implies `C>=gamma/beta` (because
`|G_n|<=|B_{Ca^n}(G)|`). No proof or general finite-state counterexample
to D for exponential-growth groups is claimed.

## 2. C-MH2a: fusion beyond elementary-abelian layers and nonabelian inner defect

### Theorem C8-3 (abelian `p`-group layer extension of C7-2) — PROVED
Let `Q` be a finite `p`-group generated by `r0` elements, `N normal in Q`
an abelian `p`-group of rank `m=dim_{F_p}(N/pN)` and exponent dividing
`p^e` (`e>=1`), and suppose `Q/N` is abelian. Let
`H=Q/(N C_Q(N))=o_N` be the action image on `N`. Then:
1. `H` is an abelian `p`-group generated by `<=r0` elements.
2. Every `h in H` satisfies
   \[
   \operatorname{ord}(h)\ \big|\ p^{\lceil\log_p m\rceil+e-1}
   \le m p^e.
   \tag{5}
   \]
3. Consequently
   \[
   o_N=|H|\le (m p^e)^{r_0},
   \tag{6}
   \]
   and for every `R`,
   \[
   F_N(R)\le o_N\le (m p^e)^{r_0},
   \qquad
   M_Q(R)\le o_N\le (m p^e)^{r_0}.
   \tag{7}
   \]

Proof. Since `N` is abelian, `N<=C_Q(N)`; `Q/N` abelian gives `H` a
quotient of `Q/N`, hence abelian and generated by `<=r0` images of the
generators. Every `h in H` is a `p`-automorphism of `N`. On
`N/pN ~ F_p^m`, `h` is unipotent: `(h-1)^m=0`, so
`h^{p^s}` acts trivially on `N/pN`, where `s=ceil log_p m`. Put
`psi=h^{p^s}`. Then `(psi-1)(N) subset pN`. Any endomorphism
`f:N->N` with `f(N) subset pN` has the form `f=pB`: on each cyclic
summand generator `x` of order `p^{e_i}`, `f(x)=p y` with
`p^{e_i-1}f(x)=0`, hence `p^{e_i}y=0`, so `B(x)=y` respects relations
and defines an endomorphism. Thus `psi=I+pB`. In `End(N)`, which is
annihilated by `p^e`, the binomial expansion gives
\[
(I+pB)^{p^{e-1}}
=I+\sum_{k\ge1}\binom{p^{e-1}}{k}p^k B^k=1,
\]
because `v_p(binomial(p^{e-1},k))=e-1-v_p(k)` for
`0<k<p^{e-1}`, so every exponent of `p` is
`>=e-1+(k-v_p(k))>=e`. Hence `psi` has order dividing `p^{e-1}` and `h`
has order dividing `p^{s+e-1}`. Since `p^s<=p m`, this is `<=m p^e`.
The abelian group `H` generated by `<=r0` elements of order dividing
`D=p^{s+e-1}` has order `<=D^{r0}<= (m p^e)^{r0}`, giving (6).

For (7), `F_N(R)<=o_N` is C4-1(2). For `M_Q(R)`: the `Q`-class of
`x in N` is the `Q`-orbit `x^Q`, of size `[Q:C_Q(x)]`. Since `N` is
abelian and `C_Q(N)` centralizes `x`, one has
`N C_Q(N)<=C_Q(x)`, so `|x^Q|<=o_N`; every intersection of `x^Q` with
`L_R` has size `<=|x^Q|<=o_N`. QED.

**Consequences.** For `e=1` this is C7-2 (with `p^s<=pm`). For general
`e`, at supercritical `n=Theta(R)` the outer fusion `F_N(R)`, the max
`Q`-fibre `M_Q(R)`, and the global outer index `o_N` are polynomial in
`R` whenever `m,e=O(n)` (or subexponential when `(m p^e)^{r0}=e^{o(R)}`).
This removes the elementary-abelian and exponent-one restrictions of
C7-2 for abelian layers. It also sharpens the C7 audit note on max
`Q`-fibres: for abelian `N`, C7-2's index bound already bounds `M_Q(R)`,
not merely the average fusion `F_N`.

### Computational certificate for the automorphism order bound — COMPUTATIONAL CERTIFICATE
`output/routeC8_abelian_layers.json`, `abelian_aut_checks`: for
`p=2,3`, `e=1,2,3`, `m=2,3`, 25 random upper-unitriangular matrices mod
`p^e` plus the upper Jordan block all satisfy
`ord(h) <= p^{ceil log_p m + e - 1}`; the maximum observed order equals
the bound in all 12 parameter sets (for example `p=2,m=3,e=3`: bound
`2^{2+2}=16`, observed 16; `p=3,m=2,e=3`: bound `3^{1+2}=27`, observed
27). The theorem itself is the proof; the computation checks sharpness
on these small ranks.

### Theorem C8-4 (bounded nilpotency-class quotient extension) — PROVED
Let `Q` be a finite `p`-group generated by `r0` elements, `N normal in Q`
elementary abelian of rank `m` (or abelian of rank `m` and exponent
`p^e`), and suppose `Q/N` is nilpotent of class at most `c`. Then the
action image `H=Q/(N C_Q(N))` is a `p`-group of class at most `c`
generated by `<=r0` elements, all of whose elements have order dividing
`D=p^{\lceil\log_p m\rceil+e-1}<=m p^e`. Therefore
\[
o_N=|H|\le D^{B(r_0,c)}
\le (m p^e)^{B(r_0,c)},\qquad
B(r_0,c)=\sum_{i=1}^{c} r_0^i,
\tag{8}
\]
and again `F_N(R)<=o_N` (all `N`) and `M_Q(R)<=o_N` (abelian `N`).

Proof. `H` is a quotient of `Q/N`, hence class `<=c`, generated by at
most `r0` elements. Every `h in H` is a `p`-automorphism of `N`, hence
unipotent, with order dividing `D` as in C8-3. The lower central factors
`gamma_i(H)/gamma_{i+1}(H)` are abelian and generated by the basic
commutators of weight `i` in `r0` generators, at most `r0^i` of them, each
of order dividing `D`. Hence each factor has order `<=D^{r0^i}` and
multiplying `i=1..c` gives (8). QED.

For `c=1`, `B(r0,1)=r0` recovers the abelian-quotient bound. For fixed
`c,r0` and supercritical `n=Theta(R)` with `m,e=O(n)`, (8) is polynomial
in `R`. Extension to quotient classes `c=c(n)` growing with `n` is open
and would require growing `B(r0,c)`.

### Proposition C8-5 (nonabelian inner-defect and max-fibre bounds) — PROVED
Let `Q` be finite, `N normal in Q`. For every `x in N`:
1. `x^N subset x N'`, hence `|x^N|<=|N'|`, so globally and on balls
   \[
   M_N(R)\le |N'|.
   \tag{9}
   \]
2. The action of `Q` on the set of `N`-classes in `N` has image of order
   at most `o_N`, so each `Q`-class is a union of at most `o_N`
   `N`-classes. Hence
   \[
   M_Q(R)\le o_N\,M_N(R)\le o_N\,|N'|.
   \tag{10}
   \]
3. If `V=N/N'` and `H_V=[Q:C_Q(V)]`, then `Q`-classes project to
   `H_V`-orbits in `V`, giving the stronger bound
   \[
   M_Q(R)\le |N'|\,H_V\le |N'|\,o_N
   \tag{11}
   \]
   (the last inequality holds because `N C_Q(N)<=C_Q(V)`).
Proof. (9): `N/N'` abelian means every `N`-conjugate of `x` differs
from `x` by an element of `N'`. (10): `N` acts trivially on its set of
`N`-classes (inner conjugation) and `C_Q(N)` acts trivially, so the
image has order `<=o_N`. (11): `N` acts trivially on `V=N/N'`, so the
action kernel contains `N`; if `y=q x q^{-1}`, then `yN'=q.(xN')`, and
the orbit of `xN'` has size `<=H_V`; each `N'`-coset has `|N'|`
elements. QED.

### Theorem C8-6 (trivial outer fusion does not control inner fusion) — PROVED, with small computational certificate
For every prime `p` and `m=p^e`, let
\[
W_m=C_p\wr C_m=B\rtimes C_m,\qquad B=C_p^m,
\]
with cyclic shift `sigma` of order `m`, generated by the shift `a` and a
single lamp `b` at coordinate `0`. Let `Q_m=W_m x C_p`. Then:
1. `W_m` is a 2-generated finite `p`-group of order `p^m m`; `Q_m` is a
   3-generated `p`-group generated by a fixed number `r0=3` of elements.
2. `W_m'=B_0={v in B: sum_i v_i=0}` has order `p^{m-1}`.
3. For `x=(v,sigma)` (or any element whose `C_m`-component has order
   `m`), the `W_m`-conjugacy class of `x` lies in the fibre over `sigma`
   and has the form `(v+B_0,sigma)`, of cardinality `p^{m-1}`. Hence
   \[
   M_N(W_m)=\max_x |x^{W_m}|=p^{m-1}=|W_m'|.
   \tag{12}
   \]
4. In `Q_m`, choose `N=W_m`. Then `Q_m/N ~= C_p` is abelian, the action
   of `Q_m` on `N` is inner (the extra `C_p` is central), and
   `N C_{Q_m}(N)=Q_m`, so
   \[
   o_N=1,\qquad F_N(R)=1\quad\text{for all }R,
   \qquad M_Q(R)=M_N(R)\le p^{m-1},
   \tag{13}
   \]
   with equality at full layer `L=N`. Thus `o_N=1` and `F_N=1`, while
   the inner class size and max `Q`-fibre are `p^{m-1}=|N|/p^{e+1}`,
   exponential in `log_p|N|=m+e` and nearly linear in `|N|`.

Proof. `W_m` is generated by `a,b`: conjugates `a^k b a^{-k}` are the
coordinate lamps. `W_m` has order `p^m m`. With composition
`(v,k)(w,l)=(v+sigma^k w,k+l)`, conjugating `(v,sigma)` by `(w,0)`
gives `(v+w-sigma w,sigma)`, and as `w` ranges over `B` the vectors
`w-sigma w` run through `B_0`; this gives the whole coset `v+B_0`.
Conjugating by `(0,sigma^l)` sends `v` to `sigma^l v`, which stays in
the same `B_0`-coset because `sigma^l v-v in B_0`. Hence the class has
size `|B_0|=p^{m-1}` (and is exactly the fibre `v+B_0` over `sigma`).
The remaining claims follow from Proposition C8-5 and the central direct
factor. QED.

**Computational certificate** (`output/routeC8_abelian_layers.json`,
`wreath_counterexample`; algebra `(v,k)` in `C_p^m semidirect C_m`):
`p=2,m=2`: order 8, 2-generated, `k(N)=5`, max class 2;
`p=2,m=4`: order 64, `k(N)=13`, max class 8;
`p=2,m=8`: order 2048, `k(N)=56`, max class 128;
`p=3,m=3`: order 81, `k(N)=17`, max class 9; in every case
`max class = p^{m-1}` and `o_N=1`, `F_N=1`.

**Meaning.** C7-2's polynomial outer fusion bound for abelian layers
cannot be extended to nonabelian `N` by any bound depending only on
`o_N`, `F_N`, or the number of generators: `o_N=F_N=1` coexists with
inner defect `p^{m-1}`. Any Route C control for nonabelian derived
layers must bound the inner defect/`N'` itself. The family is abstract
finite `p`-groups, not finite-state level quotients; see the audit.

### Branch/nonbranch exact layer data — COMPUTATIONAL
From `output/routeC8_abelian_layers.json` (full layers plus critical
radius; `Q=G`, `N=G'`, `N2=G''`, `H_V=[Q:C_Q(N/N2)]`, `o_N` exact):

| group | `|Q|` | `|N|` | `|N2|` | `o_N` | `H_V` | full `M_N` | full `M_Q` | crit `c_N` | crit `M_Q` | crit `M_N` |
|---|---|---|---|---|---|---|---|---|---|---|
| basilica L3 | 64 | 8 | 1 | 4 | 4 | 1 | 4 | 4 | 4 | 1 |
| basilica L4 | 4096 | 256 | 16 | 16 | 4 | 16 | 64 | 15 | 64 | 16 |
| grig012 L3 | 128 | 16 | 2 | 8 | 4 | 2 | 4 | 6 | 4 | 2 |
| grig012 L4 | 4096 | 512 | 32 | 8 | 8 | 32 | 128 | 17 | 98 | 27 |
| gs3 L2 | 27 | 3 | 1 | 1 | 1 | 1 | 1 | 3 | 1 | 1 |
| gs3 L3 | 2187 | 243 | 3 | 9 | 9 | 3 | 27 | 23 | 27 | 3 |
| a2t_e18bc378b8 L2 | 324 | 81 | 9 | 4 | 4 | 9 | 36 | 8 | 36 | 9 |

For every nonabelian example here, **full `M_N=|N'|=|G''|` exactly**
(`16=16`, `32=32`, `3=3`, `9=9`), and `M_Q<=|N'| H_V` holds (equality
for basilica4, gs3 L3 and a2t L2; grig4 has `128<=32*8=256`). Thus the
structural bound (9)/(11) is tight on these small layers and the outer
index `o_N` does not control the inner defect. All levels are tiny;
no asymptotic claim follows (see audit).

## 3. C-MH2b: chief-layer bound, second-derived criterion, and collision audit

### Proposition C8-7 (chief-layer class and max-fibre bounds) — PROVED
Let `Q` be finite, `N normal in Q`, `V=N/N'`, and suppose `Q/N` is
abelian (e.g. `N=Q'`). Put `H_V=[Q:C_Q(V)]` (with `N<=C_Q(V)`).
Then `H_V<=|Q/N|`, and for every `R`:
\[
M_Q(R)\le |N'|\,H_V,
\tag{14}
\]
\[
c_N(L_R)\ \ge\ \frac{|L_R|}{|N'|\,H_V}.
\tag{15}
\]
Proof. (14) is Proposition C8-5(3). For (15), let `pi:N->V=N/N'`.
If `x,y in L_R` are `Q`-conjugate, `pi(y)` lies in the `Q`-orbit of
`pi(x)`, which has size `<=H_V`. Therefore the number of `Q`-classes in
`L_R` is at least the number of `Q`-orbits meeting `pi(L_R)`, which is
at least `|pi(L_R)|/H_V`. Since every fibre of `pi` has size `|N'|`,
`|pi(L_R)|>=|L_R|/|N'|`. QED.

For `N=Q'` we have `V=Q'/Q''` and the bound reads
\[
c_{Q'}(L_R)\ge \frac{|L_R|}{|Q''|\,H_V},
\qquad
M_Q(R)\le |Q''|\,H_V.
\tag{16}
\]
Comparing with C5-3, `c_N=|L|/(Mbar_N F_N)`: C5-3 needs the average
inner class size; (16) replaces it by the global second-derived order
`|Q''|`, and `H_V<=o_N`.

### Theorem C8-8 (critical-depth second-derived criterion) — PROVED UNDER HYPOTHESES
Let `G` be a finite-state automaton over alphabet `a` with `r0` states,
`Q=G_n<=W_n(a)`, and let
\[
Q=G_n,\quad N=G_n',\quad Q''=G_n''.
\]
Suppose levels/radii satisfy the critical-depth condition `a^n<=C R`
and one of the exponential-mass hypotheses H3 or H4 of C8-2 (in
particular H1 or H2 under bounded level gaps). Then:
1. `H_V<=|Q/N|=|Q^{ab}|<=exp(W_n(a))^{r0}<=L_a^{nr0}`. At critical
   depth `n<=log_a(CR)`, so
   \[
   H_V\le (CR)^{r_0\alpha_a},\qquad
   \alpha_a=\frac{\log L_a}{\log a}.
   \tag{17}
   \]
2. For every radius `R`,
   \[
   c_{Q'}(B_R(Q)\cap Q')\ \ge\
   \frac{|B_R(Q)\cap Q'|}{|Q''|\,(CR)^{r_0\alpha_a}}
   \quad\text{at critical depth }a^n\le CR.
   \tag{18}
   \]
3. If in addition, along the chosen levels/radii,
   \[
   \log |G_n''|=o(R),
   \tag{19}
   \]
   then exponential layer mass (H4) or exponential level-ball mass (H3,
   using RC3-2 to pass from the ball at `R` to `Q'`-mass at `2R`)
   implies
   \[
   c_{Q'}\bigl(B_{2R}(Q)\cap Q'\bigr)\ge
   \exp\bigl((\kappa-o(1))R\bigr),
   \tag{20}
   \]
   hence `E_cl^Q(B_{2R})` is exponential along geometric radii and SD
   holds, giving T by RC2/RB7.

Proof. For `N=Q'`, `Q/N=Q^{ab}` is abelian generated by `r0` elements
whose orders divide `exp(G_n)<=E_n<=L_a^n`. An abelian group generated by
`r0` elements of order dividing `L_a^n` has order `<=L_a^{nr0}`, and
`L_a^n=(a^n)^{\alpha_a}<=(CR)^{\alpha_a}`. Since `N<=C_Q(V)`,
`H_V<=[Q:N]=|Q^{ab}|`, proving (17). Then (18) is (16).

For (19), if `|B_R(Q) cap Q'|>=e^{kappa R}`, then (18) with `|Q''|
=e^{o(R)}` and `H_V=poly(R)` gives (20) at radius `R` (or with `2R`
if the input is the full ball via RC3-2). The radii stay geometric and
the critical-depth inequality `a^n<=C R<=C'(2R)` persists. RC2-2/RB7
promote to exponential conjugacy growth. QED.

**Equivalent C5-3 formulation.** Using C5-3 directly, `|x^N|<=|N'|`
gives `Mbar_N<=|Q''|`, while C5-1 gives
`F_N(R)<=o_N<=L_a^{nr0}<=poly(R)` at critical depth, so
`c_{Q'}(L_R)>=|L_R|/(|Q''|poly(R))`, the same conclusion. The chief-layer
route has the extra advantage of the explicit max-fibre bound (14).

**Status and scope.** Unconditional for finite-state level quotients at
critical depth **provided** the single asymptotic hypothesis
`log|G_n''|=o(R)` holds (and an exponential ball/layer mass hypothesis
H3/H4). For abelian `G_n'` (`G_n''=1`) the hypothesis is automatic and
this recovers the critical-depth abelian-derived reduction in arbitrary
alphabet (via p-group/finite-state exponent bounds). For nonabelian
branch layers the hypothesis is open: small-level ratios
`log|G_n''|/R_crit` are `0.173` (basilica4), `0.217` (grig4),
`0.041` (gs3 L3), `0.244` (a2t L2 level2); they are constants, not
decaying, and basilica/grig `|G''|` jumps from level 3 to 4 (`1->16`,
`2->32`). No asymptotic proof or refutation is claimed. **GOAL.**

### Collision criteria and the C6-2 direction correction — PROVED audit
For a fibre partition `L=disjoint union C`, `l_C=|C|`, `M_Q=max l_C`,
`Sigma_Q=sum l_C^2`, Cauchy-Schwarz and the elementary bound
`Sigma_Q<=M_Q|L|` give
\[
c_N(L)\ \ge\ \frac{|L|^2}{\Sigma_Q(L)}
\ \ge\ \frac{|L|}{M_Q}.
\tag{21}
\]
Combining with (14),
\[
c_N(L)\ \ge\ \frac{|L|^2}{\Sigma_Q}
\ \ge\ \frac{|L|}{M_Q}
\ \ge\ \frac{|L|}{|N'|\,H_V}.
\tag{22}
\]
**Correction.** C6-2 in `docs/agent_routeC6_report.md` and the repeated
sentence in `docs/agent_routeC7_report.md` print the reversed chain
`c_N >= |L|/M_Q >= |L|^2/Sigma_Q`. The direction is false; the correct
chain is (22). Explicit witness: basilica L4 at `R=16` has `|L|=256`,
`M_Q=64`, `Sigma_Q=10422`, `c_N=15`, so `|L|/M_Q=4.0` but
`|L|^2/Sigma_Q=6.288` and `4.0>=6.288` is false. The max-fibre bound is
the weaker of the two, not the stronger. Both are valid lower bounds;
only the displayed ordering in the reports is wrong. (This report does
not edit the shared docs.)

**Subexponential fusion criterion.** (22) and (14) show:
- If the *max* `Q`-class fibre `M_Q(R)` is `exp(o(R))`, the collision
  bound gives exponential classes from exponential `|L_R|`.
- Structurally, it suffices that `|N'| H_V=exp(o(R))`. At critical depth
  `N=Q'`, `H_V=poly(R)` automatically by C8-8(17), so the sole remaining
  requirement is **`|G_n''|=exp(o(R))`** (or directly `M_N(R)=exp(o(R))`
  via C5-3).
- Subexponential *outer* fusion alone is insufficient: Proposition
  C8-6/Theorem C8-6 gives `o_N=1`, `F_N(R)=1` for all `R`, with
  `M_N=M_Q=p^{m-1}` and exact class count growing exponentially in `m`
  (`k(N)=5,13,56` for `(p,m)=(2,2),(2,4),(2,8)`), while the max-fibre
  bound `|L|/M_Q=p m` and chief bound `|L|/(|N'|H_V)=p m` stay only
  linear in `m`. Thus outer fusion gives no control of inner class size
  or of the collision denominator.

### Computational collision/chief checks — COMPUTATIONAL
From `output/routeC8_collision_criterion.json`:

| group | `R` | `|L|` | exact `c_N` | Cauchy `|L|^2/Sigma` | `|L|/M_Q` | chief `|L|/(|N'|H_V)` | Cauchy/exact |
|---|---|---|---|---|---|---|---|
| basilica L4 | 16 | 256 | 15 | 6.288 | 4.000 | 4.000 | 0.419 |
| grig012 L4 | 16 | 382 | 17 | 6.428 | 3.898 | 1.492 | 0.378 |
| gs3 L3 | 27 | 243 | 23 | 11.965 | 9.000 | 9.000 | 0.520 |
| a2t_e18bc378b8 L2 | 9 | 81 | 8 | 3.709 | 2.250 | 2.250 | 0.464 |

All chain inequalities (22) hold exactly in these rows. The Cauchy
bound is `0.38-0.52` of exact `c_N`, and the max-fibre/chief bounds are
weaker still (`0.23-0.39` of exact). In the wreath family
`p=2,m=8`: order 2048, exact `k_N=56`, Cauchy bound 21.40, max-fibre
and chief bound 16, all with `F_N=1`. These are exact small computations;
they illustrate the looseness but are not asymptotic lower bounds.

## 4. Status summary

- **PROVED:** Lemma C8-1 (ball domination `|B_R(G_n)|<=|B_R(G)|`);
  Corollary C8-1a (subexponential growth + positive entropy forces
  unbounded `diam(G_n)/a^n`; Grigorchuk obstruction under standard
  literature facts); Theorem C8-2 (H1=>H2=>H3, H4=>H3 saturation-avoiding
  hierarchy); Theorem C8-3 (abelian `p`-group layer unipotent order bound
  and max-fibre `M_Q<=o_N`); Theorem C8-4 (bounded nilpotency-class
  quotient extension); Proposition C8-5 (`M_N<=|N'|`,
  `M_Q<=o_N|N'|`, `M_Q<=|N'|H_V`); Theorem C8-6 (wreath `p`-group family
  with `o_N=F_N=1` and inner class `p^{m-1}`); Proposition C8-7
  (chief-layer bound `c_N>=|L|/(|N'|H_V)`); collision direction audit
  (21)-(22).
- **PROVED UNDER HYPOTHESES:** Theorem C8-8 (critical-depth
  second-derived criterion: H3/H4 + `log|G_n''|=o(R)` => SD/T, with
  `H_V<=L_a^{nr0}<=poly(R)` proved unconditionally at critical depth).
- **COMPUTATIONAL:** exact diameters/fractions/critical rates for named
  branch levels and `a2t_e18bc378b8` level 2; small `automata2t` scan;
  exact branch layer orders `|G|,|G'|,|G''|`, `o_N`, `H_V`, `M_N`,
  `M_Q`, collision sums and all bound checks; wreath family exact class
  counts and max classes for four parameter pairs.
- **COMPUTATIONAL CERTIFICATE:** small-rank checks of the abelian
  `p`-group automorphism order bound (all 12 parameter sets, sharp
  equality); exact verification of `M_N=|N'|` and `o_N=F_N=1` in the
  wreath family.
- **GOAL:** diameter or H2/H3/H4 proof for exponential-growth
  finite-state groups; control of `log|G_n''|=o(a^n)` at critical depth
  for nonabelian branch layers; general nonabelian supercritical fusion;
  closure of C-MH1'/C-MH2a/C-MH2b.

## 5. Adversarial audit

1. **Grigorchuk obstruction uses literature and subexponential growth.**
   Lemma C8-1 is elementary, but the explicit Grigorchuk failure of
   `diam(G_n)=O(2^n)` uses the standard literature facts that the first
   Grigorchuk group has intermediate growth and regular-branch positive
   level entropy. Atlas levels `1..6` confirm positive entropy but are
   not a proof of the all-`n` asymptotic. It is not a counterexample for
   exponential-growth groups, which are the Route C target.
2. **Bounded level gaps in C7-1/C8-2.** C7-1's claim that `R_j=C a^{n_j}`
   has geometric ratio `a` requires bounded level gaps (or consecutive
   levels). H2 to H3 inherits the same caveat; the report states it
   explicitly. Arbitrarily sparse levels would not give geometric radii
   without an additional assumption.
3. **Diameter constant must be large enough.** Ball domination implies
   that if `G_n` has entropy `gamma a^n` and `G` has growth rate `beta`,
   then a diameter bound with constant `C<gamma/beta` is impossible.
   This is a necessary condition, not a proof of the bound.
4. **C8-3 lifting step and sharpness.** The proof that an endomorphism
   `f:N->N` with image in `pN` equals `pB` is written coordinatewise on
   cyclic summands; it holds for finite abelian `p`-groups. The
   computational certificate tests only `m<=3`, `e<=3`, `p<=3`, and
   upper-unitriangular matrices on `(Z/p^e)^m`; it does not test all
   abelian `p`-groups. The bound `(m p^e)^{r0}` is useful at supercritical
   `n=Theta(R)` only when `m p^e` is polynomial/subexponential in `n/R`;
   `m=O(n)` remains an empirical finite-state fact (C7), not proved.
5. **C8-4 class bound is very coarse.** `B(r0,c)=sum r0^i` grows
   rapidly in `c`; the theorem is only meaningful for fixed quotient class
   `c` (constant relative to `n,R`). No statement is made for nilpotency
   class growing with `n`.
6. **Wreath counterexample is abstract finite groups.** The family
   `Q_m=C_p wr C_{p^e} x C_p` is 3-generated with fixed `r0=3`, but it is
   not shown to be a level-quotient tower of a fixed finite-state
   automaton. It proves a group-theoretic obstruction (outer fusion alone
   cannot control inner fusion) but does not refute the hope that
   finite-state towers satisfy additional constraints such as
   `log|G_n''|=o(a^n)`. Branch levels `<=4` are consistent with
   `M_N=|G''|` but do not establish asymptotics.
7. **Second-derived equality on branch data is small-level.** The exact
   equalities `M_N=|N'|` at basilica4, grig4, gs3 L3, a2t L2 are
   observations on groups of orders `<=4096` at levels `<=4`. They do not
   prove `M_N=|G_n''|` in general or any asymptotic growth rate.
8. **Theorem C8-8 has an unproved essential hypothesis.** `log|G_n''|=
   o(R)` is open for nonabelian derived layers. The small critical ratios
   (`0.17-0.24`) are constants and even increase from level 3 to 4 for
   binary branch groups; no extrapolation is justified. Without this
   hypothesis C8-8 gives only the exact bound (18), not SD/T.
9. **Chief/collision bounds are loose.** In the exact rows the Cauchy
   bound is only `0.38-0.52` of `c_N`; the max-fibre/chief bounds are
   `0.23-0.39` of `c_N`, and in grig4 the chief bound is `0.088` of
   `c_N`. The wreath family shows the max-fibre bound can remain linear
   in `m` while the exact class count grows exponentially in `m`.
   Bounds are valid but not asymptotically sharp.
10. **C6-2/C7 reversal is a real correction.** The printed inequality
    `c_N >= |L|/M_Q >= |L|^2/Sigma_Q` is false in the tested branch rows
    (basilica L4: `4.0 < 6.288`). The correct inequality is (21). Since
    shared docs were not edited here, the proof ledger/maintainers should
    record this correction when synchronizing.
11. **No closure.** C-MH1', C-MH2a and C-MH2b remain open. The report
    replaces diameter by saturation-avoiding criteria, extends unipotent
    fusion bounds to abelian `p`-layers and bounded-class quotients,
    proves a sharp abstract obstruction for nonabelian inner fusion, and
    reduces the critical-depth nonabelian layer problem to the single
    condition `log|G_n''|=o(R)` plus H3/H4 growth, but none of these
    proves that condition or the exponential-growth metric hypotheses.
