# Route A32 report: abelian classes, derived-section data and branching obstructions for the binary candidates (2026-12-17)

Scope: A-O3 follow-up on `a3_b6433869c4` (`b`) and `a3_cc0577ec6c` (`cc`).
Labels: **PROVED**, **PROVED (COMPUTATIONAL CERTIFICATE)**, **COMPUTATIONAL**,
**PROVED UNDER HYPOTHESES**, **GOAL / OPEN**.
No shared docs edited. New files: `scripts/routeA32_checks.g`, this report; all checks light single-threaded GAP (degrees 16--64), `nice -n 10`.
## 0. Summary

1. **Route 1 is decisively negative: supported elements do not lie in `G'`.**
   All A29 supported infinite-order words map nontrivially to `G_5/G_5'` and
   `G_6/G_6'`; since `pi_n(G') <= G_n'`, none lies in `G'`
   (**PROVED (COMPUTATIONAL CERTIFICATE)**).  For `b`, `G_5^{ab}=C2^3`,
   `A,B,C` are independent order-2 classes, and `p,q,hb,wb` have nonzero
   order-2 classes.  For `cc`, `G_5^{ab}=C2 x C2 x C4`, `A,B,C` have order 4,
   and `h,p,S,w,SwS` all have nonzero order-2 classes.  The proposed
   derived-subgroup branching hypothesis is therefore false as stated.
2. **Route 2 gives exact finite section/fiber data and an all-n reduction;**
   the all-n hypothesis is OPEN.  For both candidates `D_n=G_n'` has equal
   section projections `P` on both branches and equal supported kernel
   images `N`, with `|D_n|=|P||N|`, `[N:P']=2`, and `P/N` abelian.  At
   `n=5,6`, `|D_n'|=|P'| |[P,N]|` holds (COMPUTATIONAL).  If
   `ell(R_n) >= ell(G_{n-1})` for all `n>=3`, where `R_n=pi_0(G_{n+1}')`,
   then `ell_m >= 1+floor(m/2)` for all `m`, so `ell_m` is unbounded and
   `G` is non-solvable (**PROVED implication**).  Finite checks hold at
   `n=4,5`; no all-n proof was found.
3. **Route 3 rules out two naive branch subgroups.**  `G'` is not regular
   branch over itself: the supported pair `([A_{n-1},B_{n-1}],1)` is absent
   from `G_5'` and `G_6'` for both candidates (and `[B,C]` for `cc`,
   `[A,C]` for `b`), contradicting `psi(G') >= G' x G'`
   (**PROVED (COMPUTATIONAL CERTIFICATE)**).  For `H=<<h>>_G` and
   `K=<<u>>_G` (`u` the supported element with section `h`), `H_n != K_n`
   through `n=6`, so `H != K`; and `H` is not regular branch over itself
   at `n=5,6` (**PROVED (COMPUTATIONAL CERTIFICATE)**).  Branching over
   another finite-index subgroup remains OPEN.
4. Solvability, all-n `ell_n`, and all-n branching remain **GOAL / OPEN**.
## 1. Route 1: `G/G'` classes of supported elements

Automata: `b`: `A=(B,A)`, `B=(C,B)s`, `C=(A,A)s`; `cc`: `A=(C,B)`,
`B=(B,A)s`, `C=(B,A)`.  Naturality `pi_n(G') <= G_n'` means non-membership
in `G_n'` certifies non-membership in `G'` (contrapositive only).
Exact GAP level-5/6 checks (`A32 ABEL` in `scripts/routeA32_checks.g`):

| candidate | quotient | generator classes | supported words tested (`inD=false` at n=5,6) |
|---|---|---|---|
| `b` | `C2^3` | `A,B,C` independent order 2 | `p=BA^-1, q=CA^-1, hb=BC^-1, wb=AB^-1AC^-1, B wb B^-1` |
| `cc` | `C2 x C2 x C4` | `A,B,C` each order 4 | `h=CA^-1, p=AB^-1, S=BC^-1, w=ABC^-2BC^-1, S w S^-1` |

For `b` all listed supported words have coset order 2; for `cc` all have
coset order 2 (while `A,B,C` have order 4).  Thus all are **not in `G'`**
(**PROVED (COMPUTATIONAL CERTIFICATE)**).  This does not determine their
classes in the full `G/G'` beyond these quotients.  The exact supported
copies from A29 (`w=(h,1)` for `cc`, `wb=(hb,1)` for `b`) are therefore not
inside `G'`; no infinite derived-subgroup membership is inferred from
finite squares.
## 2. Route 2: finite derived-section recursion and ell reduction

For `n>=2`, `D_n=G_n' <= St_{G_n}(1)` (root action factors through `C2`).
Let `P_0,P_1` be the branch-section projections of `D_n`, and `N_0,N_1` the
section images of the two projection kernels.  Exact level-5/6 data
(logs base 2; `A32 SECT`):

| cand | n | `|D_n|` | `|P|` | `|N|` | `|P'|` | `|[P,N]|` | `|D_n'|` |
|---|---|---|---|---|---|---|---|
| `b` | 5 | 11 | 7 | 4 | 3 | 2 | 5 |
| `cc` | 5 | 11 | 7 | 4 | 3 | 1 | 4 |
| `b` | 6 | 22 | 13 | 9 | 8 | 7 | 15 |
| `cc` | 6 | 22 | 13 | 9 | 8 | 6 | 14 |

Also at `n=5,6`: `P_0=P_1=P`, `N_0=N_1=N`, `|D_n|=|P||N|`,
`P' <= N` strictly with `[N:P']=2`, and `P/N` is abelian with invariants
`b:[2,4]` (n5), `[2,8]` (n6); `cc:[2,2,2]` (n5), `[2,2,2,2]` (n6).
Thus `D_n` is a subdirect fiber product of two copies of `P` over `P/N`.
In all four rows `log|D_n'|=log|P'|+log|[P,N]|`, i.e.
`|D_n'|=|P'| |[P,N]|` (**COMPUTATIONAL**, `n=5,6` only).

