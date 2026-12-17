# Route C23 report: exact level-6 lift obstruction (`E_6=16`), refutation of the uniform `E_k<=9` route, weighted/A5 rate thresholds, and diagnostics

Date: 2026-12-17. Scope: Route C23 follow-up to C22. Light
single-threaded computations only; no shared docs edited.

Status labels: **PROVED** / **PROVED UNDER HYPOTHESES** /
**COMPUTATIONAL** / **COMPUTATIONAL CERTIFICATE** / **GOAL**.

Files:
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC23_lift_excess.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC23_beta_geodesics.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC23_short_lifts.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC23_positive_monoid.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC23_g6_search.py`
- `/home/pedro/Documents/code/geometry_cohomology_gap/scripts/routeC23_rate.py`
- corresponding `/home/pedro/Documents/code/geometry_cohomology_gap/output/routeC23_*.json` files
- this report.

Reproduce (all single-threaded, nice):
```
nice -n 10 python3 scripts/routeC23_lift_excess.py       # 6.8 s
nice -n 10 python3 scripts/routeC23_beta_geodesics.py    # 14.3 s, ~132 MB
nice -n 10 python3 scripts/routeC23_short_lifts.py       # 8.0 s
nice -n 10 python3 scripts/routeC23_positive_monoid.py   # 8.3 s
nice -n 10 python3 scripts/routeC23_g6_search.py         # 19.5 s
nice -n 10 python3 scripts/routeC23_rate.py              # <2 s
```
Total compute ≈ 60 s. No level-6 BFS was performed (`|G_6|=2^45`); the
level-6 result below is a bounded A* certificate over the G6 section-pair
graph using exact G5 distances.

---

## 1. Priority 1: all-`n` lift excess

Define
\[
E_k^*:=\max_{(u,v)\in A_{k-1}^2}\Bigl(d_{G_k}(\text{lift}(u,v))
      -d_{G_{k-1}}(u)-d_{G_{k-1}}(v)\Bigr),
\]
with the base lift from `N_3^2` to `A_4` at `k=4` (and `A_k` as in C21/C22),
and define a uniform additive excess bound `E_k` and weighted sum
`S:=Σ_{k≥5} E_k/2^k` as in C22-5.

### 1.1 Exact level-4 and level-5 structure — COMPUTATIONAL CERTIFICATE

`routeC23_lift_excess.py` recomputes the exact `G_5` BFS and stratifies the
lift excess (full JSON: `output/routeC23_lift_excess.json`).

For the base lift `N_3^2 -> A_4` at `k=4`:
\[
E_4^*=4,\qquad
\text{excess hist}=\{0{:}20,\ 2{:}39,\ 4{:}5\},\qquad
\text{mean}=1.53125.
\tag{1}
\]

For `A_4^2 -> A_5` at `k=5`:
\[
E_5^*=8,\qquad
\text{excess hist}=\{0{:}725,\ 2{:}1831,\ 4{:}1216,\ 6{:}274,\ 8{:}50\},
\tag{2}
\]
with mean `2.58056640625` and variance `3.068216`.  The stratification is
decisive:
\[
\begin{array}{c|c|c}
(u,v)\text{ type} & \text{count} & \text{excess hist (mean)}\\ \hline
(1,1) & 1 & \{0{:}1\}\ (0)\\
(1,v\ne1) & 63 & \{2{:}4,4{:}14,6{:}20,8{:}25\}\ (6.000)\\
(u\ne1,1) & 63 & \{2{:}2,4{:}11,6{:}25,8{:}25\}\ (6.219)\\
(u=v\ne1) & 63 & \{0{:}31,2{:}31,4{:}1\}\ (1.031)\\
u,v\ne1,\ u\ne v & 3906 & \{0{:}693,2{:}1794,4{:}1190,6{:}229\}\ (2.489)
\end{array}
\tag{3}
\]
All 50 extremal pairs (`excess 8`) have exactly one coordinate equal to the
identity; the maximum excess on two nonidentity distinct coordinates is `6`,
and on a diagonal pair `(u,u)` is `4`.  Thus the worst lift defect at level 5
is a one-coordinate lift phenomenon, not a generic-pair phenomenon.

### 1.2 Exact level-6 one-coordinate obstruction: `E_6^* >= 16` — COMPUTATIONAL CERTIFICATE

Let `w_5:=(ab)^{16}\in A_5\subset G_5` (under the right-multiplication
conventions of the pair-state BFS; its encoded G5 state has G4 coordinates
`w_u=w_v=4092`, root parity 0).  It satisfies
\[
w_5\in A_5,\qquad d_{G_5}(w_5)=32=2^5,
\tag{4}
\]
and `w_5` is an A5 element of critical (maximal) distance 32.

Consider its one-coordinate lift into `G_6`:
\[
T:=(0,\ w_5,\ 1)\in G_6
\quad(\text{sections }(w_5,1)\in A_5^2).
\]
C22-5 downward inequality gives only the lower bound
`d_{G_6}(T)>=d_5(w_5)+d_5(1)=32`.

`routeC23_g6_search.py` runs bounded A* in the G6 section-pair graph
`(rho,u_5,v_5), rho∈{0,1}, u_5,v_5∈G_5`, using the exact G5 distance
bytearray and two admissible lower bounds:
- for root parity 0 relative element `(0,x,y)`:
  `h=d_5(x)+d_5(y)`, with `x=u^{-1}u_t`, `y=v^{-1}v_t` computed exactly in
  G5 using right-invariant group multiplication;
- for root parity 1 relative element `w=(1,p,q)`:
  `w^2=(0,qp,pq)`, so
  `h=max(1, ceil((d_5(qp)+d_5(pq))/2))`.
Both bounds are admissible by C22-5 applied to `w` (root 0) or to `w^2`
(root 0) and `|w^2|<=2|w|`.

Result (`output/routeC23_g6_search.json`):
\[
\begin{array}{c|c}
\text{search length cap} & d_5(w_5)+d_5(1)+14=46\\
\text{states popped} & 1{,}056{,}920\\
\text{states visited} & 1{,}052{,}443\\
\text{capped} & \text{false}\\
\text{exhausted} & \text{true}
\end{array}
\tag{5}
\]
Thus there is **no** word in G6 of length `<=46` lifting `(w_5,1)`;
`d_{G_6}(T)>=47`.

The greedy best-first search in the same graph finds an explicit valid word
of length 48:
```
abAAbaabAAbaabAAbaabAAbaabAAbaabAAbaabAAbaabAAba
```
(48 letters; `output/routeC23_g6_search.json`, field
`greedy_upper_search.word`).  Hence `d_{G_6}(T)<=48`.

Finally, the word-length parity of `T` is even.  For any element of `G_6`,
the parity of a word length equals `alpha(g)+beta(g) mod 2` because each
generator or inverse contributes `±1≡1 mod 2` to the abelianization
coordinates.  Here `w_5=(ab)^{16}` has free exponents `(16,16)`, reducing to
`(0,0)` in `Q_5=Z_8×Z_4`.  For a root-fixing `g` with sections `(w_5,1)`,
C22 eq. (5) gives `alpha(g)=2 beta(w_5)` (even) and
`beta(g)=alpha(w_5)+alpha(1)` (even); hence `alpha(T),beta(T)` are even and
any lifting word has even length.  Therefore length 47 is impossible, and
\[
d_{G_6}(T)=48,\qquad
\boxed{E_6^*\ge 48-(32+0)=16.}
\tag{6}
\]

The same conclusion can be summarized as the exact pair
\[
(w_5,1)\in A_5^2:\quad
d_5(w_5)=32,\quad d_5(1)=0,\quad d_{G_6}(\text{lift})=48,\quad
\text{excess}=16.
\tag{7}
\]

### 1.3 Consequence: C22's uniform `E_k<=9` hypothesis is REFUTED — COMPUTATIONAL CERTIFICATE

Equation (6)–(7) proves
\[
E_6^*\ge 16>9.
\tag{8}
\]
Therefore the uniform additive-excess hypothesis `E_k<=9 for all k>=5`
(C22-5 and the C-MH2a/ledger conditional row) is **false at `k=6`**, and the
conditional rate obtained under that hypothesis cannot be invoked.

Together with the exact level-4 and level-5 values (1)–(2),
\[
E_4^*=4=2^{4-2},\qquad E_5^*=8=2^{5-2},\qquad E_6^*\ge16=2^{6-2}.
\tag{9}
\]
This is consistent with the linear-scale conjecture
\[
E_k^*\stackrel{?}{=}2^{k-2}\qquad(k\ge4),
\tag{10}
\]
which would make the uniform excess linear in the target radius `2^k/4`.
If (10) held, then `Σ E_k/2^k` would diverge and the simple worst-case
lift-counting route through C22-5 would fail strongly.  Only the two
equalities `k=4,5` and the positive lower bound `k=6` are proved/certified;
(10) for general `k` remains **GOAL**.  In particular, `E_6^*` could in
principle still be bounded by a larger constant at higher `k`; no all-`n`
growth theorem is claimed.

### 1.4 Weighted-sum status and diagnostics

Let `S:=Σ_{k≥5} E_k/2^k` be the C22 weighted excess sum.  From `E_5^*=8` and
`E_6^*>=16` we already get the partial lower bound
\[
S\ge \frac{8}{32}+\frac{16}{64}
  =\frac14+\frac14=\frac12=0.5.
\tag{11}
\]
C22's grid criterion required `S≲0.59` for the A4-leaf simple count.  Thus
`S` is forced to lie in `[0.5, ...]`; the remaining allowance to the `0.59`
grid value is only `0.09`.  On the exact integer-grid criterion from
`output/routeC23_rate.json`, the A4-leaf safe threshold is `S<=0.5625`
(integer leaf threshold `>=7`).  Since `0.5<0.5625`, the threshold is not
yet refuted; any `E_7^*>8` (contribution `>1/16`) would exceed it, and
`E_7^*=8` together with any later nonzero level would also do so.  The
outcome is **GOAL**.

Two light diagnostics clarify the source of the `k=6` excess:
- **A5 geodesic beta ranges** (`routeC23_beta_geodesics.py`, exact G5 BFS
  with per-state beta min/max): the interval `[beta_min,beta_max]` of free
  `b`-exponents over geodesic words contains 0 for every one of the 4096 A5
  elements (JSON field `geodesic_zero_in_interval_A5_count = 4096`).  The
  width `beta_max-beta_min` is `8,16,24,32`; for the 187 max-distance-32
  A5 elements the interval is exactly `[-16,16]`.  Min/max alone does not
  certify that every intermediate value is attained, so this is a diagnostic
  only; it is not used in any proof.  It indicates that excess is not forced
  by an obvious beta-alignment impossibility at this level.
- **Positive monoid in G5** (`routeC23_positive_monoid.py`): the monoid
  generated by `a,b` alone reaches all `|G_5|=2^23` states.  The element
  `w_5=(ab)^{16}` has shortest positive word length 32 with beta range
  `[16,16]` (all shortest positive words have `beta=16`), whereas arbitrary
  geodesics have beta range `[-16,16]`.  Exact shortest lift words at level 5
  in `output/routeC23_short_lifts.json` are positive words: the pair
  `(w_4,1)` (with `d_4(w_4)=16`) has minimal lift length 24, excess 8, word
  `abaabbaabaabaabaabaabaaa` (16 `a`'s, 8 `b`'s); the diagonal pair
  `(w_4,w_4)` has lift length 32, excess 0.

### 1.5 New conditional rate criteria (PROVED UNDER HYPOTHESES)

Although the specific `E_k<=9` route is dead, two formal implications remain
valid and one improves the leaf base using the now-known exact A5 distance
distribution.

**A5-leaf uniform-excess Chernoff criterion — PROVED UNDER HYPOTHESES.**
Assume for all `k>=6` every pair `(u,v)∈A_{k-1}^2` has a lift with
\[
|w|_{G_k}\le |u|_{G_{k-1}}+|v|_{G_{k-1}}+E_k,
\qquad
S_5:=\sum_{k\ge6}\frac{E_k}{2^k}.
\tag{12}
\]
Build `A_n` from its `N=2^{n-5}` independent A5 leaves (exact A5 distance
histogram from C22).  Then the accessible leaf-average threshold is
`32-32 S_5`; the required C20-2 ball fraction is beaten whenever the A5
Chernoff rate at threshold `a` satisfies
\[
\operatorname{rate}_{A_5}(a)
 <\frac{32\ln 2}{12}=1.848392\ \text{nats/leaf}.
\tag{13}
\]
Using the exact A5 histogram (`output/routeC23_rate.json`):
\[
\begin{array}{c|c|c|c}
a & \operatorname{rate}_{A_5}(a)\ \text{(nats/leaf)}
  & \text{bits loss}/R & \text{beats }1/12\\ \hline
16 & 1.75838 & 0.079275 & \text{yes}\\
15 & 2.05318 & 0.092566 & \text{no}\\
24 & 0.07990 & 0.003602 & \text{yes}
\end{array}
\tag{14}
\]
Thus the A5-base criterion passes with the threshold `a=16`, i.e.
\[
S_5\le \frac{32-16}{32}=\frac12
\tag{15}
\]
already suffices (with a small margin `0.083333-0.079275=0.004058` bits per
`R`).  The proved single-level value `E_6^*=16` consumes `16/64=0.25` of
this budget; an all-`n` bound `Σ_{k≥7}E_k/2^k<=0.25` would still suffice.
This is **PROVED UNDER HYPOTHESIS (12)**; the all-`n` input remains **GOAL**.

**Average-excess Markov criterion — PROVED UNDER HYPOTHESES.**  Suppose one
has a lifting map whose excess over a uniform pair `(u,v)∈A_{k-1}^2` has mean
`e_k` (not necessarily a worst-case bound), and let `g∈A_n` be assembled from
uniform leaves by the map.  Then the expected constructed word length is
\[
\mathbb E|W|\le 2^{n-4}\mu_4+\sum_{k=5}^{n}2^{n-k}e_k,
\tag{16}
\]
where `μ_4=11.53125`.  If
\[
Z_{\rm avg}:=\sum_{k\ge5}\frac{e_k}{2^k}
   <1-\frac{\mu_4}{16}=0.279297,
\tag{17}
\]
then for large `n`, `E|W|<2^n=R`, so Markov gives
\[
\Pr\bigl(d_{G_n}(g)\le R\bigr)
 \ge 1-\frac{\mathbb E|W|}{R}>0,
\tag{18}
\]
a constant fraction `>0`, vastly stronger than the exponential threshold
`2^{-(1/12-\delta)R}`.  Equivalently, using exact A5 leaves one needs
`\sum_{k≥6} e_k/2^k < 1-25.643066/32=0.198654`.  At level 5 the exact mean
excess `2.580566` gives contribution `2.580566/32=0.080643`; the remaining
average budget from `k=6` is `0.198654`.  The existence of an all-`n` average
map with this bound is **GOAL**.

---

## 2. Priority 2: strict ball-access threshold directly

The strict threshold
\[
\frac{|L_R\cap A_n|}{|A_n|}
 \ge 2^{-(1/12-\delta)R+o(R)}\quad(\delta>0)
\tag{19}
\]
remains **GOAL**.  New information from this route:

1. **A5-level downward lower bound.**  C22 used depth `n-4` A4 leaves.  Using
   shallower depth `n-5` gives the sharper proved inequality
   \[
   |g|_{G_n}\ge \sum_{v\in\{0,1\}^{n-5}} |g_v|_{G_5},
   \qquad g_v\in A_5.
   \tag{20}
   \]
   The exact A5 mean distance `25.643066` gives, for uniform `g∈A_n`, a
   deterministic lower-bound mean `(25.643066/32)R=0.801346 R<R`.  Thus the
   fixed-level A5 lower bound still gives no ball exclusion; its Chernoff
   upper bound tends to `1` (typical lower bound is below `R`).
2. **Level-6 max-distance question.**  If some `g_6∈A_6` has
   `d_{G_6}(g_6)>64=2^6`, then applying (20) at depth `n-6` with all
   `2^{n-6}` sections equal to `g_6` gives an element whose section-sum lower
   bound exceeds `R`, and a fixed-level Chernoff computation would yield an
   exponential ball-decay obstruction.  We did **not** find such an element.
   Exploratory bounded A* tests on a few high-distance A5 pairs did not find
   an element with distance `>64`, but some searches hit their node caps and
   are inconclusive; these exploratory runs are not part of the saved
   certificates.  So whether `max_{g∈A_6}|g|=64` or exceeds 64 is
   **OPEN / GOAL**; no obstruction or lower bound for (19) is claimed.
3. **Failure of the worst-case route.**  Because `E_6^*>=16`, the C22 uniform
   `E_k<=9` sufficient condition for (19) is unavailable.  The exact A5-base
   conditional criterion (12)–(15) is the current clean sufficient criterion;
   any proof of an all-`n` bound `Σ_{k≥7}E_k/2^k<=0.25` (or an average map
   with `Σ_{k≥6}e_k/2^k<0.198654`) would close C20-2 positively.

---

## 3. Priority 3: H2/H2-o, `lambda_n`, proper subgroups, deep strata, C12-3

No new proof was obtained; all remain **GOAL**:
- **H2/H2-o:** unchanged.
- **All-`n` separating `lambda_n`:** unchanged; C5-5 remains verified only at
  small levels, depth-10 separation of `B_8` stays conditional.
- **Proper nonabelian `A<=N_n` centers:** unchanged; C22 bounded only
  `Z(N_n)`.  No new proper-subgroup center bound.
- **Deep lower-central strata / C12-3 realization:** unchanged; no new
  exponential lower-central factor or non-`p` finite-state realization.

---

## 4. Status summary

- **PROVED (elementary/formal):** A5-level downward inequality (20);
  Markov-average criterion (16)–(18); A5-leaf Chernoff criterion (12)–(15)
  under their stated hypotheses.  Parity of word length via
  `alpha+beta mod 2`.
- **COMPUTATIONAL CERTIFICATE:** exact `E_4^*=4`, `E_5^*=8` and excess
  stratification (1)–(3); exact level-6 one-coordinate lift
  `d_6((0,w_5,1))=48`, excess `16`, hence `E_6^*>=16` (4)–(8); corrected
  root-parity free-lift certificates (`3,12,14`) and C21 helper audit;
  A5 geodesic beta ranges (all 4096 have geodesic beta 0); positive-monoid
  G5 data; exact rate tables (14).
- **REFUTED:** C22's uniform hypothesis `E_k<=9 for all k>=5` (fails at
  `k=6`: `E_6^*>=16`).  The weighted `S≲0.59` threshold is not yet refuted:
  proved partial lower bound `S>=0.5`.
- **COMPUTATIONAL / OPEN:** whether `E_k^*=2^{k-2}` for all `k>=4`;
  whether `max_{g∈A_6}|g|<=64` or exceeds 64; exact average excess `e_6`.
- **GOAL:** all-`n` growth/upper bound for `E_k^*` or average map; strict
  ball-access threshold (19); H2/H2-o; all-`n` `lambda_n`; proper-subgroup
  centers; deep lower-central/C12-3; closure of C-MH gates.

---

## 5. Adversarial audit

1. **A* lower-bound certificate validity.**  The level-6 search operates on
   the exact G6 section-pair graph with transitions
   `b:(r,u,v)->(r,u,v a_5)`, `a:(r,u,v)->(1-r,v,u b_5)` and inverses.
   Root-0 heuristic uses the exact downward inequality on
   `s^{-1}t=(0,u^{-1}u_t,v^{-1}v_t)`, so it is admissible.  Root-1 heuristic
   uses `w^2=(0,qp,pq)`, C22-5 and `|w^2|<=2|w|`, so it is admissible as
   well.  The G5 multiplication tables were cross-checked against the
   generator transitions (`b_5` gives `(r,i,j a_4)`, `a_5` gives
   `(1-r,j,i b_4)`).  The cap-14 search exhausted all states with
   `f=g+h<=46` (`popped=1,056,920 < node_cap=1,500,000`, `exhausted=true`,
   `capped=false`), so no path of length `<=46` exists.  Since A* reopens
   states when a smaller `g` is found, the exhaustion is not an artifact of
   first-visit pruning.
2. **Parity step in `d_6=48`.**  Exhaustion proves `>=47`, and the explicit
   greedy word proves `<=48`.  The step ruling out 47 is the parity invariant
   `L≡alpha(g)+beta(g) (mod 2)`.  The target's abelianization coordinates are
   even because `w_5=(ab)^{16}` has both coordinates `0` in
   `Q_5=Z_8×Z_4`; the finite-quotient section identities (C22 eq. (5)) then
   make `alpha(g)=2 beta(w_5)` and `beta(g)=alpha(w_5)` even.  This is an
   exact finite-group argument; no hidden assumption on free lifts is used.
   The greedy word was produced by a path in the same transition graph and
   reconstructed backwards; it is a valid word in G6.
3. **`E_6=16` is a lower bound, not an exact maximum.**  The report only
   claims `E_6^*>=16`, attained by `(w_5,1)`.  Other pairs could have larger
   excess; no upper bound on `E_6^*` is claimed.  In particular (10) is a
   conjecture, not a theorem.
4. **Weighted `S` not refuted.**  The proved partial lower bound is `0.5`
   from `E_5^*=8` and `E_6^*>=16`.  The A4 grid safe bound is `0.5625`, and
   the approximate C22 `0.59` came from a finer grid; `0.5<0.5625`, so the
   weighted conditional cannot be declared false without further levels.
   The A5-base criterion needs `S_5<=0.5`; level 6 alone consumes `0.25`, so
   future levels must still be controlled.
5. **Beta-range interpretation.**  `routeC23_beta_geodesics.py` proves that
   for each A5 element the minimum and maximum free beta over geodesic words
   straddle 0; it does **not** prove every intermediate integer is achieved.
   Beta values of geodesic words for a fixed element have fixed parity and
   fixed residue modulo `ord(b)=4`, so the achievable set need not be
   contiguous.  The report therefore treats the interval-zero count only as
   a **COMPUTATIONAL** diagnostic and uses no beta=0 existence in any proof.
   The JSON field has been renamed `geodesic_zero_in_interval_A5_count` to
   avoid overclaiming.
6. **C21 `pair_ops` root-parity bug.**  C21's helper `pair_ops` omitted the
   root-parity bit `rho`.  For example its BFS returns path `Aba` to the
   target `(a,empty)`, but true `free_sections('Aba')=(0,'baB','')`, not
   `('a','')`.  Because C21-3's numerical certificates might have been
   affected, `routeC23_lift_excess.py` reruns a root-parity-corrected
   bidirectional BFS and obtains the same minimum lengths `3,12,14` for
   `(a,empty)`, `(Bab,baB)`, `(Baba,baBa)`.  Hence the C21 numerical values
   survive this audit, but the original helper code should not be reused.
7. **Rate table arithmetic.**  Chernoff rates use the exact A4/A5 histograms
   from C22 and a `t`-grid of step `0.001`; each grid value gives a rigorous
   upper bound on the lower-tail probability, so the tabulated rates are
   conservative.  The A5 threshold-16 margin is small (`0.00406` bits/R);
   this is a valid positive-rate margin but not robust to coarser grids or
   any extra overhead above `S_5=0.5`.  The Markov criterion requires a
   genuine average excess map over uniform pairs; no such map is constructed
   here.
8. **Level-6 max-distance non-conclusion.**  The capped A* runs on some
   `sum=62/60` pairs do not prove anything about `max|A_6|` or ball
   exclusion; they are recorded only as inconclusive.  No claim of an
   obstruction to the strict threshold is made.
9. **Compute and scope.**  No shared docs were edited.  Largest transient
   memory is the beta-range BFS (~132 MB) and the level-6 A* dictionary
   (~a few hundred MB); all runs single-threaded with `nice -n 10`, total
   ≈58 s.  No level-6 or higher BFS was attempted.
