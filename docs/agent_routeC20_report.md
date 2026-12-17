# Route C20 report: abelian-subgroup index lifting in branch towers, exclusion of `o_{Q'}=4`, and exact gate statements

Date: 2026-12-17. Scope: Route C20 follow-up to C19. Light
single-threaded computations only; no shared docs edited.

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** (standard
literature branch facts) / **COMPUTATIONAL** / **COMPUTATIONAL
CERTIFICATE** / **GOAL**.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC20_centralizer_lifting.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC20_o4_exclusion.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC20_centralizer_lifting.json`
- `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC20_o4_exclusion.json`
- this report.

Total compute time: ~1.7 s (`centralizer_lifting`) + 0.03 s
(`o4_exclusion`), single-threaded, nice.

---

## 1. All-`n` centralizer-of-subgroup route: recursive lifting and index growth

Recall C19-1: for finite `Q`, normal `N`, `L_R=B_R(Q) cap N`, and any
subgroup `A<=N`,
\[
|x^N|\le [N:A]\quad(x\in C_N(A)),
\]
hence
\[
d_N(L_R)\ge \frac{|L_R\cap C_N(A)|}{[N:A]},\qquad
c_N(L_R)\ge\frac{|L_R\cap C_N(A)|}{[N:A]\,o_N}.
\tag{1}
\]
The earlier C19 sufficient statement stressed `[N:A]o_N` subexponential.
The following results show (for the three branch towers) that for
*abelian* `A` the index does **not** stay bounded or subexponential at
critical depth; it grows at least exponentially in `R=d^n`.
Nevertheless, because `|A|` itself grows exponentially, (1) can still
produce an exponential quotient if the numerator rate beats the index
rate; the exact missing obligation is isolated in (C20-R3) below.

### Theorem C20-1 (section-power lifting of maximal abelian index) — PROVED
Let `G_n` be finite level quotients (degree `d^n`) and let
`H_n <= G_n` be subgroups fixing the first level with injective section
map `psi_n:H_n -> G_{n-1}^d`. Suppose
\[
H_{n-1}^{d}\ \le\ \psi_n(H_n)
\tag{2}
\]
for all `n >= n_0` (where `H_{n-1}^d <= G_{n-1}^d` is the coordinate
power). Put
\[
M_n:=\max\{|A|:A\le H_n \text{ abelian}\},\qquad
I_n:=\frac{|H_n|}{M_n}.
\tag{3}
\]
Then
\[
M_n\le c_n M_{n-1}^d,\qquad
I_n\ge I_{n-1}^d,\qquad
c_n:=\frac{|H_n|}{|H_{n-1}|^d}.
\tag{4}
\]
In particular, if `I_{n_0}=:I_0>1`, then
\[
I_n\ \ge\ I_0^{\,d^{\,n-n_0}}\qquad(n\ge n_0).
\tag{5}
\]
Proof. Identify `H_{n-1}^d` with its preimage `K_n <= H_n` under
`psi_n`; `K_n` is normal in `H_n` when `H_{n-1}` is normal in `G_{n-1}`
(as in the applications below). Let `A<=H_n` be abelian. Then
`A cap K_n` is abelian in `K_n ~= H_{n-1}^d`. An abelian subgroup of a
direct product of `d` copies of `H_{n-1}` projects into a product of `d`
abelian subgroups of the factors, so
`|A cap K_n| <= M_{n-1}^d`. Also `A/(A cap K_n)` injects into
`H_n/K_n`, of order `c_n`; hence `|A|<=c_n M_{n-1}^d`, giving the first
inequality in (4). Since `|H_n|=c_n|H_{n-1}|^d`, the second follows.
Iterating gives (5). QED.

**General finite-state formulation (exact hypotheses).** For a
self-similar finite-state group `G` with level quotients `G_n`, the
centralizer route needs a sequence of subgroups `A_n<=N_n` with
`N_n normal in G_n`, satisfying the following recursive obligations:

- **(C20-R1) Subgroup embedding.** Either `A_{n-1}^d <= psi(A_n)` (or
  more generally `K_{n-1}^d <= psi(K_n)` for a bounded/subexponential
  index characteristic branch subgroup `K_n<=N_n`) so that lifted
  abelian subgroups remain abelian and inside `N_n`.
- **(C20-R2) Index/size trade-off.** `[N_n:A_n]` and
  `|B_{R_n} cap C_{N_n}(A_n)|` must satisfy
  `log|B_{R_n} cap C_{N_n}(A_n)| - log[N_n:A_n] - log o_{N_n} >= c R_n`
  (see C20-2 below). Subexponential index is sufficient but **not
  necessary**: numerator and denominator may both be exponential, with
  numerator rate strictly larger.
- **(C20-R3) Metric/word-length access.** One must prove the lifted
  subgroups `A_n` (or their centralizers) contribute exponentially many
  elements at radius `R_n` in the level word metric. Branch tower
  containments give algebraic lifting; they do not by themselves bound
  the word length of the lifted products. This is the main open metric
  obligation.
- **(C20-R4) Outer fusion.** At critical depth `d^n<=C R_n`,
  `o_{N_n} <= poly(R_n)` already follows from C5-1/C8-3 for `p`-group
  quotient towers; for nonabelian quotient towers an analogue is needed.

### Corollary C20-1a (Basilica: no abelian subgroup of subexponential index) — PROVED
For Basilica `B`, C12-4 proves
`psi(B' cap St(1)) >= B' x B'`. Passing to level quotients `G_n=B_n`,
`N_n=G_n'` gives (2) with `d=2` for all `n` (the quotient map sends
`G'` onto `G_n'`). The small-level computation
(`output/routeC20_centralizer_lifting.json`) verifies:
- `|N_3|=8` is abelian, `|N_4|=256`, and `N_3 x N_3 <= psi(N_4)`
  (index `4`);
- `I_4=4` exactly: `N_4` has an abelian subgroup of order `64`, and
  all seven index-2 subgroups of `N_4` are nonabelian (a certificate
  via the Frattini quotient `N_4/Phi(N_4) ~= C_2^3`), so no abelian
  subgroup of order `128` or `256` exists.

Hence by C20-1,
\[
I_n\ge 4^{2^{n-4}}=2^{2^{n-3}} \qquad (n\ge4),
\tag{6}
\]
so every abelian `A<=G_n'` satisfies
\[
[G_n':A]\ \ge\ 2^{2^{n-3}}.
\tag{7}
\]
At the critical radius `R=2^n`,
\[
\log_2[G_n':A]\ \ge\ \frac{R}{8},\qquad
[G_n':A]\ \ge\ 2^{R/8}=\exp\!\bigl((\ln2/8)R\bigr).
\tag{8}
\]
Thus **no abelian subgroup of the Basilica derived layer has
bounded or subexponential index at critical depth**; the naive
"slow-index abelian `A`" branch of C19-1 is dead for Basilica.

Note: at `n=4,R=16`, the lifted `A_4=N_3 x N_3` has order `64`, index
`4`, and lies in `B_16`, giving `d_N>=64/4=16` (C19). The index
`2^{R/8}` alone does not rule out (1) because `|A_n|` can also be
exponential; see (C20-2) and the metric obligation (C20-R3).

### Corollary C20-1b (Grigorchuk: index growth for the branching subgroup `K`) — PROVED UNDER HYPOTHESES
Let `K=< (ab)^2>^G` be the standard finite-index branching subgroup of
the first Grigorchuk group (`[G:K]=16`, `[G':K]=2`; D5-2/D9 literature).
The computation verifies at levels `3,4`:
- `K_3` is abelian of order `8`; `K_3^2 <= psi(K_4)`; `|K_4|=256`;
- `I^K_4=4` exactly (abelian subgroup of order `64`; all seven index-2
  subgroups of `K_4` nonabelian);
- `[N_n:K_n]=2` at `n=3,4`; and `N_{n-1}^2 <= psi(N_n)` **fails** at
  `n=4` (so one must use `K`, not `N=G'`).

Assuming the standard regular-branch property gives
`K_{n-1}^2<=psi(K_n)` all `n`, C20-1 yields
\[
I^K_n\ge I^K_4^{\,2^{n-4}}=2^{2^{n-3}}.
\tag{9}
\]
Since `[N_n:K_n]<=2` for all `n` (from `[G':K]=2`, and index `2`
already at level `3`), every abelian `A<=N_n` satisfies
`|A|<=2 M^K_n`, hence
\[
I^N_n=\frac{|N_n|}{M^N_n}\ge \frac{2|K_n|}{2M^K_n}=I^K_n\ge 2^{R/8}
\quad(R=2^n).
\tag{10}
\]
So the same conclusion holds for Grigorchuk derived layers: the
maximal abelian index is at least `exp((ln2/8)R)` at critical depth
(conditional on the standard all-`n` regular-branch fact for `K`).

### Corollary C20-1c (GS3: index growth in `G_n'`) — PROVED UNDER HYPOTHESES
GS3 is regular branch over `K=G'` (index `9`; A8/A9/D15-1). The
computation verifies `N_2^3 <= psi(N_3)` (`|N_2|=3`, `|N_3|=243`).
At level `3`, `N_3` is nonabelian of order `3^5` and has an abelian
subgroup of order `81=3^4`; since no proper subgroup of order between
`81` and `243` exists, `I_3=3` exactly. Assuming the standard all-`n`
regular-branch containment `N_{n-1}^3<=psi(N_n)`, C20-1 gives
\[
I_n\ge 3^{3^{n-3}}\qquad(n\ge3).
\tag{11}
\]
At the critical radius `R=3^n`,
\[
\log_3[N_n:A]\ge \frac{R}{27},\qquad
[N_n:A]\ge 3^{R/27}=\exp\!\bigl((\ln3/27)R\bigr).
\tag{12}
\]
Again no abelian subgroup has subexponential index at critical depth.

### C20-2 (centralizer-rate criterion, removing the subexponential-index restriction) — PROVED
Suppose there are geometric radii `R_j`, levels `n_j`, normal
`N_j<=G_{n_j}`, and subgroups `A_j<=N_j` such that
\[
\log|L_{R_j}\cap C_{N_j}(A_j)|-\log[N_j:A_j]-\log o_{N_j}
\ \ge\ cR_j
\tag{13}
\]
for some `c>0` and all large `j` (all logs natural; equivalently
`|L_{R_j} cap C_{N_j}(A_j)| >= [N_j:A_j]\,o_{N_j}\,e^{cR_j}`). Then by
C19-1,
\[
c_N(L_{R_j})\ge e^{cR_j},
\tag{14}
\]
so `E_cl^{G_{n_j}}(B_{R_j})>=e^{cR_j}` and SD/T follows via RC2-2.
In particular:
- the sufficient condition `[N:A]o_N` subexponential is recovered but
  is not necessary;
- if (13) holds then also `|L_{R_j}\cap N_j|>=|L_R\cap C_N(A)|` is
  exponential, so H4 (layer mass) and H3 (critical ball growth) hold
  automatically (C8-2).
This criterion is the clean target for the centralizer route; (C20-R3)
(metric access of a lifted `A_j`/centralizer with rate exceeding the
index rate) is the exact missing all-`n` statement for Basilica,
Grigorchuk and GS3.

---

## 2. Priority 2: exclusion of `o_{Q'}=4` for finite 2-groups — PROVED

### Theorem C20-3 (`o_{Q'} != 4` in a 2-group) — PROVED
Let `Q` be a finite 2-group with `N=Q'` nonabelian and
`C=C_Q(N)`. Then
\[
o_N=[Q:N C_Q(N)]\neq4.
\tag{15}
\]
Combined with C14-1 (`H=Q/(N C)` is noncyclic, hence `|H|>=4` in a
2-group), this proves
\[
\boxed{\ o_{Q'}\ge8\ }
\tag{16}
\]
for every finite 2-group with nonabelian derived subgroup. This closes
the `p=2, o_{Q'}=4` question left open in C16-C19 and explains the
negative full order-256 scan without needing an order-512 scan.

Proof. Assume `o_N=4`; then `H=Q/(NC) ~= V_4`. Choose lifts `t_1,t_2`
of a basis of `H`, and write
`t_i^2=n_i c_i` (`n_i in N`, `c_i in C`), `z=[t_1,t_2] in N`, with
the convention `[x,y]=x^{-1}y^{-1}xy`, so `x^g=g^{-1}xg` and
`[x,y]=x^{-1}x^y`.

By C17-1, with `Phi=Phi(N)` and `M=N/(Z(N)Phi(N))`, the module `M` is
the unique 2-dimensional module
\[
M=\mathrm{span}_{\mathbb F_2}\{z,w\},\qquad
uz=vz=w,\quad uw=vw=0,
\tag{17}
\]
where `u=alpha_1-1`, `v=alpha_2-1` are the conjugation actions of
`t_1,t_2`. Thus `u=v` as endomorphisms of `M`, `u^2=0`, and
`(1+u)^2=1`. C18-1's square identity gives
\[
v(n_1)=u(n_2)=w
\quad\Longrightarrow\quad
n_1,n_2\in z+\mathrm{span}\{w\}\ \text{in }M.
\tag{18}
\]
(Indeed `[t_1^2,t_2]=[t_1,t_2]^{t_1}[t_1,t_2]` maps to `uz=w`, while
`[t_1^2,t_2]=[n_1c_1,t_2]` maps to `v(n_1)` because
`[c_1,t_2]\in Z(N)`.)

Now use the **third** lift `s=t_1t_2` (the third nontrivial coset of
`H=V_4`). Since `alpha_s=(1+u)^2=1` on `M`, `s` acts trivially on `M`.
Since `H` has exponent 2, `s^2 in NC`; write `s^2=n_{12}c_{12}` with
`n_{12}\in N`, `c_{12}\in C`. Using `t_2t_1=t_1t_2 z^{-1}` (from
`z=[t_1,t_2]`) and the equality `z^{-1}=z` in `M` (exponent 2), we
compute modulo `Z(N)Phi(N)`:
\[
s^2=t_1t_2t_1t_2
=t_1^2\,(t_2 z^{-1}t_2^{-1})\,t_2^2
\equiv n_1+n_2+z+v(z)=n_1+n_2+z+w\in M.
\tag{19}
\]
Since `n_1,n_2 in z+span{w}`, (19) gives
\[
n_{12}\in\{z,\ z+w\}\quad\Longrightarrow\quad
u(n_{12})=w\ne0.
\tag{20}
\]
On the other hand, with `[x,y]=x^{-1}y^{-1}xy` one has the exact identity
\[
[s^2,t_1]=[s,t_1]^s\,[s,t_1].
\tag{21}
\]
Here `[s,t_1] in Q'=N`. Because `s` acts trivially on `M=N/(ZPhi)`,
conjugation by `s` fixes the class of `[s,t_1]` in `M`. Since `M` is
abelian of exponent 2, the right side of (21) maps to `0` in `M`.
For the left side, use `s^2=n_{12}c_{12}`, that `c_{12}` centralizes
`N`, and `[c_{12},t_1]\in C\cap N=Z(N)` (valid because `[C,t]\subseteq
C\cap N` and `C\cap N=Z(N)`); modulo `ZPhi` the commutator equals
`[n_{12},t_1]`, whose image in `M` is `u(n_{12})=w\ne0`. This contradicts
the image `0`. Hence `o_N!=4`. QED.

### Computational verification — COMPUTATIONAL CERTIFICATE
`scripts/routeC20_o4_exclusion.py` (`output/routeC20_o4_exclusion.json`)
independently verifies:
- the `F_2[u,v]`-module enumeration: among the 7 ideals of
  `F_2[u,v]/(u^2,v^2)`, the cocycle conditions survive only in module
  dimensions `1` (excluded by C16-1) and `2`; in dimension `2` one has
  `u=v`, `u(z)=w`, `u^2=0`;
- all four lift choices `n_1,n_2 in {z,z+w}` give
  `n_{12}=n_1+n_2+z+w in {z,z+w}` and `u(n_{12})=w!=0`, while the
  identity (21) forces image `0`, for every choice;
- the commutator identities
  `[x^2,y]=[x,y]^x[x,y]` and `[x,y^2]=[x,y][x,y]^y` in the chosen
  convention hold on 50 random pairs in `S_5`.

**Audit scope of C20-3.** The argument uses only C16-1/C17-1/C18-1 and
the standard commutator identities above; it is independent of any
order-512 search (none was run). The key new step is the third coset
`s=t_1t_2`, whose square has residue `z` or `z+w` in `M` and whose
action on `M` is trivial because both `alpha_1,alpha_2` induce the same
transvection in characteristic 2. No signs are ambiguous because
`M` has exponent 2.

---

## 3. Priority 3: H2/H2-o, deep lower-central strata, and C12-3

### 3.1 H2/H2-o and the `B_8` separation caveat — status and exact missing conditions
No new proof or non-product obstruction of H2/H2-o was obtained beyond
the C20-2 synthesis. The exact sufficient conditions remain:
- **Approximate-kernel criterion C11-1:** for `R_j=C a^{n_j}`,
  `log|B_{2R_j}(G) cap St_G(n_j)|=o(a^{n_j})` plus entropy matching;
- **Second-moment criterion C12-2:** `log Col_{n_j}(R_j) <=
  log|B_{R_j}(G)|+o(a^{n_j})` plus entropy matching;
- **Centralizer-rate criterion C20-2:** (13) directly yields
  exponential finite-level classes and hence SD via RC2-2, bypassing
  H2/H2-o, but still leaves the metric obligation (C20-R3).
- **Exact separating-depth alternative (C17-2):** to certify
  `B_R(G)=B_R(G_M)` one needs
  `St_G(M) cap B_{2R}(G)={1}`, i.e. shortest nonzero kernel word `>2R`.

The Basilica `B_8` quotient observation is unchanged: `|B_8(G_M)|` at
depths `8,9,10,11` is `7543,7544,7545,7545` (C17/C18). Equality at
depths 10 and 11 is **not** separation, since the required kernel-word
bound is `>16`, not observed; C13-3's depth-10 numbers remain quotient
lower approximants only. H2/H2-o remain **GOAL**.

### 3.2 Deep lower-central strata — exact missing condition
For `Q=G_n`, `N=Q'`, C12-1 gives
\[
d_N(L_R)\ge\sum_{j\ge2}\frac{|L_R\cap S_j|}{B_j},\qquad
B_j=\min(|N'|,|\gamma_{j+2}(Q)|),\quad
S_j=\gamma_j(Q)\setminus\gamma_{j+1}(Q).
\tag{22}
\]
C16-2 reduces an exponential stratified bound to the existence of a
lower-central factor of exponential size at superlogarithmic depth:
\[
\exists\,j:\quad
|\gamma_j(Q)/\gamma_{j+1}(Q)|=\exp(\Theta(R_j))
\quad\text{and}\quad
j\ge \log_{r_0}R_j+o(\log R_j)
\quad(\text{indeed } r_0^j\gtrsim R_j/\log E).
\tag{23}
\]
Together with the stratum mass condition
\[
\frac{|L_{R_j}\cap S_j|}{\min(|N'|,|\gamma_{j+2}(Q)|)}
\ \ge\ e^{cR_j}
\tag{24}
\]
(up to the sum over strata), this is the exact missing input for the
stratified route. Conversely, proving `log M_lc=o(R)` (all lower-central
factors subexponential at critical depth) would close this route
negatively (under C16-2's just-infinite hypothesis). For Basilica,
which is not just-infinite (`|G_n/N_n|=2^n`), the case `B_j=|N'|` with
`|\gamma_{j+2}|>|N'|` is not controlled by C16-2's `|Q|/|N'|=O(1)`
argument; this caveat remains. No new factor-size bound or deep-stratum
example is proved; **GOAL**.

### 3.3 C12-3 realization — exact missing condition
C12-3's family `Q=W rtimes_alpha C_2` with `W=C_p wr C_m`, `m=p^e`,
`p` odd, has `o_W=2` and inner class size `p^{m-1}`, but is not a
`p`-group (`|Q|=2p^m m`). Its `p=2` analogue degenerates because
`alpha-1=-2=0` on `W/W'`, so `Q'` is no longer `W`; C20-3 also shows
no `o=4` 2-group exists. Thus a realization would need one of:
- a finite-state tower with non-`p` level quotients whose derived
  layers contain the wreath-semidirect configuration
  `(C_p wr C_{p^e}) rtimes_alpha C_2` (or a quotient preserving
  `o_N=2` and `M_N>=p^{m-1}`), together with uniform metric access; or
- a different finite-state group with `o_{Q'}` small (now necessarily
  `>=8` in the 2-group case) and inner class exponential.
The C10/C11 entropy-dilution and standard-automaton barriers still
obstruct naive product towers; no construction is known. **GOAL**.

---

## 4. Status summary

- **PROVED:** C20-1 (section-power lifting `I_n>=I_{n-1}^d` for finite
  level quotients with `H_{n-1}^d<=psi(H_n)`); C20-1a (Basilica derived
  layer maximal abelian index `>=2^{2^{n-3}}=2^{R/8}` at `R=2^n`);
  C20-2 (centralizer-rate criterion without subexponential-index
  restriction); C20-3 (`o_{Q'}!=4` for every finite 2-group with
  nonabelian `Q'`, hence `o_{Q'}>=8` using C14-1).
- **PROVED UNDER HYPOTHESES:** C20-1b Grigorchuk
  `I^N_n>=2^{R/8}` (standard regular branch over
  `K=< (ab)^2>^G`, `[G':K]=2`); C20-1c GS3 `I_n>=3^{R/27}` at
  `R=3^n` (standard regular branch over `G'`).
- **COMPUTATIONAL CERTIFICATE:** small-level section containments
  (Basilica `n=3,4`; Grig `K` `n=3,4`, with `N` containment failing at
  `n=4`; GS3 `n=2,3`); exact base maximal abelian indices Basilica
  `I_4=4`, Grig `I^K_4=I^N_4=4`, GS3 `I_3=3`; module arithmetic and
  `S_5` commutator-identity check supporting C20-3.
- **GOAL:** all-`n` metric access for lifted abelian/centralizer
  subgroups with rate beating the index (C20-R3); H2/H2-o for
  exponential-growth finite-state groups; exponential deep
  lower-central factor/stratum mass; finite-state realization of
  C12-3; closure of C-MH1'/C-MH2a/C-MH2b.

---

## 5. Adversarial audit

1. **C20-1 is an index lower bound for abelian subgroups only.**
   C19-1 allows any subgroup `A<=N`, possibly nonabelian. C20-1 bounds
   `max |A|` over abelian `A`; it does not exclude a small-index
   nonabelian `A` with large centralizer. The claim "no bounded-index
   abelian `A`" is valid; the claim "no subgroup `A`" would need an
   additional argument. In particular (C20-R3) remains necessary.
2. **Index growth does not by itself kill C19-1.** The inequality in
   C19-1 divides by `[N:A]`, so an exponential index can be offset by
   an even larger exponential numerator. For abelian `A` one has the
   elementary upper bound
   `|L_R cap C_N(A)|/[N:A] <= |A| <= M_n = |N_n|/I_n`; thus a positive
   bound requires `M_n` exponential. In Basilica `M_n` is indeed at
   least `2^{3R/8}` from product lifts, while `I_n>=2^{R/8}`; the
   unresolved quantity is the ball intersection, not merely the index.
3. **Branch group hypotheses.** Basilica all-`n` containment is
   unconditional via C12-4. Grigorchuk requires the standard finite-index
   regular-branch property over `K` (and `[G':K]=2` all `n`); the
   derived subgroup `N` itself does **not** contain `N_{n-1}^2` at
   level 4. GS3 requires the standard regular-branch property over
   `G'` (recorded in D15-1/A8-A9). If either literature fact were
   withdrawn, those corollaries are conditional.
4. **Base certificates only at small levels.** `I_4=4` (Basilica/Grig)
   and `I_3=3` (GS3) are exact finite computations. The maximal-subgroup
   check certifies no index-2 abelian subgroup; for Basilica/Grig order
   `2^8`/`2^9` that rules out abelian orders `256`/`256`, leaving the
   exhibited `64`/`128` as maximal; for GS3 nonabelian order `3^5` plus
   an abelian order `3^4` leaves no room above `3^4`. No asymptotic
   statement is inferred from these small levels alone; the growth
   comes from C20-1 + the all-`n` containments.
5. **C20-3 convention and sign audit.** The proof uses the commutator
   convention `[x,y]=x^{-1}y^{-1}xy`; both square identities were
   re-verified in `S_5`. Because `M=N/(Z(N)Phi(N))` has exponent 2,
   `z^{-1}=z` in `M` and sign choices do not affect (19)-(20). The
   only special-characteristic-2 inputs are `u=v`, `(1+u)^2=1`, and
   exponent 2 of `M`; these fail for odd `p`, consistent with GS3
   achieving `o_{Q'}=9`.
6. **Why C18 missed the contradiction.** C18-1 used only `n_1,n_2`;
   the contradiction appears on the third lift `s=t_1t_2` whose action
   on `M` is trivial because the two generators induce the same
   transvection. Thus `s^2`'s residue has nonzero `u`-image while the
   square-commutator identity for `[s^2,t_1]` forces image zero. No
   order-512 search was needed or attempted.
7. **General subgroups / non-2-groups.** C20-3 does not prove
   `o_{Q'}>=8` for odd `p` or general solvable groups; C12-3 shows
   `o_{Q'}=2` for odd `p` solvable non-`p` groups, and GS3 achieves
   `o=9=p^2`. The 2-group hypothesis (exponent-2 quotient `H=V_4`,
   exponent-2 `M`) is essential.
8. **Small-scope computations.** Exact permutation computations used
   at most level-4 groups of order `4096` and derived layers of order
   `<=512`; total runtime ~1.75 s, one nice process. No shared docs
   were modified. C-MH1'/C-MH2a/C-MH2b remain open except for the
   resolved `o=4` sub-question and the new C20-1/C20-2 structural
   reductions.