**All-n reduction (PROVED implication; hypothesis OPEN).**  Put
`R_n=pi_0(G_{n+1}')` (this is `P` at current level `n+1`).  The section map
gives a surjection `G_{n+1}' ->> R_n`, so
`ell(G_{n+1}') >= ell(R_n)` and
`ell_{n+1}=1+ell(G_{n+1}') >= 1+ell(R_n)`.
If
\[
\ell(R_n)\ \ge\ \ell(G_{n-1})\qquad(n\ge3),\tag{$\dagger$}
\]
then induction from `ell_1=1, ell_2=2` yields
`ell_m >= 1+floor(m/2)` for all `m`, since `ell_{n+1}>=1+ell_{n-1}`.
Hence `ell_m` is unbounded, and RA1 (bounded `ell_n` iff solvable) gives
that `G` is non-solvable.  Finite check of `(\dagger)`:
`R_4` has derived logs `[7,3,0]`, so `ell(R_4)=2=ell(G_3)`;
`R_5` has logs `[13,8,2,0]`, so `ell(R_5)=3=ell(G_4)`.
Both hold for both candidates (**COMPUTATIONAL**).  No all-n proof of
`(\dagger)` was found.  No all-n upper bound is proved either;
`ell_n=1+floor(n/2)` is finite data only through `n=9` (A29).
## 3. Route 3: branching obstructions

### 3.1 `G'` is not regular branch over itself

If `psi(G') >= G' x G'`, then for `g=[A,B] in G'` the pair `(g,1)` would
belong to `psi(G')` and hence be represented by an element of `G'`.
Projecting to level `n`, `PairPerm([A_{n-1},B_{n-1}],1)` would lie in
`pi_n(G') <= G_n'`.  At both `n=5,6`:
- `b`: this pair and `(1,[A_{n-1},B_{n-1}])` are **not** in `G_n'`;
  same for `[A,C]`, while `[B,C]` pairs are in `G_n'`;
- `cc`: same non-membership for `[A,B]` and `[B,C]`, while `[A,C]` pairs
  are in `G_n'`.
The base commutators are in `G_{n-1}'`.  Hence `psi(G')>=G' x G'` is false
(**PROVED (COMPUTATIONAL CERTIFICATE)**; one level suffices, two checked).
So `G'` is not a regular-branch subgroup, regardless of its index.

### 3.2 Normal closures of the supported element and its section

Let `u=w=(h,1)` (`cc`, `h=CA^-1`) or `u=wb=(hb,1)` (`b`, `hb=BC^-1`).
Let `H=<<h>>_G`, `K=<<u>>_G`.  Since `pi_0(St_G(1))=G` (A29), conjugating
`u` by `St_G(1)` gives `(g h g^-1,1) in psi(K)` for all `g in G`, and a
root-swap conjugate gives the other branch; hence `psi(K) >= H x H`.
If `K=H`, this would prove regular branch over `K`.  Exact normal-closure
logs at levels 4--6 (`A32 CLOS`), for both candidates:

| n | `log|H_n|` | `log|K_n|` | `H_n=K_n?` | containment |
|---|---|---|---|---|
| 4 | 5 | 4 | false | neither contains the other |
| 5 | 10 | 10 | false | neither contains the other |
| 6 | 21 | 20 | false | neither contains the other |

If `K=H`, all finite images would be equal, so `K != H`
(**PROVED (COMPUTATIONAL CERTIFICATE)**).  The tempting `K=H` route to
branching over `K` is thus false.

For `H` itself, `psi(H)>=H x H` would force `PairPerm(g,1) in H_n` for
every `g in H_{n-1}` (since every `g in H_{n-1}` lifts to `H`).  At
`n=5,6`, for both candidates, not all generators of `H_{n-1}` satisfy this
on either branch (`A32 H branch`).  Hence `H` is **not** regular branch
over itself (**PROVED (COMPUTATIONAL CERTIFICATE)**).  Branching over a
different finite-index subgroup remains OPEN; finite weak branching over
`G''` (`n=4..6`) remains finite data only.
## 4. Adversarial audit

1. Class logic is one-way and sound: only non-membership in `G_n'` is
   used to certify non-membership in `G'`.  Section data are finite-level
   data from `G_n`, not images of infinite `G'`; Section 2 identities are
   COMPUTATIONAL for `n=5,6` only, and only `(\dagger) => ell` is proved.
2. Branching obstructions use naturality: assuming an infinite inclusion
   and projecting a specific element/pair gives a finite contradiction.
   For `H`, every element of `H_{n-1}` lifts to `H` by `H_n=pi_n(H)`, so
   finite failure is decisive.
3. Word-order conventions may invert/reverse words; zero/nonzero class,
   coset order, containment and pair tests are unaffected by inverse or
   conjugacy, and both branches were checked.
4. No overclaim: solvability, all-n `ell`, and all-n branching are OPEN.
   Strongest new infinite conclusions are `G'`-nonmembership of all A29
   supported words, failure of `psi(G')>=G'xG'`, and `K!=H` plus
   non-branching of `H` over itself, each with an exact finite certificate.
5. CPU: degree 16--64 GAP only, single-threaded `nice -n 10`, under a minute.
## 5. Reproducibility

`nice -n 10 gap -q < scripts/routeA32_checks.g` (filter lines starting
`A32`) prints all `ABEL`, `SECT`, commutator-pair, `CLOS` and branch checks
used above.  No shared files were modified.
