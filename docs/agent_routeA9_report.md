# Route A9 report: RA32/RA33 branch recurrence and tame a2t tower classification (2026-12-17)

Scope: follow-up to Route A8 on gate **A-O3 / D'-NF**. Three targets:
(1) prove or obstruct the RA32 commutator-depth recurrence
`G'>=St(m0)`, `St(m)'>=St(m+c)` for the named branch groups (including
weak-branch Basilica);
(2) classify the unresolved a2t/a3t tame towers, in particular
`a2t_0a03c6c6c6` and `a2t_a15d2e5ada`, and the slow-order exclusion;
(3) clarify all-k vs subsequence D'-NF and rates.
Labels: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL / OPEN**. No shared docs were edited. All computations are
light and single-threaded.

New files:
- `scripts/routeA9_ra32_and_tame.py`
- `output/routeA9_ra32_and_tame.json`
- this report.

---

## 0. Summary

1. **RA33 (PROVED UNDER HYPOTHESES):** for a regular branch group over
   a finite-index normal `K <= St(1)` with `K^d <= psi(K)` and
   `K <= G'`, if `K'` contains some level stabilizer `St(r)`, then
   \[
   St_G(m+r)\le St_G(m)'\qquad\text{for all }m\ge1.
   \]
   Hence RA32 holds with `m0=c=r` and gives the stronger all-level
   result `G^{(t)} >= St(rt)`, `delta(t) <= rt+1`,
   `ell_n >= n/r - O(1)`.
   Thus both RA32 hypotheses reduce to a single congruence-density
   condition: `St(r) <= K'` for some `r`.
2. **Named branch status (PROVED UNDER HYPOTHESES / GOAL):**
   - Grigorchuk, GS3, Fabrykowski-Gupta have standard regular branch
     subgroups `K` (`<(ab)^2>^G`, `G'`, `[G,G]`), `K'` nontrivial
     (finite-level certificates), and are just infinite, so `K'` has
     finite index; **if** the standard congruence subgroup property
     (every finite-index subgroup contains a level stabilizer) holds
     for `K'`, RA33 applies and gives linear `delta(t)=O(t)`.
     The missing step is exactly turning finite index of `K'` into
     `St(r)<=K'`.
   - Hanoi3: regular branch but the branching subgroup `K` is not
     identified in the ledger and Hanoi3 is not just infinite (maps
     onto `D_infinity`); exact obstruction: identify `K` and verify
     `K'` congruence density.
   - Basilica: RA32 **H1 is impossible**: `B/B' ~ Z^2` is infinite
     while every `St(m0)` has finite index, so `B'` (hence `B''`)
     cannot contain any `St(m0)`. Basilica needs a genuinely
     weak-branch argument.
3. **a2t_0a03c6c6c6 — fully classified (PROVED):** the infinite group
   is **solvable of derived length 3**. Exact finite-state identities
   (verified by a terminating section-word BFS, not merely finite
   quotients) give `x^3=1`, `[z,w]=1`, `xwx^-1=z^-1`,
   `xzx^-1=z^-1 w`, `ywy^-1=z w^-1` for `z=y^2`, `w=(xy)^2`, whence
   `N=<z,w>=St(1)` is abelian and `G/N ~ S_3`. The order of `z` on
   level `n` is exactly `2^{n-1}` (proved by recurrence), so `G` is
   infinite, `ell(G)=3`, and `delta(1)=1`, `delta(2)=2`,
   `delta(k)=infinity` for `k>=3`. It is not a D'-NF counterexample.
4. **a2t_a15d2e5ada — sharper tame status (COMPUTATIONAL through n=8):**
   level orders are `3*2^{3n-3}` for `n>=3` and exact derived lengths
   are `2,3,3,4,4,4,4,5` for `n=1..8` (level 8 has 5th derived
   subgroup `G_8^{(4)}` of order `4`, so `ell_8=5`). The data satisfy
   exactly
   \[
   \ell_n = 2+\lfloor\log_2 n\rfloor\quad(n=1..8),
   \qquad \delta(1..4)=1,2,4,8.
   \]
   If this pattern persists, `delta` is exponential and `ell_n` is
   logarithmic, so it violates D'-NF unless the group is virtually
   free (or solvable of bounded length, which requires `ell` to
   stabilize at some value; unboundedness is not yet proved).
   a2t_a15 is root-transitive but **not level-transitive** (orbits
   split at level 2), so it lies outside the level-transitive case.
