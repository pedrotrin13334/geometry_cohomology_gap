# Routes A/B/C report: progress on the asymptotic no-automata-survive theorem

Date: 2026-12-17. Scope: Routes A (structural S'/D'), B (transfer /
radius-growth / typical-fiber T), C (scaled finite-window promotion).
Labels follow the standing convention: PROVED, PROVED UNDER HYPOTHESES,
COMPUTATIONAL/EMPIRICAL, CONJECTURE/GOAL/HEURISTIC. No edits were made to
the main worklog/status/plan/audit files.

## Route A — structural dichotomy S' and derived-length dichotomy D'

### RA1 (PROVED): solvability equals uniformly bounded derived lengths of level quotients
Let G be a finitely generated self-similar group acting faithfully on a
rooted tree, with level quotients G_n = G/St_G(n). Let ell_n be the derived
length of G_n when G_n is solvable (and ell_n=infinity otherwise).
Then
  G solvable of derived length d  =>  ell_n <= d for all n;
  sup_n ell_n = D < infinity    =>  G is solvable of derived length <= D.
Proof. If G^{(d)}=1 then pi_n(G^{(d)})=(G_n)^{(d)}=1, so ell_n<=d.
Conversely, if ell_n<=D for all n, then for every n the image of G^{(D)}
in G_n is (G_n)^{(D)}=1; hence G^{(D)} <= St_G(n) for all n, and
intersection_n St_G(n)=1 by faithfulness on the rooted tree, so G^{(D)}=1.
QED.

### RA2 (PROVED, = Lemma 29): bounded-exponent Burnside alternative excluded
For an infinite finitely generated branch group G (level-transitive,
faithful; in particular finite-state automaton groups with infinite level
growth), the exponents exp(G_n) tend to infinity.
Proof: if exp(G_n)|m, rank(G_n)<=r (number of generators), restricted
Burnside (Zelmanov) gives the finite universal r-generated exponent-m
group R(r,m), so |G_n|<=|R(r,m)|; surjections G_{n+1}->G_n between
finite groups with nondecreasing bounded orders eventually become
isomorphisms, so the inverse limit is finite and G embeds into it
(faithfulness), contradiction to G infinite.
Consequence: the bounded-exponent regular-like Burnside model (only two
cycle types in regular action despite unbounded derived length) cannot
occur as level quotients. Unbounded-exponent p-groups (Grigorchuk,
Gupta-Sidki) remain.

### RA3 (PROVED, = Corollary 28.5): fixed-alphabet simple-factor pool
For an m-ary self-similar automaton, every composition factor of every
normal quotient of every G_n is a composition factor of a subgroup of
S_m (Lemma 28 via wreath recursion and Goursat). Hence:
- every solvable composition factor is C_p with p<=m;
- every nonabelian simple composition factor lies in the finite pool
  S_m^{simple} = {simple sections of subgroups of S_m};
- for m<=4, all G_n and all their quotients are solvable.
Consequence: the growing-alternating-degree engine A_k wr S_n with k>m
is impossible at fixed alphabet; any escape to unbounded simple factors
requires growing alphabet/branching.

