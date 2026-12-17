# Route A4 report: the unbounded-exponent p-group / regular-like level-action case (A-G5)

Scope: Route A sub-gap A-G5, not covered by the general Route A3 task.
Target: type-poor finite-state automaton groups whose level quotients are
`p`-groups, especially unbounded exponent; extension of L1' beyond
bounded-exponent Burnside; finite `p`-group cycle-type lower bounds and
derived-length dichotomies; Gupta-Sidki / Grigorchuk / regular-branch
`p`-groups; S' under exponential word growth; exact finite checks.

Files written in this task:
- `scripts/routeA4_pgroup_checks.py`
- `scripts/routeA4_audit.py`
- `output/routeA4_pgroup_checks.json`
- `output/routeA4_audit.json`
- this report.

No shared docs were edited.

Labels used: **PROVED**, **PROVED UNDER HYPOTHESES**, **COMPUTATIONAL**,
**GOAL**. Every claim is audited adversarially in Section 7.

---

## 0. Verdict summary

1. **L1' cannot be extended beyond bounded exponent by single-level
   finite `p`-group reasoning.** For every finite `p`-group `P` of order
   `p^m`, the regular action is faithful on `p^m` points, hence embeds
   (after conjugacy) into the Sylow `p`-subgroup `W_m \le S_{p^m}`, and
   has only `1 + \log_p \operatorname{exp}(P)` cycle types. For
   `W_m` itself, derived length `m` and regular cycle-type count `m+1`.
   Any bound `\tau \ge e^{c\,\mathrm{dl}^2}` therefore fails for finite
   `p`-groups without a **fixed rank** and a **compatible level
   sequence** hypothesis. (PROVED; Lemma A4-6.)
2. New unconditional finite `p`-group facts that do hold:
   - order vs derived length: `p^{2d-1} \le |P|` for `dl(P)=d`;
   - cycle-type vs order: `\tau(P) \ge 1+\log_p\operatorname{exp}(P)`
     for every faithful action;
   - exact p-Sylow cycle-type theorem:
     `\tau(W_n) = b_p(p^n)` (number of partitions of `p^n` into powers
     of `p`), with `\log \tau(W_n)=\Theta(n^2)` and `dl(W_n)=n`;
   - degree/embedding constraints: any finite `p`-group acting faithfully
     on `p^n` points is conjugate into `W_n`, hence has derived length
     `\le n` and exponent `\le p^n`, and cycle-type count
     `\le b_p(p^n)`.
   (PROVED; Lemmas A4-1..A4-4.)
3. **p-group specialization of RA7/RA10.1.** For fixed `r` and prime
   `p`, `\tau(P)\le T` implies
   `\exp(P)|p^{T-1}`, `|P|\le |R(r,p^{T-1})|`, and
   `\mathrm{dl}(P)\le \Lambda_{r,p}(T) :=
   \lfloor \log_2 |R(r,p^{T-1})| \rfloor`. Defining
   `T_*(r,p,d)=\min\{T:|R(r,p^{T-1})|\ge 2^d\}`, every rank-`r`
   `p`-group of derived length `d` in any faithful action has at least
   `T_*(r,p,d)` cycle types. This is unconditional but **non-effective**
   (restricted Burnside). L1'-explicit for `p`-groups is equivalent to
   an effective upper bound `\mathrm{dl}(R(r,p^a)) \le O(\sqrt{\log a})`.
   (PROVED; Lemma A4-5.)
4. **Role of L29/RA6.** Fixed state count `r` and fixed prime `p` plus
   bounded exponent is impossible for an infinite automaton group;
   hence unbounded exponent is forced. The remaining regular-like
   obstruction must be a fixed-`p`, fixed-`r`, unbounded-exponent
   compatible level sequence with subexponential cycle-type counts.
   (PROVED; Section 3.1.)