5. **Subsequence vs all-k (PROVED):** subsequence D'-NF is sufficient
   for the Route A RA5 contradiction at the corresponding levels; an
   all-k upgrade holds if the subsequence index ratio is bounded.
   RA33/RA32 gives all-k linear for the branch case; observed rates
   are linear for branch families and exponential `delta`
   (logarithmic `ell`) for the virtually free/tame examples.

---

## 1. Branch recurrence: RA33 and named obstructions

### RA33 (level-stabilizer containment from branching) — PROVED UNDER HYPOTHESES

Let `G` act faithfully on the `d`-ary tree, with section map
`psi: St_G(1) -> G^d` and iterates `psi^m: St_G(m) -> G^{d^m}`.
Assume:
- `K <= St_G(1)` is a normal subgroup with `K^d <= psi(K)` and
  `K <= G'`;
- there exists `r>=1` with `St_G(r) <= K'`;
- strict level stabilization `St_G(m) > St_G(m+1)` for all large `m`
  (equivalently level orders strictly grow).

Then for all `m>=1`:
\[
St_G(m+r) \le St_G(m)'.
\]
Proof. First, branching implies `K^{d^m} <= psi^m(St_G(m))`: using
`K^d <= psi(K)` recursively, any tuple of depth-`m` sections in `K`
is realized by an element of `K <= St(1)` that fixes levels `1..m`
(each chosen section lies in `K <= St(1)`). Taking `x in St_G(m+r)`,
its depth-`m` sections lie in `St_G(r) <= K'`. Therefore
\[
\psi^m(x)\in (K')^{d^m}=(K^{d^m})'
\le \bigl(\psi^m(St_G(m))\bigr)'
=\psi^m(St_G(m)').
\]
The map `psi^m` is injective on `St_G(m)` (all depth-`m` sections
trivial forces `x=1` by faithfulness), so `x in St_G(m)'`. QED.

Consequence. `St_G(r) <= K' <= K <= G'` gives RA32 H1 with `m0=r`;
the displayed inclusion gives H2 with `c=r`. Induction (as in RA32)
yields
\[
G^{(t)} \ge St_G(rt)\quad(t\ge1),\qquad
\delta(t)\le rt+1,\qquad
\ell_n\ge n/r - O(1).
\]
So RA33 proves the **linear all-level** version of D'-NF, stronger
than the quadratic subsequence statement.

### Application to named families — status

Finite-level inputs reused from Route A8/structural ledger (all
**COMPUTATIONAL** finite quotients; infinite-group facts are
literature inputs not re-proved here):
- **Grigorchuk:** regular branch over `K=< (ab)^2>^G` index 16;
  `K_4'` has order 16 (so `K'` nontrivial); `G` is just infinite
  (literature). Hence `K'` has finite index. **PROVED UNDER
  HYPOTHESIS (congruence density):** if `St(r)<=K'` for some `r`,
  then RA33 gives `delta(t)<=r t+1` and `ell_n>=n/r-O(1)`.
- **GS3:** regular branch over `K=G'` index 9; `G_3''` order 3 so
  `K'=G''` nontrivial; just infinite (literature). Same conditional
  conclusion if `St(r)<=G''`.
- **Fabrykowski-Gupta:** regular branch over `K=[G,G]`; `G_3''`
  order 81; just infinite (literature). Same conditional conclusion
  if `St(r)<=G''`.
- **Hanoi3:** regular branch, but `K` is not stored/identified in the
  ledger; `G` maps onto `D_infinity` so it is not just infinite.
  `G_2` has derived series `648,324,108,27,1` (`ell=4`). Exact
  obstruction: identify `K`, prove `K'` nontrivial, and prove
  `St(r)<=K'` (not available from just-infiniteness).
- **Basilica:** only weakly regular branch over `B'` (not regular
  branch), `B/B' ~ Z^2` infinite. **RA32 H1 is impossible**:
  `B'` has infinite index while `St(m0)` has finite index, so
  `B'>=St(m0)` (hence `B''>=St(m0)`) cannot hold. Exact obstruction:
  a weak-branch recurrence replacing HA1 is required.
- **Bellaterra:** virtually free, RA32 not applicable, excluded from
  D'-NF.

Audit: finite-index normality of `K'` alone (from just infiniteness)
does **not** imply `St(r)<=K'`; that is precisely the congruence
subgroup property step. It remains a hypothesis here; no literature
claim is used as a proved premise.

---

## 2. Complete classification of a2t_0a03c6c6c6 — PROVED

Automaton (`trans=[[1,1,1],[2,2,1]]`,
`outs=['(1,3,2)','(2,3)']`), states `x=state1`, `y=state2`:
\[
x=(x,x,x)\rho,\qquad y=(y,y,x)\tau,
\]
where `rho=(1 3 2)` (order 3), `tau=(2 3)` (order 2). Put
`z=y^2`, `w=(xy)^2`.

### Exact finite-state identities — PROVED via terminating section BFS

The script `routeA9_ra32_and_tame.py` implements an exact section-word
recursion for words in `x,y,x^{-1},y^{-1}`. A word represents the
identity iff every section word reached in the BFS has trivial root
permutation (the reachable section-word set is finite and the BFS
terminates). Results (all `identity=True`, reachable set sizes 1-8):
\[
x^3=1,\quad [z,w]=1,\quad
xwx^{-1}=z^{-1},\quad
xzx^{-1}=z^{-1}w,\quad
ywy^{-1}=z w^{-1},\quad
yzy^{-1}=z.
\]
(Also `x x^{-1}=y y^{-1}=1`.)

Consequences (**PROVED**):
1. `N=<z,w>` is abelian (`[z,w]=1`). The conjugation identities show
   `x` and `y` normalize `N`; hence `N` is normal in `G=<x,y>`.
   Since `z=y^2`, `y^2 in N`; `w=(xy)^2 in N`; and `x^3=1`.
2. `G/N` is generated by images of `x,y` with `x^3=y^2=(xy)^2=1`,
   so it is a quotient of `S_3`. Since `z,w` fix the root,
   `N <= St_G(1)`. Root action gives `G/St_G(1) ~ S_3` of order 6,
   hence `G/N ~ S_3` and `N=St_G(1)`. In particular `St_G(1)` is
   abelian and `ell(G) <= ell(S_3)+1 = 3`.
3. Exact level-2 quotient `G_2` has order 24 and derived series sizes
   `[24,12,4,1]`, so `ell(G_2)=3`; therefore `ell(G)=3`.

### Infiniteness and exact orders of z — PROVED

Sections in `G`:
- `z=y^2` has root `id` and sections `(z, xy, yx)`;
- `w=(xy)^2` has root `id` and, using `x^3=1`, sections
  `(y, w, xyx^{-1})` (the raw first section is `x^3 y=y`, third is
  `xyx^2=xyx^{-1}`);
- `u=xy` and `v=yx` have root transpositions and
  `u^2=w`, `v^2=x^{-1}wx` (conjugate of `w`, so same level order).

Define `E_n(g)=log_2` of the order of `g` on level `n` for the
2-elements involved (`z,w,u,v,y`; by induction their finite-level
orders are powers of 2). For root-trivial elements the level-`n`
order is the lcm of the section orders; for a root-transposition `g`
with `g^2=h` root-trivial and `ord(h)=2^e`, the order satisfies
`ord(g)=2^{e+1}` (if `ord(g)=2^a`, then `a>=1`; `g^{2^a}=1` would
give `h^{2^{a-1}}=1`, contradicting `a-1<e`). Hence:
\[
E_n(z)=\max\bigl(E_{n-1}(z),\,1+E_{n-1}(w)\bigr),
\]
\[
E_n(w)=\max\bigl(1+E_{n-1}(z),\,E_{n-1}(w)\bigr),
\]
with base `E_1(z)=E_1(w)=0`. Induction gives
`E_n(z)=E_n(w)=n-1` for all `n>=1`. Thus `z` has order `2^{n-1}` on
level `n`; in particular `z` has infinite order and `G` is infinite.

Therefore `a2t_0a03c6c6c6` is an **infinite solvable group of derived
length 3**, with `ell_1=2`, `ell_n=3` for all `n>=2`, and
`delta(1)=1`, `delta(2)=2`, `delta(k)=infinity` for `k>=3`.
It is an instructive control: growing derived2 (`|G_n''|=4^{n-1}`)
and linear-in-`n` level order bits do not force unbounded derived
length.

---

## 3. a2t_a15d2e5ada — sharper tame status (COMPUTATIONAL)

Automaton (`trans=[[1,1,2],[2,2,1]]`,
`outs=['(1,3,2)','(2,3)']`), states
\[
x=(x,x,y)\rho,\qquad y=(y,y,x)\tau.
\]

Exact finite-level data (GAP permutation groups; levels 1-7 from
Route A8/D3, level 8 from one strict short session; output certified):

| n | order | `ell_n` | derived series sizes |
|---|---|---|---|
| 1 | 6 | 2 | 6,3,1 |
| 2 | 48 | 3 | 48,12,4,1 |
| 3 | 192 | 3 | 192,48,16,1 |
| 4 | 1536 | 4 | 1536,384,128,2,1 |
| 5 | 12288 | 4 | 12288,3072,1024,16,1 |
| 6 | 98304 | 4 | 98304,24576,8192,128,1 |
| 7 | 786432 | 4 | 786432,196608,65536,1024,1 |
| 8 | 6291456 | **5** | 6291456,1572864,524288,8192,4,1 |

Observations (**COMPUTATIONAL**, finite levels):
- Order formula `|G_n|=3*2^{3n-3}` holds for `n=3..8` (`n=2` is
  `3*2^4`), so level order bits grow linearly `~3n`.
- Derived lengths through `n=8` satisfy exactly
  \[
  \ell_n=2+\lfloor\log_2 n\rfloor,\qquad \delta(1..4)=1,2,4,8.
  \]
- Second derived subgroup is a 2-group of order `2^{3n-5}` for
  `n=3..8`; third derived exponent is `3n-11` for `n>=4`
  (`1,4,7,10,13` at `n=4..8`); fourth derived first becomes nontrivial
  at `n=8` with order `4=2^2`.
- Exact element orders on levels `n=1..8` (pure-Python permutation
  check): `ord_n(y)=2^n`, `ord_n(y^2)=2^{n-1}`, `ord_n(x^3)=2^{n-2}`
  for `n>=3`; these grow unbounded, strongly indicating `G` is
  infinite (not a proof for all `n`; no all-`n` recurrence proved).
- D3/Route D2 data show `G` is root-transitive (`S_3`) but not
  level-transitive: orbits split at level 2 into `3,6` (and at level
  3 into `3,6,6,12`).

Adversarial reading:
- The observed pattern `ell_n=2+floor(log2 n)` is a **logarithmic
  derived length / exponential delta** pattern, exactly the kind
  that violates D'-NF. But through `n=8` it is only a pattern; `ell`
  could stabilize at 5 for all larger `n` (making `G` solvable of
  derived length <=6), or grow at a different rate. No non-solvability
  is proved.
- If `G` is non-solvable and not virtually free, it refutes D'-NF for
  arbitrary (not necessarily level-transitive) finite-state towers:
  it is a non-level-transitive `{2,3}`-tower of linear order bits with
  apparently logarithmic derived length. If `G` is virtually free
  (possible: virtually free non-solvable groups can have slow derived
  length, cf. Bellaterra), it is a new virtually-free-like tame
  example, still excluded by D'-NF.
- Since level quotients are `{2,3}`-groups (not `p`-groups), RA21
  does not apply to `G_n`; however the observed `G_n''` is a 2-group,
  and if `|G_n''|` stays `2^{O(n)}`, RA21 gives
  `ell(G_n'')=O(log n)`, so any non-solvability here is intrinsically
  logarithmic and cannot satisfy D'-NF.

Exact open tests for a2t_a15:
(a) compute `G_9`/`G_16` derived length (pattern predicts `ell=5`
through `n=15`, jump to 6 at `n=16`);
(b) prove or disprove `ell_n=2+floor(log2 n)` via a self-similar
recurrence;
(c) decide solvable / virtually free / non-virtually-free, e.g. by
finding a finite-index free subgroup or a non-solvable section.

---

## 4. Slow-order exclusion, refined D'-NF, and all-k vs subsequence

### Slow-order constraints — PROVED (summary of RA30 + new controls)

- General solvable level groups: `log_2|G_n| >= ell_n`, so
  `delta(k) >= min{n : log_2|G_n| >= k+1}`. Any non-virtually-free
  non-solvable tower with `log_2|G_n|=O(log n)` violates D'-NF.
- `p`-group level towers: `log_p|G_n| >= 2^k` whenever
  `(G_n)^{(k)} ne 1`, so binary D'-NF forces `log_2|G_n| >=
  2^{c sqrt(n)}` along a subsequence.
- `a2t_0a03` shows linear order bits + growing `|G_n''|` are
  compatible with solvability (bounded `ell=3`); the exclusion of
  solvable groups in D'-NF is essential.
- `a2t_a15` has linear order bits `~3n` and is a `{2,3}`-tower, so
  neither the general bound nor RA21 rules out the slow-log scenario;
  the order-only exclusion does not decide it. Its status is exactly
  a tame-tower obligation (O3b below).

### Lemma RA36 (subsequence vs all-k) — PROVED

Let `ell_n` be nondecreasing and `delta(k)=min{n:ell_n>k}`.
1. `delta(k)<=C k^2` for all large `k` implies
   `ell_n>=c sqrt(n)` for all large `n`.
2. `delta(k_j)<=C k_j^2` on a subsequence `k_j -> infinity` implies
   `ell_{n_j}>=c sqrt(n_j)` at `n_j=delta(k_j)` (and converse with
   `n_j` a subsequence). This subsequence statement is enough for the
   Route A RA5 contradiction: type-poorness + Cover at `R=Cn` gives
   `ell_n=o(sqrt n)` for **all** large `n`, contradicting the
   subsequence lower bound at `n_j`.
3. Upgrade to all-`k`: if additionally `limsup_j k_{j+1}/k_j <= A`
   along the subsequence, then for `k_j<=k<k_{j+1}`,
   `delta(k)<=delta(k_{j+1})<=C k_{j+1}^2<=C A^2 k^2`; hence the
   all-`k` bound holds. Without bounded index ratio, the subsequence
   bound does not imply the all-`k` bound.
4. RA33/RA32 gives the all-`k` linear bound `delta(k)<=Ck` whenever
   its hypotheses hold; known branch data have bounded ratios
   (`Grigorchuk 2,3,5,7`; `Basilica 2,4,5,7,8`; `GS3 2,3,4`), while
   `a2t_a15` has `delta=1,2,4,8` (ratio 2, still compatible with
   quadratic all-`k` if it continued, but the logarithmic `ell`
   pattern would violate the rate).

### Refined D'-NF statements

Keep the A8 formulation for reference:
> **D'-NF:** every non-solvable, non-virtually-free finite-state
> automaton group with solvable level quotients satisfies
> `ell_n>=c sqrt(n)` infinitely often, equivalently
> `delta(k)<=C k^2` along a subsequence.

Route A9 refines this into three explicit statements:
- **D'-NF-branch (sufficient branch target):** for non-solvable
  regular branch (and, if a weak-branch variant is proved, weakly
  regular branch) groups that are not virtually free, prove
  `delta(k)<=Ck` (all `k`). RA33 reduces this to
  `St(r)<=K'` for the standard branching subgroup; it applies
  conditionally to Grigorchuk/GS3/FG, is open for Hanoi3 (K unknown)
  and Basilica (H1 obstructed).
- **D'-NF-LT:** restrict the general statement to **level-transitive**
  non-virtually-free non-solvable towers. This excludes both
  Bellaterra (virtually free, and level-transitive) and
  `a2t_a15` (non-level-transitive). No counterexample is known.
- **D'-NF-general** (all finite-state towers): if `a2t_a15` (or a
  relative) is non-solvable and not virtually free, then D'-NF-general
  is **false** unless corrected by excluding non-level-transitive tame
  towers; if `a2t_a15` is virtually free or solvable, it is excluded
  by the existing VF/solvable exclusions. This is an exact
  classification obligation.

### Exact open obligations

- **O3a (branch recurrence):** for Grigorchuk/GS3/FG prove
  `St(r)<=K'` (CSP/density) or exhibit an explicit finite `r`; for
  Hanoi3 identify `K` and prove `K'` congruence density; for Basilica
  prove a weak-branch recurrence not involving `G'>=St(m0)`. Any of
  these closes D'-NF-branch with linear `delta`.
- **O3b (tame tower classification):** settle `a2t_a15d2e5ada`
  (infinite/solvable/VF/non-VF and `ell_n` asymptotics) and similarly
  the remaining linear-order `a2t`/`a3t` records; either prove they
  are solvable/virtually free, or record them as failure families for
  D'-NF-general and restrict Route A accordingly.
- **O3c (slow-order exclusion):** prove no non-solvable,
  non-virtually-free finite-state tower has `log_2|G_n|=O(log n)`
  (or find one); RA30 gives this as the clean general obstruction.
- **O3d (rate/all-k):** decide whether D'-NF can be strengthened to
  all-`k` and linear `delta` for the branch universe; RA33 suggests
  linear is the true branch rate, while tame towers exhibit
  exponential `delta`.

---

## 5. Adversarial audit

1. **RA33 still assumes congruence density `St(r)<=K'`.** Just
   infiniteness gives finite index of `K'`, not level containment;
   without CSP the implication fails in general. Labeled conditional,
   not proved for named groups.
2. **Basilica RA32 H1 fails structurally.** `B/B'~Z^2` infinite means
   no level stabilizer is contained in `B'`, so the RA32/RA33 branch
   mechanism cannot apply as stated; the weak-branch argument is a
   different obligation.
3. **Hanoi3 branching subgroup is unknown in the ledger.** "Regular
   branch" on the structural ledger does not supply `K`; moreover
   Hanoi3 is not just infinite (maps onto `D_infinity`).
4. **a2t_0a03 proof is an infinite-group proof, not finite
   quotient data.** The word-identity BFS is exact because the
   section-word reachable set is finite (sizes 1-8, all root
   permutations trivial); the order recurrence is proved by induction
   from the section decomposition. Do not downgrade it to a level-7
   computation.
5. **a2t_0a03 is not a counterexample to D'-NF.** It is solvable
   length 3, so excluded by the non-solvable clause.
6. **a2t_a15 pattern through n=8 is only a pattern.** It is sharply
   suggestive (`ell=2+floor log2 n`, `delta=1,2,4,8`,
   `|G_n|=3*2^{3n-3}`), but `ell` could stabilize at 5 or grow
   differently; non-solvability, infinitude and virtual freeness are
   not proved. Its non-level-transitivity is established and matters
   for the D'-NF formulation.
7. **Do not apply RA21 to mixed `{2,3}` level groups.** a2t_a15's
   `G_n` are not `p`-groups; only the observed `G_n''` is a 2-group.
   Any logarithmic bound on `ell_n` must come from that 2-group layer
   plus a bound `ell_n<=ell(G_n'')+O(1)`.
8. **Finite-quotient derived orders are not infinite-group derived
   series.** For a2t_a15, `G_8^{(4)}` nontrivial proves only
   `ell(G)>=5` together with `ell(G_n)<=ell(G)`; it does not prove
   unbounded `ell`.
9. **Subsequence vs all-k:** a sparse subsequence bound with
   unbounded index ratios does not produce an all-`k` bound; however
   it is sufficient for the Route A argument, which only needs the
   lower bound at the contradiction levels.
10. **Rate distinction:** branch examples show linear `delta`;
    Bellaterra and the a2t_a15 pattern show exponential/logarithmic
    behavior. The quadratic D'-NF is far from sharp and does not
    separate these regimes by itself; the rate statement must be
    paired with the correct family restriction.

---

## 6. Reproducibility pointers

- `scripts/routeA9_ra32_and_tame.py` ->
  `output/routeA9_ra32_and_tame.json`:
  exact finite-state identity certificate for a2t_0a03; exact
  element orders through level 8 for a2t_0a03 and a2t_a15; recorded
  derived series tables through level 8; delta tables; RA32/RA33
  status table; rate/gap checks.
- Earlier exact sources read-only:
  `output/routeA8_derived_depth.json`,
  `output/routeA3_finite_group_audit.json`,
  `output/routeA4_pgroup_checks.json`,
  `results/atlas/atlas.sqlite`,
  `results/atlas/information/data/atlas_extended.sqlite`
  (`structural_ledger`).
- Level-8 a2t_a15 GAP run was a single short-timeout single-threaded
  job; its exact output is recorded in the JSON provenance and is not
  recomputed by the script.
