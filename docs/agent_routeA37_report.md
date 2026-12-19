# Route A37 report: Route A after Basilica, and exact all-`n` derived length of Basilica level quotients (2026-12-19)

Scope: gate A-O3 in light of D37 (Basilica refutes A-O4/S'-NF). Read
`docs/agent_routeA31_report.md`, `docs/agent_routeA36_report.md`,
`docs/agent_routeD37_report.md`, `docs/agent_routeD35_report.md`, C22 S1-S3
and ledger rows A-O3/A-O4/A31/A36/D37. No shared docs edited. Light
single-threaded symbolic/free-word checks only; no heavy BFS/GAP.

Labels: **PROVED**, **PROVED UNDER LITERATURE**, **COMPUTATIONAL**,
**REFUTED**, **GOAL/OPEN**.

## 0. Headline findings

1. **Basilica satisfies every structural hypothesis of S'-NF and also
   satisfies D'-NF linearly (PROVED).** By D37 it is type-poor
   (`T_B(R)<=exp(O(log^3 R))`); by literature it has exponential word growth,
   is amenable/not virtually solvable and not virtually free; by A31
   `ell(B_n)>=ceil(2n/3)` all `n`, hence `delta_B(k)<=floor(3k/2)+1=O(k)`
   and D'-NF holds (even linear). Thus Basilica refutes **A-O4/S'-NF** and
   shows that **D'-NF cannot repair S'-NF**.
2. **Recipe T-A is dead as stated.** Its residual type-poor non-VF
   non-solvable case is inhabited by Basilica; S'-NF is false, and no
   polynomial strengthening of D'-NF can exclude Basilica. A repair must
   restrict the structural hypothesis (e.g. regular branch over a
   finite-index subgroup, or finite abelianization/congruence-density) or
   handle weakly branch non-branch groups such as Basilica separately.
   Basilica fails the type-supply gates A-O1/A-O2 automatically (those
   gates imply type-richness, contradicting D37).
3. **New theorem A37 (PROVED all `n`): exact Basilica level derived
   lengths.** For all `n>=1`,
   \[
   \ell(B_n)=\left\lceil\frac{2n}{3}\right\rceil,\qquad
   \delta_B(k)=\left\lfloor\frac{3k}{2}\right\rfloor+1\quad(k\ge0).
   \tag{A37}
   \]
   Equivalently `B^{(k)}<=St_B(floor(3k/2))` and
   `B^{(k)} not<= St_B(floor(3k/2)+1)`. This upgrades A31's lower bound
   to exact equality and closes the Basilica exact/upper-bound item of
   A-O3. Proof: Section 2 below.
4. **General D'-NF remains OPEN.** No counterexample found. The classical
   non-VF non-solvable towers now all have proved linear D'-NF:
   Basilica (A37 exact `delta(k)=floor(3k/2)+1`); Grigorchuk via
   A9-RA33 + A28 (`St_G(5)<=K'`, so `delta(t)<=5t+1`); GS3/FG via
   A9-RA33 + A27 (`St(3)<=G''=K'`, `delta(t)<=3t+1`). Only general towers
   (e.g. unresolved `a2t_a15` log-pattern threat) remain.

## 1. Consequence of D37 + A31 for Route A / T-A

### 1.1 Basilica's status against Route A hypotheses (audit table)

| Property | Status | Source |
|---|---|---|
| finite-state binary self-similar, level-transitive | PROVED | recursion `a=(1,b)sigma, b=(1,a)`; C22 |
| type-poor `T_B(R)<=exp(O(log^3 R))=exp(o(R))` | PROVED | D37 (using D36-2) |
| exponential word growth | PROVED UNDER LITERATURE | D35-6 (Grigorchuk-Zuk Prop. 4) |
| not virtually free | PROVED UNDER LITERATURE | exponential growth + amenability (Grigorchuk-Zuk); virtually free exp-growth groups contain `F_2` and are non-amenable |
| non-solvable | PROVED | A31 lower (unbounded `ell(B_n)` implies not solvable) |
| `D'-NF`, in fact linear | PROVED | A31 lower; exact A37 |
| `B/B' ~= Z^2`, infinite abelianization | PROVED | C22/D17-6 |
| infinite rigid stabilizers, weakly branch over `B'` (infinite index), **not** branch/regular branch over finite index | PROVED / literature | C12-4/D16-10; D34 |
| A-O1/A-O2 type supply | **necessarily false** | they imply type-richness (`tau_n(R)>=exp(cR)`), contradicting D37 |

Consequences:

- **A-O4/S'-NF is REFUTED (PROVED using D37+A31+D35-6).** Basilica has
  exponential growth, is type-poor, not virtually free and not solvable.
  A31/A37 also show it satisfies D'-NF with optimal linear depth, so the
  failure is not an artifact of slow derived length.
- **D'-NF does not imply S'-NF (PROVED/REFUTED):** the implication
  `(type-poor + non-VF + exp growth + D'-NF) => solvable` is false, with
  Basilica as explicit witness (even `delta(k)=Theta(k)`).
- **Recipe T-A is dead as stated.** Step 2 ignores non-VF non-solvable
  type-poor groups; step 4 was intended to eliminate them via S'-NF and
  supply+D'-NF. Since S'-NF is false and Basilica has D'-NF, the recipe
  cannot close `T` for the full finite-state class. Strictly, Basilica
  does not refute the conditional sentence "type-poor + *type supply* +
  D'-NF => bounded `ell_n`" because Basilica fails the type-supply gates
  (which would force type-richness); what is false is the unconditional
  dichotomy S'-NF that T-A uses to conclude. Basilica also avoids step 3:
  its level groups are 2-groups but linear Cover fails by RA18
  (`log_2|B_n|~ (2/3)2^n` superlinear).
- **Replacement premises.** Any repair must exclude or separately handle
  Basilica:
  1. **Restrict S'-NF to regular branch groups over a finite-index
     subgroup** (or branch groups in the sense of finite-index rigid
     stabilizers). Basilica is excluded by D34 (weakly branch over
     infinite-index `B'`, not branch); this aligns with A-O2 "WS regular
     branch under BK". The restricted statement is open, not refuted.
  2. **Add finite abelianization / congruence density `St(r)<=K'`** for
     the standard branching subgroup `K<=G'`. Basilica is excluded by
     A10-RA34 (`[B:B']=infinity` forbids `St(r)<=K'`), and these are
     exactly the RA33 hypotheses giving linear D'-NF.
  3. **Include Basilica in the conclusion** by adding a third case
     "weakly branch over an infinite-index subgroup / infinite
     abelianization". This does not close `T` unless a separate
     exponential-conjugacy-growth argument for that class is supplied
     (OPEN).
  4. **No polynomial strengthening of D'-NF can exclude Basilica**, since
     `delta_B(k)=floor(3k/2)+1` is already optimal linear.

## 2. Theorem A37: exact derived length of Basilica level quotients (PROVED)

### 2.1 Notation and identities

Let `B=<a,b>`, `a=(1,b)sigma`, `b=(1,a)`, `G_n=B/St_B(n)`, `N_n=G_n'`,
`rho_n:B->G_n`, and `pi=(alpha,beta):B->Z^2` with `alpha(a)=1, beta(a)=0`,
`alpha(b)=0, beta(b)=1`, so `B'=ker(alpha)∩ker(beta)`. Put
`K=ker(beta)` in `B`, and at finite level
`K_m=ker(beta_m)`, `L_m=<a_m^2,N_m>`, as in A31/C22. C22 S1 gives
`rho_m(K)=K_m`, `rho_m(B')=N_m`, `rho_m(L)=L_m` where
`L:={g in B: beta(g)=0, alpha(g) even}=<a^2,B'>`.

We use the section convention of C22 (`a=(1,b)sigma`, `b=(1,a)`):
`b=(1,a)`, `x=a^{-1}ba=(a,1)`, `a^2=(b,b)`,
`[a,b]=(bab^{-1},a^{-1})`. For any `g in B` let `(g_0,g_1)` be its two
sections; root parity equals `alpha(g) mod 2`. We need:

- For `g in St_B(1)`, C22 (5) gives
  `beta(g_0)=beta(g_1)`, `alpha(g)=2 beta(g_0)`,
  `beta(g)=alpha(g_0)+alpha(g_1)`.
- The last relation holds for every `g in B`: for root-swapping `g`, write
  `g=a h` with `h=a^{-1}g in St_B(1)`; sections of `g=a h` are
  `(h_0, b h_1)`, and C22 (5) for `h` gives
  `beta(g)=beta(h)=alpha(h_0)+alpha(h_1)=alpha(g_0)+alpha(g_1)`.
- If `g in B'`, then `g in St_B(1)` and the above gives
  `beta(g_0)=beta(g_1)=0` and `alpha(g_0)+alpha(g_1)=0`.

### 2.2 Lemma A37-P (parity of commutator sections) — PROVED

Let `B'<=St_B(1)`. Define `phi:B'->C_2` by
`phi(g):=alpha(g_0) mod 2`. It is a homomorphism because root-fixing
sections multiply coordinatewise and `alpha` is a homomorphism. For all
`x,y in B`,
\[
\phi([x,y])\equiv \alpha(x)\beta(y)+\beta(x)\alpha(y)\pmod 2.
\tag{A37-1}
\]

*Proof.* Write `x=(x_0,x_1)sigma^eps`, `y=(y_0,y_1)sigma^delta`,
where `eps=alpha(x) mod 2`, `delta=alpha(y) mod 2`. Direct wreath
multiplication (product `p q = p o q`, matching C22 identities) gives the
first section `h_0` of `h=[x,y]`:

| `(eps,delta)` | `h_0` | `alpha(h_0) mod 2` |
|---|---|---|
| `(0,0)` | `[x_0,y_0]` | `0` |
| `(0,1)` | `x_0 y_1 x_1^{-1} y_1^{-1}` | `alpha(x_0)+alpha(x_1)=beta(x)` |
| `(1,0)` | `x_1 y_1 x_1^{-1} y_0^{-1}` | `alpha(y_0)+alpha(y_1)=beta(y)` |
| `(1,1)` | `x_1 y_0 x_0^{-1} y_1^{-1}` | `beta(x)+beta(y)` |

In the last column we used `beta(g)=alpha(g_0)+alpha(g_1)` and, in the
`(0,0)` case, `alpha([x_0,y_0])=0` (alpha is abelian-valued). Comparing
with `alpha(x) beta(y)+beta(x) alpha(y)` using `eps=alpha(x) mod 2`,
`delta=alpha(y) mod 2` gives (A37-1) in the four cases. QED.

**Corollary A37-P2 (PROVED).** For every `h in K'=[K,K]`, both sections
`h_0,h_1` lie in `L=<a^2,B'>`.

*Proof.* `K/B'` is the `beta=0` subgroup of `B/B'=Z^2`, hence abelian, so
`K'<=B'`. Write `h` as a product of commutators `[x_i,y_i]` with
`x_i,y_i in K=ker(beta)`. By (A37-1), `phi([x_i,y_i]) ≡ 0` since
`beta(x_i)=beta(y_i)=0`; hence `phi(h)=0`, i.e. `alpha(h_0)` is even.
Also `beta(h_0)=0` and `alpha(h_1)=-alpha(h_0)` from Section 2.1.
Thus `h_i in K` with even `alpha`, i.e. `h_i in L=<a^2,B'>`. QED.

### 2.3 Lemma A37-K (projection equality) — PROVED

For every `m>=3`,
\[
\pi_0(K_m')=L_{m-1},\qquad \pi_1(K_m')=L_{m-1},
\qquad \psi_m(K_m')\le L_{m-1}\times L_{m-1}.
\tag{A37-2}
\]

*Proof.* Since `rho_m:K->K_m` is surjective,
`K_m'=rho_m(K')`. Every `h in K'<=B'<=St_B(1)` has finite-level section
`(rho_m(h))_0 = rho_{m-1}(h_0)`. By Corollary A37-P2,
`h_0,h_1 in L`, so `rho_{m-1}(h_i) in rho_{m-1}(L)=L_{m-1}`. Hence
`pi_0(K_m'),pi_1(K_m') <= L_{m-1}`. Conversely
`L_{m-1}<=pi_0(K_m')` is A31 (6) for `m>=3`. Since `K_m'` is normal in
`G_m` (as `K_m` is normal and `K_m'` characteristic) and conjugation by
the root-swapping generator `a_m` swaps the two coordinates up to
conjugacy while `L_{m-1}` is normal in `G_{m-1}` (A31 Section 1), the two
projection images are equal. As `K_m'<=N_m<=St_{G_m}(1)`, the section map
is injective and `psi_m(K_m')<=L_{m-1}^2`. QED.

### 2.4 Derived-length equalities and proof of (A37)

For finite solvable groups write `ell(1)=0` and `ell(H)=1+ell(H')` for
nontrivial `H`.

1. **`ell(G_n)=1+ell(K_{n-1})` (`n>=2`) — PROVED.** For `N_n=G_n'`,
   A31 (2) gives `pi_0(N_n)=K_{n-1}` (lower), while C22 S3 puts
   `psi_n(N_n)/N_{n-1}^2` inside the diagonal `beta=0` subgroup of
   `Q_{n-1}^2`, so `N_n<=K_{n-1}^2` (upper). Hence
   `ell(N_n)=ell(K_{n-1})` and `ell(G_n)=1+ell(N_n)` (G_2=D_8 so
   `G_n` is nonabelian for `n>=2`).
2. **`ell(K_m)=1+ell(L_{m-1})` (`m>=3`) — PROVED.** Lower:
   `L_{m-1}<=pi_0(K_m')` (A31 (6)), so `ell(K_m')>=ell(L_{m-1})`.
   Upper: (A37-2) embeds `K_m'` in `L_{m-1}^2`, so
   `ell(K_m')<=ell(L_{m-1})` (derived series of a subgroup of a direct
   product is bounded by the max of the factor lengths). Since `K_m` is
   nontrivial, `ell(K_m)=1+ell(K_m')`. Equality follows.
3. **`ell(L_m)=ell(G_{m-1})` (`m>=3`) — PROVED.** Lower: A31 (7) gives
   `N_{m-1}<=pi_0(L_m')`, so `ell(L_m')>=ell(N_{m-1})` and
   `ell(L_m)=1+ell(L_m')>=1+ell(N_{m-1})=ell(G_{m-1})` for `m-1>=2`.
   Upper: `L_m<=St_{G_m}(1)` (generators `a_m^2,N_m` fix the root for
   `m>=2`), so `L_m` embeds in `G_{m-1}^2`, giving
   `ell(L_m)<=ell(G_{m-1})`. For `m=2`, `Q_2=(Z/2)^2` so `a_2^2 in N_2`
   and `L_2=N_2` has `ell=1=ell(G_1)`.

Combining 1-3 for `n>=4` (so `n-1>=3` and `n-2>=2`):
\[
\ell(G_n)=1+\ell(K_{n-1})
=2+\ell(L_{n-2})
=2+\ell(G_{n-3}).
\tag{A37-3}
\]
The base values are `ell(G_1)=1`, `ell(G_2)=2` (`D_8`),
`ell(G_3)=2` (A31; logs `[6,3,0]`). Solving (A37-3) by residue mod 3
gives `ell(G_n)=ceil(2n/3)` for every `n>=1`:
`ell(G_{3q})=2q`, `ell(G_{3q+1})=2q+1`,
`ell(G_{3q+2})=2q+2`. Then
`delta_B(k)=min{n:ell(G_n)>k}=floor(3k/2)+1`, and
`ell(G_{n+3})=ell(G_n)+2` holds with equality all `n`. ∎

**Sanity checks.** The formula gives
`ell(G_n)_{n=1..8}=1,2,2,3,4,4,5,6`, matching the computational values
of A11/A31; A31's computed `ell(K_m)=2,3,3,4` and `ell(L_m)=2,2,3,4`
for `m=3..6` match equalities 2-3. The parity lemma and section formulas
were checked by a single-threaded free-word script on 1000 random
reduced words (zero violations against `beta(g)=alpha(g_0)+alpha(g_1)`,
root parity `=alpha mod 2`, and (A37-1)); the symbolic table is the proof.

## 3. Second route on A-O3: general D'-NF and D'-NF vs S'-NF

Attempted two directions:

1. **General D'-NF `delta(k)=O(k^2)` along a subsequence:** **GOAL /
   OPEN**, no new proof and no counterexample. Data/known results:
   - Basilica: exact linear depth `delta(k)=floor(3k/2)+1` (A37).
   - Grigorchuk: A28 proved `St_G(5)<=K'` for the branching subgroup `K`
     (index 16, `K<=G'∩St(1)`), so A9-RA33 with `r=5` yields all-level
     linear `delta(t)<=5t+1`, `ell_n>=n/5-O(1)` (PROVED synthesis; not
     previously recorded in ledger).
   - GS3 and Fabrykowski-Gupta: A27 proved `St(3)<=G''=K'` with regular
     branch subgroup `K=G'`; A9-RA33 with `r=3` yields
     `delta(t)<=3t+1`, `ell_n>=n/3-O(1)` (PROVED synthesis).
   - So all standard non-VF non-solvable towers are linear-D'-NF; a
     general D'-NF counterexample must come from a non-branch/slow-order
     or tame tower (e.g. `a2t_a15` IF its finite log pattern persists and
     it is non-solvable non-VF; currently OPEN).
2. **D'-NF alone cannot imply S'-NF:** **PROVED / REFUTED implication.**
   Basilica satisfies `D'-NF` (exact linear) and all S'-NF structural
   hypotheses (type-poor per D37, exp growth, non-VF, non-solvable) yet
   is not solvable. Hence D'-NF is independent of S'-NF and cannot repair
   the refuted gate.

## 4. Literature audit

- **Verified via web search (secondary snippets only):** the GAP example
  "Quotients of Grigorchuk's Group" lists
  `DerivedLength(G(i)) = [1,2,3,3,4,4,5,5]` for `i=1..8`; direct fetch
  of the old RWTH URL returned HTTP 404, so this is **UNVERIFIED
  PRIMARY** and is not used in any proof. The Grigorchuk linear lower
  bound above rests only on A9-RA33 + A28, not on this table.
- **Eick L-presentation computations:** web search confirmed Eick-Horn
  (ICMS 2010) / Eick ICM compute polycyclic quotients `G/G^{(n)}` for
  Basilica via L-presentations, but direct PDF fetches failed
  (connection refused / certificate mismatch). The reported exact
  invariants `B/B'~=Z^2`, `B'/B''~=Z^3`,
  `B''/B'''~=(Z/2)^2+Z^11` were **not primary-verified** and are not
  used; only `B/B'~=Z^2` is used (already PROVED in C22/D17-6).
- **Basilica literature facts** (exp word growth, amenability, not
  virtually solvable, non-finite-presentability) are those already
  recorded in D35-6/D33-7 (Grigorchuk-Zuk; Petschick-Rajeev
  arXiv:2103.05452 cites Grigorchuk-Zuk Prop. 4 for exponential growth);
  secondary search snippets are consistent.
- Non-VF of Basilica is derived here from exponential growth +
  amenability (Grigorchuk-Zuk): a virtually free group with exponential
  growth has a nonabelian free finite-index subgroup and is not amenable.

## 5. Adversarial audit

1. **No hidden assumptions in A37.** The only inputs are C22 S1-S3
   (PROVED all `n`), A31's inclusions (PROVED all `n`), the free-word
   section calculus, and the finite bases `ell(G_1,G_2,G_3)=(1,2,2)`.
   No exact `ell` or upper bound is assumed; A31's lower chain is used
   only in its proved direction.
2. **Edge cases.** `m=2` (`L_2=N_2`, `ell=1`) and `n=3` are handled by
   bases; `K_m'=1` edge is covered by trivial derived length; all finite
   `G_n` are 2-groups, hence solvable, so `ell(G_n)` is finite.
3. **Parity lemma.** The four-case section table was verified
   symbolically and on random reduced words; the formula
   `beta(g)=alpha(g_0)+alpha(g_1)` for root-swapping elements follows
   from C22 (5) by writing `g=a h`, and was also checked randomly. No use
   of unproved finite data.
4. **Normality/symmetry in (A37-2).** `K_m` normal and `K_m'`
   characteristic give `K_m'` normal in `G_m`; conjugation by `a_m` swaps
   coordinates up to `G_{m-1}`-conjugacy, and `L_{m-1}` is normal in
   `G_{m-1}` (A31). Hence both projections equal `L_{m-1}`.
5. **No overclaim on general D'-NF or T.** Only Basilica exact derived
   length and the D'-NF-vs-S'-NF refutation are claimed; general D'-NF
   and binary exact upper bound remain OPEN. The T-A statement is
   labelled dead as a route but the conditional type-supply implication
   is noted not directly refuted by Basilica (Basilica fails supply).
6. **CPU.** No heavy computation; one small single-threaded Python
   free-word check (<1 s). No shared docs edited.

## 6. Exact open remainder

- **A-O3 general D'-NF:** `delta(k)=O(k^2)` along a subsequence for all
  non-VF non-solvable finite-state towers remains OPEN; no counterexample
  known. Binary candidates' exact all-`n` `ell_n=1+floor(n/2)` upper
  bound / A32 plateau item remains OPEN (unchanged by A37).
- **Route A replacement (A-O4):** S'-NF as stated is dead. Candidates:
  (i) restrict to regular branch over finite-index subgroup (aligns with
  A-O2) and prove/handle Weak-branch non-branch groups separately;
  (ii) add finite abelianization / `St(r)<=K'` congruence density;
  (iii) add weakly branch/infinite-index as third outcome and prove
  exponential conjugacy growth for it independently. All remain OPEN.
- **Basilica/WB non-branch family:** need a route to exponential
  conjugacy growth for Basilica-like type-poor weakly branch groups (or
  exclude them from the finite-state theorem class); not addressed here.

## 7. Sources (web-search checks; primary fetches failed where noted)

- GAP "Quotients of Grigorchuk's Group" (search-index snippet; direct
  fetch returned 404): http://www.math.rwth-aachen.de/~GAP/WWW2/Doc/Examples/grigorchuk.html
- Rajeev dissertation (Basilica/GS3 background; cited in D35):
  https://docserv.uni-duesseldorf.de/servlets/DerivateServlet/Derivate-65046/Dissertation_Karthika%20Rajeev.pdf
- Petschick-Rajeev, "On the Basilica Operation", arXiv:2103.05452:
  https://ar5iv.labs.arxiv.org/html/2103.05452
- Eick, ICMS 2010 polycyclic quotients of finitely L-presented groups
  (search hit; fetch failed): http://www.icm.tu-bs.de/~beick/publ/icms.pdf
- Eick-Horn ICMS 2010 proceedings (search hit; fetch failed):
  http://newweb.cecm.sfu.ca/CAG/proceedings/ICMS2010.pdf