5. **p-group S'/D' status.**
   - An infinite finitely generated `p`-group is not virtually free
     (virtually free torsion groups are finite). So S' for infinite
     p-groups is exactly: **type-poor => solvable**. (PROVED; Lemma
     A4-8.)
   - For level quotients on the `p`-ary tree, `\mathrm{dl}(G_n)\le n`.
     Thus the `p`-group case of D' is `\mathrm{dl}(G_n)` bounded or
     `\ge c\sqrt n` infinitely often, inside the proved envelope
     `\mathrm{dl}(G_n)\le n`. (PROVED upper bound; lower D' is GOAL.)
   - Grigorchuk and Gupta-Sidki level quotients have linear derived
     lengths in the literature (slopes `1/2` and `1`), confirmed at
     small levels; a general regular branch `p`-group only has
     `\mathrm{dl}(G_n)\to\infty` unconditionally. (literature +
     COMPUTATIONAL; general rate GOAL.)
6. **Conditional closure:** Cover (linear radii) + p-group L1'
   (`\tau(G_n)\ge e^{c\,\mathrm{dl}_n^2}`) + D' implies S' in the
   `p`-group case, hence T. (PROVED UNDER HYPOTHESES; restates RA5
   specialized.)

---

## 1. Standing setting

Let `G` be a finite-state Mealy automaton group with `r` states and
level quotients `G_n` acting faithfully on level `n`. The **p-group
case** means every `G_n` is a finite `p`-group for one fixed prime `p`.
On the `p`-ary tree (`A=p`) the level has `p^n` vertices. For binary and
ternary trees this is the concrete `p=2` and `p=3` setting of
Grigorchuk, Gupta-Sidki and the atlas `p`-group quotients. All actions
in the lemmas below are faithful unless explicitly stated; faithfulness
is needed for "cycle type determines element order".

Write:
- `\tau_\Omega(P)` = number of distinct cycle types of `P` on the
  faithful `P`-set `\Omega`;
- `\mathrm{dl}(P)` = derived length;
- `\operatorname{exp}(P)` = exponent;
- `b_p(N)` = number of partitions of `N` into powers of `p`;
- `R(r,m)` = largest finite `r`-generated group of exponent dividing
  `m` (restricted Burnside group, Zelmanov).

---

## 2. Finite p-group lemmas

### Lemma A4-1 (order / power cycle-type lower bound) — PROVED

Let `P` be a finite group acting faithfully on a finite set `\Omega`,
and let `\tau(P)` be the number of cycle types realized. If `g\in P`
has order `n`, then `\tau(P)\ge \tau_{\rm div}(n)`, where
`\tau_{\rm div}(n)` is the number of positive divisors of `n`.
Proof: the cycle type of a permutation determines its order (the lcm of
the cycle lengths); in a faithful action the order of `g` equals its
permutation order. For each `d|n`, `g^{n/d}` has order `d`, so the
powers `g^{n/d}` have pairwise distinct orders and hence pairwise
distinct cycle types. QED.

For a finite `p`-group `P` with `\operatorname{exp}(P)=p^a`:
`\tau(P)\ge a+1`, and in the **regular action**
`\tau_{\rm reg}(P)=a+1` exactly (an element of order `p^j` consists of
`|P|/p^j` cycles of length `p^j`; the orders realized are precisely
`p^0,\ldots,p^a`).

### Lemma A4-2 (order vs derived length) — PROVED

Let `P` be a finite `p`-group of order `p^m` and derived length `d\ge1`.
Then
\[
m \ge 2d-1, \qquad\text{i.e.}\qquad |P|\ge p^{2\,\mathrm{dl}(P)-1}.
\]
Proof by induction on `d`. For `d=1`, `|P|\ge p`. For `d\ge2`, `P` is
nonabelian, so `d(P)=\dim_{\mathbb F_p} P/\Phi(P)\ge2` and
`P'\le\Phi(P)` (since `P/\Phi(P)` is elementary abelian), hence
`|P'|\le |P|/p^2`. Since `\mathrm{dl}(P')=d-1`,
`|P'|\ge p^{2(d-1)-1}` by induction, giving
`|P|\ge p^2|P'|\ge p^{2d-1}`. QED.

The bound is sharp for `d=1,2` (cyclic `C_p`, nonabelian order `p^3`)
and not sharp in general (for `p=2`, order `2^5=32` has no derived
length 3 group; the first example is order `2^7`, checked
COMPUTATIONALLY).

### Lemma A4-3 (Sylow p-subgroup of the p-ary tree: exact cycle types, rank, derived length) — PROVED (with standard wreath facts)

Let `W_n` be the Sylow `p`-subgroup of `\mathrm{Aut}(T_n^{(p)})`
(equivalently, of `S_{p^n}`). Then:
1. `W_n = W_{n-1}\wr C_p` (regular wreath), order
   `p^{(p^n-1)/(p-1)} = p^{v_p((p^n)!)}`, exponent `p^n`.
2. `d(W_n)=n`, i.e. `W_n/\Phi(W_n)\cong (C_p)^n`.
3. `\mathrm{dl}(W_n)\le n` (and `=n` by the standard iterated-wreath
   theorem; confirmed computationally for `(p,n)=(2,1..4),(3,1,2)`).
4. The set of cycle types of `W_n` on level `n` is exactly the set of
   all partitions of `p^n` into powers of `p`. Hence
   `\tau(W_n)=b_p(p^n)`.
5. `b_p(p^n)` satisfies
   \[
   p^{m(m-1)/2}\le b_p(p^n)\le p^{(n+1)(n+2)/2},
   \qquad m=\lfloor n/2\rfloor,
   \]
   so `\log b_p(p^n)=\Theta(n^2)`. For `W_n`, the level action therefore
   has `e^{\Theta(n^2)}` cycle types while the regular action of the
   same group has only `n+1`.

Proof of (4): every element of `W_n` has `p`-power order, so every
cycle length is a power of `p` and the cycle type is a `p`-power
partition of `p^n`. Conversely, given a partition of `p^n` into powers
of `p`, choose a permutation with that cycle type; its order is a
power of `p`, so it is a `p`-element of `S_{p^n}`, hence lies in some
Sylow `p`-subgroup of `S_{p^n}`; all Sylow `p`-subgroups are conjugate,
and cycle type is invariant under conjugacy. Since `W_n` is a Sylow
`p`-subgroup (its order matches `v_p((p^n)!)`), the cycle type occurs
in `W_n`.
Proof of (5): upper bound: multiplicities `a_j` of `p^j` satisfy
`a_j\le p^{n-j}`, giving at most
`\prod_{j=0}^n(p^{n-j}+1)\le p^{(n+1)(n+2)/2}` vectors. Lower bound:
put `m=\lfloor n/2\rfloor`; choose
`a_j\in\{0,\ldots,p^{j-1}-1\}` for `j=1,\ldots,m` and let `a_0` be
the nonnegative remainder `p^n-\sum_{j=1}^m a_jp^j` (the sum is
`<p^{2m}\le p^n`). This yields `\prod_{j=1}^m p^{j-1}=p^{m(m-1)/2}`
distinct partitions. QED.
Proof of (2): generation by `n` elements is recursive: take the top
`p`-cycle and embed `n-1` generators of `W_{n-1}` in one subtree;
conjugation by the top cycle supplies all subtrees. For the lower bound
define, for `j=1,\ldots,n`, the homomorphism
`S_j:W_n\to C_p` as the sum modulo `p` of the local root-permutation
exponents over all vertices at depth `j-1`. The sum is additive because
multiplication permutes the level vertices. On the recursive generating
set the matrix `(S_j(g_k))` is triangular with nonzero diagonal, so
the `S_j` are linearly independent and `\dim W_n/\Phi(W_n)\ge n`.
QED.
Proof of (3) upper: `W_n` is an extension of `C_p` by `W_{n-1}^p`;
`\mathrm{dl}(A^p)=\mathrm{dl}(A)` and the extension inequality
`\mathrm{dl}(E)\le\mathrm{dl}(N)+\mathrm{dl}(Q)` give `\le n` by
induction. QED (exact equality is classical; see audit Section 7).

### Lemma A4-4 (faithful actions on `p^n` points) — PROVED

Let `P` be a finite `p`-group acting faithfully on a set `\Omega` of
size `N`.
1. If `N=p^n`, then `P` is conjugate in `S_{p^n}` into `W_n`; hence
   \[
   \mathrm{dl}(P)\le n,\qquad
   \operatorname{exp}(P)\le p^n,\qquad
   \tau_\Omega(P)\le b_p(p^n).
   \]
2. Every finite `p`-group `P` of order `p^m` has a faithful regular
   action on `p^m` points, so its image is conjugate into `W_m`; in
   this action `\tau_{\rm reg}(P)=1+\log_p\operatorname{exp}(P)`.

Proof: (1) `P` is a `p`-subgroup of `S_{p^n}`, all Sylow
`p`-subgroups are conjugate, and `W_n` is one of them. Derived length
and exponent monotonicity under subgroups give the bounds (derived
length of `W_n` at most `n` by Lemma A4-3(3), exponent at most `p^n`
also by cycle length: an element of order `p^a` has a cycle of length
`p^a` in a faithful action, so `p^a\le p^n`). Cycle lengths are powers
of `p` summing to `p^n`, so the cycle type is a `p`-power partition.
(2) is Cayley's regular action plus Sylow conjugacy; the cycle-type
count follows from Lemma A4-1. QED.

### Lemma A4-5 (p-group specialization of RA7/RA10.1) — PROVED

Let `P` be a finite `p`-group generated by at most `r` elements and
acting faithfully on a finite set, with `\tau(P)\le T`. Then:
\[
\operatorname{exp}(P)\mid p^{T-1},\qquad
|P|\le |R(r,p^{T-1})|,\qquad
\mathrm{dl}(P)\le \Lambda_{r,p}(T):=\left\lfloor
\log_2 |R(r,p^{T-1})|\right\rfloor.
\]
Proof: by Lemma A4-1, `T\ge a+1` where `\operatorname{exp}(P)=p^a`;
restricted Burnside bounds an `r`-generated group of exponent dividing
`p^{T-1}` by `R(r,p^{T-1})`; and a group of derived length `d` has
order at least `2^d`. QED.

Define, for `d\ge1`,
\[
T_*(r,p,d)=\min\{T\ge1:|R(r,p^{T-1})|\ge 2^d\}
\]
(the minimum exists because `C_{p^{T-1}}` is an allowed quotient, so
`|R(r,p^{T-1})|\to\infty`). Then every finite rank-`r` `p`-group of
derived length `d` in every faithful action satisfies
\[
\tau(P)\ge T_*(r,p,\mathrm{dl}(P)).
\]
This is the exact p-group version of RA10.1. It is unconditional but
non-effective.

**Effective reformulation.** L1'-explicit for rank-`r` `p`-groups in
all faithful actions, namely `\tau(P)\ge e^{c\,\mathrm{dl}(P)^2}` for
some absolute `c>0`, is equivalent to an effective upper bound
\[
\mathrm{dl}(R(r,p^a)) \le O(\sqrt{\log a}).
\]
Indeed, `\tau(P)\le T` forces `\operatorname{exp}(P)\le p^{T-1}`, so
the bound says `\mathrm{dl}(P)\le O(\sqrt{\log T})`; conversely apply
the bound to the regular action of `R(r,p^a)`, whose cycle-type count
is `a+1`. No such effective bound is known: restricted Burnside is
non-effective. This does **not** mean L1'-explicit is false; it means
the finite-group route to it is blocked on quantitative restricted
Burnside. (See audit: unrestricted universal L1 fails, Lemma A4-6.)

### Lemma A4-6 (rank barrier and failure of universal L1) — PROVED

1. For every `n\ge1`, the group `W_n` has derived length `n` and, in
   its regular action, exactly `n+1` cycle types. Hence for any
   constant `c>0` and all sufficiently large `n`,
   `n+1 < e^{c n^2}`: the universal finite-group statement
   "`\tau(P)\ge e^{c\,\mathrm{dl}(P)^2}` for every finite `p`-group and
   every faithful action" is FALSE, even in the unbounded-exponent
   p-group class.
2. `d(W_n)=n` (Lemma A4-3(2)), so this family has unbounded rank and
   does not directly refute a **fixed-r** automaton version of L1'.
   It shows that any proof of L1' for automaton level quotients must use
   both the fixed generator rank `r` and compatibility/self-similarity
   across levels, not merely that the group is a `p`-group acting on
   `p^n` points.
3. Single-level regular-like `p`-groups exist at all sizes: every
   finite `p`-group `P` of order `p^m` embeds as a regular subgroup of
   `W_m` (Lemma A4-4(2)); its cycle-type count there is
   `1+\log_p\operatorname{exp}(P)`. For instance:
   - regular `D_8` order 8, degree 8: `\mathrm{dl}=2`, `\tau=3`;
   - the order-27 exponent-3 Heisenberg group: `\mathrm{dl}=2`,
     regular degree 27, `\tau=2`;
   - a transitive order-27 exponent-3 group of degree 9:
     `\mathrm{dl}=2`, `\tau=3`.
   (all verified COMPUTATIONALLY; see Section 5).

### Lemma A4-7 (elementary exponent/type consequences) — PROVED

For a finite `p`-group `P` acting faithfully on `N` points,
\[
1+\left\lfloor\log_p\operatorname{exp}(P)\right\rfloor \le \tau(P)
\le b_p(N),\qquad
\operatorname{exp}(P)\le p^{\lfloor\log_p N\rfloor}.
\]
Consequently, for level quotients `G_n` of a fixed `r`-state p-automaton:
- `\mathrm{dl}(G_n)` unbounded `\Rightarrow` `\operatorname{exp}(G_n)`
  unbounded `\Rightarrow` `\tau(G_n)\to\infty`;
- if `\tau(G_n)\le T` then `\mathrm{dl}(G_n)\le\Lambda_{r,p}(T)`.

The first implication is also RA6/RA8; the quantitative form through
`\operatorname{exp}` is new only in making explicit that order-based
lower bounds alone are linear in `\log_p\operatorname{exp}`.

---

## 3. Interaction with L29/RA6, D', S' and regular branch p-groups

### 3.1 L29/RA6 specialization — PROVED

Because `G` is infinite, finitely generated, residually `p` (all level
quotients are `p`-groups and level stabilizers intersect trivially), and
generated by `r` state images:
- if `\operatorname{exp}(G_n)\mid m` uniformly, then
  `|G_n|\le |R(r,m)|` uniformly, surjectivity and monotone orders make
  `|G_n|` eventually constant, and the inverse limit is finite,
  contradicting infinitude (L29/RA6);
- therefore `\operatorname{exp}(G_n)` is unbounded, and in fact tends
  to infinity;
- if `G` is non-solvable, then `\mathrm{dl}(G_n)` is unbounded (RA1),
  and by Lemma A4-5 `\operatorname{exp}(G_n)` and `\tau(G_n)` are
  unbounded.

Thus the bounded-exponent Burnside regular-action obstruction is
completely removed for fixed `p,r`. Any surviving p-group obstruction
must have:
\[
p,\ r\ \text{fixed},\qquad
\operatorname{exp}(G_n)\to\infty,\qquad
\mathrm{dl}(G_n)\to\infty,\qquad
\tau(G_n)\ \text{subexponential on Cover radii}.
\]

### 3.2 S' in the p-group case — PROVED reduction

**Lemma A4-8 (audit-corrected scope).** Let `G` be an infinite
finitely generated **torsion `p`-group** of exponential word growth
(not merely a group with `p`-group level quotients). Then `G` is not
virtually free, and S' for this `G` is equivalent to
`type-poor balls => G solvable`.
Proof. If `G` is virtually free, it has a free subgroup of finite
index. A nontrivial free group contains elements of infinite order,
impossible in a torsion `p`-group; so that finite-index free subgroup
would be trivial, forcing `G` finite, contradiction. Solvable `G` of
exponential growth is not virtually nilpotent (Gromov), so
Breuillard-de Cornulier gives exponential conjugacy growth (RA4). QED.
**Audit correction:** the parenthetical claim that a finite-state
automaton group whose level quotients are `p`-groups is automatically
a torsion `p`-group is FALSE: the Bellaterra group `C2*C2*C2` is
virtually free with exponential growth and has 2-group level quotients
(RA21.1), and the odometer has cyclic `p^n` level quotients but is
`Z`. Thus in the automaton `p`-group-quotient case S' must retain the
virtually-free alternative (as D'-NF does); A4-8 only excludes VF for
abstract torsion `p`-groups.

### 3.3 D' in the p-group case — upper bound PROVED, lower bound GOAL

**Lemma A4-9 (degree envelope) — PROVED.** If `G` acts level-transitively
on the `p`-ary tree and all `G_n` are `p`-groups, then
\[
\mathrm{dl}(G_n)\le n
\]
for every `n`. Proof: `G_n\le \mathrm{Aut}(T_n^{(p)})` is a `p`-group,
hence conjugate into `W_n`, and `\mathrm{dl}(W_n)\le n` (Lemma
A4-3(3)). QED.

Thus D' in the `p`-group case has the exact form:
either `\mathrm{dl}(G_n)` is bounded (equivalently `G` is solvable by
RA1), or `\mathrm{dl}(G_n)\ge c\sqrt n` for infinitely many `n`,
inside the proved upper envelope `\le n`.

- **GOAL A4-G2 (p-group D').** Prove `\mathrm{dl}(G_n)\ge c\sqrt n`
  infinitely often for every non-solvable finite-state `p`-automaton
  group. No counterexample mechanism or proof is known. For general
  non-solvable branch `p`-groups only `\mathrm{dl}(G_n)\to\infty` is
  available (RA1); a rate would need derived-depth control.

**Regular branch p-groups.**
- If `G` is a regular branch `p`-group, non-solvability gives
  `\mathrm{dl}(G_n)\to\infty` (RA1; no branch hypothesis needed for
  this qualitative statement).
- The Grigorchuk 2-group and the Gupta-Sidki GGS `p`-groups are regular
  branch `p`-groups of exponential growth. Literature recorded in the
  atlas gives:
  - Grigorchuk: `\mathfrak G^{(n)}=\mathrm{Rist}(2n-3)` for `n\ge3`,
    giving `\mathrm{dl}(G_m)=\Theta(m)` with slope `1/2`;
  - GGS: derived series theorem of arXiv:2208.14975; the measured
    slope is `1` (`\mathrm{dl}(G_m)=m`).
  - **Audit note:** the atlas sentence that
    `G^{(n)}\subseteq\mathrm{St}_G(n)` "forces `\mathrm{dl}_n\ge n`"
    is directionally backwards: the inclusion alone gives the upper
    bound `\mathrm{dl}(G_n)\le n`; equality needs the matching
    non-containment `G^{(n-1)}\not\subseteq\mathrm{St}_G(n-1)`. Our
    exact data confirm equality for GS3 at `n=1..4`.
- **Lemma A4-10 (derived-depth hypothesis) — PROVED UNDER HYPOTHESES.**
  If for some constants `c,c'>0` the derived series of `G` satisfies
  "`G^{(d)}\ne1` implies `G^{(d)}` acts nontrivially on some level
  `\le cd+c'`", then `\mathrm{dl}(G_n)\ge (n-c')/c` for all large `n`.
  In particular `D'` (indeed linear D') holds. Proving such a
  depth-linear derived-series bound for an arbitrary regular branch
  `p`-group (not just the named GGS/Grigorchuk families) is open.

### 3.4 Conditional closure of S' in the p-group case — PROVED UNDER HYPOTHESES

**Theorem A4-11.** Let `G` be a finite-state p-automaton group of
exponential word growth with `r` states, supported on cover radii
`R_n\le Cn` (`\pi_n(B_{R_n}(G))=G_n`). Assume:
1. **p-L1':** `\tau(G_n)\ge e^{c\,\mathrm{dl}(G_n)^2}` or
   `\mathrm{dl}(G_n)` bounded (auto if `G` solvable);
2. **p-D':** if `G` is non-solvable then
   `\mathrm{dl}(G_n)\ge c'\sqrt n` infinitely often.
Then `G` is either solvable or balls are not type-poor; i.e. S' holds
for `G`, and `G` has exponential conjugacy growth (T) by RA4.

Proof: assume balls are type-poor. Cover gives
`\tau(G_n)\le e^{\varepsilon R_n}\le e^{\varepsilon Cn}` for all
`\varepsilon>0` and large `n`. p-L1' gives
`e^{c\,\mathrm{dl}_n^2}\le e^{\varepsilon Cn}`, so
`\mathrm{dl}_n=o(\sqrt n)`. By p-D', `G` cannot be non-solvable, so it
is solvable; RA4 finishes. QED.

This isolates the exact remaining p-group hypotheses: p-L1',
p-D', and Cover. Note p-L1' here is needed only for automaton level
actions, not for all finite `p`-group actions (where it is false by
Lemma A4-6).

---

## 4. What can and cannot be proved about L1' beyond bounded exponent

1. **Bounded exponent:** done (L29/RA6); the fixed-`r`,`p` regular-like
   obstruction with bounded exponent is impossible. (PROVED.)
2. **Unbounded exponent, universal finite-group L1':** false, even for
   regular actions of the Sylow groups `W_n` (`\mathrm{dl}=n`,
   `\tau_{\rm reg}=n+1`) and in general by
   `\tau_{\rm reg}(P)=1+\log_p\operatorname{exp}(P)`. (PROVED; Lemma
   A4-6.)
3. **Unbounded exponent, fixed-rank p-groups in arbitrary faithful
   actions:** `\tau(P)\ge T_*(r,p,\mathrm{dl}(P))` is unconditional but
   non-effective. Any explicit `e^{c\,\mathrm{dl}^2}` lower bound is
   equivalent to an effective restricted-Burnside derived-length bound
   `\mathrm{dl}(R(r,p^a))\le O(\sqrt{\log a})`, currently far beyond
   known restricted Burnside bounds. (PROVED reduction; explicit bound
   GOAL A4-G1.)
4. **Unbounded exponent, automaton level actions:** could be weaker
   than arbitrary faithful actions (compatibility and self-similarity
   are extra). This is the only remaining route to L1'. The finite
   data are compatible with `e^{c\,\mathrm{dl}^2}` growth (named families
   have positive `\log\tau/\mathrm{dl}^2`: Grigorchuk levels 3,4 give
   `0.256,0.370`; GS3 level 3 gives `0.216`), but finite levels cannot
   prove an asymptotic rate. (COMPUTATIONAL/GOAL.)

---

## 5. Exact finite checks (COMPUTATIONAL)

Scripts: `scripts/routeA4_pgroup_checks.py` and
`scripts/routeA4_audit.py`. All checks below are exact finite
computations; none is used as an asymptotic proof.

### 5.1 Sylow `W_n`: exact cycle-type and partition equality

Enumerated all elements of `W_n` for `(p,n)=(2,1..4),(3,1..2)` and
compared with the DP count `b_p(p^n)`; GAP provided order, exponent,
derived length and generator rank.

| `p` | `n` | degree | `|W_n|` | exp log `a` | dl | rank | `tau(W_n)` | `b_p(p^n)` | regular `tau` |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 2 |
| 2 | 2 | 4 | 8 | 2 | 2 | 2 | 4 | 4 | 3 |
| 2 | 3 | 8 | 128 | 3 | 3 | 3 | 10 | 10 | 4 |
| 2 | 4 | 16 | 32768 | 4 | 4 | 4 | 36 | 36 | 5 |
| 3 | 1 | 3 | 3 | 1 | 1 | 1 | 2 | 2 | 2 |
| 3 | 2 | 9 | 81 | 2 | 2 | 2 | 5 | 5 | 3 |

All `tau(W_n)=b_p(p^n)` equalities hold; all lie inside the proved
elementary partition bounds; the regular/tree contrast is exact.

### 5.2 Named p-automaton level quotients

GAP+FR computations of level quotients of the standard Grigorchuk
2-group and Gupta-Sidki `G(3)`. Full cycle-type counts come from
conjugacy classes of the faithful level permutation action + cycle
lengths; levels marked `PCOLINE` are order/exponent/derived-length
only (group orders too large for a class census here).

| group | level | degree | `log_p|G_n|` | exp log | dl | classes | `tau` | regular `tau` | `b_p(deg)` |
|---|---|---|---|---|---|---|---|---|---|
| Grigorchuk | 1 | 2 | 1 | 1 | 1 | 2 | 2 | 2 | 2 |
| Grigorchuk | 2 | 4 | 3 | 2 | 2 | 5 | 4 | 3 | 4 |
| Grigorchuk | 3 | 8 | 7 | 3 | 3 | 20 | 10 | 4 | 10 |
| Grigorchuk | 4 | 16 | 12 | 3 | 3 | 61 | 28 | 4 | 36 |
| Grigorchuk | 5 | 32 | 22 | 4 | 4 | - | - | 5 | 202 |
| GS3 | 1 | 3 | 1 | 1 | 1 | 3 | 2 | 2 | 2 |
| GS3 | 2 | 9 | 3 | 1 | 2 | 11 | 3 | 2 | 5 |
| GS3 | 3 | 27 | 7 | 2 | 3 | 59 | 7 | 3 | 23 |
| GS3 | 4 | 81 | 19 | 2 | 4 | - | - | 3 | 239 |

Observations:
- Grigorchuk level 3 equals `W_3` (`|G_3|=128`, `tau=10=b_2(8)`);
  level 4 has `tau=28 < b_2(16)=36`.
- GS3 level 4 has `dl=4` but exponent only `9` (`a=2`):
  order-based cycle-type lower bounds give only `3` regular cycle
  types; actual level 3 action already has `tau=7 > 3`. This directly
  shows that derived length is not controlled by exponent alone even in
  the model branch p-groups.
- `tau` exceeds the regular action count by factors growing with level
  (Grigorchuk level4: `28/4=7`; GS3 level3: `7/3=2.33`), consistent
  with non-regular level actions.
- All bounds `regular_tau <= tau <= b_p(degree)`,
  `exp log <= level`, `dl <= level` hold on every full record
  (audit violations zero).

### 5.3 Transitive p-groups of degrees 8, 9, 16

Exhaustive over `p`-groups in the GAP transitive-groups catalogs for
degrees 8 (26 groups, all 2-groups) and 9 (5 groups, all 3-groups);
degree 16 filtered to `|G| <= 4096` and generator rank `<= 3`
(1001 of 1427 transitive 2-groups; catalog total 1954). Computed
order, exponent, derived length, generator rank and exact cycle-type
count on the natural transitive action.

| degree | `p` | included | dl | count | min `tau` | min example `(order, exp log, rank, tau)` |
|---|---|---|---|---|---|---|
| 8 | 2 | 26/26 | 1 | 3 | 2 | (8, 1, 3, 2) |
| 8 | 2 | | 2 | 22 | 3 | (8, 2, 2, 3) |
| 8 | 2 | | 3 | 1 | 10 | (128, 3, 3, 10) |
| 9 | 3 | 5/5 | 1 | 2 | 2 | (9, 1, 2, 2) |
| 9 | 3 | | 2 | 3 | 3 | (27, 1, 2, 3) |
| 16 | 2 | 1001/1427 | 1 | 4 | 3 | (16, 2, 3, 3) |
| 16 | 2 | | 2 | 444 | 3 | (16, 2, 3, 3) |
| 16 | 2 | | 3 | 553 | 6 | (128, 3, 3, 6) |

All records satisfy:
`tau >= 1 + exponent_log`, `tau <= b_p(degree)`, `dl <= log_p(degree)`
(zero violations). Low-type regular-like actions occur at each degree
(e.g. degree 8 dl2 tau3; degree 9 dl2 tau3; degree 16 dl2 tau3), so no
single-level lower bound in terms of derived length can be sharp.
The degree-16 max `tau` among dl3 records is 29; `W_4` (order 32768,
rank 4, dl4) is outside the rank filter and has `tau=36`.

### 5.4 Small p-group census and regular Heisenberg

GAP SmallGroups:
- `p=2`, order `<= 2^7` (all 1+2+5+14+51+267+2328 = 2668 groups):
  max derived lengths `1,1,2,2,2,2,3`; at order `2^7=128` the first
  derived-length-3 group is SmallGroup(128,134), which has
  `|G|=128`, `exp=8`, `dl=3`, `rank=2`. Minimum exponent log at the
  max derived length is 3 there.
- `p=3`, order `<= 3^6` (all 1+2+5+15+67+504 = 594 groups): max
  derived length 2 up to order 729; minimum exponent log attaining
  derived length 2 is 1 (exponent 3), e.g. SmallGroup(27,3) (rank 2).
  This audited fact kills any naive universal bound `a >= d` for
  exponents vs derived lengths of finite p-groups of unbounded rank.
- order bound `|P| >= p^{2 d-1}`: zero violations over all 3262 groups.
- regular action of the order-27 exponent-3 Heisenberg group
  (degree 27): `dl=2`, `tau_reg=2`. This is an explicit regular-like
  faithful action of a nonabelian `p`-group with derived length 2.

### 5.5 Atlas level-3 p-group quotients

Existing `output/pgroup_structure_audit.json` has 129 atlas level-3
p-group quotients (107 of them 2-groups, 22 3-groups). Audited fields:
- the field named `d_gap` is the Frattini generator rank
  `\dim P/\Phi(P)`, not derived length;
- the field named `exponent` is actually `v_p(|P|)` (checked on all
  129 records: exact match with `log_p|P|`, 0 mismatches), not the
  group exponent.
With those corrections: order bound `|P| >= p^{d(P)}` holds for all
129; `v_2(|P|) <= 15`, `v_3(|P|) <= 9`; generator ranks 1,2,3.
Actual level group exponents and derived lengths are not stored in that
JSON; the named-family table above supplies exact ones.

---

## 6. Counterexample mechanisms and open goals

### 6.1 List of goals

- **GOAL A4-G1 (p-group L1' quantitative).** For fixed state rank `r`
  and prime `p`, prove either
  `T_*(r,p,d)\ge e^{c d^2}` for automaton level actions, or directly
  `\tau(G_n)\ge e^{c\,\mathrm{dl}(G_n)^2}`. Equivalently (for the
  unrestricted faithful-action version) an effective restricted-Burnside
  derived-length bound `\mathrm{dl}(R(r,p^a))=O(\sqrt{\log a})`. Likely
  false for all faithful actions if restricted Burnside derived lengths
  grow faster, so the automaton-specific version is the meaningful one.
- **GOAL A4-G2 (p-group D').** For non-solvable finite-state
  `p`-automaton groups, prove `\mathrm{dl}(G_n)\ge c\sqrt n`
  infinitely often (upper bound `\le n` is proved).
- **GOAL A4-G3 (p-group Cover/Step 1).** Ordered support-pattern
  injection and linear Cover radii; unchanged from Route A/A2/A3. All
  p-group reductions above conditional on Cover share this gap.
- **GOAL A4-G4 (regular branch derived depth).** Prove a depth-linear
  lower bound on the action level of `G^{(d)}` for general non-solvable
  regular branch `p`-groups (Lemma A4-10 hypothesis).

### 6.2 Counterexample mechanisms

A counterexample to S' in the `p`-group case is necessarily an infinite
finitely generated finite-state `p`-group `G` with:
- exponential word growth;
- non-solvable (`\mathrm{dl}(G_n)` unbounded, RA1);
- level quotients `p`-groups with `\operatorname{exp}(G_n)\to\infty`
  (RA6) and `\mathrm{dl}(G_n)\le n` for the `p`-ary tree;
- type-poor balls, so on Cover radii `\tau(G_n)\le e^{o(R_n)}`.

Mechanisms that could realize this, ordered by plausibility/obstruction:

- **M1 (excluded): bounded-exponent regular Burnside-like chain.**
  Level quotients of exponent `p` acting almost regularly. Excluded by
  RA6/L29 for fixed `r,p`; the finite-stage models (regular order-27
  exponent-3 Heisenberg, etc.) show why it would otherwise exist.
- **M2: unbounded-exponent near-regular compatible chain.** A compatible
  sequence `G_n` of `r`-generated `p`-groups with near-regular level
  actions (`\tau(G_n)` close to
  `1+\log_p\operatorname{exp}(G_n)=O(n)`) and unbounded derived length.
  Single-level models exist (regular subgroups of `W_m`), but the
  compatibility/self-similarity constraint with fixed state count `r`
  is the unknown obstacle. Candidate finite test: search finite-state
  `p`-automata whose level quotients are order `p^n` regular groups
  (then `\tau\le n+1`); if any is non-solvable with exponential growth,
  S' fails. None is known.
- **M3: order-rigid but non-regular p-group actions.** Actions where
  distinct conjugacy classes of the same order nevertheless collapse to
  few cycle types, while exponent grows at most polynomially in level
  (`\log_p\operatorname{exp}(G_n)=O(n)`). Named branch p-groups fail
  order-rigidity empirically (Grigorchuk level4 `tau=28` vs regular 4;
  GS3 level3 `tau=7` vs regular 3). A proof of L1' would show this
  collapse cannot persist with unbounded derived length under
  compatibility.
- **M4: D'-failure without L1'-failure.** A non-solvable `p`-automaton
  group with `\mathrm{dl}(G_n)` growing slower than `\sqrt n`. This
  would refute D' (p-group version) but not necessarily L1'/S'. No
  examples; named families have linear slopes.

---

## 7. Adversarial audit

1. **W_n cycle-type completeness.** The converse direction uses
   conjugacy of Sylow `p`-subgroups of `S_{p^n}` and the fact that
   `W_n` is one (order `p^{(p^n-1)/(p-1)}=p^{v_p((p^n)!)`). Cycle type
   is conjugacy invariant in `S_{p^n}`. No gap. PROVED.
2. **Derived length of W_n.** The upper bound `\le n` is proved cleanly
   by the wreath extension inequality. Exact equality `=n` is cited as
   the standard iterated-wreath derived-length theorem and verified by
   GAP for `(2,1..4),(3,1..2)`. It is used only for the "saturation"
   statements and the `W_n` counterexample family; the degree-derived
   bound `dl(P)\le n` for arbitrary `p`-subgroups of `S_{p^n}` uses only
   the proved upper bound. If one refuses the classical lower bound,
   the exact family `dl(W_n)=n` remains COMPUTATIONAL at small `n`;
   everything else stands.
3. **Rank `d(W_n)=n`.** Proved by the explicit triangular homomorphisms
   `S_j` plus recursive generation; verified by GAP `n\le4` (binary) and
   `n\le2` (ternary). The additive argument for `S_j` must be read with
   vertex reindexing under multiplication; it is valid because the local
   root actions lie in abelian `C_p`. No gap.
4. **Faithfulness in Lemma A4-1.** Cycle type determines permutation
   order, which equals group element order only in a faithful action.
   All level and regular actions considered are faithful. Nonfaithful
   actions are explicitly excluded.
5. **Regular-action embedding changes the tree structure.** Lemma
   A4-4(2) conjugates the regular action into some Sylow `W_m`; the
   conjugating permutation need not preserve the fixed rooted tree
   labeling. Hence single-level regular-like examples do not directly
   produce level quotients of a fixed automaton. This is why M1/M2 are
   stated as compatibility problems; we do not claim a counterexample.
6. **T_* is over all faithful actions.** `T_*(r,p,d)` lower bound comes
   from RA7 and applies to every faithful action, including regular.
   Regular actions make `T_*` potentially much smaller than an
   automaton-level-only bound; L1'-explicit for automaton levels could
   hold even if the all-actions version fails. The report keeps these
   domains separate.
7. **Restricted Burnside non-effectivity.** Lemma A4-5 is unconditional
   only because `R(r,p^{T-1})` exists (Zelmanov). No effective rate is
   extracted; the equivalence with `dl(R(r,p^a))=O(\sqrt{\log a})` is
   an exact reformulation, not a proof of either side.
8. **GS3 derived-series direction.** The atlas statement that
   `G^{(n)}\subseteq St(n)` "forces `dl_n\ge n`" is off by direction:
   inclusion gives `dl_n\le n`. Exact GS3 small levels do attain
   `dl_n=n`; the literature must supply the matching lower bound or
   tightness. Flagged in Section 3.3.
9. **Atlas field mislabels.** `pgroup_structure_audit.json` uses
   `d_gap` for Frattini generator rank and `exponent` for
   `v_p(|P|)=log_p|P|`. Both were discovered during the audit and
   corrected in `output/routeA4_audit.json`; no derived-length or
   group-exponent claims are made for those 129 records.
10. **Small census caps.** Binary SmallGroups only up to order 128 and
    ternary up to 729; the order-256 binary census (56092 groups) was
    not run. The degree-16 transitive sweep is filtered to order
    `<=4096` and rank `<=3`; it excludes `W_4` and some higher-order
    groups. Conclusions from these tables are only finite-level checks,
    not extrapolations. The filtered sweep took well under its timeout
    and all inequality checks passed.
11. **Finite-level type ratios do not prove asymptotic growth.** The
    Grigorchuk/GS3 positive values of `\log\tau/\mathrm{dl}^2` are at
    levels 1--4; the atlas itself notes the GS3 type rate can also fit
    `e^{c\sqrt R}` at small radii. We make no asymptotic claim from
    them; only the exact bounds and the proved `W_n` growth are
    asymptotic.
12. **No shared docs edited.** New files are exactly the two scripts,
    two JSON outputs, and this report.