### RA4 (PROVED UNDER HYPOTHESES): S' implies the asymptotic theorem T
If every type-poor finite-state automaton group of exponential word
growth is virtually free or solvable (S'), then every finite-state
automaton group of exponential word growth has exponential conjugacy
growth.
Proof. Let G have exponential word growth. If its balls are type-rich,
the number of conjugacy classes met by B_R is at least the number of
cycle types met (cycle type is a class function), hence exponential.
If type-poor, S' makes G virtually free or solvable. Virtually free
groups of exponential growth are non-elementary virtually free and have
exponential conjugacy growth (free-product conjugacy growth theorem);
solvable groups of exponential growth are not virtually nilpotent
(Gromov), and Breuillard-de Cornulier (arXiv:1011.2987) give exponential
conjugacy growth. QED. (Literature inputs cited; no new analytic claim.)

### RA5 (PROVED UNDER HYPOTHESES): conditional finite-level derivation of solvability from type-poverty
Assume for G:
(Cover) the ball B_{Cn} covers the level quotient G_n for R=Cn with
fixed C>0 (diameter <=Cn) along the relevant levels;
(L1')  types(G_n) >= exp(c ell_n^2) for some absolute c>0 at solvable
levels (automaton-specific few-type bound; L1 false for all permutation
groups via regular Burnside actions, excluded only in bounded-exponent
case by RA2);
(D')   either G is solvable (some uniform D bounds ell_n), or
ell_n >= c' sqrt(n) infinitely often.
Then type-poorness (types met by B_R <= exp(epsilon R) for all
epsilon>0, large R) implies G is solvable: by (Cover) and (L1') at
R=Cn one gets exp(c ell_n^2) <= exp(epsilon C n), hence
ell_n <= sqrt(epsilon C/c) sqrt(n) for all large n (for every epsilon),
i.e. ell_n=o(sqrt n); (D') rules out the non-solvable alternative, so
ell_n is bounded, and RA1 gives solvability. QED.
Remaining Route A gaps (all GOAL/CONJECTURE):
A-G1. The few-type classification of Step 4 of s_prime_proof_attempt.md:
      a type-poor finite-state/branch group is virtually free or solvable.
A-G2. The derived-length dichotomy (D'), especially for non-solvable
      non-branch/unbounded-exponent p-groups; known model slopes:
      Grigorchuk ell_n~n/2 (literature), GGS ell_n~n (literature),
      Bellaterra ell_n~sqrt n extremal (atlas data), solvable bounded.
A-G3. L1' (replacing the false L1 for arbitrary permutation groups):
      level cycle-type count controlled by derived length unless the
      action is regular-like; the unbounded-exponent regular-like
      p-group case remains.
A-G4. Rigorous Step 1 (types multiply along levels and support bound)
      for the ball/level quantification and the cover hypothesis.
A-G5. The unbounded-exponent p-group/GS3 finite-level type-rate check is
      empirical (type rate ~0.32 at R=14, stable levels 6-8), not proof.

## Route B — transfer, radius-growth, typical fiber lemma T

### RB1 (PROVED, transfer/shell implication)
Let G be a finitely generated automaton group with compatible generators
and quotient maps pi_n:G->W_n to finite level quotients. For every R,
pi_n(B_R(G))=B_R(W_n) and distinct W_n-conjugacy classes met by B_R(W_n)
lift to distinct G-classes, so f_G(R) >= f_{W_n}(R) (Lemma 1 / transfer
principle). Consequently, if for a sequence R_n -> infinity one has
f_{W_n}(R_n) >= exp(c R_n) with c>0 (in particular R_n=2n and
f_{W_n}(2n)>=p^n with p=e^{2c}>1), then f_G(R_n)>=exp(c R_n) and G has
exponential conjugacy growth. Proof is immediate from the transfer
inequality.

### RB2 (PROVED UNDER HYPOTHESES): typical-fiber lemma T implies exponential classes
Let Inv be a conjugacy-class function (exact invariant) on W_n (or on G)
with ball B_R of size |B_R| >= exp(beta R). Suppose T holds: for
R>=R0, at least exp(-delta R)|B_R| ball elements have Inv-fiber inside
the ball of size <=poly(R) (or at most poly(R)), with delta<beta. Every
Inv-value has fibers that are unions of conjugacy classes; hence each
such small Inv-fiber contains at most poly(R) elements and thus is
contained in at most poly(R) conjugacy classes; counting elements in the
density-exp(-delta R) subset gives at least
exp(-delta R)|B_R|/poly(R) >= exp((beta-delta)R)/poly(R) distinct
conjugacy classes met by B_R. Since beta-delta>0, exponential conjugacy
growth follows. QED. (This is the standard transfer in
tower_fiber_lemma_T.md; requiring Inv to be a class function is enough,
completeness is not needed.)

### RB3 (PROVED UNDER HYPOTHESES): radius-growth lemma implies shell bound
If f_{W_m}(2m+2) >= p f_{W_m}(2m) for all m>=m0 with p>1 and
f_{W_{m0}}(2m0)>=1, then induction gives f_{W_n}(2n)>=p^{n-m0} for all
n>=m0; RB1 with R_n=2n gives exponential conjugacy growth at rate
(log p)/2. Equivalently, a uniform diagonal multiplier p>1 is sufficient
for T along the diagonal. QED.

### RB4 (COMPUTATIONAL/EMPIRICAL): atlas alternating-tower measurements
Script scripts/route_ab_data_summary.py reads the atlas exact-class
census and fiber histogram; output output/route_ab_data_summary.json.
Data (alternating tower, compatible 2-generator recursion):
- diagonal R=2D exact invariants vs cycle types:
  D=2: 16 vs 13 (rate_exact log16/4=0.6931);
  D=3: 174 vs 79 (0.8598);
  D=4: 1107 vs 535 (0.8762).
  Diagonal multipliers exact: 2->3 = 10.875, 3->4 = 6.362;
  cycle-type multipliers: 6.077, 6.772;
  ball multipliers (uncapped R=4->6->8): 9.78, 9.01.
- Ball sizes at levels 3,4,5 coincide with free 2-generator symmetric
  balls 1+2(3^R-1) through R=8; first deficit at R=9 (39,347 vs 39,365)
  and R=10 (117,961 vs 118,097), same across levels (girth 9).
- Depth-4 fiber distribution at R=8: ball 13,121; kernels/invariants
  1,107; median fiber 8 (=R); max fiber 152; mass in fibers <=8R is
  0.926. beta ~1.185 at level4; gamma_max=0.723; margin ~0.462.
  Typical-fiber T measured delta ~0.01 against beta ~1.10.
- Exact-class rate stabilizes near 0.88 per unit radius; full class
  numbers grow super-exponentially (sampling fraction kappa decays
  0.322,0.099,0.017), so level-class injection is blocked by the barrier
  theorem (absolute k(W_n) at ball depth is super-polynomial in R).
These data support RB2/RB3 but do not prove either; the diagonal
multiplier has only two exact transitions at D=2->3->4 and the free-ball
girth becomes active beyond R=9.

### Known obstructions / failures for Route B
- The naive level-to-level splitting lemma is false asymptotically: at
  fixed R, f_{W_n}(R) stabilizes in n, so split factors tend to 1; the
  diagonal factor decomposes into split (decaying 2.03,1.39,1.17) times
  radius growth (3.0,4.86,5.70), so the corrected target is the
  radius-growth lemma, not a splitting lemma.
- Support-size profiles grow slowly (6,12 profiles at R=6) and do not
  encode local class data; decoration bounds are killed by growing cycle
  lengths; no proof via support profiles.
- Centralizer-size correlation with fiber size is negative at depth2 and
  weak at depth4; the typical-fiber lemma cannot be proved from
  centralizer size alone (large fibers sit on small centralizers); length
  control/short-conjugate count is the missing mechanism.
- Addressing cost: local class data at depth costs ~2m (local diameters
  linear in degree m; local class supply of A_9/A_10 needs radius 11/14),
  so sequential coloring gives vanishing rate; Fink's recursion gives
  sigma_n -> 1/2 ceiling for growing degrees, hence the weak method
  cannot reach exponential rate.
- Cloud residual-loss is exact (atlas note; Lemma 43/59 in main worklog)
  but generating-set blind: the length-graded residual loss/short-lift
  count is the missing analytic input.

### Remaining Route B goals
B-G1 (GOAL): prove the radius-growth lemma
  f_{W_m}(2m+2) >= p f_{W_m}(2m) with absolute p>1 (or along a
  non-diagonal sequence with linear radius).
B-G2 (GOAL): prove the typical-fiber density lemma T
  (density exp(-delta R) of ball in fibers <=poly(R), delta<beta).
B-G3 (GOAL): local centralizer genericity/failure density bounds and the
  density product over levels (classification of finite simple sections).
B-G4 (GOAL): length-graded residual-loss / addressing-cost bound for
  generic recursive data; cloud supplies exact level fiber index but not
  the ball slice.

## Route C — scaled finite-window promotion of F_8

### RC1 (PROVED UNDER HYPOTHESES): uniform diagonal/scaled only; fixed R=8 cannot give T
Let F_8 denote the fixed-radius finite-window statement: every
stage-1 unsaturated non-finite level quotient G_n satisfies
E_cl^{G_n}(B_8)>=17. F_8 gives only a constant lower bound at radius 8;
it does NOT imply exponential conjugacy growth. To promote it to T one
needs one of:
(RC-H1) a uniform-in-R version: for each sufficiently large R, every
level quotient in the relevant exponential-growth window satisfies
E_cl^{G_n}(B_R) >= exp(c R) with c>0 independent of n,R; or
(RC-H2) a family of radii R_j -> infinity and level quotients G_{n_j}
with E_cl^{G_{n_j}}(B_{R_j}) >= exp(c R_j).
Under (RC-H2), the transfer principle pi_{n_j}(B_{R_j}(G))=B_{R_j}(G_{n_j})
(Lemma 1/18) gives f_G(R_j)>=exp(c R_j), hence exponential conjugacy
growth. Proof: distinct G_{n_j}-classes met by the ball image lift to
distinct G-classes (Lemma 1). QED.
What is missing: F_8 has fixed R=8 and finite-level/sieve thresholds
(beta>0.6, ratio>1.5, saturation<1/2); a scaled inequality with linear R
and constants tuned to the level tower is exactly the radius-growth /
fiber-T content of Route B. In particular, the fixed constant 17 at
R=8 yields only 17 classes at one radius, not exp(cR).

Route C goals:
C-G1 (GOAL): prove a scaled finite-window theorem
  E_cl^{G_n}(B_R) >= exp(cR) for R along a diagonal n=n(R) in the
  stage-1 window (with saturation control).
C-G2 (GOAL): connect the finite-window residual G1-G3 (from the main
  plan) to the scaled statement; finite-window results are the R=8
  slice/base case, not the asymptotic proof.

## Overall status and next concrete steps
- PROVED now: RA1, RA2 (=Lemma29), RA3 (=Cor28.5), conditional RA4/RA5,
  RB1/RB2/RB3, RC1; computational data summary RB4.
- No Route A/B/C proof of T is complete yet. The exact remaining bridge
  lemmas are:
  1. Route A: S'/D' (few-type classification, derived-length dichotomy,
     L1' with unbounded-exponent regular-like p-groups; Step1 support
     multiplication rigorization).
  2. Route B: radius-growth lemma or typical-fiber T; local centralizer
     genericity + length-graded residual loss/addressing cost.
  3. Route C: scaled finite-window theorem along a diagonal R=cn with
     exp(cR) lower bounds; fixed F_8 is insufficient without scaling.
- Files: docs/agent_routes_ab_report.md,
  scripts/route_ab_data_summary.py, output/route_ab_data_summary.json.
