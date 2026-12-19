# Analytic proof worklog: entropy-gap / quotient-witness programme

Date: 2026-12-16 (UTC). Working document for the analytical programme on the
effective-stratified-cloud entropy-gap bound. Not a proof of the universal
conjecture; records rigorous lemmas, computational audits, literature checks,
conjectures, and open gaps.

## Setup and target
For a finite-state automaton group on the A-ary rooted tree, level-m quotient
G_m, symmetric word ball B_R (words of length <= R in the state generators and
their inverses), define:
- E_cl(B_R) = number of G_m-conjugacy classes meeting B_R;
- K(G_m) = total number of conjugacy classes of G_m;
- beta(R) = log|B_R| / R;
- h_exact(R) = log E_cl(B_R) / R;
- saturation s = |B_R| / |G_m|.
At R=8 the exact-class-poorness threshold h_exact <= 0.35 is equivalent to
E_cl(B_8) <= floor(e^{2.8}) = 16; E_cl >= 17 implies h_exact >= log(17)/8 =
0.3541 > 0.35.

Empirical target (finite-level, R=8):
  In the unsaturated stage-1 window (s<1/2, beta>0.6, |B_8|/|B_7|>1.5,
  non-finite), every verified automaton level quotient has
  E_cl(B_8) >= 17 (observed minimum 27), and has a proper normal quotient Q
  with E_cl^Q(B_Q) >= 17 (observed minimum witness 23).

## Rigorous lemmas (proved)

### Lemma 1 (quotient monotonicity)
Let N triangleleft G, Q=G/N, pi:G->Q, B_Q=pi(B). Then
  E_cl^G(B) >= E_cl^Q(B_Q)   and   K(G) >= K(Q).
Proof. Conjugation in G maps to conjugation in Q, so there is a well-defined
map from the set of G-conjugacy classes meeting B to the set of Q-conjugacy
classes meeting B_Q: [g]_G -> [pi(g)]_Q. It is surjective because every
Q-class meeting B_Q contains pi(b) for some b in B, and [b]_G maps to it.
Cardinality follows. Applied to B=G gives K(G)>=K(Q). QED.
Consequence: a proper quotient with E_cl^Q(B_Q)>=17 certifies
E_cl^G(B)>=17. Contrapositive: if E_cl^G(B)<=16, then EVERY normal quotient
Q satisfies E_cl^Q(B_Q)<=16.

### Lemma 2 (central additive lift)
Let H <= Z(G) be central and suppose 1 in B (all word balls below satisfy
this). Then
  E_cl^G(B) >= E_cl^{G/H}(pi(B)) + |B cap H| - 1.
(If 1 is not assumed in B, one must handle the identity Q-class separately;
we only use word balls containing 1.)
Proof for 1 in B. The Q-conjugacy class of identity is the singleton {H}.
Its preimage in G is H; since H is central, every element of H is a singleton
G-class, so the classes met by B inside H are exactly |B cap H| distinct
G-classes (including {1}). Each other Q-class met by pi(B) has at least one
G-class meeting B (Lemma 1). These classes are disjoint from the central
ones, giving the count. QED.

### Lemma 3 (abelian elimination)
If G is abelian, every conjugacy class is a singleton and E_cl^G(B)=|B|.
If beta(8)>0.6, then log|B_8| > 4.8, so |B_8| >= 122 > 16 and E_cl(B_8) >= 122.
Hence any counterexample to E_cl(B_8)>=17 is necessarily nonabelian.
More generally for any abelian quotient Q of G: E_cl^Q(B_Q) equals the size of
the image of B_8 in Q.

### Lemma 4 (saturation-center bound)
For any finite group G and subset B (with identity):
  E_cl^G(B) >= |B| |Z(G)| / |G| = s |Z(G)|.
Proof. For every g in G, Z(G) <= C_G(g), so every conjugacy class has size at
most |G|/|Z(G)|. The E_cl classes met by B are distinct classes whose union
contains B; sum of their sizes <= E_cl |G|/|Z(G)|, hence |B| <= ... QED.

### Lemma 5 (pigeonhole and collision bounds)
Let a_C=|B cap C| for classes C met by B, E=E_cl(B).
(a) E >= |B| / max_C a_C.
(b) (Cauchy-Schwarz) E >= |B|^2 / sum_C a_C^2 = 1/P_2, where
    P_2 = sum_C (a_C/|B|)^2.
(c) There exists g in B with |C_G(g)| <= |G| E / |B|.
Proof. (a) sum a_C=|B| over E classes. (b) (sum a_C)^2 <= E sum a_C^2.
(c) max class size >= max a_C >= |B|/E; class size = |G|/|C_G(g)|. QED.

### Lemma 6 (ball cardinal/saturation consequences at R=8)
Stage-1 conditions beta>0.6, |B_8|/|B_7|>1.5, uncapped imply:
- |B_8| >= 122 (since e^{4.8}=121.51...);
- saturation<1/2 implies |G| > 2|B_8| >= 244, so |G| >= 245;
- E_cl(B_8)<=16 would force some conjugacy class to contain at least
  ceil(122/16)=8 elements of B_8, hence a noncentral class size>=8 and
  |C_G(g)| <= |G|/8 for some g in B_8.
These are elementary constraints for a hypothetical minimal counterexample.

## Empirical audits (not proofs)
- Atlas exact examples (210 completed level-3 groups): 26 stage-1 unsaturated;
  436 radius windows R=1..8 across all 210 exact balls with s<1/2, beta>0.6,
  last ratio>1.5 had min h_exact = 0.41198 and ZERO windows with h_exact<=0.35.
- Quotient witnesses: atlas 26/26 (min witness 23); exact-rerank 110/110
  (min 24, max 173); exhaustive small-core census 44/44 (min 36, max 117).
  Center quotient G/Z(G) works for 179/180 of the tested stage-1 unsatisfied
  cores; exception a2t4_0bb283416f (order 1296) is witnessed by quotient by
  an order-9 elementary abelian normal closure (Q order 144, 24 classes, ball
  meets 23).
- Full 408-core exact census center-quotient check (`output/center_quotient_census_all.json`):
  center quotient >=17 for 58/408; all 350 failures have order <=192 and
  ball <=192 (max); among the 6 unsaturated failures none are stage-1
  (all ball 17, beta .354); the 44 stage-1 unsaturated cores are all center
  witnesses (44/44, min 36).
- Collision bounds on 26 atlas stage-1 unsaturated examples: pigeonhole bound
  >0.35 for 14/26; Cauchy-Schwarz bound >0.35 for 23/26 (min 0.293); three
  exceptions: longrun_03/04 have K=37/40 with 95-97% class coverage,
  a2t4_0c3461efc1 has K=115 and one dominant class intersection.
- Literature check: powerful finite p-group bound k(G)>=(1-p^{-1})|G|^{1/d}
  (Jaikin-Zapirain 2003; Shalev survey Lemma 6.1); general finite p-group
  lower bound k(G)>c log_p|G| loglog/logloglog (Jaikin-Zapirain 2011);
  central-series lower bound k(G)>=1+sum(|Z_i/Z_{i-1}|-1) (Sherman 1979);
  conjugacy growth branch groups exp(cR^sigma) with sigma<1 (Fink 2014);
  uniform exponential conjugacy growth for virtually solvable non-nilpotent
  and linear non-virtually-solvable groups (Breuillard-Cornulier 2010;
  Breuillard-Cornulier-Lubotzky-Meiri 2013). No general theorem for
  arbitrary finite-state automaton groups found.

## Conjectures / open proof targets
1. Center-quotient witness: for every unsaturated stage-1 level quotient
   (within fixed finite-state cores), either E_cl^{G/Z}(B_Z)>=17 or G lies in
   a small exceptional family covered by a noncentral normal quotient.
2. Universal quotient witness: exists proper N triangleleft G with
   E_cl^{G/N}(B_N)>=17.
3. Quantitative collision conjecture: P_2(B_8)<=1/17 (or an explicit
   exponential bound P_2(B_R)<=e^{-cR}) for unsaturated stage-1 level balls.
4. Minimal-counterexample programme: assume E_cl(B_8)<=16 in the window; then
   every quotient has <=16 ball classes (Lemma 1). Split solvable/p-group
   branch (powerful vs non-powerful; central quotients; Sherman/Jaikin bounds)
   and non-solvable branch (root simple factors constrained by fixed A; e.g.
   A5). Reduce to finite classification plus centralizer/section estimates.

## Assumption audits / caveats
- Fixed-R thresholds are finite-level slices: h_exact and h_type can decay
  with R as the ball saturates a fixed quotient; final theorem should be
  stated either at explicit R=8 under saturation<1/2 or in diagonal form
  R_n->infinity with |B_n(R_n)|/|G_n| controlled.
- Level-3 C-core classes match independent exact enumeration on validated
  samples; ORDER_BOUND cases (order>50k) are excluded/bounded, not assumed.
- Quotient-witness audits use the quotient list {G/Z, G/G', gamma_k,
  cyclic normal closures}; absence of a witness in a general group is not
  equivalent to absence of any normal quotient witness.
- Center quotient fails on many tiny finite/saturated groups; the conjecture
  is restricted to unsaturated stage-1 balls, not all finite quotients.
- Fink branch-group estimates show fixed-R class-poorness is not asymptotic
  class-poorness; diagonal statement still needed for a fully analytic
  theorem.

## Conditional theorem (proved from Lemma 1)
Theorem A. Suppose a finite level quotient G_m and R=8 word ball B satisfy the
stage-1 unsaturated window (beta>0.6, |B|/|G|<1/2, uncapped, non-finite) and
admit a proper normal subgroup N triangleleft G_m such that the quotient
Q=G_m/N has E_cl^Q(pi(B)) >= 17. Then E_cl^{G_m}(B) >= 17 and
h_exact(B)=log E_cl(B)/8 >= log(17)/8 = 0.3541 > 0.35. In particular such an
automaton cannot pass the exact class-poorness gate h_exact<=0.35.
Proof. Lemma 1 gives E_cl^{G_m}(B) >= E_cl^Q(pi(B)) >= 17. Since 17 >
e^{0.35*8}=16.444..., log(17)/8 > 0.35. QED.

Theorem B (abelian exclusion). If G_m is abelian and beta>0.6 at R=8, then
E_cl(B)=|B| >=122>16 and h_exact=beta>0.6>0.35; no counterexample occurs in
the abelian stratum.

## Current empirical reduction (updated 2026-12-16 iteration)
- Verified quotient-witness statement (existence of a proper quotient Q with
  E_cl^Q(B_Q)>=17) holds on all 180 tested stage1-unsaturated exact cores
  (26 atlas + 110 exact-rerank + 44 exhaustive census; min witnesses 23/24/36).
- Center quotient G/Z(G) alone witnesses 179/180; failure a2t4_0bb283416f
  resolved by an order-9 elementary abelian normal closure quotient Q of order
  144 with K(Q)=24, E_cl^Q(B_Q)=23.
- Full 408 exact census center audit: center quotient >=17 for 58/408; all
  350 failures have order<=192 and ball<=192; the six unsaturated failures
  are non-stage1 (ball=17, beta=.354); all 44 stage1-unsaturated census cores
  have center witness >=17.
- Remaining proof gap: universal quotient-witness theorem (or direct
  E_cl(B_8)>=17) for arbitrary finite-state level quotients. Minimal
  counterexample would have every quotient <=16 ball classes; proof plan:
  central-quotient lifting (Lemma 2), class-size/collision bounds (Lemma 5),
  powerful/non-powerful finite p-group split, and finite classification of
  residual small groups.

## Theorem C (bounded exhaustive computational no-survivor statement)
Let C_small be the union of all Mealy tables with (A,S) in
{(2,2),(2,3),(3,2)} modulo state/alphabet relabeling (canonical Mealy
equivalence). Enumeration gives 64+5832+2304=8200 raw tables and 459
canonical cores (12 + 264 + 183 after cross-class Mealy identification).
For these 459 cores:
- 408 have exact level-3 group order <= 50,000 and were exact-checked; 51
  cores have level-3 group order > 50,000 (ORDER_BOUND at cap 50,000) and
  are excluded from the exact claim, not silently dropped.
- Stage-1 proxy passes for 151 cores: 100 are exact-OK, 51 ORDER_BOUND.
  Among the 100 exact-OK stage-1 cores, 44 are unsaturated
  (|B_8|/|G_3|<1/2) and 56 are saturated (>=1/2).
- For all 44 unsaturated stage-1 exact-OK cores, a proper quotient
  (in fact the center quotient G/Z(G)) has E_cl^Q(B_Q) >= 36 (min 36,
  max 117). By Lemma 1, E_cl^G(B_8) >= 36 and h_exact >= log(36)/8 =
  0.4479 > 0.35. No exact gate pass; no full-sieve pass.
- The 56 saturated cores fail the exact gate by the saturation condition
  (saturation >= 1/2), regardless of h_exact.
- The 51 ORDER_BOUND stage-1 cores are a bounded residual case: their exact
  level-3 class computation is outside the 50k cap, so the exhaustive
  theorem does not assert them.
This is a finite, explicitly quantified computational theorem over C_small;
it is not a universal theorem over all automata.

## Lemma 7 (abelian generator-order bound)
Let A be a finite abelian group generated by x_1,...,x_d, and let B_R be the
radius-R word ball in A with respect to {x_i^{+-1}}. If |B_R| <= 16 and
R >= 8, then ord(x_i) <= 16 for every i, hence |A| <= 16^d.
Proof. B_R contains x_i^k for all integers k with |k| <= R = 8. If
ord(x_i) >= 17, the 17 powers x_i^{-8},...,x_i^8 are pairwise distinct
modulo ord(x_i) (a difference of two exponents has abs value <=16 and cannot
be a nonzero multiple of ord >= 17). Thus |B_R| >= 17, contradiction. Hence
each ord(x_i) <= 16, and A generated by d elements of order <=16 has order
at most 16^d. QED.

Consequences for a minimal counterexample G (E_cl^G(B_8) <= 16):
- Every quotient Q has E_cl^Q(B_Q) <= 16; in particular for Q = G^ab,
  |B_Q| <= 16 (all classes in an abelian group are singleton), so
  |G^ab| <= 16^d(G) and the images of the state generators have order <= 16.
- For class-2 nilpotent G, Q=G/Z(G) is abelian; if G/Z has no >=17 witness,
  then |G/Z| <= 16^d(G) and each generator image has order <= 16. Every
  conjugacy class of G is contained in a coset of Z, of size <= |G/Z|. This
  bounds class sizes but does not yet contradict |B_8|>=122; the remaining
  gap is controlling class intersections inside cosets of Z.

## CRITICAL AUDIT CORRECTION (2026-12-16): universal proper quotient-witness is FALSE
Assumption audit caught that the earlier quotient-witness counts included
improper quotients:
- N=1 (quotient G itself) via derived/center when Z(G)=1 or G'=1;
- quotient by G/Z(G)=G when Z(G)=1.
Restricting to PROPER quotients (nontrivial normal N, Q_size < |G|):
- atlas 26: 15/26 have a witness >=17 in tested quotients {G/Z,G/G',gamma_k, cyclic closures};
- exact-rerank 110: 66/110;
- exhaustive census 44: 36/44.
Total 117/180, NOT 180/180. Center quotient is actually trivial/improper
whenever Z(G)=1.

Explicit counterexample to the universal proper quotient-witness statement:
G = longrun_03_d7a1e5a3 (order 41472, stage1 unsaturated, ball 8803,
K(G)=37, E_cl(B)=36, h_exact=0.448 > 0.35).
GAP reports G has a UNIQUE minimal normal subgroup M of order 64
(elementary abelian C2^6), also the fourth derived subgroup in the derived
series [41472,20736,6912,1728,64,1]. Since M is the unique minimal normal
subgroup, every nontrivial normal subgroup N contains M, so every proper
quotient of G is a quotient of G/M. The quotient G/M has order 648 and only
K(G/M)=14 conjugacy classes (ball meets 14), hence every proper quotient Q
has K(Q)<=14 and E_cl^Q(B_Q)<=14<17. Therefore NO proper quotient witness
>=17 exists for this stage1-unsaturated group, even though E_cl^G(B)=36>=17.
(The same issue affects longrun_04_14d9a2ab and other trivial-center
monolithic groups.)

Consequence for the proof programme:
1. Quotient monotonicity (Lemma 1) remains valid and still proves the final
   bound whenever a quotient witness exists.
2. The universal quotient-witness statement (and center-quotient witness
   lemma) is refuted; we must prove E_cl^G(B_8)>=17 directly in the
   monolithic/no-quotient-witness case, e.g. by collision probability P_2,
   centralizer/section bounds, or by a lifting/splitting lemma for classes
   over a minimal normal subgroup M (here G/M gives 14 classes but G has 36;
   conjugation by G splits cocycles/cosets over M, producing 22 additional
   classes).
3. The minimal-counterexample setup still applies: if a counterexample
   E_cl<=16 exists, all proper quotients have <=16 classes; but this
   condition is NOT contradictory by itself (longrun_03 satisfies the
   quotient condition yet has E_cl=36), so the lifting/splitting step is
   essential.

## Monolithic lifting/splitting analysis (longrun_03_d7a1e5a3, 2026-12-16)
Exact Python audit of G (order 41472, degree 27, ball 8803):
- K(G)=37; ball meets 36 classes.
- Unique minimal normal M of order 64 (C2^6); Q=G/M order 648, K(Q)=14,
  ball image meets all 14 Q-classes and 633/648 cosets.
- Splitting of G-classes over the 14 Q-classes (total G classes in the Q
  class -> number of Q classes): 1->3, 2->5, 3->2, 4->3, 6->1 (sums 3+10+6+12+6=37).
- Conjugation action of G on M has 4 orbits of sizes 1,9,27,27.
- Ball intersects M in 20 elements, meeting 3 of the 4 M-orbits/classes.
This shows the exact lifting mechanism missing from the quotient-witness
route: the quotient Q has only 14 classes, but each Q-class lifts to up to 6
G-classes (because conjugation acts nontrivially irreducibly on the minimal
normal M), giving 37 total G classes and 36 met by the ball.

### Revised proof target: lifting/splitting lemma
Let N be an abelian minimal normal subgroup of G, Q=G/N, B a symmetric word
ball, B_Q=pi(B). Need a lower bound of the form
  E_cl^G(B) >= E_cl^Q(B_Q) + sum_{Q-class D met} (split_D(B) - 1),
where split_D(B) counts G-classes in pi^{-1}(D) met by B.
For x in G, the conjugation action of the stabilizer of xN on the torsor xN
factors through its linear action on N (via the affine cocycle); when N is
minimal normal abelian, N is an irreducible F_p[Q]-module and nonidentity
orbits have size dividing/at least p. To force split_D>1 from ball data one
must use either:
(a) ball density in the cosets/preimage (longrun_03 ball occupies 633/648
    Q-cosets), or
(b) section/commutator activity of finite-state automata, giving explicit
    elements of B whose ratios lie in distinct stabilizer orbits on N.
This is now the principal open lemma for the monolithic branch. The quotient
monotonicity branch handles the other 117/180 verified examples; the
longrun_03/04 monolithic branch must use lifting/splitting directly.

## Information-theoretic lifting cloud (Lemma 8)
Let pi:G->Q=G/N be a quotient and B a finite subset of G with B_Q=pi(B).
Partition B by Q-conjugacy classes D met by B_Q; for each D let
  w_D = |B_D|/|B|,   B_D=B cap pi^{-1}(D),
  p_{C|D} = |B cap C| / |B_D|   for G-conjugacy classes C in the lift of D.
Define collision probabilities
  P2^G(B)=sum_C (|B cap C|/|B|)^2,
  P2^{push,pi}(B)=sum_D w_D^2,   w_D=|B cap pi^{-1}(D)|/|B|,
  P2_D=sum_C p_{C|D}^2.
(NOTATION AUDIT: the RHS is the push-forward collision using preimage
weights w_D, not the uniform collision of the image set B_Q; see audit
note below.)
Lemma 8 (collision lifting inequality). P2^G(B) = sum_D w_D^2 P2_D <= P2^{push,pi}(B),
with equality iff each lifted fiber is carried by a single G-class.
Proof. Expand P2^G: each C lies over a unique D, and
sum_C (|B cap C|/|B|)^2 = sum_D (|B_D|/|B|)^2 sum_C (|B cap C|/|B_D|)^2.
Since p_{C|D} are nonnegative summing to 1, P2_D=sum p_{C|D}^2 <= (sum p_{C|D})^2=1.
Summing gives P2^G <= sum_D w_D^2=P2^Q. QED.

Shannon lifting decomposition (chain rule):
  H(Y) = H(X) + H(Y|X),
where X=Q-conjugacy class distribution w_D, Y=G-conjugacy class
distribution, H(Y|X)=sum_D w_D H(p_{.|D}) is the conditional splitting
entropy. In particular log E_cl^G(B) >= H(Y) = H(X)+H(Y|X)
(Shannon entropy <= log number of support points). Collision lifting is the
Renyi-2 analogue; both quantify how much information about conjugacy classes
is lost by passing to a quotient.

### Longrun_03 lifting cloud (exact values)
E_G=36, E_Q=14; H_G=2.9583, H_Q=2.3632, H(Y|X)=0.5951; log E_G=3.5835,
log E_Q=2.6391; P2^G=0.07597, P2^Q=0.10748; 1/P2^G=13.16 vs 1/P2^Q=9.31.
The 14 Q-classes have (ball mass, #G-classes in lift, |D| cosets, weight):
(1332,1,72,.1513), (1220,1,72,.1386), (1282,2,72,.1456), (1184,2,108,.1345),
(868,3,54,.0986), (484,2,54,.0550), (480,2,54,.0545), (160,1,8,.0182),
(578,4,54,.0657), (438,4,54,.0498), (216,2,12,.0245), (441,6,27,.0501),
(100,3,6,.0114), (20,3,1,.0023).
The lifting inertia is precisely the gap between quotient entropy H_Q and
class entropy H_G; the monolithic splitting lemma should bound the
conditional support/collision of these fiber clouds using the linear action
of G on the minimal normal subgroup M.

## Lemma 9 (coset orbit correspondence / fiber support bound)
Let N triangleleft G be abelian (e.g. an abelian minimal normal subgroup M)
and fix x in G. For h in G with h x h^{-1} in xN, write h x h^{-1}=x n_h
with n_h in N. Then conjugation by h on the coset xN is the affine map
  x n  |-> x (n_h + rho(h) n),   rho(h) in Aut(N).
The G-conjugacy classes contained in the coset xN are in bijection with
orbits of the affine action of H_x={h: h x h^{-1} in xN} on N:
  x n and x n' are G-conjugate  <=>  n,n' in the same H_x-orbit.
Consequently, for any subset S subset xN,
  #{G-classes meeting S in xN} >= |S| / rho_x,
where rho_x is the maximum H_x-orbit size on N. CAUTION: summing this over
all cosets double counts G-classes spread over conjugate cosets; the raw
sum_cosets formula in the original note is INVALID (audited below). The
valid global form partitions by Q-conjugacy classes D met by B_Q: with
B_D=B cap pi^{-1}(D), c_D=#cosets of N in D, and
rho_D=max_{z in D} rho_z, every G-class over D meets at most c_D cosets
and at most rho_D elements in each coset, so
  E_cl^G(B) >= sum_{D met by B_Q} |B_D| / (c_D rho_D).
See the audit note below for the numerical counterexample to the raw
coset-sum form and for the corrected per-coset incidence refinement
(Lemma 10).

Longrun_03 check: N=M=C2^6 has G-conjugation orbit sizes 1,9,27,27
(max 27); the 14 quotient classes lift to 1-6 G-classes, total 36 met by
ball (37 total). The exact fiber cloud in the previous section gives the
distribution (ball mass, k_D, |D|): the largest-mass quotient classes
(1332,1,72) and (1220,1,72) are single-orbit lifts, while classes with
mass 441 and |D|=27 split into 6 G-classes; the maximum orbit/affine size
bound alone is not yet enough without controlling how ball elements spread
through the affine orbits. This is the remaining estimate for the
monolithic branch.

## AUDIT of Lemma 8 / Lemma 9 / lifting-cloud claims (2026-12-16)
1. Lemma 8: algebra is correct with RHS interpreted as the PUSHED-FORWARD
   quotient-class collision
     P2^{push,pi}(B) = sum_D w_D^2,  w_D=|B_D|/|B|, B_D=B cap pi^{-1}(D).
   It is NOT in general equal to the uniform collision probability of the
   image set B_Q=pi(B):
     P2^{uniform}(B_Q)=sum_D (|B_Q cap D|/|B_Q|)^2.
   In longrun_03: P2^G=0.075973, P2^{push}=0.107483, P2^{uniform}=0.101802
   (cosets met 633; class coset counts max list [104,72,72,72,54,54,52,
   52,47,27,12,8,6,1]). The inequality P2^G<=P2^{push} is valid; do not
   claim P2^G<=P2^{uniform} without proof (not established here).
   Chain rule H(Y)=H(X)+H(Y|X) and log E_cl^G >= H(Y) are correct.
2. Lemma 9: the orbit correspondence is correct in corrected form:
   H_x={h: h x h^{-1} in xN} acts affinely on xN, and its orbits on xN
   are the nonempty intersections C cap xN of G-conjugacy classes C with
   xN (NOT necessarily whole G-classes contained in xN; a G-class can
   spread over several conjugate N-cosets). Proof: g maps a point of xN
   into xN iff g x g^{-1} in xN, i.e. g in H_x.
   For S subset xN, the number of G-classes meeting S in xN is
   >= |S|/rho_x (rho_x=max H_x-orbit size in xN), but summing this over
   all cosets DOUBLE COUNTS classes spread across conjugate cosets. The
   sum COSET formula in the original note is therefore INVALID:
   raw sum_cosets |B cap xN|/|N| = |B|/|N| = 8803/64 = 137.55 > E_G=36
   for longrun_03, an explicit contradiction.
   Correct global consequence: for each Q-class D, with c_D=#cosets in D
   and rho_D=max_{xN subset D} rho_x, any G-class over D meets at most
   c_D cosets with at most rho_D elements in each coset intersection, so
      E_cl^G(B) >= sum_{D met} |B_D| / (c_D rho_D).
   This is valid (classes are partitioned by D, no double count).
3. Longrun_03 orbit claim: computed G-orbits on M=C2^6 by conjugation
   (linear action) are indeed sizes 1,9,27,27 (max27). This does NOT prove
   max27 for the affine H_x-orbits on other cosets xM; those affine orbit
   sizes were not computed and must not be replaced by the linear value
   without proof. The numerical values E_G=36,E_Q=14,H_G=2.9583,
   H_Q=2.3632,H(Y|X)=0.5951,logE_G=3.5835,logE_Q=2.6391,P2^G=0.075973,
   P2^{push}=0.107483 are verified.
4. Conclusion: Lemma 8 stands after notation fix; Lemma 9's coset
   bijection stands but its summed coset lower bound must be replaced by
   the Q-class sum above; the affine-orbit bound for longrun03 remains
   open.

## Audit of information-theoretic / group-theoretic inequalities (2026-12-16)
Threshold: E_cl(B_8)>=17  <=>  log E_cl >= log 17 = 2.833213...
List of inequalities in the proof chain and status:

(1) Quotient monotonicity E_cl^G(B) >= E_cl^{G/N}(pi B): TRUE, but fails to
    certify for monolithic groups with insufficient quotient classes
    (longrun_03: E_Q=14 <17, E_G=36). Cannot be the universal route.
(2) Collision / Renyi-2 bound E_cl >= 1/P2^G = exp(H_2): TRUE, but LOOSE.
    Need P2 <= 1/17 = 0.0588. Across the 26 atlas stage-1 unsaturated exact
    examples, log(1/P2^G)/8 exceeds 0.35 for only 23/26; min 0.2929
    (longrun_03 P2=0.075973 -> 1/P2=13.16<17), while actual E_cl(B)=36.
    This is the first inequality that FAILS to certify the bound.
(3) Pigeonhole bound E_cl >= |B|/max_C |B cap C|: TRUE, but only 14/26
    atlas stage-1 unsaturated examples exceed 0.35; min h 0.167. Even looser.
(4) Shannon support entropy bound log E_cl >= H(Y), where Y is the class
    distribution of a uniform random ball element: TRUE (H<=log support).
    New audit: H(Y)>=log17=2.8332 for ALL 26/26 atlas stage-1 unsaturated
    examples, minimum H(Y)=2.901441 (h=H/8=0.3627>0.35). For longrun_03
    H(Y)=2.9583>2.8332 while H_2=log(1/P2)=2.5779<2.8332. Thus Shannon
    entropy is strictly stronger than collision/Renyi-2 for this data and
    repairs the three collision failures.  The proof should target the
    Shannon chain rule H(Y)=H(X)+H(Y|X) rather than only P2.
(5) Shannon lifting chain H(Y)=H(X)+H(Y|X): TRUE. However H(X)<=log E_Q is
    an upper bound, not a lower bound; E_Q>=17 or even logE_Q large does not
    imply H(X)>=log17 (mass can concentrate in one quotient class). Need
    control H(X) and conditional entropy H(Y|X); longrun_03 values H(X)=2.3632,
    H(Y|X)=0.5951, sum 2.9583.
(6) Coset-orbit bound summed over cosets: FALSE (double counts classes over
    conjugate cosets; fixed to Q-class sum with c_D factor in audit above).
(7) Powerful p-group bound k(G)>=(1-1/p)|G|^{1/d}: TRUE only for powerful
    p-groups; fails in general non-powerful case (atlas a2t_fcc0fc2e96 is
    11% below the bound; k=83 vs93.5), and applies to total k(G), not ball
    classes. General finite p-group lower bounds are only logarithmic
    (Jaikin-Zapirain), so no universal fixed-d polynomial theorem follows.
(8) Saturation-center bound E_cl >= s|Z(G)|: TRUE but weak (plateau s=.331,
    |Z|=3 gives1.0). Abelian generator-order Lemma7 only bounds quotient
    orders in absence of witnesses, not E_cl directly.
(9) Affine orbit bound for monolithic branch: H_x-orbits on xN can have
    size up to |N| (unknown affine orbit sizes; linear G-orbits on M for
    longrun_03 are 1,9,27,27 but that does not bound affine orbits on other
    cosets). If conditional splitting entropy H(Y|X) is too small, the
    Shannon bound could fail; this is the remaining unpinned inequality.

Summary: the inequality most likely to break the bound is the collision /
Renyi-2 inequality (and, worse, pigeonhole); Shannon entropy H(Y)>=log17
currently holds on all 26 stage-1 unsaturated atlas examples and is the
preferred target. The weakest link in moving to general automata is the
conditional lifting/splitting inequality H(Y|X) (or its affinely-orbit
lower bound) for monolithic groups, plus the lack of universal powerfulness
in finite p-group quotients.

## Engineering attempt: low-class mutants around longrun_03 (2026-12-16)
Script `scripts/engineer_lowclass_counterexample.py`: mutated the 4-state A=3
longrun_03 table (random mutations + structured variants) and screened 684
unique tables via C-core levels 1..3; 183 non-finite candidates with
completed level 3.
Result:
- 8 tables have total level-3 class count K3<=16, but all have tiny
  level-3 orders (<=96) and fail stage-1/saturation (no unsaturated
  stage-1 hit with K3<=25).
- 53 stage-1 unsaturated mutants exist, all with the same profile K3=37
  (longrun_03 family) and ball sizes 3050..14499; none approaches the
  E_cl<=16 barrier (K3 itself is already 37; the original member has
  E_cl(B)=36).
No engineered barrier-breaking mutant found in this local search; the
low-class outcomes are the small saturated strata already covered by the
exhaustive small-core census. Output:
`output/engineer_lowclass_counterexample.json`.

## Random-walk / random-process and graph-inequality routes (2026-12-16)
Goal: certify E_cl(B_8)>=17 via a lower bound on conjugacy-class support.
Let mu be the symmetric step measure on a finite quotient G induced by the
generator states, X_R~mu^{*R}, Y_R=class(X_R), C_R=cycle-type(X_R).

Random-walk candidates:
1. Support-entropy route: H(Y_R) <= log |supp(Y_R)| = log E_cl(B_R).
   Chain rule H(Y_R)=H(X_R)-H(X_R|Y_R). Need a lower bound on the entropy of
   the random-walk endpoint and an upper bound on the conditional entropy
   inside a class/cycle type. This is the random-walk analogue of the
   uniform-ball Shannon audit (which already passes 26/26 atlas examples).
2. Entropy growth on automaton groups: Nekrashevych's wreath-recursion
   entropy inequalities (h(G,mu) <= h_i <= |X| h(G,mu), Kaimanovich
   Munzhausen method), Bartholdi-Virag amenability/entropy criterion, and
   Liouville/entropy bounds for bounded-activity automata. These bound
   endpoint entropy through sections and levels; not yet a bound on class
   entropy, but they are the natural tool for replacing finite enumeration.
3. Spectral gap / mixing on quotients: existing q-distortion layer already
   stores generating-set Laplacian data (q, gap, mixing bridge). If the walk
   on a quotient Q=G/N mixes within R steps, then its support meets all
   Q-classes and quotient monotonicity certifies E_cl^G>=K(Q). More
   usefully for monolithic cases (K(Q)<17), rapid mixing on Q turns the
   problem into the conditional lift entropy over N; need mixing/entropy of
   the affine action on cosets xN (stabilizer/section walk).
4. Return-probability / collision: for symmetric mu,
   sum_x mu_R(x)^2 = mu_{2R}(e) = (1/|G|) sum_rho d_rho Tr(hat mu(rho)^{2R}).
   Coarsening to classes gives P_conj=sum_C p_C^2; Cauchy gives
   P_conj <= C_max * mu_{2R}(e), so E_cl >= 1/(C_max mu_{2R}(e)), which is
   usually weak because C_max is large (max class size). Useful only with
   a class-size/centralizer bound (commuting-graph identity below).
5. Cycle-type random permutation process: cycle type is coarser than
   conjugacy class, so E_type<=E_cl; a lower bound on cycle-type entropy
   certifies E_cl once it reaches 17, but stage-2 type-poor survivors have
   E_type<=16, so this cannot finish those cases. Cycle-index Markov chains
   from wreath recursion can nevertheless supply the H(C_R) layer.

Graph-inequality candidates (conjugacy/commuting graphs):
6. Commuting graph: vertices G, edges xy=yx. Exact identities:
   average degree = k(G)-1, and commuting probability
   cp(G)=k(G)/|G| (since k(G)=sum_x |C_G(x)|/|G|). A ball/induced commuting
   graph version gives degree/centralizer information for B_R, but does not
   itself count G-conjugacy classes met by B_R because conjugacy classes are
   not cliques in the commuting graph.
7. Conjugacy graph (classes as vertices; or conjugation Schreier graph on
   G with edges x--sxs^{-1}): its connected components are exactly the
   conjugacy classes. A conjugacy-diameter bound D for classes met by B_R
   places those classes in B_{R+2D}; graph isoperimetry/expansion between
   the Cayley ball and the conjugation graph could relate component count
   to ball growth. This is a genuine two-graph inequality to test, not yet
   proved.
8. Affine orbit graph for monolithic lifting: for G=M⋊H with M minimal
   normal, the unknown splitting entropy is the orbit count of the affine
   action H_x on cosets xM. Graph/linear-algebra orbit bounds for the affine
   action (Burnside/fixed-space rank, orbit graph expansion) are the
   concrete target for replacing the missing uniform bound on affine orbit
   sizes.
Status: none of these is yet a proved universal bound for automata; the
random-walk entropy chain and the affine orbit graph are the two most
promising additions to the existing Shannon/quotient framework. Literature
checked: Salez entropic concentration and character-ratio/Diaconis-
Shahshahani bounds (arXiv:2503.12735), Nekrashevych self-similar entropy
(math/0612421), Bartholdi-Virag automata amenability (0802.2837),
Liouville bounded-activity (hal-04152100); no paper located treating
conjugacy-class entropy of finite-state automaton groups directly.

## Targeted audits: random-walk endpoint entropy and affine orbits (2026-12-16)
Scripts: `scripts/random_walk_class_audit.py`,
`scripts/affine_orbit_audit_longrun03.py`.
Outputs: `output/random_walk_class_audit_all26.json`,
`output/affine_orbit_audit_longrun03.json`.

### Random-walk endpoint audit on the 26 stage-1 unsaturated atlas examples
Set-up: lazy symmetric step measure uniform on {id} union generators union
inverses; level-3 group; X_R endpoint, Y_R=conjugacy class of X_R. For all
26 examples, the lazy R=8 support equals B_8 exactly (so the support
comparison is valid). Non-lazy symmetric step support is smaller than B_8
in 20/26 examples, so the lazy step is needed to represent the ball.
Results at R=8:
- H(Y_R) >= log17=2.833213 holds in only 20/26 examples (fails in
  a2t4_0c3461efc1, a2t4_0bb283416f, counterex_03_27537034,
  longrun_04_14d9a2ab, osin_05_7ecf8567, counterex_11_f8945264);
  minimum H(Y_R)=2.278161 (osin_05_7ecf8567, hY/R=0.28477).
- By comparison, uniform-ball Shannon entropy H_class passed 26/26.
  H(Y_R) is strictly smaller than the uniform-ball H_class in every
  example (differences -0.0357 to -1.1010). Thus the natural random-walk
  endpoint distribution is systematically more concentrated than the
  uniform distribution on the ball, and its entropy cannot replace the
  uniform-ball Shannon audit without an additional lower bound on entropy
  production.
- Conjugacy collision bound log(1/P2_conj) >= log17 holds in only 15/26
  (minimum 1.95285, osin_05_7ecf8567); endpoint element collision P2_elem
  is 0.00450..0.02709, and P2_conj is 0.02338..0.14187.
- Chain rule: H_X is 4.056..6.497 (always >= log17), but conditional
  entropy H(X|Y)=H_X-H_Y is 1.489..3.593, so H_X alone is far too large a
  target and no simple subtraction yields the class bound.
- Sampled commuting-probability inside B_8 (4000 uniform pairs from
  support) ranges 0.00175..0.0395; it is not directly controlled by the
  global identity cp(G)=K(G)/|G| because B_8 is far from conjugation-
  invariant. No ball-level commuting-graph inequality was established.
Conclusion/assumption audit: the uniform-ball Shannon statistic is
strictly stronger than the naive random-walk endpoint entropy on the
current atlas; a random-walk proof would need a mixing/anti-concentration
or entropic-concentration estimate (or a different step/stopping measure),
not merely support growth.

### Affine orbit audit for longrun_03 (Lemma 9 status)
GAP derived series confirmed orders 41472,20736,6912,1728,64,1; M is the
last nontrivial derived subgroup of order 64=C2^6, Q=G/M order 648,
Q has 14 classes, G has 37 classes. For each coset xM, the intersections
of G-conjugacy classes with xM are exactly the affine L-orbits on xM
(L=pi^{-1}(C_Q(pi x))). The max-intersection-size distribution over all
648 cosets is:
  size 24: 135 cosets
  size 27:   1 coset
  size 32: 270 cosets
  size 36:   6 cosets
  size 48:  84 cosets
  size 64: 152 cosets  (the whole coset is a single G-class intersection).
Thus affine orbit sizes attain the full |M|=64 on 152 cosets, confirming
that the linear G-orbit max 27 on M does NOT bound affine orbit sizes.
Applying the corrected Lemma 9 global Q-class sum
E_cl^G(B) >= sum_D |B_D|/(c_D rho_D)
with exact c_D and exact rho_D gives only 5.68326 for longrun_03, far below
the actual E_cl(B_8)=36 and below the target 17. The inequality is valid
but too lossy in the monolithic case: worst-case per-class overlap
c_D rho_D discards the actual distribution of classes over cosets.
Status: Lemma 9 remains valid as a conditional support inequality but is
not a viable certification route for longrun_03; a distributional/entropy
version of splitting (not a per-class maximum) is required.

### Lemma 10 (coset-incidence refinement of Lemma 9)
Let N normal in G, Q=G/N, and for a Q-class D let c_D be its size (number
of cosets xN in D). For a coset z=xN, let r_z(B) be the number of
G-conjugacy classes meeting B cap z. Each G-class over D can meet at most
c_D cosets of N (indeed its coset orbit lies inside the Q-class D).
Therefore the number of incidences (G-class, coset it meets in B) is at
most c_D times the number E_D of G-classes over D met by B, while it equals
sum_{z in D} r_z(B) if counted per coset, giving
    E_D >= (1/c_D) sum_{z in D} r_z(B),
and hence the global valid bound
    E_cl^G(B) >= sum_D (1/c_D) sum_{z in D} r_z(B).
Since r_z(B) >= |B cap z| / rho_z, where rho_z is the maximum size of a
G-class intersection with z (affine orbit max), one also has
    E_cl^G(B) >= sum_D (1/c_D) sum_{z in D} |B cap z| / rho_z.
For longrun_03 the per-coset rho bound still gives 5.68326 (rho_z is
constant on a Q-class, so it equals the Lemma 9 value), whereas the exact
coset-incidence count sum_D (1/c_D) sum_z r_z(B) is 29.64815 > 17 and
certifies the target for this one group. This does not give a universal
proof because r_z(B) was measured from the computed classes; the remaining
task is to lower bound r_z(B) without class enumeration (e.g. via affine
orbit graph expansion or a cycle-type/quotient refinement).

### Graph-inequality literature check
Cameron, "Aspects of the commuting graph" (arXiv:2305.07301) confirms the
exact identity average degree of the commuting graph = k(G)-1 and commuting
pairs = |G| k(G); known lower bounds for k(G) are only logarithmic in |G|
(Erdos-Turan, Pyber, Keller, Baumeister-Maroti-Tong-Viet) and are global
constraints on G, not ball-conjugacy-class lower bounds. A survey on
conjugacy class graphs (arXiv:2403.09423) treats class-graph parameters;
no inequality giving E_cl(B_R) from graph expansion of the induced ball
was located. The commuting graph identity is therefore useful only when
combined with a separate centralizer/class-size bound inside B_R.

## Geometric-group-theory audit: ball isoperimetry and conjugation saturation (2026-12-16)
Script `scripts/geometric_ball_audit_longrun03.py`; output
`output/geometric_ball_audit_longrun03.json`.
For longrun_03 level-3 Cayley graph with symmetric generator set:
- Edge-boundary fraction of B_R decreases from 0.556 (R=1) to 0.234 (R=8)
  (directed edge boundary / (|S||B_R|)); vertex-boundary fraction at R=8 is
  0.652. Thus B_8 still has a large Cayley boundary (saturation 0.212).
- Conjugation saturation Sat_1(B_R)=union_{s in S} s B_R s^{-1}: at R=8
  |Sat_1(B_8)|=16180 = 1.838 |B_8|. The basic containment
  Sat_1(B_R) subset B_{R+2} was verified for all R<=8 (indeed B_10 has
  21360 elements).
- Fraction of conjugation-generator edges staying inside B_R rises from
  0.556 (R=1) to 0.805 (R=8).
- Classes met: R=1..10 gives 4,8,12,18,24,32,33,36,36,37. B_8 meets 36 of
  the 37 total classes; B_10 meets all 37.
No direct inequality follows yet: the conjugation saturation is moderate
relative to B_{R+2}, so the two-graph containment alone is too loose. It
does provide clean geometric audit data and confirms the section/orbit
picture for monolithic lifting.

### Geometric group theory literature check
- E. Fink, "Conjugacy Growth and Conjugacy Width of Certain Branch Groups"
  (2014): for a finitely generated regular branch group acting on a
  d-regular rooted tree, the conjugacy growth f(n) (# conjugacy classes in
  the word ball of radius n) satisfies
  (1/p(n)) 2^{n^sigma} \precsim f(n) with p degree <=2(d-1), 0<sigma<1
  (sharper for Grigorchuk group). This is the closest GGT result: it gives
  a branching/section-based lower bound on ball conjugacy growth, but for
  infinite branch groups and subexponential scale, not for the finite-level
  E_cl(B_8)>=17 threshold. Its section-decomposition method is the relevant
  template for a recursive finite-level bound.
- Self-similar/Sushchansky p-group growth inequalities relate word growth
  of G to sections P by gamma_G(n) \precsim (gamma_P(n))^{|X|^k}; they
  control word growth, not conjugacy-class splitting.
- Varopoulos / Coulhon-Saloff-Coste isoperimetric profile inequality
  |partial A| >= |A|/(2 r(2|A|)) relates ball growth to isoperimetry, but
  gives boundary lower bounds from growth rather than class-support bounds.
- Conjugacy class growth in virtually abelian groups (arXiv:2309.06144)
  uses quasi-isometry ball transport inequalities, but that regime is
  essentially abelian and already eliminated by Theorem B.
Status: geometric group theory supplies useful recursive/isoperimetric
templates, but no published theorem directly implies E_cl(B_8)>=17 for
finite-level automaton quotients. The next proof target remains an a priori
lower bound on r_z(B) or affine-orbit entropy, possibly by importing the
section-recursion method of Fink/Brieussel into finite level quotients.

## Section-recursion audit: 26 atlas + 44 census cores (2026-12-16)
Script `scripts/section_recursion_audit.py`; output
`output/section_recursion_audit.json`.
All 70 stage-1 unsaturated exact examples (26 atlas + 44 census (A=3,S=2))
analyzed; all status OK.

Definitions: P = section subgroup at level 2 generated by first-level
sections of level-3 generators/inverses; the level-3 stabilizer of
first-level vertices has section image Im(psi_stab) <= P^A; independence
ratio = |P|^A / |Im(psi_stab)|. Section distortion is the maximum word
distance in G_2 of sections of elements of B_8.

Findings:
- Section subgroup P order: atlas 18..648 (median 81); census 54,81,162.
  P=G_2 (index1) in 22/26 atlas and 44/44 census. The four atlas exceptions
  are counterex_03 (P=18,index36), longrun_03 (P=24,index27), longrun_04
  (P=24,index27), counterex_11 (P=18,index36).
- Level-3 independence ratio |P|^A/|Im|: atlas 2..644,972,544 (median 648);
  census 24..648 (median81). No example has full direct product
  Im=P^A. Nontrivial single-support section tuples occur in 21/26 atlas
  (5 atlas have only identity, all census have 7 or25); the monolithic four
  have ratio2 and 34 single-support tuples (longrun_03).
- Section distortion max: atlas 5..8 (median6); census 4..7 (median5).
  Mean section distance in B_8: atlas 1.70..5.42; census 2.49..4.11.
  No missing sections.
- Level-2 ball class counts c(R0), R0=1..8, and ideal Fink-style multiset
  numbers C(c+A-1,A) were computed. At cost A*R0<=8, best multiset numbers
  range 35..1001 (atlas) and 120..220 (census), all >=17.
  HOWEVER, the ideal multiset number is larger than the actual
  E_cl(B_8) in all 70 examples (actual/ideal ranges 0.111..0.943 atlas,
  0.300..0.975 census). Thus the naive Fink multiset count is an upper
  heuristic, not a valid lower bound in these finite groups: the groups
  are not full regular branch groups and conjugacy merges tuple classes.
- Empirical section-class multisets of B_8 (distinct sorted tuples of G_2
  class ids of sections): with trivial root permutation, >=17 distinct
  tuples in 18/26 atlas and 40/44 census; including root permutation,
  >=17 in all 70 (minimum 32 atlas, 55 census).
Assumption audit: Fink's theorem cannot be invoked without a genuine
branching subgroup K with K^A<=Im(psi_stab). The index data make this
concrete: longrun_03 has [P:...] image index2 in P^3, suggesting a possible
index-2 (or small-index) K; the census examples have much larger image
indices (24..648). Next step is to search for the maximal K<=P with
K^A<=Im, and compute class counts of K rather than P.

## Cohomological algebra route (user suggestion, 2026-12-16)
For the monolithic extension 1->M->G->Q->1 with M elementary abelian
minimal normal and conjugation action phi:Q->Aut(M):
- Extension class epsilon in H^2(Q,M) governs whether the extension splits.
- For a coset xM over q in Q, the map c_q(g)=[g,x] (suitably normalized)
  is a 1-cocycle on L=pi^{-1}(C_Q(q)) with values in M; changing the base
  coset shifts c_q by a 1-coboundary. Affine orbits on xM and whether the
  affine action has fixed points are controlled by [c_q] in H^1(L,M).
  Fixed points/existence of complement correspond to vanishing cohomology;
  nonvanishing classes produce the large/full affine orbits observed
  (e.g. 64-element orbits on 152 cosets of longrun_03).
- Cohomological tools to import: inflation-restriction/five-term exact
  sequence, Lyndon-Hochschild-Serre/spectral sequence, Schur-Zassenhaus
  for coprime parts, Tate cohomology norm/transfer, and linear-algebra
  computation of H^1(L,M) over F_2 when M is elementary abelian.
Potential uses to kill cases:
- Show c_q is a coboundary for enough cosets/classes, reducing affine
  splitting to linear orbit counting where existing bounds apply.
- Show the extension class forces a small-index coupling (as suggested by
  index2 in longrun_03); combined with branching subgroup K this determines
  which section tuples are conjugate and tightens the Fink count.
- Restrict to Sylow subgroups: if H^1(L,M)=0 on the relevant Sylow part,
  the affine cocycle is forced to vanish/split there.
Cohomology classifies/eliminates algebraic cases but does not by itself
give a class-number inequality; its concrete next audit is to compute
extension-splitting and [c_q] in H^1(L,M) for longrun_03 over F_2 and
compare with the measured affine orbit sizes.

## Small-state concentration hypothesis (2026-12-16)
Data from `output/exact_class_rerank_results.json` (2453 canonical cores):
- proxy_stage1 cores occur only at reduced_states 2,3,4 (counts 86,372,24);
  none at reduced_states >=5.
- proxy_stage2 cores occur only at reduced_states 2,3 (7,10).
- stage1 & stage2 cores only at reduced_states 2,3 (3,2).
- exact class_poor verdicts occur only at reduced_states 2,3 (7,20).
- all 120 ranked unsaturated exact-l3 cores have reduced_states in {2,3,4}.
The 26 atlas stage1-unsaturated tables have raw S in {2,3,4}; the 44
saturated census survivors are all (A=3,S=2).
This strongly supports a small-reduced-state concentration phenomenon for
filter survivors, but it is not yet a theorem. Two caveats:
(1) raw state count is non-monotone: duplicate/unreachable states can pad S
without changing level-3 invariants;
(2) depth-D twins (states agreeing through level D, differing deeper) can
inflate truncated minimal states while preserving all level-D filter
values. Any small-state theorem must be stated for the D-truncated minimal
core (or under a non-redundancy assumption), and the depth-D truncation
lemma / twin counterexample should be made explicit. Target dichotomy:
for a reduced truncated core of size >=5, either E_cl(B_8)>=17 or the stage
1/2 filters fail; small truncated cores (<=4) can be handled by exhaustive
census plus cohomology/branching-subgroup arguments.

### Ramsey/state-threshold formulation
For fixed alphabet A and truncation depth D, state actions on the depth-D
tree lie in the finite set Aut(A^D), so a minimal D-truncated core has
s_D <= |Aut(A^D)|; an absolute ceiling exists, but it is astronomically
large for A>=3,D=3. A Ramsey/pigeonhole argument could sharpen this:
color pairs/tuples of states by their depth-k transition/output patterns
and section relations; a large monochromatic/homogeneous subset would
either (i) produce D-equivalent states (contradicting minimality) or
(ii) yield a rich synchronized subsection forcing enough classes/tuples.
Hales-Jewett/Ramsey bounds are expected to be non-sharp, so the practical
aim is an effective modest threshold (data suggest s_D<=4 for stage1 and
<=3 for stage2/class-poor on current pools), proved via structural
classification of the homogeneous patterns rather than raw Ramsey numbers.
No threshold can hold for untruncated minimal Mealy states because depth-D
twins can be adjoined without changing depth-D filter values.

## Split-extension / affine orbit formula audit (2026-12-16)
GAP check (`ComplementClassesRepresentatives`) shows:
- longrun_03: G order 41472, last derived M order 64, Q=G/M order 648;
  G splits over M, one complement class, complement H of order 648.
- longrun_04: same (M=64,H=648), one complement class.
- counterex_03 and counterex_11: G order 17496, last derived subgroup order
  729 = 3^6, quotient order 24; both split, one complement class.
So in all four monolithic atlas exceptions the extension class in H^2(Q,M)
vanishes and there is a unique complement class.

For a split extension G=M semidirect H (M abelian, Q=H), choose a Q-class
representative h in H. The elements in the coset hM are parametrized by
m in M as h m. Conjugation by m' in M sends (additive notation in abelian M)
  m' (h m) (m')^{-1} = h ( m + (phi(h^{-1})-1)m' ),
so the translation subgroup of the affine action on hM is
  T_h = im(phi(h^{-1})-1) <= M.
(AUDIT CORRECTION: the earlier text wrote +1; that is equivalent only in
characteristic 2, where -1=+1. The general correct sign is -1; image of
1-phi is the same subgroup, but image of 1+phi is not in odd
characteristic.)
The centralizer C_H(h) acts linearly on the quotient M/T_h (because it
commutes with phi(h) and hence preserves T_h). Therefore:
Lemma 11 (split-extension affine orbit formula):
  #G-classes over Q-class[h] = #(C_H(h)-orbits on M/T_h),
  and affine orbit sizes are |T_h| times the C_H(h)-orbit sizes on M/T_h.
Consequently K(G)=sum_{Q classes [h]} r_h.
Verified exactly for longrun_03 by script
`scripts/split_affine_orbit_audit_longrun03.py`, output
`output/split_affine_orbit_audit_longrun03.json`:
- 14 Q classes; sum r_h = 37 = K(G) (matches worklog splitting
  distribution {1:3,2:5,3:2,4:3,6:1} exactly).
- ranks of T_h: 0,2,3,4,5,6; quotient dims 6..0; centralizer orders
  6..648; affine orbit sizes [1,9,27,27] for identity class and [64] for
  three classes with rankT=6 (8,72,72 cosets in Q).
Cohomological interpretation: because H^2 obstruction vanishes, remaining
affine cocycles are exhausted by the linear algebra of T_h and C_H(h) on
M/T_h. This gives a concrete algebraic formula for the monolithic lifting,
but not yet a bound on classes met by the ball (the formula counts all
classes over a Q class, while B_8 only probes part of each coset).
Next targets: (i) bound r_h from dim M/T_h and |C_H(h)| (e.g. orbit-count
inequalities for linear actions over F_2); (ii) combine with the ball
support and with the branching subgroup K construction for longrun_03.

### Lemma 12 (linear-action orbit lower bound)
If a finite group C acts linearly on an F_2-vector space V of dimension v:
- v=0 implies r=1 orbit;
- v>=1 implies 0 is fixed and every nonzero orbit has size <= |C|, so
  r >= 1 + ceil((2^v - 1)/|C|).
For a split extension G=M semidirect H, Lemma 11 therefore gives
  K(G) >= sum_{Q classes [h]} ( 1 if M/T_h=0 else
        1 + ceil((2^{dim(M/T_h)} - 1)/|C_H(h)|) ).
For longrun_03 this evaluates to 25 (actual K(G)=37), so the algebraic
formula already certifies K(G)>=17 for the whole group. It does NOT yet
certify E_cl(B_8)>=17, because the ball probes only part of each coset and
not every lift class is guaranteed to meet B_8.

## Branching subgroup K audit (2026-12-16)
Script `scripts/branching_subgroup_audit.py`; output
`output/branching_subgroup_audit.json`.
For all four monolithic atlas examples, P has minimal generators 2 or 3 and
exactly one nontrivial homomorphism chi:P->C2; K=ker(chi) is index 2 in P,
and K^A <= Im(psi_stab) holds exactly:
- longrun_03, longrun_04: |P|=24, K order 12, |Im|=6912=|P|^3/2,
  K^3 subset Im verified (1728 tuples).
- counterex_03, counterex_11: |P|=18, K order 9, |Im|=2916=|P|^3/2,
  K^3 subset Im verified (729 tuples).
Thus the finite-level Fink branch hypothesis Im=P^A fails only by a single
C2 parity constraint, and a genuine branching subgroup K index 2 exists in
all four monolithic cases. Next: compute conjugacy classes of K and the
word-length realization of K-section tuples inside B_8 to run the Fink
multiset argument with K (not P).

### K-class and ball-realization audit (assumption audit)
Script `scripts/branching_K_class_audit.py`; output
`output/branching_K_class_audit.json`.
- longrun_03: |K|=12, 4 K-conjugacy classes (sizes 1,4,4,3); K^3 tuples
  (1728) have level-3 word-length distribution max18; only 496/1728 lie
  in B_8. Distinct K-class multisets realized in B_8: 19/20 possible.
  Distinct P-class multisets in B_8: 9. Actual G_3-conjugacy classes of
  those K-section elements in B_8: only 9 (10 for all K^3).
- longrun_04: same K order12/4 classes; max K^3 word length12; 650/1728 in
  B_8; 18 K-class multisets, 8 P-class multisets, actual G_3 classes 9
  (11 for all K^3).
- counterex_03/11: |K|=9 abelian (9 singleton K-classes); max K^3 word
  length24; only 61/729 in B_8; 20 K-class multisets, 7 P-class multisets,
  actual G_3 classes 7 (39 for all K^3).
Thus the naive K-multiset count overestimates G-conjugacy classes by a
factor ~2 (19 vs 9; 20 vs 7) because P-conjugation (not just K) merges
K-class tuples, and only a fraction of K^3 fits in B_8. The direct
finite-level Fink multiset route does NOT certify E_cl(B_8)>=17 for the
monolithic cases; many classes met by B_8 come from elements with
nontrivial root permutations/cosets. This route should be downgraded; the
cohomological/split-extension orbit formula (Lemma 11-12) and ball-support
interaction remain the stronger algebraic handles.

## Ball-side orbit incidence audit and literature check (2026-12-16)
Script `scripts/ball_affine_orbit_incidence_audit.py`; output
`output/ball_affine_orbit_incidence_audit.json`.
For longrun_03:
- B_8 meets 633 of 648 cosets; max |B_8 cap z| = 28 (< |M|=64);
  no full coset is contained in B_8.
- Lemma 13 (valid incidence bound): for a Q-class D with c_D cosets and
  affine orbit spectrum s_1>=...>=s_r, define k_z = minimal k with
  sum_{i<=k} s_i >= |B cap z|. Since each G-class over D meets at most c_D
  cosets, E_D(B) >= ceil(sum_{z in D} k_z / c_D).
- Computed bound for longrun_03: k_z = 1 for every met coset (because
  |B cap z| <= max orbit size), hence E_D bound = 1 for each of the 14 met
  Q classes; total lower bound = 14 < 17. So this incidence refinement is
  valid but does not certify the target; it confirms ball cosets are too
  small relative to affine orbit sizes.

### Lemma 13' (single-coset orbit-hit correction, 2026-12-16)
Correction/strengthening: every G-class over a Q-class D intersects EVERY
coset z in D (not merely at most c_D cosets: for q'=g q g^{-1}, conjugating
a representative by g places it in coset q'M). Hence in any fixed coset z
in D, distinct affine L-orbits hit by B cap z correspond to distinct
G-classes over D. Therefore the valid sharpened bound is
  E_D(B) >= max_{z in D} o_z(B),
where o_z(B)=# distinct affine L-orbits hit by B in z.
This avoids the /c_D loss. A computable weaker version uses T_h-cosets:
  E_D(B) >= max_z ceil( t_z(B) / max_V_orbit_size ),
where t_z(B)=# distinct T_h-cosets of M hit by B cap z and max_V_orbit_size
is the largest C_H(h)-orbit on M/T_h.
Computed for longrun_03 (`scripts/ball_affine_orbit_incidence_audit.py`,
output `output/ball_affine_orbit_incidence_audit.json`):
- sum-incidence old bound = 14;
- single-coset affine orbit hits (using orbit labels) = 36 = actual
  E_cl(B_8);
- T_h-coset occupancy bound = 22 > 17 (after fixing the coset-coordinate
  conjugator bug described below), which certifies longrun_03 using only
  T_h linear algebra and ball M-coordinates (no class enumeration).
For every non-identity Q class, some ball coset hits all r_h classes; the
identity Q class hits 3 of 4 linear orbits (missing one class, matching
36/37 total). The universal gap remains: bounds on t_z(B) or o_z(B) from
ball/automaton structure are not yet proved a priori.

### Lemma 13' for longrun_04 (2026-12-16)
Ran the same script on longrun_04 (hash 14d9a2ab; A=3, M=64, Q=648,
ball B8 size14499, meets all 648 cosets, max |B cap z|=32, no full cosets):
- old sum-incidence bound: 19 (already >=17);
- single-coset affine orbit hit bound: 38 = actual E_cl(B_8)=38;
- T_h-coset occupancy bound: 30 > 17.
So the corrected single-coset/T-coset bound certifies both longrun_03
(36 exact / 22 T-coset) and longrun_04 (38 exact / 30 T-coset) without
class enumeration at the T-coset level. Note this is still a per-example
linear-algebra computation; an a priori bound on t_z(B) remains open.
Output: `output/ball_affine_orbit_incidence_audit_longrun04.json`.

### Coset-coordinate conjugation bug fix and counterex_03/11 (2026-12-16)
During the p=3 extension we found a bug in the earlier ball M-coordinate
mapping: for a coset z=q'M in a Q-class D with representative hM, the ball
element must be conjugated back by the tracked conjugator g_z (with
g_z h g_z^{-1} M=z) before applying h^{-1}; using the local H element h' of
z with the T_h/orbit partition of h was wrong. Fixed in both the p=2 script
and the new Z/9 script. Corrected p=2 results: longrun_03 single36/T22;
longrun_04 single38/T30. (Previous 26 for longrun_03 T-bound was invalid
and is corrected to22; all conclusions still hold.)
The new script `scripts/ball_affine_orbit_incidence_audit_p3.py` handles
counterex_03/11 where M is abelian C9^3 (order729, exponent9, invariants
[9,9,9]) over Z/9^3. Results for both counterex_03 and counterex_11:
- sum r_h = 67 = actual K(G) (matches class count);
- B8 size1137, meets all 24 cosets, max |B cap z|=63, no full cosets;
- old sum-incidence bound = 7;
- single-coset affine orbit hit bound = 27 = actual E_cl(B_8);
- T_h-coset occupancy bound = 23 > 17.
Thus the corrected single-coset/T-coset bound certifies all four monolithic
examples: longrun_03 (36/22), longrun_04 (38/30), counterex_03 (27/23),
counterex_11 (27/23). Outputs:
`output/ball_affine_orbit_incidence_audit_counterex03.json`,
`output/ball_affine_orbit_incidence_audit_counterex11.json`.

### Literature check: conjugacy classes of affine/semidirect groups
Found directly relevant finite-group results:
- For G=HV with abelian normal V and complement H, Clifford theory gives
  k(HV)=sum_{v_i} k(C_H(v_i)) over orbit representatives, and the simple
  lower bound k(HV) >= k(H) + n(H,V) - 1 where n(H,V) is the number of
  H-orbits on V (arXiv:2310.09459).
- Coprime/faithful orbit bounds k(HV) >= k(H)+(|V|-1)/|H|, and the k(GV)
  problem/theorem k(GV)<=|V| (coprime case), plus recent lower bounds
  k(GV)>=2n,3n,5n for p=2,3,>=5 (Gao-Yang 2024; HHKM groups with few
  conjugacy classes).
For longrun_03, k(H)=14 and n(H,M)=4 (linear orbits 1,9,27,27), so the
simple inequality gives k(G)>=17; the stronger Lemma 12 calculation gives
25 vs actual37. These literature bounds are total-group bounds and do not
directly constrain E_cl(B_8); they reinforce that total class-count lower
bounds are now well in hand, while the ball-restricted gap remains the
central open problem.

## Small reduced-state evidence and truncation/twin assumption audit (2026-12-16)
Higher-state synthetic pool (`output/higher_state_synthetic_results.json`):
3707 unique tables, 3385 with k1>=3, 350 ball-evaluated; 13 stage1-proxy
records (S=5:11, S=6:2), all with reduced_states 3 (6) or 4 (7), none >=5;
0 stage2-proxy. This reinforces the reduced-state concentration hypothesis.

Truncation/twin caveat correction:
The earlier worklog claim that depth-D twins can be adjoined freely while
preserving all depth-D filter values is TOO STRONG. Explicit test on
longrun_03 (A=3, base S=4): built a depth-3-truncated twin chain
t3->t2->t1->q (q=state1 with nonidentity root output), adding three states
with identity root output. At level 3:
- t3 acts as identity (duplicates identity generator);
- t1 and t2 are nonidentity at depth 3 and their level-3 permutations are
  NOT in the base G_3 (order 41472).
Because every automaton state is itself a generator, t1/t2 enlarge G_3 and
can change B_8/class counts. So one cannot inflate reduced states with
depth-D twins without controlling the depth-D actions of all auxiliary
states. Raw table padding by trivial/duplicate states still does not
increase reduced_states. Consequently the small-reduced-state theorem is
more plausible than previously thought, but the truncation/minimality
notion must be defined via Mealy reduction of all nontrivial states and
the auxiliary-state action audit is required in any proof.

### Consolidated small-state audit across all output pools (2026-12-16)
Script `scripts/small_state_threshold_audit.py`; output
`output/small_state_threshold_audit.json`.
Scanned all accumulated output JSON files. Among records with a
reduced-state field:
- stage1: reduced_states counts {2:349, 3:1226, 4:98}, none >=5;
  234 stage1 records lack the field (census/ball audit records, where
  state counts are known separately).
- stage2: reduced_states counts {2:14, 3:40}, none >=5; 37 lack field.
Per-file breakdown confirms stage1 survivors occur only at reduced states
2-4 and stage2 only at 2-3 across atlas, rerank, nearmiss, higher-state,
synthetic, and two-axis pools. This is now strong cross-corpus evidence
for the small reduced-state dichotomy, still not a theorem.
Periodic literature check (query: conjugacy classes in balls finite groups
word metric lower bound number generators) found the general conjugacy
growth literature (Hull-Osin, Fink, abelian-by-cyclic ratios) but no
finite-group ball lower bound in terms of generator/state count.

### Lemma 14 (level-m generator reduction invariance) and audit
For a Mealy automaton with states S and alphabet A, let phi_m(s) be the
permutation induced by state s on A^m leaves, and define
  g_m = |{ phi_m(s) : s in S, phi_m(s) != id }|.
Then deleting duplicate or identity level-m generator permutations does
not change the generated group G_m, the ball B_R (as a support set),
cycle-type counts, or the number of conjugacy classes of G_m met by B_R.
Thus, for fixed (A,m), every level-m filter statistic depends only on the
reduced set {phi_m(s)} of distinct nontrivial state permutations (not on
raw S or on behavior deeper than level m). AUDIT CORRECTION: it does NOT
depend only on the numerical count g_m; the actual distinct permutations
matter. g_m is the cardinality of the reduced generator set.
Script `scripts/level_state_reduction_audit.py`; output
`output/level_state_reduction_audit.json`:
- atlas26 stage1-unsaturated: g1 dist {1:4,2:18,3:4}; g2 dist {2:20,3:6};
  g3 dist {2:20,3:6}; max g3=3; 6 examples have g3<S.
- census44 stage1-unsaturated (A=3,S=2): g3=2 for all 44.
So across all 70 exact stage1 unsaturated examples, the level-3 distinct
nontrivial generator count is at most 3 (and 2 or 3 in every case); zero
have g3>=4 or >=5. Since g_m is rigorous and invariant (unlike raw S), the
small-state threshold should be formulated in terms of g_3 (or the
analogous filter-depth reduced generator count), not infinite Mealy
states. Target dichotomy: g_3>=4 or >=5 forces either stage-filter failure
or E_cl(B_8)>=17; g_3<=3 strata can be handled by exhaustive census and
cohomological arguments. Note g_m ignores states that agree at depth m but
differ deeper, which is sufficient because all level-m filter statistics
are unchanged.

### g3 audit on exact rerank and higher-state pools (2026-12-16)
Further computation:
- Higher-state synthetic stage1-proxy records: 7 of13 recoverable tables
  from `data/synthetic_best_seed_batch_raw.json`: g3=4 in 6, g3=3 in 1;
  so g3<=3 is NOT universal for stage1-proxy records before exact l3.
- All 120 `ranked_unsaturated_exact_l3` cores in
  `output/exact_class_rerank_results.json`: g3 distribution
  {2:78, 3:40, 4:2}. The two g3=4 cores are:
  * core 6d8bf16dd2b9: A=3, order39366, ball4003, E_cl=52, h_exact=0.494,
    class_rich_exact;
  * core d43cff8e0445: A=3, order39366, ball6958, E_cl=57, h_exact=0.505,
    class_rich_exact.
  Thus all exact survivors have g3<=3; g3=4 appears only at two already
  class-rich (E_cl>=17) exact cores, and higher-state stage1 proxies with
  g3=4 were either class-rich after exact l3 or not exact survivors.
Revised empirical threshold: g3<=4 among all stage1 proxy records;
exact unsaturated survivors have g3<=3. Any theorem of the form "g3>=4
forces E_cl>=17 or filter failure" would need to handle g3=4 (tested
exact cores all pass the target with E_cl 52/57), while g3>=5 has no
observed stage1 survivor at all.

## Abelianization quotient audit (2026-12-16)
Script `scripts/abelianization_ball_audit.py`; output
`output/abelianization_ball_audit.json`.
Applied quotient monotonicity to G -> G_ab = G/G': since abelian classes
are singletons, E_cl^G(B_8) >= |image(B_8) in G_ab|. Across the 120 ranked
unsaturated exact-l3 cores:
- only 7/120 are certified >=17 by abelianization;
- 113/120 fail, with abelianization ball image as low as 2 (max 27);
- typical orders 17496/39366 have abelianization order 2 or 4 and image
 2 or 4.
Thus abelianization alone is far too weak for the main survivor family;
the obstruction is genuinely in the derived/nonabelian layers. This is
consistent with the monolithic cases where all proper quotients have
<=14 classes. Quotient-chain methods need nonabelian quotient/normal
subgroup structure (or cohomological split-extension formulas), not just
the abelianization.

## Uniform-ball Shannon entropy audit on exact-rerank cores (2026-12-16)
Script `scripts/shannon_class_entropy_rerank_audit.py`; output
`output/shannon_class_entropy_rerank_audit.json`.
Uniform-ball class entropy H(Y) computed for all 120 ranked unsaturated
exact-l3 cores:
- Overall: H(Y)>=log17 holds 114/120; the 6 failures are all tiny
  order-54 non-stage1 cores with ball17, E_cl6, H=1.528 (all proxy_stage1
  false).
- Restricting to the 90 cores with proxy_stage1=true: H(Y)>=log17 holds
  90/90; minimum H_class=2.96268 > log17=2.83321 (h_H/R=0.37034).
This extends the earlier 26 atlas results: the uniform-ball Shannon
certificate holds on every tested stage1-unsaturated exact core (90/90
rerank + atlas/census), but still has no a priori proof. The gap is
narrower than for random-walk entropy (which failed 6/26) and total class
bounds.

### Ball-total class gap audit (2026-12-16)
Across the 90 stage1 exact-rerank cores: ball class count E_cl(B_8) ranges
24..85 (min24, max85); total K(G) minus E_cl(B_8) ranges min2, median27.5,
max116; 63/90 have gap>=20 and 0/90 have gap<=1. Thus total-class bounds
(K(G)>=17 via Lemma 12 etc.) cannot be transferred to ball classes without
a strong control on missed classes; the ball never comes within 1 class of
the total in this corpus. Atlas26 stage1 exact E_cl ranges 27..256.
This makes the ball-restricted Shannon/entropy gap the central remaining
target rather than total class counting.

## Proof programme status snapshot (2026-12-16)
See `docs/proof_programme_status.md` for the consolidated list of proved
general lemmas (Lemmas 1-14), Theorems A-C, empirical certificates,
downgraded/failed routes, and the open monolithic/ball lifting problem.

## g3>=5 random higher-state probe (2026-12-16)
Script `scripts/g3_high_state_probe.py`; output `output/g3_high_state_probe.json`.
Generated 6000 random tables for (A,S) in {(2,5),(2,6),(3,5),(3,6)} with
mixed root outputs; 1146 had g3>=5 and nontrivial minimized states>=5;
ball proxies evaluated for the top 500 (A=3 at m=4, A=2 at m=3). Result:
0 stage1, 0 stage2; random g3>=5 tables either fail the growth ratio/beta
(filter failure) or saturate/cap the ball quickly. This is further (biased
random) evidence for the g3 small-state threshold: no stage1 survivor with
g3>=5 was found, and no stage2 candidate with g3>=4 was found in this probe.

## Periodic literature check: automaton-group computation (2026-12-16)
Searched Mealy automaton groups / finite quotients / growth inequalities.
Relevant items:
- Klimann-Mairesse-Picantin, "Implementing Computations in Automaton
  (Semi)groups" (arXiv:1310.4856): algorithms for growth, order and
  finiteness of Mealy automaton groups.
- "To Infinity and Beyond" (arXiv:1708.06173): bireversible Mealy automata
  with infinite-order states and exponential growth bounds via connected-
  component ratios.
- Klimann/Picantin HDR material on finiteness criteria, helix graphs,
  bounded-order elements and Nerode minimization.
No source found giving conjugacy-class growth/ball inequalities for finite
quotients of Mealy automata or an automaton state-count bound for class
support. This supports the novelty of the small-g3 / conjugacy-class ball
problem. `docs/proof_programme_status.md` updated with Lemma 13' and the
corrected four monolithic bounds.

## Exhaustive A=4, S=2 census extension (2026-12-16)
Script `scripts/exhaustive_A4S2_census.py`; output
`output/exhaustive_A4S2_census.json`.
Raw enumeration: 147,456 tables -> 3,181 canonical cores; all analyzed
(elapsed 512.7s with 4 nice workers). Counts:
- stage1 pass: 2435; stage2 pass: 21; stage1&2 pass: 0; stage3: 1151.
- exact_l3 status: OK 973, ORDER_BOUND 2208; exact_gate_pass 0;
  full_sieve_pass 0.
- Among the 227 stage1 cores with exact_l3 OK:
  E_cl(B_8) ranges 24..320 (min24); 0 have E_cl<=16;
  min h_exact=0.39726; 208 unsaturated stage1 exact cores, min E_cl=24.
- The 21 stage2 exact-OK cores are not stage1 (min E_cl=1); they are small
  class-poor cores failing stage1.
This extends Theorem C's exhaustive universe with (A,S)=(4,2) and finds no
barrier-breaking survivor; all stage1 exact cores satisfy E_cl(B_8)>=17
(min24). The 2208 ORDER_BOUND exact-3 cores remain bounded, not
classified, consistent with previous census reporting.

## Additive-combinatorics / sumset strategy for t_z(B) (2026-12-16)
The remaining gap in Lemma 13' is an a priori lower bound on the number
t_z(B) of T_h-cosets hit by B_R in a coset z=qM of a split extension
G=M⋊H (M abelian). A natural new route is additive combinatorics in the
finite abelian quotient V=M/T_h:
- Ball decomposition: B_{2R} contains B_R B_R (in fact equals product set
  support). For quotient elements q1 q2=q, M/T-coordinates of products
  combine by affine addition: n = n1 + phi(...) n2 (mod T_q).
- Thus the T-coset set of B_{2R} in a fiber q contains a union of sumsets
  of the T-coset sets of B_R fibers q1,q2.
- Kneser's theorem/Cauchy-Davenport gives lower bounds on |A+B| in finite
  abelian groups in terms of |A|,|B| and the stabilizer (period) of A+B.
  If the sumset is small, it has a nontrivial period subgroup P/T_q;
  passing to V/P and iterating the ball-product recursion may reduce to a
  smaller abelian quotient where quotient-witness/affine-orbit bounds
  apply. If no large period, the sumset grows and forces many T-cosets
  hit, yielding t_z(B_8) large enough for Lemma 13'.
This is a concrete inequality-rich target replacing heuristic computation
of t_z by a Kneser/periodic-subgroup dichotomy. An audit to test it would
compute B_4 fiber T-coset sets and their pairwise sumsets for the four
monolithic examples and compare the Kneser lower bound with actual t_z(B_8)
(planned; not yet run).

### Kneser feasibility audit (2026-12-16)
Script `scripts/kneser_feasibility_audit.py`; output
`output/kneser_feasibility_audit.json`.
For all four monolithic examples B_4 cap M has exactly 5 elements
(longrun_03/04: |B4|=278, |B4 cap M|=5; counterex_03/11: |B4|=104,
|B4 cap M|=5). Therefore a Kneser sumset using only single-kernel
translations from B4 cap M cannot produce 17 T_h-cosets; the naive
kernel-translation version of the sumset route is too weak. The workable
version must use the full factorization B_8=B_4*B_4 across all quotient
fibers q1*q2=q and combine the resulting affine sumsets in M/T_q; this is
more involved because the quotient Q is nonabelian and coordinate
transitions depend on q1,q2. Recorded as the refined Kneser target.

### B4 fiber size audit for pair sumsets (2026-12-16)
For longrun_03, B_4 has 278 elements over 648 quotient cosets with fiber
size distribution {0:544,1:11,2:52,3:3,4:36,5:2}; every B4 fiber has size
<=5. Thus any single pair of B4 fibers has |A|+|B|<=10, so its Kneser
lower bound cannot reach 17 unless period/full-group effects dominate;
single-pair B4*B4 sumset Kneser is also insufficient.
For counterex_03, B_4 has 104 elements over 24 cosets with fiber
distribution {2:6,3:4,4:2,5:4,6:6,7:1,9:1}, max fiber9; pair |A|+|B| up
to18, borderline.
Conclusion: Kneser must be applied to a larger-radius split
B_R * B_{8-R} with larger fibers, or to the union of factorization sumsets
with an overlap/period control, not to a single B4 pair. This route needs
more structural work before it can give an a priori t_z bound.

### Radius-split fiber audit for Kneser (2026-12-16)
Computed ball fiber maxima over quotient cosets for longrun_03:
R=1..7: |B_R| and max fiber = (6,2),(24,2),(86,4),(278,5),(824,10),
(2130,12),(4681,20). Possible splits B_R * B_{8-R}:
- B4*B4: max pair fiber sum 5+5=10 (<17);
- B3*B5: 4+10=14 (<17);
- B2*B6: 2+12=14 (<17);
- B1*B7: 2+20=22 (>17, first viable split).
For counterex_03, B_1..B_7 max fibers: 1,2,4,9,17,25,41; splits
B1*B7 gives 1+41=42, B2*B6=27, B3*B5=21, B4*B4=18. Thus the B1*B7
(or B2*B6 for counterex) Kneser split is the first viable possibility for
longrun_03; B1 has only 6 elements (fibers size 1-2), so it requires
affine-coordinate transport of B7 fibers and a period analysis. Next
concrete Kneser audit: test B7*B1 coordinate sumsets in M/T_h for
longrun_03, and B1*B7/B2*B6 for counterex_03.

### Kneser B1*B7 single-pair audit (2026-12-16)
Script `scripts/kneser_B1B7_audit_longrun03.py`; output
`output/kneser_B1B7_audit_longrun03.json`.
For longrun_03, evaluated Kneser sumsets in M=F_2^6 for pairs of B1/B7
source cosets whose product is the representative coset of each Q class:
- best period-stabilizer Kneser lower bound |S| >= |A|+|B|-|Period(S)|
  reaches 17 in a few Q classes but after dividing by |T_h| and m_V the
  resulting class lower bound is only 1 per Q class;
- total class lower bound = 14 (<17), so single-pair Kneser on
  representative cosets does NOT certify longrun_03.
Details: qclass0 |A|=1,|B|=17,|S|=17,|Period|=1 gives t_lb17 but
maxV=27 -> class bound1; similarly other classes. This confirms that
a union-over-factorization/period-reduction argument is essential; single
sumsets are too small or lose too much when divided by T_h and m_V.
Recorded as a negative feasibility result for the crude Kneser version.

## Wreath cycle-product conjugacy invariant audit (2026-12-16)
Script `scripts/wreath_invariant_audit.py`; output
`output/wreath_invariant_audit.json`.
For g in G_3 acting on A^3 leaves, root perm sigma on A and sections g_a
in the section subgroup P<=G_2; define invariant
  I(g) = multiset over cycles of sigma of
         (cycle length, P-conjugacy class of cycle-product section).
G_3-conjugate elements have equal I(g), so count of distinct I-values met
by B_8 is a valid lower bound on E_cl(B_8).
Across the 120 ranked unsaturated exact-l3 cores:
- I>=17 in 107/120 overall; among the 90 stage1 cores 83/90 pass;
- 7 stage1 cores fail (invariant counts 11,14,15,16), all with P order
  162 or648 and P_class counts 13-14; 6 nonstage small order54 cores have
  invariant count6.
Thus this single-level wreath cycle-product invariant is a genuine but
incomplete lower bound: the failing stage1 cores have elements conjugate
in the full wreath product G_2 wr S_A but not in the subgroup G_3, so
subgroup-level splitting remains invisible. This downgrades the simple
root-cycle invariant as a universal certificate; refining it requires
subgroup normalizer/orbit invariants within the stabilizer cocycle
(exactly the hard splitting issue already seen in the monolithic cases).

## Relative conjugacy-entropy profile and six-core verification (2026-12-16)
Script `scripts/relative_conjugacy_entropy_profile.py`; output
`output/relative_conjugacy_entropy_profile.json`; write-up
`docs/relative_conjugacy_entropy_profile.md`.
Formalization: for X uniform on B_R, Y=[X]_G, D=class_Q(piX), C=piX:
  H(Y)=H(D)+H(Y|D)  (Y determines D),
  H(Y)=H(C)+H(Y|C)-H(C|Y),
  H(Y|D)=H(C|D)+H(Y|C,D)-H(C|Y,D).
In a split extension G=M semidirect H, H(Y|D) is the conditional entropy of
the C_H(h)-orbit label on M/T_h under the ball measure. Thus the target is
a relative entropy chain-rule inequality across the chief-factor tower.
Computed profiles (all B_8 uniform):
- longrun_03: H(Y)=2.9583, H(D)=2.3632, H(Y|D)=0.5951, H(C)=6.3835,
  H(Y|C)=0.4746, H(C|Y)=3.8999.
- longrun_04: H(Y)=3.0443, H(D)=2.3749, H(Y|D)=0.6694, H(C)=6.4558.
- counterex_03/11, 35172bffeb7b, dcd13be98ecf: identical profile
  H(Y)=2.9627, H(D)=1.4367, H(Y|D)=1.5260, H(C)=3.1541,
  H(Y|C)=1.5155, H(C|Y)=1.7069.
All six have H(Y)>log17; H(D) alone is below log17 in every case, so the
conditional affine-orbit entropy is essential.
Also, p3 Lemma 13' audit on 35172bffeb7b and dcd13be98ecf gives:
M=C9^3, sum r_h=67=actual K(G), E_cl(B8)=27, single-coset bound 27,
T_h-coset bound 23 >17 (same as counterex_03/11). Thus two of the seven
wreath-invariant failing stage1 cores (35172bffeb7b and dcd13be98ecf) are
now explicitly handled by Lemma 13' cohomological/split-extension bounds,
in addition to the four previously certified monolithic examples (six
certified total); the remaining five wreath-failure cores were not yet
audited structurally because the GAP batch timed out.

## Generic Lemma 13' audit of the five remaining wreath-failure cores (2026-12-16)
Script `scripts/lemma13_generic_nonsplit_audit.py`; output
`output/lemma13_generic_nonsplit_audit.json`; write-up
`docs/lemma13_generic_audit.md`.
GAP structure results:
- 904f3ce2e274: G17496, derived [17496,8748,2916,729,1], M=C9^3,
  splits with complement order24.
- 6ac5a1bccf03: G4374, derived [4374,2187,81,1], M=C9^2, NON-SPLIT.
- cb2754f581ed: G4374, derived [4374,2187,243,3,1], M=C3, NON-SPLIT.
- 1d264d4bba99, db3a93a40507: G39366, derived
  [39366,19683,2187,27,1], M=C3^3, NON-SPLIT.
Generalized Lemma 13' to arbitrary abelian M/non-split extensions:
M acts on coset xM by translations T_x=im(m -> x^{-1}m x m^{-1})<=M;
class intersections in coset are unions of T_x-cosets; with
qmax=max affine orbit size in a coset / |T_x| and t_z = # T_x-cosets hit
by B8 in coset z (in D), E_D(B)>=max_z ceil(t_z/qmax); also exact
single-coset class-hit bound max_z o_z(B).
Results (all certified >=17):
- 904f3ce2e274: actual E_cl29, single29, Tcoset25.
- 6ac5a1bccf03: actual31, single31, Tcoset29.
- cb2754f581ed: actual30, single28, Tcoset28.
- 1d264d4bba99: actual28, single28, Tcoset27.
- db3a93a40507: actual28, single28, Tcoset27.
Thus all seven stage1 wreath-invariant failure cores are now certified by
Lemma 13' (two C9^3 split earlier + these five). Caveat unchanged: these
per-example bounds use exact class data for qmax/single hits; a priori
bounds on t_z/qmax remain the central open problem.

## Relative entropy T-coset ladder (Lemma 15, 2026-12-16)
Script `scripts/relative_entropy_tcoset_profile.py`; output
`output/relative_entropy_tcoset_profile.json`.
General fact (valid for any abelian normal M, split or not):
For a coset xM in a Q-class D, every T_x-coset in xM is contained in a
single G-conjugacy class over D (because M acts by the translations T_x
and M is contained in the stabilizer L_x of the coset). For a fixed
representative coset per D, the affine-orbit label O is therefore a
deterministic function of the T_x-coset label V, and the exact chain
identity is
  H(O|D) = H(V|D) - H(V|O,D).
Let qmax_D = max number of T_x-cosets in a G-class intersection over D.
Then H(V|O,D) <= log qmax_D, giving the rigorous bound
  H(Y) = H(D)+H(O|D) >= H(D)+H(V|D)
        - sum_D P(D) log qmax_D.
Computed for five examples:
- longrun_03: H(Y)=2.9583, H(D)=2.3632, H(V|D)=0.8384,
  H(V|DO)=0.2433, avg log qmax=0.5043, lower bound 2.6972 (<log17=2.8332);
- longrun_04: H(Y)=3.0443, H(D)=2.3749, H(V|D)=1.0018,
  H(V|DO)=0.3324, avg log qmax=0.4786, lower bound 2.8982 (>log17);
- counterex_03 and 35172bffeb7b: H(Y)=2.9627, H(D)=1.4367,
  H(V|D)=1.8153, H(V|DO)=0.2893, avg log qmax=0.3997, bound 2.8522;
- 904f3ce2e274: H(Y)=3.0977, H(D)=1.4535, H(V|D)=1.9335,
  H(V|DO)=0.2893, bound 2.9769.
V_to_O bad count is 0 in all five, confirming the deterministic relation.
Thus the crude entropy-ladder bound certifies 4/5 tested monolithic examples
and misses longrun_03 by 0.136; refining the H(V|O,D) entropy bound (or
lower-bounding H(V|D) via ball convolution) is the next concrete step.
Also H(O|D,V)=0 in all examples, confirming O is determined by V.

## Counterexample engineering attempt (2026-12-16)
Blueprint and group-level tests recorded in `docs/counterexample_engineering.md`.
Target: split monolithic G=M⋊Q with T_h=M for h!=1, so each nonidentity
Q-coset is one class and E_cl(B8) = (# nonid Q-elements in B8) + (#Q-orbits
on M hit by identity part of B8), aiming <=16 with stage1 growth.
Tests:
- AGL(1,16)=F16⋊C15: B8=226, beta.678, ratio1.209, sat.94, E_cl16;
  fails last-ratio and unsaturation.
- Extra same-orbit translations do not improve growth ratio.
- (F8)^k⋊C7 with k translation states: k=2 saturated/E16; k=3 ratio1.276,
  sat.926,E80; k=4 ratio1.796,beta1.222,sat.614,E360.
Obstruction: increasing growth requires translations in multiple irreducible
Q-submodules, which populates multiple Q-orbits in the identity coset and
inflates E_cl; keeping one line keeps E_cl16 but group too small and
saturates. Next designs: nonabelian Q with short relation keeping quotient
ball small + one large irreducible translation orbit; non-split cocycle
twisting to concentrate identity-ball M-orbits; limited
non-fixed-point-free cosets; then Mealy/level-3 embedding constraints.

## Counterexample engineering round 2: fixed-free Q8 vs unipotent Jordan (2026-12-16)
Group-level tests (details in docs/counterexample_engineering.md):
- Q8 over F_p^2 (fixed-point-free irreducible): p=3..7 E_cl 9..14 but
  ball saturated/ratio1; p=11..23 E_cl grows 23..58, at p23 ratio1.494
  still saturation .892.
- Unipotent Jordan F_p^d ⋊ C_q: achieves stage1 ball growth, e.g.
  (p,q,d)=(2,16,8): B8=489, beta.774, last ratio1.759, sat.119, but
  E_cl=47; (3,9,6) E_cl=61; (3,27,9) E_cl=91.
Obstruction sharpened: fixed-point-free Q keeps one class per nonid
coset but a single translation vector spans only one irreducible copy
and small Q caps growth; unipotent cyclic modules are spanned by one
translation but fixed spaces split each quotient coset into multiple
classes. Next mechanisms: non-split cocycle twists, nonabelian Q with
short relation + large irreducible module, or selective low-fixed-space
elements in ball.

## Counterexample engineering round 3: non-split Q8 affine lifts (2026-12-16)
Tested two affine lifts a=(J,u), b=(j,v) of Q8 over F3 with random
translations in M=(F3^2)^k (k=2,3), yielding non-split/cocycle-twisted
extensions. Results: B8=588, linear quotient all8, identity-coset Q8-orbits
hit=11, E_cl=18; last ratio1.246 and subgroup order~648 so ball saturated.
Two translation lifts span at most two copies of the irreducible Q8-module
(multiplicity obstruction persists); E=18 appears only in saturated regime.
No counterexample; recorded in docs/counterexample_engineering.md.

## Major counterexample candidate at group level: C11⋉F2^10 (2026-12-16)
Found abstract monolithic split group G=F2^10 ⋊ C11 (order11264), C11
acting by companion matrix J of Phi_11 (irreducible degree10 over F2), with
generators h=(J,0) order11 and one translation m.
Ball data: sizes R1..8 = 4,10,22,44,84,153,270,466; beta=.7680>0.6;
last ratio1.7259>1.5; saturation .0414<.5; ball meets all11 quotient
elements (10 nonid classes, each nonid coset single class by fixed-free
action) plus 6 identity-coset classes (0 + 5 C11-orbits) => E_cl(B8)=16.
Uniform-ball Shannon entropy H(class)=2.4457<log17=2.8332 as well.
Output: output/counterexample_candidate_C11_F1024.json.
This is a genuine abstract group counterexample to the observed pattern
stage1 => E_cl>=17. Automaton realization is the next hurdle: Mealy
self-similarity requires root output group primes to contain all level
quotient primes; quotients of G are C11 (odd) or G, so faithful root
action needed. A=22 faithful action exists (11 pairs, C11 cycles pairs,
M=even-weight flips); trivial sections realize G at all levels with
E_cl16 but finite heuristic true (stage1 fails). Need nontrivial sections
making level2/3 grow while keeping level3 ball class count<=16. Recorded
in docs/counterexample_engineering.md.

## Mealy realization search for C11 candidate: constant sections (2026-12-16)
Tested the 9 constant-section assignments th,tm in {I,H,M} for the A=22
faithful root action of G=F2^10⋊C11. Orders at levels1..3:
(I,I),(H,I),(H,M) => [11264,11264,11264];
(I,M),(M,I),(M,M) => [11264,22528,22528];
(I,H),(H,H),(M,H) => >60000 at levels2/3.
No constant-section choice gives level3>level2 within the 50000 exact cap
while keeping small kernels; nonconstant transitions needed. Recorded in
counterexample_engineering.md.

## Three-state constant-section Mealy test for C11 candidate (2026-12-16)
Extended the constant-section search to states H,M,T (T root identity) on
the A=22 faithful root action; 5 choices give level orders
[11264,22528,45056] (finite heuristic false) and pass stage1 ball growth:
e.g., (T,I,M): B8=768, beta.830, ratio1.774, saturation.017; but
E_cl(B8)=41 (H=3.361); other choices E=51. Explicit Mealy candidates pass
stage1 but fail class bound because the third-state kernel generator
enlarges B8 support. Recorded in counterexample_engineering.md.

## Four-state constant-section Mealy search (2026-12-16)
Enumerated all 4^4 constant transition assignments on states I,H,M,T,U for
the A=22 C11⋊F2^10 root action. 28 assignments have stage1 ball growth and
E_cl(B8)=16 but group order stays 11264 (T,U trivial at level3, finite
heuristic true). No non-finite constant-section choice with E_cl<=16 was
found (3-state nonfinite E=41/51). Constant-section route appears exhausted;
next try nonconstant transitions or smaller/modified root action/kernel.

## Lemma 16 (root prime-recursion constraint, 2026-12-16)
Let a finite-state Mealy automaton have alphabet A, finite state set S, and
root output permutations sigma_s in S_A. Let P=<sigma_s : s in S> <= S_A
be the level-1 group and G_m the group generated by states on depth m.
Then every prime divisor of |G_m| is a prime divisor of |P| for all m>=1.
Proof by induction. m=1 is G_1=P. For m>=2, the action on the first digit
gives a surjection pi_m:G_m -> G_1=P (states generate both, and their root
outputs generate P). The kernel K_m acts trivially on the first level, so
its sections give an injective homomorphism K_m -> G_{m-1}^A. By induction
every prime of |G_{m-1}|, hence of |G_{m-1}^A|=|G_{m-1}|^A, divides |P|.
Therefore primes of |G_m|=|P||K_m| divide |P|. QED.
Consequences:
- An automaton all of whose state root outputs generate an odd-order group
  (e.g. C11) can never have an even-order finite level quotient at any
  depth. In particular the group-level C11⋉F2^10 candidate cannot have a
  C11-only root action; a faithful root action seeing prime 2 is necessary.
- More generally, the prime set of every level quotient is constrained by
  the root output group, sharply limiting which monolithic affine groups
  can be realized by finite-state Mealy automata.
This proof-side constraint emerged from the failed constant-section Mealy
realization searches and is recorded in docs/counterexample_engineering.md.

## Multi-copy/diagonal Q-module counterexample tests (2026-12-16)
- C5 diagonal on F_p^2: E_cl 29..135 for p=11..151, no candidate.
- C9 on two F2^6 copies with two translation states: order36864,
  B8=3275,beta1.012,ratio2.113,sat.089,E_cl=8+44=52.
Multiplicity again inflates identity orbits; next focus nonconstant Mealy
transitions/redundant kernel designs on C11 group-level candidate.

## Nonconstant 2-state Mealy search (2026-12-16)
h trivial sections, m sections to itself on subset S of 22 letters.
M-invariant S: level2 orders 11264/22528 and m^2=id all levels (finite
heuristic true); non-M-invariant small S explode >60000 at level2 due
kernel normal closure. No controlled nonfinite E_cl<=16 automaton.
Recorded in counterexample_engineering.md.

## Abstract group seed cloud (2026-12-16)
Script `scripts/abstract_group_seed_cloud.py`; output
`output/abstract_group_seed_cloud.json`; write-up
`docs/abstract_group_seed_cloud.md`.
Enumerated 52 scalar fixed-free affine group seeds
G=F_p^d semidirect C_q (q=3..15, roots of Phi_q factors over F_p).
13 pass stage1 ball-growth thresholds; exactly ONE has E_cl(B8)<=16:
(q,p,d)=(11,2,10): G=F2^10⋊C11, B8=466, beta.768, ratio1.726,
sat.041,E_cl16,H=2.446.
All 13 stage1 seeds have H<class < log17=2.833 (Shannon fails broadly in
this family). E<=16 near misses are saturated or ratio<1.5 (e.g. C9 on
F2^6: E13, ratio1.462, sat.594; C13 on F2^12: E18).
This new group-datum seed cloud isolates C11⋉F2^10 as the unique positive
stage1+E_cl<=16 seed in the cyclic fixed-free family.

## Lifting known good 2-state A3 automata over C11 root (2026-12-16)
Tested 5 stage1 exact A3S2 bases lifted via 4 letter maps and 2 output
assignments onto A=22 faithful C11 root action; all 40 level-2 group orders
exceeded 60000 (kernel explosion). Naive lifting of good datum does not give
controlled extension; need equivariant small-normal-closure kernel design.

## Bit-dependent transition search and transitivity obstruction (2026-12-16)
Exhausted 81 bit-dependent 2-active-state transition configs on A=22:
75 explode >30000 at level2; 6 small cases are all bit-constant/reduce to
constant sections. Transitivity obstruction: letter-dependent section
tuples spread under diagonal G-action over all 22 coordinates; without
central/diagonal cancellation normal closure explodes (G has trivial
center). Controlled cases are constant/diagonal and fail either finite
heuristic or E_cl<=16. Engineering limitation sharpened; recorded in
counterexample_engineering.md.

## Lemma 17 (finite collapse criterion, 2026-12-16)
Let A be the input alphabet, S the state set, P=<sigma_s:s in S> <= S_A
the root output group, and G_m the level-m group generated by the states.
Let pi_2:G_2 -> P be the root action map, K_2=ker(pi_2). If K_2=1, then
G_m is isomorphic to P for every m>=2 (in particular every level has the
same order |P|; the finite heuristic is true).
Proof. Write J_m=ker(G_m -> G_{m-1}) for the projection kernel (elements
acting trivially on the first m-1 levels). For w in J_m, its first-level
sections w_a (a in A) act trivially on the first m-2 levels of the
corresponding subtree, so as elements of G_{m-1} they lie in the root
kernel ker(G_{m-1}->P). Inductively assume G_{m-1}≅P via root action.
Then ker(G_{m-1}->P)=1, so every section w_a=1 in G_{m-1}; combined with
trivial root action, w=1 in G_m. Hence J_m=1 and G_m≅G_{m-1}≅P. Base
m=2 is the hypothesis K_2=1. QED.
Consequences:
- Any genuinely non-finite Mealy automaton with faithful root action must
  have K_2 != 1 already at level 2.
- For the exceptional abstract seed G=C11⋉F2^10, any faithful root action
  realizing G at level 1 and having non-finite level growth must have a
  nontrivial level-2 kernel; the kernel cannot be hidden until higher
  levels.
This lemma is integrated into docs/full_proof_architecture.md as the
Mealy-level collapse rung.

## Full proof architecture synthesis (2026-12-16)
Wrote docs/full_proof_architecture.md organizing:
Layer 1: universal conjugacy-class inequalities Lemmas 1-15.
Layer 2: Mealy constraints: Lemma 16 (root prime recursion), Lemma 17
(finite collapse), transitivity normal-closure obstruction.
Layer 3: closure paths: (A) global relative-entropy/orbit lower bound;
(B) structural elimination of small-class monolithic affine survivors;
(C) explicit finite-state counterexample.
The document records the current bridge: all tested stage-1 exact cores
pass; the unique abstract seed C11⋉F2^10 has E_cl(B8)=16 but no
controlled non-finite Mealy realization found. The missing lemma is a
Mealy-realization/entropy inequality or a relator-delayed kernel
construction.

## Lemma 18 (root-image ball reduction, 2026-12-16)
Let G_m be the level-m group generated by state generators s, P the root
output group generated by sigma_s, and pi_m:G_m->P the root map. Then for
every R>=0, pi_m(B_R(G_m)) = B_R(P) (with word metric over the state
generators and their inverses). Consequently, by Lemma 1,
  E_cl^P(B_R(P)) <= E_cl^{G_m}(B_R(G_m)).
In particular any counterexample with E_cl(B_R(G_m))<=16 forces its root
permutation group P itself to be class-poor on B_R(P). Together with
Lemma 16, both the prime set and the radius-R class-poorness of a
counterexample are inherited by the root permutation group.

## Lemma 19 (kernel-ball excess, 2026-12-16)
Keep the notation of Lemma 18. If B_R(G_m) contains a nonidentity element
of K=ker(pi_m), then
  E_cl^{G_m}(B_R(G_m)) >= E_cl^P(B_R(P)) + 1.
Proof. The quotient map pi_m sends each G_m-conjugacy class meeting
B_R(G_m) into a single P-conjugacy class, and every P-class meeting
B_R(P) has a preimage class. The P-class of the identity is {1}; a
nonidentity element k in B_R(G_m)∩K lies in a G_m-class distinct from
{1} and also maps to the identity class. Thus at least two G_m-classes
lie over the identity P-class, plus at least one over every other
P-class. QED.

### Corollary 19.1 (relator-delayed realization criterion)
Suppose pi_3:G_3->P is the root map and E_cl^P(B_8(P))=16. Any Mealy
realization with E_cl^{G_3}(B_8)<=16 must satisfy
  B_8(G_3) ∩ ker(pi_3) = {1}.
Equivalently, every group-word of length<=8 in the state generators and
their inverses that equals the identity in P must lift to the identity in
G_3. Since Lemma 17 forces K_2!=1 for any non-finite realization, the
shortest nontrivial kernel word must have length >=9: the kernel must be
strictly relator-delayed beyond radius 8. For the degree-22 faithful
C11⋉F2^10 root action, the shortest relations m^2 (length 2) and the
commutator [m,m^h] (symmetric length 8) must therefore lift trivially,
while a longer relation (e.g. h^11, length 11) may carry the kernel.
This turns the bridge into a concrete short-relator lifting constraint.

## Lemma 20 (two-state involution rigidity / finite stabilization, 2026-12-16)
Consider the faithful degree-22 root action of P=C11⋉F2^10 generated by
h (root 11-cycle) and m (even pair-flip of order 2). Let the Mealy state
set be {I,H,M} with root outputs 1,sigma_h,sigma_m, all sections of H
equal to I (H is root-only), and sections of M taking values in {I,H,M}.
If the word M^2 (a root relator of length 2) lifts to the identity in G_3,
then:
 (i) every M-section lies in {I,M} and is constant on each sigma_m-orbit
     of letters;
 (ii) M^2=1 at every level;
 (iii) the level groups G_m for m>=2 are all isomorphic to the same
     subgroup of C2^A semidirect P generated by (sigma_h,0) and
     (sigma_m,f), where f is the 0/1 vector of M-sections.
Hence |G_2|=|G_3|=... (the word-level order stabilizes at level 2; the
finite heuristic is true), so this template cannot produce a genuinely
non-finite relator-delayed counterexample.
Proof. For a in A, the first-level section of M^2 at a is
delta_m(sigma_m(a)) delta_m(a) as an element of P. With
delta_m(a) in {I,H,M}, this product is the identity in P only for I*I or
M*M (H has order 11 and neither H^2 nor H^{-1} is among {I,H,M}).
Thus delta_m values are I/M and are sigma_m-invariant. Induction on depth
gives M^2=1 at all levels. Every element of G_m (m>=2) has root in P and
sections at first level that are products of I and the involution M_{m-1},
hence a vector in C2^A; multiplication is vector addition twisted by the
root permutation of P, and the two generators are always
(sigma_h,0),(sigma_m,f) with the same f. Thus G_m embeds as the same
subgroup L of C2^A semidirect P for every m>=2. QED.
Corollary: if M^2 does not lift trivially in G_3, it is a nonidentity
kernel element of word length 2 in B_8, so Lemma 19 gives
E_cl^{G_3}(B_8)>=E_cl^P(B_8)+1=17. Therefore every automaton of this
template either fails E_cl<=16 already via M^2 or has finite-stabilizing
level orders and fails the non-finite stage-1 condition. (This assumes
the minimal section alphabet {I,H,M}; allowing nonconstant H-sections or
additional states such as H^{-1} remains the relator-delayed case.)
Remark: sigma_m-invariant non-pair-union f can still generate a large
finite subgroup L (order >60000 at level 2), but its level orders
stabilize at level 2 by the same embedding argument; earlier "explode"
observations at level 2 are finite order growth, not non-finite level
growth.

## Lemma 21 and relator-delayed candidate obstruction (2026-12-16)
Engineering the relator-delayed escape of Corollary 19.1 produced explicit
Mealy automata over the degree-22 faithful C11 root action: states
{I,H,M}, M sections M everywhere (M a global involution), H sections H on
a pair subset T and I elsewhere. For pair subsets T, the length-2 and
length-8 root relators lift trivially on depth 3, while T proper gives
non-finite level growth. For T={0}, B8 sizes are
4,10,22,44,84,155,278,490 (beta .774, ratio1.763), only 6 depth-3
cycle types, 16 root P-classes, and the P-base recursive wreath invariant
gives no split. Nevertheless:
Lemma 21 (abelianization quotient invariant). If pi:G_m -> G_k is a
group homomorphism (e.g. level projection) and chi:G_k^ab -> A a
homomorphism, then chi composed with pi is constant on conjugacy classes
of G_m. Thus each distinct value on B_R of (root P-class, chi(pi(x)))
forces a distinct G_m-conjugacy class.
Certificate for T={0}: GAP gives G_2^ab=C_121. M has order 2, so its
image in C_121 is trivial; H maps to a generator of order 121. On B8,
(root P-class, H-exponent mod 121) takes 22 distinct values (the j=3..8
classes each split into two residues mod 121). Therefore
E_cl^{G_3}(B8) >= 22 > 16, so this candidate fails. Non-finite level
growth is certified by H^121=1 at level 2 but H^121!=1 at level 3,
so |G_3|>|G_2|.
Audit script `scripts/relator_delayed_C11_pairT0_audit.py`, output
`output/relator_delayed_C11_pairT0_audit.json`. The relator-delayed route
must additionally kill the kernel contribution in G_2^ab; short-relator
delay alone does not suffice.

## Structured root-template audit: dihedral D11 and S4 (2026-12-16)
Applied the same self-similar section template to non-C11 root actions:
(a) Dihedral D11 on A=11, states {I,R,S}, R root 11-cycle, S root
reflection root-only, R sections R on subset T and I elsewhere. For T
empty or full, ball growth fails the ratio/stage threshold. For every
tested nonempty proper T, B8 sizes are
4,10,22,46,94,190,375,731 (beta .824, last ratio 1.949, stage-1 ball
growth passes). Root D11 has 7 conjugacy classes hit, but the lower bound
from (root P-class, depth-3 cycle type) ranges 17..21 in the sampled
T's, already >16 before any abelianization refinement; all sampled
progressions fail the exact class budget.
(b) S4 on A=4, states {I,A,B}, A root 4-cycle, B root transposition
root-only, A sections A on subset T. Proper nonempty T gives B8=415/416
(beta .754, ratio1.59) and P-class/cycle-type lower bound 23..30; full
T gives B8=92 with ratio1.057 (stage-1 fail).
This is evidence for a partial-self-section class-splitting dichotomy:
concentrating self-sections on a proper support creates branching and
kernel collisions, but the resulting depth-3 cycle types / abelian lifts
split the small root conjugacy classes beyond the 16-class budget; only
full-support diagonal sections keep classes low and then level growth
collapses or stays finite. Not yet a universal lemma; recorded as an
engineering obstruction and proof-side heuristic.
Literature check (2025-2026): Bondarenko word-problem/growth (J Algebra
677, 2025); Bishop-Schesler unsolvable conjugacy branch group (IMRN
2026); Russyev almost-decidable finiteness (TCS 1052, 2025); no
ball-indexed conjugacy-class inequality matching this setting found.

## C9 near-miss seed realization attempt (2026-12-16)
The abstract seed cloud has a near-miss G = F2^6 semidirect C9 (order576,
faithful degree18 via 9 pairs; translation mask w=0b1001 in the degree-6
irreducible even-flip submodule): B8=342, beta.729, ratio1.462, E_cl=13.
Built the faithful degree-18 Mealy template: states {I,H,M}, M sections
M everywhere (global involution), H sections H on pair0 and I elsewhere.
All nonempty proper pair supports gave B8=490 (sizes
4,10,22,44,84,155,278,490; beta.774, ratio1.763; ker8=0), passing
stage-1 ball growth with root P classes hit13 and depth3 cycle-type lower
bound only14 (one M-orbit split into two cycle types). However GAP gives
G2^ab = C81; M has order2 (maps trivially) and H maps to a generator, so
(root P-class, H-exponent mod81) takes 21 distinct values on B8. Hence
E_cl^{G3}(B8) >= 21 > 16. Non-finite level growth is certified by
H^81=1 at level2 but nontrivial at level3. Audit script:
`scripts/relator_delayed_C9_degree18_audit.py`; output:
`output/relator_delayed_C9_degree18_audit.json`.
This confirms the abelianization obstruction is not special to C11: a
delayed power relation H^q (q>8) produces a C_{q^2} abelianization factor
unless its lift becomes a commutator.

## Random A=4, S=3 structured Mealy search (2026-12-16)
3000 biased random tables over A=4, S=3 (state self-sections, identity
sections, random permutations in S4) found 126 stage1-ball-like
candidates, 23 with <=16 distinct depth-3 cycle types. Exact
ball-intersecting conjugacy-class counts were computed by conjugation-
orbit BFS in G3 for representatives (group orders 1024..39366). All
tested had E_cl(B8) in 24..61 (examples: T68=27, T282=38, T460=61,
T474=55, T1951=56, T2796=24, T2900=24, T2950=61). Thus even in small
alphabet A=4, stage-1 ball growth plus low cycle-type count is far from
enough: same-cycle-type elements split into many G3-conjugacy classes.
This does not contradict the target (they fail E_cl<=16), and reinforces
that a proof based only on cycle-type/entropy lower bounds is insufficient
without controlling exact class splitting.

## Small affine root P=C7⋊C3 degree-7 search (2026-12-16)
Constructed the faithful degree-7 action of P=AGL(1,7) (order21):
H:x->2x (order3), M:x->x+1 (order7). Root P has E_cl(B8)=5 (whole
group21 saturated), leaving class budget room. Scanning binary
self-section patterns over states {I,H,M}: the best stage-1 ball-growth
case was M root-only (sections I), H sections H only at letter0 (or on
letters1..6): B8 sizes 5,15,41,105,265,617,1355,2729, beta~.991,
ratio2.014, P-class+cycle-type lower bound 14 or16. However exact level
orders are 21,15309,15309,15309 (levels stabilize at level2, finite
heuristic true), and exact ball-conjugacy orbit computation gives
E_cl(B8)=33 >16. Random scans with mixed H sections mostly exceeded the
5000 ball cap; no nonfinite low-class candidate emerged. This confirms
that stage-1 ball statistics plus low cycle-type bound can occur in
finite/saturated-in-level groups and still fail exact class budget.

## Lemma-by-lemma audit and finite-core reduction (2026-12-16)
A full statement/proof audit of Lemmas 1-21 is recorded in
`docs/lemma_audit_2026-12-16.md`. No invalidating error was found in the
core inequalities; six statements were corrected/qualified in this log:
- Lemma 2 assumes 1 in B (automatic for word balls);
- Lemma 6 arithmetic: s<1/2 and |B8|>=122 gives |G|>=245, not 243;
- Lemma 8 RHS is the push-forward collision `P2^{push,pi}` with preimage
  weights, not uniform collision on the image set;
- Lemma 9 raw per-coset sum is invalid (double counting); use the Q-class
  c_D-sum `E_cl >= sum_D |B_D|/(c_D rho_D)`;
- Lemma 11 translation subgroup is `T_h=im(phi(h^{-1})-1)`, not +1 in odd
  characteristic (p2 unaffected; p3 scripts already used minus);
- Lemma 14 statistics depend on the actual reduced set of level-m
  generator permutations, not on the numerical count g_m alone.

Finite-core reduction proposition:
Fix depth D and alphabet size A. Let `phi_D(s) in Sym(A^D)` be the depth-D
action of state s and define the D-core as the subset
`{phi_D(s) : s in S, phi_D(s) != 1}`. Every statistic computed from
`G_D`, the symmetric word ball `B_R(G_D)`, cycle-type distribution,
`K(G_D)`, and `E_cl(B_R)` depends only on this D-core. There are at most
`2^{|Sym(A^D)|}=2^{(A^D)!}` D-cores for fixed A,D. For bounded alphabet
and state set `A<=A0, S<=S0`, the number of labelled invertible Mealy
tables is finite, explicitly
`sum_{A<=A0,S<=S0} (A! S^A)^S`.
However across unbounded A or S, raw tables are infinite and no finite
raw-automaton theorem is possible: padding by trivial states (identity
root output, self-loops) or fixed alphabet letters with trivial sections
leaves the D-core and all level-D statistics unchanged. Even ignoring
trivial padding, unbounded A gives infinitely many different D-cores
because Sym(A^D) grows with A. Therefore a global finiteness statement for
the unproven categories requires an a priori bound on the effective
alphabet size A and effective generator count g_D (a small-state/alphabet
dichotomy), or a reduction theorem decomposing a minimal counterexample
to such a bounded core. No such bound is proved yet; the current data
support g_3<=4 but do not establish it universally.

## Large state/alphabet attack: short-relation tariff (2026-12-16)
A concrete way to make large effective state count/alphabet costly:
Let E_P=E_cl^P(B_R(P)) and let k be the number of distinct G_m-conjugacy
classes of nonidentity kernel elements meeting B_R(G_m). Then
  E_cl^{G_m}(B_R) >= E_P + k
(each nontrivial kernel class over the identity P-class adds one class
beyond the single identity class; Lemma 19 is the k=1 case). Hence
  k <= 16 - E_P
for any E_cl(B_R)<=16 candidate. In particular, if E_P=16, k=0:
(i) no state with trivial root output is allowed;
(ii) distinct effective level-m generator states must have distinct root
outputs (otherwise st^{-1} is a length-2 nontrivial kernel element);
(iii) every root relation word of length<=R lifts to identity, so pi_m is
injective on B_{R/2}: two words of length<=4 with the same root output
represent the same element of G_m.
This is a quantitative short-relation tariff: any extra effective
generator, duplicate root image, or alphabet/orbit multiplicity that
manufactures more than 16-E_P short kernel classes is automatically
eliminated. For general E_P<16, only a bounded number of short kernel
classes can be hidden; large generator/support families must be
conjugate within those classes or merge via alphabet/orbit compression.
Combined with Lemma 14 (effective generator set) and an alphabet
compression lemma for identical transition columns/root orbits, this is
the intended route to explicit bounds on effective A and g_3.

## Alphabet-bound refutation and refined large-orbit family test (2026-12-16)
A naive bound `A <= A(E_P)` from E_cl^P(B8)<=16 alone is FALSE:
the dihedral groups D_m (m odd, m>16) in their faithful degree-m action
with generators r (rotation) and s (reflection) have
E_cl^{D_m}(B8)=10 independent of m (9 rotation classes + one reflection
class), while A=m is unbounded. Cyclic C_m is borderline: one-generator
symmetric ball has 17 elements/classes for m>=17, so it is excluded by
E_cl(B8)<=16 unless saturated; large-degree obstruction specifically
requires conjugate collapse as in dihedral groups.

Tested the same partial-self-section template on D_m for m=13,17,19:
states {I,R,S}, S root-only, R sections R on subset T and I elsewhere.
- T empty: B8=|B8(P)|=26,32,32, stage-1 fails ratio.
- T full: B8=194 (m=13),202 (m>16), beta~.66, ratio1.31-1.35, fails.
- every nonempty proper T tested: B8=731, beta .824, ratio1.949, but
  the (root P-class, depth-3 cycle type) lower bound grows with root
  degree and is already 17..22 for D13 (Pclasses8), 21..25 for D17
  (Pclasses10), 22..25 for D19 (Pclasses10). Thus the large-dihedral
  family does not survive; cycle-type splitting grows with the number
  of rotation classes hit.
Refined target statement (conjectural):
For fixed R=8 and budget K=16, any class-poor Mealy candidate must have:
(i) effective generator count g_3 bounded (data: g_3<=4);
(ii) either effective alphabet A bounded, OR its root action lies in a
sparse large-orbit family with conjugate generator collapse (cyclic/
dihedral/affine rank-one/large-degree monomial type), in which case
lift cycle types or the short-relation tariff split classes to >=17
unless level growth stabilizes finitely.
So alphabet boundedness is not a standalone lemma; it must be paired
with a classification/cost theorem for large-orbit root families.

## Nonabelian fixed-point-free Q=SL(2,3) seed test (2026-12-16)
Constructed the binary tetrahedral group Q=SL(2,3) in GL(2,F_49) acting
faithfully and fixed-point-free on F_7^4, plus one translation state.
Ball sizes grow to B8=17728; identity-coset part has 480 nonzero vectors
meeting 38 distinct nonzero Q-orbits. Identity-coset classes alone give
E_cl(B8)>=39>16. So fixed-point-free nonabelian Q with a single
translation generator still fails via identity-coset orbit proliferation.
A5 degree-5 partial-self-section scans likewise gave either >1200 ball
explosion or ratio1.0 stage failure.

## State/alphabet bound refinements (2026-12-16)
Two naive bounds fail already at the abstract root-group level:
1. `A <= f(E_P)` is false: large dihedral D_m has E_cl(B8)=10 with A=m
   unbounded.
2. `g <= f(E_P)` for the number of distinct root generators is also false:
   S4 has only 5 conjugacy classes and any generating subset has diameter
   small enough that B8=S4, so E_cl(B8)=5 even with a generating set
   containing up to many distinct elements of S4. Thus a bound on
   effective state count cannot come from the root class budget alone.
In the dihedral generator-set test (m=1009, reflection generators
s r^{a_i}), clustered sets a_i=0..g-1 gave:
g=2: E=6; g=3: E=10; g=4: E=14; g=5: E=18; g=6: E=22; spread sets
increase E much faster. Exhaustive choices of g distinct indices in
{0,...,9} for m=1009 give minima:
g=4: E=14 (ball47, indices0..3);
g=5: E=18 (ball62, indices0..4);
g=6: E=22 (ball77, indices0..5).
So E_P<=16 permits effective root generator count up to 4 in this
family, matching the empirical g_3<=4 ceiling for stage-1 survivors. This supports g_3<=4 as a threshold, but the proof
must use the Mealy lift/short-relation tariff rather than E_P alone:
states with distinct root outputs over a small saturated root group
(S4) are allowed at root level; their deeper sections must still avoid
creating more than 16-E_P short kernel/class splits.

## C5 degree-10 candidate audit (2026-12-16)
Faithfully realized the near-miss seed F2^4⋊C5 on 10 letters (5 pairs,
translation mask 0b00011) and tested states {I,H,M} with M sections M
everywhere and H sections H on pair0. Proper pair-support patterns give
B8=490 (beta.774, ratio1.763), root P classes8, depth3 cycle-type bound
13-14, and 4 nontrivial kernel elements in B8 (within the 8-class
budget). Single-letter supports give B8=544/731/766. But GAP gives
G2^ab=C25, M maps trivially, H generates, and (root P-class, H-exp
mod25) takes 26 values on B8. Hence E_cl(B8)>=26>16; candidate fails.
Audit script `scripts/relator_delayed_C5_degree10_audit.py`, output
`output/relator_delayed_C5_degree10_audit.json`. This is another
confirmation of the q^2 abelianization split for delayed power H^q even
when the root class budget E_P=8 has room 8 for short kernel classes.

### Exact structure of the C5 automaton (2026-12-16)
Further analysis shows this automaton is lamplighter-type, not a
subexponential-growth candidate. Exact level orders:
  |G1|=80=2^4*5, |G2|=419430400=2^24*5^2,
  |G3|=2^124*5^3.
GAP: G2 derived subgroup is elementary abelian of order2^24, index25.
At level3, the 125 conjugates H^i M H^-i (i=0..124) are pairwise
commuting involutions, their product is identity, and their F2-rank is
124; so G3≅C2^124 semidirect C125. H has order5^n at level n; M
order2. Mechanistically, H acts only on pair-index digits (5-adic
odometer order5^n), while M and all its H-conjugates flip bits and leave
pair-index digits unchanged; hence they commute exponent2. Level n is
the even-weight lamplighter quotient C2^{5^n-1} semidirect C_{5^n}; the
infinite group is even-weight lamplighter-type (quasi C2 wr Z), which has
exponential word growth. It fails the class-poor finite window already at
E_cl(B8)>=26 and is not a subexponential candidate.

### Exponential conjugacy-class growth (not just word growth)
The conjugates c_i=H^i M H^{-i} (i in Z) are commuting involutions with
finite-support independence: for any finite nonempty subset S of Z,
choose n with 5^n>|S| and reduce indices modulo 5^n; in G_n the only
relation among the 5^n conjugates is the full product, so a proper subset
product c_S is nontrivial. Thus N=<c_i> is an infinite elementary abelian
normal subgroup, and G=N semidirect <H> with H shifting c_i to c_{i+1}.
For S subset {0,...,r} of even size k<=r, write
  c_S = H^{i1} M H^{i2-i1} M ... M H^{-ik}
(sorted indices i_j), giving word length <= 2r+k <=3r. There are ~2^r
such subsets. Conjugacy inside N is trivial (N abelian) and conjugation
by H only translates S; translation orbits of subsets of length-r
intervals still number ~2^r/(2r), exponential. Hence the word-metric
conjugacy growth of the lamplighter-type group is exponential, not
subexponential. The finite-level total class number is also exponential:
for G_n=C2^{q-1} semidirect C_q, q=5^n, fixed-free action gives
K(G_n)=(q-1)+1+(2^{q-1}-1)/q, of order 2^{q-1}/q, so log K(G_n) is
linear in log|G_n|. Under every relevant notion of class growth this
C5 automaton fails subexponential class growth.

## A4 degree-4 partial-self-section template audit (2026-12-16)
Root A4 on 4 letters (H=(012), R=(01)(23)); R root-only, H self on
subset T. Proper nonempty T gives stage-1 ball growth (B8=504..742,
beta .778-.826, ratio1.60-1.94) and cycle-type/P-class lower bounds
12-14, looking promising; but exact G3 orders are 8748-26244 and exact
ball-conjugacy counts are E_cl(B8)=32..53 (T1=43,T01=53,T013=32).
Confirms exact class splitting far exceeds cycle-type bound in A4 too.

## C5 derived-kernel escape test (2026-12-16)
Following the q^2 abelianization obstruction, tested whether the C5
template could put H^5 into the derived subgroup via M-inversion.
Exhaustive 3^10 level-2 scan of ternary H-section maps (M sections M
everywhere): among 51,240 maps with H^5 nontrivial and H^25=1, none
satisfies M H^5 M = H^{-5}, the direct inversion mechanism that would
force H^5 to vanish modulo commutators. Partial M-section scans and
random mixed searches still gave G2^ab=C25. No derived-kernel escape
found in this template.

## Lemma 23 (derived-kernel / inversion reduction, 2026-12-16)
Statement. Let G be generated by H,M with M^2=1 and H^{q^2}=1 (q odd),
and let w=H^q. If M w M^{-1}=w^{-1}, then [H]^q=1 in G^ab.
Proof. In G^ab the conjugation relation becomes
[M][w][M]^{-1}=[w]^{-1}; since G^ab is abelian this is [w]=[w]^{-1},
so [w]^2=1. Also w^q=H^{q^2}=1, so [w]^q=1. Because q is odd,
gcd(2,q)=1, hence [w]=1. Thus [H]^q=1. Since G is generated by H,M
(with [M]^2=1), G^ab is a quotient of C_q x C_2. QED.
Consequences (audited):
- Cases satisfying the inversion relation escape the specific C_{q^2}
  H-exponent obstruction of Lemma 21; other abelianization invariants
  coming from additional generators would still have to be checked via
  Lemma 21.
- For a delayed kernel word w in ker(pi_m) cap B_R(G_m) with
  length(w)<=R: if w is nontrivial, Lemma 19 applies independently of
  whether w is derived, so w still consumes at least one kernel class in
  the budget k<=16-E_P.
- If w is derived and length(w)>R (e.g. q=9 or 11 with R=8), w itself is
  not in B_R, and being derived means [w]=[H]^q=1 in G^ab, so the
  specific q^2 exponent split is absent. Such derived delayed kernels
  are the genuinely residual escape from the two obstructions (other
  abelianization classes and exact class splitting remain possible). 
Empirical note (not part of the lemma): the C5 exhaustive inversion scan
found no level-2 configuration of that ternary template satisfying
M H^5 M=H^{-5}, so the C_{25} split there cannot be removed by this
specific inversion route.

## Dihedral inversion-template test (2026-12-16)
Tried to realize a derived delayed kernel through the natural dihedral
inversion relation s r s=r^{-1}: root D13, states {I,R,S}, R self on
random supports, S self on random sigma_s-invariant supports (ensuring
S^2 lifts trivially). 80 random patterns: all either exceeded B8 cap900
or failed stage-1 ratio, or had cycle-type/root-class lower bound >18;
no controlled low-class derived-inversion template emerged. Combined
with earlier D11/D13/D17/D19 tests, the naive dihedral self-section
family does not yield a counterexample.

## Two-reflection D13 derived-delay test (2026-12-16)
Tried generating D13 by two reflections x(i)=-i, y(i)=1-i so the long
rotation relation (xy)^13 lies in the derived subgroup. Random binary
self-section supports on both states mostly exceeded B8 cap900. One
stage-1 hit (X root-only, Y self on {0,1,2,8,11,12}) had B8 sizes
4,9,17,30,51,82,128,198 (beta.662, ratio1.547, cycle LB11), but exact
level orders are 26,106496,106496,106496 (levels stabilize at level2,
finite heuristic true). No non-finite derived-delay counterexample.

## A5 ternary section search (2026-12-16)
To test a perfect root quotient (where P^ab trivial and no abelian root
split exists), searched 400 random ternary self-section tables over the
A5 degree-5 action (5-cycle + 3-cycle roots, transitions among I,H,R).
Every table exceeded the B8 cap 1200; no controlled stage-1 candidate
emerged. Perfect-root templates with dense self-sections ball-explode
rapidly.

## Visible-derived-kernel tariff and residual stress examples (2026-12-16)
Let k_ker be the number of distinct Gm-conjugacy classes of nonidentity
kernel elements meeting B_R, and k_der the number of those represented
by elements of K cap Gm'. The Lemma 19 argument gives
  E_cl^{Gm}(B_R) >= E_P + k_ker >= E_P + k_der.
Thus any nontrivial derived kernel element visible in B_R still costs at
least one class; if E_P=16 it immediately forces E_cl>=17. This is the
only general derived-kernel extension available without new hypotheses.

Length>8 derived kernels remain open: they are outside B_R, vanish in
Gm^ab, and neither Lemma 17 nor finite-state recursion currently bounds
the girth. Two stress examples delimit the statement:
1. Abstract D_M with M=mq odd >16 generated by two reflections x,y:
   N=<r^m> lies in G' and quotient D_M/N=D_m; the kernel word r^m has
   length2m>8. Yet two-reflection ball B8 has17 elements and E_cl=6<17,
   showing long derived kernel alone does not force 17 (stage-1 beta
   fails here).
2. Mealy D13 two-reflection candidate A=13, X(i)=-i, Y(i)=1-i,
   X-sections all I, Y-sections Y on {0,1,2,8,11,12} else I:
   level orders 26,106496,106496,106496; B8 sizes
   4,9,17,30,51,82,128,198 (beta.662, ratio1.547); exact E_cl(B8)=13
   <=16! It fails only the non-finite level-growth condition (levels
   stabilize at level2), so the non-finite hypothesis is essential.
No universal exact-class-splitting proof for the residual length>8
derived case is yet obtained; it requires either forcing a short
derived kernel word into B8 or a new conjugacy/centralizer argument
detecting the long word through sections.

## Route 1 concrete progress: C11 central C2 extensions closed (2026-12-16)
Following the agreed expert route, audited the central C2 minimal-kernel
layer for the C11 root P=V⋊C11, V=even-weight F2^11 (dim10), reduction
mod α. A central C2 extension of P is encoded by a C11-invariant
quadratic form q on V (polar b alternating). Linear algebra over F2:
- invariant quadratic forms space dimension 5, matching
  H^2(P,C2)≅(Λ²V)_{C11} dimension5;
- imposing short root relators length<=8: q(e)=0 for m²,
  b(e,αe)=0 and b(e,α^{-1}e)=0 for the length-8 commutators
  leaves dimension3 (7 nonzero forms).
For each of the 7 forms we constructed a C11-invariant bilinear cocycle
B with diagonal q and built the central extension E (order22528)
generated by lifts h,m. Exact B8 generation and conjugacy-orbit BFS gave:
  solutions 1..7: E_cl(B8) = 26,22,24,24,24,24,26 (B8 sizes
  516,470,520,466,516,470,520 respectively; h^11=1 and m²=1 checked).
All 7 central C2 extensions have E_cl(B8)>=22>16. Thus the central C2
stem-kernel layer for C11 is closed; the next layers are noncentral
natural F2 module (dim10) and the odd-order kernel H^11 (derived
delayed), per expert route Steps 2-4.

### Central C2 layer for q=5 and q=9 (same audit)
- q=5: invariant quadratic forms on V=F2^4 have dimension2 (3 nonzero
  forms). All three central extensions (order160) have B8=160 saturated
  (full group) and E_cl=13<=16; they fail stage-1 saturation/finite
  condition, not a counterexample. They also arise without imposing
  short-relator vanishing (short relations lift nontrivially for two
  forms, m2id false), which is allowed by the E_P=8 budget but the full
  group is still saturated.
- q=9: invariant quadratic forms on V=F2^6 (degree6 Φ9 module) have
  dimension3 (7 nonzero forms). Exact central extensions have:
  E_cl=22 for forms 1,2,3,5,7; E_cl=22 for form6; E_cl=21 for form4;
  all >16 (B8 sizes 402,520,524,684 depending form; h^q=1 verified,
  m2 trivial for forms2,4,6).
Thus the entire central C2 stem layer across the budget ladder
q=11,9,5 is closed: q11/q9 exceed 16 in ball classes; q5 falls in a
saturated finite extension of order160.

## Expert A: odd-order derived kernel parity obstruction (2026-12-16)
For cyclic fixed-free seeds P=V⋊C_q (q=5,9,11, faithful degree2q), let
H have root quotient1 and w=H^q in K_2. The root permutation sigma_H has
two orbits O0,O1 of length q. Elements of P preserve each O_epsilon
because translation vectors have even weight (no parity swap). The
C_q-coordinate vector pi_A(w) is constant k_0 on O0 and k_1 on O1 and
is permuted only within each orbit by conjugation. Hence z w z^{-1}=w^{-1}
requires k_0=-k_0, k_1=-k_1 mod q; q odd forces k_0=k_1=0.
Corollary: if M w M^{-1}=w^{-1} and w!=1, then pi_A(w)=0, all coordinate
sections lie in V, so w^2=1; if also H^{q^2}=1 then w^q=1 and odd q
gives w=1. Thus direct inversion cannot put a nonzero q-primary H^q in
G_m'; remaining cases drop to the 2-primary C2/natural module layers.
Gap noted: need to verify the q-primary K_2 relation module is normally
generated by lifts of h^q (including length>8 2-primary relator sections
for q=9 and extra states), and check arbitrary root generators with
nonzero translation component. Dihedral asymmetric defect spike remains
separate.

## Expert B: noncentral natural-module q=11 abstract candidate (2026-12-16)
For P=V⋊C11, K=natural F2^10 module (isomorphic to V as C11-module,
V acting trivially on K), work over F1024=F2[x]/(x^10+...+1), zeta=x,
translation generator m=1. C11-equivariant F2-bilinear cocycles
B(u,v)=sum a_t u^{2^i} v^{2^j} with 2^i+2^j≡1 mod11:
- invariant bilinear maps dim90, coboundaries40, H^2(P,K) dim50;
- short relators B(1,1)=0 (m^2) and B(1,zeta)+B(zeta,1)=0 (length-8
  commutator) leave 70 bilinear maps, hence 30 nonzero H^2 classes.
- q=9: invariant dim18, H^2 dim12, delay equations leave only the
  6-dim coboundary space (all delay-valid classes split).
- q=5: invariant dim12, H^2 dim8, delay leaves only the 4-dim
  coboundary space.
Explicit q=11 candidate: 9 terms with exponent pairs
(1,5),(2,3),(3,2),(4,7),(5,1),(6,8),(7,4),(8,6),(9,9) and hex
coefficients [0x140,0x2e2,0x388,0x04c,0x28a,0x086,0x0c9,0x145,0x3e6].
These satisfy B(1,1)=0 and the commutator equation; alternating part
B(1,zeta^2)+B(zeta^2,1)=0x1fa nonzero and spans K. Independent check:
extension E of order 2^20*11 has B8 sizes
4,10,22,44,84,156,286,520 (beta .7817, ratio1.818, saturation |B8|/|E|
4.5e-5), B8 cap ker(E→P)={1}, root projection hits 10 nonzero
j-classes + 6 identity-coset C11-orbits = 16 classes. Conjugacy analysis
mod W_v=<B(v,w)+B(v,w)^T> collapses every fiber over nonzero j to one
E-class and every hit identity-coset orbit to one coset mod W_v, giving
exact E_cl^E(B8)=16. This is a genuine non-split noncentral abstract
extension (K_{C11}=0 so K⊂E') passing the local window. It is NOT yet
Mealy-realized; next required test is realization of this cocycle B by
state sections inside G_2≤P^22⋊P and then non-finite level-3 growth.

## Lemma 24 (orbit-parity obstruction, audited 2026-12-16)
Let q be odd, P=V⋊C_q acting faithfully on 2q letters (pairs i,b),
with V contained in even-weight bit flips. Let H be a state whose root
permutation has rotation part of order q and no quotient triviality:
sigma_H has two q-cycles O_0,O_1 of the form b=f(i)+epsilon. Let
w=H^q in K_2=ker(G_2->P) and let pi:P->C_q be the cyclic quotient.
Then:
(i) elements of P preserve each of O_0,O_1 (an element with rotation d
and even-weight translation u changes graph parity by parity(u)=0);
(ii) the C_q-coordinate vector pi_A(w) is constant on each orbit,
with values k_0,k_1 in C_q;
(iii) conjugation by any z in G_2 permutes coordinates within each
O_epsilon and preserves pi of sections (inner conjugation in P is
trivial on C_q); hence z w z^{-1}=w^{-1} implies
k_0=-k_0, k_1=-k_1 in C_q;
(iv) q odd therefore k_0=k_1=0. If M w M^{-1}=w^{-1} and w!=1, all
sections of w lie in V, so w^2=1; if also H^{q^2}=1 then w^q=1 and
gcd(2,q)=1 forces w=1.
Audit caveat: the proof uses that sigma_H has full order q (rotation
part a generator; standard C_q seed generators satisfy this). If a
state has quotient image of order a proper divisor of q (possible for
composite q=9), its root permutation has shorter cycles and needs a
separate orbit analysis. The remaining gap for using this to close
q=9 is to verify the q-primary relation module of K_2 is normally
generated by w (no extra length>8 2-primary relator sections).

## Mealy realization of the q=11 natural-module extension (2026-12-16)
Expert B solved the level-2 linear delay equations for pure-V sections
(transitions among I,M; roots h,m). The relevant pure-V section space
has dimension33; generic solutions have relator C11-character F-rank1,
giving kernel K of dimension10, realizable as the order2^20*11
extension E with E_cl(B8)=16. Explicit 3-state table:
states I,H,M (indices 0,1,2); A=22 letters 2*i+b.
  H transitions to M on A_H={0,2,3,6,11,13,14,15,16,18}, else I;
  M transitions to M on A_M={7,8,9,10,12,13,15,16,17,18}, else I.
Independent check gives B8 sizes 4,10,22,44,84,156,286,520 and
B8 cap ker={1}. GAP gives |G2|=11,534,336 exactly.
However GAP gives |G3|=11,534,336=|G2|: the levels stabilize at level2.
All tested random pure-V rank-1 solutions and sparse solutions likewise
have G3=G2. Structurally H is root-only and M-sections lie in V; the
kernel K is generated by one commutator and its 11 H-conjugates, and at
level3 all level2 defining relations already hold, so E is a quotient
of G3 and level projection forces equality. Thus the pure-V two-state
family gives a genuine stage-1 ball-growth, E_cl(B8)=16 Mealy
candidate but fails only the required non-finite level-growth condition.
Remaining escapes: H-sections with C11-components (sections H/H^{-1})
and/or extra root-identity states, subject to short M², length-8
commutator, and class budget16 constraints.

## Single H-component perturbations of q11 realization (2026-12-16)
All 22 single-letter changes of an H-section from M/I to H (state1)
around the explicit q11 pure-V table were scanned for B8:
- letters 2..21 give (mostly) B8=544, ker0; sample a=2 has root
  classes16 and depth3 cycle-type/root lower bound 28>16.
- letters 0,1 give B8=766, ker4; sample a=0 has LB=37>16.
No single H-component perturbation survives the class budget by the
cycle-type bound; multiple H-sections or extra root-identity states
remain the untested escape.

## Pair H-sections and root-identity-state exclusion (2026-12-16)
All 231 pairs of H-self transition letters around the q11 pure-V table:
191 give B8=544 ker0, 40 (exactly one of letters0,1) give B8=766 ker4;
none gives B8<=520 with ker0, and representatives have cycle/root bound
28/37>16. Extra root-identity states are impossible for E_P=16: a
nonidentity root-trivial state is a length-1 kernel element in B8, so
Lemma19 forces E_cl>=17; if its level3 action is trivial it is a
redundant generator.

## Lemma 25 (section-subgroup stabilization criterion, 2026-12-17)
Let `S` be the active finite state set, `A` the alphabet, and
`G_n = <phi_n(s) : s in S>`. Let `T = {s|_a : s in S, a in A}` be the
set of state names that occur as first-level sections (the identity is
allowed in `T`; the subgroup below is unchanged). Define
`L_2 = <phi_2(t) : t in T> <= G_2` and
`J_2 = ker(G_2 -> G_1) = ker(G_2 -> P)` (the root-action kernel).
Then:
(i) For every `n >= 2`, every first-level section of every element of
`G_n` lies in `L_{n-1} = <phi_{n-1}(t) : t in T> <= G_{n-1}`.
Indeed this holds for state generators by definition, passes to
inverses via `(s^{-1})|_a = (s|_{sigma_s^{-1}(a)})^{-1}`, and passes to
products via the section multiplication law
`(uv)|_a = u|_{v(a)} v|_a`.
(ii) **Stabilization criterion.** If `L_2 cap J_2 = {1}`, then the level
projection kernels `J_n = ker(G_n -> G_{n-1})` are trivial for every
`n >= 3`; hence `G_n ≅ G_2` for all `n >= 2` and the automaton group is
finite (levels stabilize at level 2).
Proof. Let `g in J_3 = ker(G_3 -> G_2)`. Its root action is trivial and
each first-level section `g_a in G_2` acts trivially on depth 1, so
`g_a in J_2`; by (i) also `g_a in L_2`. Hence `g_a in L_2 cap J_2 =
{1}` for every letter `a`, and with trivial root action `g = 1` in
`G_3`. Thus `J_3 = 1` and `G_3 ≅ G_2`. For `n >= 4`, every element of
`J_n` has sections in `J_{n-1}`, so `J_{n-1} = 1` implies `J_n = 1` by
induction. QED.

This criterion is a bottom-up companion to Lemma 17: it replaces
`K_2 = 1` by the smaller condition that the **section-state subgroup**
`L_2` intersects the root kernel trivially.

### Corollary 25.1 (involutive-section / pure-V collapse)
Suppose all transition sections of all states lie in `{1, T}` for a
single state `T` whose root permutation `tau` has order 2 (thus
`T_1^2 = 1`).
- If `T_2^2 = 1` in `G_2` (the word `T^2`, length 2, lifts trivially at
  depth 2), then `L_2 = {1, T_2} ≅ C_2` maps injectively to `<tau>` via
  the root map (since `tau` has order 2 and is nontrivial), so
  `L_2 cap J_2 = {1}`; Lemma 25 gives `G_n ≅ G_2` for all `n >= 2`
  (finite stabilization at level 2).
- If `T_2^2 != 1`, then the word `T^2` of length 2 is a nonidentity
  element of `ker(G_2 -> P) cap B_2`, so Lemma 19 at level `G_2` gives
  `E_cl^{G_2}(B_8) >= E_P(B_8) + 1` (and the same via level 3). In
  particular if `E_P(B_8) = 16`, then `E_cl >= 17`.
Thus in the tight case `E_P=16`, every pure-V transition family (all
transition entries in `{I, M}` with `sigma_M` an involution) is
analytically excluded as a non-finite `E_cl <= 16` candidate: either it
is level-2 stabilizing or it pays a length-2 kernel class, forcing
`E_cl >= E_P+1 = 17`. If `E_P < 16`, the second alternative only gives
the tariff `E_cl >= E_P+1`, not an automatic exclusion; the family is
closed only when combined with the remaining budget/quotient bounds.
For the explicit q11 pure-V table (`A_H`, `A_M` from the previous
section), the verified fact `B_8 cap ker={1}` forces `M^2 = 1` at depth
2 (otherwise the length-2 word `M^2` would be a nontrivial kernel
element in `B_2`), and Lemma 25 then gives level-2 stabilization,
matching `G_3=G_2`.

### Corollary 25.2 (section-state relator delay)
Assume `E_cl^{G_3}(B_8) <= E_P(B_8) + b` with `b = 16 - E_P` (in
particular the tight budget `b = 0` when `E_P = 16`). If a nonidentity
`w in L_2 cap J_2` is represented by a word in `T ∪ T^{-1}` of length
`l <= 8`, then that word represents a nonidentity kernel element of
`ker(G_3 -> P) cap B_l`, so Lemma 19 forces at least one additional
`G_3`-class in `B_8` beyond the `E_P` root classes. Consequently a
class-tight candidate (`E_cl^{G_3}(B_8) = E_P = 16`) must have
`L_2 cap J_2 = {1}` on all section-state words of length `<= 8`; any
nontrivial element of `L_2 cap J_2` must require a section-state word of
length `>= 9`. If moreover the kernel of `F(T) -> P` (the relators of
the section-state generating set `T`) is **normally generated** by words
of length `<= 8`, then all their images in `L_2` built from short
relators vanish in the class-tight case, so `L_2 cap J_2 = {1}` and the
levels stabilize by Lemma 25. (Merely having a presentation with short
defining relators is not enough without the normal-generation
statement.) This extends Corollary 19.1 from root relators in the state
generators to relators among the section states: a non-finite
class-tight candidate must delay a **section-state** kernel relation
past radius 8. In the q11 relator-delayed `T={0}` candidate,
`L_2 = <H_2,M_2>` has `H_2^11 != 1` in `J_2` with section-state word
length 11 > 8, exactly the delayed case not removed by the tariff; its
abelianization splitting is then handled by Lemma 21.

## Lemma 26 (zero-budget word lifting, effective state and alphabet reductions, 2026-12-17)
Keep the notation of Lemma 19/25. Let `pi : G_m -> P` be the root map
and suppose `E_cl^{G_m}(B_R) = E_P(B_R)` (no class excess over the
root; in particular the tight budget `R=8`, `E_P=16`). Assume `R` is
even (all applications use `R=8`). Then:
(a) The root map is injective on `B_{R/2}(G_m)`: if two elements
`x,y in B_{R/2}(G_m)` have the same image in `P`, choose words
`u,v` of length `<= R/2` representing them; then `u v^{-1}` is a root
relator of length `<= R`, and if it were nonidentity in `G_m` it would
be a nonidentity element of `ker(pi) cap B_R`, contradicting Lemma 19.
Hence `u=v` in `G_m`, so `x=y` and
`pi : B_{R/2}(G_m) -> B_{R/2}(P)` is a bijection. For `R=8`,
`|B_4(G_m)| = |B_4(P)|` and every root relation of length `<= 8` lifts
to the identity in `G_m` (split an even-length word as `u v^{-1}` with
`|u|,|v|<=R/2`).
(b) **State reduction.** Let `S_eff` be the reduced set of distinct
nonidentity state permutations at depth `m`. Then `pi|_{S_eff}` is
injective and avoids the identity: if `pi(s)=1` for `s in S_eff`, the
word `s` (length 1) is a nonidentity kernel element in `B_R`, impossible;
if `pi(s)=pi(t)` for distinct `s,t in S_eff`, the word `st^{-1}`
(length 2) is a nonidentity kernel element in `B_R`. Thus under the
tight budget `g_m = |S_eff|` equals the number of distinct nontrivial
root outputs and `S_eff` embeds into `P\\{1}`. With general budget
`b = 16-E_P`, the set of short kernel elements produced by duplicate-root
or root-identity states in `B_8` can occupy at most `b` distinct
`G_m`-conjugacy classes (an individual word consumes a class only if the
class it represents is new; this is a class count, not a word count).
(c) **Alphabet reduction.** Call a letter `a in A` inert if it is fixed
by every state root permutation `sigma_s` and every transition section
at `a` is the identity. Deleting all inert letters gives a Mealy
automaton with the same level groups `G_n` up to isomorphism.
Proof: let `A'=A\\{a}`; every state root permutation preserves `A'`
because it fixes `a`. Restriction of permutations of `A^n` to the
invariant subset `(A')^n` defines a surjective homomorphism
`G_n -> G_n'` (the restricted states generate `G_n'`). If a word `w` in
the state generators acts trivially on `(A')^n`, then its root
permutation is trivial on `A'` and fixes `a`, hence is trivial on `A`;
by induction on `n`, its sections at letters in `A'` act trivially on
`(A')^{n-1}`, hence are trivial on `A^{n-1}` by the induction
hypothesis, while the section at `a` is a product of identity sections
and is trivial; so `w` acts trivially on `A^n`. The kernel is trivial,
giving `G_n ≅ G_n'`. Thus a minimal counterexample has no inert
letters. Non-inert letters can still be many when the root action is a
sparse large-orbit family (e.g. dihedral `D_m`), so alphabet minimality
alone does not bound `A`; it only removes padding.
(d) **Proved part and heuristic part.** Combining with Lemma 25 gives
the rigorous statement that for a non-finite class-tight automaton,
`L_2 cap J_2` is nontrivial and every nonidentity element of it
requires a section-state word of length `>= 9`. The further sentence
that "adding more effective states or more preimage letters can only
shrink these relation lengths, so high state/alphabet counts are
obstructed unless..." is a **heuristic motivation, not a proved
lemma**: no counting argument is given that extra generators/letters
cannot be absorbed by relations or padding. What is proved is only the
short-relation tariff and the compression statements (b), (c), Lemma
31; a universal numerical bound on `g_3` or effective `A` remains
open. High state count in a saturated small root group such as `S_4`
does not by itself violate the root class budget, and large dihedral
root actions keep root `E_P` bounded while raising `A`. A proof needs
either a bounded-presentation/section-subgroup theorem or a general
class-splitting bound for sparse large-orbit root families.

### Atlas / census check of the section-subgroup criterion (2026-12-17)
Using the 70 stage1-unsaturated exact cores audited in
`output/section_recursion_audit.json` (26 atlas examples + 44 canonical
small census cores; A,S pairs (3,2):51, (4,2):12, (3,4):5, (3,3):1,
(4,3):1):
- all 70 have `order2 > order1` and `order3 > order2` (non-finite level
  growth at the first two steps);
- the section-state subgroup `L_2` equals the whole level-2 group `G_2`
  in 66/70 cases; the remaining four have index 27 or 36 in `G_2`.
  Hence `L_2 cap J_2 = J_2 != 1` in all 66, so Lemma 25's stabilization
  hypothesis fails exactly as it must for genuine growth; the four
  index>1 cases still have a nontrivial section-state kernel.
- all 70 have exact `E_cl(B_8)` in 27..256, far above 16, and are
  certified by the existing orbit/cycle-type/abelianization bounds.
This confirms empirically that non-finite automata must keep a
nontrivial section-state kernel `L_2 cap J_2`, and that the lemma is a
sharp family-sieve criterion rather than an empirical accident. The
pure-V q11 natural-module family is the clean case where
`L_2=<M_2>` is a single involution, so either it injects into the root
group (stabilization) or a length-2 section word lands in `J_2` and
pays the Lemma 19 tariff.

## Further consequences of Lemma 25 (2026-12-17)
- **Corollary 25.3 (finite-image section criterion).** Since
  `L_2 cap J_2` is exactly the kernel of the root projection
  `L_2 -> P`, Lemma 25 says levels stabilize at level 2 whenever the
  depth-2 action of the section-state subgroup `L_2` maps injectively
  (equivalently isomorphically onto its root image) in `P`. This is a
  finite level-2 check for any candidate automaton: all hypotheses and
  the intersection can be computed inside the finite group `G_2`.
  **Audit correction:** the earlier claim that this closes the
  two-reflection D13 finite hit is false. Direct computation of that
  table (`A=13`, `X` root-only, `Y` self-sections on
  `{0,1,2,8,11,12}`) gives `order(Y_2)=4`, `Y_2^2 != 1`, so
  `L_2={1,Y_2,Y_2^2,Y_2^3}` has nontrivial intersection with `J_2`;
  the length-2 kernel word `Y^2` is allowed within the budget
  `E_P(D13)=10<16` and only gives the tariff `E_cl>=11` (the exact
  value is 13). The computed level stabilization `G_3=G_2` in this
  example is not a consequence of Lemma 25's sufficient criterion.
- **Twin fixed-letter alphabet compression.** Suppose two letters
  `a != b` are fixed by every state root permutation and have identical
  transition columns `(s|_a = s|_b for all states s)`. Then forgetting
  the `b`-coordinate at every level (the two subtrees have identical
  action recursively) gives an isomorphism of all level groups `G_n`.
  Thus a minimal counterexample has no twin fixed letters. If the root
  group fixes `f` letters individually, their transition columns must be
  pairwise distinct, so `f <= (|S|+1)^{|S|}` (or `<= (g_m+1)^{g_m}`
  after Lemma 14 reduction). Combined with inert-letter deletion this
  bounds the fixed-letter part of the alphabet by the effective state
  count. Moving letters can still be numerous only through genuinely
  sparse root orbits (dihedral/cyclic/affine rank-one/monomial), which
  are handled by the cycle-type/abelianization splitting and the
  short-relation tariff, not by padding compression.
- **Connection to existing sieve/quotient lemmas.** Lemmas 25-26 sit in
  Layer 2 (Mealy constraints) beside Lemmas 16-21; they do not replace
  the Layer 1 inequalities or the stage sieves. A counterexample must
  simultaneously satisfy: root-image class-poorness (Lemma 18), the
  kernel tariff (Lemma 19), short root-relator lifting (Corollary
  19.1), the abelianization invariant (Lemma 21), section-state
  relator delay (Corollary 25.2), and the zero-budget state/alphabet
  reductions (Lemma 26). The quotient-witness implication (Theorem A)
  remains a closure route: any proper quotient with `E_cl >= 17`
  kills the candidate, so a surviving counterexample must have every
  quotient class-poor (`<=16`), including the center quotient and the
  maximal-normal-chain quotients used in the stage sieves.

## Lemma 27 (tight-budget fiber conjugacy, 2026-12-17)
Let `pi:G->P` be a surjective homomorphism, `B subset G` with `1 in B`,
and suppose `E_cl^G(B) = E_cl^P(pi(B))` (equality in Lemma 1, i.e. zero
class excess over the quotient). Then for every `P`-conjugacy class `C`
meeting `pi(B)`, the set `B cap pi^{-1}(C)` is contained in a single
`G`-conjugacy class. Equivalently, any `x,y in B` with `pi(x)`
conjugate to `pi(y)` in `P` are conjugate in `G`.
Proof. Lemma 1 gives a surjection from the set of `G`-classes meeting
`B` (cardinality `E_cl^G(B)`) onto the set of `P`-classes meeting
`pi(B)` (cardinality `E_cl^P(pi(B))`). Equality of cardinalities makes
this map a bijection; hence each fiber `C` has exactly one `G`-class
meeting `B`. QED.

### Corollary 27.1 (short kernel-product rigidity)
For a level quotient `G_m` and `P=G_1`, in the tight budget
`E_cl^{G_m}(B_8)=E_P(B_8)` (in particular `E_P=16` with `E_cl<=16`):
- Every `x,y in B_8(G_m)` with `pi(x)` conjugate to `pi(y)` in `P`
  are `G_m`-conjugate, so they have the same order and the same
  depth-`m` cycle type.
- If `w=uv` is a kernel word with `u,v in B_8` (so `|w|<=16`) and `w`
  is the shortest nontrivial kernel word (length `>=9` by Corollary
  19.1), then `u` and `v^{-1}` both lie in `B_8` over the same
  `P`-class, hence `u ~_{G_m} v^{-1}`; in particular `u` and `v`
  have the same order and cycle type. Any decomposition `w=uv` with
  `u,v in B_8` whose two factors have unequal order or cycle type
  immediately contradicts the tight budget.
This is the analytic form of the "ball fiber rigidity" intuition from
the relator-delayed audits: in the zero-excess regime, collisions in
the root ball must already be conjugacies in the full level group.

## Atlas in-tree proof notes: the actual no-automata-survives claim (2026-12-17)
The atlas contains its own proof-bearing notes, separate from the
`docs/` worklog summaries; the main ones were read on 2026-12-17:
`results/atlas/no_automaton_survives.md`, `fixed_alphabet_barrier.md`,
`GENERAL_PATH.md`, `s_prime_proof_attempt.md`, `tower_fiber_lemma_T*.md`,
`cloud_residual_loss_bridge.md`, `formal_conjugacy_growth_proof.md`,
`infinite_side_theorem.md`, `free_subgroup_theorem.md`,
`ATLAS_SYNTHESIS.md`, `conjugacy_growth_route.md`,
`imprimitive_barrier.md`, `counterexample_candidates.md`.
They record a related but logically distinct target from the
finite-window `E_cl(B_8)>=17` programme in this worklog:

- **Target claim.** No finite-state automaton group of exponential word
  growth has subexponential conjugacy growth (equivalently, no
  finite-state automaton is a counterexample to "exponential word
  growth implies exponential conjugacy growth"). The sieve stages that
  are logically necessary in the limit are stages 1 (exponential
  growth), 2 (type-poor ball), and 4 (class-poor ball); stage 3
  (level class budget) is a heuristic filter. The implemented
  finite-window thresholds/caps are only evidence, not the asymptotic
  statement (`no_automaton_survives.md`).
- **Structural dichotomy.** Type-rich balls immediately give
  exponential classes. For type-poor balls the evidence supports
  **Lemma S'**: a type-poor finite-state automaton group of
  exponential word growth is virtually free or solvable; both
  alternatives are class-rich (free products / Breuillard--de
  Cornulier). Bellaterra `C2*C2*C2` is the type-poor virtually-free
  extremal case; the lamplighter is the solvable pole. Fabrykowski--
  Gupta is intermediate word growth and is excluded by stage 1. The
  open case is a type-poor group neither virtually free nor solvable.
- **Derived-length bridge.** Type-poorness plus the finite-group cycle
  type bounds suggests `ell_n=o(sqrt n)`; the needed **derived-length
  dichotomy (D')** says a finite-state automaton group is either
  solvable (`ell_n` bounded) or has `ell_n>=c sqrt n` infinitely often.
  Lemma L1 (`types >= e^{c ell^2}` for arbitrary permutation groups)
  is false because regular actions of Burnside groups of exponent p
  have only two cycle types; the corrected automaton-specific L1'/L1''
  isolates the regular-like level-action obstruction. The bounded-exponent
  Burnside case is excluded for every finitely generated branch group
  by residual finiteness + bounded rank + restricted Burnside (Zelmanov),
  because level exponents must tend to infinity; the unbounded-exponent
  p-group case (Gupta--Sidki model) remains open.
- **Fixed-alphabet barrier.** Every composition factor of every level
  group `G_n` of an m-ary self-similar group is a section of `S_m`
  (wreath-product composition-factor induction). Hence the alternating
  composition-factor degree `k` is `<= m`, independent of depth and
  state count. No fixed-alphabet self-similar group can realize the
  growing-rank wreath `A_k wr S_n` with `k>m`, closing the
  growing-alternating-factor route to subexponential level classes;
  escaping requires unbounded branching/growing alphabet (the
  spherically homogeneous/growing-root family measured in
  `fixed_alphabet_barrier.md`).
- **Transfer principle.** For any quotient `pi:G->Q`, `pi(B_R(G))=B_R(Q)`
  and `f_G(R)>=f_Q(R)` for the number of conjugacy classes met; thus
  the asymptotic lower bound moves to finite wreath quotients `W_n`.
  The remaining quantitative target is the radius-growth lemma
  `f_{W_m}(2m+2) >= p f_{W_m}(2m)` (`p>1`), with measured multipliers
  3.0, 4.86, 5.70; the naive splitting lemma is false asymptotically.
  The addressing-cost invariant (cost per position of local class data)
  is the bottleneck; sequential cost `A_n ~ d_n` gives vanishing rate.
- **Barrier theorem / cloud residual loss.** `k(W_n)` can be huge at
  the depth reached by a radius-R ball (`~ e^{tower(log R)}`), so the
  level-class injection `#classes(ball) <= k(W_n)` is not a
  subexponential bound. The cloud construction supplies the exact
  residual-loss fiber index `r_{m,n}` and centralizer kernel, but is
  blind to word length (the "length gap"); the needed statement is a
  length-graded residual loss / typical fiber bound **T**: a density
  `e^{-delta R}` (`delta<beta`) of the ball has exact-invariant fibers
  `poly(R)`. Fink's `e^{n^sigma}` bound and the alternating-tower
  diagonal exact rates (`0.693,0.860,0.879`, stabilising near 0.88)
  are the current evidence.
- **Relationship to this worklog's finite-window programme.** The
  `E_cl(B_8)>=17` lemmas (Lemmas 1-27, Theorem A/B/C/D) address the
  finite-level radius-8 class-poorness gate/quotient-witness corner:
  they are exactly the finite-window, fixed-radius shadow of the
  stage-4 condition. They do not by themselves establish the
  asymptotic no-automata-survives claim; connecting them requires the
  transfer principle plus a uniform diagonal/radius-growth or typical
  fiber theorem, or the structural dichotomy S'/(D'), which is now the
  explicit bridge tracked alongside Theorem D.

## Lemma 28 (composition-factor alphabet barrier, 2026-12-17)
Let `G <= Aut(T_m)` be a self-similar group acting on the `m`-ary rooted
tree, with level quotients `G_n <= Aut(T_n)`. Then every composition
factor of every subgroup of `G_n` is isomorphic to a composition factor
of a subgroup of `S_m`. In particular:
(i) if `A_k` is a composition factor of `G_n`, then `k <= m`;
(ii) if `m <= 4`, every `G_n` is solvable;
(iii) for fixed alphabet `m`, the set of possible nonabelian simple
chief factors of all level quotients (and all their normal quotients) is
contained in the finite set of simple sections of subgroups of `S_m`,
independent of the depth `n` and the state count `|S|`.
Proof. By induction on `n` prove the strengthened statement `P(n)`:
every composition factor of every subgroup `H <= G_n` is a composition
factor of a subgroup of `S_m`.
Base `n=1`: `G_1 <= S_m`, so `H <= S_m` directly.
Step: `Aut(T_n) = S_m wr Aut(T_{n-1})`; let `rho: H -> S_m` be the
root action and `K = ker(rho)`. By self-similarity, `K <= G_{n-1}^m`
(every section of `g in G_n` with trivial root action is a word in
sections of the state generators, hence lies in `G_{n-1}`).
The composition factors of `H` are those of `K` together with those of
`rho(H) <= S_m`. By Goursat's lemma (induction on the number of
factors), every composition factor of a subgroup of a direct product of
`m` copies of `G_{n-1}` is a composition factor of a subgroup of one of
the factors, hence of a subgroup of `G_{n-1}`; by `P(n-1)` it is a
composition factor of a subgroup of `S_m`. The factors of `rho(H)` are
already factors of a subgroup of `S_m`. This proves `P(n)`, and taking
`H=G_n` gives the lemma.
For (i), if `A_k` is a factor of a subgroup of `S_m`, then
`|A_k| = k!/2` divides `|H|` for some `H <= S_m`, hence divides `m!`;
but for `k >= m+1` one has `k!/2 > m!` (ratio `(m+1)/2 > 1` at `k=m+1`
and increasing thereafter), contradiction. For (ii), `S_2,S_3,S_4` are
solvable, so all their subgroups and level groups are solvable. For
(iii), a normal quotient has composition factors among those of `G_n`;
the subgroups of `S_m` form a finite set, so their simple sections are
finite.
Consequences for quotient-level counterexample families:
- No fixed-alphabet self-similar group can realize level quotients with
  unbounded alternating composition-factor degree, so the growing-rank
  wreath mechanism `A_k wr S_n` with `k>m` is impossible at fixed
  alphabet (the "fixed-alphabet barrier" of the atlas notes). Any
  family escaping this by unbounded simple factors must have unbounded
  branching/alphabet.
- At `m <= 4` every finite level quotient and every quotient of it is
  solvable; non-solvable quotient families require alphabet `m >= 5`.
- The quotient-witness search at fixed alphabet `m` only has to consider
  the finite pool of simple sections of subgroups of `S_m`; this pairs
  with Lemma 16 (prime recursion) and Lemma 1 (quotient monotonicity).

## Lemma 29 (bounded-exponent Burnside exclusion for branch groups, 2026-12-17)
Let `G` be an infinite finitely generated branch group acting faithfully
and level-transitively on a rooted tree, with level quotients
`G_n = G/St_G(n)`. Then the exponents of the finite groups `G_n` tend to
infinity. In particular, the regular-like bounded-exponent Burnside
family (groups of exponent `p`, which have only two cycle types in their
regular action despite unbounded derived length) cannot occur as level
quotients of a finitely generated branch group.
Proof. Suppose `exp(G_n) | m` for all `n` and `G` is generated by `r`
elements. Every `G_n` is `r`-generated of exponent dividing `m`. By the
restricted Burnside theorem (Zelmanov), there is a largest finite
`r`-generated group `R(r,m)` of exponent dividing `m`, and every such
group is a quotient of it; hence `|G_n| <= |R(r,m)| = B` for all `n`.
The projections `G_{n+1} -> G_n` are surjective, so the orders
`|G_n|` are nondecreasing and bounded; they eventually stabilize at some
`N`. A surjective homomorphism between finite groups of equal order is
an isomorphism, so `G_{n+1} ≅ G_n` for all `n >= N`, and the inverse
limit is isomorphic to the finite group `G_N`. Since the action is
faithful on the rooted tree, `intersection_n St_G(n) = 1`, so `G` embeds
in the inverse limit `lim G_n ≅ G_N`, which is finite, contradicting
that `G` is an infinite branch group. QED.
Corollary (following the atlas `s_prime_proof_attempt.md`): the
type-poor bounded-exponent Burnside obstruction to the finite-group
Lemma L1 is excluded for every finitely generated branch group; the
remaining finite-level case is unbounded-exponent `p`-groups such as
Gupta--Sidki `G(3)`, where the measured type rate stays near `0.32`.

## Lemma 30 (abelian quotient image witness, 2026-12-17)
Let `G` be a finite group, `N normal in G`, `Q=G/N` abelian, and
`pi:G->Q`. For any symmetric word ball `B` in generators of `G`,
`pi(B)` is a word ball in the image generating set, and
`E_cl^G(B) >= |pi(B)|`.
Proof. Quotient classes in the abelian group `Q` are singletons, and
Lemma 1 maps `G`-classes meeting `B` onto `Q`-classes meeting `pi(B)`.
Hence `E_cl^G(B) >= E_cl^Q(pi(B)) = |pi(B)|`. (Lemma 3 is the case
`N=1`.)
Consequence: any family of automata whose level quotient has an abelian
quotient `Q` with `|pi(B_8)| >= 17` is immediately cleared; equivalently
a surviving counterexample must have `|pi(B_8)| <= 16` for every
abelian quotient (in particular the abelianization `G_m^ab`), matching
the abelianization audit and Lemma 21. This gives the quotient-level
abelian family sieve alongside the composition-factor and Burnside
exclusions of Lemmas 28-29.

## Lemma 31 (alphabet twin-orbit compression, 2026-12-17)
Let `S` be the state set, `P <= S_A` the root output group, and let the
alphabet decompose into `P`-orbits. For a letter `a in A` write
`c(a)=(s|_a)_{s in S} in (S union {1})^S` for its transition column.
Two `P`-orbits `O,O'` are **twin** if there is a `P`-equivariant
bijection `phi:O -> O'` (i.e. `phi(p.a)=p.phi(a)` for all `p in P`)
with `c(phi(a))=c(a)` for all `a in O`.
Then:
(i) **Twin compression.** If `O,O'` are twin `P`-orbits, deleting the
`O'`-letters from `A` (restricting every state root permutation to
`A \ O'` and every transition column accordingly) yields a Mealy
automaton with the same level groups `G_n` for all `n >= 1`.
Proof. Root permutations preserve `P`-orbits, so `A'=A\\O'` is a union
of `P`-orbits and is invariant under every state root permutation.
Restricting permutations of `A^n` to the invariant subset `(A')^n`
gives a surjective homomorphism `G_n -> G_n'`, where `G_n'` is the
level-`n` group of the automaton obtained by restricting every root
permutation and transition column to `A'` (the restricted states
generate `G_n'`, and a state's action on `(A')^n` is exactly its
restricted recursion because all root permutations preserve `A'` and
the sections at letters of `A'` are unchanged). For injectivity: for
each state generator `s`, root equivariance of `phi` together with
`s|_{phi(a)}=s|_a` implies by induction on `n` that the permutation
induced by any state word `w` on `O'^n` is conjugate via `phi^{⊗n}` to
its permutation on `O^n`. If `w` acts trivially on `(A')^n`, it acts
trivially on `O^n` (since `O⊂A'`), hence also on `O'^n`; as the
`P`-orbits partition `A`, `w` acts trivially on all of `A^n`, i.e. is
the identity in `G_n`. Thus the map is an isomorphism. QED.
(ii) **Alphabet bound for a reduced minimal automaton.** In a minimal
alphabet automaton no two `P`-orbits are twin. For fixed state count
`g=|S|` and root group order `N=|P|`, every `P`-orbit has size
`s <= N`. A decorated orbit is determined by a transitive `P`-action
on at most `N` points (finitely many, since `P` is finite) together with
the `s` transition columns, at most `((g+1)^g)^s` choices. Hence every
reduced alphabet satisfies the explicit finite a priori bound
`A <= sum_{s=1}^{N} (#transitive P-actions of degree s) * s * (g+1)^{g s}`,
a function of `(g,N)` only. In particular, for a fixed finite root
group `P` (e.g. `C_2`, `S_4`, small dihedral groups), a counterexample
can have arbitrarily many letters only if its state count grows; more
alphabet at fixed `(g,P)` is always redundant twin-orbit padding.
(iii) **Heuristic reading, not proved.** The statement that "more
alphabet forces more distinct decorated moving orbits or more columns,
and distinct decorated orbits should split depth-3 cycle types/classes
beyond 16" is a strategy/conjecture, not a consequence of (i)-(ii):
(ii) only counts non-twin orbit patterns; it does not prove that
distinct patterns yield distinct conjugacy classes or exceed the class
budget. That class-splitting lemma for decorated moving orbits is the
remaining open step of the large-alphabet attack.

## Lemma 32 (large-state rigidity and abelian-quotient collapse, 2026-12-17)
Let `G_m` be a level quotient, `P=G_1`, `S_eff` the reduced set of
distinct nonidentity state permutations at depth `m`, and suppose the
tight zero-excess condition `E_cl^{G_m}(B_8)=E_P(B_8)` holds, with
`E_P=16` (equivalently `E_cl<=16`).
(i) The root map `pi:S_eff -> P` is injective and avoids `1`
(Lemma 26), and its image consists of distinct generating elements each
lying in `B_1(P)`.
(ii) The number of `P`-conjugacy classes of roots met by `S_eff` is at
most `E_P=16`. If `|S_eff| >= 17`, by pigeonhole two effective states
`s,t` have `P`-conjugate roots. Lemma 27 (tight-budget fiber conjugacy)
then forces `phi_m(s)` and `phi_m(t)` to be `G_m`-conjugate, hence to
have the same order and the same depth-`m` cycle type. More generally,
for each of the at most 16 root `P`-classes, all effective states whose
root lies in that class are pairwise `G_m`-conjugate and share one
cycle type.
(iii) **Abelian-quotient collapse.** For any homomorphism
`chi:G_m -> Q` with `Q` abelian, `chi` is constant on conjugacy classes
(Lemma 21), hence `chi(s)` depends only on the `P`-conjugacy class of
`pi(s)`. Therefore the image of the entire generating set `S_eff` in
every abelian quotient is supported on at most 16 values, one per root
`P`-class; in particular `G_m^ab` is generated by at most 16 elements
with the state images grouped by root class. Combining with Lemma 30,
a surviving tight-budget candidate can have `|S_eff| > 16` only if
these at most 16 grouped values generate an abelian quotient whose
`B_8`-image still has size `<=16`.
This is the analytic "more states = more trouble" statement: beyond 16
effective states, extra generators are forced into root-conjugacy fibers,
where they must be conjugate at level `m` and indistinguishable in every
abelian quotient; any further distinction must come from nonabelian
quotient/cycle-type data, which the quotient-witness and cycle-type
splitting lemmas then attack.

## Lemma 33 (central-series ball bound / nilpotent quotient family sieve, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `B subset G` a symmetric word ball
with `1 in B`, and let
`1 = Z_0 <= Z_1 <= ... <= Z_c = G`
be a central series with `Z_i/Z_{i-1} <= Z(G/Z_{i-1})` (e.g. the upper
central series of a nilpotent group of class `<= c`). Let `pi_i:G->G/Z_i`
and `B_i = pi_i(B)`. Then
\[
E_{\mathrm{cl}}^G(B)\ \ge\ 1+\sum_{i=1}^{c}\Bigl(\bigl|B_{i-1}\cap (Z_i/Z_{i-1})\bigr|-1\Bigr).
\]
In particular for a nilpotent finite group `G` the sum runs over the
upper central series to `Z_c=G`.
Proof. Apply Lemma 2 (central additive lift) to the group `G/Z_{i-1}`
with central kernel `H_i=Z_i/Z_{i-1}`, noting that `1 in B_i`:
`E_cl^{G/Z_{i-1}}(B_{i-1}) >= E_cl^{G/Z_i}(B_i) + |B_{i-1} cap H_i| - 1`.
Sum over `i=1,...,c`; `G/Z_c` is trivial so `E_cl=1`, giving the
formula. QED.
### Corollary 33.1 (class-2 / derived-subgroup version)
If `N=G'` is central (nilpotency class `<=2`, in particular any class-2
finite p-group), then
`E_cl^G(B) >= |pi_{G/G'}(B)| + |B cap G'| - 1`.
Proof. Apply Lemma 2 with the central subgroup `N=G'`; the quotient
`G/G'` is abelian, so by Lemma 3 its `E_cl` on the ball image equals the
number of distinct images `|pi_{G/G'}(B)|`. QED.
### Family-sieve consequence (clean quotient-level clearance)
Any quotient `Q=G_m/N` of a level quotient that is nilpotent (all finite
p-group quotients, in particular the 3-group quotients of Gupta--Sidki
type, are nilpotent) is cleared as soon as the central-series ball sum is
`>=17`; in the class-2 case it is cleared when
`|pi_{Q/Q'}(B_8)| + |B_8 cap Q'| - 1 >= 17`. Since `B_8` contains the
identity and all commutator words `[s_i,s_j]` of length `4` (and
conjugates/conjugate commutators of length `<=8`), many effective
generators `s_i` with distinct commutators in `Q'` immediately meet the
threshold; the bound also captures central ball elements via the upper
central layers. This gives an analytic family sieve for nilpotent /
p-group quotient families, complementing the abelian quotient witness
(Lemma 30), the composition-factor barrier (Lemma 28) and the
bounded-exponent Burnside exclusion (Lemma 29).
**Audit:** proof is a direct telescoping of Lemma 2 plus Lemma 3; no
heuristics used. The class-2 corollary assumes `G' <= Z(G)` (do not apply
the `|B cap G'|` form to non-class-2 groups).

## Lemma 34 (upper-central-series reduction for arbitrary finite quotients, 2026-12-17)
**Status: PROVED.** Let `G` be any finite group, `B subset G` a symmetric
ball with `1 in B`, and
`1=Z_0 <= Z_1 <= ... <= Z_c = Z_infty(G)` its upper central series
(`Z_{i+1}/Z_i = Z(G/Z_i)`; `Z_c = Z_infty(G)` is the terminal hypercenter,
the largest hypercentral normal subgroup, and `G/Z_c` is centerless). With
`pi_i:G->G/Z_i`, `B_i=pi_i(B)`,
\[
E_{\mathrm{cl}}^G(B)\ \ge\ E_{\mathrm{cl}}^{G/Z_c}(B_c)
  + \sum_{i=1}^{c}\Bigl(\bigl|B_{i-1}\cap (Z_i/Z_{i-1})\bigr|-1\Bigr).
\]
In particular if `Z_c=G` (finite nilpotent) this reduces to Lemma 33;
for arbitrary `G` it splits the bound into the centerless quotient
`G/Z_infty(G)` plus the central layer contributions.
Proof. Iterate Lemma 2 along the upper central series
`G/Z_{i-1} -> G/Z_i` with central kernel `Z_i/Z_{i-1}`; the survival
term `E_cl^{G/Z_c}(B_c)` remains at the top. QED.
Family-sieve consequence: any quotient `Q=G_m/N` for which the centerless
quotient `Q/Z_infty(Q)` already has `E_cl^{G/Z_c}(B_8)>=17`, OR whose
central-layer ball sum alone reaches `17`, is cleared; the formula also
handles mixed cases where the centerless part contributes some classes
and the central layers contribute the rest. This widens the Lemma 33
nilpotent sieve to all finite quotient families with non-trivial upper
central series (e.g. direct products of a centerless group with a
p-group, central extensions of arbitrary centerless quotients, and
hypercentral nilpotent-by-center layers).
**Audit:** direct iteration of Lemma 2; valid for all finite `G`, no
nilpotence needed. The residual term `E_cl^{G/Z_c}(B_c)` is bounded
below by any further quotient witness (Lemma 1), so the formula combines
with Theorem A/quotient sieves.

### Corollary 34.1 (Frattini / abelian quotient screen for p-group quotient families)
Let `Q` be a finite p-group quotient of a level quotient, `Phi=Phi(Q)`
its Frattini subgroup, and `pi:Q->Q/Phi`. Then `Q/Phi` is elementary
abelian, and by Lemma 30
`E_cl^Q(B) >= |pi(B)|`.
Thus any p-group quotient family whose `B_8`-image in `Q/Phi(Q)` has
size `>=17` is cleared directly. Combined with Lemma 33/34:
- if `|pi_{Q/Phi(Q)}(B_8)| >= 17`, cleared by the Frattini quotient;
- if the upper-central ball sum `>= 17`, cleared by Lemma 33/34;
- if the class-2 derived intersection
  `|pi_{Q/Q'}(B_8)| + |B_8 cap Q'| - 1 >= 17`, cleared by Corollary 33.1.
These are three independent proved algebraic screens for p-group
(Gupta--Sidki-type) quotient families.

## Lemma 35 (normal-kernel additive lift, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `N normal in G`, `Q=G/N`, `pi:G->Q`,
and `B subset G` with `1 in B`. Let
`c_N(B) = # {G-conjugacy classes C contained in N with C cap B != empty}`
(the count of `G`-classes inside the kernel that meet `B`; includes the
identity class). Then
\[
E_{\mathrm{cl}}^G(B)\ \ge\ E_{\mathrm{cl}}^Q(\pi(B)) + c_N(B) - 1.
\]
Proof. The map from `G`-conjugacy classes meeting `B` to `Q`-conjugacy
classes meeting `pi(B)` is surjective (Lemma 1). The fibre over the
identity `Q`-class `{1_Q}` consists exactly of the `G`-classes contained
in `N` that meet `B`, of cardinality `c_N(B)`; every nonidentity
`Q`-class met by `pi(B)` has at least one preimage. Hence
`E_cl^G(B) >= c_N(B) + (E_cl^Q(pi(B))-1)`. QED.
This strictly generalizes Lemma 2 (for central `N`, `c_N(B)=|B cap N|`)
and Lemma 19 / the kernel tariff (the case `c_N(B)>=2` adds at least one
class over the quotient).

### Corollary 35.1 (derived-subgroup screen for arbitrary finite quotients)
For any finite group `H`, ball `B` and derived subgroup `H'=H^der`
(normal, not necessarily central),
\[
E_{\mathrm{cl}}^H(B)\ \ge\
|\pi_{H/H'}(B)| + c_{H'}(B) - 1,
\]
where `c_{H'}(B)` is the number of `H`-conjugacy classes contained in `H'`
meeting `B`, and `pi_{H/H'}` is the abelianization map. Proof: apply
Lemma 35 with `N=H'`; `H/H'` is abelian, so Lemma 3 gives
`E_cl^{H/H'}(pi(B))=|pi(B)|`. QED.
This generalizes Corollary 33.1 (where `H'<=Z(H)` made all derived
classes singleton); for arbitrary non-class-2 quotients it still gives
an additive screen from the abelianization ball image plus the number of
derived-subgroup ball classes. In particular, a quotient family whose
derived subgroup meets `B_8` in enough `H`-classes (or whose
abelianization image is large) is cleared at `>=17`.

### Corollary 35.2 (normal-series additive bound)
Let `1=N_0 normal in N_1 normal in ... normal in N_r=G` be any normal
series of a finite group `G`, `B_i` the image of `B` in `G/N_i`, and for
`i=1,...,r` let
`c_i = # {(G/N_{i-1})-conjugacy classes contained in N_i/N_{i-1} meeting B_{i-1} cap (N_i/N_{i-1})}`.
Then
\[
E_{\mathrm{cl}}^G(B)\ \ge\ 1+\sum_{i=1}^{r}(c_i-1).
\]
Proof. Apply Lemma 35 to the group `G/N_{i-1}` with normal kernel
`N_i/N_{i-1}` and quotient `G/N_i`, then telescope over `i=1,...,r`
using `G/N_r` trivial. QED.
Special cases:
- upper central series gives Lemma 34/33 (`c_i = |B_{i-1} cap Z_i/Z_{i-1}|`);
- derived series gives a derived-layer additive screen for solvable
  quotients of arbitrary derived length;
- any normal series adapted to a quotient family (Frattini, Fitting,
  nilpotent-by-solvable, etc.) gives an explicit additive lower bound
  computed layer by layer on the ball images.
**Audit:** Lemma 35 is a direct fibre count; Corollary 35.1 and 35.2
follow by specialising/iterating; no hidden hypotheses beyond `N normal`
and `1 in B`. Labelled PROVED.

## Lemma 36 (fixed-point-free affine quotient formula, 2026-12-17)
**Status: PROVED** (formalizes the anti-abelian affine blueprint using
Lemma 11). Let `Q = M ⋊ H` with `M` finite abelian normal, `H` finite
acting on `M` by `phi:H->Aut(M)`, and suppose the action is
**fixed-point-free**: for every `h != 1`, `phi(h)-1` is invertible on
`M` (equivalently `T_h=im(phi(h^{-1})-1)=M`). Let `B subset Q` be a
symmetric ball with `1 in B`, and write `p:Q->H` for the projection.
Let:
- `n_nonid(B)` = number of nonidentity `H`-conjugacy classes met by
  `p(B)` (note: `p(B)` need not be symmetric? it is a word ball in the
  images of the generating set under `p`, hence symmetric if the
  generators are symmetric);
- `o_0(B)` = number of `H`-orbits on `M` met by `B cap M` (the
  identity-coset part; includes `0`).
Then
\[
E_{\mathrm{cl}}^Q(B)\ =\ n_{\mathrm{nonid}}(B) + o_0(B).
\]
Proof. Over the identity `H`-class, `Q`-classes inside `M` are exactly
`H`-orbits on `M`; their count met by `B` is `o_0(B)`. For each
`h!=1`, `T_h=M`, so Lemma 11 says there is exactly one `Q`-class over
the `H`-class of `h`; hence each nonidentity `H`-class met by `p(B)`
contributes exactly one `Q`-class. These cover all classes over
`p(B)`. QED.

### Corollary 36.1 (fixed-free affine quotient family screen)
Any quotient family of the form `M ⋊ H` with fixed-point-free action
is cleared once
`n_nonid(B_8) + o_0(B_8) >= 17`.
In particular:
- if `p(B_8)` meets at least 17 nonidentity `H`-conjugacy classes, the
  quotient is immediately cleared regardless of the identity-coset
  orbits;
- in the cyclic case `H=C_q` acting fixed-point-freely, `n_nonid(B_8)`
  is the number of nonidentity elements of `C_q` reached by the ball's
  `H`-component. For `q>=17` a generator `h` of `C_q` gives
  `h^{±1},...,h^{±8}` = 16 distinct nonidentity classes at radius 8,
  and `o_0(B_8)>=1` (the identity coset `1 in B_8` supplies the zero
  `M`-orbit), so `16+1=17`: any cyclic fixed-free quotient with
  `q>=17` reached by the standard generator ball is cleared;
- for the abstract `C11` seed (`F_2^10 ⋊ C11`), the formula gives
  `10 + 6 = 16`, explaining exactly why it sits at the boundary and
  why any additional quotient class or identity-orbit hit (e.g. a
  perturbation or a larger quotient ball) pushes it to `>=17`.
This lemma matches the "fixed-point-free `Q` gives one class per
nonidentity quotient coset" intuition from the counterexample notes and
converts it into an exact family-sieve identity.
**Audit:** proof is Lemma 11 plus the definition of the identity
coset; no empirical input. The fixed-point-free hypothesis `T_h=M` for
all `h!=1` is essential (for unipotent/non-fixed-free actions fixed
spaces split each quotient coset and the formula fails; those cases are
covered by Lemmas 33-35 instead). Labelled PROVED UNDER HYPOTHESES
(fixed-point-free affine action).

## Lemma 37 (non-split fixed-point-free extension formula, 2026-12-17)
**Status: PROVED UNDER HYPOTHESES.** Let
`1 -> M -> E --pi--> H -> 1`
be ANY finite extension (split or non-split, with a 2-cocycle allowed)
with `M` abelian. Conjugation induces a homomorphism
`phi:H->Aut(M)` independent of the choice of lift of `h` because `M` is
abelian. Suppose the induced action is **fixed-point-free**: for every
`h != 1` in `H`, `phi(h)-1` is invertible on `M`. Let `B subset E` be a
symmetric ball with `1 in B`. Let `n_nonid(B)` be the number of
nonidentity `H`-conjugacy classes met by `pi(B)`, and `o_0(B)` the
number of `H`-orbits on `M` met by `B cap M`. Then
\[
E_{\mathrm{cl}}^E(B)\ =\ n_{\mathrm{nonid}}(B)+o_0(B).
\]
Proof. Fix `h in H` and `x in E` with `pi(x)=h`.
(a) `M`-conjugation transitivity on the coset `pi^{-1}(h)`. Write
`x m x^{-1}=phi(h)(m)`. For `n in M`,
`n x n^{-1} = (n * x n^{-1} x^{-1}) x = (n - phi(h)(n)) x`
(additively). Since `I-phi(h)` is invertible for `h != 1`, the
`M`-conjugates of `x` cover the whole `M`-coset `pi^{-1}(h)`.
(For `h=1`, this is not true; the identity coset is handled separately.)
(b) Conjugation by any `g in E` maps `pi^{-1}(h)` to
`pi^{-1}(g h g^{-1})`, so by (a) the whole `H`-conjugacy class `D` of
`h != 1` has exactly one `E`-conjugacy class over it; hence each
nonidentity `H`-conjugacy class met by `pi(B)` contributes exactly one
`E`-class.
(c) Over the identity coset `pi^{-1}(1)=M`: conjugation by `M` is
trivial (M abelian), and conjugation by any lift of `h` acts on `M` as
`phi(h)`; hence `E`-classes inside `M` are exactly the `H`-orbits on
`M`, of which `B cap M` meets `o_0(B)`.
These exhaust all `E`-classes meeting `B`, giving the stated exact
equality. QED.

### Corollary 37.1 (all affine quotient families, split or non-split)
The screen `E_cl^Q(B_8) >= 17` is immediately certified whenever
`n_nonid(B_8)+o_0(B_8) >= 17` for any quotient `Q=M. H` (split or
non-split, arbitrary cocycle) with abelian kernel `M` and
fixed-point-free induced `H`-action. This includes:
- all split fixed-point-free affine quotients of Lemma 36;
- **non-split/cocycle-twisted affine quotients** (the "cocycle
  twisting" family from the engineering notes and the Expert B q=11
  natural-module extension);
- central extensions with `phi(h)-1` invertible? Note if `phi` is
  trivial this never holds unless `M=1`, so central abelian layers are
  instead handled by Lemmas 2/33-35.
**Audit:** proof uses only the extension group law and invertibility of
`I-phi(h)` for `h!=1`; no splitting or cocycle-triviality assumption
appears. The case `h=1` is separated because `I-phi(1)=0` is not
invertible. The formula is an exact equality (not just a lower bound)
under fixed-point-freeness. Labelled PROVED UNDER HYPOTHESES.

## Lemma 38 (general abelian-kernel extension ball bound, 2026-12-17)
**Status: PROVED.** Let
`1 -> M -> E --pi--> H -> 1`
be a finite extension with `M` abelian (split or non-split), with
induced conjugation action `phi:H->Aut(M)`. For `h in H` put
`tau_h = |im(phi(h^{-1})-1)| = |T_h|`; `tau_h` depends only on the
`H`-conjugacy class of `h`. Let `B subset E` be a symmetric ball with
`1 in B`, `o_0(B)` be the number of `H`-orbits on `M` met by `B cap M`,
and for each nonidentity `H`-conjugacy class `D` met by `pi(B)` put
`b_D = |B cap pi^{-1}(D)|` (the number of ball elements lying over the
conjugacy class `D`). Then
\[
E_{\mathrm{cl}}^E(B)\ \ge\ o_0(B)
  + \sum_{\substack{D \ne \{1\}\\ D \text{ met by } \pi(B)}}
      \left\lceil \frac{b_D}{|H|\,\tau_{h_D}} \right\rceil,
\]
where `h_D` is any element of `D`.
Proof. Classes over the identity coset are handled as in Lemma 37:
inside `M` conjugation by `M` is trivial and lifts of `H` act through
`phi`, so the number of classes over `1` met by `B` is exactly
`o_0(B)`. Now fix `h != 1` and a lift `x in E` with `pi(x)=h`.
As in Lemma 37, conjugation by `n in M` sends `x` to
`(n - phi(h)(n)) x = n' x` with `n' in T_h` (up to the harmless
`phi`-twist), so the `M`-conjugation orbit of `x` has size `tau_h`.
Conjugators `g in E` that send the coset `Mx` to itself have
`pi(g) in C_H(h)`, and modulo the `M`-conjugation orbit there are at
most `|C_H(h)|` such orbits; hence an `E`-conjugacy class over `D` can
meet any single `M`-coset in at most `tau_h |C_H(h)|` elements.
There are `|D| = |H:C_H(h)|` `M`-cosets over `D`, so any `E`-class over
`D` has at most
`|D| * tau_h |C_H(h)| = |H| tau_h`
elements in `pi^{-1}(D)`. Therefore the `b_D` ball elements over `D`
must occupy at least `ceil(b_D / (|H| tau_{h_D}))` distinct `E`-classes
over `D`. Summing over the disjoint quotient classes `D` (plus the
identity part) gives the bound. QED.

### Corollary 38.1 (general affine/unipotent extension screen)
Any quotient family `Q=M. H` with abelian normal kernel `M` (arbitrary
action `phi`, including actions with fixed spaces/unipotent blocks and
non-split cocycles) is cleared whenever
\[
o_0(B_8)\;+\;\sum_{D\ne\{1\}}
 \left\lceil \frac{b_D}{|H|\,\tau_{h_D}} \right\rceil \ \ge\ 17.
\]
In the fixed-point-free case `tau_h=|M|` for all `h!=1`, this is a
coarser version of the exact Lemma 37 formula; in the non-fixed-free /
unipotent case it gives a quantitative class lower bound from the ball
mass lying over nonidentity quotients, complementing the fixed-free
formula (Lemma 37) and the central/nilpotent series bounds
(Lemmas 33-35). If many ball elements lie in nonidentity cosets with
small `tau_h` (small fixed-space image), the ceiling sum grows quickly;
if a nonidentity coset has large fixed space `tau_h~|M|`, the bound is
weak, and those families must be attacked via the normal-series or
centralizer/coset bounds.
**Audit:** proof uses only the extension coset structure and the
orbit-size estimate; no heuristics. Note `tau_h` is the size of the
image of `phi(h^{-1})-1`, not the kernel; for fixed-point-free
`tau_h=|M|`. The count `b_D` is over the whole union of cosets over `D`,
which is why the denominator is `|H| tau_h` (not `|C_H(h)| tau_h`).
Labelled PROVED (a valid but possibly non-sharp lower bound).

## Lemma 39 (joint quotient / direct-product class-pair bound, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `B subset G` with `1 in B`, and
let `pi_i:G->Q_i` (`i=1,...,s`) be any finite family of homomorphisms
to finite groups (take images surjective). For `b in B` define the tuple
of quotient conjugacy classes
\[
\tau(b)=\bigl([\pi_1(b)]_{Q_1},\ldots,[\pi_s(b)]_{Q_s}\bigr).
\]
Then `tau` is constant on `G`-conjugacy classes, hence
\[
E_{\mathrm{cl}}^G(B)\ \ge\ |\tau(B)|.
\]
Proof. If `b'=g b g^{-1}`, then `pi_i(b')=pi_i(g) pi_i(b) pi_i(g)^{-1}`
is `Q_i`-conjugate to `pi_i(b)` for each `i`; thus distinct tuples
`tau(b)` force `b` in distinct `G`-conjugacy classes. QED.
Special cases:
- `s=1` is Lemma 1 (quotient monotonicity).
- Taking `G=Q_1 x ... x Q_s` and projections gives: conjugacy classes
  of a direct product are products of classes, so
  `E_cl^{Q_1 x ... x Q_s}(B) >= # { ([b_1],...,[b_s]) : b in B }`.
  In particular if `B` contains a product subset `B_1 x ... x B_s`,
  then
  `E_cl^{Q_1 x ... x Q_s}(B) >= prod_i E_cl^{Q_i}(B_i)`.
- If `G -> G/N_1` and `G -> G/N_2` are quotient maps (in particular for
  independent normal quotients or subdirect products), the joint class
  tuple is a conjugacy invariant and can be strictly stronger than
  either single quotient bound.

### Corollary 39.1 (direct/subdirect product quotient family screen)
For a quotient family `Q` that is a direct product `Q_1 x Q_2` (or a
subdirect product inside `Q_1 x Q_2`) of level quotients, and a ball
`B`:
- the quotient is cleared if either coordinate quotient has
  `E_cl^{Q_i}(pi_i B) >= 17` (Lemma 1); or
- if `B` meets at least `17` distinct pairs
  `([pi_1(b)],[pi_2(b)])` of conjugacy classes, cleared by Lemma 39;
- if `B` contains a product of ball subsets `B_1 x B_2`, the product
  class count `E_cl^{Q_1}(B_1) E_cl^{Q_2}(B_2)` must be `<=16` in any
  surviving candidate (so e.g. `5*4=20` clears, matching the
  tower/product classification data).
More generally, for `Q<=Q_1 x ... x Q_s`, a surviving candidate must
have at most 16 distinct tuples of coordinate classes on `B`.
**Audit:** proof is immediate from conjugacy transport under
homomorphisms and the direct-product class formula; no hidden hypotheses
beyond finite quotients and `1 in B`. Labelled PROVED.

## Lemma 40 (class-function tuple/character separation bound, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `B subset G` with `1 in B`, and
`Q=G/N` a finite quotient with map `pi:G->Q`. Let
`f_1,...,f_r：Q -> X_i` be any finite collection of **class functions**
on `Q` (each `f_i` constant on `Q`-conjugacy classes; equivalently
`f_i o pi` is constant on `G`-conjugacy classes). Then
\[
E_{\mathrm{cl}}^G(B)\ \ge\
\#\bigl\{(f_1(\pi(b)),\ldots,f_r(\pi(b))): b in B\bigr\}.
\]
Proof. If `b'=g b g^{-1}` in `G`, then `pi(b')` is `Q`-conjugate to
`pi(b)`, so `f_i(pi(b'))=f_i(pi(b))` for every class function `f_i`.
Distinct tuples therefore force distinct `G`-conjugacy classes. QED.
Important class functions include:
- every irreducible character `chi` of `Q` over `C` (and any linear
  combination of characters);
- the element order `ord_Q(x)` and the centralizer size `|C_Q(x)|`;
- the cycle type of `x` in any permutation representation `Q->S_d`;
- any homomorphism to an abelian group (recovering Lemma 21/30 when
  `r` characters from the abelianization are used).
The bound is the formal general statement behind all "cycle-type",
"abelianization", "character", and "order" class invariants used in
the audits.

### Corollary 40.1 (character/order quotient family screen)
For any quotient family `Q=G_m/N`, form any tuple of class functions on
`Q` (e.g. orders, centralizer sizes, irreducible character values, cycle
types in a faithful or chosen permutation representation, abelianization
values). If the tuple takes at least `17` distinct values on the ball
image `pi(B_8)`, the quotient family is cleared. In particular:
- if the quotient image has at least `17` distinct element orders met
  by `B_8`, cleared (a very cheap screen requiring only orders);
- if a single character or a pair of characters separates the ball
  image into `>=17` values, cleared;
- combined with Lemma 39, tuples over several quotients or over
  characters of a subdirect product give the joint class-function
  screen.
**Audit:** proof is the elementary conjugacy-transport identity for
class functions; no representation-theoretic assumptions beyond
finiteness of `Q` and class-function property. Labelled PROVED.

## Lemma 41 (kernel-orbit class-size bound, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `N normal in G`, `B subset G`
with `1 in B`. Let `c_N(B)` be the number of `G`-conjugacy classes
contained in `N` meeting `B` (as in Lemma 35). Then
\[
c_N(B)\ \ge\ \left\lceil \frac{|B\cap N|\cdot |Z(N)|}{|G|}\right\rceil,
\]
and therefore (by Lemma 35)
\[
E_{\mathrm{cl}}^G(B)\ \ge\ E_{\mathrm{cl}}^{G/N}(\pi B)
  + \left\lceil \frac{|B\cap N|\cdot |Z(N)|}{|G|}\right\rceil -1.
\]
Proof. For `x in N`, the `N`-conjugacy class `x^N` has size
`|N|/|C_N(x)| <= |N|/|Z(N)|` because `Z(N) <= C_N(x)`. The
`G`-conjugacy class `x^G` is contained in `N` (since `N normal`) and is
a union of at most `|G/N|` `N`-conjugacy classes (the quotient `G/N`
acts by conjugation on the set of `N`-classes, with orbit size at most
`|G/N|`). Hence
`|x^G| <= |G/N| * |N|/|Z(N)| = |G|/|Z(N)|`.
The `|B∩N|` elements of `B∩N` lie in `c_N(B)` `G`-classes, each of size
at most `|G|/|Z(N)|`, so
`|B∩N| <= c_N(B) * |G|/|Z(N)|`,
giving the ceiling bound. Lemma 35 then gives the second inequality.
QED.

### Corollary 41.1 (nonabelian normal-kernel quota screen)
A quotient family `Q=G/N` (in particular with nonabelian kernel `N`) is
cleared when
\[
E_{\mathrm{cl}}^{G/N}(\pi B_8)
+\left\lceil \frac{|B_8\cap N|\cdot |Z(N)|}{|G|}\right\rceil -1
\ \ge\ 17.
\]
This is useful when `N` is nonabelian but has large center (e.g. a
p-group kernel, a class-2 kernel, or a direct product with a large
central factor): many ball elements in `N` weighted by `|Z(N)|/|G|`
force many `G`-classes inside the kernel. When `N` is abelian this
reduces to an orbit-size lower bound on the `G/N`-orbits on `N`;
when `N` has trivial center the bound is vacuous and the normal-series
or abelian-kernel lemmas must be used instead.
**Audit:** proof is elementary orbit-stabilizer plus `Z(N)<=C_N(x)`
and `[G:N]` bound on the outer orbit of `N`-classes; note `c_N(B)`
counts `G`-classes, and `|x^G|` is bounded using the full `|G|` in the
denominator through `|G/N|*|N|=|G|`. No hidden hypotheses beyond
`N normal`. Labelled PROVED.

## Lemma 42 (sharpened kernel-orbit bound via centralizer, 2026-12-17)
**Status: PROVED** (strictly sharpens Lemma 41). Let `G` be finite,
`N normal in G`, `B subset G` with `1 in B`, and let
`C_G(N)={g in G : g n g^{-1}=n for all n in N}` be the centralizer of
`N` in `G`. Then
\[
c_N(B)\ \ge\ \left\lceil \frac{|B\cap N|\cdot |C_G(N)|}{|G|}\right\rceil,
\]
hence
\[
E_{\mathrm{cl}}^G(B)\ \ge\ E_{\mathrm{cl}}^{G/N}(\pi B)
  + \left\lceil \frac{|B\cap N|\cdot |C_G(N)|}{|G|}\right\rceil -1.
\]
Proof. For every `x in N`, `C_G(N) <= C_G(x)` because every element of
`C_G(N)` commutes with all of `N`, in particular with `x`. Therefore
the `G`-conjugacy class of `x` has size
`|x^G|=|G|/|C_G(x)| <= |G|/|C_G(N)|`.
The `|B cap N|` elements of `B cap N` lie in `c_N(B)` `G`-classes,
each of size at most `|G|/|C_G(N)|`; hence
`|B cap N| <= c_N(B) * |G|/|C_G(N)|`, giving the ceiling bound. Lemma
35 then yields the quotient inequality. QED.
Since `Z(N) <= C_G(N)` (the center of `N` centralizes `N`), this
bound is always at least as strong as Lemma 41 and can be much
stronger when `C_G(N)` is large (e.g. `N=G`: `C_G(G)=Z(G)`, recovering
the global class-size/center bound; `N` abelian: `C_G(N)` contains `N`
plus the centralizer quotient, sharpening the orbit bound).

### Corollary 42.1 (sharpened normal-series additive bound)
In the notation of Corollary 35.2, for each layer
`K_i=N_i/N_{i-1}` normal in `H_i=G/N_{i-1}` we have
\[
c_i\ \ge\
\left\lceil\frac{|\,B_{i-1}\cap K_i\,|\cdot |C_{H_i}(K_i)|}{|H_i|}\right\rceil,
\]
where `B_{i-1}\cap K_i` denotes the ball elements lying in the kernel
layer (image of `B cap N_i` in `G/N_{i-1}`). Consequently
\[
E_{\mathrm{cl}}^G(B)\ \ge\ 1+\sum_{i=1}^{r}
\left(\left\lceil\frac{|B_{i-1}\cap K_i|\cdot |C_{H_i}(K_i)|}{|H_i|}\right\rceil-1\right).
\]
This gives a layer-by-layer centralizer-weighted normal-series screen
for arbitrary finite quotients (central, nilpotent, derived, Frattini,
Fitting series), strictly stronger than the unweighted Lemma 33/35
statements whenever `|C_{H_i}(K_i)|>|Z(K_i)|`.
**Audit:** direct orbit-stabilizer using `C_G(N)<=C_G(x)` for `x in N`;
valid for all finite `G` and normal `N`, no extra hypotheses. Labelled
PROVED; Lemma 41 is the special case `Z(N)` in place of `C_G(N)`.

### Corollary 33.2 (lower-central-series bound for nilpotent quotients, 2026-12-17)
**Status: PROVED.** Let `Q` be nilpotent of class `<= c` with lower
central series `Q=gamma_1 >= gamma_2 >= ... >= gamma_{c+1}=1`,
`gamma_{k+1}=[gamma_k,Q]`. Then the reversed series
`1=gamma_{c+1} normal in gamma_c normal in ... normal in gamma_1=Q`
is a central series (`gamma_k/gamma_{k+1}` is central in
`Q/gamma_{k+1}` because `[gamma_k,Q] subset gamma_{k+1}`). Applying
Lemma 33 to it gives
\[
E_{\mathrm{cl}}^Q(B)\ \ge\ 1+\sum_{k=1}^{c}
\left(\left|\pi_{Q/\gamma_{k+1}}(B)\cap
      \bigl(\gamma_k/\gamma_{k+1}\bigr)\right|-1\right).
\]
For class 2 this is `|pi_{Q/Q'}(B)| + |B cap Q'| -1`, recovering
Corollary 33.1. For higher nilpotency class it uses the lower-central
layer masses instead of the upper-central layer masses, giving a second
independent central-series screen for the same nilpotent (p-group)
quotient. In particular, for any nilpotent quotient one may take the
maximum of the upper-central bound (Lemma 33), the lower-central bound
(above), and the centralizer-weighted normal-series bound (Corollary
42.1 over any convenient central/derived series), and clear the family
as soon as any one reaches 17.
**Audit:** reversed lower central series is a central series by
`[gamma_k,Q] subset gamma_{k+1}`; direct application of Lemma 33 and
Lemma 34; no hidden hypotheses. Labelled PROVED.

### Remark (central-series family screen)
More generally, Lemma 33/34 applies to ANY central series
`1=N_0 normal in N_1 normal ... normal in N_c=G` with
`[N_i,G] subset N_{i-1}`; different central series (upper, lower,
mixed, characteristic subgroups such as `Omega_i`, `Z_i`, `gamma_i`)
give different layer ball intersections and hence different valid
lower bounds. This provides a family of proved screens for nilpotent
and p-group quotients; the best bound is the maximum over the chosen
central series. No heuristic is involved in comparing valid bounds.

### Corollary 33.3 (lower exponent-`p` / Jennings central series bound for p-group quotients, 2026-12-17)
**Status: PROVED.** Let `Q` be a finite `p`-group and let
`P_1=Q`, `P_{i+1}=P_i^p [P_i,Q]` (the lower exponent-`p` central /
Jennings series), terminating at `P_{s+1}=1`. Each quotient
`P_i/P_{i+1}` is elementary abelian and is central in `Q/P_{i+1}`
because `[P_i,Q] subset P_{i+1}` and `P_i^p subset P_{i+1}`. Reversing
the series gives a central series, so Lemma 33 yields
\[
E_{\mathrm{cl}}^Q(B)\ \ge\ 1+\sum_{i=1}^{s}
\left(
\left|\pi_{Q/P_{i+1}}(B)\cap \bigl(P_i/P_{i+1}\bigr)\right|-1
\right).
\]
This is a third independent proved p-group quotient screen alongside the
upper-central (Lemma 33), lower-central (Corollary 33.2), and
centralizer-weighted normal-series (Corollary 42.1) bounds. It captures
ball elements in the power layers `P_i^p` that the ordinary lower
central series may place in different layers; for the Gupta--Sidki
3-group quotients (where `P_i/P_{i+1}` are elementary abelian
exponent-3 layers) this is a natural bookkeeping for the `B_8` image.
**Audit:** direct application of Lemma 33 to the reversed lower
exponent-`p` central series; the centrality and elementary-abelian
factor properties are standard and verified from the definition.
Labelled PROVED.

## Lemma 43 (residual-loss / class-fiber identity, 2026-12-17)
**Status: PROVED** (imports the exact fiber calculus from the atlas cloud
notes). Let `G` be finite, `K normal in G`, `Q=G/K`, `pi:G->Q`, and fix
`g in G`. Let
`S_{G,K}(g)={x in G : x (gK) x^{-1} = gK}` be the stabilizer of the
coset `gK` under conjugation. Then:
1. `|[g]_G cap gK| = [S_{G,K}(g) : C_G(g)]`.
2. For every `q in [pi(g)]_Q`, if `aK=pi^{-1}(q)` is the corresponding
   `K`-coset, then `|[g]_G cap aK| = r_{G,K}(g)` is the same integer
   `r_{G,K}(g):=[S_{G,K}(g):C_G(g)]`.
3. Consequently
   \[
   |[g]_G| = r_{G,K}(g)\cdot |[\pi(g)]_Q|,
   \qquad 1 \le r_{G,K}(g)\le |K|.
   \]
Proof. (1) The set `[g]_G cap gK` is exactly the `S_{G,K}(g)`-orbit of
`g` under conjugation: `x in S` gives `x g x^{-1} in gK` and
conversely if `y=z g z^{-1} in gK` then `z(gK)z^{-1}=gK` so `z in S`.
The stabilizer of `g` inside `S` is `S cap C_G(g)=C_G(g)` (every
`c in C_G(g)` stabilizes `gK`), so the orbit has size
`[S:C_G(g)]`.
(2) For any `q in [pi(g)]_Q`, choose `z in G` with `pi(z g z^{-1})=q`.
Conjugation by `z` is a bijection from `[g]_G` to `[g]_G` (same class)
and from `gK` to `z g z^{-1} K = pi^{-1}(q)`, so
`|[g]_G cap pi^{-1}(q)| = |[g]_G cap gK| = r`.
(3) Summing (2) over the `|[pi(g)]_Q|` elements `q` of the quotient
class `[pi(g)]_Q` partitions `[g]_G` into fibers of equal size
`r`; hence `|[g]_G|=r |[pi(g)]_Q|`. Finally `S_{G,K}(g)` is a subgroup
of `G` containing `C_G(g)`, and `[g]_G cap gK` is a subset of `gK` of
cardinality `r`; since conjugation orbit inside a coset of size `|K|`,
`r<=|K|`. QED.
Consequences:
- When `r_{G,K}(g)=1`, the `G`-class of `g` meets every `K`-coset over
  `[pi(g)]_Q` in exactly one point (the "conjugacy lifting" condition
  in `results/atlas/conjugacy_growth_route.md`); then
  `|[g]_G|=|[pi(g)]_Q|` and classes do not merge across the kernel.
- The identity is the exact level-to-level fiber bookkeeping behind the
  cloud residual-loss bridge and the class-count transfer; it gives an
  upper bound `|[g]_G| <= |K| |[pi(g)]_Q|` and an exact tool for
  comparing ball class counts with quotient class counts.
**Audit:** proof uses only orbit-stabilizer and conjugation partitions;
valid for all finite `G` and normal `K`. Labelled PROVED.

### Corollary 38.2 (per-coset refinement via the class-fiber identity, 2026-12-17)
**Status: PROVED.** In the notation of Lemma 38 (extension
`1->M->E->H->1` with `M` abelian, cosets `C_h=pi^{-1}(h)` for `h in H`),
let `b_h=|B cap C_h|` and for `h!=1` let
`r_h = max_{g in C_h} r_{E,M}(g)`, where `r_{E,M}(g)` is the exact
fiber size from Lemma 43 (`|[g]_E cap C_h|`). Then `r_h <= |M|`, and
\[
E_{\mathrm{cl}}^E(B)\ \ge\ o_0(B)
  + \sum_{\substack{D\ne\{1\}\\ D \text{ met}}}
      \max_{h\in D}\left\lceil \frac{b_h}{r_h}\right\rceil,
\]
where the outer sum runs over nonidentity `H`-conjugacy classes `D` and
the inner max over `h in D` with `b_h>0` (or omit zero terms).
Proof. By Lemma 43, an `E`-conjugacy class over `D` meets each coset
`C_h` (`h in D`) in exactly `r_{E,M}(g)` elements for any `g` in that
class, hence at most `r_h` elements of `C_h`. The `b_h` ball elements in
`C_h` therefore lie in at least `ceil(b_h/r_h)` distinct `E`-classes
over `D`. Taking the max over `h in D` gives a valid lower bound for
classes over `D` meeting `B`; the identity term `o_0(B)` is handled as
in Lemma 38. QED. (Also valid without the max: sum over all `h != 1`
of `ceil(b_h/r_h)` is an upper? Careful: classes can meet several
cosets `C_h` in `D`, so summing over `h` can double count; only the max
over one coset is safe.)
**Audit:** the max-over-cosets prevents double counting across
different `h` in the same `H`-class `D`; using the exact fiber size
`r_{E,M}(g)` from Lemma 43 and `r_h<=|M|`. Labelled PROVED (a valid
refinement of Lemma 38 for ball mass concentrated on one coset of a
quotient class).

## Corollary 43.1 (general quotient coset-fiber screen, 2026-12-17)
**Status: PROVED** (generalizes Corollary 38.2 to arbitrary normal
kernels using Lemma 43). Let `G` be finite, `K normal in G`, `Q=G/K`,
`pi:G->Q`, and `B subset G` with `1 in B`. For each `Q`-conjugacy class
`D`, put
\[
r_D=\max\{r_{G,K}(g): \pi(g)\in D\}
\quad\text{where }r_{G,K}(g)=[S_{G,K}(g):C_G(g)]\le |K|,
\]
and for `q in D` let `b_{D,q}=|B\cap\pi^{-1}(q)|` (the number of ball
elements in the unique `K`-coset over `q`). Then
\[
E_{\mathrm{cl}}^G(B)\ \ge\
\sum_{D \text{ met by } \pi(B)}\ \max_{q\in D,\ b_{D,q}>0}
  \left\lceil \frac{b_{D,q}}{r_D}\right\rceil,
\]
where the sum runs over `Q`-conjugacy classes `D` with at least one
`b_{D,q}>0` (the identity class term is included; its coset is `K`).
Proof. Fix a `Q`-conjugacy class `D` met by `pi(B)` and `q in D`.
Every `G`-conjugacy class `C` whose image is `D` meets the coset
`pi^{-1}(q)` in exactly `r_{G,K}(g_C)` elements for any `g_C in C` by
Lemma 43 (this is independent of `q in D`). Hence each such class meets
`pi^{-1}(q)` in at most `r_D` elements. The `b_{D,q}` ball elements in
`pi^{-1}(q)` therefore lie in at least `ceil(b_{D,q}/r_D)` distinct
`G`-classes over `D`; taking the maximum over `q in D` gives a lower
bound for classes over `D` meeting `B`. Classes over distinct
`Q`-conjugacy classes `D` are disjoint, so summing over `D` gives the
stated bound. QED.
Special cases:
- `K` abelian and extension `1->M->E->H->1`: recovers Corollary 38.2
  with `r_h` replaced by the class-dependent `r_D` (the same proof
  applies with `r_D<=|M|`).
- `K=G`, `Q` trivial: single class `D={1}`, `r_D=max class size in G`,
  giving `E_cl^G(B)>=ceil(|B|/maxclass)`, i.e. Lemma 5(a).
- `K` central: `pi^{-1}(q)` is a coset; the screen captures central
  ball mass via exact class-fiber sizes.
- For any finite quotient family `Q=G/K`, the computation is finite:
  group the ball by quotient elements, compute `r_D`, and sum the
  ceilings; reaching `17` clears the family. This applies to arbitrary
  normal kernels (abelian, nilpotent, nonabelian) and non-fixed-free
  actions, unlike the exact fixed-free formula Lemma 37.
**Audit:** proof uses Lemma 43's exact fiber identity (which holds for
any normal kernel) and `max` over `q in D` to avoid double counting
across cosets of the same quotient class; distinct `D` are disjoint.
Labelled PROVED.

### Corollary 43.2 (central-kernel fiber formula, 2026-12-17)
**Status: PROVED.** Suppose `K <= Z(G)` is central. Then for every
`g in G`:
\[
S_{G,K}(g)=\{x in G : [x,g]\in K\},\qquad
r_{G,K}(g)=|\{[x,g]:x\in G\}\cap K|.
\]
Consequently the exact fiber size in Lemma 43 is the size of the image
of the commutator map `x |-> [x,g]` intersected with `K`:
\[
|[g]_G|\ =\ |\{[x,g]:x\in G\}\cap K|\cdot |[\pi(g)]_Q|,
\qquad Q=G/K,
\]
and `r_{G,K}(g) <= |K cap G'|`.
Proof. Since `K` is central, `x(gK)x^{-1}=(xgx^{-1})K=gK` iff
`x g x^{-1} g^{-1}=[x,g]\in K`, giving the description of `S`. On `S`,
the map `x |-> [x,g]` is a homomorphism to the abelian group `K`:
`[xy,g]=x[y,g]x^{-1}[x,g]=[y,g][x,g]` because `[y,g] in K` is central.
Its kernel is `{x:[x,g]=1}=C_G(g)`. Hence
`r_{G,K}(g)=|S/C_G(g)|=|\{[x,g]:x in S\}|=|\{[x,g]:x in G\}\cap K|`,
and `x g x^{-1}g^{-1}\in G'` shows the image lies in `K cap G'`. Lemma 43
then gives the class-size formula. QED.
Consequences:
- This makes the fiber factor `r_D` in Corollary 43.1 computable from
  the commutator map when the kernel is central, and strengthens the
  central additive lift Lemma 2: each element of `B cap K` contributes
  a separate class, while commutator fibers over nonidentity quotient
  classes are controlled by `|K cap G'|`.
- For a central extension with `K cap G'=1` (e.g. a central direct
  factor), every `r_{G,K}(g)=1`, so class size is preserved:
  `|[g]_G|=|[\pi(g)]_Q|`. AUDIT CLARIFICATION: this is NOT uniqueness
  of a `G`-class over a `Q`-class: for `G=Q x K` there are `|K|`
  `G`-classes over each `Q`-class, each meeting every `K`-coset in the
  `Q`-class in exactly one point. "Conjugacy lifting" here means
  `|[g]_G|=|[\pi(g)]_Q|` (fiber size one per coset), not a bijection of
  class sets.
**Audit:** the homomorphism property uses centrality of `K`; the image
is contained in `G'` because commutators lie in `G'`. No hidden
hypotheses beyond `K<=Z(G)`. Labelled PROVED.

## Lemma 44 (kernel class-fusion bound, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `N normal in G`, `B subset G`
with `1 in B`. Let `d_N(B)` be the number of `N`-conjugacy classes
contained in `N` that meet `B cap N` (conjugacy under `N` itself, not
under `G`). Then every `G`-conjugacy class contained in `N` is a union
of `N`-conjugacy classes, and conjugation by `G` permutes the set of
`N`-conjugacy classes in orbits of size at most `|G/N|` (since `N`
acts trivially on its own conjugacy classes). Therefore the number
`c_N(B)` of `G`-classes in `N` meeting `B` satisfies
\[
c_N(B)\ \ge\ \left\lceil \frac{d_N(B)}{|G/N|}\right\rceil,
\]
and hence by Lemma 35
\[
E_{\mathrm{cl}}^G(B)\ \ge\ E_{\mathrm{cl}}^{G/N}(\pi B)
  + \left\lceil \frac{d_N(B)}{|G/N|}\right\rceil -1.
\]
Proof. The set of `N`-conjugacy classes met by `B cap N` has size
`d_N(B)`. The quotient `G/N` acts by conjugation on this set (inner
conjugation by `N` is trivial on `N`-classes), so each orbit (which is
one `G`-class inside `N`) has size at most `|G/N|`. Therefore at least
`ceil(d_N(B)/|G/N|)` orbits, i.e. `G`-classes, are needed; then apply
Lemma 35. QED.

### Corollary 44.1 (nonabelian kernel class-count screen)
A quotient family `Q=G/N` with nonabelian kernel `N` is cleared when
\[
E_{\mathrm{cl}}^{G/N}(\pi B_8)
+\left\lceil \frac{d_N(B_8)}{|G/N|}\right\rceil -1\ \ge\ 17,
\]
where `d_N(B_8)` is the number of `N`-conjugacy classes met by the ball
elements lying in the kernel `N`. This is complementary to Lemma 42:
- Lemma 42 bounds many classes via large centralizer/center (weighted
  by class size inside `N` under `G`);
- Lemma 44 bounds them via many internal `N`-classes (divided by the
  outer fusion factor `|G/N|`).
For example, if `N` is a direct product of many nonabelian simple
factors or any kernel with a large number of `N`-classes hit by the
ball, this screen can reach 17 even when `C_G(N)` is small. In a normal
series with layers `K_i=N_i/N_{i-1}` in `H_i=G/N_{i-1}`, the same
estimate bounds each nonabelian layer term `c_i` by
`ceil(d_{K_i}(L_i)/|G/N_i|)=ceil(d_{K_i}(L_i)/|H_i/K_i|)` (NOT
`|G/N_{i-1}|`; that would be a weaker valid bound). The sharpened
Lemma 45 factor is `o_i=[H_i:K_i C_{H_i}(K_i)]`. If `N` is abelian,
`d_N(B)=|B cap N|` and the single-kernel form reduces to
`ceil(|B cap N|/|G/N|)`, the orbit-size bound.
**Audit:** proof is orbit-stabilizer for the action of `G/N` on the set
of `N`-conjugacy classes plus Lemma 35; no hidden hypotheses beyond
`N normal` and `1 in B`. Labelled PROVED.

## Lemma 45 (sharpened class-fusion factor via `N C_G(N)`, 2026-12-17)
**Status: PROVED** (sharpens Lemma 44 and interpolates with Lemma 42).
Let `G` be finite, `N normal in G`, `B subset G` with `1 in B`, and let
`d_N(B)` be the number of `N`-conjugacy classes contained in `N` that
meet `B cap N` (as in Lemma 44). Put
\[
o_N=[G: N C_G(N)],
\]
the index of the subgroup generated by `N` and the centralizer
`C_G(N)` (this is at most `|G/N|`). Then
\[
c_N(B)\ \ge\ \left\lceil\frac{d_N(B)}{o_N}\right\rceil,
\]
and therefore
\[
E_{\mathrm{cl}}^G(B)\ \ge\ E_{\mathrm{cl}}^{G/N}(\pi B)
  + \left\lceil\frac{d_N(B)}{o_N}\right\rceil -1.
\]
Proof. Conjugation by `G` permutes the set of `N`-conjugacy classes
contained in `N`. Every `n in N` acts trivially on this set because
inner automorphisms preserve `N`-conjugacy classes; every
`c in C_G(N)` fixes every element of `N`, hence every `N`-class. Thus
the action factors through `G/(N C_G(N))`, whose order is `o_N`, so
each `G`-orbit of `N`-classes has size at most `o_N`. The `d_N(B)`
classes met by `B` therefore occupy at least `ceil(d_N(B)/o_N)`
`G`-orbits, i.e. `G`-conjugacy classes inside `N`; Lemma 35 converts
this into the quotient bound. QED.
Remarks:
- Since `o_N=[G:N C_G(N)] <= |G/N|`, this is always at least as strong
  as Lemma 44 (replace `|G/N|` by the smaller `o_N`).
- For abelian `N`, `N<=C_G(N)`, so `N C_G(N)=C_G(N)` and
  `o_N=[G:C_G(N)]`; then `d_N(B)=|B cap N|` and the bound becomes
  `ceil(|B cap N| |C_G(N)|/|G|)`, exactly the orbit-size form of
  Lemma 42. Thus Lemma 45 unifies the internal-class and centralizer
  screens.
- For `N=G`, `N C_G(N)=G`, `o_N=1`, and `d_G(B)=c_G(B)=E_cl^G(B)`,
  so the bound is the tautological identity (as expected).
**Audit:** proof is orbit-stabilizer for the `G`-action on `N`-classes;
the kernel contains the subgroup generated by `N` and `C_G(N)`, so
orbit size is bounded by `o_N`. Valid for all finite `G` and normal `N`.
Labelled PROVED.

### Corollary 45.1 (unified kernel screen)
In any situation where both data are available, one has
\[
c_N(B)\ \ge\ \max\left\{
\left\lceil\frac{|B\cap N|\cdot |C_G(N)|}{|G|}\right\rceil,\
\left\lceil\frac{d_N(B)}{o_N}\right\rceil
\right\},
\]
and the quotient `Q=G/N` is cleared as soon as
`E_cl^{G/N}(pi B_8) + c_N(B)_lower - 1 >= 17` using either (or the max)
of the two proved lower bounds. For a normal-series layer
`K_i normal in H_i`, keep the centralizer term `ceil(|L_i||C_{H_i}(K_i)|/|H_i|)`
of Corollary 42.1 with denominator `|H_i|`, and take its maximum with
the Lemma 45 fusion term `ceil(d_{K_i}(L_i)/o_i)`, where
`o_i=[H_i:K_i C_{H_i}(K_i)]`. (Replacing `|H_i|` by `o_i` inside the
centralizer term is invalid and can only enlarge the unproved number.)

## Lemma 46 (normal-series layer class-function bound, 2026-12-17)
**Status: PROVED.** In the normal-series notation of Corollary 35.2,
`1=N_0 normal in N_1 normal in ... normal in N_r=G`,
`H_i=G/N_{i-1}`, `K_i=N_i/N_{i-1}` normal in `H_i`, let
`L_i = B_{i-1} cap K_i` be the ball elements lying in the kernel layer
(image in `H_i` of `B cap N_i`). For each `i` choose any family of class
functions `f_{i,1},...,f_{i,s_i}` on `H_i`, and let `t_i` be the number
of distinct tuples
`(f_{i,1}(x),...,f_{i,s_i}(x))` as `x` runs over `L_i`. Then
\[
t_i\ \le\ c_i,
\]
where `c_i` is the number of `H_i`-conjugacy classes contained in `K_i`
meeting `L_i`, and consequently
\[
E_{\mathrm{cl}}^G(B)\ \ge\ 1+\sum_{i=1}^{r}(t_i-1),
\]
and also
\[
E_{\mathrm{cl}}^G(B)\ \ge\ 1+\sum_{i=1}^{r}
\left(\max\{\,
t_i,\ 
\lceil |L_i|\,|C_{H_i}(K_i)|/|H_i|\rceil,\
\lceil d_{K_i}(L_i)/o_{K_i}^{H_i}\rceil
\,\}-1\right),
\]
where `d_{K_i}(L_i)` is the number of internal `K_i`-conjugacy classes
met by `L_i` and `o_{K_i}^{H_i}=[H_i:K_i C_{H_i}(K_i)]`.
Proof. If `x,y in L_i subset K_i` lie in the same `H_i`-conjugacy
class, then every class function on `H_i` takes the same value on
`x` and `y`; hence distinct tuples can only come from distinct
`H_i`-conjugacy classes inside `K_i` meeting `L_i`. Thus `t_i<=c_i`.
Applying Corollary 35.2 (telescoped Lemma 35) gives the first
inequality; the max version combines `c_i>=t_i` with the proved lower
bounds `c_i>=ceil(|L_i||C_{H_i}(K_i)|/|H_i|)` (Corollary 42.1) and
`c_i>=ceil(d_{K_i}(L_i)/o_{K_i}^{H_i})` (Lemma 45). QED.
This unifies Lemma 40 (class-function tuples) with the normal-series
layer calculus: on each kernel layer one may use orders, characters,
centralizer sizes, cycle types, or any other class functions on the
quotient group `H_i`, and combine with the centralizer/fusion mass
bounds. It clears a quotient family as soon as the summed layer
`(term_i - 1)` reaches 16 (so the right side reaches 17).
**Audit:** `t_i<=c_i` is immediate from class-function transport within
`K_i`; the max formula combines only proved lower bounds termwise
(each term bounds the same `c_i`, so taking max per layer is valid and
does not overcount across layers because the telescoping Lemma 35
applies to the actual `c_i`). Labelled PROVED.

## Lemma 47 (quotient class-size screen and class-2 p-group corollary, 2026-12-17)
**Status: PROVED.** Let `Q` be finite, `B subset Q` with `1 in B`, and
suppose every element of `B` has `Q`-conjugacy class of size at most
`M` (equivalently `|C_Q(x)| >= |Q|/M` for all `x in B`). Then
\[
E_{\mathrm{cl}}^Q(B)\ \ge\ \left\lceil \frac{|B|}{M}\right\rceil.
\]
Proof. The `|B|` elements lie in conjugacy classes each of size at most
`M`; distinct classes are disjoint, so at least `ceil(|B|/M)` of them
are met. QED. For a quotient `Q=G_m/N` with ball image `B_Q=pi(B_8)`,
if `M_Q=max_{x in B_Q}|[x]_Q|`, then
`E_cl^{G_m}(B_8)>=E_cl^Q(B_Q)>=ceil(|B_Q|/M_Q)` by Lemma 1.

### Corollary 47.1 (universal derived-class-size screen)
For ANY finite group `Q` and `x in Q`, the map from right cosets
`G/C_Q(x)` to `Q'` given by `g C_Q(x) |-> g x g^{-1} x^{-1}=[g,x]`
is well-defined (if `g'=g c` with `c in C_Q(x)`, then `g' x g'^{-1}x^{-1}
= g x g^{-1}x^{-1}`) and injective (equality implies
`g_2^{-1}g_1 in C_Q(x)`). Its image lies in `Q'`, so
`|[x]_Q|=[Q:C_Q(x)] <= |Q'|` for every finite group `Q` (not only
class-2 groups).
Hence for any ball image `B_Q=pi(B_8)`,
\[
E_{\mathrm{cl}}^Q(B_Q)\ \ge\ \left\lceil \frac{|B_Q|}{|Q'|}\right\rceil.
\]
In particular any quotient family (p-group or not) with
`|B_Q| > 16 |Q'|` is cleared. For class-2 `p`-groups this gives the
previous class-2 screen; for general groups it applies universally.
**Audit:** proof is a one-line class partition plus the injection of
cosets into `Q'` just proved; valid for all finite groups. (The earlier
claim that this held only in class 2 was too restrictive.) Labelled
PROVED.

## Lemma 48 (split cyclic-by-abelian exact class formula, 2026-12-17)
**Status: PROVED.** Let `E = M semidirect_A C_r` be a split extension
with `M` finite abelian, `C_r=<h>`, and conjugation action
`A=phi(h) in Aut(M)`. For `j in Z/rZ` put
`T_j = im(A^{-j}-1) <= M`, `tau_j=|T_j|` (`T_0=0`, `tau_0=1`).
Let `B subset E` be a symmetric ball with `1 in B`. Write
`B_j = B cap M h^j` and let `m_j` be the number of distinct `H`-orbits
on `M/T_j` met by the image of `B_j` in `M/T_j` (for `j=0`, the
`H`-orbits on `M` met by `B_0=B cap M`). Then
\[
E_{\mathrm{cl}}^E(B)\ =\ o_0(B)
  + \sum_{\substack{j=1,\ldots,r-1\\ B_j\ne\emptyset}} o_j(B),
\]
where `o_0(B)=m_0` and for `j!=0`, `o_j(B)=m_j` (the number of
`C_r`-orbits on `M/T_j` hit by `B_j`). Moreover each class over `h^j`
(`j!=0`) meets the coset `Mh^j` in at most `tau_j * r` elements, so
\[
o_j(B)\ \ge\ \left\lceil \frac{|B_j|}{\tau_j\,r}\right\rceil,
\qquad
o_0(B)\ \ge\ \left\lceil \frac{|B_0|}{r}\right\rceil,
\]
and
\[
E_{\mathrm{cl}}^E(B)\ \ge\
\left\lceil\frac{|B_0|}{r}\right\rceil
+\sum_{\substack{j=1,\ldots,r-1\\ B_j\ne\emptyset}}
\left\lceil\frac{|B_j|}{\tau_j\,r}\right\rceil.
\]
Proof. By Lemma 11 (split affine orbit formula), for the quotient
`H=C_r` (abelian, classes singletons), the `E`-classes over `h^j` are
in bijection with `C_H(h^j)=H`-orbits on `M/T_{h^j}=M/T_j`; over
`h^0=1` they are `H`-orbits on `M`. Counting how many of these orbits
are met by the corresponding ball slice `B_j` gives the exact first
formula. For a class over `h^j` (`j!=0`), the intersection with the
coset `Mh^j` has size `tau_j * |H-orbit on M/T_j| <= tau_j r`; hence
`|B_j|` elements hit at least `ceil(|B_j|/(tau_j r))` distinct orbits.
For `j=0`, an `H`-orbit on `M` has size at most `r`, giving
`ceil(|B_0|/r)`. Summing the disjoint `j`-slices gives the lower
bound. QED.
This gives an exact and a lower-bound screen for the whole family of
split cyclic-by-abelian quotients `M semidirect C_r`, including cyclic
affine and unipotent-block groups; it is the cyclic specialization of
Lemma 38/Corollary 38.2 with the exact `T_j`-sizes. The screen clears
the quotient when the sum of ceilings is `>=17`.
**Audit:** exact formula is Lemma 11 applied to `H=C_r`; the class-intersection
size uses `|H-orbit|<=r` and the factor `tau_j`. No hidden hypotheses beyond
the split cyclic structure, `M` abelian, and `1 in B`. Labelled PROVED.

## Lemma 49 (power-map / conjugation-equivariant class-function screen, 2026-12-17)
**Status: PROVED.** Let `Q` be finite, `B subset Q` with `1 in B`, and let
`w_1,...,w_s:Q->Q` be maps that are equivariant under conjugation:
`w_i(gxg^{-1}) = g w_i(x) g^{-1}` for all `g,x in Q` (for example
`w_i(x)=x^m` for any integer `m`, or any word in `x` in a one-generator
group; all one-variable group words reduce to powers). Let
`f_{i,j}` be class functions on `Q`. Then every tuple
`(f_{i,j}(w_i(x)))_{i,j}` is constant on `Q`-conjugacy classes, and
\[
E_{\mathrm{cl}}^Q(B)\ \ge\
\#\bigl\{(f_{i,j}(w_i(b)))_{i,j}: b in B\bigr\}.
\]
Proof. If `y=g b g^{-1}`, then by equivariance
`w_i(y)=g w_i(b) g^{-1}`, and since `f_{i,j}` are class functions,
`f_{i,j}(w_i(y))=f_{i,j}(w_i(b))` for all `i,j`. Distinct tuples force
distinct conjugacy classes. QED.
Examples of valid tuples on a quotient ball image:
- the **power-order profile**
  `(ord(b), ord(b^2), ..., ord(b^r))`;
- the **power-centralizer profile**
  `( |C_Q(b)|, |C_Q(b^2)|, ... )`;
- cycle types of powers `b^m` in any permutation representation;
- any character values `chi(b^m)` on powers (combining Lemma 40 with
  power maps).
This is a formal extension of Lemma 40 (which is the case `w_i=id`);
it gives finer quotient family screens for groups where elements have
the same order/character values but their power structure separates
conjugacy classes (e.g. nilpotent quotients with distinct power layers).
**Audit:** conjugation equivariance of powers/one-variable words is
elementary; class-function transport gives the bound. Valid for all
finite `Q`, no hidden hypotheses. Labelled PROVED.

## Lemma 50 (kernel-plus-quotient class-function lift, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `N normal in G`, `Q=G/N`,
`pi:G->Q`, and `B subset G` with `1 in B`. Let `F={f_1,...,f_r}` be any
family of class functions on `Q`, and let `t_F(B)` be the number of
distinct tuples
`(f_1(pi(b)),...,f_r(pi(b)))` as `b` runs over `B`. Let `c_N(B)` be the
number of `G`-conjugacy classes contained in `N` meeting `B` (as in
Lemma 35). Then
\[
E_{\mathrm{cl}}^G(B)\ \ge\ c_N(B)\ +\ t_F(B)\ -\ 1.
\]
Proof. The `Q`-conjugacy classes met by `pi(B)` number at least
`t_F(B)` (distinct class-function tuples force distinct `Q`-classes).
Over the identity `Q`-class there are exactly `c_N(B)` `G`-classes
meeting `B`; each other `Q`-class met by `pi(B)` has at least one
preimage `G`-class meeting `B` (Lemma 1). Hence
`E_cl^G(B) >= c_N(B) + (number of nonidentity Q-classes met) >=
c_N(B) + t_F(B) - 1` (the identity `Q`-class is one of the
`t_F(B)` distinguished tuples, or at least among the met classes).
QED.
Combining with the proved kernel lower bounds gives the unified
screen
\[
E_{\mathrm{cl}}^G(B)\ \ge\ t_F(B)-1\ +\
\max\left\{
\left\lceil\frac{|B\cap N||C_G(N)|}{|G|}\right\rceil,\
\left\lceil\frac{d_N(B)}{o_N}\right\rceil
\right\}.
\]
The choice `F` can be any class functions on `Q`: element orders,
centralizer sizes, characters, cycle types, power-map tuples
(Lemma 49), etc. Taking the full character table `F` recovers
`t_F(B)=E_cl^Q(pi(B))` and Lemma 35. Thus this is a flexible
quotient-family screen: one need not know the full quotient class
count, only a separating tuple on the ball image, plus a kernel lower
bound.
**Audit:** direct fibre count over quotient classes; uses only
Lemma 1 (surjectivity onto quotient classes) and the definition of
`t_F` as a class-function tuple. Labelled PROVED.

## Lemma 51 (internal class-function fusion screen, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `N normal in G`, `Q=G/N`,
`B subset G` with `1 in B`, and
`o_N=[G:N C_G(N)] <= |G/N|` as in Lemma 45. Let `F` be any family of
class functions on `N` (e.g. orders, characters of `N`, centralizer
sizes in `N`, power-map tuples inside `N`), and let `t_F^N(B)` be the
number of distinct tuples
`(f(e))_{f in F}` as `e` runs over the elements of `B cap N` for which
`e` is viewed as an element of `N` (equivalently `f(e)` for
`f in F`). Then
\[
d_N(B)\ \ge\ t_F^N(B),
\qquad
c_N(B)\ \ge\ \left\lceil \frac{t_F^N(B)}{o_N}\right\rceil,
\]
and, combining with Lemma 50 and Lemma 45,
\[
E_{\mathrm{cl}}^G(B)\ \ge\
t_Q(B)-1+\left\lceil\frac{t_F^N(B)}{o_N}\right\rceil,
\]
where `t_Q(B)` is the number of distinct tuples of any chosen class
functions on `Q=G/N` evaluated on `pi(B)`.
Proof. Every `f in F` is constant on `N`-conjugacy classes of `N`, so
two elements of `B cap N` in the same `N`-conjugacy class have the same
`F`-tuple; hence `t_F^N(B) <= d_N(B)` (the number of `N`-classes met
by `B cap N`). Lemma 45 gives `c_N(B) >= ceil(d_N(B)/o_N) >=
ceil(t_F^N(B)/o_N)`. Finally Lemma 50 with quotient class functions
gives `E_cl^G(B) >= c_N(B)+t_Q(B)-1`, yielding the displayed combined
bound. QED.
This is useful for nonabelian kernels `N` where the full internal class
count `d_N(B)` is hard, but a class-function tuple (e.g. element orders
or character values in `N`) separates many `N`-classes inside the
kernel ball slice; dividing by the outer fusion index `o_N` gives a
proved quota. Taking all irreducible characters of `N` makes
`t_F^N(B)=d_N(B)`. Labelled PROVED.
**Audit:** direct from Lemma 45 and Lemma 50; `f in F` class functions
on `N` (not on `G`) are constant on `N`-conjugacy classes, so
`t_F^N<=d_N`; no extra hypotheses.

## Lemma 52 (class-function-stratified class-size bound, 2026-12-17)
**Status: PROVED.** Let `Q` be finite, `B subset Q` with `1 in B`, and
let `F` be a family of class functions on `Q`. Partition `B` by the
distinct `F`-tuples:
`B = disjoint_union_{u in U} B_u`, where
`B_u={b in B : (f(b))_{f in F}=u}`. For each `u` let `M_u` be an
upper bound on `|[x]_Q cap B_u|` (or simply on the class size `|[x]_Q|`)
for `x in B_u`. Then
\[
E_{\mathrm{cl}}^Q(B)\ \ge\
\sum_{u\in U}\left\lceil \frac{|B_u|}{M_u}\right\rceil.
\]
Proof. Every `Q`-conjugacy class has a well-defined `F`-tuple because
the `f in F` are class functions; hence a class met by `B` lies wholly
in one stratum `B_u`. The `|B_u|` elements of `B_u` are covered by the
classes meeting `B_u`, each of which intersects `B_u` in at most `M_u`
elements; hence at least `ceil(|B_u|/M_u)` distinct classes meet `B_u`.
Summing over the disjoint strata `u` (classes from different strata are
distinct) gives the bound. QED.
Special cases:
- `F` empty (single stratum): `E_cl^Q(B) >= ceil(|B|/M)`, Lemma 47.
- If `F` separates all conjugacy classes on `B`, each `B_u` is a single
  class intersection and `sum_u ceil(|B_u|/M_u)` recovers
  `E_cl^Q(B)` when `M_u>=|B_u|`.
- For quotient `Q=G_m/N`, applying Lemma 52 to `B_Q=pi(B_8)` gives a
  stratified class-size screen: different character/order/power-profile
  strata are counted separately, which is sharper than the global
  class-size bound when one stratum has small classes and another large
  classes. One may use `M_u=|Q|/|C_Q(x_u)|` for a representative
  `x_u in B_u`, or the max class size in `Q`.
**Audit:** proof uses only that class functions are constant on classes
and the partition identity for distinct tuples. Labelled PROVED.

### Corollary 52.1 (stratified kernel-plus-quotient lift, 2026-12-17)
**Status: PROVED.** In the setting of Lemma 52 on a quotient
`Q=G/N` with `pi:G->Q` and ball `B subset G`, suppose `F` is a family
of class functions on `Q`, and for each `F`-tuple value `u` let
`B^Q_u = pi(B) cap {F-tuple=u}` and let `M_u` bound the intersection of
any `Q`-conjugacy class with `B^Q_u` (or bound the class size). Then
\[
E_{\mathrm{cl}}^G(B)\ \ge\ c_N(B)-1
  +\sum_{u\in U}\left\lceil\frac{|B^Q_u|}{M_u}\right\rceil.
\]
Equivalently, replacing the quotient term by the stratified Lemma 52
bound and the kernel term by any of the proved lower bounds on
`c_N(B)` (Lemma 42, Lemma 45, or Lemma 51 internal class-function
tuples) gives a single stratified quotient-family screen:
\[
E_{\mathrm{cl}}^G(B)\ \ge\
\max\bigl\{\text{kernel lower bounds for }c_N(B)\bigr\}-1
+\sum_{u\in U}\left\lceil\frac{|B^Q_u|}{M_u}\right\rceil.
\]
Proof. Lemma 35 gives
`E_cl^G(B) >= E_cl^Q(pi(B)) + c_N(B)-1`; Lemma 52 applied to the ball
image `pi(B)` with class functions `F` gives
`E_cl^Q(pi(B)) >= sum_u ceil(|B^Q_u|/M_u)`. Combine. QED.
**Audit:** direct combination of Lemma 35 and Lemma 52; each term is a
proved lower bound for the corresponding quantity, so taking the max
over kernel lower bounds is valid. Labelled PROVED.

## Lemma 53 (abelian-by-abelian extension exact affine-orbit formula, 2026-12-17)
**Status: PROVED** (generalizes Lemma 48 to non-split extensions and
Lemma 37 in the fixed-free case). Let
`1 -> M -> E --pi--> H -> 1`
be any finite extension (split or non-split) with BOTH `M` and `H`
abelian. Let `phi:H -> Aut(M)` be the induced conjugation action and
for `h in H` put `T_h=im(phi(h^{-1})-1) <= M`, `tau_h=|T_h|`, and
`tau_1=1`. Since `M` is abelian, conjugation by `M` on the coset
`C_h=pi^{-1}(h)` has orbits of size `tau_h` (the translates of a fixed
point by `T_h`), so it acts trivially on `M/T_h` after identifying
`C_h` with `M` via a chosen base point (up to the `T_h` quotient).
Conjugation by a lift `x in E` of `c in H` maps `C_h` to
`C_{c h c^{-1}}=C_h` (since `H` is abelian), and changing the lift by
an element of `M` changes the induced map on `M/T_h` by a
`M`-conjugation, which is trivial on `M/T_h`; hence `H` acts by affine
maps on `M/T_h`. Then the `E`-conjugacy classes lying over `h` are in
bijection with the `H`-orbits of this affine action on `M/T_h`.
Consequently, for any ball `B subset E` with `1 in B`,
\[
E_{\mathrm{cl}}^E(B)\ =\ \sum_{h\in H} o_h(B),
\]
where for each `h in H`, `o_h(B)` is the number of the above
`H`-orbits on `M/T_h` whose `M`-conjugacy lifts inside `C_h` meet `B`
(i.e. the orbits hit by the image of `B cap C_h` in the quotient
`M/T_h`). In particular, if `n_h=|B cap C_h|` and `n_h>0`,
\[
o_h(B)\ \ge\ \left\lceil\frac{n_h}{\tau_h\,|H|}\right\rceil,
\]
because each `E`-class over `h` meets the coset `C_h` in
`tau_h * (size of H-orbit on M/T_h) <= tau_h |H|` elements. Hence
\[
E_{\mathrm{cl}}^E(B)\ \ge\ \sum_{h\in H}\left\lceil
\frac{|B\cap C_h|}{\tau_h\,|H|}\right\rceil,
\]
where the sum may omit terms with `B cap C_h=empty`.
Proof. The first paragraph establishes the orbit bijection: any
`E`-conjugator preserving the coset `C_h` has image `c in H` (all `c`
preserve `C_h` as `H` abelian), and modulo `M`-conjugation its action on
`C_h` is the affine action on `M/T_h` just defined. Distinct `M`-orbits
meet `H`-orbits according to this action; `M`-orbits have size `tau_h`.
Counting the orbits hit by `B` gives the exact formula. For the bound,
an `E`-class over `h` is a union of at most `|H|` `M`-orbits (an
`H`-orbit in `M/T_h`), each of size `tau_h`, so its intersection with
`C_h` has at most `tau_h |H|` elements; covering `n_h` ball elements
gives the ceiling. QED.
Remarks:
- If `H` is cyclic and `E` splits, this reduces to Lemma 48 (with
  `o_h` the `C_r`-orbits; here `H`-orbits coincide with `C_H(h)`-orbits
  because `H` is abelian); if the action is fixed-point-free
  (`T_h=M` for `h!=1`), `M/T_h` is a point for `h!=1` so `o_h=1` for
  each such met `h`, recovering the exact formula of Lemma 37 for
  abelian `H`.
- For `h=1`, `T_1=0`, `M/T_1=M`, and `o_1(B)` is the number of
  `H`-orbits on `M` met by `B cap M` (the identity-coset term).
**Audit:** proof uses only the extension group law, `M,H abelian`, and
the well-definedness of the affine `H`-action on `M/T_h`; no splitting
assumption. The orbit bijection and class-size bound are exact. Labelled
PROVED.

## Lemma 54 (Sylow-product class-tuple screen for nilpotent quotients, 2026-12-17)
**Status: PROVED.** Let `Q` be finite nilpotent, so
`Q = product_{p in S} Q_p` is the direct product of its Sylow
`p`-subgroups (each `Q_p` characteristic). Let `B subset Q` with
`1 in B`, write `b=(b_p)_p` and `pi_p:Q->Q_p`. Then the tuple of Sylow
conjugacy classes
\[
\tau(b)=([b_p]_{Q_p})_{p\in S}
\]
is constant on `Q`-conjugacy classes, hence
\[
E_{\mathrm{cl}}^Q(B)\ \ge\
\#\{\,([b_p]_{Q_p})_{p\in S}:b\in B\,\}.
\]
In particular, if `B` contains a product subset `product_p B_p` with
`B_p subset Q_p`, then
\[
E_{\mathrm{cl}}^Q(B)\ \ge\ \prod_{p\in S}E_{\mathrm{cl}}^{Q_p}(B_p).
\]
Proof. In a direct product, `Q`-conjugacy classes are products of
`Q_p`-conjugacy classes (conjugation is coordinatewise). Hence the
tuple `tau(b)` is a conjugacy invariant and two elements with distinct
tuples cannot be conjugate; the product ball bound follows by taking
`B=product B_p`, for which the number of distinct tuples equals the
product of the coordinate class counts. QED.
This strengthens the class-function/ joint quotient screen for
nilpotent quotient families (including finite `p`-groups as the
one-factor case) by separating the Sylow factors: if any Sylow factor
ball has many classes, or the tuple count on the ball reaches 17, the
quotient family is cleared. It combines with the central-series
(Lemmas 33-34), class-size (Lemma 47) and Frattini (Corollary 34.1)
screens.
**Audit:** proof is the direct-product class formula and conjugacy
transport; no hidden hypotheses beyond finite nilpotent `Q` (so Sylow
subgroups commute and form a direct product) and `1 in B`. Labelled
PROVED.

## Lemma 55 (abelian-root commutator screen, 2026-12-17)
**Status: PROVED.** Let `G_m` be a level quotient generated by the
reduced state actions `s_1,...,s_g`, with root output group
`P=G_1` abelian. Let `B=B_8(G_m)` and let `q_comm` be the number of
distinct `G_m`-conjugacy classes of nonidentity elements of
`ker(pi:G_m->P)` that are represented by a commutator word
`[s_i^{\epsilon},s_j^{\delta}]` of length `4` (or any shorter/thinner
commutator word in the state generators) and hence lie in
`B_4 subset B_8`. Then
\[
E_{\mathrm{cl}}^{G_m}(B)\ \ge\ E_{\mathrm{cl}}^P(B_8(P)) + q_{\mathrm{comm}}.
\]
In particular:
- If `E_cl^P(B_8(P))=16` and `G_m` is nonabelian, `q_comm>=1` makes
  `E_cl^{G_m}(B)>=17`: no counterexample with abelian root group and
  tight root budget exists.
- If all reduced state actions commute pairwise in `G_m`, then `G_m`
  is abelian and `E_cl^{G_m}(B)=|B|>=122>16` whenever `beta(8)>0.6`
  (Lemma 3), so the candidate is already cleared.
- More generally every distinct `G_m`-conjugacy class of commutator
  words in `ker(pi) cap B_8` contributes one unit to the budget
  `16-E_P`: `q_comm <= 16-E_P`.
Proof. Since `P` is abelian, every commutator `[x,y]` in `G_m` maps
trivially to `P`, hence lies in `ker(pi)`. Any nonidentity commutator
`[s_i,s_j]` of state generators is a word of length `4` in the
symmetric generating set, hence lies in `B_4 subset B_8 cap ker(pi)`.
Let `c_{ker}(B)` be the number of `G_m`-classes inside `ker(pi)`
meeting `B`; it includes the identity class plus at least `q_comm`
nonidentity classes, so `c_{ker}(B)>=1+q_comm`. Lemma 35 with `N=ker(pi)`
gives
`E_cl^{G_m}(B) >= E_cl^P(pi B) + c_{ker}(B)-1 >= E_cl^P(B_8(P))+q_comm`.
If all state actions commute pairwise, the generated group `G_m` is
abelian, so Lemma 3 gives `E_cl=|B|`; with `beta>0.6` at `R=8`,
`|B_8|>=122>16`. QED.
This is the quotient-level commutator screen for abelian-root automata
(cyclic-root seeds, abelian root actions); it uses the commutator
classes in the kernel as explicit budget consumers. The same argument
applies to any family of short kernel words `w` in the state generators
with `pi(w)=1`: each distinct `G_m`-class of such words in `B_8` is a
budget unit.
**Audit:** proof uses only `P` abelian => commutators in kernel,
Lemma 35 kernel lift, and Lemma 3; no hidden hypotheses. Labelled
PROVED.

## Lemma 56 (lifted root-normal-subgroup screen, 2026-12-17)
**Status: PROVED.** Let `pi:G_m->P` be the root quotient, `R normal in P`,
and `N=pi^{-1}(R) normal in G_m` (so `G_m/N ≅ P/R` by the isomorphism
theorem). Let `B subset G_m` be a ball with `1 in B`. Then under `pi`
and the quotient `G_m->G_m/N ≅ P/R`,
\[
E_{\mathrm{cl}}^{G_m}(B)\ \ge\
E_{\mathrm{cl}}^{P/R}\bigl(\pi_{P/R}(\pi(B))\bigr)
  + c_N(B)-1,
\]
where `c_N(B)` is the number of `G_m`-conjugacy classes contained in `N`
meeting `B`. Replacing `c_N(B)` by any of the proved bounds yields
explicit screens:
\[
c_N(B)\ \ge\
\max\left\{
\left\lceil\frac{|B\cap N|\,|C_{G_m}(N)|}{|G_m|}\right\rceil,\
\left\lceil\frac{d_N(B)}{o_N}\right\rceil,\
\left\lceil\frac{t_F^{N}(B)}{o_N}\right\rceil
\right\},
\]
with `o_N=[G_m:N C_{G_m}(N)]`, `d_N(B)` internal `N`-class count, and
`t_F^N(B)` internal class-function tuples (Lemmas 42, 45, 51).
Proof. Apply Lemma 35 to the normal subgroup `N` of `G_m` and quotient
`G_m/N ≅ P/R`, noting `pi_{P/R} o pi` is the quotient map
`G_m -> G_m/N` and its image of `B` is `pi_{P/R}(pi(B))`. The lower
bounds for `c_N(B)` are Lemmas 42, 45, 51. QED.
Special cases:
- `R=1`: `N=ker(pi)`, recovers the kernel lift Lemma 35 and the
  root-image reduction.
- `R=P`: quotient trivial, recovers the tautological class count.
- `R=P'` (when `P` nonabelian): `P/P'` is abelian, so
  `E_cl^{P/P'}(pi_{P^{ab}}(pi(B)))=|pi_{P^{ab}}(pi(B))|`, giving the
  **root-derived preimage screen**:
  \[
  E_{\mathrm{cl}}^{G_m}(B)\ \ge\
  |\pi_{P^{ab}}(\pi(B))|+c_{N}(B)-1,\qquad N=\pi^{-1}(P').
  \]
  Thus any ball elements whose roots lie in the derived subgroup `P'`
  produce kernel-preimage classes bounded by the centralizer/fusion
  estimates, adding to the abelian root-quotient classes.
- Any characteristic subgroup of `P` (center, derived series, Frattini,
  nilpotent layers) can be used as `R`, giving a normal-series screen
  adapted to the root permutation group `P`.
**Audit:** direct application of Lemma 35 to the normal preimage
`N=pi^{-1}(R)` and the standard isomorphism `G_m/N ≅ P/R`; the lower
bounds for `c_N(B)` are already proved lemmas. No hidden hypotheses.
Labelled PROVED.

### Corollary 47.2 (extraspecial / small-derived class-2 p-group screen, 2026-12-17)
**Status: PROVED.** Let `Q` be a finite class-2 `p`-group (`Q'<=Z(Q)`)
with ball image `B_Q=pi(B_8)`, `a=|pi_{Q/Q'}(B_Q)|`, and
`b=|B_Q cap Q'|`. Then the two independent proved lower bounds
\[
E_{\mathrm{cl}}^Q(B_Q)\ \ge\ \left\lceil\frac{|B_Q|}{|Q'|}\right\rceil
\quad\text{(Corollary 47.1)},\qquad
E_{\mathrm{cl}}^Q(B_Q)\ \ge\ a+b-1
\quad\text{(Corollary 33.1)}
\]
both hold; clearing as soon as either reaches `17`. In particular:
- for an **extraspecial** `p`-group `Q` (|Q'|=|Z(Q)|=p, class 2),
  `|Q'|=p`, so the first screen is
  `ceil(|B_Q|/p)>=17` (i.e. `|B_Q|>16p`), and the second uses the
  `p`-element derived intersection `b`;
- for any class-2 `p`-group with small commutator subgroup `|Q'|=m`,
  a ball image with more than `16m` elements is cleared by the
  class-size screen, independently of the derived-intersection screen;
- both bounds are valid simultaneously, so the maximum is the proved
  lower bound, and no relation between `a,b` and `|B_Q|` is assumed
  beyond `1 in B_Q`.
**Audit:** direct specialization of Corollary 47.1 and Corollary 33.1
to class-2 `p`-groups; both hypotheses (`Q'<=Z(Q)`) hold in class 2.
Labelled PROVED.

## Lemma 57 (direct-power / wreath-base internal class screen, 2026-12-17)
**Status: PROVED.** Let `Q` be a finite group with a normal subgroup
`N ≅ A^r` (direct product of `r` copies of a finite group `A`), quotient
`H=Q/N`, and let `o_N=[Q:N C_Q(N)]` as in Lemma 45. For a ball
`B subset Q` with `1 in B`, the `N`-conjugacy classes of `N=A^r` are
exactly the `r`-tuples of `A`-conjugacy classes of the coordinates:
\[
N\text{-class of }(a_1,\ldots,a_r)
\ \leftrightarrow\ ([a_1]_A,\ldots,[a_r]_A).
\]
Let `d_N(B)` be the number of `N`-conjugacy classes met by `B cap N`
(equivalently the number of distinct coordinate `A`-class tuples of the
elements of `B cap N`). Then
\[
c_N(B)\ \ge\ \left\lceil\frac{d_N(B)}{o_N}\right\rceil,
\qquad
E_{\mathrm{cl}}^Q(B)\ \ge\ E_{\mathrm{cl}}^H(\pi B)
  + \left\lceil\frac{d_N(B)}{o_N}\right\rceil -1.
\]
In particular, if `B cap N` contains a product subset
`B_1 x ... x B_r` with `B_i subset A`, then
\[
d_N(B)\ \ge\ \prod_{i=1}^{r} E_{\mathrm{cl}}^A(B_i),
\]
so the quotient is cleared whenever
\[
E_{\mathrm{cl}}^H(\pi B)+\left\lceil
\frac{\prod_i E_{\mathrm{cl}}^A(B_i)}{o_N}\right\rceil-1\ \ge\ 17.
\]
Proof. Conjugation in a direct product is coordinatewise, so the
`N`-conjugacy class of `(a_1,\ldots,a_r)` is the product of the
`A`-classes `[a_i]_A`; hence `d_N(B)` counts distinct coordinate class
tuples. Lemma 45 gives the bound on `c_N(B)`, Lemma 35 gives the
quotient lift, and a product subset gives at least the product number
of distinct coordinate class tuples by choosing an element in each
class-tuple. QED.
This is the proved screen for wreath-base quotient families
`Q=(A^r) semidirect H` and direct-power normal layers in towers: the
internal class count `d_N(B)` reduces to coordinate `A`-class tuples
instead of `A^r`-classes, and only the outer fusion factor `o_N`
divides it. For `r=1` it recovers the Lemma 44/45 kernel-fusion screen
for a normal copy of `A`.
**Audit:** proof uses the direct-product conjugacy formula,
Lemma 45 and Lemma 35; no hidden hypotheses beyond `N≅A^r` normal and
`1 in B`. Labelled PROVED.

## Theorem 58 (quotient-family master screen, 2026-12-17)
**Status: PROVED** (finite synthesis of the proved quotient-level
lemmas). Let `Q` be any finite quotient of a level quotient `G_m`
(via `pi:G_m->Q`) and let `B_Q=pi(B_8) subset Q`. Then
`E_cl^{G_m}(B_8) >= E_cl^Q(B_Q)`, and the quotient family is cleared
(`E_cl>=17`) as soon as ANY of the following proved lower bounds
reaches 17:
1. **Quotient class-function tuples** (Lemmas 40, 49):
   `#` distinct tuples of orders, centralizer sizes, characters, cycle
   types, power-map profiles on `B_Q`.
2. **Abelian quotient / Frattini image** (Lemmas 30, 34.1, 56):
   `|pi_A(B_Q)|` for any abelian quotient `A=Q/N`, in particular
   `|pi_{Q/Q'}(B_Q)|` and `|pi_{Q/Phi(Q)}(B_Q)|` for p-groups.
3. **Normal-series layer sum** (Corollaries 35.2, 42.1, 46, Lemma 57):
   `1 + sum_i (max{ceil(|L_i||C_{H_i}(K_i)|/|H_i|),
   ceil(d_{K_i}(L_i)/o_{K_i}), t_{F_i}^{layer}(L_i)} - 1)`
   over any normal series (upper/lower/exponent-p central, derived,
   Fitting, root-subgroup preimage).
4. **Fixed-point-free affine exact formulas** (Lemmas 37, 48, 53):
   `n_nonid(B_Q) + o_0(B_Q)` for split/non-split abelian-kernel
   extensions with fixed-point-free action; cyclic/abelian quotient
   affine orbit counts.
5. **General abelian-kernel / coset-fiber bounds** (Lemma 38,
   Corollaries 38.2, 43.1): for abelian kernels
   `o_0(B_Q)+sum_{D!=1} max_q ceil(b_{D,q}/r_D)`; for arbitrary normal
   kernels use the full Corollary 43.1 sum over ALL quotient classes
   including `D={1}`, i.e. `sum_D max_{q in D} ceil(b_{D,q}/r_D)`.
6. **Class-size / stratified screens** (Lemmas 47, 52,
   Corollaries 47.1, 47.2, 52.1):
   `sum_u ceil(|B_u|/M_u)` per class-function stratum; for class-2
   p-groups `max(ceil(|B_Q|/|Q'|), |pi_ab(B_Q)|+|B_Q cap Q'|-1)`.
7. **Joint quotient / product screens** (Lemmas 39, 54):
   `#` distinct tuples of classes in a direct/Sylow/subdirect product;
   product of coordinate class counts on product balls.
8. **Kernel-orbit / fusion screens** (Lemmas 41, 42, 44, 45, 51, 57):
   `E_cl^{Q/N}(B)+ceil(...)-1` with kernel classes bounded by
   centralizer weights, internal class counts, internal class-function
   tuples, or direct-power coordinate tuples.
9. **Source-level root screens** (Lemmas 55, 56): abelian-root
   commutator classes in `ker(pi)` and lifted root-normal-subgroup
   preimages.
10. **Class-function stratified kernel-plus-quotient lift**
    (Lemmas 50, 51, Corollary 52.1):
    `t_Q(B)-1 + ceil(t_F^N(B)/o_N)` and its stratum-wise version.
All ten are proved bounds for the SAME quantity `E_cl^{G_m}(B_8)` (or
for its quotient image `E_cl^Q(B_Q)`), so the maximum of all applicable
bounds is a valid proved lower bound; no mutual compatibility is needed.
**Corollary 58.1 (quotient counterexample normal form).** Any surviving
quotient-level counterexample family (`E_cl(B_8)<=16`) must
simultaneously have all ten screen values `<=16` for every quotient
`Q` of every level `G_m`: its ball images must have at most 16 distinct
class-function tuples, abelian/Frattini images, normal-series layer
sums, fixed-free affine class sums, coset-fiber ceilings, stratified
class-size sums, direct/Sylow class tuples, kernel-fusion quotas, and
root-preimage terms. This is the explicit finite list of algebraic
conditions a quotient must satisfy to remain a candidate.
**Audit:** every numbered ingredient is a proved lemma/corollary with
its own audit entry; this theorem only takes their maximum. Labelled
PROVED (synthesis, no new analytic claim beyond the listed lemmas).

### Corollary 53.1 (exact class-2 affine-translation formula, 2026-12-17)
**Status: PROVED.** Let `Q` be a finite nilpotency-class-2 group: then
`M=Q'` is abelian and central (`M<=Z(Q)`), `H=Q/M` is abelian, so
Lemma 53 applies with trivial linear action `phi=1`. For `h in H`
choose a lift `x_h in Q`; define
\[
B_h=\{[x,x_h]:x\in Q\}\ \le\ M.
\]
This is well-defined and a subgroup: changing `x_h` by `M` does not
change commutators (as `M` is central), and `[x_1x_2,x_h]=
[x_1,x_h][x_2,x_h]` because commutators lie in the abelian `M`. The
action of `H` on `M/T_h=M` in Lemma 53 is translation by `B_h`, so the
`Q`-conjugacy classes over `h` correspond bijectively to the cosets of
`B_h` in `M`; equivalently, a class over `h` has intersection with the
coset `C_h=pi^{-1}(h)` of size `|B_h|` (and `B_1={0}` gives singleton
central classes). Therefore, for any ball `B subset Q` with `1 in B`,
\[
E_{\mathrm{cl}}^Q(B)\ =\ \sum_{h\in H} o_h(B),
\]
where `o_h(B)` is the number of `B_h`-cosets in `M` whose corresponding
class slice meets `B cap C_h`. In particular, if `n_h=|B cap C_h|`,
\[
E_{\mathrm{cl}}^Q(B)\ \ge\
|B\cap M|+\sum_{\substack{h\ne1\\ n_h>0}}
\left\lceil\frac{n_h}{|B_h|}\right\rceil,
\]
and the quotient is cleared when this sum is `>=17`. (For `h=1`,
`|B_1|=1` and the term is `|B cap M|` exactly.)
Proof. Apply Lemma 53 with `M=Q'` and `H=Q/Q'`; `T_h=im(phi(h^{-1})-1)=0`
so `tau_h=1`; the affine translation is the commutator map above, whose
image is `B_h`. Counting cosets gives the exact formula; each coset
class meets `C_h` in `|B_h|` elements, giving the ceiling lower bound.
QED.
This is a sharper exact class-2 formula than the cruder screens
Corollary 33.1/47.1: it separates the nontrivial commutator cosets
`B_h` by their actual sizes and counts the central-ball elements in
`B cap M` individually. It applies to all class-2 `p`-groups and
class-2 quotients of level groups (Heisenberg/extraspecial type).
**Audit:** direct specialization of Lemma 53 plus the verification that
`B_h` is a subgroup of central `M` (bilinearity of commutators in class
2); no hidden hypotheses. Labelled PROVED.

### Corollary 53.2 (stratified class-2 coset screen, 2026-12-17)
**Status: PROVED.** In the class-2 setting of Corollary 53.1, for
`h in H=Q/Q'`, `h!=1`, the coset `C_h=pi^{-1}(h)=M x_h` is identified
with the abelian group `M/B_h` by sending `m x_h |-> m+B_h`. For any
family `F_h` of class functions on the abelian group `M/B_h` (e.g.
element orders, characters of `M/B_h`, power-map profiles), let
`t_h(B)` be the number of distinct `F_h`-tuples on the images of
`B cap C_h` in `M/B_h`. Then
\[
o_h(B)\ \ge\ \max\left\{
\left\lceil\frac{|B\cap C_h|}{|B_h|}\right\rceil,\ t_h(B)
\right\},
\]
and hence
\[
E_{\mathrm{cl}}^Q(B)\ \ge\ |B\cap M|
  + \sum_{\substack{h\ne1\\ B\cap C_h\ne\emptyset}}
    \max\left\{
      \left\lceil\frac{|B\cap C_h|}{|B_h|}\right\rceil,\ t_h(B)
    \right\}.
\]
Proof. By Corollary 53.1, `o_h(B)` is the number of `B_h`-cosets in
`M` (i.e. elements of `M/B_h`) met by the coordinate image of
`B cap C_h`, and each class slice has at most `|B_h|` elements (giving
the ceiling). Distinct `F_h`-tuples on `M/B_h` require distinct
elements of `M/B_h` (class functions on an abelian group are point
functions), hence `t_h(B)<=o_h(B)`. Taking the max per coset and
summing gives the bound. QED.
This gives a further stratified exact-class-2 screen; in particular
choosing `F_h` as the full character table/order profile of the
abelian group `M/B_h` can separate many of the `B_h`-cosets even when
the ceiling by `|B_h|` is weak.
**Audit:** follows from Corollary 53.1 and the fact that on an abelian
group all elements are singleton classes; `t_h<=o_h` is immediate.
Labelled PROVED.

## Lemma 59 (level-tower class-fiber factorization, 2026-12-17)
**Status: PROVED.** Let `G_1,G_2,...,G_m` be the finite level quotients
of a Mealy automaton with projections
`pi_i:G_i->G_{i-1}` (`i>=2`), kernels `K_i=ker(pi_i)`. For `g in G_m`
set `g_i=pi_{m->i}(g) in G_i` (the projection to level `i`), and let
\[
r_i(g_i)=[S_{G_i,K_i}(g_i):C_{G_i}(g_i)]
\]
be the exact class-fiber index of Lemma 43 for the normal kernel `K_i`
in `G_i`. Then
\[
|[g]_{G_m}|\ =\ |[g_1]_{G_1}|\cdot\prod_{i=2}^{m} r_i(g_i),
\]
and each `1 <= r_i(g_i) <= |K_i|`, so
\[
|[g]_{G_m}|\ \le\ |[g_1]_{G_1}|\prod_{i=2}^{m}|K_i|
\ =\ |[g_1]_{G_1}|\cdot\frac{|G_m|}{|G_1|}.
\]
Proof. Apply Lemma 43 to the normal kernel `K_i` of `G_i` with quotient
`G_{i-1}`: the projection maps the class `[g_i]_{G_i}` onto
`[g_{i-1}]_{G_{i-1}}` and each fibre has size `r_i(g_i)`, so
`|[g_i]_{G_i}|=r_i(g_i)|[g_{i-1}]_{G_{i-1}}|`. Multiply over
`i=2,...,m`. The bound `r_i<=|K_i|` is Lemma 43, and
`|G_m|/|G_1|=prod_{i=2}^m |K_i|`. QED.
Consequences:
- **Exact conjugacy-lifting chain:** `r_i(g_i)=1` for all `i=2,...,m`
  iff the class of `g` in `G_m` meets each coset of `K_m` over its
  quotient class once and recursively has no fiber inflation; in this
  case `|[g]_{G_m}|=|[g_1]_{G_1}|`.
- **Fiber budget:** the total class fusing from root to level `m` is
  the product of the exact indices `r_i(g_i)`, each bounded by `|K_i|`.
  This is the exact level-tower factorization behind the cloud
  residual-loss bridge and the class-lifting condition in
  `results/atlas/conjugacy_growth_route.md`.
- For class counts met by a ball `B`, summing `|[g]|` over `g in B` is
  not a class count (intersections with B may be small), but the
  formula gives exact fiber sizes for each `g` and feeds the ball-fiber
  stratified screens (Lemmas 43, 52).
**Audit:** direct iteration of Lemma 43 along the level projections;
projections are surjective by definition of level quotients and
`K_i` are normal. No hidden hypotheses. Labelled PROVED.

## Lemma 60 (stratified Cauchy-Schwarz / collision screen, 2026-12-17)
**Status: PROVED.** Let `Q` be finite, `B subset Q` with `1 in B`, and
let `F` be class functions on `Q` partitioning `B` into strata
`B_u` by `F`-tuple (as in Lemma 52). For each stratum `u`, put
\[
\Sigma_u=\sum_{C\in\mathcal C_u}|C\cap B_u|^2,
\]
where the sum runs over the `Q`-conjugacy classes `C` meeting `B_u`
(all of `C` have the same `F`-tuple). Then
\[
E_{\mathrm{cl}}^Q(B_u)\ \ge\ \frac{|B_u|^2}{\Sigma_u},
\qquad
E_{\mathrm{cl}}^Q(B)\ \ge\
\sum_{u\in U}\frac{|B_u|^2}{\Sigma_u}
\ =\ \sum_{u\in U}\frac{1}{P_{2,u}},
\]
where `P_{2,u}=\Sigma_u/|B_u|^2` is the collision probability for a
uniform pair in `B_u` (same `Q`-class). Equivalently `E_cl^Q(B_u) >=
1/P_{2,u}`.
Proof. Apply Lemma 5(b) (Cauchy-Schwarz on class intersections)
separately to the subset `B_u`: `(|B_u|)^2 <= E_cl^Q(B_u) Σ_u`; hence
`E_cl^Q(B_u) >= |B_u|^2/Σ_u`. Classes meeting different strata have
different `F`-tuples, hence are distinct `Q`-classes, so the counts add
over strata. QED.
- If one only knows `|C cap B_u| <= M_u` for all `C` meeting `B_u`,
  then `Σ_u <= M_u |B_u|` and the bound reduces to the Lemma 52 ceiling
  bound `>= |B_u|/M_u` (which is slightly stronger than the
  non-ceil Cauchy version in that regime).
- When the collision distribution within a stratum is more uniform
  than a single max class cap suggests, the Cauchy-Schwarz form is
  strictly sharper (`Σ_u` smaller than `M_u |B_u|`).
- On a quotient `Q=G_m/N` this is a quotient-family screen using
  empirical or structural collision sums; the existing collision
  audits (Lemma 5(b) and the atlas collision data) can be stratified by
  class-function tuples for finer bounds.
**Audit:** direct application of Lemma 5(b) on each stratum; disjoint
class sets across strata. Labelled PROVED.

### Corollary 60.1 (stratified collision kernel-plus-quotient screen, 2026-12-17)
**Status: PROVED.** In the quotient setting `Q=G/N`, `pi:G->Q`, ball
`B subset G`, class functions `F` on `Q` with strata `B^Q_u` of
`B_Q=pi(B)` and collision sums
`Sigma_u=sum_{C in Q-classes meeting B^Q_u}|C cap B^Q_u|^2`, we have
\[
E_{\mathrm{cl}}^G(B)\ \ge\ c_N(B)-1
  +\sum_{u\in U}\frac{|B^Q_u|^2}{\Sigma_u}.
\]
Combining with the proved kernel lower bounds (Lemmas 42, 45, 51, 57)
gives the full stratified collision kernel-plus-quotient screen.
Proof. Lemma 35 gives
`E_cl^G(B) >= E_cl^Q(pi(B)) + c_N(B)-1`; Lemma 60 applied to
`pi(B)` gives `E_cl^Q(pi(B)) >= sum_u |B^Q_u|^2/Sigma_u`. Combine. QED.
**Audit:** direct combination of Lemma 35 and Lemma 60; no hidden
hypotheses. Labelled PROVED.

## Lemma 61 (internal collision-fusion screen, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `N normal in G`, `Q=G/N`,
`B subset G` with `1 in B`, and `o_N=[G:N C_G(N)]` as in Lemma 45.
Let `F` be a family of class functions on `N` (class functions in the
group `N`), and partition `B cap N` by the `F`-tuples:
`B cap N = disjoint_union_{u in U} (B cap N)_u`. For each stratum `u`
let
\[
\Sigma_u^N=\sum_{C\in\mathcal C_u^N}|C\cap (B\cap N)_u|^2,
\]
where `C` ranges over `N`-conjugacy classes meeting that stratum. Then
\[
d_N(B)\ \ge\ \sum_{u\in U}
\frac{|(B\cap N)_u|^2}{\Sigma_u^N},
\]
\[
c_N(B)\ \ge\ \left\lceil\frac{1}{o_N}
\sum_{u\in U}\frac{|(B\cap N)_u|^2}{\Sigma_u^N}\right\rceil,
\]
and hence
\[
E_{\mathrm{cl}}^G(B)\ \ge\ E_{\mathrm{cl}}^{G/N}(\pi B)-1
  +\left\lceil\frac{1}{o_N}
  \sum_{u\in U}\frac{|(B\cap N)_u|^2}{\Sigma_u^N}\right\rceil.
\]
More generally one may also replace `E_cl^{G/N}(pi B)` by any quotient
class-function/collision screen (Lemma 40, 49, 52, 60).
Proof. Apply Lemma 60 to the finite group `N` and the subset
`B cap N`: its number of `N`-conjugacy classes met by `B cap N` is
exactly `d_N(B)`, and Lemma 60 gives
`d_N(B) >= sum_u |(B cap N)_u|^2/Sigma_u^N`. Lemma 45 then gives
`c_N(B) >= ceil(d_N(B)/o_N)`. Finally Lemma 35 gives
`E_cl^G(B) >= E_cl^{G/N}(pi B)+c_N(B)-1`. QED.
This is the internal-kernel counterpart of Corollary 60.1: instead of
collisions of the quotient ball image, it uses collisions of the ball
elements inside the kernel `N` under `N`-conjugation, divided by the
outer fusion index `o_N`. It is often sharper than Lemma 51 when the
full collision distribution inside the kernel is available (or when a
max-class-intersection cap inside `N` is used to get the Lemma 52
ceiling form).
**Audit:** direct composition of Lemma 60 (applied to the group `N`),
Lemma 45 and Lemma 35; stratum classes inside `N` are disjoint. No
hidden hypotheses beyond `N normal`, `1 in B`. Labelled PROVED.

## Theorem 62 (normal-series collision-layer bound, 2026-12-17)
**Status: PROVED.** Let
`1=N_0 normal in N_1 normal in ... normal in N_r=G` be any normal
series of a finite group `G`, with `H_i=G/N_{i-1}`,
`K_i=N_i/N_{i-1}` normal in `H_i`, and `L_i=B_{i-1} cap K_i` the ball
image elements lying in the `i`-th kernel layer. For each `i`, choose
a family `F_i` of class functions on the group `K_i`, partition `L_i`
into `F_i`-tuple strata `(L_i)_u`, and let
\[
\Sigma_{i,u}=\sum_{C\in\mathcal C_{i,u}}|C\cap (L_i)_u|^2,
\]
where `C` runs over `K_i`-conjugacy classes meeting that stratum. Put
\[
o_i=[H_i:K_i C_{H_i}(K_i)]\qquad(\text{the outer fusion index of }K_i\text{ in }H_i).
\]
Then
\[
d_{K_i}(L_i)\ \ge\ \sum_{u\in U_i}
\frac{|(L_i)_u|^2}{\Sigma_{i,u}},
\]
\[
c_i\ \ge\
\left\lceil\frac{1}{o_i}\sum_{u\in U_i}
\frac{|(L_i)_u|^2}{\Sigma_{i,u}}\right\rceil,
\]
and consequently
\[
E_{\mathrm{cl}}^G(B)\ \ge\
1+\sum_{i=1}^{r}\left(
\left\lceil\frac{1}{o_i}\sum_{u\in U_i}
\frac{|(L_i)_u|^2}{\Sigma_{i,u}}\right\rceil -1\right).
\]
Proof. For each `i`, apply Lemma 60 to the finite group `K_i` and the
subset `L_i`: the number of `K_i`-conjugacy classes met by `L_i`, which
is `d_{K_i}(L_i)`, satisfies the displayed collision lower bound.
Apply Lemma 45 to the normal subgroup `K_i` of `H_i` to get
`c_i >= ceil(d_{K_i}(L_i)/o_i)` (the `H_i`-class count inside `K_i`).
Then Corollary 35.2 (telescoped Lemma 35 over the normal series) gives
the final inequality. QED.
This is the universal collision-weighted normal-series screen. It
combines with (does not replace) Lemma 46 (class-function tuples): the
collision term and the tuple term `t_i` are distinct lower bounds on
the same layer class count `c_i` and should be combined by taking the
maximum. It also contains Lemma 61 (single kernel) and the
central/upper/lower/exponent-`p`/derived/hypercentral series bounds
whenever their layer data are replaced by collision sums, and allows
different class functions `F_i` and outer fusion indices `o_i` per
layer.
**Audit:** elementary composition of Lemma 60 (applied layerwise to
each `K_i`), Lemma 45 and Corollary 35.2; all sums are over disjoint
`K_i`-classes in disjoint layers. No hidden hypotheses beyond a normal
series of a finite group and `1 in B`. Labelled PROVED.

## Lemma 63 (short kernel-word class tariff screen, 2026-12-17)
**Status: PROVED.** Let `G_m` be a level quotient generated by state
actions `S`, `N normal in G_m`, `Q=G_m/N`, `pi:G_m->Q`, and `B=B_8(G_m)`
with `1 in B`. Let `W` be any collection of words of length `<=8` in
the state generators and their inverses such that
`pi(w)=1` for all `w in W` (so each word evaluates to an element of
`N cap B`). Let `q_W` be the number of distinct `G_m`-conjugacy classes
of nonidentity elements of `N` represented by words in `W`. Then
\[
E_{\mathrm{cl}}^{G_m}(B)\ \ge\ E_{\mathrm{cl}}^Q(\pi B) + q_W.
\]
In particular:
- taking `Q=P=G_1` (root quotient) gives the root-word tariff
  `E_cl^{G_m}(B_8) >= E_P + q_W` for any short root relator words `W`
  (`pi` the root map). When `P` is abelian and `W={[s_i,s_j]}` recovers
  Lemma 55; when `W` consists of power words `s^m` whose root image has
  order dividing `m`, it gives the delayed-power tariff.
- any family of distinct short kernel words in `B_8` occupying distinct
  conjugacy classes consumes one unit each of the budget `16-E_P`.
Proof. By Lemma 35 applied to the normal subgroup `N`,
`E_cl^{G_m}(B) >= E_cl^Q(pi B)+c_N(B)-1`. The kernel classes met by
`B cap N` include the identity class plus the `q_W` nonidentity classes
represented by `W`; hence `c_N(B) >= q_W+1`, and the inequality
follows. QED.
Examples of `W`:
- commutators `[s_i^{±},s_j^{±}]` when the quotient `Q` is abelian
  (length 4);
- relation words of length `<=8` lifted from a quotient presentation
  (squares `s_i^2`, power relations `s_i^q`, commutator relations);
- conjugates/products of such words that happen to lie in `B_8`;
- for `N=G'` (if `G/G'` abelian), any short word with trivial image in
  `G^{ab}`.
**Audit:** direct consequence of Lemma 35 and the definition of
`q_W`; only requires `pi(w)=1` and word length `<=8`. Labelled PROVED.

### Corollary 53.3 (metabelian quotient exact formula and screen, 2026-12-17)
**Status: PROVED.** Let `Q` be ANY finite metabelian group (derived
series `Q'` abelian; equivalently `Q` is an extension of an abelian
group by an abelian group). Then `M=Q'` is abelian normal and
`H=Q/M=Q/Q'` is abelian, so Lemma 53 applies. Thus, for any ball
`B subset Q` with `1 in B`:
\[
E_{\mathrm{cl}}^Q(B)\ =\ \sum_{h\in Q/Q'} o_h(B),
\]
where, with `phi:Q/Q'->Aut(Q')` the conjugation action,
`T_h=im(phi(h^{-1})-1)`, `tau_h=|T_h|`, `C_h=pi^{-1}(h)` (the `Q'`-coset
over `h`), `o_h(B)` is the number of orbits of the induced affine
`(Q/Q')`-action on `M/T_h=Q'/T_h` hit by the image of `B cap C_h`, and
\[
o_h(B)\ \ge\ \left\lceil\frac{|B\cap C_h|}{\tau_h\,|Q/Q'|}\right\rceil.
\]
Consequently any finite metabelian quotient family is cleared as soon
as
\[
\sum_{h\in Q/Q'}
\left\lceil\frac{|B\cap C_h|}{\tau_h\,|Q/Q'|}\right\rceil\ \ge\ 17.
\]
This covers the entire metabelian stratum of quotients (not just split
or fixed-point-free or class-2): every metabelian quotient `Q=G_m/N`
has an exact ball class formula via its derived-subgroup extension, and
the only surviving metabelian candidates must satisfy the displayed
ceiling sum `<=16` (together with the other screens of Theorem 58).
In particular, if `Q/Q'` is generated by the images of the ball so that
many quotient classes/cosets are met with large `|B cap C_h|`, the
quotient is cleared. For fixed-point-free `phi` (`T_h=M` for `h!=1`),
`o_h=1` for met `h!=1` and the formula reduces to Lemma 37's exact
count for abelian `H`.
Proof. `Q'` is abelian by metabelianity and normal; `Q/Q'` is abelian;
apply Lemma 53 with `M=Q'`, `H=Q/Q'` and use the orbit-size bound
`tau_h |H|` for each class over `h`. QED.
**Audit:** Lemma 53 requires only `M,H` abelian and an extension; both
hold for every finite metabelian `Q`. Labelled PROVED.

## Theorem 64 (recursive derived-series screen for solvable quotients, 2026-12-17)
**Status: PROVED** (induction using the exact metabelian base and the
normal-kernel lift). Let `Q` be a finite solvable group of derived
length `<= d`, with derived series
`Q=Q^{(0)} >= Q^{(1)} >= ... >= Q^{(d)}=1`, and let `B subset Q` be a
ball with `1 in B`. Then `E_cl^Q(B)` admits the following proved
recursive lower bound `L(Q,B)`:
- **Base `d=1` (abelian):** `L(Q,B)=|B|` (Lemma 3).
- **Base `d=2` (metabelian):** define `L(Q,B)` operationally as the
  computable ceiling screen of Corollary 53.3:
  `L(Q,B)=sum_{h in Q/Q'} ceil(|B cap C_h|/(tau_h |Q/Q'|))`
  (which is a proved lower bound from the exact affine-orbit formula;
  the exact orbit counts `o_h(B)` need not be known).
- **Step `d>=3`:** put `N=Q^{(d-1)}` (abelian normal) and
  `H=Q/N` (solvable derived length `<=d-1`, quotient map `pi`). Then
  \[
  E_{\mathrm{cl}}^Q(B)\ \ge\
  E_{\mathrm{cl}}^H(\pi B)+c_N(B)-1,
  \]
  where `c_N(B)` (`Q`-classes inside the abelian kernel `N` meeting
  `B`) is bounded below by any of the proved bounds:
  \[
  c_N(B)\ \ge\ \max\left\{
    \left\lceil\frac{|B\cap N|\,|C_Q(N)|}{|Q|}\right\rceil,\
    \left\lceil\frac{|B\cap N|}{o_N}\right\rceil,\
    \left\lceil\frac{t_F^N(B)}{o_N}\right\rceil,\
    \left\lceil\frac{1}{o_N}\sum_u
      \frac{|(B\cap N)_u|^2}{\Sigma_u^N}\right\rceil
  \right\},
  \]
  with `o_N=[Q:N C_Q(N)]=[Q:C_Q(N)]` (since `N` is abelian),
  `t_F^N(B)` internal class-function tuples, and `Sigma_u^N` internal
  collision sums (Lemmas 42, 45, 51, 61). By induction
  `E_cl^H(pi B) >= L(H, pi B)`, giving
  `E_cl^Q(B) >= L(H, pi B)+c_N^{lower}(B)-1`.
Proof. Proceed by induction on `d`. Bases are Lemma 3 and Corollary
53.3. For `d>=3`, `N=Q^{(d-1)}` is abelian and normal (its derived
subgroup is `Q^{(d)}=1`), `Q/N` has derived series of length `<=d-1`,
and Lemma 35 gives the kernel lift; the displayed lower bounds for
`c_N(B)` are Lemmas 42, 45, 51, 61 (for abelian `N`, `d_N(B)=|B cap N|`).
The induction hypothesis bounds `E_cl^H(pi B)`. QED.
Consequences:
- Every solvable quotient family of bounded derived length `d` has an
  explicit finite recursive screen; clearing at any step when the
  accumulated lower bound reaches 17 kills the quotient.
- The only way a solvable quotient can remain class-poor on `B_8` is
  if **every** derived layer `Q^{(k)}/Q^{(k+1)}` has small ball mass
  after outer fusion, and the metabelian top/base contribution is
  `<=16`; this is a concrete layer-by-layer normal form for solvable
  counterexample quotient families (including the Gupta--Sidki 3-group
  quotients at their computed levels, whose derived series layers are
  abelian? Note: finite `p`-groups are nilpotent hence solvable, so the
  theorem applies to every finite p-group quotient, with the derived
  length bounded by the class/order at the computed level).
**Audit:** induction uses only Lemma 3, Corollary 53.3, Lemma 35 and
the already-proved lower bounds for `c_N(B)`; no new analytic claim.
Labelled PROVED.

## Lemma 65 (quotient center-saturation and prime-index lift screens, 2026-12-17)
**Status: PROVED.** Let `Q` be a finite quotient of a level quotient
with ball image `B_Q=pi(B_8) subset Q`.
(a) **Quotient saturation-center bound.** Applying Lemma 4 to `Q` and
`B_Q`:
\[
E_{\mathrm{cl}}^Q(B_Q)\ \ge\
\left\lceil \frac{|B_Q|\,|Z(Q)|}{|Q|}\right\rceil .
\]
Thus a quotient family is cleared if
`|B_Q| |Z(Q)| / |Q| >= 17` (i.e. the ball image occupies a large
fraction of `Q` relative to its center).
(b) **Prime-index normal-subgroup lift.** If `N normal in Q` has prime
index `p`, then `Q/N` is cyclic of order `p` (abelian), so
`E_cl^{Q/N}((Q->Q/N)(B_Q))=|pi_{Q/N}(B_Q)|` by Lemma 3, and Lemma 35
gives
\[
E_{\mathrm{cl}}^Q(B_Q)\ \ge\ |\pi_{Q/N}(B_Q)| + c_N(B_Q) - 1,
\]
where `c_N(B_Q)` is the number of `Q`-classes inside `N` meeting
`B_Q cap N`, bounded below by the kernel lemmas (Lemma 42, 45, 51, 61).
In particular for index 2: `|pi_{Q/N}(B_Q)|` is `1` if `B_Q subset N`
and `2` otherwise, so if the ball meets the nontrivial coset then
`E_cl^Q(B_Q) >= c_N(B_Q)+1`.
By induction along a chain of prime-index (or any small-index) normal
subgroups one obtains the layer sum of Corollary 35.2.
Proof. (a) is Lemma 4 applied to `Q`; for (b), `Q/N` cyclic of prime
order is abelian, so Lemma 3 counts its ball image as distinct
singletons, and Lemma 35 lifts. QED.
**Audit:** direct applications of Lemma 4, Lemma 3, and Lemma 35; no
hidden hypotheses. Labelled PROVED.

### Corollary 28.5 (radical and simple-section normal form, 2026-12-17)
**Status: PROVED.** Let `Q` be any finite normal quotient of a level
quotient `G_n` of an `m`-ary self-similar automaton, and let
`R=rad(Q)` be its solvable radical (largest solvable normal subgroup).
Then:
1. Every composition factor of every normal quotient of `Q` is a
   composition factor of a subgroup of `S_m` (Lemma 28 applied to
   `G_n`, since composition factors of a quotient are composition
   factors of `G_n`). In particular every solvable composition factor
   is `C_p` with `p<=m`, and the set of possible nonabelian simple
   composition factors is a finite set depending only on `m`.
2. `Q/R` has trivial solvable radical and all its nonabelian simple
   composition factors belong to that finite pool; for `m<=4`, `Q` is
   solvable (`R=Q`).
Thus any non-solvable quotient family at fixed alphabet `m` can only
involve simple sections from the fixed finite pool of subgroups of
`S_m`; multiplicity/extensions are the only unbounded parameters.
Proof. Jordan-Hölder for quotients gives the composition-factor
inheritance from `G_n`; Lemma 28 gives the factor-of-subgroup-of-`S_m`
property; composition factors of a solvable group are cyclic of prime
order, and primes dividing `|S_m|` are `<=m`. For `m<=4`, `S_m` is
solvable, hence every section and quotient is solvable. QED.

## Theorem 66 (radical-semismple decomposition screen, 2026-12-17)
**Status: PROVED** (composition of Theorem 62, Lemma 45, Lemma 35 and
the quotient screens). Let `Q` be finite, `R=rad(Q)` its solvable
radical, `pi:Q->Q/R`, and `B subset Q` with `1 in B`.
1. Since `R` is solvable, choose any normal series of `R` with abelian
   layers (e.g. its derived series) and apply Theorem 62 to the group
   `R` with subset `B cap R`: this gives a proved lower bound
   \[
   d_R(B)\ \ge\ R_{\mathrm{layers}}(B\cap R)
   \]
   for `d_R(B)`, the number of `R`-conjugacy classes met by `B cap R`.
2. With `o_R=[Q:R C_Q(R)]`, Lemma 45 gives
   \[
   c_R(B)\ \ge\ \left\lceil
     \frac{R_{\mathrm{layers}}(B\cap R)}{o_R}\right\rceil
   \]
   for the number of `Q`-classes inside `R` meeting `B`.
3. Lemma 35 gives
   \[
   E_{\mathrm{cl}}^Q(B)\ \ge\ E_{\mathrm{cl}}^{Q/R}(\pi B)
     + \left\lceil\frac{R_{\mathrm{layers}}(B\cap R)}{o_R}\right\rceil -1.
   \]
4. Assume `Q` is a quotient of an `m`-ary level quotient (needed for
   the simple-section pool). The quotient `Q/R` is solvable-radical-free;
   `E_cl^{Q/R}(\pi B)` is bounded below by any of the quotient screens
   of Theorem 58 (class-function tuples, direct/Sylow products,
   fusion/divisibility, etc.). For `m<=4`, `Q/R=1` (`Q` solvable) and
   the whole bound is Theorem 64; for general `m`, the non-solvable
   part is confined to the fixed simple-section pool of Corollary 28.5.
Proof. Apply Theorem 62 to the finite group `R` and subset `B cap R`
(Theorem 62 only needs a normal series of the group in question and a
subset containing `1`), then Lemma 45 to `R normal in Q`, then Lemma 35
to `R normal in Q` with quotient `Q/R`. The quotient screen is
Theorem 58. QED.
This is the proved reduction of arbitrary finite quotient families to
(a) a solvable-radical kernel contribution computed by the solvable
collision-layer machinery, and (b) a radical-free semisimple (in the
finite-group sense) quotient from the finite simple-section pool.
**Audit:** each step invokes an already-proved lemma (Theorem 62,
Lemma 45, Lemma 35, Theorem 58); the derived normal series of the
characteristic radical is normal in `Q` (characteristic in `R` and `R`
normal). Labelled PROVED.

## Theorem 67 (chief-series recursive screen, 2026-12-17)
**Status: PROVED** (synthesis of Lemma 35, Lemma 45/42/51, Lemma 57
and the chief-factor structure theorem). Let `Q` be any finite group and
\[
Q=Q_0 \triangleright Q_1 \triangleright \cdots \triangleright Q_s=1
\]
a chief series (each `Q_i normal in Q` and each chief factor
`K_i=Q_{i-1}/Q_i` is a minimal normal subgroup of `H_i=Q/Q_i`). By the standard finite-group chief-factor
classification, each `K_i` is either elementary abelian (`C_p^r`) or a
direct power `S^k` of a nonabelian finite simple group `S`. Put
`B_i=pi_{Q/Q_i}(B)` and `L_i=B_i cap K_i` (the ball elements lying in
the `i`-th chief layer), `o_i=[H_i:K_i C_{H_i}(K_i)]`. Then
\[
E_{\mathrm{cl}}^Q(B)\ \ge\
1+\sum_{i=1}^{s}(c_i-1),
\]
where each `c_i` (the number of `H_i`-classes inside `K_i` meeting
`L_i`) is bounded below by all of:
\[
c_i\ \ge\ \left\lceil\frac{d_{K_i}(L_i)}{o_i}\right\rceil
   \quad\text{(Lemma 45)},
\qquad
c_i\ \ge\ \left\lceil\frac{|L_i|\,|C_{H_i}(K_i)|}{|H_i|}\right\rceil
   \quad\text{(Lemma 42)},
\]
plus class-function tuples and collision sums inside `K_i`
(Lemma 51/61, Theorem 62). Moreover:
- if `K_i` is abelian (elementary abelian p-layer), internal classes
  are singletons so `d_{K_i}(L_i)=|L_i|`, giving the central/abelian
  layer screens;
- if `K_i ≅ S^k` is a simple direct power, internal `K_i`-classes are
  coordinate `S`-class `k`-tuples, so `d_{K_i}(L_i)` is the number of
  distinct coordinate `S`-class tuples of `L_i` (Lemma 57), and a
  product subset gives `d>=prod E_cl^S`.
Proof. Apply Lemma 35 successively to the quotient maps
`Q/Q_{i-1} -> Q/Q_i` with normal kernel `K_i=Q_{i-1}/Q_i`
(equivalently telescope Corollary 35.2 for the chief series):
`E_cl^{Q/Q_{i-1}}(B_{i-1}) >= E_cl^{Q/Q_i}(B_i)+c_i-1`; summing from
`i=1` to `s` with `Q/Q_s` trivial gives
`E_cl^Q(B)>=1+sum_i(c_i-1)`. The stated bounds
for `c_i` are Lemmas 42, 45, 51, 61 and Theorem 62; the description of
`K_i` as elementary abelian or `S^k` is the chief-factor theorem.
QED.
This is the fully general chief-series normal form for quotient-level
screens: every finite quotient family is reduced, layer by layer, to
either an elementary-abelian layer (where `d=|L_i|` is just ball mass)
or a simple-power layer `S^k` (where internal classes are coordinate
`S`-tuples), each divided by the outer fusion index `o_i` and augmented
by centralizer/collision/class-function bounds. For fixed alphabet `m`,
the simple factors `S` lie in the finite pool of Corollary 28.5.
**Audit:** telescoping Lemma 35 along a chief series and substituting
the proved lower bounds; no hidden hypotheses beyond `1 in B`. The
chief-factor classification is standard. Labelled PROVED.

### Corollary 16.1 (root-prime-support quotient family reduction, 2026-12-17)
**Status: PROVED.** Let `P=G_1` be the root output group of a
finite-state Mealy automaton, and let `pi(P)` be the set of primes
dividing `|P|`. By Lemma 16, every prime divisor of every level
quotient `G_m` belongs to `pi(P)`. Consequently every normal quotient
`Q=G_m/N` also has all prime divisors in `pi(P)`. In particular:
- if `P` is a `p`-group, every level quotient `G_m` and every quotient
  `Q` is a finite `p`-group, so all `p`-group screens apply directly to
  `G_m`: Frattini (Corollary 34.1), upper/lower/exponent-`p` central
  series (Lemmas 33/34, Corollary 33.2/33.3), class-2 exact
  formulas (Corollaries 53.1/53.2, 47.2), class-size (Corollary 47.1),
  Sylow factor (Lemma 54), chief-series (Theorem 67), and the
  solvable recursive screen (Theorem 64);
- more generally every prime divisor of `|G_m|` and of every composition
  factor of `G_m`/its quotients lies in `pi(P)`; this fixes the prime
  universe for solvable layers and restricts the simple factors by
  Corollary 28.5;
- for a Gupta--Sidki-type 3-group automaton the root output group is
  generated by a 3-cycle (a 3-group), so `pi(P)={3}` and every level
  quotient is a 3-group; hence all the p-group screens are directly
  available on the level quotients (and on all their quotients).
Proof. Lemma 16 gives `pi(G_m) subset pi(P)`; quotient orders divide
`|G_m|`, hence their prime sets are also contained in `pi(P)`. The
special cases follow. QED.
**Audit:** immediate from Lemma 16 (proved by induction on the wreath
recursion) and Lagrange's theorem for quotients. Labelled PROVED.

### Corollary 35.4 (abelian-quotient lift formula and family screen, 2026-12-17)
**Status: PROVED.** Let `G` be finite, `N normal in G` with `G/N`
abelian, `B subset G` with `1 in B`. Then
\[
E_{\mathrm{cl}}^G(B)\ \ge\ |\pi_{G/N}(B)| + c_N(B) - 1,
\]
where `c_N(B)` is the number of `G`-conjugacy classes contained in `N`
meeting `B`. In particular:
- `N=G'`: `E_cl^G(B) >= |pi_{G^{ab}}(B)| + c_{G'}(B)-1` (Corollary
  35.1);
- `N=Phi(G)` for a p-group: `Q/Phi(Q)` elementary abelian gives the
  Frattini screen `E_cl^G(B)>=|pi_{G/Phi(G)}(B)|+c_{Phi(G)}(B)-1`
  (sharper than Corollary 34.1, which dropped the `c_{Phi}` term);
- any `N` with cyclic quotient `G/N=C_m`:
  `E_cl^G(B)>=|pi(B)|+c_N(B)-1`;
- combining `c_N(B)` with the centralizer, fusion, internal
  class-function or collision bounds (Lemmas 42, 45, 51, 61) gives an
  explicit family screen: clear as soon as the chosen lower bound on
  `c_N(B)` plus `|pi_{G/N}(B)| - 1` reaches 17.
Proof. `G/N` abelian has singleton conjugacy classes, so Lemma 3 gives
`E_cl^{G/N}(pi(B))=|pi(B)|`; Lemma 35 with the normal subgroup `N`
gives the lift. Specializations are immediate (for `N=Phi(G)`, add the
kernel classes inside `Phi(G)`). QED.
**Audit:** direct combination of Lemmas 3 and 35; no hidden hypotheses.
Labelled PROVED.

## Lemma 68 (abelian-root ball-image screen, 2026-12-17)
**Status: PROVED.** Let `G_m` be a level quotient with root output group
`P=G_1` abelian, and let `pi:G_m->P` be the root map. Then
`pi(B_8(G_m))=B_8(P)` (Lemma 18) and `E_cl^P(B_8(P))=|B_8(P)|`
(Lemma 3), so
\[
E_{\mathrm{cl}}^{G_m}(B_8)\ \ge\ E_{\mathrm{cl}}^P(B_8(P))\ =\ |B_8(P)|.
\]
Consequently:
- if `|B_8(P)| >= 17`, the level quotient is immediately cleared;
- a surviving candidate with abelian root must satisfy `|B_8(P)|<=16`;
  in particular every state-root element has order `<=16` (Lemma 7) and
  every root-generator combination reaching `B_8(P)` has at most 16
  distinct values;
- in that surviving case the commutator tariff of Lemma 55 gives
  `q_comm <= 16 - |B_8(P)|`, i.e. every distinct short commutator
  class in `ker(pi)` consumes the remaining budget.
Proof. The root image identity is Lemma 18; abelian classes are
singletons (Lemma 3) giving `E_cl^P(B_8(P))=|B_8(P)|`; quotient
monotonicity (Lemma 1/Lemma 18) gives the inequality. The order bound
follows from Lemma 7 (or directly: if an element `h in B_1(P)` had
order `>=17`, the powers `h^k`, `|k|<=8`, give 17 distinct elements in
`B_8(P)`). Lemma 55 gives the commutator budget. QED.
**Audit:** direct consequence of Lemmas 1, 3, 7 and 18; no hidden
hypotheses. Labelled PROVED.

## Asymptotic route report integration (Routes A/B/C, 2026-12-17)
Full report: `docs/agent_routes_ab_report.md`; data summary:
`output/route_ab_data_summary.json`.
- **RA1 (PROVED):** for a faithful f.g. self-similar group G, the level
  derived lengths `ell_n` are uniformly bounded iff G is solvable (and
  the bound equals derived length): G^{(d)}=1 => (G_n)^{(d)}=1; bounded
  ell_n<=D => G^{(D)}<=intersection St_G(n)=1.
- **RA2 (=Lemma29), RA3 (=Corollary28.5):** bounded-exponent Burnside
  excluded; fixed-alphabet composition factors in the finite pool of
  simple sections of subgroups of S_m.
- **RA4 (PROVED UNDER HYPOTHESES, literature):** S' (type-poor
  finite-state exponential-growth => virtually free or solvable) plus
  free-product / Breuillard-de Cornulier theorems implies T.
- **RA5 (PROVED UNDER HYPOTHESES):** (Cover)+(L1')+(D') => type-poor =>
  solvable: exp(c ell_n^2)<=exp(epsilon C n) gives ell_n=o(sqrt n),
  then (D') forces bounded ell_n, then RA1.
- **RB1 (PROVED):** transfer shell implication: if
  f_{W_n}(R_n)>=exp(c R_n) along R_n->infinity then f_G(R_n)>=exp(c R_n).
- **RB2/RB3 (PROVED UNDER HYPOTHESES):** typical-fiber lemma T gives
  exp((beta-delta-o(1))R) classes; radius-growth lemma
  f_{W_m}(2m+2)>=p f_{W_m}(2m) gives f_{W_n}(2n)>=p^{n-m0}.
- **RB4 (COMPUTATIONAL):** atlas diagonal exact counts/rates/multipliers,
  free-ball girth 9, depth-4 fiber mass 92.6% in <=8R fibers, margin
  0.462; supports RB2/RB3, not proof.
- **RC1 (PROVED UNDER HYPOTHESES):** fixed-radius F_8 does not imply T;
  one needs a scaled/diagonal statement E_cl^{G_{n_j}}(B_{R_j})>=
  exp(c R_j) (RC-H1/H2), which then gives T by transfer.
Open goals recorded there: A-G1..A-G5 (S', D', L1', unbounded-exponent
p-groups/regular-like, Step-1 rigor), B-G1..B-G4 (radius-growth or T,
centralizer genericity, density product, length-graded residual loss /
addressing cost), C-G1..C-G2 (scaled finite-window theorem).

## G3 fork report integration with audit corrections (2026-12-17)
Report: `docs/agent_g3_state_alphabet_report.md`; scripts/outputs
`scripts/g3_state_alphabet_audit.py` (+ json),
`scripts/g3_census_state_audit.py` (+ json),
`scripts/g3_twin_orbit_random_check.py` (+ json).
- **Lemma G3-A (PROVED, audited):** under tight budget
  `E_cl^{G_m}(B_8)=E_P=16`, `S_eff` injects into `P\{1}`, meets at most
  `r<=16` root `P`-classes; states in the same root class are
  `G_m`-conjugate (same order/cycle type/abelian images); `G_m` is
  normally generated by at most `r<=16` elements; every quotient is
  generated by elements in at most 16 conjugacy classes; every abelian
  quotient is generated by at most 16 elements. AUDIT: the claim
  `d(Q)<=16` was removed (normal generation by r elements does not bound
  abstract minimal generator number, e.g. simple groups); the order
  bound holds only for images of the state generators, not arbitrary
  quotient elements.
- **Lemma G3-B (PROVED):** twin-reduced alphabet bound
  `A <= sum_{s=1}^N tau_s(P) s ((g+1)^g)^s`; unbounded A implies
  unbounded state count g or unbounded root group/order orbit degree
  (conditional reduction to conjugate-generator or G1 sparse-orbit
  residual).
- **Lemma G3-C (PROVED):** tight-budget normal-generation /
  16-class generating property for every quotient (same audit
  correction).
- **Computational (COMPUTATIONAL):** 120 rerank cores `g3={2:78,3:40,4:2}`
  root classes `{1:32,2:67,3:21}` max root-class multiplicity 4, E_P=3
  mostly; 459 census cores `g3<=3`, 0 twin-compressible; 500 g3>=5 probe
  records 0 stage1/2; 12/12 random twin-orbit deletions match level2/3
  orders.
- Open G3 goals unchanged: uniform g3 threshold; decorated-orbit class
  splitting (G3-goal2=G1); bound conjugate state generators.

## G2 fork report integration (2026-12-17)
Report: `docs/agent_g2_delayed_kernel_report.md`; script/output:
`scripts/g2_delayed_kernel_audit.py`, `output/g2_delayed_kernel_audit.json`.
- **G2-P1 (PROVED):** for standard odd-q cyclic seeds `P=V semidirect C_q`
  on `2q` letters and `J=ker(G->P)`, the map
  `Phi(g)=sum_{a in A} pi_q(section_a(g)) in C_q` is a group homomorphism
  `J->C_q` invariant under `G`-conjugation, hence a conjugacy invariant on
  `J`. It vanishes on `w=H^q` (constant on q-cycles gives `q(k0+k1)=0`),
  consistent with Lemma 24.
- **G2-P2 (PROVED):** short-relator normal-generation reduction: with free
  presentation `R=ker(F->P)` normally generated by `Rel`, tight budget
  kills `theta(r)` for all short `|r|<=8`, so `K=ker(G_m->P)` is normally
  generated by long-relator images; general budget bounds the number of
  distinct short-relator kernel classes by `16-E_P`. This formalizes the
  normal-generation requirement behind Corollary 25.2.
- **G2-C (COMPUTATIONAL):** exhaustive inversion-parity check over all even
  masks and rotation parts for standard q=5,9,11 masks: for every nonzero
  rotation part (including q=9 proper divisors d=3,6) the M-inversion
  equation `k(a)=-k(M^{-1}a)` has only the zero solution (rotation 0 has
  nonzero solutions but is 2-element/short-kernel). Removes the composite
  q=9 caveat for these masks under M-inversion, stated as
  PROVED UNDER HYPOTHESIS + COMPUTATIONAL.
- **G2-D / relator accounting (OPEN):** q-primary kernel not proved
  normally generated by `H^q` alone when H-sections/extra states are
  allowed; long commutator/module-product relators can carry odd-order
  images; a unipotent-module construction illustrates why abstract
  short-relator lifting alone cannot rule out derived-invisible delayed
  kernels. Remaining tasks recorded: normal generation by `H^q`, derived
  invisible without M-inversion, extra state generators with distinct
  roots, and general abelianization class-count threshold for arbitrary
  section patterns.

## G1 fork report integration (2026-12-17)
Report: `docs/agent_g1_sparse_orbit_report.md`; script/output:
`scripts/g1_sparse_orbit_splitting_check.py`,
`output/g1_sparse_orbit_splitting_check.json` (90 records; m=11,13,17,19,23,29).
- **Lemma G1.1 (PROVED):** the root-only dihedral `{I,R,S}` template
  (all transition sections identity, `R`=rotation `r(i)=i+1`,
  `S`=reflection `s(i)=-i`) has `G_n ≅ D_m` for all `n>=1` (levels
  stabilize; trivial section-state subgroup, Lemma 17/25).
- **Lemma G1.2 (PROVED):** for the partial rotation-support template
  (`R`-sections `R` on `T`, identity elsewhere; `S` root-only) with
  `0<|T|<m` and `m ∤ |T|` (all prime `m` and nonempty proper `T`), the
  word `R^m` is a nonidentity element of
  `ker(G_2->D_m)` (its first-level section is `r^{|T|}≠1`), so
  `L_2 cap J_2 != {1}` and the Lemma 25 sufficient criterion does not
  apply; for `m>=11` this delayed kernel word has length `>8` and is
  invisible in `B_8`.
- **Lemma G1.3 (PROVED):** for odd `m>=17`, the root-only dihedral ball
  `B_8(D_m)` with symmetric generators `r,s` has size 32 and meets
  exactly 10 `D_m`-classes (identity, 8 rotation classes `{r^{±j}}`,
  1 reflection class).
- **COMPUTATIONAL:** for nonempty proper `T`, `B_8=731`
  (`beta~0.823`, last ratio ~1.95). Depth-3 cycle-type + root-class LB:
  m=11 min16 (exceptions complement_singleton and two random size8/9
  supports; max25); m=13 min17; m=17 min18; m=19 min18; m=23 min18;
  m=29 min18. Additional `S` self-sections: `B_8=764/766`, LB 25-28.
  For m=11 complement case, GAP: `|G_3|≈1.79e24`,
  `AbelianInvariants(G_3)=[2,121]`.
- **GOAL/CONJECTURE G1-D (CORRECTED by G1d track):** the original claim
  "for every odd prime `m>=13` and nonempty proper `T⊂Z/m`" is FALSE as
  a cycle-type-only statement: at m=13 cosingleton shifts missing
  `t in {1,2,3,9,10,11}` have LB=16, and m=11 cosingleton shifts have
  LB 15-16. The revised goal G1-D' is for `m>=17`; m=11,13 low cases
  need abelianization/exact-class screens; extension to arbitrary sparse
  large-orbit root actions remains open.

## G3 follow-up report integration (2026-12-17)
Report: `docs/agent_g3b_report.md`; scripts/outputs:
`scripts/g3b_abelian_ball_check.py`, `g3b_core_state_audit.py`,
`g3b_twin_orbit_check.py`, `g3b_high_g3_probe.py` and matching
`output/g3b_*.json`.
- **Lemma G3-D (PROVED, audited):** if `G_m` has a surjection onto an
  elementary abelian `p`-group `V=F_p^d` with `p^d>=17`, then
  `|pi(B_8)|>=17`, hence `E_cl^{G_m}(B_8)>=17`. Proof by choosing basis
  images from the generating set and explicit coefficient-box subsets
  for all cases (d=1,p>=17; p=2,d>=5; p=3,d>=3; p=5,d>=2; p=7,d>=2;
  p>=11,d>=2). Valid.
- **Corollary G3-E (PROVED):** in any surviving `E_cl(B_8)<=16`
  candidate: every elementary abelian quotient has order `<=16`; for
  every abelian quotient `A`, `dim_{F_p}(A/pA)<=floor(log_p16)`
  (explicit rank table; no prime `>=17` divides `|A|` or `|G_m^ab|`);
  for every finite p-group quotient `Q`, `|Q/Phi(Q)|<=16` hence
  `d(Q)<=4(p=2), <=2(p=3), <=1(p>=5)`; for `p>=17`, `Q=1`; for
  `p in {5,7,11,13}`, `Q` is trivial or `C_p` (uses all generator images
  having order `<=16` and lying in the unique order-p subgroup of a
  cyclic p-group); p=3 at most 2-generated with generator-image orders
  `<=9`; p=2 at most 4-generated with generator-image orders `<=16`.
  **AUDIT CORRECTION (G3f-A2):** the generator-image order conclusions in
  nonabelian p-group quotients are FALSE/unsupported: D64 (d=2) has a
  generator of order 32 with E_cl(B8)=11<=16. Keep only
  |Q/Phi(Q)|<=16, rank bounds d<=4/2/1, p>=5 cyclic/abelian consequences
  and p>=17 Q=1.
- **Lemma G3-F (PROVED):** tight-budget conjugate-state witness
  dichotomy: if `s,t in S_eff` have P-conjugate roots and `ell` is
  minimal root-conjugator state-word length, `u=w t w^{-1}s^{-1}` is a
  kernel word of length `<=2ell+2`; if nontrivial then `ell>=4` and `u`
  is a delayed kernel word (G2 residual); if `ell<=3` then `u=1` and
  `s=w t w^{-1}` is a bounded-length conjugacy relation (`<=7`); it is
  word-redundant only if `w` avoids `s` (and/or the expressed state),
  see G3e audit correction S3 counterexample and G3d-5 avoiding form.
- **Corollary G3-G (PROVED):** tight-budget `g_3>=17` forces two states
  in one root P-class, hence G3-F dichotomy (short bounded conjugacy relation
  or delayed kernel); bounded `(g,P)` bounds A via G3-B; unbounded
  orbit/root data is G1 residual. No numeric universal `g_3<=4` proved.
- **Computational:** elementary abelian basis ball checks ;
  120 rerank core state audit (0/120 tight E_P=16; both g3=4 cores
  non-tight class-rich); 8/8 C3 twin-orbit deletions; 147 high-g3
  same-class probe tables 0 stage1 (1 stage2 proxy); all computational
  only.

## Corollary 69 (uniform bound on surviving abelian quotients, 2026-12-17)
**Status: PROVED.** Let `G_m` be a level quotient with
`E_cl^{G_m}(B_8)<=16` and let `A` be ANY abelian quotient of `G_m`
(with the induced generating set from the state generators).
1. Every state-generator image `a in A` has order `<=16`: otherwise the
   17 powers `a^j`, `-8<=j<=8`, are distinct elements of `pi(B_8)`
   (Lemma 7/30) and since abelian classes are singletons,
   `E_cl^A(B_8(A))>=17`, hence `E_cl^{G_m}(B_8)>=17` (Lemma 1/30).
2. For every prime `p`, the elementary abelian quotient `A/pA` has
   order `p^{r_p}<=16` (Lemma G3-D), so
   `r_2<=4, r_3<=2, r_p<=1 (p=5,7,11,13), r_p=0 (p>=17)`.
3. Hence the `p`-primary components are generated by at most `r_p`
   elements of order dividing the `p`-part of numbers `<=16`:
   `|A_2|<=16^4=2^16`, `|A_3|<=9^2=3^4`, `|A_5|<=5`, `|A_7|<=7`,
   `|A_{11}|<=11`, `|A_{13}|<=13`, and no prime `>=17` occurs.
Therefore every abelian quotient of `G_m` has order at most
\[
|A|\ \le\ 2^{16}\cdot 3^4\cdot 5\cdot 7\cdot 11\cdot 13
      \ =\ 26{,}568{,}622{,}080,
\]
with the extremal structure bounded by
`C_{16}^4 x C_9^2 x C_5 x C_7 x C_{11} x C_{13}`. In particular, the
abelian quotient families of arbitrarily large order or involving any
prime `>=17` are all cleared; only a finite explicit range of abelian
quotient orders/exponents can occur in a surviving candidate.
Proof. (1) is the generator-power argument; (2) applies Lemma G3-D to
the elementary abelian quotient `A/pA` of `G_m`; (3) uses finite abelian
`p`-group generation rank `r_p=dim A/pA` and the exponent bounds from
(1). Multiplying the primary bounds gives the numerical bound. QED.
**Audit:** direct combination of Lemma 7/30 and Lemma G3-D (proved);
note the bound is on the whole abelian quotient, not just its
Frattini quotient, because the generator-order bound `<=16` controls
the p-power exponents. No hidden hypotheses beyond `A` abelian quotient
and `E_cl^{G_m}(B_8)<=16`. Labelled PROVED.

## G2 follow-up (G2b) report integration with audit correction (2026-12-17)
Report: `docs/agent_g2b_report.md`; script/output:
`scripts/g2b_relation_module_audit.py`, `output/g2b_relation_module_audit.json`.
- **Lemma G2b-3 (PROVED):** for arbitrary state sets with root outputs in
  `P=V semidirect C_q`, `kappa:J_2->(Z/q)^A`,
  `kappa(g)=(pi_q(g|_a))_{a in A}`, is a `G_2`-conjugation-equivariant
  group homomorphism with `P`-invariant image; `ker(kappa)` is
  elementary abelian 2-group. Hence odd-order kernel injects under
  `kappa`.
- **Lemma G2b-1 (PROVED, exact F_11 linear-algebra certificate):** for
  the two-state standard q=11 presentation with arbitrary rotation
  section functions e_H,e_M under tight budget (so M^2 and [M,M^H] lift
  trivially), exact Gaussian elimination over F_11 shows
  `kappa([M,M^{H^k}])=0` for k=1..9, k=10 lies in the P-span of
  `kappa(H^11)`, module-product relator is in that span, and
  `kappa(J_2)=P.span(kappa(H^11))`. Hence
  `J_2 = (N cap J_2) * ker(kappa)` with
  `N=normal_closure_{G_2}(H^11)`, so `J_2/(N cap J_2)` is a 2-group and
  every odd-order element of `J_2` lies in the normal closure of
  `H^{11}`. Scope: two-state standard q=11 presentation only; extra
  roots and q=9 full section constraints remain open.
- **Lemma G2b-2 (PROVED):** 17-power abelian tariff: if a state image in
  an abelian quotient has order >=17, its 17 powers in B_8 give 17
  distinct classes, so E_cl>=17. In particular any cyclic C_{q^2}
  abelianization factor (generator image order q^2>=25) clears
  immediately. AUDIT CORRECTION: the claimed consequences "H^q
  nontrivial in any abelian quotient => ord(chi(H))>=22 (q=11) or >=18
  (q=9)" were false without a q-primary assumption (e.g. image orders
  2,4,8,16 or 6 can satisfy chi(H)^q !=1). The valid consequence is
  only when the actual image order is >=17; the earlier C_{q^2} release
  (q=11 22, q=9 21, q=5 26) remains valid because those images include
  a generator of order q^2.
- **OPEN:** derived-invisible H^11 in G_2' without M-inversion; extra
  effective state roots; q=9 full section-level constraints; q=5 order
  <=16 edge.

## G1-D follow-up report integration (2026-12-17)
Report: `docs/agent_g1d_report.md`; scripts/outputs:
`g1d_sparse_orbit_check.py`, `g1d_cosingleton_shifts.py`,
`g1d_singleton_witness_check.py`, `g1d_m11_abelianization_check.py` and
matching `output/g1d_*.json`.
- **Lemma G1d-A (PROVED):** for odd prime `m`, nonempty proper
  `T⊂Z/m`, and `1<=k<m`, the word `R^k` in the `{I,R,S}` template is a
  single `m^3`-cycle on depth 3 (coordinate formula
  `R^k(a,b,c)=(a+k,b+N_k(a),c+N_{N_k(a)}(b))` and carry analysis;
  spot-checked). Valid.
- **Lemma G1d-B (PROVED):** for `T={0}`, `m>=11` odd prime, and
  `0<=k<=7`, the cycle types of `S R^k` are explicitly computed
  (fixed points, `2m^2`-cycles, an `m^2`-cycle for even k, 2-cycles)
  and the eight types are pairwise distinct.
- **Lemma G1d-C (PROVED):** for `T={0}`, `k=1,2,3`,
  `W_k=S R^k S R^k` has root identity and cycle type
  `m^2(m-k-1)` fixed points plus `k+1` cycles of length `m^2`; the
  three are distinct/nonidentity.
- **Theorem G1d-D (PROVED):** for every odd prime `m>=11`, the singleton
  support `T={0}` template has at least 17 distinct (root `D_m`-class,
  depth-3 cycle-type) pairs on `B_8` (explicit witnesses `R^k k=1..8`,
  `S R^k k=0..7`, `W_1..W_3`, identity; counts 17(m=11),18(m=13),20
  (m>=17)). This analytically clears the singleton `T={0}` template.
- **Lemma G1d-E (PROVED UNDER HYPOTHESIS):** for m=11, assuming raw
  R-exponent mod121 and S-parity define a homomorphism
  `G_3->C_121 x C_2`, the abelianization-augmented tuple gives 67..69
  values for all low-cycle-type cases; GAP computes
  `AbelianInvariants(G_3)=[2,121]` for the complement case; full GAP
  homomorphism check timed out at 180s (hypothesis supported
  computationally, not proved).
- **COMPUTATIONAL / CORRECTION:** all singleton shifts have LB 19..24
  at m=11,13,17; all cosingleton shifts at m=17,19 have LB 17..21;
  m=13 cosingleton six shifts LB16 and m=11 many shifts LB15-16, so
  original G1-D for all m>=13 is false. Revised goal **G1-D'**:
  `m>=17` all proper T; m=11,13 low cases via abelianization/exact
  classes; m=11,13 abelianization tuple margin 67+; general singleton
  shifts outside t=0 and cyclic/affine/monomial templates remain open.

## Corollary 70 (uniform Frattini and rank bounds for nilpotent quotients, 2026-12-17)
**Status: PROVED.** Let `Q` be a finite nilpotent quotient of a level
quotient `G_m` with `E_cl^{G_m}(B_8)<=16`. Write
`Q = prod_p Q_p` as the direct product of its Sylow `p`-subgroups. Then:
1. For every prime `p`, `Q_p/Phi(Q_p)` is an elementary abelian quotient
   of `G_m`, so by Lemma G3-D its order is `<=16`:
   `p^{d(Q_p)} <=16`, hence
   `d(Q_2)<=4`, `d(Q_3)<=2`, `d(Q_p)<=1` for `p=5,7,11,13`, and
   `Q_p=1` for `p>=17`.
2. `Q/Phi(Q) = prod_p (Q_p/Phi(Q_p))` has order at most
   `16*9*5*7*11*13 = 720720`.
3. The minimal generator number satisfies
   `d(Q) <= max_p d(Q_p) <= 4` (for coprime direct factors a generating
   set can be chosen diagonally of size `max_p d(Q_p)`), and `Q` is
   generated by at most 4 elements, with the Sylow `p`-ranks bounded as
   in (1).
Proof. Each projection `Q->Q_p` and quotient `Q->Q_p/Phi(Q_p)` is a
quotient of `G_m`; the latter is elementary abelian, so Lemma G3-D gives
`|Q_p/Phi(Q_p)|<=16`. Burnside's basis theorem gives
`d(Q_p)=dim_{F_p}(Q_p/Phi(Q_p))=log_p|Q_p/Phi(Q_p)|`, yielding the rank
table and excluding primes `>=17`. Multiplying the primary Frattini
quotients gives `|Q/Phi(Q)|<=720720`. For `d(Q)`, projections force
`d(Q)>=d(Q_p)` for each `p`; conversely choosing `max_p d(Q_p)`
diagonal elements with coordinate generating sets generates each Sylow
factor and hence `Q`. QED.
**Audit:** direct application of Lemma G3-D to the elementary abelian
quotients `Q_p/Phi(Q_p)`, Burnside basis theorem, and coprime direct
product generation. Valid; note the order of `Q` itself is not bounded
by this argument (only its Frattini quotient and generator rank).
Labelled PROVED.

## G3c follow-up report integration (2026-12-17)
Report: `docs/agent_g3c_report.md`; script/output:
`scripts/g3c_state_orbit_audit.py`, `output/g3c_state_orbit_audit.json`.
- **Theorem G3c-1 (PROVED, audited):** tight-budget state-separation
  tariff: roots inject into `P\{1}`, roots lie in `B_1(P)`, and for each
  root P-class `C_j`, `n_j<=|C_j cap B_1(P)|`, so
  `g_3<=sum_j |C_j cap B_1(P)|<=|B_1(P)|-1<=|P|-1`. For every extra
  state `s` in a root class with representative `s_j` and minimal
  root-conjugator word length `ell`, `u=w s_j w^{-1}s^{-1}` has root
  identity and length `<=2ell+2`: if `ell<=3` then `u=1` and `s` is
  a short bounded-length conjugacy relation (length `<=7`; word-redundant
  only with an avoiding conjugator; see G3e correction); if `ell>=4`, either `u=1` (long
  word-redundancy length `>=9`) or `u!=1` is a delayed kernel word of
  length `>=10`. Corollary G3c-2 gives the bounded-conjugator tariff for
  `ell<=L`.
- **Theorem G3c-3 (PROVED, audited):** NO unconditional numeric `g_3`
  threshold holds under tight budget alone. Explicit automaton:
  `P=D_29` regular on 58 letters, states =identity plus all 57
  nonidentity root elements, all trivial sections. Then `G_n~=P`
  (finite), `B_8=P`, `E_cl=E_P=K(D_29)=16` tight, `g_3=57`, one
  reflection root class has 29 states (all short bounded conjugacy length
  <=3; some conjugators are self-using, see G3e S3 caveat); beta(8)=log58/8=0.5076<0.6, saturation=1. Thus any numeric
  `g_3<=4`/threshold must use stage-1/non-finite hypotheses or exclude
  root-only/self-conjugator/finite states. Important audit correction to
  G3 goal formulations.
- **Proposition G3c-4 (COMPUTATIONAL):** decorated-orbit distinctness
  alone is insufficient without stage/tight/non-finite hypotheses; 0/120
  rerank cores twin-compressible, 39/120 multiple orbits; random
  twin-reduced C2 A=4 tables with distinct decorated orbits have
  depth-3 LB 2..24.
- Residual goals recorded: G3c-G1 universal g3 threshold in stage-1
  unsaturated non-finite window; G3c-G2 conjugate-generator bound
  excluding self-conjugator/root-only; G3c-G3 decorated-orbit splitting
  under tight/stage; G3c-G4 small-rank p=2,3 quotient families.

## G2c follow-up report integration (2026-12-17)
Report: `docs/agent_g2c_report.md`; script/output:
`scripts/g2c_derived_invisible_audit.py`,
`output/g2c_derived_invisible_audit.json`.
- **Lemma G2c-1 (PROVED, audited):** for arbitrary finite state sets
  with roots in `P=V semidirect C_q` (q odd), `[J_2,J_2]<=ker(kappa)` is
  elementary abelian 2, and the odd-order subgroup of `J_2` is abelian
  (injects into `(Z/q)^A`; elementary abelian q for prime q). Extra
  state roots cannot make the q-primary kernel nonabelian.
- **Lemma G2c-2 (PROVED, audited):** for standard seeds q=5,9,11, if
  `chi(H)^q != 1` and `ord(chi(H))<=16` in an abelian quotient, the
  possible orders are exactly:
  q=5: {2,4,8,10,16}; q=9: {2,4,6,8,12,16}; q=11: {2,4,8,16}.
  **AUDIT CORRECTION (G2e-2):** using exp(J_2)|2q these sharpen to
  q=5 {2,10}, q=9 {2,6}, q=11 {2}; the old lists are supersets only.
  Orders >=17 clear by the 17-power tariff.
- **COMPUTATIONAL (major correction to reading G2b-1):** short-relator
  lifting plus derived-invisible `H^q` is NOT contradictory. Explicit
  two-active-state automata (states I,H,M; H-sections H on S, identity
  elsewhere; M root standard translation with identity sections) satisfy
  M^2=1, [M,M^H]=1 at level2 and H^q !=1 in G_2' (GAP):
  * q=5, S={0,1,2,3,4}: |G2|=250000, ab=[5], ord(H)=25, H^5 in G2';
    exact E_cl^{G2}(B8)=29>16 (cycle-type LB16).
  * q=9, S={0,1,2,4,6,8,10,12,14}: |G2|=223154201664, ab=[9], ord(H)=81,
    H^9 in G2'; B8=494, cycle-type LB28>16.
  * q=11, S={0,1,2,4,6,8,10,12,14,16,18}: |G2|=3213750657762304,
    ab=[11], ord(H)=121, H^11 in G2'; B8=490, cycle-type LB20>16.
  Thus derived-invisible delayed kernels exist, but are killed by class
  count screens; remaining G2 residual is the full class-budget
  condition `E_cl(B8)<=16`, not short relators/abelianization alone.
- **q=9 constraints (COMPUTATIONAL):** rotation-only constraints leave
  e_H unconstrained and force e_M=0 on binary transitions; full
  section-level constraints needed.
- **OPEN:** class-budget theorem ruling out derived-invisible H^q;
  extra effective state roots relation module; q=9 full constraints;
  q=5 order<=16 edge; q=11 exact class enumeration infeasible beyond
  cycle-type screens.

## G1e follow-up report integration (2026-12-17)
Report: `docs/agent_g1e_report.md`; scripts/outputs:
`g1e_singleton_shift_check.py`, `g1e_abelian_maq.py`,
`g1e_singleton_maq.py`, `g1e_sparse_families_check.py` and matching
`output/g1e_*.json`.
- **Lemma G1e-A (PROVED):** general depth-3 cycle-type formula for
  `P_k=S R^k` in the dihedral `{I,R,S}` template for arbitrary support
  `T` (odd prime m, 2k<m): cycle type determined by `(delta_k,r_k)`
  from window counts `N_k(a)`; fixed-root fiber one m^2-cycle or m^2
  fixed points; active root 2-cycle fibers one 2m^2-cycle each; rest
  m^2 2-cycles.
- **Lemma G1e-B (PROVED):** for singleton `T={t}` and every odd prime
  `m>=13`, the eight cycle types of `S R^k`, k=0..7, are pairwise
  distinct (explicit eight-case parameter table / interval check;
  script-verified). At m=11 exceptional collisions exist.
- **Lemma G1e-C (PROVED):** for singleton `T={t}`, `m>=13`, k=1,2,
  `W_k=(S R^k)^2` has root identity and cycle type `m^2(m-A_k)` fixed +
  `A_k` m^2-cycles with `A_1 != A_2`; nonidentity and distinct.
- **Theorem G1e-D (PROVED):** all singleton supports `T={t}` for odd
  primes `m>=13` are analytically cleared: witnesses `R^k` (k1..8),
  `S R^k` (k0..7), `W_1,W_2`, identity give 17 pairs at m=13 and
  >=17 for m>=17.
- **Theorem G1e-E (COMPUTATIONAL CERTIFICATE = PROVED via GAP + G2b-2):**
  GAP `MaximalAbelianQuotient` constructs actual epimorphisms for 19
  low-LB cases at m=11,13 and all 24 singleton shifts: m=11 invariants
  [2,121], |Ab|=242, ord(image R)=121; m=13 invariants [2,169], |Ab|=338,
  ord(image R)=169. Since image R order>=17, 17 powers of R in B_8 give
  17 distinct classes (G2b-2). Scope listed cases; replaces G1d-E
  hypothesis for those cases.
- **COMPUTATIONAL sparse probes:** cyclic C_m m=5 LB17..19 (m=7,11 cap);
  AGL(1,5) LB18..20 (p=7 cap); monomial d=3 LB12 but beta=.590<.6,
  d=4,5 LB19. No analytic general theorem for cyclic/affine/monomial yet.
- Residual G1-D' now: general multi-support T at m>=17 (computations
  support sampled patterns and all cosingleton shifts m=17,19); full
  exhaustive m=11,13 beyond scanned low cases; general cyclic/affine/
  monomial families.

### Corollary 69.2 (abelian quotient exponent and generator-rank structure, 2026-12-17)
**Status: PROVED.** In the setting of Corollary 69 (any abelian quotient
`A` of a level quotient `G_m` with `E_cl^{G_m}(B_8)<=16`):
1. Every state-generator image has order `<=16`, so the exponent of `A`
   divides `lcm(1,...,16) = 720720`; in particular every cyclic quotient
   of `G_m` has order `<=720720`.
2. The minimal number of generators of `A` is
   `d(A) = max_p r_p(A) <= 4` (not the sum): a finite abelian group's
   minimal generator number is the maximum of the p-ranks; equivalently
   `A` is generated by at most 4 elements, and its Sylow p-ranks are
   bounded by `r_2<=4, r_3<=2, r_p<=1 (p=5,7,11,13), r_p=0 (p>=17)`.
3. Every homomorphism `chi:G_m->B` into an abelian group has image of
   exponent dividing `720720` and image structure (as an abelian quotient
   of `G_m`) satisfying the above bounds.
Proof. (1) state images have order `<=16` by Corollary 69(1), and they
generate `A`, so the exponent of `A` divides the lcm of their orders,
which divides `lcm(1,...,16)`. (2) For a finite abelian group
`d(A)=max_p dim_{F_p}(A/pA)`; Corollary 69(2) bounds each `r_p`. (3) The
image of `chi` is an abelian quotient of `G_m`; apply (1)-(2). QED.
**Audit:** direct from Corollary 69 and standard finite abelian group
structure; no hidden hypotheses. Labelled PROVED.

## Route A follow-up report integration with audit correction (2026-12-17)
Report: `docs/agent_routeA_report.md`; script/output:
`scripts/routeA_type_derived_audit.py`, `output/routeA_type_derived_audit.json`.
- **Lemma RA6 (PROVED):** bounded-exponent collapse for any infinite
  f.g. residually finite group with faithful finite filtration generated
  by <=r images: if exp(G_n)|m uniformly then G finite (restricted
  Burnside + stable orders + inverse limit). Removes branch/level-
  transitivity from Lemma29; applies to all infinite finite-state
  automaton groups; level exponents unbounded.
- **Lemma RA7 (PROVED AFTER AUDIT CORRECTION):** define
  `N_S(T)={S-smooth n: tau(n)<=T}`, `M_S(T)=max N_S(T)`,
  `E_S(T)=lcm N_S(T)`. Any finite group H generated by <=r elements
  with primes in S and at most T cycle types (faithful permutation
  action) has exp(H)|E_S(T), |H|<=|R(r,E_S(T))|. AUDIT CORRECTION: the
  report's earlier `T`-th smallest S-smooth definition was FALSE for
  multi-prime S (C3 has 2 cycle types but max order3>2); correct proof
  uses divisor closure: if g has order n, all divisors d|n occur as
  orders of powers, so tau(n)<=T. Corrected tables recorded in report.
- **Theorem RA8 (PROVED):** no infinite finite-state automaton group
  has uniformly bounded level cycle-type count; with prime support S
  finite (Lemma16/28), tau(G_n) -> infinity. Rules out bounded-type
  regular-like model including unbounded exponent/nonsolvable;
  subexponential type growth remains open.
- **RA8.1 (COMPUTATIONAL):** corrected S-smooth divisor-bounded tables
  for S={2},{2,3},{2,3,5}; atlas derived2 extraction unaffected.
- Open Route A gaps unchanged: quantitative L1', D', Step1 support
  multiplication/Cover, S'.

## Route B/C follow-up report integration (2026-12-17)
Report: `docs/agent_routeBC_report.md`; script/output:
`scripts/routeBC_transfer_checks.py`, `output/routeBC_transfer_checks.json`.
- **Lemma RB5 (PROVED, audited):** for a surjection pi:G->Q of finite
  groups with kernel K, `f_Q(pi B) <= f_G(B) <= |K| f_Q(pi B)`. Lower
  is Lemma1; upper: every G-class over a Q-class D meets every K-coset
  over D (Lemma43) in r>=1 disjoint elements subset of a |K|-element
  coset, so at most |K| G-classes over D. For level quotients
  `f_{W_n}(R)<=f_{W_m}(R)<=|K_{m,n}| f_{W_n}(R)`.
- **Lemma RB6 (PROVED):** ball-level lifting multiplicity bound:
  `f_Q(R)<=f_G(R)<=L_R f_Q(R)`, L_R max number of G-classes over a met
  Q-class, L_R<=|K| for finite kernel.
- **Lemma RB7 (PROVED):** geometric radii `R_{j+1}<=C R_j`: if
  `f_G(R_j)>=e^{cR_j}` then `f_G(R)>=e^{(c/C)R}` for large R.
- **Lemma RB8 (PROVED):** shell/diagonal criteria: shell bound =>
  exponential classes; `f_{W_n}(2n)>=p^n` => all-radii rate logp/4;
  radius-growth `f_{W_m}(2m+2)>=p f_{W_m}(2m)` => diagonal bound.
- **Lemma RB9 (PROVED UNDER HYPOTHESES):** typical-fiber T with
  class-function invariant fibers size <=P(R) on density e^{-delta R}
  gives classes >=e^{(beta-delta-o(1))R}.
- **Theorem RC2 (PROVED):** scaled diagonal criterion SD
  (`E_cl^{G_{n_j}}(B_{R_j})>=e^{cR_j}` on geometric radii) => T at rate
  >=c/C; fixed R=8 F8 cannot supply this.
- **Corollary RC3 (PROVED UNDER HYPOTHESES):** converse under
  `L_{R_j}<=e^{o(R_j)}`; finite-kernel levels have L<=|K_{m,n}|.
- **COMPUTATIONAL diagnostics:** diagonal exact rates 0.6931,0.8598,
  0.8762; multipliers; fixed-R stabilization with depth; kernel global
  bounds vacuous (log|K_{4,5}|~20342 vs class log ratio<=.083), so
  ball-local multiplicity is the real issue; D4 R=8 mass<=64 =92.6%,
  lower class bound 189.84 rate .6558; Fink ceiling illustrative.
- Open Route B/C goals sharpened: B-G1 radius-growth/diagonal; B-G2
  typical-fiber T; B-G3 centralizer genericity; B-G4 length-graded
  residual loss/ball-local lifting multiplicity; C-G1 scaled SD;
  C-G2 converse multiplicity condition.

## G3d follow-up report integration (2026-12-17)
Report: `docs/agent_g3d_report.md`; script/output:
`scripts/g3d_stage_root_audit.py`, `output/g3d_stage_root_audit.json`.
- **Lemma G3d-1 (PROVED, audited):** tight-budget root-cover collapse: if
  root set `R=pi(S_eff)=P\{1}`, then length-2/3 root relations force
  `G_m≅P` finite. Hence the D29 root-cover example collapses to finite
  under ANY tight section assignment; it only refutes an unconditional
  tight-budget threshold, not a non-finite-window candidate.
- **Lemma G3d-2 (PROVED):** short-presentation collapse: if root group P
  has a presentation on state roots normally generated by relators of
  length `<=8`, tight budget forces `G_m≅P`.
- **Lemma G3d-3 (PROVED):** if root diameter wrt state generators is
  `<=2`, tight budget forces `G_m≅P`.
- **Corollary G3d-4 (PROVED):** tight non-finite candidate must have
  `g_3=|R|<=|P|/2` (otherwise product set R vs pR^{-1} gives diameter<=2
  and collapse), root diameter>=3, and root presentation girth/
  normal-generation length>8.
- **Lemma G3d-5 (PROVED):** for a minimal generating set S_eff and
  s,t in same P-class with an avoiding root-conjugator w in
  S_eff\{s}, u=wtw^{-1}s^{-1} cannot be1 (minimality) and tightness
  forbids |u|<=8; hence |w|>=4 and u is a delayed kernel word length
  >=10. Eliminates short/long word-redundancy for avoiding conjugators.
  Caveat: if every root conjugator uses s, statement is vacuous.
- **Computational (G3d-6):** exhaustive V4 diameter<=2 check (21/6561
  tables satisfying short relators all |G2|=4); root-injection
  decorated-orbit V4 A=5 random tables 125/160 uncapped with LB<17
  (min4), stage1-like sample LB29; D29 collapse numbers. Confirms
  decorated-orbit distinctness insufficient without tight/stage.
- Open G3: numeric stage-1-window g3 threshold now constrained by
  `g3<=|P|/2`, diameter>=3, girth>8; P-independent conjugate bound
  with self-conjugator caveat; decorated-orbit splitting under
  tight/stage; small-rank p=2,3 quotient families.

## Lemma 71 (central state-generator order bound, 2026-12-17)
**Status: PROVED.** Let `G_m` be a level quotient with
`E_cl^{G_m}(B_8)<=16`, and let `Q=G_m/N` be any finite quotient with
images of the state generators `x_s`. Then:
1. If some `x_s` lies in the centre `Z(Q)`, then `ord(x_s)<=16`.
2. More generally, if a word `w` of length `<=8` in the state generators
   evaluates in `Q` to a central element `z`, then the number of distinct
   powers `z^j` represented by powers/words within `B_8` is bounded by
   the class budget; in particular a central element represented by a
   single state generator cannot have order `>=17`.
3. If a quotient `Q` is generated by central state-generator images
   (i.e. `Q` is abelian), this recovers Corollary 69(1); in general it
   controls the central contribution of every generator.
Proof. (1) If `ord(x_s)>=17`, the 17 elements `x_s^j`, `-8<=j<=8`, are
represented by words `s^j` of length `|j|<=8`, hence lie in
`pi(B_8(G_m))=B_8(Q)`, and are pairwise distinct because
`0<|j-j'|<=16<ord(x_s)`. Since `x_s^j in Z(Q)`, each is a singleton
`Q`-conjugacy class. Thus `B_8(Q)` meets at least 17 `Q`-classes, so
`E_cl^Q(B_8(Q))>=17` and by Lemma 1 `E_cl^{G_m}(B_8)>=17`, contradiction.
(2)-(3) immediate from (1) and the definitions. QED.
**Audit:** direct power-count and singleton-class argument; no hidden
hypotheses. Labelled PROVED.

### Corollary 71.1 (central-ball class screen, 2026-12-17)
**Status: PROVED.** For any finite quotient `Q` of a level quotient with
`E_cl^{G_m}(B_8)<=16`, one has
\[
|B_8(Q)\cap Z(Q)|\le 16.
\]
Indeed every element of `B_8(Q) cap Z(Q)` is a singleton `Q`-conjugacy
class (central elements are conjugate only to themselves), so distinct
central ball elements give distinct classes meeting `B_8(Q)`. In
particular:
- every central word in `B_8(Q)` (a commutator of commuting generator
  images, a power of a central state image, a central factor element)
  consumes one class; 17 distinct such elements clear the quotient;
- this is the `D={1}`/upper-central-layer-1 part of Lemma 33 made
  explicit as a quotient-family screen.
Proof. Central elements are singleton classes; apply Lemma 1 and count
classes met by `B_8(Q)`. QED.
**Audit:** immediate from centrality; no hidden hypotheses. Labelled
PROVED.

### Corollary 71.2 (central direct-factor bound, 2026-12-17)
**Status: PROVED.** Suppose `Q=Q_0 x K` with `K` a central direct factor
which is a quotient of `G_m` (e.g. `Q` itself and a quotient map that
projects onto `K`). If `E_cl^{G_m}(B_8)<=16`, then `K` is an abelian
quotient of `G_m` and therefore obeys Corollary 69/69.2:
`|K|<=2^16*3^4*5*7*11*13`, `exp(K)` divides `720720`, and `d(K)<=4`.
Proof. A direct factor is a quotient via projection; `K` is abelian
(central direct factor in this statement), so Corollary 69 applies to
the abelian quotient `K` of `G_m`. QED.
**Audit:** direct from Corollary 69/69.2; note the central direct-factor
assumption is stronger than needed (any abelian quotient is bounded).
Labelled PROVED.

## Theorem 72 (gap disjunction for the no-automata-survive theorem T, 2026-12-17)
**Status: PROVED (conditional implication from the listed proved route
theorems).** Let `G` be a finite-state Mealy automaton group of
exponential word growth, with level quotients `G_n`, word balls `B_R`,
and exact class counts `f_G(R)`. Then T ("`G` has exponential conjugacy
growth") follows from ANY ONE of the following open hypothesis packages:
1. **Route A (S'/D' package):** type-poor finite-state exponential-growth
   automata are virtually free or solvable (S'), together with the
   finite-level derivation RA5: (Cover)+(L1')+(D') => type-poor =>
   solvable. By RA4 and the literature theorems (free-product conjugacy
   growth for virtually free exponential-growth groups;
   Breuillard-de Cornulier for solvable non-virtually-nilpotent groups),
   T follows. (Proved reductions: RA1, RA2=Lemma29, RA3=Cor28.5, RA6,
   RA7 after correction, RA8 bounded-type collapse; remaining L1', D',
   Step-1 support multiplication/Cover.)
2. **Route B1 (radius-growth package):** for the compatible level
   quotients `W_m` there is an absolute `p>1` with
   `f_{W_m}(2m+2)>=p f_{W_m}(2m)` eventually; then RB8/RB3 gives
   `f_{W_n}(2n)>=p^{n-m0}`, and transfer RB1 gives exponential class
   growth of `G` at rate `(log p)/2` (or all-radii rate `log p/4`).
3. **Route B2 (typical-fiber package):** for an exact class-function
   invariant on the level ball of density `e^{-delta R}` the fibers have
   size `poly(R)` with `delta<beta` (lemma T); then RB9 gives
   `e^{(beta-delta-o(1))R}` classes.
4. **Route C (scaled diagonal package SD):** there exist geometric radii
   `R_j`, levels `n_j`, and `c>0` with
   `E_cl^{G_{n_j}}(B_{R_j})>=e^{c R_j}`; then RC2/RB7 gives exponential
   class growth at rate `>=c/C` (where `R_{j+1}<=C R_j`).
Conversely (under small ball-local lifting multiplicity
`L_{R_j}<=e^{o(R_j)}`), exponential class growth implies SD (RC3).
Thus the remaining analytic gap for T is exactly the disjunction of
these packages (or an equivalent quotient-witness/entropy theorem).
The finite-window target F8 is the `R=8` slice: it follows once the
residual goals G1-D', G2 (class-budget/derived kernel), and G3 (stage-1
`g_3` threshold/decorated-orbit split) are closed; F8 alone does not
imply T without the scaled promotion of package 4.
Proof. Combine RA4/RA5, RB1-RB3/RB9, RC2, RC3 and Lemma 1 (transfer);
each implication is already proved in the cited results. QED.

## Route A2 report integration (2026-12-17)
Report: `docs/agent_routeA2_report.md`; script/output:
`scripts/routeA2_gap_audit.py`, `output/routeA2_gap_audit.json`.
- **Lemma RA9 (PROVED, audited):** section word-length bound: for any
  word w of length<=R in states and inverses and any vertex v, section
  w|_v is represented by a word of length<=R. Rigorous Step-1 fragment;
  collision-free ordered support encoding remains open.
- **Lemma RA10 (PROVED):** in RA7 setting, derived length
  ell(H)<=Lambda_{r,S}(T)=floor(log2 |R(r,E_S(T))|); derived-series
  factors give |H|>=2^{ell(H)}.
- **Corollary RA10.1 (PROVED):** T_*(r,S,d)=min{T: |R(r,E_S(T))|>=2^d}
  exists; every finite solvable H of rank<=r, primes in S, derived
  length d acting faithfully has >=T_*(r,S,d) cycle types. Unconditional
  but non-effective (restricted Burnside bounds non-explicit).
- **Lemma RA11 (PROVED reduction):** under Cover
  B_{R_n}(G)->G_n, type-poor tau(G_n)<=e^{eps R_n} gives
  ell_n<=Lambda_{r,S}(floor(e^{eps R_n})); Route A reduces to explicit
  finite-group L1-explicit (T_*(r,S,d)>=e^{c d^2}) or D-effective plus
  effective restricted-Burnside upper bound, together with Cover.
- **Lemma RA12 (PROVED):** full wreath Q=A wr B (B<=S_r):
  k(Q)>= (1/|B|) sum_{b in B} k(A)^{c(b)} >= k(A)^r/|B|; for B=S_r,
  k(Q)>=C(r+k(A)-1,k(A)-1). Class-count bound (not cycle-type), so
  Step-1 cycle-type multiplication remains open.
- Open gaps confirmed: S', D', explicit L1'/effective RB rate, Step-1
  ordered support encoding + Cover.

## Route C2 report integration (2026-12-17)
Report `docs/agent_routeC2_report.md`; script/output
`scripts/routeC2_scaled_screen_check.py`, `output/routeC2_scaled_screen_check.json`.
- **RC2-1 (PROVED, audited):** every screen proved for arbitrary subsets
  `B∋1` holds for `B=B_R(G_n)` at all `n,R`; threshold corollaries are the
  `R=8` slice. Audit correction: the report's parenthetical "Lemma 7
  order bound ord(x)<=2R" was inaccurate; Lemma 7's abelian ball test uses
  powers `x_i^k` with `|k|<=R` and yields threshold conclusions, not a
  general order<=2R bound. Patched in report.
- **RC2-2 (PROVED):** geometric radii `R_{j+1}<=C R_j` and screen term
  `L_j(n_j,R_j)>=e^{cR_j}` imply `f_G(R)>=e^{(c/C)R}` for large R via
  transfer + RB7.
- **RC2-3 (PROVED):** scaled elementary-abelian box statement; at fixed
  radius `R>=8`, `|pi(B_R)|>=17` when `p^d>=17`; polynomial in R before
  saturation.
- **RC2-4 (PROVED):** any abelian quotient A of `G_n` satisfies
  `|B_R(A)| <= (2R+1)^r = O(R^r)`; abelian screens are at most polynomial
  in R and never exponential.
- **RC2-5 (PROVED):** any elementary abelian p-quotient V of `G_n` has
  `dim V<=r`, `|V|<=p^r` and `p` divides `|P|` (root-prime pool), so its
  ball is uniformly bounded; elementary abelian screens only give constants.
- **RC2-6 (PROVED, conditional structural):** exponential promotion must
  use a nonabelian class-function/cycle-type/character screen, a
  normal/chief-layer internal class/mass term, kernel/fusion or
  affine-orbit class count, stratified collision term, or a direct
  growth-rate theorem.
- **Open exact gap RC2-MH (GOAL):** radii `R_j->∞` geometric and levels
  `n_j` with a nonabelian screen term (equivalently
  `E_cl^{G_{n_j}}(B_{R_j})>=e^{cR_j}`). MH1 level/radius avoiding
  saturation; MH2 nonabelian exponential term; MH3 promotion by RB7.
  F8 fixed-radius residual alone cannot supply this.

## G2d report integration (2026-12-17)
Report `docs/agent_g2d_report.md`; script/output
`scripts/g2d_derived_invisible_audit.py`, `output/g2d_derived_invisible_audit.json`.
- **Lemma G2d-1 (PROVED, audited):** for q in {5,9,11}, any finite
  state set with roots in P_q and level-2 kernel J_2=ker(rho): every
  odd-order subgroup K<=J_2 injects under kappa into (Z/q)^A (A=2q).
  Hence K is abelian; for prime q elementary abelian rank <=2q; for
  q=9 exponent divides 9 and <=18 generators. [J_2,J_2]<=ker(kappa),
  ker(kappa) elementary abelian 2. Independent of number r of extra
  effective states. Audit: uses G2b-3(a,c) under its stated arbitrary
  state-set hypotheses; valid.
- **Lemma G2d-2 (PROVED; counts by finite enumeration):** root-class
  monotonicity E_cl^{G_2}(B_8)>=E_P(B_8), with exact E_P(B_8)=8,13,16
  for q=5,9,11. If equality holds, distinct G_2-classes project to
  distinct P-classes and every length<=8 root relator is trivial:
  ker(rho) cap B_8(G_2)={1}. In particular q=11 with E<=16 is forced
  to E=16 and tight rigidity; delayed kernel must start length>=9.
  Audit: surjection of met class sets valid; nonidentity kernel element
  is never conjugate to 1. Counts certified by script enumeration.
- **Theorem G2d-3 (PROVED BY EXHAUSTIVE FINITE COMPUTATION, audited):**
  q=5 standard multiset H-section family (M root-only, H sections H on
  S subset A=10, 1024 masks): exactly 512 commute [M,M^H]=1 (iff
  bit0=bit1), 510 have H^5!=1. Of these 398 have G_2^ab=[25] and
  ord(H_ab)=25 so G2b-2 clears with >=17. All 112 derived masks
  (|S|=5) have B_8=484, group order 250000, 136 classes, exact
  E_cl^{G_2}(B_8)=29. Therefore E_cl>=17 for all 510; no q=5
  H-section counterexample with E<=16. Small-order edge (sharpened by G2e-2 to q5 {2,10}, q9 {2,6}, q11 {2}; old {2,4,8,10,16}
  does not occur in this family.
- **q=9/q=11 (COMPUTATIONAL only):** q=9 sample of 40 masks (one
  LB=16 pattern with exact E_cl=24, order 11337408); q=11 sample of 25
  masks all cycle LB=20. Not proofs for all masks.
- Open G2 goals: arbitrary extra state roots r<=16 beyond kappa rank
  cap; exhaustive q=9/q=11 section-level classification; exact q=11
  class enumeration; long-relator kernel elements outside B_8.

## Route B2 report integration (2026-12-17)
Report `docs/agent_routeB2_report.md`; script/output
`scripts/routeB2_fiber_transfer_checks.py`, `output/routeB2_fiber_transfer_checks.json`.
- **RB10 (PROVED):** inverse-fiber transfer identity
  #Inv(B)=sum_{x in B} 1/F(Inv(x)) = |B| E[1/F]. For class function
  Inv, E_cl^G(B)>=#Inv(B), equality if separating. Threshold/bin bounds
  RB10.3/10.4 follow by fiber counting.
- **RB11 (PROVED):** ball-local lifting multiplicity
  t_D<=min(|K|,b_D), f_G(B)<=sum_D min(|K|,b_D)<=min(|K| f_Q(pi B),|B|)
  <=L_pi(B)f_Q(pi B). Audit: t_D<=|K| proved by representing every
  G-class over D via xk (k in K); t_D<=b_D by choosing a ball point.
  valid.
- **RB12 (PROVED):** tower product sandwich
  f_{G_s}(B_s)<=f_{G_0}(B_0)<=(prod_i L_i)f_{G_s}(B_s), L_i<=|K_i|.
- **RB13 (PROVED identity):** exact inverse-fiber criterion
  (1/R)log f_G(R)=beta_R+(1/R)log E[1/F_R]; typical-fiber T is a
  sufficient density mechanism, not the only one.
- **RB14 (PROVED):** residual-loss fiber identity r_g =
  |[g]_G∩pi^-1(q)| = [pi^-1(C_Q(pi g)):C_G(g)]
  = |K||C_Q(pi g)|/|C_G(g)| <=|K|, independent of q in D; factor form
  (|K|/|K∩C_G|)|C_Q:im C_G|.
- **RB15 (PROVED):** length-graded bound m_g(R)<=sum_{q in D∩pi(B_R)}
  min(r_g,n_R(q))<=d_R(g) r_g and m_g<=min(d_R g,|B_R|); isolates
  projected-ball addressing d_R(g), local fiber multiplicity n_R(q),
  residual-loss factor r_g. Uniform control open.
- **COMPUTATIONAL D4 R=8:** ball 13121, exact invariants 1107,
  E[1/F]=0.08437, max fiber 152; exact count vs threshold-64 T bound
  196.2 (ratio 5.64), threshold-32 bound 345.3, crude ball/M 86.3.
  Recorded radius ratios only up to R=8 and not at target 2m->2m+2;
  empirical only. Fixed-R tower ratios do not bound L_R.
- Open Route B: prove radius-growth at target radii; prove density/
  inverse-expectation; uniform subexponential control of tower product
  L_i and centralizer/addressing factors.

## G1f report integration (2026-12-17)
Report `docs/agent_g1f_report.md`; scripts `scripts/g1f_*.py`, C cores
`scripts/g1f_census_core.c`, `scripts/g1f_census_split_core.c`; outputs
`output/g1f_*`.
- **Lemma G1f-A (PROVED, audited):** exact symbolic depth-3 cycle-type
  formula for arbitrary words length<=8 in {R,r,S}, via root affine map
  sigma_w(a)=alpha a+beta mod m and section exponent
  e_w(a)=sum c eps(sl a+sh); cycle lengths in {1,2,m,m^2,m^3,2m,2m^2}.
  Self-tested against direct permutations at m=11,13.
- **Lemma G1f-B (PROVED, audited):** for odd prime m>=11 and proper
  nonempty T, the four root-identity words 1, RSRS, RSRSrSrS, RRSRRS
  give at least three distinct root-identity cycle types using
  z_A=|C∩rho(C)|, z_C<=z_A equality only when zero, and
  1<=z_B<=m-1; proof valid (z_B=m forces |T| divisible by m via
  g(a)=eps(a)+eps(-a-1) constant). Checked exhaustively m=11,13 and
  5000 random supports at m=17.
- **Theorem G1f-C (PROVED, audited; closes G1-D′):** for every odd
  prime m>=17 and every nonempty proper T⊂Z/m,
  E_cl^{G_3}(B_8)>=17. Proof uses truncation tau:G_3->G_2 and section-sum
  homomorphism Phi(g)=sum_a e_g(a) mod m. phi_T=Phi∘tau:G_3->Z/m has
  phi_T(R)=|T|, phi_T(S)=0; since 0<|T|<m and m prime, phi_T(R)
  generates Z/m (order m>=17), and R^j (-8<=j<=8) have pairwise
  distinct images j|T| mod m. Distinct abelian images cannot be
  conjugate. Audit: all steps valid; composite extension holds when
  gcd(m,|T|)=1 and m>=17. No hidden T-shape hypothesis.
- **Lemma G1f-D (PROVED):** cyclic sparse template m>=17: R^j j=-8..8
  give 17 distinct root classes in abelian C_m.
- **Lemma G1f-E (PROVED):** affine rank-one template AGL(1,p), p>=17:
  H^j gives 16/17 distinct multiplier classes for p=17/p>=19 plus
  translation class, so >=17 root P-classes.
- **Exhaustive support census + G1f-F (COMPUTATIONAL CERTIFICATE):**
  m=11 2046 supports min LB14, 273 LB<17; m=13 8190 supports min LB15,
  230 LB<17; m=17 131070 supports min LB17, none below. All 503 low
  cases cleared by actual GAP MaximalAbelianQuotient epimorphisms:
  m=11 Ab=[2,121], ord(image R)=121; m=13 Ab=[2,169], ord(image R)=169;
  so 17 powers distinct. All proper supports at m=11,13 cleared.
- **COMPUTATIONAL:** structured large primes 19,23,29,31 all LB>=17;
  monomial templates d=3..8: d=3 B8=112 beta .590<.6; d=4..8 tested
  LB>=19. General analytic monomial family remains GOAL.

## Route C3 report integration (2026-12-17)
Report `docs/agent_routeC3_report.md`; script/output
`scripts/routeC3_nonabelian_scaling.py`, `output/routeC3_nonabelian_scaling.json`.
- **RC3-A (PROVED logical audit):** every screen lower bound >=e^{cR}
  implies E_cl>=e^{cR}; converse not implied by the screen list.
  RC2-MH is sufficient for T, not logically equivalent through lossy
  screens.
- **Lemma RC3-1 (PROVED):** depth lower bounds. G_n<=W_n=S_d wr...wr S_d;
  log|G_n|<=C_d(d^n-1), so E_cl>=e^{cR} forces n>=log_d R-O(1);
  cycle-type-only screens need n>=2 log_d R-O(1) because
  p(d^n)<=exp(O(d^{n/2})).
- **Lemma RC3-2 (PROVED):** commutator-ball mass
  |B_R(Q)| <= (2R+1)^r |B_{2R}(Q)∩Q'|. Exponential word growth plus an
  R-separating level n(R) forces |B_{2R}(G_{n(R)})∩G_{n(R)}'|
  >= e^{(beta-o(1))R}.
- **Cor RC3-2a (PROVED):** if separating levels are class<=2, Q'<=Z(Q)
  and every element of Q' is a singleton class; hence
  E_cl(B_{2R})>=|B_{2R}∩Q'|>=e^{(beta-o(1))R}, giving SD/T.
- **Cor RC3-2b (PROVED counterexample):** nonabelian level kernels/chief
  factors not forced; binary lamplighter C2 wr Z has exponential word
  growth and metabelian level quotients with abelian derived subgroup.
- **Lemma RC3-3 (PROVED):** if N=Q' abelian, o_N=[Q:N C_Q(N)], then
  c_N(L_R)>=ceil(|L_R|/o_N) and
  E_cl^Q(B_{2R})>=ceil(|B_R|/((2R+1)^r o_N)). In particular if
  log o_N=o(R), SD follows. Valid.
- **Exact missing quantity:** ball-local fusion defect
  F_N(R)=d_N(L_R)/c_N(L_R) <= min(o_N,|L_R|); sufficient inequality
  log d_N(L_R)-log F_N(R)>=cR. Global o_N can be exponentially large
  and is often vacuous. GOAL.
- **Lemma RC3-4 (PROVED synthesis):** collision inequality
  2log|(L_i)_u|-logSigma_{i,u}-log o_i>=cR; chief product criterion
  k>=alpha R, q_j>=2, log o_i=o(R); class-function tuple t>=e^{cR}.
  None of the inputs is known in general.
- **Theorem RC3-6 (PROVED UNDER HYPOTHESES):** for lamplighter level
  quotients under standard normal form N_n=C2^{n-1}, o_n<=2(n-1),
  geometric radii R_j=2^j, n_j=6R_j yield
  E_cl^{Q_{n_j}}(B_{R_j}) >= exp((log2/6-o(1))R_j), any
  c<log2/6 ~0.11552. Conditional; normal form verified only n=6,8,10.
- **COMPUTATIONAL:** lamplighter Q_n n=6,8,10 (|N|=32,128,512; o=8,8,16;
  ball∩N at n=10 R=4,6,8,10: 4,10,24,56); atlas cycle-type rates
  decelerating/saturating, global kernel growth much faster than metric
  access; alternating tower is not finite-state.
- Missing disjunction after C3: depth/access (MH1'), ball-local
  fusion/mass inequality (13), collision/chief-layer/class-function
  exponential inequality; promotion MH3 already proved.

## G3e report integration (2026-12-17)
Report `docs/agent_g3e_report.md`; scripts `scripts/g3e_*.py`; outputs
`output/g3e_boundary_reflection.json`, `g3e_mtwin_orbit_check.json`,
`g3e_slack_audit.json`.
- **G3e-1 (PROVED, audited):** under tight zero excess
  E_cl^{G_m}(B_8)=E_P, every intermediate level is tight,
  g_j=g_1=|R_1|, pi_j injects S_j onto distinct nontrivial root outputs,
  no root-identity/duplicate-root effective states; g_3=g_1<=|P|-1.
- **G3e-2 (PROVED, audited):** under tight + non-finite, with
  R=pi_m(S_m), B_1(P)={1}∪R∪R^{-1}, one has |B_1(P)|<=|P|/2;
  writing i=|R∩R^{-1}|, 1+2g_m-i<=|P|/2, hence g_m<=|P|/2-1 and
  g_m<=(|P|-2)/4 if R∩R^{-1}=∅. Sharpened via symmetric B_1 product
  set argument; strict failure gives root diameter<=2 and finite
  stabilization (G3d-3). Valid.
- **G3e-3 (PROVED):** tight budget gives pi_m:B_k(G_m)->B_k(P)
  bijection for k<=4; |B_{2k}|<=|B_k(P)|^2 and
  |B_{2k+1}|<=|B_k(P)||B_{k+1}(P)| for 2k+1<=7; |B_8|>=122 =>
  |B_4(P)|>=12 and g_m>=2 (g_m=1 gives cyclic ball <=17). Lift count
  over p∈B_8(P) bounded by factorizations p=ab in B_4(P). Valid.
- **G3e-4 (PROVED; part3 conditional):** with E<=16, b=16-E_P,
  nonidentity kernel classes in B_8 <=E-E_P<=b. Root-identity effective
  states give kernel witnesses in B_1; duplicate-root states give
  injective per-root witnesses in B_2∩ker. If each kernel class meets
  ker∩B_2 in <=M elements then per root <=1+bM states, D<=r b M,
  u<=bM. No numeric M bound proved. Audit: valid, don't overclaim D<=b.
- **G3e-5 (PROVED, audited with wording fix):** level-m effective
  columns c_m(a) in C(g_m) with g_{m-1}<=g_m; m-twin P-orbits defined
  by equivariant bijection, equal columns, and restricted-conjugacy
  condition (c). Deleting a twin orbit preserves G_m, root P, g_m and
  B_8/E_cl statistics. In m-twin-reduced automata, P-orbits of size s
  are at most Λ_s(g_m)=(s!)^{g_m}(g_m+1)^{g_m s}; total letters in
  orbits <=s0 bounded by sum sΛ_s, independent of |P| for fixed
  g_m<=g0. Hence unbounded A with bounded g_m forces unbounded P-orbit
  (sparse large-orbit G1 regime). Audit correction: raw restriction map
  S_j->S_{j-1} is not injective; g_{j-1}<=g_j follows by lifting
  effective actions. Patched in report.
- **Audit corrections to prior G3 claims:** (i) G3c-1 ell<=3 branch
  only gives bounded conjugacy s=w t w^{-1}; it is NOT word-redundancy
  if w contains s/t. S3 counterexample s=(01), t=(12), w=st shows
  t∉<s> yet w s w^{-1}=t, and no word avoiding t conjugates s to t.
  Use G3d-5 avoiding-conjugator formulation. (ii) G3b rerank E_cl range
  corrected: 114/120 cores E_cl>=24..85; 6/120 cores have E_cl=6 with
  order54, ball17, E_P=3, beta=0.354<0.6, not stage1 tight. Shared docs
  corrected accordingly.
- **COMPUTATIONAL:** D_m reflection boundary R=all reflections except
  one, m=29 gives |P|=58, K=16, g_3=28=|P|/2-1, diameter3, B_8=P, tight
  root-only E=16 (attains G3e-2 equality; finite, beta .5076, sat1).
  GAP confirms short relators length<=4 present D_m for m=5..29, so
  tight sections on it collapse (G3d-2). 625/625 level-2 twin
  compression tests preserve G_2 order (544 non-raw); slack audit
  38/120 root-identity states, 20/120 duplicate-root extras, all
  class-rich; E_cl=6 six cores inspected.
- **Open G3e-O1..O8:** main ones: P-independent g3 threshold/structural
  tariff under full tight stage window; bound M/slack inflation; sparse
  large-orbit decorated-orbit splitting (shared G1); self-conjugator
  same-P-class multiplicity; delayed kernel length 9..16 ball inflation;
  analytic g3>=3?; small-rank p=2,3 quotients.

## Main-thread strengthening after Route C3 (2026-12-17)
### Lemma RC3-2' (infinite-group commutator mass; PROVED, audited)
Let G be any finitely generated group generated by r elements
g_1,...,g_r, let B_R=B_R(G) be the symmetric word ball, and let
N normal in G be such that G/N is abelian (in particular N=G').
Then
\[
|B_R(G)| \le (2R+1)^r\, |B_{2R}(G)\cap N|.
\]
Proof: Let pi:G->G/N. Every element of pi(B_R) is an integer linear
combination sum e_i pi(g_i) with sum |e_i|<=R; there are at most
(2R+1)^r such exponent vectors, so |pi(B_R)|<=(2R+1)^r. For each coset
q met by pi(B_R), fix x_q in B_R with pi(x_q)=q. The map
x |-> x x_q^{-1} injects B_R∩pi^{-1}(q) into B_{2R}(G)∩N because
pi(x x_q^{-1})=1_N and the word length is <=2R. Summing over at most
(2R+1)^r cosets proves the claim. QED.
Consequences:
- Directly for the infinite group (no finite quotient or separating
  level needed): exponential word growth |B_R(G)|>=e^{βR} implies
  |B_{2R}(G)∩G'| >= e^{(β-o(1))R}. This strengthens RC3-2, which used
  separating finite level quotients.
- More generally every normal subgroup N with abelian quotient has
  exponential ball intersection at radius 2R.
- Audit: the map is injective since x x_q^{-1}=y x_q^{-1} => x=y;
  symmetric ball closed under inverses/products; no finiteness of G
  used (only finiteness of B_R).

## Route B3 report integration (2026-12-17)
Report `docs/agent_routeB3_report.md`; scripts `scripts/routeB3_*.py`;
outputs `output/routeB3_target_radii_D*.json`, `routeB3_lifting_fibers.json`,
`routeB3_counterexamples.json`.
- **RB16 (PROVED, audited):** quotient class-increment shell lemma:
  for surjection H→Q and finite B⊂B',
  f_H(B')-f_H(B) >= f_Q(πB')-f_Q(πB), hence
  f_H(B')/f_H(B) >= 1+(q-1)/Λ(B) with q=f_Q(πB')/f_Q(πB),
  Λ=max_D t_D(B). Tower version f_{G0}(B0')-f_{G0}(B0)>=
  f_{Gs}(Bs')-f_{Gs}(Bs); cycle-type shell f_H(B')-f_H(B)>=Δτ.
- **RB17 (PROVED, audited with caveat patch):** improved tower sandwich
  using Λ_i=max_D t_D instead of b_D:
  f_{Gs}<=f_{G0}<=(prod Λ_i)f_{Gs}, Λ_i<=L_i(RB12).
  If f_{G_{i-1}}=f_{G_i} then Λ_i=1. If π injective on ball,
  b_D=|B_i∩D| and L_i=max min(|K_i|,|B_i∩D|); equals raw max fiber only
  when b_D<=|K_i| is inactive. Patched in report.
- **RB18 (PROVED):** ball-fiber residual-loss factorization
  F_H(g,R)<=r_g F_Q(πg,R); tower F_{G0}<= (prod r_{g_i}) F_{Gs}.
- **RB19 (PROVED/COMPT):** RB13 equivalence E[1/F]=f/|B|; RB13 lower
  bound with c>0 is precisely exponential class growth. Poly-fiber
  density D_P gives E>=D_P/P (strictly stronger); converse false via
  all-fibers e^{γR} model. Universal E>=1/M_R>=1/|B_R|. Exact target
  values and mass<=4R computational.
- **RB20 (PROVED/COMPT):** prod L_i >= prod Λ_i >= f_G0/f_Gs; if bottom
  fixed/subexp and top exp then product exp. Subexp product at moving
  levels is exactly rate-preservation (SD↔T), not implied by exp word
  growth. Counterexamples F2→Z^2, F2×F2→F2. RB12's L_i can be
  exponential even when Λ small; exact object is Λ_i. Fixed segment
  product table computational.
- **RB21 (PROVED criterion + COMPT):** exact shell criterion
  f_{W_m}(2m+2)/f_{W_m}(2m)>=1+(q_m-1)/Λ_m, q_m =
  f_{W_{m-1}}(2m+2)/f_{W_{m-1}}(2m); uniform p follows from
  q_m>=1+(p-1)Λ_m. Target pairs computed: W2 R4->6 f16->55 (3.4375);
  W3 R6->8 174->913 (5.2471); W4 R8->10 1107->6665 (6.0208); cycle
  ratios 3.0,4.8608,5.6991. RB16 lower at m=3,4: 1.1136,1.5702 vs naive
  q/L_b<1. Base saturation at W1=A5 kills quotient-descent proof;
  sparse superlog level subsequences insufficient; positive-density
  levels plus RB8/RB7 would promote. No uniform proof yet.
- **RB22 (PROVED/GOAL):** fixed-window data cannot bound moving radii;
  F2 residual-finiteness gives finite quotients with girth>2R0 whose
  R0-ball is free (audit off-by-one patched from >2R0-1). Conditional
  packages P1 (shell growth), P2 (T+subexp prod Λ at moving levels⇒SD/T),
  P3 (poly-fiber density⇒exp classes) stated.
- Open Route B: target-radius growth proof; uniform Λ control/moving
  level rate preservation; density/centralizer control.

## Route A3 report integration (2026-12-17)
Report `docs/agent_routeA3_report.md`; scripts `scripts/routeA3_*.py`;
outputs `output/routeA3_step1_audit.json`, `routeA3_cover_audit.json`,
`routeA3_finite_group_audit.json`.
- **RA13 (PROVED, audited):** wreath cycle-type formula: for root
  permutation sigma and return products h_C on sigma-cycles,
  lambda_n(g)=disjoint union over C of {ell(C)*m with mult c_m(h_C)}.
- **RA13.1 (PROVED):** base elements sigma=id have cycle type union of
  local section types; at most C(t+d-1,d) multisets <t^d for t,d>=2.
  Ordered support patterns collide: (a,1) and (1,a) at d=2 have same
  type. Earlier Route A2 ordered-support encoding needs correction.
- **RA13.2 (PROVED):** exact multiset injectivity criterion (no integer
  relation with L1<=2d); disjoint non-1 length supports suffice.
- **RA14 (PROVED UNDER HYPOTHESES):** depth-marked ordered encoding via
  pure root-layer swaps at incomparable vertices of distinct depths.
  2-cycles count N_2(I)=sum d^{n-j_i-1}; base-d digits inject subsets ->
  2^k types. If addressing L_i<=Aj_i+B, cost A k^2/2+Bk: A>0 gives only
  exp(Theta(sqrt R)), A=0 gives exp(cR). Hypotheses DM0/DM1 explicit.
- **RA15 (PROVED UNDER HYPOTHESES; threshold corrected by RA24 A5):**
  multiset type multiplication under independent realization and
  disjoint length spectra: tau_n(R)>=C(t+k-1,k). With k=R the exact
  threshold for exp(cR) is positive density t=Omega(R) (constant
  depending on target rate); t=R^α for α<1 or t=R/log R gives only
  o(R) log-count (NOT exponential), t=O(log R) subexponential, bounded
  t polynomial. Earlier A3 statement claiming R^α or cR/logR suffices
  was false and is withdrawn.
- **RA16a-c (PROVED):** (a) no universal tau(B_R)<=C|B_R|/R:
  C2^m disjoint supports of sizes 2,4,...,2^m gives tau=|B_R|,
  ratio R (abelian); (b) literal O(R) section-support bound false:
  Bellaterra generator a has support 2^k at level k; (c) bounded
  activity C (all states all levels supp<=C) gives for words
  |supp_k(w)|<=CR; Grigorchuk C=2, Bellaterra C=∞.
- **RA17/RA19 (PROVED; RA17 bound patched):** Cover basics:
  pi_n(B_R)=B_R(G_n), diameter nondecreasing, Cover iff diam<=R,
  Cover gives |G_n|<=|B_R(G)|<= (2r+1)^R and tau_n(R)=tau(G_n);
  without Cover Grigorchuk level4 has full types28 vs ball >=12.
  Audit patch: sum_{k<=R}(2r)^k <= (2r+1)^R, not (2r)^R.
  RA19: section word length<=R, eventual target-level support
  stabilization, element non-collision, cycle-type collisions persist.
- **RA18 (PROVED UNDER HYPOTHESES):** hypothesis OG (limsup log2|G_n|/n=∞)
  kills linear-radius Cover. Branch-kernel growth BK
  (log|G_{n+m}|-log|G_n|>=c d^n) gives log|G_N|>=c' d^{N-m} and Cover
  radius exponential in N; linear Cover impossible for Grigorchuk/GS3/
  Basilica/Hanoi-type regular branch groups. Nonlinear Cover makes
  type-poorness automatic via partition bound exp(O(sqrt R)). Thus
  branch groups need ball-local Step-1/RA14/RA15, not quotient Cover.
  Atlas order bits reported: grig 1,3,7,12,22,42; gs3 1,4,11,30,87,258;
  basilica 1,3,6,12,23,45; hanoi 2,9,29,90; Bellaterra 1,3,5,7,10,...
  3n-5; odometer diam 4,8,16,32.
- **RA20 (PROVED):** exact D' reformulation via derived congruence
  depth delta(k)=min{n:(G_n)^{(k)}!=1}; for non-solvable residually
  solvable tower, fine monotone delta(k)->∞ and
  ell_n=1+max{k:delta(k)<=n}. D' rate n^{1/p} equivalent to
  delta(k)<=C k^p along subsequence.
- **RA21 (PROVED):** finite p-group ell(H)<=1+floor(log2(log_p|H|))
  via H^{(k)}<=gamma_{2^k} and |H|>=p^{c}. Verified all 2-groups
  order<=256 (including 56092 at 256) and 3-groups order<=729.
- **RA21.1 (PROVED/computational):** for binary tree G_n 2-group,
  ell_n<=1+floor(log2 b_n); D' ell_n>=c sqrt n requires order bits
  b_n>=2^{c sqrt n-1}. Bellaterra exact bits 3n-5 n>=4 and ell
  1,2,2,2,3,3,3,3,3,4,4,4 for n=1..12 (manual to15 bits 34,37,40 dl4).
  IF O(n) bit growth persists, ell_n=O(log n), refuting unqualified D';
  D' must be restricted to D'-NF (non-virtually-free) or weakened.
  Older atlas Theta(sqrt n) extrapolation unsupported/withdrawn.
- **RA22 (PROVED):** solvable H<=Aut(T_n) has ell(H)<=n M_d,
  M_d=max derived length solvable subgroup S_d. Combined RA20:
  trivial lower delta(k)>=ceil(k/M_d); D' asks delta(k)=O(k^2).
- **Corrected conditional Route A bridge:** type-poor + Cover at R=Cn
  + L1' + D'-NF -> virtually free (RA4) or solvable (RA1). Need both
  corrections: D' exclude virtually free; linear Cover fails branch
  groups, branch case needs ball-local Step-1.
- **Open A3 obligations O1-O5:** ball-local type supply; Cover/branch
  replacement; D'-NF delta(k) polynomial; S'-NF and effective L1';
  quantitative restricted Burnside T_*(r,S,d).

## Route D report integration (2026-12-17)
Report `docs/agent_routeD_report.md`; script/output
`scripts/routeD_structure_checks.py`, `output/routeD_structure_checks.json`.
- **D1 (PROVED, audited):** finite-index conjugacy transfer: normal
  finite-index K; G-classes meeting K are unions of <=m=[G:K] K-classes;
  word metrics linear-equivalent. If K has exp conjugacy growth so does G.
- **D2 (PROVED):** virtually free + level-transitive => rigid vertex
  stabilizers finite. Proof: infinite rist gives infinite-order x;
  level-transitivity moves to disjoint subtree y; <x,y>≅Z^2; cannot embed
  in virtually free group. Valid.
- **D3/D4 (PROVED):** exp growth + virtually free => exp conjugacy growth
  (free normal finite-index subgroup rank>=2 + free-group conjugacy
  count + D1); exp growth + virtually solvable => exp conjugacy growth
  (normal solvable core K not virtually nilpotent by Gromov, apply
  Breuillard–de Cornulier to K, transfer D1).
- **D5 (PROVED):** VF and VS are disjoint under exponential growth (both
  would make finite-index free subgroup solvable => virtually cyclic =>
  polynomial growth).
- **D6 (PROVED):** type-richness (level-type-poor definition corrected
  to uniform-in-level asymptotic quantifier) implies not subexponential
  conjugacy growth; conjugate elements have equal cycle type every level.
- **D7 (PROVED):** abelian level-transitive => trivial rigid stabilizers.
- **D8 (PROVED):** finite-state + exp growth does not give linear
  section support: lamplighter generator b has 2^n nontrivial sections at
  level n.
- **D9 (PROVED):** Bellaterra C2*C2*C2 has trivial rigid stabilizers
  (virtually free => finite rist; torsion argument + Kurosh no C2×C2).
- **D10 (PROVED UNDER HYPOTHESES):** structure hypothesis S'': every
  exponential-growth f.g. finite-state self-similar level-transitive
  automaton group is VF, VS, or type-rich => T for level-transitive
  automaton groups (D3/D4/D6).
- **Counterexamples/refutations:**
  - **D11 (PROVED):** 3-state binary automaton A=(B,B), B=(C,A)σ,
    C=(A,A) (atlas index98/fingerprint a3_af24d37a59) generates Z^2,
    level-transitive, trivial rigid stabilizers, polynomial growth, not
    VF; level groups C_{2^{ceil(n/2)}}×C_{2^{floor(n/2)}} order 2^n.
    Refutes finite-rist=>VF without exponential growth; also shows atlas
    growth heuristic label "exponential" is level-order not word growth
    (COMPUTATIONAL).
  - **D12 (PROVED, literature+check):** lamplighter C2 wr Z
    a=(b,a)σ,b=(b,a) is exp-growth, solvable, not VF, and has trivial
    rigid stabilizers (Grigorchuk–Savchuk essential freeness + checks).
    Refutes finite-rist=>VF even with exponential growth.
  - **D13 (PROVED REFUTED):** support patterns do NOT inject into cycle
    types: cycle type is invariant under conjugation moving support and
    is a multiset union of local types (see also RA13.1); computational
    collisions Grigorchuk L4, GS3 L3, Bellaterra L5.
  - **D14 (PROVED):** bounded local type variety gives only colored
    partition count exp(O(sqrt R)), not exp(cR); needs exponential local
    sphere type variety (H5). Refutes earlier atlas claim that t_l>=2 on
    positive-density lengths gives exponential multiset count.
- **Corrected Route D target:** S'' = exp-growth level-transitive
  finite-state automaton group is VF, VS, or type-rich. D-B closed as VS
  branch (D4). D-A dead; replace by D-A' (finite rist => VF or VS, GOAL;
  H wr Z with finite non-solvable H on d>=5 is open test). D-C
  (infinite rist and not VS => type-rich, GOAL); conditional support
  route needs H1 linear support, H2 routing/Cover, H3 fractal
  self-replication, H4 effective Grigorchuk lemma, H5 type separation.
  Non-level-transitive automaton groups remain a gap not covered.
- **COMPUTATIONAL:** Z^2 levels<=10, lamplighter rigid-stab checks/
  GAP levels6..12 values, support collisions, named-family fits
  (exp(cR) vs exp(c sqrt R) indistinguishable in windows).

## Route B4 report integration (2026-12-17)
Report `docs/agent_routeB4_report.md`; scripts `scripts/routeB4_*.py`;
outputs `output/routeB4_*.json`.
- **RB23 (PROVED, audited):** ball-point fiber reduction
  F_H(g,B) <= sum_{q∈D∩B'} min(r_g,n_B(q)) <= min(r_g,N_B)F_Q(πg,B').
  Density transfer D_H(N_B P)>=D_Q(P)/N_B; if N_B=1 (injective on ball),
  F_H<=F_Q and D_H(P)>=D_Q(P) with no centralizer loss. Tower product
  prod N_i version. Kernel criterion N_i(R)<=|K_i∩B_{2R}|, so N_i=1 if
  kernel girth>2R; cardinal bound N_i(r)<=|B_r|-|B_r'|+1.
  Audit: valid; sharpens RB18.
- **RB24 (PROVED, audited):** global lift maximum M_{0,s}=max_D N_D;
  f0=sum N_D, f0/fs=average N_D, fs<=f0<=M fs, M<=prod Λ_i<=prod L_i.
  P2_global: f0>=e^{cR} and M<=e^{o(R)} => fs>=e^{(c-o(1))R} => SD/T.
  Audit: subexp M implies rate preservation; converse not implied
  (average ratio f0/fs is exact average rate condition; M worst-case).
  Computed alternating R10 product Λ=549780, global M=2270, avg1333.
- **RB25 (COMPUTATIONAL + obstruction):** fixed-local-degree d=5
  2-state automaton tower reproduces alternating behavior; R10 top
  W4->W3 N=1 while Λ=16, global M=701, product Λ=42880; moving ratio
  W4/W2 grows 1.52->2.83->9.57 at R6/8/10. Finite-state/bounded degree
  alone does not force subexp M/product. Audit wording patched:
  subexp M implies SD, not equivalent to arbitrary rate preservation.
- **RB26 (PROVED/COMPT):** exact shell split
  f_H(B')-f_H(B)=A_new+A_split, A_new>=f_Q(πB')-f_Q(πB).
  At m=2 W1 saturated (A_new=0, all39 split), m=3 355/739 split,
  m=4 1208/5558 split. Fixed 2-letter suffix injects no old-class set
  (best ratios .885,.915); direct proof must use local/wreath invariant.
  Positive-density good levels rho>0 give rate rho log p/2 after RB7;
  sparse m_j=j^2 gives only exp(O(sqrt R)). Valid.
- **RB27 (PROVED free group; conditional transfer):** free rank-r
  group has 1-O(1/R) ball mass in conjugacy fibers O(R^3)
  (cyclic reduction/short conjugator count). Transfers to quotient under
  free-conjugacy ball hypothesis; girth alone insufficient (long
  conjugators). Free vs W4 R10 data computational (fiber max162 vs610,
  mass<=40 .894 vs .702, deficit136/118097).
- **RB28 (PROVED/COMPT):** semidirect H_d=(F_2)^d⋊C_q fixed-point-free
  T has r_t=2^d, N=2, exact class fiber 1; RB18 gives 2^d while
  RB15/RB23 pointwise gives1. P3' density transfer using prod N_i and
  bottom density D_{G_s}(P)>=e^{-δR}, prod N_i<=e^{o(R)} gives top
  density with threshold P*prod N_i=e^{o(R)}, yielding exp classes if
  δ<β0. Conditional.
- **Obstruction checklist:** W1 saturation; no fixed suffix injection;
  product overcount 242x; finite-state moving rate mismatch; residual
  loss loose; girth not conjugacy reflection; sparse levels insufficient.
- None closes B-G1..B-G4. Updated exact gates: B-G1 direct/shell split
  positive-density bound; B-G2 density/short-conjugator or P3'; B-G4
  subexp global M is sufficient for SD; average f0/fs subexp is
  equivalent to SD, not implied by exponential word growth.

## G3f report integration (2026-12-17)
Report `docs/agent_g3f_report.md`; scripts `scripts/g3f_*.py`; outputs
`output/g3f_*.json`.
- **G3f-1 (PROVED, audited):** under tight E_cl^{G_m}(B8)=E_P, equivalent:
  nonidentity kernel word length L∈[9,16] <=> π_m not injective on B8(G_m)
  <=> |B8(G_m)|>|B8(P)|. Same-root pairs are G_m-conjugate; shortest
  kernel length etc. Valid.
- **G3f-2 (COMPUTATIONAL):** dihedral D16->D8 tight E=7 delayed kernel
  length16 ball inflation 16->17 (fails stage); q11 pure-V Mealy level-2
  group: tight E=16=E_P, B8=520 vs root466, 54 size-2 fibers with kernel
  words length12/14/16, B8∩ker={1}, g1=g2=2, beta .7817, ratio1.818,
  saturation<1/2, yet M_2^2=1 and pure-V sections; Cor25.1 proves
  stabilization G_n≅G_2. Thus delayed kernels 9..16 not excluded by
  numerical/tight/class/saturation/ratio inequalities; non-finiteness/G2
  essential. E_cl=16 exact attributed to prior worklog computation;
  ball/fiber/stabilization independently checked.
- **G3f-A1 (PROVED correction):** G3e-2's equivalence non-finite <=>
  G_m not≅P is false; valid direction non-finite => G_m not≅P.
  Conclusions of G3e-2/G3d-4 unaffected. Patched G3e report.
- **G3f-A2 (PROVED correction):** Cor G3-E generator-order bounds in
  nonabelian p-group quotients false (D64 gen order32, E_cl(B8)=11);
  retain Frattini/rank bounds and p>=5 cyclic/abelian consequences.
- **G3f-3 (PROVED):** p=2 d=1 and p=3 d=1 cyclic excluded; p=2 d=4
  eliminated (if Phi=1 order16; else short Phi element in B4⊂B8 gives
  E>=17 by Lemma19). Residual p=2 d=2,3 and p=3 d=2.
- **G3f-4 (PROVED + finite abelian checks):** surviving abelianization
  forms p=2 d=2: C2^2 or C4×C2; p=2 d=3: C2^3; p=3 d=2: C3^2.
- **G3f-5 (PROVED):** class-2 quotient Q=G/γ3 order bounds ≤8/16/64/27
  (hence ≤64). If G class<=2 order≤64 contradicts saturation+|B8|>=122.
  Thus residual candidate has γ3≠1 and pigeonhole gives x,y∈B8 same Q
  image, z∈γ3 length≤16: short γ3 class or delayed γ3 kernel word
  length9..16 (O6 branch). Valid.
- **G3f-6 (COMPUTATIONAL):** GAP census order729 all504 22 ball windows
  0 ratio>1.5; order256 all26972 d<=4 0 windows in [122,127]; dihedral
  scan; canonical minimal generating set caveat.
- **G3f-7 (PROVED trivial cap/central; COMPT data):** M_2(C)≤|B2|≤
  (2g_m+1)^2; central kernel M=1; rerank 120 cores M_all max4/M_witness
  max2; q_ker(B8)<=E_cl-E_P 120/120. Uniform P-independent M open.
- **G3f-8 (PROVED observation/COMPT):** tight section-column
  homomorphism from truncated presentation H=F(S_m)/<<relators len<=8>>
  to G_{m-1}; if H≅P then G_m≅P. Tight non-twin examples exist without
  splitting (A=4,6 tables); decorated-orbit splitting open.
- **O1/O7:** q11 pure-V tight numerical stage example g=2 finitely
  stabilizing shows no purely numerical/tight-stage proof can give
  g_3>=3 or P-independent threshold; non-finiteness essential.

## Route A5 report integration (2026-12-17)
Report `docs/agent_routeA5_report.md`; scripts `scripts/routeA5_*.py`;
outputs `output/routeA5_group_audit.json`, `routeA5_ball_audit.json`,
`routeA5_lemma_checks.json`.
- **RA23 (PROVED, audited):** level-localized moved-point depth
  encoding. Pairwise incomparable vertices distinct depths with
  level-n fpf localized words w_i (length L_i) give subset products in
  B_R with moved leaf count sum_{i∈I} d^{n-j_i}; base-d digits inject
  subsets. Weakens RA14 (no pure swaps/no support in G). Cost L_i<=Aj_i+B
  gives sqrt-rate if A>0, exp(cR) only A=0. Valid.
- **RA24 (PROVED UNDER HYPOTHESES) + threshold correction:** level-n
  localized multiset multiplication under ML1/ML2 gives
  tau>=C(t+k-1,k). AUDIT CORRECTION: with k=R, t=R^α or t=R/logR gives
  only o(R) log-count; exp(cR) requires positive-density t=Ω(R)
  (alpha(epsilon) solving H(alpha/(1+alpha))>=epsilon). Earlier RA15
  sublinear threshold claims are withdrawn. Localized tables show
  spectrum collisions (Grigorchuk n4, Basilica n4) and separation on
  Bellaterra n5.
- **RA25 (PROVED):** bounded-activity section-word mass
  sum_{v∈L_k} |w|_v <= C R (C=2 Grigorchuk,1 Basilica,3 GS3; Bellaterra
  unbounded). Audit caveat: bounds section words/nontrivial sections,
  not moved leaves (Basilica b has C=1 but moves 2^{n-1} leaves).
- **RA26 (PROVED):** p-group spectrum cap: on p^r points,
  disjoint non-1 spectrum family size <=r. Global quotient data attain
  cap; localized depth-1 families t<=3, so localized supply obstructed.
- **RA27 (PROVED UNDER HYPOTHESES/COMPT):** if local root projection LS
  trivial, no pure root swaps; at depth n-1 no nontrivial localized
  element. Exact checks: pure swaps only at minimal target levels
  (truncation artifacts) and vanish at n4 Grigorchuk/Basilica, n>=3
  Bellaterra; GS3 none; LS verified on tested families except Basilica
  depth1 at n4 (still no pure swap).
- **RA28 (PROVED UNDER HYPOTHESES; finite-index caveat patched):**
  branching localization cost <=L_X A^m s at depth m; A>1 affordable only
  m=O(log_A R). Local section-Cover of remaining depth-r quotient needs
  R>=c'' d^r under BK for finite-index K comparable to G_r; no deep
  cover at linear radius; only shallow window r=O(log_d R). A=1 open.
- **COMPUTATIONAL branch audits:** GS3 corrected recursion
  t=(a,a^-1,t) validated atlas level6 ball1021/types19 at R8; atlas R14
  90 types shows ball-local richness despite Cover failure. Localized
  fpf markers scarce at radii 12-13 (only depth1 for Grigorchuk n5/n6,
  Bellaterra n6; none Bellaterra n7/GS3 n4; Basilica depths1-3 costs
  1,8-10,12). Exact RA23 witnesses Grigorchuk n4/Basilica n4; RA24
  Bellaterra n5 witness cost20.
- **Verdicts:** O1 ball-local type supply still GOAL (corrected target
  t=Ω(R) or Ω(R) markers at O(R) cost); O2 branch replacement still
  conditional/GOAL (shallow window or A=1); pure swaps/spectrum
  mechanisms mostly obstructed/not sustained.

## G2e report integration (2026-12-17)
Report `docs/agent_g2e_report.md`; scripts `scripts/g2e_*.py`; outputs
`output/g2e_*.json`.
- **G2e-1 (PROVED + finite enum, audited):** root-class tariff. Under
  E_cl^{G2}(B8)<=16 and standard h,m lifts present, P_q classes met by
  pi(B8) <=16 and at most 16-E_P outside standard B8 classes. Exact
  (E_P,slack): q5 (8,8), q9 (13,3; 3 translation classes/27 elems),
  q11 (16,0; full absorption). Valid.
- **G2e-2 (PROVED, audited):** exp(P_q)=2q (10,18,22); J2≤P_q^A has
  exp(J2)|2q. For rotation root H and abelian quotient image order
  n<=16 with χ(H)^q≠1, n/gcd(n,q)|2q gives sharpened lists q5 {2,10},
  q9 {2,6}, q11 {2}. Corrects G2c-2 supersets; proof valid.
- **G2e-3 (PROVED + exhaustive P11 enumeration):** q11 tight extra-root
  absorption: all state roots in 16 standard classes union U (10296
  elements); rotation root offset condition gives 615 admissible roots,
  229 forced short word-redundant (standard word length<=7 plus
  ker∩B8=1), 386 remaining candidates (348 rot,38 trans). Valid;
  admissibility necessary not sufficient.
- **q11 386-root linear/module scan (COMPUTATIONAL):** 72 roots force
  kappa(H11)=0 on short constraint space and tested long rows zero;
  2 rank1, 312 rank2; 38 roots show extra long relators yielding module
  directions not generated by kappa(H11) on sampled solutions. Naive
  two-state normal-generation does not extend linearly; not a proof.
- **G2e-4 (PROVED exact Z/9 module + permutation audit):** two-state
  rotation-only q9 module ranks 16 short, 18 short+H9, 19 all long,
  no Z/3 torsion; rank-one mod-3-primitive direction supplied by
  comm3/comm6/module products outside short+H9. Explicit mod3 witness
  and mod9 lift; g2c binary mask has [M,M^{H^3}] nonidentity order9
  with kappa (5,4) on letters6,7. Valid exact finite algebra.
- **G2e-5 (PROVED + COMPUTATIONAL):** q9 binary H-section structural
  split: all sections lie in C9, J2 embeds (Z/9)^18; H9 constant on two
  rotation cycles with values counts of S on even/odd mod9; H9=1 iff
  counts∈{0,9}. Empty/all G2≅P9 (order576,E=13 finite saturated);
  all-even/odd LB26; visible H9 gives ord χ(H) 27 or81 and tariff >=17.
  Derived-invisible H9!=1 sector remains GOAL (sample LB16 exact24).
- **G2e-6 (COMPUTATIONAL exact GAP):** q5 order-10 edge occurs:
  H root r with all H-sections M, M root m root-only gives |G2|=160,
  Ab=[2,5], ord(H)=10, exact E_cl(B8)=16, B8=G2 saturated, G3=160
  finite (outside F8 window). Variant even sections G2=2560 E=18.
  Unsaturated non-finite q5 edge with E<=16 remains GOAL.
- **Open G2:** full extra-state class-budget (r<=16), q9 derived-
  invisible sector, q11 exact classes/long relators, q5 unsaturated
  non-finite small-order edge.

## Route A4 report integration (2026-12-17)
Report `docs/agent_routeA4_report.md`; scripts `scripts/routeA4_*.py`;
outputs `output/routeA4_pgroup_checks.json`, `routeA4_audit.json`.
- **A4-1 (PROVED):** faithful action cycle type determines element
  order; τ(P)≥τ_div(n) if element order n; for finite p-group exp p^a,
  τ≥a+1, regular action τ_reg=a+1. Valid.
- **A4-2 (PROVED):** finite p-group order p^m, dl=d => m≥2d-1.
  Induction using d(P)≥2, P'≤Φ, |Φ|≤|P|/p². Valid.
- **A4-3 (PROVED; standard exact dl cited):** W_n Sylow p-subgroup of
  S_{p^n}, W_n=W_{n-1} wr C_p, order p^{(p^n-1)/(p-1)}, rank n,
  dl(W_n)≤n (exact =n standard/check), cycle types = all p-power
  partitions of p^n, τ(W_n)=b_p(p^n), log b_p(p^n)=Θ(n²). Valid;
  exact equality dl=n classical, verified small.
- **A4-4 (PROVED):** faithful p-group action on p^n points conjugates
  into W_n => dl≤n, exp≤p^n, τ≤b_p(p^n); regular action on p^m points,
  τ_reg=1+log_p exp. Valid.
- **A4-5 (PROVED; non-effective):** p-group RA7/RA10.1: τ≤T =>
  exp|p^{T-1}, |P|≤R(r,p^{T-1}), dl≤floor log2|R|. Define
  T_*(r,p,d); every rank-r p-group derived length d faithful action
  has τ≥T_*. L1'-explicit equivalent to effective restricted-Burnside
  dl(R(r,p^a))=O(sqrt(log a)). Valid.
- **A4-6 (PROVED barrier):** W_n regular action dl=n, τ_reg=n+1;
  universal τ≥e^{c dl²} for arbitrary finite p-groups/actions FALSE;
  fixed rank r and compatible level sequence essential. Valid.
- **A4-7 (PROVED):** 1+floor log_p exp(P)≤τ(P)≤b_p(N),
  exp(P)≤p^{floor log_p N}; unbounded dl => unbounded exp => τ→∞. Valid.
- **A4-8 (PROVED with scope audit correction):** for abstract infinite
  f.g. torsion p-group, not virtually free; S' reduces to
  type-poor=>solvable. AUDIT CORRECTION: level quotients all p-groups
  does NOT imply torsion p-group (Bellaterra C2*C2*C2 virtually free
  with 2-group quotients; odometer Z with cyclic p^n quotients).
  Automaton p-group-quotient case must retain VF alternative (D'-NF).
  Patched report.
- **A4-9/A4-10 (PROVED / conditional):** p-group acting on p^n points
  dl(G_n)≤n; depth-linear derived action hypothesis gives linear
  D' lower bound. Valid.
- **A4-11 (PROVED UNDER HYPOTHESES):** Cover + p-L1' + p-D' =>
  S'/T in the torsion p-group case (retain VF branch for p-quotients).
- **COMPUTATIONAL:** W_n exact cycle types n≤4/2; Grigorchuk/GS3 small
  level dl/exp/τ; transitive p-groups degrees8,9,16 filtered; small
  p-group censuses; atlas pgroup_structure_audit fields corrected
  (d_gap=rank, exponent=v_p|P|). No asymptotic claim from finite data.
- Open p-group goals: A4-G1 effective p-L1'; A4-G2 p-D' rate; A4-G3
  Cover/Step1; A4-G4 regular branch derived depth.

## Route B5 report integration (2026-12-17)
Report `docs/agent_routeB5_report.md`; scripts `scripts/routeB5_*.py`;
outputs `output/routeB5_tower_metrics.json`,
`routeB5_short_conjugator.json`, `routeB5_audit.json`.
- **RB29 (PROVED, audited):** composite point-fiber loss
  N_{0,s}^{glob}=max_q|B∩π_s^-1(q)|. Direct RB23 gives
  F_H≤Σ_{q∈D∩B'}min(r_g^glob,n(q))≤min(r_g^glob,N_glob)F_Q and
  density transfer D_H(N_glob P)≥D_Q(P)/N_glob. N_glob≤prod N_i.
  P3'' uses N_glob. Also global lift M≤max_D b_D(B)≤max_D|D∩B_s|N_glob.
  Valid.
- **RB30 (PROVED/COMPT):** exact shell split
  A_split=Σ_{D old}(t_D(B')-t_D(B)), A_new=Σ_{D new}t_D(B'),
  A_split≥Δf-Λ_newΔ_Q. Binary odometer at diagonal R=2m (m≥6):
  ball/projection injective cyclic intervals, all classes singleton, so
  Δ_Q=Δf=A_new=4, A_split=0, N=M=1, ratio→1 at positive-density levels.
  Thus finite-state alone does not force positive A_split or uniform
  combined shell bound; exponential-growth/rate hypothesis essential.
  Fixed d=5 target m=4 has A_split=194<337. Valid.
- **RB31 (PROVED/COMPT):** free products of finite groups have reduced
  normal form/cyclic reduction; 1-O(1/R) mass in conjugacy fibers
  O(R^3). Bellaterra C2*C2*C2 finite-state realization matches free
  product ball R8 at level7; infinite counts R12 ball12286 classes793
  max fiber64 mass≤48 .9534. Odometer second positive class-fiber
  example. Valid (theorem for free product/Bellaterra, not arbitrary
  quotient).
- **RB32 (PROVED/COMPT):** W3 R8 ball=13121=free ball, yet GAP confirms
  X conjugate X^-1 and no conjugator length≤10 in exact R10 ball
  (117961 elements); W4 same free R8 ball with invariant merge and no
  conjugator≤10. Girth/injective ball does not give short-conjugator
  control. Point fibers at R10: alternating W4->W1 composite2053,
  steps (1,32,1452); fixed (1,5,1484); finite degree does not force
  asymptotic N=1. Valid caveat invariant completeness for W4.
- **RB33 (PROVED/COMPT/GOAL):** moving M to W1 grows alternating
  5,62,355,2270; fixed 5,27,125,701. M=2270>N_glob=2053 shows N alone
  not control M; class-size/class-mass factor needed. Subexp moving
  M/bottom mass remains rate-preservation GOAL; finite-state alone
  insufficient.
- None closes B-G1..B-G4. Refined gates: B-G1 direct wreath/local
  positive-density shell split (not finite-state-only); B-G2
  short-conjugator control or subexp composite N_glob; B-G4 structural
  bound on moving M/class mass.

## Route D2 report integration (2026-12-17)
Report `docs/agent_routeD2_report.md`; scripts `scripts/routeD2_*.py`;
outputs `output/routeD2_structure_scan.json`, `routeD2_support_routing.json`,
`routeD2_reduction_audit.json`.
- **D2-1/D2-2 (PROVED, audited with scope patch):** finite nonabelian H,
  infinite B: restricted wreath H wr B is not residually finite; N'=⊕H_b'
  lies in every finite-index subgroup; every residually finite quotient
  factors through H^ab wr B (for B=Z metabelian). Since Aut(T_d) is
  residually finite, no faithful rooted-tree action (self-similar or
  not) of H wr Z exists. Kills the suggested A5/d≥5 H wr Z D-A′ test.
  Audit patch: general nonabelian B quotient not necessarily metabelian.
- **D2-3 (PROVED):** level-transitive G with finite rigid stabilizers:
  all rist beyond finite level trivial (N_k nonincreasing, equal orders;
  local transitivity on children forces element fix all tree). Does not
  imply virtual freeness. Valid.
- **D2-4 (PROVED partial D-A′):** finite rigid stabilizers + polynomial
  growth => virtually nilpotent=>VS; uniformly bounded level derived
  lengths => solvable=>VS. D-A′ remains open; no new counterexample in
  sweeps.
- **D2-5/D2-6 (PROVED):** support subadditivity |supp_k(gh)|≤sum;
  bounded automaton K => |supp_n(w)|≤KR. Standard branch families
  satisfy H1 (Grigorchuk K2, Basilica K1, GS3 K3, Hanoi K1); Bellaterra,
  lamplighter, combined Grig+lamplighter, ternary 2-state unbounded.
- **D2-7 (PROVED/COMPT):** H1 not consequence of finite-state; combined
  <Grig,lamplighter> gives finite-state level-transitive exp growth,
  not VS, infinite rigid stabilizers, generator y support2^n. Ternary
  2-state candidate support3·2^{n-1}; level orders 3,3^4,3^9,3^23,3^64
  and dl 1..5 computed, non-solvability/infinite rist not proved.
- **D2-8 (PROVED UNDER HYPOTHESES/COMPT):** RA18 Cover obstruction
  restated; exact small diameters (Grig 1,4,8,24; Basilica 1,4,8,16;
  GS3 1,4,12; Hanoi2,10); packing k=Θ(R) local pieces at depth h≥log_d k
  costs Θ(R log R) under per-placement routing. Valid conditional.
- **D2-9 (PROVED UNDER HYPOTHESES):** H-local single-vertex exponential
  cycle-type supply (at radius ≤CR_j) implies type-richness; D14 shows
  H-local/H5 unavoidable. Remains GOAL.
- **D2-10/D2-11 (PROVED partial reduction):** counterexamples propagate
  to finite-index subgroups, exponential quotients, and at least one
  root section quotient Q_x; Q_x need not level-transitive or
  self-similar. D-intrans open.
- **D2-12 (COMPUTATIONAL):** genuine root-transitive non-level-transitive
  non-metabelian ternary examples and sweep counts. No finite-state
  self-similar non-level-transitive D-A′ counterexample constructed.
- **Open Route D:** D-A′ still open but H wr Z test dead; D-C needs
  H-local/H5; D-intrans partial only.

## Route A6 report integration (2026-12-17)
Report `docs/agent_routeA6_report.md`; scripts `scripts/routeA6_*.py`;
outputs `output/routeA6_tables.json`, `routeA6_group_audit.json`.
- **RA29 (PROVED, audited):** over faithful actions
  min_X tau(H,X)=o(H) (# distinct element orders), attained by regular
  action. Thus L1'-all is exactly an element-order lower bound; regular
  action is worst case, not exception. Valid.
- **RA30 (PROVED):** o(H)=2 iff finite p-group of exponent p. Exact
  extrema C_p (ell1,o2), C_{p^a}(ell1,o=a+1), order-p^3 Heisenberg odd p
  (ell2,o2), D8 (ell2,o3), S4 (ell3,o4); p=2 exponent2 abelian; p=3
  exponent3 class≤3 -> ell≤2. Valid small-scope.
- **RA31 (PROVED):** o(H)≤T => Ω(exp H)≤T-1, so exp(H)∈Ω_S(T)
  {S-smooth m: Ω(m)≤T-1}; |H|≤M_{r,S}(T)=max_{m∈Ω_S(T)}|R(r,m)|,
  dl≤log2 M. Defines T_*^Ω; every rank-r S-group derived length≥d
  faithful action has tau≥T_*^Ω. Valid; sharpens RA7 exponent set.
- **RA32 (PROVED):** p-group order bound |P|≥p^{max(2d-1,2^{d-1})}
  combining A4-2 and RA21; sharpens T_*(r,p,d) at T=2 using exact
  R(r,2),R(r,3). Valid.
- **RA33/RA34 (PROVED):** explicit metabelian bound
  |H|≤m^{r+C(r,2)m^r}; fixed-d solvable Schreier tower B_d(r,m).
  Elementary but tower in d, cannot close uniform A-O5. Valid.
- **RA35 (PROVED automaton bypass):** all level quotients p-groups +
  linear Cover R_n=O(n) => log_p|G_n|=O(n), RA21 => ell(G_n)=O(log n).
  Under D'-NF this excludes non-solvable non-VF towers without
  type-poorness or p-L1'. Branch groups fail linear Cover RA18, so not
  closed. Valid.
- **COMPUTATIONAL census:** exhaustive solvable order≤200 min o for
  ell1..4 =2,2,4,5; selected ell5 o6 order432, ell6 o8 order1296, all
  rank2 primes{2,3}; makes exp(c ell^2) fixed-rank suspect but no
  asymptotic family. Exact T_* r=1 and T=2 for r=2..4/S⊂{2,3}; full
  listed in JSON. Scope caveats respected.
- **A-O5 status:** restricted Burnside remains genuine obstruction for
  arbitrary faithful actions/multi-prime; p-group linear-Cover branch
  bypassed by RA35; branch/multi-prime and effective restricted-Burnside
  rate remain GOAL A6-G1..G4.

## Route C4 report integration (2026-12-17)
Report `docs/agent_routeC4_report.md`; scripts `scripts/routeC4_*.py`;
outputs `output/routeC4_fusion_defect.json`, `routeC4_metric_access.json`,
`routeC4_atlas_chief_audit.json`.
- **C4-1 (PROVED, audited):** exact fusion identities c_N=d_N/F_N,
  F_N<=o_N; for abelian N average orbit-intersection identity. RC3-3
  sharpened: exponential layer classes require log d_N - log F_N >=cR.
  Valid.
- **C4-2 (PROVED finite-group family):** Q_d=F_{2^d}⋊C_{2^d-1}
  (d>=3) 2-generated metabelian with Q_d'=F_{2^d} abelian, two outer
  orbits {0},F*. R_d=4(d-1): independent basis c_k=s^k c s^{-k},
  subsets size<=floor((d-1)/2) yield |L_R|≥2^{d-2}, c_N<=2,
  F_N≥2^{d-3}=2^{R_d/4-2}; exponential F_N with only <=2 boundary
  classes. Also exponential word growth along R_d. Not a fixed
  finite-state family; refutes abstract subexp-F_N claims. Valid.
- **C4-3 (PROVED):** based torus lamplighter Q=F2^A⋊A finite quotient
  of Z^r: any lamp toggle needs path distance≤R/2, supports lie in
  I_R=B_{floor(R/2)}(A); orbit intersection ≤|I_R|, so
  F_N(R)≤(R+1)^r polynomial. Valid.
- **C4-4 (PROVED UNDER NF-n; exact pattern COMPT n=5..14):** binary
  lamplighter level quotients Q_n: N_n=Q_n'=C2^{n-1} basis c_k;
  conjugation operator T unipotent => order≤2^{ceil log2(n-1)}≤2(n-1),
  F_N≤o_n=O(n) at n~R; exact Jordan block formula verified n=5..14.
  All-n NF-n induction remains GOAL. Valid conditional.
- **C4-5 (PROVED UNDER HYPOTHESES):** shared-path addressing: independent
  c_k basis k=0..p gives |B_R∩N|≥Σ_{j≤s}C(p+1,j) for 2p+4s≤R.
  p~R/4,s~R/8 gives ≥c2^{R/4}; with n_j=6R_j and NF-n o_n=O(R_j),
  E_cl≥exp((ln2/4-o(1))R_j), sharpening RC3-6 rate to c<ln2/4~.1733.
  Conditional on NF-n basis. Valid.
- **C4-6 (PROVED for model):** naive disjoint-conjugate addressing
  with distinct depths has length ≥c∑j_i+O(t), number subsets ≤
  distinct-part partitions exp(O(sqrt R)). Shared addressing or
  bounded-depth branching essential. Valid model bound.
- **COMPUTATIONAL:** exact Q_n layer/fusion data n=8,10 (R10 F=6.22,
  n=8 R8 c_N=20 matches RC3-6); cyclic/torus lamplighters max F small;
  102 a2t cases max F6.75; regular branch small levels max F5.67,
  derived2 often inaccessible; atlas 604 growth rows (119 metabelian,
  88 exponential; 409 nonmetabelian exponential) and 1036 level rows
  derived2>1: nonabelian chief factors not forced. All short-window.
- **Gates:** C-MH2a exact quantity sharpened; abstract F_N control
  impossible (C4-2), structural support/localization needed. C-MH1'
  general metric access still open (shared-path only lamplighter/branch
  models). C-MH2b nonabelian chief/collision term not forced in data;
  general exponential term with subexp fusion remains GOAL.

## G1g report integration (2026-12-17)
Report `docs/agent_g1g_report.md`; scripts `scripts/g1g_*.py`; outputs
`output/g1g_dihedral.json`, `g1g_monomial.json`, `g1g_g3e.json`,
`g1g_gap_small.json`.
- **G1g-A (PROVED, audited):** dihedral template on Z/m, odd m>=3,
  T proper nonempty, t=|T|, g=gcd(m,t), d=m/g. O=ord_{G2}(R2)=m d=g d^2.
  Sections of G3 lie in <R2>; Phi2:G3->Z/O sum of section exponents is
  a homomorphism, Phi2(R)=t mod O, Phi2(S)=0; image of R has order
  d^2. For d^2>16 i.e. d>=5, 17 powers R^j (-8<=j<=8) have distinct
  abelian images => E_cl^{G3}(B8)>=17. No primality used. Valid.
- **Cor G1g-A1/A2:** all odd supports with d>=5 closed (all odd primes
  m>=5 incl m=5,7,11,13; composite with d>=5). Residual only d=3:
  m=3c odd, |T|=c or2c. (m=3 ratio<1.5 excluded; m=9/15 samples LB>=21/27,
  m=9 GAP ord image R=27 recorded; general c>=3 GOAL.)
- **G1g-B (PROVED/CERTIFICATES):** monomial pair-support template
  P=C2^d⋊C_d, roots r,f. P-conjugacy preserves rotation h; d>=17 gives
  17 classes via H^j j=-8..8 PROVED; d=12..16 finite symbolic necklace
  verification gives d+5 classes; d=6..11 exact root-word enumeration
  certificates >=18 classes (explicit 17-word witnesses); d=4,5 standard
  pair supports exhaustive LB=19 (d4 B8 203/204 ratio<1.5; d5 B8 333
  ratio1.411); d3 B8 112 beta .590<.6. Thus standard monomial family
  no F8 counterexample for d>=4. Scope: wider d4,5 variants open.
- **G3e-O3 connection:** abelian/cyclic large orbit bounded by L7/Cor69.2;
  affine rank-one standard roots G1f-E; monomial d>=6 standard roots;
  dihedral d>=5 closed; residual dihedral d=3 and arbitrary decorated/
  general generating sets.
- **Open F8-G1res:** dihedral d=3 infinite family m=3c>=9,|T|=c,2c;
  monomial d4,5 wider variants; general G3e-O3 decorated/generating-set;
  even-m sparse extensions.

## G3g report integration (2026-12-17)
Report `docs/agent_g3g_report.md`; scripts `scripts/g3g_*.py`; outputs
`output/g3g_mealy_descent.json`, `g3g_o8_class2.json`,
`g3g_o2_o4_structure.json`.
- **G3g-1 (PROVED, audited):** monotone minimal depth d(w);
  non-finite <=> J_m=ker(G_m->G_{m-1}) nontrivial for every m>=2;
  section-descent chain w_0,...,w_{m-2} of root-identity words
  length≤l in J_{m-i}; kernel girth l_m nondecreasing and l_m->∞;
  new words length≤L occur only m≤1+N_0(L); tight
  m≤1+N_{9..16}(g_m). Audit correction: persistent old lifts of root
  relators (e.g. 11-adic odometer a^11 length11 at every level) are
  NOT excluded; only new short kernel words at unbounded depth excluded.
- **G3g-2 (PROVED):** tight level m with J_m word length≤16:
  |B8(G_j)|≥|B8(G_{j-1})|+1 for j=2..m, hence
  |B8(G_m)|≥|B8(P)|+m-1 and m≤1+|B4(P)|^2-|B8(P)|. Valid.
- **G3g-3 (COMPUTATIONAL):** q11 pure-V B8=520,54 fibers,min pair
  length12, section states {I,M}, M_2^2=1 finite stab; 11-adic odometer
  persistent a^11 nonfinite but E_cl=17 beta .354 excluded; 3-adic chain
  a^9->a^3; A4 C2 tight table. Valid data.
- **O8 G3g-4/G3g-5 (COMPUTATIONAL + conditional):** exact 33 class-2
  quotient census canonical generators: order64 p2 d3 10 groups
  E_cl=22>16 conditional elimination if actual image tuple covers Q;
  remaining 23 Q E_cl≤14 need gamma3-delay/short class argument;
  generic order64 canonical+40 random minimal triples B8=64 E=22;
  dependent triple gives order32 subgroup warning. O8 remains GOAL.
- **G3g-6 (PROVED UNDER HYPOTHESES tight+nonfinite):** global
  section-state M_2=L_2∩J_2 nontrivial with word length≥9; g=1 cyclic
  stage fails/collapses; g=2 case split: none collapses, one-section
  root order o≤8 collapses, o≥9 needs persistent s^o delayed, both
  sections needs J2 delayed≥9. Structural reduction only, no numeric
  P-independent threshold. Valid.
- **G3g-7 (PROVED):** root-multiplicity bound
  M_2(C)≤1+m(1)+∑_q m(q)m(q^{-1}). If root map injective, avoids 1,
  R∩R^{-1}=∅ then B2∩K={1}, M=1,u=D=0; with one root-identity state
  M≤7. Extends central M=1 to injective antipodal-free regime; no
  uniform cap in duplicate/inverse-pair regimes. Valid.
- **G3g-9/G3g-10 (observation/computational):** inert fixed-letter
  extension of q11 pure-V is multi-orbit non-twin tight stage-numerical
  g=2 with no splitting and finite stabilization (degenerate inert orbit);
  A=4 C2 tables tight non-twin no splitting. Non-degenerate moving
  non-twin splitting remains GOAL.
- **Open G3:** O6 persistent old-lift / delayed branch exclusion; O8 23
  residual Q + all-triple check for order64; O1/O7 g=2 delayed branch;
  O2 uniform M in non-injective regimes; O4 nondegenerate moving orbits.

## G2f report integration (2026-12-17)
Report `docs/agent_g2f_report.md`; scripts `scripts/g2f_*.py`; outputs
`output/g2f_*.json`.
- **q9 binary H-section (PFEC + PROVED):** all 117 length≤8 root
  relators have zero H-column functional, so all short root relators
  trivial in G2 for all 2^18 binary masks. Lemma G2f-1 (PROVED):
  affine model G2≤C9^A⋊P9, H^d and H^{d-9} (unit d∈{1,2,4,5,7,8}) in
  B8 same root r^d; conjugate iff c=κ(H^9)∈(1-r^d)J2; if k units fail
  membership, E_cl(B8)≥13+k, so k≥4 clears ≥17. 14 sample masks exact
  certificates: 12 have k=6 (≥19); g2c LB28; near-tight LB16 plus
  explicit certified non-conjugate pair -> ≥17 (known exact24). No
  E≤16 candidate; universal all 2^18 masks remains GOAL.
- **q9 full P9 sections (PFEC rotation + COMPT V):** all 117 relators
  leave e_H∈(Z/9)^18 free; e_M rank16 with rank-2 free kernel
  e_M(0)=-e_M(1), e_M(6)=-e_M(7); V-part F2 system rank36 kernel180 on
  10 sampled rotations (computational only); sampled scope explicit.
- **q11 extra roots (PFEC 72 + COMPT 38):** over 72 κ(H11)=0 roots,
  all tested standard long relators vanish identically on E; under
  standard P11 presentation on triple {H,M,S}, κ(J2)=0 so J2≤kerκ is
  elementary abelian 2 (delayed 2-kernel exclusion remains GOAL).
  Over 38 module-failure roots fresh trials: comm1..9 zero; comm10/modprod
  in H11 rowspace; standard module no larger than H11 on sampled
  solutions; S-targets leave module on 8/38 in fresh trials
  (selection-dependent). Linear relaxation only.
- **q5 edge boundary (exact/COMPT):** known order-10 finite example
  |G2|160 E=16 excluded by saturation1, ratio1.013, finite; even variant
  E=18; 8-mask batch no unsaturated order10 E≤16; two_alt LB14 has
  image order5 not edge. Non-finite unsaturated order2/10 edge remains
  GOAL.
- **G2 open after G2f:** universal q9 binary all masks; q9 V-rank
  symbolic/all + discrete state names; q11 delayed 2-kernel under E≤16;
  multiple extra states; q5 unsaturated order2/10; q11 exact classes.

## Route A8 report integration (2026-12-17)
Report `docs/agent_routeA8_report.md`; script/output
`scripts/routeA8_derived_depth.py`, `output/routeA8_derived_depth.json`.
- **A8-RA29 (PROVED, audited):** level kernel bound
  ell_{n-1}≤ell_n≤ell_{n-1}+M_d (M_d=ell(S_d), M2=1,M3=2,M4=3 for
  d≤4); binary increments 0/1, ternary can jump2 (Hanoi3
  delta(2)=delta(3)=2). Valid.
- **A8-RA30 (PROVED):** general solvable level groups
  δ(k)≥min{n:log2|G_n|≥k+1}; p-group towers
  log_p|G_n|≥2^k when (G_n)^{(k)}≠1, so
  δ(k)≥min{n:log_p|G_n|≥2^k}. Binary D'-NF forces
  log2|G_n|≥2^{c√n} along subsequence; polynomial level order fails
  D'-NF. Bellaterra linear bits force δ(k)≥(2^k+5)/3 asymptotically
  (δ(8)≥87), confirming VF fails D'-NF. Valid.
- **A8-RA31 (PROVED UNDER HYPOTHESES):** regular branch K finite-index
  normal K≤St1, K^d≤ψ(K): (K_{n-1})^d≤K_n≤(G_{n-1})^d, index
  ≤[G:K]^d, derived inclusions; bounds increments but no rate alone.
  Basilica weak branch over B' not directly covered. Valid.
- **A8-RA32 (PROVED UNDER HYPOTHESES):** commutator-depth recurrence
  G'≥St(m0), St(m)'≥St(m+c), strict stabilization => G^{(t)}≥
  St(m0+(t-1)c), δ(t)=O(t), ell_n≥c'n. Finite-level Grigorchuk c=2
  at G4; Basilica/Bellaterra fail tested truncations diagnostics only.
  Valid conditional.
- **COMPUTATIONAL:** Grigorchuk ell n1..8 1,2,3,3,4,4,5,5 δ{2,3,5,7};
  Basilica 1,2,2,3,4,4,5,6 δ{2,4,5,7,8}; GS3 1,2,3,4; FG 1,2,3;
  Hanoi3 ell1=2 ell2=4; Bellaterra n1..15 linear bits and ell to4;
  tiny a2t/a3t tables. Finite data not asymptotic proofs; mixed-prime
  degree3 evades p-group RA21 bound. Valid scope.
- **Refined D'-NF gate:** non-solvable non-VF residually solvable
  tower (if some level non-solvable D' trivial); exclude solvable
  (RA1), VF (Bellaterra/RA4), finite. Necessary order growth constraints
  above. Open obligations O3a branch/weak-branch recurrence, O3b classify
  a2t/a3t tame towers (a2t_a15d2e5ada etc), O3c rule out log/poly order
  non-solvable non-VF, O3d all-k vs subsequence/rate.

## Route A7 report integration (2026-12-17)
Report `docs/agent_routeA7_report.md`; scripts `scripts/routeA7_*.py`;
outputs `output/routeA7_checks.json`, `routeA7_scaling.json`.
(Label disambiguation: A7's lemmas numbered A7-RA29..32 to avoid
collision with A6 RA29-35 and A8-RA29..32.)
- **A7-RA29 (PROVED, audited):** finite-state obstruction to linear
  depth markers: common target level n, level-n localized nontrivial
  word length L at depth j with n-j>E(L) gives j+1≤|B_L|; marker sets
  with total cost R have k(R)=o(R); no Ω(R) markers with O(R) cost.
  Audit: common target level required; no explicit O(R/log R) rate
  claimed. Valid.
- **A7-RA30 (PROVED):** no A=1 branching localization: nontrivial fg
  K with exact K^d≤ψ(K) has embedding constant A≥2 (A=1 injects L_m
  into finite Y for all m). Kills A=1 alternative in O1/O2. Valid.
- **A7-RA31 (PROVED):** prime d=p p-group partition cap
  τ(G_r)≤B_p(p^r)≤p^{r(r+1)/2}; localized t≤B_p(p^r), so positive
  density t=Ω(R) requires r=Ω(√log R); constant/loglog windows
  impossible. Exact B_2/B_3 tables verified. Valid prime scope.
- **A7-RA32 (GOAL + counterexamples):** O1/O2 collapse to exact
  finite-state localized-type-supply predicates LTS/LTS-mult/WS at
  feasible shallow window Ω(√log R)≤r≤O(log_d R), with Θ(R) multiset
  realization budget. Counterexamples: depth markers impossible,
  A=1 impossible, too-small windows capped, unqualified non-branch/
  Bellaterra saturates, target-level stationarity false. Open.
- **COMPUTATIONAL scaling:** no positive-density localized supply
  witnessed; Grigorchuk depth1 t=10 R24, Basilica t=14 n6 R12 (finite
  point), GS3 t=1 R16, Bellaterra saturates t=3. Finite BFS not
  asymptotic proof.

## Route B6 report integration (2026-12-17)
Report `docs/agent_routeB6_report.md`; scripts `scripts/routeB6_*.py`;
outputs `output/routeB6_shell_conjugacy.json`, `routeB6_global_bounds.json`,
`routeB6_audit.json`.
- **RB34 (PROVED free/free-product; conditional quotient):** exact
  cyclic-reduction counts c_R(F2)=Theta(3^R/R),
  c_R(C2*C2*C2)=Theta(2^R/R); new cyclic classes lengths R+1,R+2 give
  Δc_R=Omega(λ^R/R), so shell ratio ≥1+c0 uniform. Under exact
  free-conjugacy ball control FC, A_new+A_split≥c0 f_H(R) solves
  RB26.2; unconditional for F2 and Bellaterra C2*C2*C2. Exact shell
  ratios F2 4.61,5.90; C2^3 2.54,2.87,3.11. Valid.
- **RB35 (PROVED/COMPT):** actual W3,W4 fail FC at radius1: generator
  classes {X,Xi},{Y},{Yi} (4 incl id vs 5 free). W3 GAP confirms
  X~X^-1. R8 free ball 13121 but invariant merges 7020/13121=53.5%
  W3 (228 classes over702 free classes) and 4770/13121=36.4% W4
  (170 over450). Failure massive not boundary. Composite point fibers
  R10 alternating 1/32/2053 (W4->W3/W2/W1), fixed1/5/1484; no subexp
  asymptotic bound.
- **RB36 (PROVED/COMPT/CONDITIONAL):** M_{D,j}≤max_D b_D≤
  N_{D,j}^{glob} F_{W_j}^{max}(B_j). R10 checks pass/tight at injective
  projections (W4->W3 M35≤690=1*690; W4->W1 2270≤39416≤2053*20;
  fixed 701≤28276≤1484*20). Conditional worst-case M needs UNIFORM
  subexp F_Q^max AND N_glob; typical FC alone insufficient because
  free max fibers exponential: F2 max fiber exp((log3/2)R+O(logR)),
  C2*C2*C2 exp((log2/2)R+O(logR)). Moving M grows 5,62,355 / 5,27,125
  and 2270/701 at R10. Valid.
- **Remaining Route B:** B-G1 shell bound for actual W_m despite FC
  failure; B-G2 asymptotic subexp composite N_glob or moving-bottom
  density; B-G4 uniform subexp max fiber/worst-case M.

## Route C5 report integration (2026-12-17)
Report `docs/agent_routeC5_report.md`; scripts `scripts/routeC5_*.py`;
outputs `output/routeC5_structural_bounds.json`, `routeC5_kernel_access.json`,
`routeC5_finite_class_obstruction.json`.
- **C5-1 (PROVED, audited):** wreath exponent E_n=exp(W_n(d))≤L_d^n,
  L_d=lcm(1..d). For normal N with G_n/N abelian:
  F_N(R)≤o_N=[G_n:N C_G(N)]≤E_n^r≤L_d^{nr}. At critical depth
  d^n≤CR, F_N(R)≤(CR)^{r log_d L_d} polynomial in R for all finite-state
  automata. Valid.
- **C5-2 (PROVED):** critical-depth SD reduction: geometric R_j,
  n_j with d^{n_j}≤CR_j, |B_{R_j}(G_{n_j})|≥e^{cR_j}; if N_j=G_n'
  abelian or inner defect M_N(2R_j) subexponential, then
  E_cl^{G_n}(B_{2R_j})≥exp((c-o(1))R_j), hence SD/T. Valid conditional;
  critical-depth exponential level-ball growth unproven (lamplighter
  illustrates failure at n~logR).
- **C5-3 (PROVED):** double-defect factorization
  |L_R|=avgM_N d_N=F_N avgM_N c_N≤M_N F_N c_N. For abelian N M=1;
  nonabelian N needs both outer F_N and inner class-size defect M_N
  controlled. Small branch tables M≤8 at R8 modest/computational. Valid.
- **C5-4 (PROVED UNDER HYPOTHESES):** general conjugation-path access:
  N elementary abelian normal, c∈N length≤l, a length1, independent
  c_k=a^k c a^-k for 0≤k≤p => |B_R∩N|≥Σ_{j≤s}C(p+1,j) for ls+2p≤R.
  Verified on Basilica/GS3 kernels small levels. Valid.
- **C5-5 (COMPUTATIONAL + conditional obstruction):** Basilica level
  kernels K_n shortest words 2,4,4,8,8 n=4..8 ~2^{floor((n-1)/2)};
  if persists, at critical depth shortest kernel word ~sqrt(R),
  conjugation-path access ≤exp(O√R) despite rank Θ(R). GS3 K4 no
  kernel word in B10. All-n proof/open arbitrary access upper bound.
- **C5-6 (PROVED finite-group family):** cyclotomic Q_d=F_{2^d}:C_m
  has m+1=2^d classes; every nonzero quotient coset one class, ball
  projection sees ≤2R+1 cosets so E_cl(B_R)≤2R+2 (exact d5..7 R10=22),
  while |B_{R_d}|≥2^{R_d/4-2} exponential for R_d=4(d-1). Not a fixed
  finite-state family; refutes abstract exponential-growth=>class-growth
  without finite-state/self-similarity. Valid.
- **C-MH gates after C5:** critical-depth outer fusion controlled
  (C5-1), critical SD conditional (C5-2); deep supercritical fusion open;
  inner M_N nonabelian open; general access delayed (C5-5); nonabelian
  chief/collision term with subexp fusion open; finite-group obstruction
  C5-6 sharp.

## Route D3 report integration (2026-12-17)
Report `docs/agent_routeD3_report.md`; scripts `scripts/routeD3_*.py`;
outputs `output/routeD3_localization.json`, `routeD3_intransitive.json`.
- **D3-1 (PROVED, audited):** general nonabelian wreath obstruction:
  finite nonabelian H, infinite B => H wr B not residually finite; no
  faithful rooted-tree action of H wr Z/Z^k/F_n/H wr B. Blocks all
  nonabelian finite lamp mechanisms. Valid (D2-1 proof).
- **D3-2 (PROVED):** finite rigid stabilizers + level-transitive
  self-similar => some level m all rist(v)=1; K=St_G(m) embeds as
  diagonal subdirect product in ∏ G^{d^m} with trivial coordinate
  kernels (for K and characteristic subgroups). Clean normal form; no
  virtual freeness/solvability by itself.
- **D3-3 (PROVED tame cases):** finite, polynomial growth (Gromov),
  uniformly bounded level derived lengths, bounded exponent (Burnside
  collapse), VF satisfy D-A'. Audit: Bellaterra finite level4 fake
  outside-block stabilizer order4 shows finite-level scans cannot
  decide D-A'. D-A' remains OPEN.
- **D3-5 (PROVED UNDER HYPOTHESES):** regular branch over finite-index K
  with bounded depth1 localization words: every K-ball local type
  realized rigidly at fixed depth1 vertex with G-length O(K-length);
  exponential variety in K => H-local at depth1; type-poor G =>
  type-poor K. Depth1 only; deep routing cost unchanged. Valid.
- **D3-6 (PROVED multiset wall):** t_l=sup_m sphere type count length l;
  type-poor => log t_l=o(l); any independent rigid multiset union with
  total word budget R has exp(o(R)) cycle types (colored partition
  generating function). Thus no support/multiset counting can prove D-C
  from type-poorness; needs non-multiset mechanism or direct
  exponential sphere variety. Valid.
- **D3-7/D3-8 (PROVED partial):** nontrivial self-similar group acts
  nontrivially on L1; section closure Q^sat finite-state self-similar
  but not quotient/finite-index controlled; D-intrans open.
- **D3-9 (COMPUTATIONAL):** two root-S3-transitive non-level-transitive
  ternary examples level orders/derived lengths through level6
  (ell stabilize 3/4 in window), section quotients Q_x proper
  subgroups (orders8 in96, 32 in192). Not counterexamples.

## Route C6 report integration (2026-12-17)
Report `docs/agent_routeC6_report.md`; scripts `scripts/routeC6_*.py`;
outputs `output/routeC6_critical_inner.json`, `routeC6_collision_terms.json`,
`routeC6_cyclotomic_obstruction.json`.
- **C6-1 (PROVED, audited):** finite-state/prime-smoothness obstruction to
  cyclotomic transitive mechanism. If N~F2^r layer of level quotient of
  fixed alphabet a, transitive on N\{0} implies 2^r-1 | |G_n| hence
  a-smooth; Zsigmondy forces r≤a-1 (or r=6 with a≥7). If G_n/N abelian
  and action image generated by ≤r0 states, |H|≤L_a^{n r0}, so transitive
  needs r≤n r0 log2 L_a+1=O(n). At critical depth exponential layer mass
  needs r=Ω(a^n)>>n; cyclotomic mechanism impossible in fixed-alphabet
  finite-state. Valid; scope explicit (transitive only, not unipotent/many
  orbit).
- **C6-2 (PROVED):** max-fibre/collision criterion
  c_N(L_R)≥|L_R|/M_Q(R)≥|L_R|^2/Σ_C l_C^2, with M_Q max Q-class fibre;
  M_Q≥barM_N F_N. Exponential classes need max Q-fibre subexponential.
  Valid.
- **COMPUTATIONAL critical-depth branch data:** C5-2(4) realisable at
  small levels (basilica3/4 log|B|/R~.520; grig3 .607,grig4 .499;
  gs3 L2 .366,L3 .285 unsaturated/saturated caveat). Abelian-derived
  cases M_N=1; nonabelian cases M_N=16 (basilica4),27 (grig4) at Rcrit
  growing sharply from level3 1,2. Full-diameter M_N growth tables
  basilica4 1->16, grig4 2->32 while F_N stays ~1.5-3.1. Collision
  data uneven max Q-fibres 64/98 at Rcrit weaken Cauchy bound.
  Asymptotic M_N open, evidence may grow exponentially.
- **Remaining C gates:** supercritical n=Theta(R) outer fusion open
  (lamplighter critical group polynomial); inner M_N asymptotic upper/
  lower open; nonabelian/unipotent layer exponential collision with
  subexp max fibre open; C-MH1'/MH2a/MH2b open.

## G1h report integration (2026-12-17)
Report `docs/agent_g1h_report.md`; scripts `scripts/g1h_*.py`; outputs
`output/g1h_dihedral.json`, `g1h_even_d2.json`, `g1h_monomial.json`.
- **G1h-A (PROVED, audited):** odd m≥3, proper nonempty T; d=m/g≥3 odd,
  Phi2(R)=t order d²; chi:G3→D_m^ab=C2 with chi(R)=0,chi(S)=1;
  Psi=(Phi2,chi): G3→(Z/O)×C2. 18 words R^j,S R^j (j=-4..4, length≤5)
  have distinct images: pure differences |j-j'|≤8<d², cosets separated
  by chi. Hence E_cl^{G3}(B8)≥E_cl(B5)≥18 for all odd m incl m=3.
  Closes entire G1g d=3 family and all odd-m dihedral supports. Valid.
- **G1h-B (PROVED):** even m≥4, d=m/g≥3: d≥5 pure 17 via Phi2;
  d=4 16 pure powers (j=-8..7) + S via chi_s; d=3 17 pure powers via
  (Phi2,chi_r) CRT mod18 (j=-8..8 distinct mod18). E_cl≥17. Valid.
- **G1h-C (PROVED):** even d=2 (m=2c,|T|=c): full abelian image order N
  exact via relation lattice L; G3^ab=C_N×C_2; ball realizes
  min(17,N) pure + min(15,N) coset disjoint => N≥9 gives E_cl≥18.
  N=8 residual. Exhaustive m=4,6,8 all supports closed by N≥9 or
  cycle LB≥17; m=10 all252 N=40; m=12..18 samples; N=8 persists at
  m=12. m=2 degenerate outside window. Valid.
- **Monomial wider d=4,5 (COMPUTATIONAL):** d=4 exhaustive 256 H-letter
  supports: 252 LB≥17, 4 degenerate invariant masks LB13 B8=64 beta<.6;
  d=5 69 masks same 4 low LB14 B8=146 ratio1.187; grid/random/alt-pair
  screens; 138 low occurrences all ratio≤1.187<1.5; no F8 window
  counterexample found. Uniform all-table proof remains GOAL.
- **G3e-O3 clarification:** standard odd/even dihedral except even d2 N8
  closed; abelian/cyclic general; standard monomial d≥6; residual
  general generating sets/actions, decorated columns (shared O4),
  even d2 N8, uniform monomial d4,5.

## G2g report integration (2026-12-17)
Report `docs/agent_g2g_report.md`; scripts `scripts/g2g_*.py`; outputs
`output/g2g_*.json`.
- **G2g-1 (PROVED, audited):** pair-sum obstruction: all 12 base relator
  matrices have constant pair-sums across pairs, preserved by P9; hence
  ell0(v)=v(0)+v(1) annihilates (1-r^d)J2 for all units d, while
  ell0(κ(H9))=|S| mod9. If |S| not divisible9 and H9≠1, k=6 in G2f-1
  => E≥13+6=19. Covers 213,522 masks. Valid.
- **q9 size-9 exhaustive (PFEC):** all C(18,9)=48,620 size9 masks:
  2 H9=1 all-even/odd LB26; 48,618 H9≠1: 47,818 21-word subset LB≥17,
  800 LB=16 exactly parity families (6,3)/(3,6) 400 each. For all800,
  J2=(Z/3)^9 constant per type; HH and MHH in B8 same P9 root class
  ('d',2) and same cycle type, nonconjugate for all9 conjugator roots
  (fixed F3 membership fails) => E≥16+1=17. Universal q9 binary
  conclusion: E_cl≥17 for all 262,140 H9≠1 masks. Empty/full H9=1
  finite P9 E13 out of non-finite window; all-even/odd LB26. Valid.
- **q11 (conditional/COMPT):** 2-kernel visibility reduction: if
  nonzero 2-kernel element is H11 or S11 for rotation-root state and
  abelian-visible, ord χ is 22≥17 cleared by G2b-2; derived-invisible
  2-kernel remains GOAL. Five two-extra-root probes (4 zero-zero+1
  zero-fail) rank67/dimE21, all tested long relators vanish on E,
  computational sample only. Tight E=16 class implications via Lemma27
  fiber conjugacy: extra state conjugate to standard lift; minlen≤7
  word-redundant; 386 roots minlen distribution 8:94,9:96,10:88,11:56,
  12:36,13:14,14:2. Exact classes infeasible. Valid conditional scope.
- **q5 acyclic finite tower (PROVED):** three-state I,H,M acyclic with
  H sections in {M,I}, M root-only: all sections {I,M}, M²=1, so G_n
  embeds P5×{I,M}^{10} order≤81,920 for all n≥2; levels stabilize
  finite; covers all known order-10 edge examples and batch. Non-finite
  candidate must have cyclic state-transition graph. Known edge E16
  excluded by saturation/ratio/finiteness; even variant E18. Valid.
- **F8-G2 status:** q9 binary H-section family CLOSED universally
  (H9≠1 E≥17; H9=1 4 masks finite/LB26). Remaining G2: q11 derived-
  invisible delayed 2-kernel, multiple extra-state general, q11 exact
  classes, q5 cyclic unsaturated edge.

## Route B7 report integration (2026-12-17)
Report `docs/agent_routeB7_report.md`; scripts `scripts/routeB7_*.py`;
outputs `output/routeB7_shell_mechanisms.json`, `routeB7_bounds.json`,
`routeB7_audit.json`.
- **RB37 (PROVED bookkeeping/COMPT):** new top classes split disjointly
  M1 lift over old quotient point, M2 new quotient point in old quotient
  class, M3 new quotient class; M1+M2=A_split, +M3=Δf. Target data:
  m2 (39,0,0); m3 (129,226,384); m4 (0,1208,4350), projection injective
  =>M1=0, A_split entirely quotient-class enlargement (52502 new
  quotient points old class collapse to1208 top classes). Valid.
- **RB38 (PROVED):** ball-size sandwich
  ceil(|B_H|/|B_Q|)≤N_glob≤|B_H|-|B_Q|+1. R10 W4->W1 alternating
  lower1967 actual2053 upper117902; fixed1413/1484/84694; W4->W3=1.
  Pointwise subexp N forces top/bottom word-growth rate matching
  (audit note: to infer asymptotic rate equality use liminf top vs
  limsup bottom or convergent rates; fixed bounded bottom gives
  exponential N). Valid.
- **RB39 (PROVED):** centralizer-orbit bound
  |[x]∩B_{R0+2t}|≥|B_t|/|C_H(x)∩B_{2t}|. F2 gen centralizer <X>
  gives exp((log3/2)R-O(logR)); C2*C2*C2 involution gives
  exp((log2/2)R-O(1)); odometer C=H gives bound1. Thus typical FC
  cannot supply uniform subexp max fiber. Valid.
- **RB40 (PROVED/COMPT/GOAL):** moving M lower anchor
  M_{D,j}≥f_D/f_j≥|B_D|/(F_D^max f_j), complementing RB36.1 upper.
  Moving data 5,62,355 / 5,27,125 and R10 2270/701; avg ratio modest
  1.35-2.08. Odometer M=1 vs fixed-degree growing shows finite-state
  alone no force. Uniform max fiber/moving M open.

## Route A9 report integration (2026-12-17)
Report `docs/agent_routeA9_report.md`; script/output
`scripts/routeA9_ra32_and_tame.py`, `output/routeA9_ra32_and_tame.json`.
- **RA33 (PROVED UNDER HYPOTHESES, audited):** regular branch over
  finite-index normal K≤St(1), K^d≤ψ(K), K≤G'; if St(r)≤K' then
  St(m+r)≤St(m)' for all m via K^{d^m}≤ψ^m(St(m)) and injectivity ψ^m.
  Thus RA32 with m0=c=r gives all-level linear delta(t)≤rt+1,
  ell_n≥n/r-O(1). Reduces to congruence-density St(r)≤K'. Valid.
- **Named branch status:** Grigorchuk/GS3/FG regular branch K, K'
  nontrivial finite-level cert, just infinite literature; conditional
  on CSP St(r)≤K'. Hanoi3 K unknown/not just infinite map D∞; Basilica
  regular-branch H1 impossible (B/B'~Z² infinite vs finite-index St),
  needs weak-branch argument. Audit caveats explicit; no CSP assumed.
- **a2t_0a03c6c6c6 (PROVED classification):** exact finite-state
  section-word BFS identities x³=1,[z,w]=1,xwx^-1=z^-1,xzx^-1=z^-1w,
  ywy^-1=zw^-1, yzy^-1=z with z=y²,w=(xy)². N=<z,w>=St(1) abelian,
  G/N≅S3, ell(G)=3; order recurrence E_n(z)=E_n(w)=n-1 proves z order
  2^{n-1} on level n, so G infinite; delta(1)=1,delta(2)=2,delta(k)=∞
  k≥3. Solvable control, not D'-NF counterexample. Valid.
- **a2t_a15d2e5ada (COMPUTATIONAL through n8):** orders 3*2^{3n-3}
  n≥3; ell=2,3,3,4,4,4,4,5; pattern ell_n=2+floor log2 n, delta
  1,2,4,8; root-transitive not level-transitive. Pattern only, no
  non-solvability/VF proof; exact open tests.
- **RA36 (PROVED):** subsequence D'-NF suffices for RA5 contradiction;
  all-k upgrade under bounded subsequence ratio; RA33 gives all-k
  linear branch. Refined D'-NF into branch/LT/general; obligations
  O3a-O3d.

## G2h report integration (2026-12-17)
Report `docs/agent_g2h_report.md`; scripts `scripts/g2h_*.py`; outputs
`output/g2h_*.json`.
- **q11 structure (COMPUTATIONAL):** 12 sampled κ(H11)=0 roots all
  dimE=21 with HM projection dim21, zero projection kernel, same
  21-dim subspace B_HM; e_S uniquely linear in (e_H,e_M). Fail-root
  sample dimE24/25 HM rank23. Explains G2g probes dimE21; not a
  theorem for all72/multi-state. Visibility reduction restated
  conditional (H11/S11 visible -> order22 clear; derived-invisible
  open). Tight E=16 class implications via Lemma27 restated.
- **q5 cyclic probes (COMPUTATIONAL):** four cyclic H-self perturbations
  none order2/10 E≤16: LB22/18/26 with Ab[25]/[5], or H image5.
  General cyclic unsaturated edge remains GOAL; acyclic theorem PROVED
  acknowledged.
- **q9 discrete state names (COMPUTATIONAL):** 9 sample masks full
  117-relator V-system in {I,H,M}: e_M=0, binary e_H, I/M choice at
  zero-rotation slots gives F2 y_a with V=v_m; short V-equation rank0
  on all samples. g2c mask with M section letter3: M²=1,[M,M^H]=1,
  B8=494, root classes13, cycle LB28. Sampled/linearized only.
- **q11 exact classes:** pure-rotation cycle-sum condition for
  H11=H6 H-5 automatic (6E_b=-5E_b mod11); V uncontrolled; exact
  class enumeration infeasible.
- No new universal theorem; G2 gates remain as after G2g.

## G1i report integration (2026-12-17)
Report `docs/agent_g1i_report.md`; scripts `scripts/g1i_*.py`; outputs
`output/g1i_even_d2.json`, `g1i_monomial.json`, `g1i_g3e.json`.
- **G1i-A (PROVED, audited):** even d=2 (m=2c≥4, |T|=c, O=4c):
  every column of relation matrix A has zero alternating sum (c·1
  cancels; rho=-a-1 parity-reversing cancels b; D_m orbit preserves).
  For Au=O w=4c w, weighted sum gives Σ(-1)^a w_a=0 => Σw even;
  unweighted sum gives S=cu0+Σui=2Σw divisible4, so
  l(u)=m u0+2Σui=2S divisible8. Thus 8|N (N finite nonzero via
  R^{8c}=1). Valid.
- **G1i-B (PROVED):** N=8: B8 realizes 8 pure jX and 8 coset Y+kX
  disjoint abelian images (16 classes); word w=S R S R^{-1} length4
  has abelian image0 but root r^{-2}≠1, supplying nonidentity class
  over image0 -> 17 classes. N≥16: min(17,N)+min(15,N)≥31 images.
  Combined G1h-B (d≥3), ALL even m≥4 dihedral template supports have
  E_cl≥17. With G1h-A odd, full standard dihedral template closed for
  all m≥4 (all proper T); m=2 cyclic order8 beta.26/ratio1 outside.
  Valid.
- **Monomial d4,5 (COMPUTATIONAL):** unconditional E_cl≥17 FALSE for
  all tables: root-only/invariant exact E_cl=13 (d4 order64),
  14 (d5 rootonly/full-T order160),16 (d5 alt root-only order160);
  all finite/rootlike fail stage beta<.6 or ratio≤1.187<1.5.
  Pair-LB<17 not exact: H0_THfull pairLB16 but exact E_cl=26 order128.
  Screens: d4 exhaustive256, d5 samples, 240 random tables all reach17;
  138 low occurrences ratio<1.5. Uniform all-table dichotomy GOAL.
- **G3e-O3 clarification:** standard dihedral all m≥4 closed; abelian/
  cyclic general; affine standard; monomial d≥6; root-only dihedral
  finite D_m gives E_cl≤10 odd/≤11 even, showing arbitrary-decoration
  E_cl≥17 false without nondegenerate/stage hypotheses. Remaining
  GOAL: arbitrary generating sets/non-regular transitive actions,
  decorated depth columns (O4), monomial d4,5 all-table dichotomy,
  delayed O2/O6.

## Route D4 report integration (2026-12-17)
Report `docs/agent_routeD4_report.md`; scripts `scripts/routeD4_*.py`;
outputs `output/routeD4_audit.json`, `routeD4_section_pro2.json`.
- **D4-1/D4-2 (PROVED, audited):** bounded automaton support K gives
  total section-word length L_h(w)≤K R at every level; cycle return
  products around top permutation cycles have total budget ≤KR and
  determine higher-level cycle type via wreath formula. Valid.
- **D4-3 (PROVED/CONDITIONAL):** under type-poorness top cycle types
  ≤e^{εR}, local colors subexponential; at fixed top cycle type cycle
  products yield only exp(o(R)) types unless assignment multiplicity
  across many distinct top cycle lengths escapes (caveat stated). No
  pure support/cycle-product counting proof of D-C. Valid conditional.
- **D4-4 (PROVED):** binary level-transitive self-similar G≤Aut(T2)
  with rist(0)=rist(1)=1: St_G(1) subdirect with trivial coordinate
  kernels => Goursat graph of isomorphism H0≅H1. For d≥3 abstract
  non-graph subdirect K={φ(g)φ(h)φ(k)=1} in H³; first-trivial level
  m>1 has ≥4 vertices. Does not prove D-A'. Valid.
- **D4-5 (COMPUTATIONAL):** finite-quotient Goursat tests clean for
  lamplighter/Z², fake kernels Bellaterra (2 at L3,4 at L4) despite
  infinite trivial rist. Scans cannot decide D-A'.
- **D4-6/D4-7 (PROVED/CONDITIONAL):** pro-2 root stabilizer section
  quotients are 2-groups hence cannot be level-transitive on ternary
  tree (3∤2^a). PROVED for a2t_0a03 (A9 solvable length3) with Q_x
  orders 2,4,8; conditional/computational for a2t_a15 (formula order
  gives St1 pro-2, Q_x 2,8,32; log pattern open). D-intrans open.

## Route C7 report integration (2026-12-17)
Report `docs/agent_routeC7_report.md`; scripts `scripts/routeC7_*.py`;
outputs `output/routeC7_asymptotic_bounds.json`,
`routeC7_diameter_entropy.json`, `routeC7_inner_obstruction.json`.
- **C7-1 (PROVED, audited):** critical-depth ball growth reduces to
  diameter bound diam(G_nj)≤C a^{nj} plus positive entropy
  log|G_nj|≥γ a^{nj}; then R_j=Ca^{nj} full-ball gives
  |B|≥e^{(γ/C)R_j}. Converse critical ball growth implies positive
  entropy. Valid.
- **C7-2 (PROVED):** unipotent rank bound: Q finite p-group generated
  r0, N elementary abelian Fp-rank m normal with Q/N abelian; action
  image H abelian p-group unipotent order≤p^{ceil log_p m}≤pm, so
  o_N≤(pm)^{r0}, F_N≤(pm)^{r0}. At n=Θ(R) and m=O(n), F_N=O(R^{r0})
  polynomial supercritical outer fusion. Valid; scope non-elementary/
  nonabelian N open.
- **COMPUTATIONAL:** exact small-level diameters/entropy branch and
  a2t_e18bc378b8 (level2 order324 diam10 ball323 rate.642; level3
  order708588 diam21 full ball rate.499; level4 entropy.451, diameter
  uncomputed). Atlas fixed-alphabet metabelian max log2|G_n'|/n=1.585
  support m=O(n) empirically (growing-degree towers excluded). Inner
  defects: a2t level2 N order81 Mmax9 max Q-fibre36; branch critical
  M_N jumps 1->16 basilica,2->27 grig level3->4; centers small |Z|4.
  Diameter asymptotic, M_N/M_Q bounds, max-fibre collision term open.


## 2026-12-17 Route A10 integration (audited)
Files: `docs/agent_routeA10_report.md`, `scripts/routeA10_tame_and_branch.py`, `output/routeA10_tame_and_branch.json`.
- **A10-RA37 (PROVED, conditional):** for root transposition `w`, `ord_n(w)=2*ord_{n-1}(w')` for its 2-cycle return product `w'` (if `w'` is return product; exact divisibility sufficient). Induction: if all `w_k` (`w_0=y`, `w_{k+1}=return(w_k)`) have nontrivial root permutation, `ord_n(y)>=2^n`, so `y` has infinite order and `G=⟨x,y⟩` infinite. **Conditional:** computationally root permutations alternate transpositions and lengths double for `k=0..6` (to length 128); all-`k` invariant not proved.
- **A10-RA34 (PROVED):** if `[G:G']=∞`, no `H<=G'` contains any finite-index level stabilizer `St_G(r)`. Structurally blocks RA32-H1 and A9-RA33 CSP `St(r)<=K'` whenever `K<=G'` and `G/G'` infinite (Basilica `B/B'≅Z^2`). Grigorchuk/GS3/FG abelianizations finite (8,9,9), so not obstructed; CSP `St(r)<=K'` still open. Hanoi3 open. (Numbered `A10-RA34` to avoid A6 RA34 collision.)
- **COMPUTATIONAL:** `a2t_a15`: orders through `n=8`, `|G_n|=3*2^{3n-3}`, `ell=2+floor(log2 n)`, `delta(1..4)=1,2,4,8`, `ord_n(y)=2^n`; solvable/VF status open. Atlas survey 144 records, 34 slow-order with `derived2>1`; tiny tables: binary `a3_cafed8347d`/`a3_b6433869c4`/`a3_cc0577ec6c` `ell=(1,2,2,3)` through level4; `a3t_d50e0cd179`,`a3t_22a0fb4116` `ell=(2,3,3)`; `a2t_d9454a4d19` metabelian to level3; `a3t_23245363e4` finite.
- **Audit:** RA37 divisibility argument valid (root transposition order2; even powers reduce to return product on depth n-1); RA34 tautological finite-index argument valid; no all-`k`, solvability, VF, or CSP claim overclaimed. `ell_n=2+floor(log2 n)` is finite-level pattern only; if `G_n''` order `2^{3n-5}` persists, RA21 forces `ell_n=O(log n)` and exponential `delta`, violating D'-NF only if non-solvable non-VF.


## 2026-12-17 Route B8 integration (audited)
Files: `docs/agent_routeB8_report.md`, `scripts/routeB8_{centralizer,mechanisms10,audit}.py`, `output/routeB8_*.json`.
- **RB41 (PROVED counting / COMPT):** two-level shell inequality `(r_D-u_D)/F_shell^max(D)≤b_D≤r_D`, summed `M2≥(r_old-U)/F_shell^max`. W3 R8→10: `(M1,M2,M3)=(768,2090,786)`, 63,976/72,080 new W2 points in old W2 classes; W4: M1=0, M2=1208 from 52,502 new W3 points in old classes, M3=4350. Valid counting; U/absorption and local fiber bound open.
- **RB42 (PROVED / COMPT):** exact permutation-enumeration centralizer balls `C_{W_D}(X)∩B_{2t}`: W2 5,9,9,9,11 at R2..10; W3,W4 4t+1 at R2..8. RB39 yields rigorous actual-tower Fmax lower bounds W2 B11≥39, W3/W4 B9≥10. Finite radii only; asymptotic centralizer growth unproved.
- **RB43 (PROVED rate condition / COMPT):** `N_{D,j}^{glob}≥|B_R(W_D)|/|B_R(W_j)|`. At R10 W4→W1 rate gap 0.758 alt/0.725 fixed (N=1967/1413 lower; actual 2053/1484) excludes fixed W1 bottom asymptotically when top growth exponential and W1 bounded; W4→W2 gap .036/.003 (actual N 32/5); W4→W3 gap 0, projection injective N=1, shifts density to moving quotient. Rate matching necessary not sufficient; scope finite window.
- **RB44 (PROVED obstruction / GOAL):** uniform subexp max fiber implies every fixed short x has `log|C(x)∩B_{2t}|≥log|B_t|-o(t)`; odometer satisfies (polynomial growth), free/free-product fail, W3/W4 small in window. Alternatives centralizer explosion vs small centralizer forcing exponential max fibers open. No closure of B-G1..4.
- **Audit:** counting bounds valid; RB39 orbit inequality valid (free action of B_t on conjugates modulo C(x)∩B_{2t}); centralizer counts exact. RB43 "must use moving bottom D-1/D-2" holds only at computed W4 window; other moving-bottom rates not asymptotically bounded. No promotion to T/F8.


## 2026-12-17 Route D5 integration (audited)
Files: `docs/agent_routeD5_report.md`, `scripts/routeD5_audit.py`, `output/routeD5_audit.json`.
- **Growth correction (PROVED literature):** Grigorchuk and Fabrykowski–Gupta have intermediate word growth, not exponential; earlier Route D/D2 exponential-branch listing of Grigorchuk withdrawn. Exponential bounded branch cases are GS3, Basilica, Hanoi3 (+ VF Bellaterra); GGS/FG outside T's exponential-growth hypothesis.
- **D5-1 (PROVED):** level-type-poor (uniform over levels `tau_n(R)≤e^{εR}`) ⇔ new sphere types per exact length `s_l` satisfy `log s_l=o(l)`; conversely subexp `s_l` ⇒ `tau_n(R)≤Σ_{l≤R}s_l≤e^{2εR}`. So H5 sphere variety is equivalent to type-richness, not weaker.
- **D5-2/D5-3 (COMPT / PROVED-CONDITIONAL):** branch audit: GS3 K=G' index9, Grigorchuk K index16, FG K=[G,G] finite-index for D3-5; Basilica weak over infinite-index B' (no finite-index depth-1 localization); Hanoi conditional. Named ball h_type GS3 .368 R8, Basilica .458 R12, Hanoi .307 R14, FG .243 R14, Bellaterra .321 R8 (finite-window). Depth-1 localization transfers type-poorness to K and multiset wall prevents independent localized copies from creating exponential types; D-C remains open.
- **D5-4/D5-5 (PROVED):** just-infinite VF ⇒ virtually cyclic; f.g. abelian just-infinite ⇒ Z. Diagonal subdirect normal form with trivial coordinate kernels (D3-2/D4-4); Goursat graph for binary level1; abstract non-graph subdirect relation `φ(x)φ(y)φ(z)=1` for d≥3/m>1; no classification theorem.
- **D5-6 (COMPT):** finite-level normal-closure indices inconclusive (Bellaterra 4,4 despite infinite-index normal; lamplighter 2,2; Z² auto98 4,4,8).
- **D5-7/D5-8 (PROVED/CONDITIONAL):** a2t_0a03 Q0=<y>, Q1=<xy>, Q2=<yx,xyx^{-1}> (2-groups), symbolic sections sec(y)=(y,y,x), sec(xy)=(xy,xy,x²), sec(yx)=(x²,yx,yx); all section closures equal G, so raw quotient and closure reductions both fail. a2t_a15 pro-2 at computed levels; all-level closure open.
- **Audit:** D5-1 proof valid because type-poor is uniform in level; D5-4 proofs valid via F_r' characteristic normal infinite-index; D5-7 symbolic sections checked (x^3=1, x^{-1}=x^2) and closure algebra valid; no D-C/D-A'/D-intrans closure claimed.


## 2026-12-17 Route D6 integration (audited)
Files: `docs/agent_routeD6_report.md`, `scripts/routeD6_audit.py`, `output/routeD6_audit.json`.
- **D6-1 (COMPT):** finite-window new sphere types: GS3 L4 R≤10 `2,1,0,3,0,3,0,5,0,3` (cum 17); Hanoi3 L4 R≤10 `1,1,1,1,1,3,2,2,3,9` (cum 24, log s10/10=.220). No all-R rate.
- **D6-2 (negative audit):** aut(T_h) cycle lengths are d-smooth (binary h+1; ternary 3-smooth count 7,19,37,62,93 at h=2,4,6,8,10, polynomial in h); free decoration `binom(q+R,R)` can be exponentially large at large h but not realizable: total section-word budget ≤KR (D4-1), arbitrary depth-h placement needs Cover/routing which fails (RA18); free count is not a lower bound on realized sphere types.
- **D6-3 (PROVED obstruction):** Basilica B' infinite index (B/B'≅Z²) so finite-index linear word-metric equivalence D3-5 fails; weak-branch localization missing.
- **D6-4/D6-5 (PROVED):** f.g. just-infinite with infinite abelianization ⇒ Z (G' nontrivial ⇒ finite index ⇒ abelianization finite; abelian just-infinite ⇒ Z). Just-infinite finite-rigid counterexample to D-A' must have finite abelianization and non-solvable diagonal subdirect K=St(m) with every K^{(i)} finite index; if some K^{(i)}=1 then virtually solvable (D-A' holds).
- **D6-6/D6-7 (PROVED):** local transitivity criterion; for d=3 intransitive subgroup S3 fixes a letter, first split gives spine orbit of size |O| (equivariant unique/any fixed child). Only proved for d=3; for d≥4/5 intransitive subgroups need not fix a point.
- **D6-8/D6-D (COMPT/GOAL):** orbit counts a2t_0a03 1,2,4,8; a2t_a15 1,2,4,9; LT a2t_78170470ab 1,1,1,1; first-split local child <id,(23)>, orbits [1,2]; proposed tame-or-type-rich split dichotomy D6-D unproved.
- **Audit:** D6-6 proof valid; D6-7 equivariant spine construction valid for d=3; discard garbled d≥4 parenthetical; D6-2 cannot be a theorem of unrealizability beyond budget/Cover blockers, treat as negative methodological audit. No D gate closed.


## 2026-12-17 Route B9 integration (audited)
Files: `docs/agent_routeB9_report.md`, `scripts/routeB9_*.py`, `output/routeB9_*.json`.
- **RB45 (PROVED rate / COMPT):** if `|B_t|≥e^{βt-o(t)}` and `|C_H(x)∩B_{2t}|≤e^{αt+o(t)}` for fixed short x then `F^max(B_{1+2t})≥e^{(β-α)t-o(t)}`; uniform subexp Fmax forces every fixed short centralizer to full rate β. Exact permutation checks: W=(3,3,0,1,0,3,0,1,0,1)=Yi Yi X Y Xi Yi X Y X Y commutes with X in W1..W6, nonidentity/non-power for D2..6; ord(X)=3^D; W2/W3 centralizer balls through R10 equal truncated `<X,W>` (11,23). All-D commutation and full centralizer growth open.
- **RB46 (PROVED collapse / CORRECTION):** injective `W_D→W_{D-1}` on `B_R` gives pointwise bijection so `N_{D,D-2}=N_{D-1,D-2}`; matches alternating 2,5,11,32 and fixed 1,2,2,5 at R4..10 (top N=1). **Audit correction:** general inequality `N_{D,D-2}≤min{N_{D,D-1},N_{D-1,D-2}}` is false (composite fiber is a sum, not intersection); correct general bound is `N_{D-1,D-2}≤N_{D,D-2}≤N_{D,D-1}·N_{D-1,D-2}` using ball surjectivity. Lamplighter Q_n→Q_{n-2} gives N≤8 tested n4,6,8,10 R≤12; no asymptotic claim.
- **RB47 (COMPT):** exact W4 R8→10 absorption r_old=52,502, U=37,674 (71.76%), surviving 14,828→M2=1,208 classes avg12.27 max96; M3=4,350 avg12.03; partition identities pass; RB41 element bound ceil(14828/96)=155 vs exact1208 (loose 7.8x). Positive-density surviving fraction/profile bound open. No B-gate closure.


## 2026-12-17 Agent G1j integration (audited)
Files: `docs/agent_g1j_report.md`, `scripts/g1j_{monomial_dichotomy,regular_dihedral,alt_generators,decorated_orbits}.py`, `output/g1j_*.json`.
- **G1j criterion (PROVED+validation):** exact metabelian/semidirect conjugacy criterion for dihedral templates `G3≤B⋊P`, `B=(Z/O)^A`, K=P-module generated by x^m,yxyx: canonical lift, quotient by `V_σ=(σ-1)K` with SNF key, centralizer `C_P(σ0)` orbits. Validated on regular D3 (order486 B8=202 E_cl59) against brute-force group conjugacy.
- **G1j regular/alt (COMPT exact):** regular D_m degree2m odd m5..13 Rsub/mixed: all window-passing exact E_cl≥20 (m5 Rsub20, m7 35, m9 47, m11 55, m13 59; mixed 65; m7 N=7 90 despite pair-LB13, B8=731, ratio1.949, beta.824). Alternative D5 two reflections natural action window-passing exact E_cl 31/23/35; T={0} E_cl7 outside beta/ratio. Pair-LB undercounts exact classes.
- **G1j decorated (COMPT):** non-twin two-orbit D_m exact E_cl≥20: m5 singleton O1 pair-LB16 window passes exact83; m5 full O1 E_cl20 ratio1/beta.489; m7 5+2/4+3 E_cl90. Pair-LB splitting insufficient; general O4 tight nonfinite GOAL.
- **G1j monomial d4,5 (COMPT/GOAL):** exhaustive 81 bit-constant tables: d4 63 high, 18 low ratio1.032 orders64/128 E_cl13 or26; d5 75 high, 6 low ratio1.187 G3=160 E_cl14. 150 random arbitrary tables/d all pair-LB≥17; mutations only low ratio≤1.187. Uniform all 3^16/3^20 tables open; exact low obstructions fail window/finite.
- **Audit:** criterion conjugation/SNF/centralizer valid and validated; all class counts finite exact; no general dichotomy claimed; pair-LB vs exact distinction correctly stated.


## 2026-12-17 Route A11 integration (audited)
Files: `docs/agent_routeA11_report.md`, `scripts/routeA11_tame_proofs.py`, `output/routeA11_tame_proofs.json`.
- **a2t_a15 (COMPT/GOAL):** SLP root permutations alternate transpositions through k=16 (length 65536; exploratory k=24); depth-d update needs depth d+1 so no fixed-depth invariant; explicit counterexample w=yx shows F not universally root-preserving. All-k lemma open.
- **a3t_22a0fb4116 (PROVED finite):** exact relators x²,y²,z²,(xy)²,(xz)⁴,(yz)³,(xyz)⁶,(xyxz)³ verified by section-word BFS; presentation order48 (C2×S4); level4 quotient order48 sandwiches |G|=48. Valid.
- **a3t_d50e0cd179 (PROVED infinite solvable length3):** x=(1,1,1)ρ, y=(y,y,1)τ; N=<y²,(xy)²>^G has 6-element commuting conjugation orbit so abelian; N=St(1), G/N≅S3; level2 derived series [24,12,4,1]. Infiniteness: y² sections (z,y,y), ord_n(y²)≥ord_{n-1}(y), ord_n(y)=2ord_n(y²) (root transposition) ⇒ ord_n(y)≥2^n. Valid.
- **a3_cafed8347d (COMPT/GOAL):** exact A²=B²=C²=(BC)²=1 ⇒ quotient of VF F=C2*(C2×C2); orders 2,8,64,128,512,1024,2048,4096 (2^{n+4} n5..8), ell 1,2,2,3,3,3 n≤6; injectivity/VF vs solvable vs proper open; quotient of VF not necessarily VF.
- **binary candidates (COMPT):** a3_b6433869c4 and a3_cc0577ec6c ell 1,2,2,3,3,4 n≤6 (1+floor(n/2)), orders 2^25,2^26 at n6; D'-NF-compatible finite window only.
- **CSP lower bounds (PROVED finite quotient):** Grigorchuk St(3) not≤K' (|K4'|16<32=|π4St3|) ⇒ r≥4; GS3 St(2) not≤G'' (3<81) ⇒ r≥3; FG St(2) not≤G'' (81<729) ⇒ r≥3. No positive r found.
- **Basilica (COMPT/GOAL):** RA34 blocks St(r)≤H≤B'; finite ell 1,2,2,3,4,4,5,6 n≤8 matches ell_{n+3}=ell_n+2 n≤5; WB-R candidate unproved.


## 2026-12-17 Route B10 integration (audited)
Files: `docs/agent_routeB10_report.md`, `scripts/routeB10_*.py`, `output/routeB10_*.json`.
- **RB48 (PROVED sandwich / CONDITIONAL):** corrected composite fiber sandwich `N_{D-1,D-2}≤N_{D,D-2}≤N_{D,D-1}N_{D-1,D-2}` valid; explicit refutation of B9 min claim: alt D3 j1 R10 `(N_{2,1},N_{3,1},N_{3,2})=(1452,2053,32)`, 2053>min32 and within product 46464. Section recursion reduces `[X,W]=1` all D to five-point token schedule TI; token words freely reduce and five trajectories match D4..30; exact permutation commutation D≤6, ord(X)=3^D; TI unproved. `<X,W>` gives Ω(R²) centralizer lower direction; finite-rank/subexp vs explosion open.
- **RB49 (PROVED sandwich / COMPT):** immediate two-level fibers D3 `5,27,216,1452`; D4 alt `2,5,11,32` fixed `1,2,2,5`; lamplighter Qn→Q_{n-2} N≤8, immediate Qn→Q_{n-1} N=2; subexp open.
- **RB50 (PROVED bookkeeping / COMPT):** exact shell recurrence `Δf_D=Δf_{D-1}+E_lift+M1+M2`, E_lift=M3-Δf_{D-1}≥0; target shells 2D→2D+2: D2 39=0+0+39+0; D3 739=100+284+129+226; D4 5558=3644+706+0+1208; S_D=39,639,1914 ratios 2.44,3.67,1.73; W4 U=37674 survival .2824 M2 refinement .08147. Positive-density cumulative bound open.
- **Audit:** RB48.1 proof valid via ball surjectivity; RB50 recurrence exact under M1/M2/M3 disjoint definitions; W4 partition caveat invariants as before; no gate closed.


## 2026-12-17 Route A12 integration (audited)
Files: `docs/agent_routeA12_report.md`, `scripts/routeA12_followup.py`, `output/routeA12_followup.json`.
- **a2t_a15 (COMPT/GOAL):** SLP period to k16 (k24 exploratory); depth-2 collision words xxyyxy/yxyyxx same depth-2 portrait but different F-image portraits, so no fixed-depth portrait invariant; all-k open.
- **a3_cafed (PROVED quotient/COMPT search):** 228 reduced F normal-form words length≤8 evaluated in level-8 quotient order4096, zero trivial hits (valid short-relator exclusion); injectivity/VF vs solvable quotient open.
- **CSP (PROVED arithmetic/COMPT):** GS3 L4 |G4''|=3^13 > |π4 St3|=3^12; FG L4 3^22 > 3^18; order allows containment, direct pc tests timed out (15s) no verdict; Grigorchuk r4 not computed. Known exclusions r≥4/3/3.
- **Basilica (COMPT):** exact derived series n≤6, |B_n^{ab}|=2^n n1..6, ell 1,2,2,3,4,4 and 5,6 at n7,8; WB-R open.
- **Audit:** no proof claims beyond finite checks; depth-2 collision valid obstruction to naive finite portrait; order comparisons not containments.

## 2026-12-17 Route C8 integration (audited; one proof patch + collision correction)
Files: `docs/agent_routeC8_report.md`, `scripts/routeC8_*.py`, `output/routeC8_*.json`.
- **C8-1/C8-1a (PROVED):** `|B_R(G_n)|≤|B_R(G)|`; subexp word growth excludes critical-depth exponential ball growth; subexp growth + positive level entropy forces unbounded diam(G_n)/a^n. Grigorchuk obstruction conditional on standard literature facts (intermediate growth, positive level entropy); not an exp-growth counterexample. Valid.
- **C8-2 (PROVED):** H1⇒H2⇒H3, H4⇒H3 saturation-avoiding hierarchy; bounded level gap caveat for geometric radii; diameter constant necessary C≥γ/β.
- **C8-3/C8-4 (PROVED with proof patch):** abelian p-layer rank m exponent p^e, Q/N abelian: H abelian gen r0, h order divides p^{ceil log_p m+e-1}≤m p^e, o_N≤(m p^e)^{r0}, F_N,M_Q≤o_N. **Audit patch:** report's `f=pB` step false for non-elementary abelian N (N=Z/p⊕Z/p² counterexample); theorem valid because f^k(N)⊆p^k N and v_p(binomial)+k≥e. Bounded class c: o_N≤(m p^e)^{B(r0,c)} valid.
- **C8-5/C8-6 (PROVED + certificate):** nonabelian N bounds M_N≤|N'|, M_Q≤o_N|N'|, M_Q≤H_V|N'|; wreath W_m=C_p wr C_{p^e}, Q_m=W_m×C_p 3-generated has o_N=F_N=1 yet M_N=M_Q=p^{m-1}. Abstract finite-group obstruction, not finite-state tower.
- **C8-7/C8-8 (PROVED / CONDITIONAL):** c_N(L_R)≥|L_R|/(|N'|H_V), M_Q≤|N'|H_V; critical depth N=Q' gives H_V≤|Q^{ab}|≤L_a^{nr0}≤poly(R); H3/H4 + log|G_n''|=o(R) ⇒ SD/T. Second-derived hypothesis open; small ratios .04-.24 not decaying.
- **Collision correction (PROVED audit):** C6-2/C7 reversed chain `c_N≥|L|/M_Q≥|L|²/Σ` false (basilica L4 |L|=256,M_Q=64,|L|/M_Q=4<6.288=|L|²/Σ); correct chain c_N≥|L|²/Σ≥|L|/M_Q≥|L|/(|N'|H_V). Logged in corrections ledger. No C gate closed.


## 2026-12-17 Route B11 integration (audited)
Files: `docs/agent_routeB11_report.md`, `scripts/routeB11_*.py`, `output/routeB11_*.json`.
- **RB51 (PROVED):** parity section induction proves `[X_D,W_D]=1` for all D≥1. Five suffix-preimage families base D3 `(1,1),(3,0),(3,1),(4,1),(4,5)`; append coordinate at local degree m=D+3: if m even append 1 to all; if m odd append `(1,m-1,0,m-1,0)` to families 0..4 respectively. Substitution into alt_gens(m) shows exact suffix preimages, two triggers per family, free token cancellation; verified D3..100; TI upgraded PROVED. Valid induction; no bounded-radius assumption.
- **RB52 (COMPT/GOAL):** exact W2 centralizer counts R0..12 `1,3,5,7,9,9,9,9,9,9,11,17,27`; `<X,W>` order27 covers19/27 at R12; V length11 commutes X in W3..6 but [W,V]≠1 in W2; `<X,W,V>` order6480 covers25/27; two length12 universal commuters remain. Successive directions lengths10,11,12; growth interpretation partition-count heuristic unless commuting/finite-rank; free/exponential centralizer remains GOAL.
- **RB53 (PROVED clarification/COMPT/GOAL):** for fixed R≥3, `Δf_D(R)=Σ_{m=2}^D S_m(R)` since W1=A5 class-saturated; B10 target rows at R0=4,6,8 so S=39,639,1914 are not one cumulative sum; diagonal B-G1 needs two-parameter F(D,R) control RB53.2. No finite-state exponential shell counterexample found.
- **Audit:** RB51 rule coordinates consistent with m=D+3; script verifies; theorem accepted PROVED. RB52 finite exact; growth interpretation labeled GOAL. RB53 identity valid fixed R; no closure.


## 2026-12-17 Route B12 integration (audited)
Files: `docs/agent_routeB12_report.md`, `scripts/routeB12_*.py`, `output/routeB12_*.json`.
- **RB54 (PROVED/COMPT):** explicit depth families for V length11 and Z length12; section induction proves `[X_D,V_D]=[X_D,Z_D]=1` all D≥1; verified D≤100 and exact W1..6; base D1 V=Z=X² in A5. W2 `<X,W,V,Z>` order32400 covers all 27 R12 X-commuters; Z and Z^{-1} are the two outsiders from `<X,W,V>`; [W,V]≠1 W2. Successive directions lengths10,11,12; growth open.
- **RB55 (PROVED/COMPT):** free deficit δ_m(R)=|B_R(F2)|-|B_R(W_m)|≥0; RB23.8 fiber bound `N_{m,m-1}^{glob}≤|B_R(W_m)|-|B_R(W_{m-1})|+1=δ_{m-1}-δ_m+1` valid; if deficit diff e^{o(R)} immediate fibers subexp, composite conditional via RB48.1. R10 alt W3→W2 δtop136 δquot35956 upper35821 actual32; W4→W3 1/1; fixed 2745/5 and1/1. No uniform deficit bound.
- **RB56:** restatement fixed-radius cumulative identity, different-radii warning; no new bound.
- **Audit:** RB54 rules consistent with local degrees; machine D≤100 audit of symbolic induction; RB55 bound is elementary maximal-fiber inequality (valid); no B gate closed.


## 2026-12-17 Route A13 integration (audited)
Files: `docs/agent_routeA13_report.md`, `scripts/routeA13_followup.py`, `output/routeA13_followup.json`.
- **A13 parity law (PROVED):** scanning word w, the three first-level section paths see each state's 3 section inputs bijectively, so Σ_a #y(Sec_a(w)) ≡ #x(w) (mod2). For even-length w_k: #y(w_{k+1})≡#y(w_k)+Q_fixed(w_k) mod2; Q_fixed computed 0 for k≥1 (table k≤6); proving it all-k would finish RA37. Depth-2 collision and local position type 23 types/11 conflicts block finite closure. All-k open.
- **a3_cafed (COMPT search):** length≤10 reduced F-words 605 candidates, 0 hits in level8 quotient (order4096); no short relator, injectivity open.
- **CSP (COMPT partial):** GS3 r=3 level4 containment `π4(St3)≤G4''` true (orders 3^12 vs3^13), necessary finite-quotient only, not infinite CSP. FG r=3 (orders3^18 vs3^22) pc test timed out at 8s; Grigorchuk r=4 level5 not computed. Exclusions r≥4/3/3 remain.
- **Basilica:** finite data restated; WB-R open.
- **Audit:** parity argument valid; GS3 finite quotient sandwiched not infinite; zero short relator hits support not prove injectivity.


## 2026-12-17 Route C9 integration (audited)
Files: `docs/agent_routeC9_report.md`, `scripts/routeC9_*.py`, `output/routeC9_*.json`.
- **C9-1 (PROVED):** subexp growth gives uniform exp(o(R)) level balls; positive level entropy makes H2 fail; H3/H4 fail universally for subexp growth. Grigorchuk application conditional literature.
- **C9-2 (CONDITIONAL NF-n / COMPT):** 2-state binary lamplighter (exponential word growth) has |Q_n'|=2^{n-1} under NF-n and |Q_n|≤2^{3n}; for R≥2^n, log|B_R(Q_n)|/R≤3n log2/2^n→0; H3/H4 fail at critical depth. Exact orders n2..8 log2 3,5,6,8,9,10,11; zero critical level entropy, so H2 for exp-growth finite-state groups remains open. Hybrid Hcrit OR Hsuper sufficient criterion stated GOAL.
- **C9-3 (PROVED abstract / CONDITIONAL):** just infinite G with G''≠1 ⇒ [G:G'']<∞ and |G_n''|≥|G_n|/[G:G'']; with positive level entropy log|G_n''|≥γ a^n-log[G:G''] so log|G_n''|≠o(R) at critical radius. Refutes C8-8 second-derived route for just-infinite branch towers (Grigorchuk/GS3 conditional literature). Exact level5 data: grig |G5|2^22, |G5''|2^15, index2^7; ratios rising .125,.313,.469; a2t ratio .470; basilica level5 missing.
- **C9-4 (PROVED / COMPT):** ball-local V=N/N' coset occupancy: M_Q≤H_V m_V; c_N≥orb_Q(π(L_R))≥ceil(r_V/H_V)≥|L_R|/(H_V m_V); improves global chief. grig012 L4 chief 1.49→1.77, orbit 8 vs exact17; small rows exact; no asymptotic claim.
- **C9-5 (PROVED correction):** C8-3/C8-4 supercritical polynomial claim for m,e=O(n) false when e=Θ(n); correct condition r0(log m+e log p)=o(R) (e=o(n) for m=O(n)); critical depth n=O(log R) fine; raw bounds unchanged.
- **Audit:** C9-1/3/4 deductions valid; lamplighter depends NF-n conditional; C9-5 correction logged. No C gate closed.


## 2026-12-17 Route D7 integration (audited)
Files: `docs/agent_routeD7_report.md`, `scripts/routeD7_audit.py`, `output/routeD7_audit.json`.
- **D7-1 (PROVED obstruction):** bounded automaton section/cycle-product budgets ≤KR; free decoration multiplicity not realizable under type-poorness; direct D-C needs explicit realizable exponential new-type family. Conditional via D3-5: GS3 (and Hanoi if K finite index) reduces to realizable type variety in branching subgroup balls; open.
- **D7-2 (COMPT):** Basilica B_n' minimal generator numbers 1,3,3,3; abelian invariants [2],[2,2,2],[2,2,4],[4,4,4] at n2..5; no finite-generation obstruction at these levels; B' infinite index/distortion localization remains obstruction.
- **D7-3 (PROVED reduction):** remaining D-A' counterexample must have finite G/G', non-solvable K=St(m) with all K^{(i)} nontrivial finite index, diagonal subdirect trivial coordinate kernels; if some K^{(i)}=1 then virtually solvable; no example found.
- **D7-4 (COMPT):** orbit counts levels1-5 a2t_0a03 1,2,4,8,16; a2t_a15 1,2,4,9,20; LT a2t_78170470ab 1,1,1,1,1; persistent spine size3; level4 new types R≤8 cumulative 10/20/11 finite window.
- **D7-5 (COMPT/CONDITIONAL):** A12/A13 depth/local-state obstructions; a2t_a15 all-k reduces to Q_fixed=0; D6-D open.
- **Audit:** finite computations exact; D7-1 methodological/negative; no D gate closed.


## 2026-12-17 Route A14 integration (audited)
Files: `docs/agent_routeA14_report.md`, `scripts/routeA14_followup.py`, `output/routeA14_followup.json`.
- **a3_cafed (PROVED non-injectivity):** length≤12 reduced F-word search 1592 candidates, 4 level8 hits; exact section-word BFS certifies all four identities in infinite G: (ABC)^4, BABCABCABCAC, CABCABCABCAB, BCABCABCABCA. So F=C2*(C2xC2) does not inject; G proper quotient of P=<A,B,C|A²,B²,C²,(BC)²,(ABC)^4>. P infinite (maps onto D∞ via A→t,B=C→s; (ABC)^4→t^4=1). G infinite/solvable/VF open; longer relators unknown.
- **a2t_a15 (PROVED reduction/COMPT):** fixed-section parity `Q_fixed(w)≡#y(w)+#{j:r_j(f)=2} mod2`, 3-state suffix automaton; computed Q_fixed=0 k≤7 and match direct sections; no closure under return recursion; all-k open.
- **CSP (COMPT):** GS3 r=3 level4 containment true only; FG/Grig timed out; no change.
- **Basilica (COMPT):** e_n=log2|B_n'| 1,3,8,18,39 n2..6; excess e_n-2e_{n-1}=1,2,2,3 matches ceil((n-1)/2); WB-R open.
- **Audit:** exact section-word BFS certifies relators; P infinite does not imply G infinite; Q_fixed finite k; no overclaim.


## 2026-12-17 Agent G1k integration (audited)
Files: `docs/agent_g1k_report.md`, `scripts/g1k_*.py`, `output/g1k_*.json`.
- **G1k-A/B/C (PROVED):** odd-m two-orbit decorated D_m diagonal action with supports T: t_i=|T∩O_i|, g=gcd(m,t0,t1), d=m/g, O=g d². Orbit-wise sums Φ_{2,i}:G3→Z/O plus chi: Psi=(Φ_{2,1},Φ_{2,2},chi); (t0,t1) order d². For d≥3, 18 words R^j,SR^j j=-4..4 in B5 have distinct images (d²≥9 and chi), E_cl≥18. For d=1 T union of full orbits, G3≅D_m×C_m and 17 explicit words length≤5 have distinct (D_m root class, exp_R-exp_r mod m) pairs for all odd m≥5 (symbolic collision check + m≤201). All nonempty-T odd two-orbit decorated cases closed E_cl≥17; T=empty twin finite/stage fail. Verified 41,528 parameter pairs.
- **G1k-D/E (PROVED):** odd D_m transitive actions are natural or regular D_e (subgroups). Regular D_m on D_m with T=<r> or reflected coset: x^m=1,y²=1,c=yxyx central order m; normal forms x^a y^e c^b; invariant n=a+2b; 17-word witness E_cl≥17 all odd m≥5; combinatorial counts match exact E_cl m5..17 `20,35,47,55,59,63,65`.
- **Screens (COMPT/GOAL):** level4 stabilization low bit-constant tables (d4 18 lows order64/128; d5 6 lows order160); pair-index-constant exhaustive families d4 162 (136 high,26 low ratio1.032), d5 486 (437 high,49 low ratio≤1.187); random both-state; regular m15/17 E_cl63/65; no high-ratio low-pair table. Uniform monomial all-table and arbitrary regular T/generating pairs remain GOAL.
- **Audit:** orbit-sum additivity valid (root perm preserves each orbit); order (t0,t1)=d² valid; 18-word distinctness valid; G1k-B/G1k-E symbolic witnesses verified computationally; action classification elementary. No overclaim.


## 2026-12-17 Route A15 integration (audited)
Files: `docs/agent_routeA15_report.md`, `scripts/routeA15_followup.py`, `output/routeA15_followup.json`.
- **a3_cafed P structure (PROVED):** with h=BC, P=<A,B,C|A²,B²,C²,(BC)²,(ABC)^4> ≅ D8 *_C2 (C2×C2), where D8=<A,h|A²=h²=(Ah)^4=1>, C2²=<B,h|B²=h²=[B,h]=1> amalgamated over <h>. Both finite => P virtually free; Euler char 1/8+1/4-1/2=-1/8; non-solvable. Valid presentation equivalence (C=Bh,[B,h]=1).
- **G strict quotient of P (PROVED):** reduced-P word search syllable≤8 (400 candidates) at level8 found two length20 hits `(ABCAB)^4` and conjugate `(BABCA)^4`, both exact infinite-group identities by section-word BFS (31 states). `(ABCAB)=A h A B` is reduced nonempty alternating cosets in P => nontrivial in P, trivial in G. Hence G not F, not P. Levels7/8 orders 2048/4096 ell=3; ell sequence 1,2,2,3,3,3,3,3 through n=8; infinite solvable length3 candidate, all-n open.
- **a2t_a15/CSP/Basilica:** unchanged; Q_fixed k≤7; GS3 level4 finite test only; WB-R open.
- **Audit:** amalgam/Euler char valid; BFS certificates verify relator; search limits noted; no all-n claim.


## 2026-12-17 Route D8 integration (audited)
Files: `docs/agent_routeD8_report.md`, `scripts/routeD8_*.py`, `output/routeD8_*.json`.
- **D8-1 (COMPT):** faithful level6 sphere windows R≤8: GS3 ball1021 new types `2,1,0,3,0,4,0,8` cum18; Hanoi3 ball766 new `1,1,1,1,1,3,2,2` cum12; finite radius, no realizable family.
- **D8-2 (COMPT):** Basilica B_n' greedy 3-gen metrics: level3 max D/B .50 median .333; level4 max1.25 median.400; weak finite distortion evidence only; B/B'≅Z² infinite index localization remains open.
- **D8-3 (COMPT):** 29 transitive non-metabelian sweep fingerprints level abelianization; no decision on infinite abelianization/just-infiniteness; no D-A' counterexample.
- **D8-4 (COMPT):** aggregate period-2 parity profile a2t_a15 k≤6: root alternates (0,2,1)/(2,1,0); y parity1; C=[1,1,0],Q=[0,0,1] even k≥2; C=[0,1,1],Q=[1,0,0] odd; C_fixed=1 => Q_fixed=0 via A14 formula. Global candidate invariant; all-k period proof GOAL.
- **D8-5:** conditional D6-D consequences; D6-D open.
- **Audit:** finite computations only; D8-2 distortion evidence weak; no D gate closed.


## 2026-12-17 Route A16 integration (audited)
Files: `docs/agent_routeA16_report.md`, `scripts/routeA16_followup.py`, `output/routeA16_followup.json`.
- **a3_cafed (COMPT/GOAL):** reduced-P search syllable≤10 (1210 candidates) in level8 quotient gives only same two length20 hits; zero new relators. P2=<P,(ABCAB)^4> GAP Size timed out (no verdict). Level orders through n8, ell=3; inf/solvability open.
- **a2t_a15 (COMPT):** Q_fixed exact formula k≤7; explicit transducer hierarchy D(w) 3 states → composite 9 →27→∞, no fixed finite closure under return recursion.
- **CSP/Basilica:** unchanged.
- **Audit:** finite search limits; timeout no verdict; no new proof beyond prior; no overclaim.


## 2026-12-17 Route C10 integration (audited)
Files: `docs/agent_routeC10_report.md`, `scripts/routeC10_*.py`, `output/routeC10_*.json`.
- **C10-1 (PROVED):** coordinate product alphabet a1a2 log|G_n|/a^n=O((max/(a1a2))^n)→0; interleaved density pmax<1 ratio O(a^{-(1-pmax)n})→0; entropy dilution blocks naive H2 obstructions.
- **C10-2 (PROVED/CONDITIONAL):** β>0, level projection injective on B_{Ca^n}(G), log|G_n|/a^n=βC+o(1) ⇒ |B_{Ca^n}(G_n)|≥e^{(β-o(1))Ca^n}, H2-o fraction e^{-o(a^n)}, hence H3. Matched-entropy condition strong; no example verified.
- **C10-3 (PROVED/COMPT):** inner defects M_N(R)≤|B_{2R}(Q)∩N'|, M_Q(R)≤o_N|B_{2R}∩N'|, c_N≥|L_R|/(o_N|B_{2R}∩N'|); valid via z↦z x^{-1} injection; small-level checks tight (grig L4 R4 M_N=1=|B8∩N'|), degenerates when 2R saturates N'. Wreath root-fixing lift barrier under standard all-states-generate convention; distinguished-subset model only explanatory, finite-state realization open.
- **Next-level (COMPT):** Basilica L5 |G|=2^23, |G'|=2^18, |G''|=2^12 ratio .375 (0,.25,.375 n3..5), index 2^11; all-n open. a2t level4 ORDERCAP.
- **Audit:** all inequalities valid; no H gate closed.


## 2026-12-17 Route B13 integration (audited)
Files: `docs/agent_routeB13_report.md`, `scripts/routeB13_*.py`, `output/routeB13_*.json`.
- **RB57 (PROVED finite/GAP):** exact W2 (degree30): |W2|=362,797,056,000,000; |C_{W2}(X)|=3,499,200=2^6*3^7*5^2; |C'|=129,600; abelianization [3,9] order27; exponent180; non-solvable/non-nilpotent; min gens2. `<X,W,V,Z>` order32,400 index108; covers all 27 R12 commuters, so extra centralizer elements require length>12. Growth subexp vs exponential open.
- **RB58 (PROVED/COMPT):** δ_D(R)=|B_R(F2)|-|B_R(W_D)| nonincreasing in D by surjective ball projections; stabilizes at D_δ(R). For D≥D_δ+1, all N_{D,j}=1 for D_δ≤j<D; observed D_δ=3 for R4,6,8,10 (using W5/W6 injectivity flags). If D_δ(R)=o(R) then moving point fibers =1. Consecutive drop bound N_{m,m-1}≤δ_{m-1}-δ_m+1; R10 deficits 118037,35956,136,136,136,136 drops 82081,35820,0,0,0; uniform moving drop open.
- **RB59 (PROVED/COMPT/GOAL):** f_{W_D}(R) nondecreasing in D bounded by c_R(F2), fixed-R stabilization D_f(R); R8 155<913<1107<1387; R10 312<4557<6665<9519 (not stabilized by D4). Fixed-R stabilization does not imply diagonal shell bound.
- **Audit:** GAP values exact finite; index108 arithmetic valid; deficit monotonicity and drop bound valid; no B gate closed.


## 2026-12-17 Route D9 integration (audited)
Files: `docs/agent_routeD9_report.md`, `scripts/routeD9_audit.py`, `output/routeD9_audit.json`.
- **D9-1 (COMPT):** explicit level6 new-type witnesses GS3 (18; R8 words listed), Hanoi3 (12); no exponential family.
- **D9-2 (COMPT):** fixed Basilica conjugates `[a,b], a[a,b]a^{-1}, b[a,b]b^{-1}` fail to generate B_n' levels3-5 (orders4 vs8, 32 vs256, 1024 vs262144); finite generation/localization open.
- **D9-3 (PROVED abstract):** infinite f.g. residually finite G acts faithfully level-transitively on coset tree of descending normal finite-index chain with trivial intersection; any x in non-root rigid stabilizer fixes vertex outside subtree at all deeper levels ⇒ h^{-1}xh∈N_m all m ⇒ x=1. SL(3,Z) (residually finite, finite abelianization, non-solvable, not VF) yields abstract D-A' counterexample if finite-state/self-similar/fixed-alphabet dropped; coset tree varying degree; finite-state D-A' open. Logged domain correction.
- **D9-4/D9-5 (COMPT):** a2t_a15 words length≤7 transposition root odd y-parity: Q_fixed counts (1,0)=63,(1,1)=64; Q_fixed=0 not generic. Aggregate period-2 parity k≤7; all-k/D6-D open.
- **Audit:** D9-3 proof valid; coset-tree caveat correctly stated; finite computations exact; no finite-state D gate closed.


## 2026-12-17 Route C11 integration (audited)
Files: `docs/agent_routeC11_report.md`, `scripts/routeC11_*.py`, `output/routeC11_*.json`.
- **C11-1 (PROVED/CONDITIONAL):** fiber-bound criterion: R=C a^n, log|G_n|/a^n≤βC+o(1), log|B_{2R}(G)∩St_G(n)|=o(a^n) ⇒ |B_{C a^n}(G_n)|≥e^{(βC-o(1))a^n}; H2-o and H3 rate β; entropy matching forced. Strictly weaker than C10-2; no tower verified; Basilica short kernel words violate injectivity under C5 pattern; GS3 n3 6/27<1.
- **C11-2 (PROVED):** finite solvable Q, N=Q' nonabelian ⇒ o_N>1. Proof via N=N'Z(N), solvable perfect quotient trivial. Applies to p-group level quotients and W_n(a) a≤4. C8-6 wreath Q=N×C_p has Q'=N'=B0 abelian (non-derived N), so not a Route C derived-layer obstruction. Small branch o_N: 16,8,8,9,4.
- **C11-3 (PROVED deduction/CONDITIONAL):** assume Basilica weak branch ψ(G'∩St1)⊇G'×G'; then ψ(G'')⊇G''×G'', |G_n''|≥|G_{n-1}''|²; |G4''|=16 ⇒ log2|G_n''|≥2^{n-2}, ratio≥1/4 for n≥4; log|G_n''|=Ω(2^n), so C8-8 second-derived chief route unavailable all-n for Basilica too. Data n5 |G''|4096>256.
- **Audit:** C11-1 fiber bound valid; C11-2 proof valid; C11-3 induction valid conditional weak-branch literature; no C gate closed.


## 2026-12-17 Route D10 integration (audited)
Files: `docs/agent_routeD10_report.md`, `scripts/routeD10_audit.py`, `output/routeD10_audit.json`.
- **D10-1/D10-2 (COMPT/GOAL):** a3_cafed8347d detailed finite-state D-A' candidate: 3-state binary, level-transitive L2-6, orders 2,8,64,128,512,1024,2048,4096, abelianization rank3, ell=3 n≤8, finite-level outside-block rigid kernels 2,4,1,2,1 non-monotone; proper quotient of P; status open. Abstract coset tree restated.
- **D10-3:** GS3/Hanoi witnesses no exponential family; Basilica obstruction unchanged.
- **D10-4 (COMPT):** aggregate parity profile P not closed under return map F: length≤5 31 words/21 profiles/6 conflicts; length≤6 63/24/14; explicit conflict maps same profile to two different C vectors. No finite F2 recursion on P.
- **D10-5:** Q_fixed balanced recap; D6-D open.
- **Audit:** finite computations exact; profile conflict valid obstruction to P-only recurrence; no D gate closed.


## 2026-12-17 Route B14 integration (audited)
Files: `docs/agent_routeB14_report.md`, `scripts/routeB14_*.py`, `output/routeB14_*.json`.
- **RB60 (COMPT/CONDITIONAL):** exhaustive length13 reduced word DFS W2 (2,125,764 words): 804 commuter instances, 49 distinct perms, 4 words outside `<X,W,V,Z>` (u1..u4 two inverse pairs); direct commute W1..6, section token schedules stabilize D6..40 conditional all-D. GAP subgroup indices in C: `<X,W,V,Z>` 108, +u1 18, +all four 3; missing index3 requires length≥14. Growth open.
- **RB61 (PROVED/COMPT):** kernel girth equivalence `|B_R(W_D)|>|B_R(W_{D-1})| ⇔ g_D≤2R`; deficit drop iff g_D≤2R; D_δ(R)=last D with g_D≤2R. Exact g2∈{3,4}, g3∈{5,6}, g4,g5,g6>20. Superlinear g_D would give D_δ(R)=o(R) and moving point fibers 1.
- **RB62 (CONDITIONAL/GOAL):** fixed-R class stabilization depth D_f(R); if D_f(R)=o(R) along even radii, f_{W_D}(2D)=c_{2D}, f(2D+2)=c_{2D+2}, RB34 free shell ratio >1 proves diagonal RB53.2; data D_f(8),D_f(10)>4.
- **Audit:** RB61.2 bidirectional counting valid; kernel-girth intervals valid; RB60 exact DFS/GAP; RB62 conditional valid; no B gate closed.


## 2026-12-17 Agent G1l integration (audited)
Files: `docs/agent_g1l_report.md`, `scripts/g1l_*.py`, `output/g1l_*.json`.
- **Even two-orbit closure (PROVED):** even m≥4 decorated D_m: d≥3 orbit sums Φ_{2,1},Φ_{2,2} + chi_s (R→0,S→1) with (t0,t1) order d²≥9 give E_cl≥18 (verified 39,440 pairs); d=2 has at least one t_i=m/2 and projects to single-orbit even d=2 closed by G1i ≥17; even d=1 m≥6 exp_x mod m hom + pair invariant W17/W18 gives ≥17 (m4 E_cl10, B8=16, beta.347, ratio1 outside window). Exact m4/6/8 d2 E_cl38/45/52; d1 pair counts10/18/28/40 match. All even m≥4 nonempty-T two-orbit closed.
- **G1l-A/B (PROVED):** orbit restriction π_j:G3(A)→G3(O_j) surjective with π_j(B8)=B8; class injection E_cl(A)≥E_cl(O_j). Multi-orbit standard dihedral decorated: partial natural orbit projects to closed single-orbit; full/empty union uses central pair invariant W17/W18; regular Rsub/coset closed; all-empty twin/stage fail.
- **Regular scope (PROVED partial/COMPT):** Phi_2+chi gives E_cl≥18 when ord_{Z/O}(t0+t1)=d²/gcd(d²,a+b)≥9; exceptions force d<18 and are d∈{1,2,3,4,5,6,7,8,12}. Regular d=1 Rsub/sRcoset closed odd m≥5/even m≥6 (m4 E_cl14 stage fail). Exact even rows m4/6/8 Rsub14,27,41; mixed38,45,52. Exceptional splits/general generating pairs open.
- **Monomial adversarial (COMPT/GOAL):** 220 tables/d; no high-ratio low-pair table; uniform all-table GOAL.
- **Audit:** even orbit sums/chi_s valid; d2/d1 reasoning valid; projection lemma requires orbit-preserving, stated; regular exception bound d<18 valid. No overclaim.


## 2026-12-17 Route A17 integration (audited)
Files: `docs/agent_routeA17_report.md`, `scripts/routeA17_followup.py`, `output/routeA17_followup.json`.
- **a3_cafed (COMPT/GOAL):** reduced-P search syllable≤12 (3640 candidates) same two length20 hits, zero new. Level9 exact |G9|=16384=2^14, derived series [16384,2048,64,1] ell3; orders log2 1,3,6,7,9,10,11,12,14 (jump+2 at n9 breaks 2^{n+4}); ell=3 through n9 finite evidence. G=P2 not proved; P2 order timeout.
- **a2t_a15 (COMPT):** aggregate parity profile period-2 for k≤10, Q_fixed=0 k1..10; no all-k proof.
- **CSP/Basilica:** unchanged.
- **Audit:** finite search/level9 only; no overclaim.


## 2026-12-17 Route A18 integration (audited)
Files: `docs/agent_routeA18_report.md`, `scripts/routeA18_followup.py`, `output/routeA18_followup.json`.
- **a3_cafed (COMPT/GOAL):** exact levels10/11 orders 32768=2^15, 65536=2^16; derived [32768,4096,128,1], [65536,8192,256,1], ell3 through n11; log2 orders 1,3,6,7,9,10,11,12,14,15,16. Reduced-P search syllable≤13 (6556 candidates): same two length20 hits, zero new. G=P2/solvable/infinite open.
- **a2t_a15 (COMPT):** richer descriptor D(w)+sections tested length≤6: 55 types, 1 residual conflict; no finite fixed descriptor closes. Parity k≤10.
- **CSP/Basilica:** unchanged.
- **Audit:** finite GAP/search only; no overclaim.


## 2026-12-17 Route C12 integration (audited)
Files: `docs/agent_routeC12_report.md`, `scripts/routeC12_*.py`, `output/routeC12_*.json`.
- **C12-1 (PROVED/COMPT):** lower-central stratification: N=gamma_2(Q), x∈gamma_j ⇒ [x,N]⊆gamma_{j+2}; N-classes in strata S_j=gamma_j\gamma_{j+1} size ≤B_j=min(|N'|,|gamma_{j+2}|); d_N(L_R)≥Σ|L_R∩S_j|/B_j; c_N≥d_N/o_N; at critical depth o_N polynomial. Small-level improvements grig L4 R16 d_N 20.09 vs global11.94 (exact47), c 2.51 vs1.49; basilica 23 vs16 (exact40); gs3 86 vs81; a2t no improvement (stable). Exponential stratum mass open.
- **C12-2 (PROVED/CONDITIONAL):** Col=Σ f_y²; if log Col≤log|B_R(G)|+o(a^n) and log|G_n|/a^n≤βC+o(1), Cauchy gives |B_R(G_n)|≥|B_R|²/Col≥e^{(βC-o)a^n}, H2-o/H3. Weaker than C11-1; untested.
- **C12-3 (PROVED/COMPT):** odd p, m=p^e, W=C_p wr C_m, α(v,k)=(-Rv,-k); Q=W⋊_αC2 finite solvable 3-gen, Q'=W nonabelian, o_W=2, max inner class p^{m-1}. Sharp C11-2 optimal constant; abstract not finite-state (order has factor2). Certificate p3,m3 |Q|162 o2 max9.
- **C12-4 (PROVED):** Basilica weak branch from Mealy recursion: exact section identities c=(bab^{-1},a^{-1}), [a²,b]=(1,c^{-1}), a^{-1}[a²,b]a=(c^{-1},1), a^{-1}ca=(a^{-1},a), a²=(b,b), b=(1,a); gives G'×G'⊆ψ(G'∩St1); C11-3 unconditional |G_n''|≥|G_{n-1}''|², log2≥2^{n-2}, ratio≥1/4 n≥4.
- **Audit:** C12-1 stratum argument valid; C12-2 Cauchy valid; C12-3 automorphism/outer/class proof valid; C12-4 free-word section identities verified; unconditional weak branch accepted.


## 2026-12-17 Route B15 integration (audited)
Files: `docs/agent_routeB15_report.md`, `scripts/routeB15_*.py`, `output/routeB15_*.json`.
- **RB63 (COMPT):** exhaustive R14 DFS W2 (4*3^13=6,377,292 words): 1676 commuter instances,119 distinct perms; adding all to G13 order1,166,400 no increase, index3 persists in C order3,499,200; missing coset length≥15. R13 all-D conditional on stability D≤40.
- **RB64 (PROVED/COMPT):** relator girth sandwich R_def(G)≤r(G)≤2R_def(G) valid; kernel girth g_D≥r(W_{D-1}) valid; exact R_def W1..W6 =2,3,9,9,9,9 ⇒ r intervals [2,4],[3,6],[9,18] for W1,W2,W3-6; fixed d5 g3∈(8,10], g4>20. Superlinear relator/kernel girth route to D_δ=o(R) open.
- **RB65 (CONDITIONAL/GOAL):** restates RB62; data D_f(8),D_f(10)>4; no new shell counterexample.
- **Audit:** RB64 inequalities valid; R14 census exact; no B gate closed.


## 2026-12-17 Route B16 integration (audited)
Files: `docs/agent_routeB16_report.md`, `scripts/routeB16_*.py`, `output/routeB16_*.json`.
- **RB66 (PROVED/COMPT):** explicit periodic special-point rule families A,B,C,D for the four R13 commuters; substitution in alt_gens(j+4), triggers, free token cancellation; verified D4..100; base W1; induction proves `[X_D,u_i]=1` all D≥1. Light R15 one-letter extension probe: 185 commuters all inside index-3 subgroup; non-exhaustive.
- **RB67 (PROVED):** girth chain `R_def(W_{D-1})≤r(W_{D-1})≤g_D≤2R_D^inc`; intervals; no asymptotic.
- **RB68:** restatement.
- **Audit:** periodic rules valid; R15 probe explicitly subset; no B gate closed.


## 2026-12-17 Route D11 integration (audited)
Files: `docs/agent_routeD11_report.md`, `scripts/routeD11_audit.py`, `output/routeD11_audit.json`.
- **D11-1 (PROVED structural):** a3_cafed exact recursions A=(C,B), B=(A,A)σ, C=(A,A), A²=B²=C²=(BC)²=1; S=BC pure root swap with trivial sections, B=SC, [C,S]=1; equivalently A=(C,SC), C=(A,A), S=(1,1)σ with involutions and [C,S]=1. Structural normal form, not solvability proof.
- **D11-2 (COMPT):** finite-level outside-block rigid kernels levels2-9: 2,4,1,2,1,1,1,2 non-monotone; status open (solvable len3 vs non-solvable finite rist vs branch).
- **D11-3:** D-C unchanged.
- **D11-4 (COMPT):** depth-2 augmented descriptor a2t_a15: len≤6 63/63/0 conflicts; len≤7 127/122/4 conflicts; no fixed-depth descriptor.
- **D11-5:** parity/Q_fixed k≤10; D6-D open.
- **Audit:** D11-1 algebra valid; D11-4 finite conflict valid; no D gate closed.


## 2026-12-17 Route C13 integration (audited)
Files: `docs/agent_routeC13_report.md`, `scripts/routeC13_*.py`, `output/routeC13_*.json`.
- **C13-1 (PROVED conditional/GOAL):** just-infinite G, γ_j(G) nontrivial finite index C_j, π_n(γ_j)=γ_j(G_n) ⇒ |γ_j(G_n)|≥|G_n|/C_j; B_j≥|G_n|/max(C'',C_{j+2}); fixed stratum contribution ≤max(C'',C_{j+2}) constant in R. Exponential stratified d_N can only come from many deep strata; number uncontrolled. Valid with C9-3 finite C''.
- **C13-2 (COMPT):** exact small-level strata: deeper j≥3 masses22-33%; stratified d_N improves global by 1.00-1.68 only; tables correct.
- **C13-3 (COMPT/CONDITIONAL):** Basilica n=2 depth-10 separation under C5-5: B8=7545, |B8∩St2|=1329 log7.19, Col=8,469,281, Col/|B8|=1122.5 log7.02, maxfibre1368; losses >a^2=4; small-window adverse only; no H2 obstruction.
- **C13-4 (COMPT):** GAP small p-group scan no nonabelian Q' with o_N≤4; order128 14 groups all o_N8; evidence for p-group bound unproved; C12-3 not p-group.
- **Audit:** C13-1 valid conditional on finite indices/nontrivial terms; finite computations exact; no C gate closed.


## 2026-12-17 Agent G1m integration (audited)
Files: `docs/agent_g1m_report.md`, `scripts/g1m_*.py`, `output/g1m_*.json`.
- **Regular exceptions (COMPT/GOAL):** exception list d∈{1,2,3,4,5,6,7,8,12}; mod-M quotient certificates M|O for initial supports give E_cl≥18; exact full E_cl rows all≥38; random shapes quotient >4000 not enumerated; all-shape proof open.
- **D5 generating pairs (COMPT/PROVED partial):** exhaustive 30 supports natural two-reflection: 24 window-passing E_cl∈{23,31,35}; 6 low E_cl{4,7} fail window. All 10 two-reflection pairs conjugate; standard rotation+reflection self-section pairs closed by lifted Phi2.
- **G1m-A (PROVED):** automatic orbit preservation by state roots in P and sections states; projection E_cl(A)≥E_cl(O_j) for arbitrary roots/sections; non-orbit-preserving columns impossible; O4 reduces to transitive orbits.
- **G1m-B (PROVED/COMPT):** injective π3 on B8 (no nontrivial root-kernel word length≤16) implies B8/B7 equals root-ball ratio <1.5; any F8-window monomial d4,5 table has kernel word length≤16. 490 fresh tables no counterexample.
- **Audit:** G1m-A induction valid; G1m-B split argument valid; quotient certificates/rows computational; caveats explicit.


## 2026-12-17 Route A19 integration (audited)
Files: `docs/agent_routeA19_report.md`, `scripts/routeA19_a3cafed_structure.py`, `output/routeA19_a3cafed_structure.json`.
- **a3_cafed (PROVED structural/GOAL):** S=BC pure root swap with sections A²=1, A=(C,SC), C=(A,A), B=SC; exact BFS identities A²=C²=S²=1,[C,S]=1,A'=SAS,[A,A']=1,AA'=(S,S). St(1)=K=<A,A',C>; K' normal closure of U=[C,A], V=[C,A']; [U,V] nontrivial (exact 31-state BFS) ⇒ K not metabelian. Correct audit: K⊃G' properly, so this does not refute ell(G)=3; G'' may be abelian. Level orders through n11, ell3; D-A' status open.
- **a2t_a15/CSP/Basilica:** unchanged; Q_fixed k≤10; GS3 level4 only; WB-R open.
- **Audit:** identities exact word-BFS; caveat on K vs G' valid; no overclaim.


## 2026-12-17 Route B17 integration (audited)
Files: `docs/agent_routeB17_report.md`, `scripts/routeB17_*.py`, `output/routeB17_*.json`.
- **RB69 (PROVED/COMPT):** five non-X universal commuters W,V,Z,u0,u2 (costs10,11,12,13,13) commute with X_D all D; products too. Weighted Dijkstra W2 counts 1,3,5,7,11,...99,...843,...2908,6448 at R50; distinct W2 images distinct in every W_D, so |C_{W_D}(X)∩B_R|≥N_univ(R), at least6448 at R50 for all D≥2. Rate criterion β=liminf log|B_t|/t, γ=limsup log|C(x)∩B_t|/t gives Fmax≥exp((β-2γ)t-o(t)); γ<β/2 forces exponential Fmax; subexp sufficient not necessary. R14 census: 74/119 W2 commuters commute in W3..6, 45 fail everywhere W3-6.
- **RB70:** girth/class criteria unchanged.
- **Audit:** RB69.1 mechanism valid; rate derivation valid; finite Dijkstra/census exact. No B gate closed.


## 2026-12-17 Route C14 integration (audited)
Files: `docs/agent_routeC14_report.md`, `scripts/routeC14_*.py`, `output/routeC14_*.json`.
- **C14-1 (PROVED):** finite p-group Q, N=Q' nonabelian ⇒ H=Q/(NC_Q(N)) noncyclic ⇒ o_N≥p². Proof: suppose H cyclic t; Q=NC<t>; [C,C],[C,t]⊆Z(N); modulo Phi(N), V=N/Phi=(α-1)V+W, α p-unipotent, W=image Z(N) α-invariant; nilpotent surjective on V/W forces V=W; N=Z(N)Phi(N) ⇒ N/Z(N)=Phi(N/Z(N)) ⇒ trivial ⇒ N abelian contradiction. Sharp p=3 GS3 L3 o=9; p=2 min scan8, o=4 open. Binary/ternary constraint o≥4/9.
- **C14-2 (PROVED/COMPT):** c(Q)≤log_p|Q|; critical depth c(G_n)=O(R), ≤O(R) strata; exponential stratified d_N requires single stratum ratio ≥e^{cR-o(R)}; small max contributions 12,9.09,~71; no proof.
- **H2/realization:** unchanged; C12-3 o=2 not p-group.
- **Audit:** C14-1 cyclic-H argument valid incl. Phi quotient formula; C14-2 elementary valid; no C gate closed.


## 2026-12-17 Route A20 integration (audited)
Files: `docs/agent_routeA20_report.md`, `scripts/routeA20_a3cafed_derived.py`, `output/routeA20_a3cafed_derived.json`.
- **a3_cafed (PROVED/COMPT/GOAL):** U=[C,A],V=[C,A']∈G'; W=[U,V]∈G'' nontrivial by exact BFS (order1 n≤4, order2 n5-8). G_n'': elementary abelian C2^4,C2^5,C2^6 at n7,8,9; |G_n''|=2^{n-3} n4..11; G_n'''=1 through n11. G' normal closure of T=(S,S),U; T starts level2, U,V level3 ⇒ G''≤St(2). [W,SWS]=1 (175 states); [W,AWA],[W,CWC] hit cap400 inconclusive. G'' abelianity/G''' open; level orders through n11; infinity/D-A' open.
- **Audit insight:** since π_n(G'')=G_n'' and tree action faithful, proving G_n'' abelian for all n would prove G'''=1/ell(G)=3; finite data n≤11 only. No overclaim.
- **a2t_a15/CSP/Basilica:** unchanged.


## 2026-12-17 Route B18 integration (audited)
Files: `docs/agent_routeB18_report.md`, `scripts/routeB18_*.py`, `output/routeB18_*.json`.
- **RB71 (PROVED/COMPT):** point-fiber bound |C_D(R)|≤|C_2(X)∩B_R| N_{D,2}≤3,499,200 N_{D,2}; limited because N_{D,2} rate≥β after W2 saturation. If D_δ(R)<D, injective ball projection gives |C_D(R)|≤|C_{D_δ(R)}(X)∩B_R|; bounded D_δ≤K ⇒ constant centralizer ⇒γ=0 ⇒ exp Fmax. Exact GAP full orders: W3 log|W|=268.4853, log|C|=136.1318, log index132.3535 vs W2 33.5249/15.0680/18.4568.
- **RB72/RB73:** girth chain/class stabilization unchanged; RB71.2 links B-G2 stabilization to centralizer upper rate.
- **Audit:** projection/fiber counting valid; GAP finite exact; no B gate closed.


## 2026-12-17 Route C15 integration (audited)
Files: `docs/agent_routeC15_report.md`, `scripts/routeC15_*.py`, `output/routeC15_*.json`.
- **C15-1 (PROVED reduction/COMPT):** if o_{Q'}=4 in a 2-group Q with N=Q' nonabelian, H=Q/(NC_Q(N))≅V4 embeds Out(N); M=N/(Phi(N)Z(N)) cyclic F2[V4]-module generated by commutator [t1,t2] mod W; u=alpha1-1,v=alpha2-1 satisfy u²=v²=0, dim M≤4 basis in {z,uz,vz,uvz}. No contradiction. Partial order-256 scan first20000 ids (~20s nice) zero o≤4 hits; o=4/open, o≥8 unproved.
- **C15-2 (PROVED conditional/GOAL):** finite p-group generated r0 exponent E: |γ_j/γ_{j+1}|≤E^{r0^j}, |γ_j/γ_{j+2}|≤E^{r0^j+r0^{j+1}}. Critical depth E≤poly(R), logE=O(logR); if r0^j=o(R/logR) then stratum ratio subexp. Just-infinite |N'|<|γ_{j+2}| case bounded by constant index C'' or global second-derived already exponential. Exponential stratified d_N requires superlogarithmic j≥log_{r0}R-log_{r0}logR+ω(1); open.
- **H2/realization:** unchanged.
- **Audit:** C15-1 module reduction valid; C15-2 commutator factor bounds valid; small scan not proof; caveats explicit.


## 2026-12-17 Agent G1n integration (audited)
Files: `docs/agent_g1n_report.md`, `scripts/g1n_*.py`, `output/g1n_*.json`.
- **G1n-A/B (PROVED/COMPT):** monomial d4,5: π3 injective on B8 ⇔ |B8(G3)|=|B8(P)| (64/146) ⇔ no root-kernel word≤16; otherwise kernel branch B8>|B8(P)|. Stored kernel-branch low tables all finite G4=G3=128 exact E_cl26; no d5 stored low >146. Level-truncation class lifting: π_{m,k}:G_m→G_k, distinct G_k classes of π(B8) lift ⇒ E_cl^{G_m}(B8)≥E_cl^{G_k}(pi B8) for arbitrary roots/sections. Striking arbitrary decorated D5 table roots R:a+1,S:-a, SH=[2,1,2,1,1],ST=[2,1,1,1,1]: B8=3361 ratio2.416 beta1.015 pair-LB16 abel[2,5], G3 order2*5^18, G4 nonfinite; level2 quotient gives 61 classes ⇒ E_cl≥61≥17 not counterexample.
- **Regular exceptions (COMPT/GOAL):** linear mod-M quotient class algebra; random shapes all quotient E_cl≥17 min28; combined with G1m rows≥38; uniform all-shape open. 800-table O4 scan no counterexample.
- **Audit:** G1n-B class lifting valid; computed values exact; no overclaim.


## 2026-12-17 Route A21 integration (audited)
Files: `docs/agent_routeA21_report.md`, `scripts/routeA21_a3cafed_diag.py`, `output/routeA21_a3cafed_diag.json`.
- **G''≤St(3) (PROVED):** G3 order64 derived [64,8,1] ⇒ G3''=1 ⇒ π3(G'')=1 ⇒ G''≤St(3). Valid stronger than St(2).
- **Diagonal depth-3 (COMPT):** n7-9 generators of G_n'' have all eight depth-3 sections equal; common sections generate elementary abelian D_{n-3} order2^{n-3} (C2^{n-3}), not contained in G_{n-3}''. Finite-level only.
- **DIAG3 (CONDITIONAL/GOAL):** if diagonal depth-3 sections with abelian D_{n-3} for all n and abelian base D0..D3, then G_n''≅D_{n-3} abelian all n ⇒ G'''⊆∩St(n)=1 by faithfulness ⇒ ell(G)=3 (G4''≠1). No symbolic proof.
- **Infinity/quotient/D-A':** open; a2t_a15/CSP/Basilica unchanged.
- **Audit:** G''≤St3 proof valid; finite diagonal observation not all-n; D_m≠G_m'' caveat correct; no overclaim.


## 2026-12-17 Route B19 integration (audited)
Files: `docs/agent_routeB19_report.md`, `scripts/routeB19_*.py`, `output/routeB19_*.json`.
- **RB74 (PROVED/COMPT):** g2=3: X³=1 in W1, nontrivial W2, ball equality R1 gives g2>2. g3=5: ord(Y_W2)=5, Y^5 nontrivial W3 (ord35), ball equality R2 gives g3>4. Exact small girths (3,5,>20,>20,>20).
- **RB75 (PROVED/COMPT):** c(hk)={}^h[k,X] c(h); hk centralizes X iff c(h)^{-1}∈{}^h{[k,X]}. R14: 74/119 W2 commuter words lift same-length W3-6,45 fail; all119 elements in universal subgroup order1,166,400; weighted universal cost≤40 covers only23/119 (96 >40). Image-size bound open.
- **RB76:** girth/class criteria unchanged.
- **Audit:** RB75 algebra valid; girths finite exact; no B gate closed.


## 2026-12-17 Route B20 integration (audited)
Files: `docs/agent_routeB20_report.md`, `scripts/routeB20_*.py`, `output/routeB20_*.json`.
- **RB77 (PROVED/COMPT):** Φ_X(s)=sα(s)^{-1}, fibers cosets K^α, |im Φ|=|K|/|K^α|=|A_m|/|C_{A_m}(a)|=m(m-1)(m-2)/3 (40 m6,70 m7). |K^α|=(3(m-3)!/2)*|A_m|^{c(X_{D-1})-1}. Cycle recurrence c(X1)=3, c(X_D)=(D+4)c(X_{D-1})-2: 3,16,110,878,7900,78998; verified D≤4. Centralizer extension 1→K_D^α→C_D→I_D→1; exact orders D2 |K2^α|=1,166,400, C2=3*K2, I2=3; D3 |K3^α|=36*2520^15, I3=3,499,200; surjectivity D2,3 only. Short-ball bound |C_D(R)|≤|C_{D-1}(R)||K_D^α∩B_{2R}|, iterated ≤3∏; bounded D_δ⇒γ=0 via RB69.3. Open: short fixed-kernel balls/surjectivity all D.
- **RB78:** girth/class criteria unchanged.
- **Audit:** fiber coset/image formula valid; fixed-kernel cycle count valid; short-ball two-lift argument valid; finite surjectivity D2,3 exact. No B gate closed.


## 2026-12-17 Route C16 integration (audited)
Files: `docs/agent_routeC16_report.md`, `scripts/routeC16_*.py`, `output/routeC16_*.json`.
- **C16-1 (PROVED reduction/COMPT):** p=2 o=4: M cyclic F2[V4]; dim M≠0,1 (dim0 gives N=ZPhi⇒abelian; dim1 Burnside basis two generators central+one ⇒abelian), so dim M∈{2,3,4}; V4≤Out(N). Complete order-256 scan all56092 groups: zero Q' nonabelian o≤4; orders≤128 min8; o≥8 open.
- **C16-2 (PROVED conditional/GOAL):** M_lc=max_j|γ_j/γ_{j+1}|; log M_lc=o(R) ⇒ just-infinite stratified d_N≤O(R)max(1,M_lc²)=exp(o(R)); exponential stratified d_N requires factor exp(Θ(R)), superlog depth j≥log_{r0}R+ω(1). Small factors bounded (16,8,9); all-n open.
- **H2/realization:** unchanged.
- **Audit:** C16-1 Burnside argument valid; C16-2 sum bound valid conditional; finite scan not proof.


## 2026-12-17 Agent G1o integration (audited)
Files: `docs/agent_g1o_report.md`, `scripts/g1o_*.py`, `output/g1o_*.json`.
- **Monomial kernel branch (COMPT/CONDITIONAL):** 4 stored unique low kernel-branch tables d4 B8=128,G3=128,G4=128 exact E_cl26 level2 classes26, not tight; tight root-like tables G3=P ratio<1.5. Hypothesis K (all E_cl≤16 monomial tables tight root-like) ⇒ dichotomy; unproved. Cited G3f/G3g scoped.
- **Regular exceptions (COMPT):** m4 all 254 supports: 2 d1 E_cl14 stage fail; 60 d2 full mod8 classes22..92; 20 d4 sampled≥17. mod4 was insufficient for 6/60 d2 shapes; full O needed. m5 d5 40/250 sample mod5 classes42..61.
- **Decorated O4 (COMPT):** 300 D5 arbitrary tables: 294 pair-LB≥17; 3 window-passing low pair-LB closed by level2 classes42,142,63; 3 nonwindow lows fail beta/ratio; candidate61; mutations no counterexample.
- **Audit:** finite computations exact; conditional K explicit; no overclaim.


## 2026-12-17 Route C17 integration (audited; C13-3 correction)
Files: `docs/agent_routeC17_report.md`, `scripts/routeC17_*.py`, `output/routeC17_*.json`.
- **C17-1 (PROVED reduction/COMPT):** commutator identities give uz∈vM,vz∈uM ⇒ uM=vM, uvM=0; M cyclic ⇒ unique surviving module dim2 M=span{z,w}, uz=vz=w≠0, uw=vw=0; dims3,4 impossible. Residual dim2 extension cocycle open; o=4 open/o≥8 unproved.
- **C17-2 (PROVED/COMPT):** projection G→G_M injective on B_R iff St_G(M)∩B_{2R}(G)={1} (shortest kernel word >2R). Basilica depth8,9,10 quotient B8 sizes 7543,7544,7545 not stabilized. **Correction:** C13-3 numbers |B8|7545,|St2|1329,Col8,469,281,maxfibre1368 are depth10 quotient values, not certified infinite-ball; separation requires >16 not ~16. Qualitative small-window conclusion remains quotient-only. Logged corrections ledger.
- **H2/deep/realization:** unchanged open.
- **Audit:** C17-1 cocycle identities valid; C17-2 criterion valid; correction accepted.


## 2026-12-17 Route C18 integration (audited)
Files: `docs/agent_routeC18_report.md`, `scripts/routeC18_ball_depth11.py`, `output/routeC18_ball_depth11.json`.
- **C18-1 (PROVED partial):** dim2 module: [t1²,t2]=z^{t1}z reduces mod W to w=v(n1); symmetry w=u(n2), so n1,n2∈z+ker v=z+span{w} mod ZPhi. No contradiction; o=4 open/o≥8 unproved.
- **C18-2 (COMPT):** depth11 Basilica quotient B8=7545; sequence 8-11 7543,7544,7545,7545; equality not separation (>16 condition); C13-3 remains quotient approximant.
- **H2/deep/realization:** unchanged.
- **Audit:** square-commutator reduction valid; caveat valid; no gate closed.


## 2026-12-17 Route D12 integration (audited)
Files: `docs/agent_routeD12_report.md`, `scripts/routeD12_audit.py`, `output/routeD12_audit.json`.
- **D12-1/D12-2 (PROVED UNDER H_N/COMPT):** d=[A,S]=ASAS, N=<d^G>. If N abelian, in G/N [A,S]=[C,S]=1, S central order2, A,C involutions ⇒ G/N quotient of D∞×C2 virtually abelian ⇒ G virtually solvable (D-A' holds). Exact BFS d_i²=1,[d_i,d_j]=1 i<j≤3; finite quotients n4-7 N_n elementary abelian order2^{n-1}, G_n/N_n orders16,32,32,32; diagonal sections (x_k,x_k). H_N all conjugates open; evidence lamp-like VS.
- **D12-3 (COMPT):** GS3 alternating a±t± family level6: R4 16/4,R6 64/5,R8 256/14,R10 1024/19 types; not exponential. D-C open.
- **D12-4 (COMPT):** a2t_a15 cycle types w_k levels4-6: w4≠w2 at level6, so period-2 cycle-type symmetry fails; refutes fixed-conjugacy period-2 proof. D6-D open.
- **Audit:** D12-1 algebra valid; D12-2 finite; D12-4 counterexample valid at level6.


## 2026-12-17 Route B21 integration (audited; correction to B20)
Files: `docs/agent_routeB21_report.md`, `scripts/routeB21_*.py`, `output/routeB21_*.json`.
- **Correction to B20 RB77.1b (PROVED):** fibers K^α, |K|=|A_m|^N, |K^α|=C_a |A_m|^{c-1} ⇒ |im Φ|=|A_m|^{N-c+1}/C_a, NOT m(m-1)(m-2)/3 (local 3-cycle count). D2: 360^3/9=5,184,000; D3: 2520^15/36; D4: 20160^101/180; products recover |K|. Logged corrections ledger; ledger RB77 row patched.
- **RB80 (PROVED/COMPT):** D4 centralizer extension surjectivity: extracted all128 generators of C_W3(X), embedded base-identity lifts, exact coboundary tests via cycle recurrence all pass; hence C_W4(X)→C_W3(X) surjective. Surjectivity D=2,3,4; exact |C_W4|531 digits; all-D open.
- **RB79 K2 ball (COMPT):** exact |K2^α∩B_R| R0..12 =1,1,1,3,3,3,3,3,3,3,5,5,7; only7 of1,166,400 at R12; sparse.
- **RB81:** girth/class criteria unchanged.
- **Audit:** corrected quotient/image arithmetic valid; surjectivity test exact on generating set; finite ball exact.


## 2026-12-17 Route A22 integration (audited)
Files: `docs/agent_routeA22_report.md`, `scripts/routeA22_a3cafed_sections.py`, `output/routeA22_a3cafed_sections.json`.
- **Exact diagonal sections (PROVED partial):** BFS certifies all eight depth-3 sections equal as infinite-group elements for X=[T,U], W=[U,V] and A,C,S-conjugates. Only listed elements; D_3 normality unproved; not all G''.
- **Exact commutators:** [T,A]=[T,S]=1, [T,C]≠1, [T,T^C]=1, [W,X]=1,[W,[W,U]]=1,[X,[X,A/C/S]]=1; [sW,sX]=[sW,sW^S]=1; cap400 inconclusive for [sW,sW^A/C]. No triple witness.
- **Finite structure n≤13 (COMPT):** log2|G_n| 1,3,6,7,9,10,11,12,14,15,16,17,18 = n+2+floorlog2(n-1); |G_n''|=2^{n-3}; |G_n/G_n'|=8; G_n'''=1 n≤13. m4-6 D_m normal elementary abelian order2^m; G_m/D_m dihedral D8,D16; D_m contains S,T; D_m=<<S>> m4,5. Empirical formulas.
- **AB infiniteness evidence (COMPT):** ord_n(AB)=2^{1+floorlog2 n} n≤16; (AB)^{2^k} last-bit flip verified k=1,2,3; all-k induction open.
- **Audit:** partial diagonal/normal closure caveats explicit; finite formulas not theorems; no overclaim.


## 2026-12-17 Route D13 integration (audited) — MAJOR: a3_cafed solvable length≤3 proved
Files: `docs/agent_routeD13_report.md`, `scripts/routeD13_audit.py`, `output/routeD13_audit.json`.
- **D13-1 (PROVED):** T_n={XOR translations (u,u)σ^ε} abelian; by induction G=<A,C,S> normalizes T_n: S centralizes T (equal sections), C conjugates u1 by A (induction), A: ε=0 B u1 B = S C u1 S C = C u1 C; ε=1 B u1 C = C u1 B = S(C u1 C) using CS=SC, S u1=u1 S; all lie T_n. Passing inverse limit G normalizes abelian T.
- **D13-2 (PROVED):** S∈T; G/T generated by A,C involutions ⇒ quotient of D∞ metabelian ⇒ G''≤T, G'''≤T'=1. Thus a3_cafed solvable derived length≤3; finite or VS; if infinite exactly3 (level ell3); satisfies D-A′. Resolves D12 H_N affirmatively; removes main finite-state D-A′ candidate.
- **D13-3 (COMPT):** levels3-5 T_n order2^n, T_n^0 order2^{n-1}; A,B,C,S normalize; [A,S]∈T; N_n=T_n^0 orders4,8,16.
- **Audit:** induction check of A conjugation valid (using B=SC, C,S commute, S central in T_{n-1}); quotient derived argument valid; no error found. a3_cafed no longer D-A′ threat; infinitude/G'' abelian still open but solvability solved.
- **D-C/D-intrans:** unchanged open.


## 2026-12-17 Route B22 integration (audited)
Files: `docs/agent_routeB22_report.md`, `scripts/routeB22_*.py`, `output/routeB22_*.json`.
- **RB82 (COMPT/PROVED bound):** K2^α ball R0..12 1,1,1,3,3,3,3,3,3,3,5,5,7; K3^α R0..10 1×8,3,3 (X±9 at R9); K4^α trivial ≤R10 from g4>20. First nontrivial radii 3,9,>10 sparse. |C_{W_D}∩B5|≤3*5*3=45 for D≤6; R4 bound9.
- **RB83 (COMPT/GOAL):** X4^27,X4^54 lift to centralizer W5 exact A9 cycle test bad_cycles0; full D5 surjectivity needs 128 quotient lifts + ≤219 generators of K4^α; not run.
- **RB84:** girth/class criteria unchanged.
- **Audit:** exact balls/lift tests; finite bound valid via RB77.6; no asymptotic claim.


## 2026-12-17 Route B23 integration (audited)
Files: `docs/agent_routeB23_report.md`, `scripts/routeB23_*.py`, `output/routeB23_*.json`.
- **RB85 (PROVED/COMPT):** constructed 349 generators of C_W4(X): 128 explicit lifts from C_W3 gens (A8 coboundary solved), 221 K4^α gens (3 base C_A8(a8), 2 A8 gens per109 nonbase X3-cycles). All349 base-identity lifts pass exact A9 cycle-coboundary/A_n conjugacy test. Surjectivity D=2..5. |K5^α|=1080*181440^877; |C_W5| exact 5146 digits. D6/all-D open.
- **RB86 (COMPT/GOAL):** g4-6>20 ⇒ K4-6^α trivial on B_R for R≤20; first nontrivial fixed-kernel radii ≥3,9,>20. Finite bounds R4≤9,R5≤45 D≤6. Asymptotic bound open.
- **RB87:** girth/class unchanged.
- **Audit:** generator completeness verified; exact conjugacy test; finite computations; no overclaim.


## 2026-12-17 Route B24 integration (audited)
Files: `docs/agent_routeB24_report.md`, `scripts/routeB24_*.py`, `output/routeB24_*.json`.
- **RB88 (COMPT):** D6 simplest kernel powers X5^81,X5^162 lift under exact A10 test; full D6 (~2104 generator tests) not run.
- **RB89 (PROVED/COMPT):** h_j=min word length K_j^α: upper h_j≤3^{j-1} via X_j^{3^{j-1}}; exact h2=3,h3=9; g4-6>20 ⇒ h4-6≥21; intervals h4∈[21,27],h5∈[21,81],h6∈[21,243]. K_j^α∩B_R={1} if R<h_j. Asymptotic h_j open.
- **RB90:** girth/class unchanged.
- **Audit:** upper/lower bounds valid; exact tests finite; no overclaim.


## 2026-12-17 Route A23 integration (audited) — MAJOR CLOSURE: a3_cafed infinite solvable length3
Files: `docs/agent_routeA23_report.md`, `scripts/routeA23_a3cafed_proof.py`, `output/routeA23_a3cafed_proof.json`.
- **Structural theorem (PROVED all m):** D_m=<<S_m>> normal elementary abelian order2^m, D_m=H_m={(d,d)σ^ε:d∈D_{m-1},ε∈{0,1}}, D0=1. Base m1 trivial. Induction: H_m elementary abelian; H_m normal since section ratios s_x=x0^-1x1 are 1 (B,C) or S_{m-1} (A), central in D_{m-1}, so conjugate of (d,d)σ^ε has equal sections in D_{m-1}; D_m≤H_m. Reverse: δ:H_m→D_{m-1}; Q_m=δ(D_m) contains S_{m-1}=δ(S^A) and is normal in G_{m-1} (every lower generator appears as section of a higher generator, s_x central), so Q_m=D_{m-1}; multiply by S to get H_m≤D_m. Audit step-by-step: valid, base m=2 checked separately.
- **Consequences (PROVED):** |G_m|≥2^m unbounded ⇒ G infinite (no finite group has unbounded finite quotients). N=<<S>>^G abelian because π_m(N)=D_m abelian for all m and ∩kerπ_m=1 by faithfulness. G/N generated by involutions A,B ⇒ dihedral metabelian ⇒ G''≤N abelian, G'''=1. G4''=C2 ⇒ G''≠1 ⇒ ell(G)=3 exactly. DIAG3 all n proved; G_m/D_m dihedral all m. Resolves a3_cafed infinity, G'' abelianity, DIAG3, solvability. Auxiliary exact |G_n| formula/AB all-k remain open.
- **Finite checks (COMPT):** |D_m| 2,4,8,16,32,64 m≤6; D_m equal depth1 sections; G_m/D_m D8/D16; G4'' order2; G_n'''=1 n≤13.
- **Audit:** proof checked and sound. This closes the a3_cafed case: infinite, solvable derived length exactly 3, D-A' satisfied, not a D'-NF threat.


## 2026-12-17 Route B25 integration (audited) — MAJOR: all-D centralizer surjectivity proved
Files: `docs/agent_routeB25_report.md`, `scripts/routeB25_*.py`, `output/routeB25_*.json`.
- **RB91 (PROVED all D):** X_D unique maximal cycle C0 length3^D containing0 (induction: over nonbase cycles split m copies; base cycle holonomy a has 3-cycle+fixeds → lengths3L and L; 3L unique max). q∈C_{W_{D-1}}(X) preserves C0 and q|C0 is power of p=X_{D-1}|C0. Base-identity lift h=(1,q): c(h) support {p(0),p(q0)}⊂C0 with a^{-1},a (or identity if q0=0). Obstruction t=h^{-1}c(h)^{-1}h supported on C0 with a,a^{-1}; equation t_u=s_u f_v s_v^{-1}f_v^{-1} solved in abelian <a> by propagation s_u=t_u s_v; product around cycle a*a^{-1}=1; s∈<a>^Ω⊂K_D but check s values constant? Wait s is function on Ω, allowed arbitrary A_m entries; gives Φ_X(s)=t. Hence every quotient centralizer lifts; surjectivity all D≥2.
- **Order recursion (PROVED):** |C_W1|=3; |C_WD|=3∏_{j=2}^D [3(m_j-3)!/2 * (m_j!/2)^{c(X_{j-1})-1}], m_j=j+4, c1=3,c_j=m_j c_{j-1}-2. Exact all D; matches D2-5.
- **Remaining:** short K_j^α ball bounds/gamma<β/2 (B-G4), girth/D_δ (B-G2), shell (B-G1) open.
- **Audit:** cycle uniqueness valid; support formula and abelian propagation valid; surjectivity proof sound.


## 2026-12-17 Route B26 integration (audited)
Files: `docs/agent_routeB26_report.md`, `scripts/routeB26_*.py`, `output/routeB26_*.json`.
- **RB94 (PROVED/COMPT):** length-L word in W_j has exceptional block set E(w)≤L where X± contribute a±; outside E(w), sections equal common Y-projection b_m^{e(w)} (e=#Y-#Yi). Thus ≤L cycles can deviate from common b-power. Local <b_m>∩C_{A_m}(a_m)={1} m≥5 (checked m5-12, cycle support argument). No quantitative K_j^α bound.
- **RB95 (COMPT):** lamplighter Q8/Q9/Q10 R12 balls 2048,6714,11519; immediate girths (6,8],(14,16] linear; fixed-gap D-1/D-2 fibers 2/8; far-deep fibers grow16..208. Not counterexample.
- **RB96:** girth/class unchanged.
- **Audit:** RB94 support counting valid; local check exact; lamplighter finite data only.


## 2026-12-17 Route B27 integration (audited)
Files: `docs/agent_routeB27_report.md`, `scripts/routeB27_*.py`, `output/routeB27_*.json`.
- **RB97 (PROVED):** segment dichotomy on C0 length M=3^{j-1}; outside E(w) common β; if 0,p(0) outside E(w), β=aβa^{-1}, <b>∩C(a)={1} ⇒β=1. If twist edge in E(w), absorbed by ≤L exceptional blocks. For L<M, L<ord b, nonidentity K_j^α word must contain X± letter. Counting open.
- **RB98 (COMPT):** exact X_D cycle spectrum D6 histogram counts {729:1,243:7,81:60,27:450,9:2880,3:15120,1:60480} (78998 cycles), unique max cycle lengths3^D containing0, verified through D6.
- **RB99:** girth/h_j/class unchanged.
- **Audit:** RB97 implication valid; histogram totals check; finite computations exact.


## 2026-12-17 Route A24 integration (audited) — MAJOR: a2t_a15 infinite proved
Files: `docs/agent_routeA24_report.md`, `scripts/routeA24_a2t_proof.py`, `output/routeA24_a2t_proof.json`.
- **Lemma1 (PROVED):** T_a(w)=Sec_a(w); scanning right-to-left state q, output v=Sec_s(q)=s⊕[q=2], next σ_s(q). Six-case identity σ_v(q)=σ_s(q) checked explicitly all s,q; second pass retraces states and recovers s. Hence T_a²(w)=w for all positive words.
- **Lemma2 (PROVED finite-state):** root portrait Π(w)=(ρ;R0,R1,R2), exact append transitions; BFS from empty reaches 48 states; exhaustive check (0 violations): if ρ transposition fixing f and R_a=id then a=f. Valid for all words.
- **Induction (PROVED all k≥1):** base w1=xy root (2,1,0) fixes1, #y1, Q1=0. Step: s moved letter, w_{k+1}=T_s(w_k²); sign ρ_{k+1}=Q_r+Q_s=ΣQ-Q_f=#y=1 mod2 ⇒ transposition; T_s(w_{k+1})=T_s²(w_k²)=w_k² root id ⇒ Lemma2 forces f_{k+1}=s and Q_{f_{k+1}}=sign(root(w_k²))=0. Fixed letters alternate under recursion convention. Note any moved-letter choice still yields transposition and Q_f=0; alternation pattern uses chosen convention.
- **Consequence (PROVED):** all w_k nontrivial root permutations ⇒ RA37 (A10 PROVED) gives ord_n(y)≥2^n all n ⇒ y infinite order ⇒ a2t_a15 group INFINITE. Removes last RA37 hypothesis.
- **COMPT:** profile through k=16, Q_fixed=0 k1..16, C_mod2 period-2 computational only. CSP/Basilica unchanged.
- **Audit:** Lemmas1/2 sound; induction parity law A13 used for even length k≥1; RA37 applies. Major closure.


## 2026-12-17 Route B28 integration (audited)
Files: `docs/agent_routeB28_report.md`, `scripts/routeB28_*.py`, `output/routeB28_*.json`.
- **RB100 (PROVED counting obstruction/COMPT):** reduced words length L over X,Xi,Y,Yi with e(w)=0 count ~c*3^L/√L (DP L14 total6,377,292 e0 667,058 fraction .1046). So RB97 length+exponent constraints leave exponential candidates; short K_j^α bound must use full kernel identity and local A_m cancellation.
- **RB101 (COMPT):** lamplighter Q6-10 R14; immediate girths (6,8] n7-9, (14,16] n10; Q6-8 saturate, Q9=7883,Q10=14784 at R14 growing; no fixed-gap counterexample.
- **RB102:** γ<β/2/girth/shell open.
- **Audit:** DP counts/asymptotic heuristic valid; finite balls exact.


## 2026-12-17 Route D14 integration (audited)
Files: `docs/agent_routeD14_report.md`, `scripts/routeD14_audit.py`, `output/routeD14_audit.json`.
- **D14-1 (PROVED):** a3_6ca/a4b (A=(C,A),B=(B,A),C=(A,A)σ): p=AB,q=CB, p=(q,1),q=(p,1)σ; p^{2^{k+1}}=((p^{2^k},p^{2^k}),1) nontrivial level2k+2 ⇒ p infinite order, p∈rist(0). a3_821: T=BC^{-1} pure swap, y=CA^{-1}, a=Tu; y²=(a,a^{-1}),a²=(y,y^{-1}) mutual induction ⇒ y infinite order; x=(y,1)∈rist(0). All three outside finite-rigid D-A' hypothesis.
- **D14-2 (PROVED/COMPT):** GS3 exact rigid h with sections (aaTAAt,1,1), h∈rist(0); ord h 3,3,9,9,9,9 levels3-8. No exponential family; multiset wall.
- **D14-3 (COMPT):** a2t_a15 branch0 R_n order2 levels4-7 and projects trivially to G_{n-1}; transient kernels, connecting maps trivial in range; proposed projection-kernel D6-D test.
- **Audit:** D14-1 recursions valid; D14-2 formal sections exact; D14-3 finite. No error.


## 2026-12-17 Agent G1p integration (audited) — F8 REFUTED as stated
Files: `docs/agent_g1p_report.md`, `scripts/g1p_*.py`, `output/g1p_*.json`.
- **F8 counterexamples (PROVED non-finite + COMPT exact):** 8 3-state D3 natural two-reflection decorated tables (SH,ST list) with B8=229,B7=140,ratio1.6357>1.5,beta0.6792>0.6,G3=1,632,586,752,saturation1.40e-7<1/2, non-finite tower, exact E_cl^{G3}(B8)=16<17. Non-finiteness: word w=abb or aab root order2; w² root-trivial with fixed-letter section w; induction ord_d(W_d)=2 ord_d(W_d²)≥2 ord_{d-1}(W_{d-1})≥2^d. GAP exact class count cross-checked by independent 16 joint invariants. Thus universal F8 false; unrestricted decorated-transitive O4 false.
- **Monomial K/K' refuted (COMPT):** exhaustive d5 double-cell 760 tables yields 8 kernel-branch E_cl<17 window-passing: 4 B8=330 ratio1.6098 beta.7249 E_cl16; 4 tight B8=219 ratio1.5103 beta.6736 E_cl14=E_P. G3=G2=2560 ⇒ J3=1 ⇒ finite by G3g-1(2). Strong K and K' false; finite-or-window-or-E_cl≥17 survives structured families.
- **Regular/sparse:** right-D_m symmetry PROVED; m4 all25 orbits (126 supports) min17, m5 all26 orbits (252) min42, m6 12-orbit sample min24; D3 all generating pairs/all729 tables exhausted, includes counterexamples; A4 439 tables E_cl≥24; AGL(1,5) 525 no passing low.
- **Audit:** F8 refutation accepted; non-finite induction valid; exact E_cl=16 certificates; K/K' refuted. Logged corrections ledger; ledger/F8 status patched; future F8 limited to repaired hypotheses.


## 2026-12-17 Route A25 integration (audited)
Files: `docs/agent_routeA25_report.md`, `scripts/routeA25_a2t_structure.py`, `output/routeA25_structure.json`.
- **a2t_a15 (PROVED lower/COMPT/GOAL):** G infinite; |G8^{(4)}|=4 ⇒ π8(G^{(4)})≠1 ⇒ ell(G)≥5 proved. Finite tables n≤8: orders 6,48,192,1536,12288,98304,786432,6291456 (3·2^{3n-3}); derived ell 2,3,3,4,4,4,4,5; |G_n''|=2^{3n-5}; |G_n'''|=2^{3n-11}; shift n5-8. Level kernels elementary C2^2/C2^3≤G_n'; G_n^ab=C2^2; St1 Frattini rank3; G_n''' rank3 abelian n4-7, n8 nonabelian commutator order4. Orbit level2 [3,6] non-LT. Solvable/VF/type open; D'-NF-general threat conditional non-solvable+non-VF+log pattern.
- **CSP/Basilica/a3 auxiliary:** unchanged.
- **Audit:** ell≥5 valid; other patterns computational; no overclaim.


## 2026-12-17 Route B29 integration (audited)
Files: `docs/agent_routeB29_report.md`, `scripts/routeB29_*.py`, `output/routeB29_*.json`.
- **RB103 (PROVED):** L<M=3^{j-1}: base C0 constant in C(a); untouched block gives β=b^{e(w)}∈C(a) ⇒β=1, e≡0 mod ord b (e=0 if L<ord b); base section1; nonbase nontrivial cycles entirely in E(w); supp(w)⊆E(w), |supp|≤L; base component nonzero needs L≥M, attained X_j^M. Valid.
- **RB104 (COMPT):** exact K2/K3 R12 data; K2 base3 atR3 + fixed{3},{4} elements R10,12; K3 base9 R9 + eight fixed-point R12 elements; supports obey ≤length.
- **RB105 (PROVED correction):** bounded D_δ≤K ⇒ γ=0; D_δ=o(R) alone gives log|C∩B_R|=O(R D_δ(2R))=o(R²), not γ<β/2; need bounded or product bound ≤cR c<β/2. Logged correction.
- **RB106 (COMPT):** lamplighter Q5-10 full orders/saturation/class counts; Q10 adds classes R12,14,16; no counterexample.
- **Audit:** RB103 proof valid; RB105 correction accepted; finite computations exact.


## 2026-12-17 Agent G1q integration (audited)
Files: `docs/agent_g1q_report.md`, `scripts/g1q_*.py`, `output/g1q_*.json`.
- **Diagnosis (PROVED/COMPT):** 8 D3 counterexamples: P=S3,|P|=6, B4(P)=B8(P)=6,E_P=3,g1=g3=2,u=D=0,diameter3; not tight (E_cl16 vs E_P3); explicit length2 root-kernel word b²/a²; B4(G3)=30>6 (π not injective on B4); B8=229>|B4(P)|²=36. Root-cover false but state-count/G3e-2 equalities hold; tight/G3f-1/G3e-3(2)/G3g-2/6 premises fail; non-finite G3g-1 holds.
- **Repair F8-H8 (PROVED conditional):** H8 no nonidentity root-kernel word length≤8 ⇔ π_m injective on B4. tight⇒H8⇒B8≤|B4(P)|²; H8+beta>0.6 ⇒|B4(P)|≥12, |P|≥12 excludes |P|≤11. H8 retains B4-injectivity proofs/tight delayed 9..16 branch; all 8 D3 counterexamples and D3 B8=201 row fail H8; monomial d5 219 passes H8 but finite; d4 Ecl15 H8pass stage fail; decorated/regular representatives mostly fail H8 but directly closed. D6/S4/A5 small filtered searches no F8-H8 low numerical candidate; uniform proof/E_cl≥17 under F8-H8 GOAL.
- **Audit:** H8 equivalence valid; factorization bound valid; beta threshold arithmetic valid; scope clearly conditional. F8-H8 proposed in ledger; F8 universal remains refuted.


## 2026-12-17 Route A26 integration (audited)
Files: `docs/agent_routeA26_report.md`, `scripts/routeA26_csp_candidates.py`, `output/routeA26_results.json`.
- **GS3 CSP (COMPT/PROVED implication):** exact n3,4: log3|G_n|=7,19; |G_n'/G_n''|=3^4; |G_n/G_n''|=3^6=729. Proved: if St(r)≤G'' for some finite r then |G_n/G_n''|≤|G/G''| all n; hence |G/G''|≤729 (or G/G'' quotient of G3) forces St(3)≤G''. All-n bound unproved; level5 not computed (heavy). CSP OPEN.
- **Basilica WB-R (GOAL):** C12-4 weak branch G'×G' and C11-3 G''×G'' give only monotone derived length; direct product has same ell as factor, so no +1/+2 increment; WB-R open.
- **Binary slow candidates (COMPT):** a3_b6433869c4 level orders log2 1,3,5,8,14,25,47; a3_cc0577ec6c 1,3,5,9,15,26,48; derived n7 logs [47,44,35,20,0] and [48,44,34,17,0]; ell_n=1+floor(n/2) n≤7 both; level-transitive n2-5; 3-generated; ab C2^3 / C2×C2×C4 (n3/4-6); a3_b AB full 2^n-cycle n≤5, ord AB=2^n n≤6. Solvable/VF/type OPEN; if linear ell persists δ(k)≤2k+O(1), D'-NF-compatible not threat.
- **Audit:** finite quotient constancy n≤4 only; implication valid; WB-R non-implication correct; exact finite group data; no overclaim.


## 2026-12-17 Route B30 integration (audited)
Files: `docs/agent_routeB30_report.md`, `scripts/routeB30_structural_checks.py`, `routeB30_audit.py`, `output/routeB30_*.json`.
- **RB107 (PROVED):** X_j^{3^{j-1}}∈K_j^α length 3^{j-1}; g_j≤3^{j-1}; B14 equivalence gives D_δ(R)≥1+floor(log_3(2R)) (2R≥3). Bounded D_δ branch empty; B13 D_δ(4,6,8,10)=3 consistent lower 2,3,3,3.
- **RB108 (PROVED construction/COMPT):** relator-split w_{j,a,ε}=Y_j^a X_j^ε Y_j^{-L} X_j^{-ε} Y_j^{L-a}, L=ord(Y_{j-1}), length2L+2, projects to 1 in W_{j-1}. j3 L5 len12 all10 nontrivial, 4/10 K_3^α fixed-point; j4 L35 len72 collapse Y_4^35=1; j5 L35 len72 all70 nontrivial, 28/70 K_5^α support fixed point ⇒ h_5≤72<81, g_5≤72, |K_5^α∩B_72|≥29. Base threshold M_j not universal full K_j^α. Arithmetic j7 candidate len632<729 not evaluated.
- **Audit:** RB107 projection and equivalence valid; RB108 word projection identity valid; exact finite tables checked. No subexp nonbase count/rate/shell; B gates open. Logged scope clarification in corrections.


## 2026-12-17 Route C19 integration (audited)
Files: `docs/agent_routeC19_report.md`, `scripts/routeC19_centralizer_cover.py`, `output/routeC19_centralizer_cover.json`.
- **C19-1 (PROVED):** finite Q, N normal, A≤N, x∈C_N(A): A≤C_N(x)⇒|x^N|≤[N:A]; hence d_N(L_R)≥|L_R∩C_N(A)|/[N:A], c_N≥|L_R∩C_N(A)|/([N:A]o_N). Uses neither |N'| nor lower-central terms; conditional SD if single A has bounded/slow index and exp(Ω(R)) mass in centralizer. Summation over multiple A not proved.
- **COMPT:** exhaustive abelian subgroups basilica L4 (3461), grig012 L4 (3444), gs3 L3 (764), a2t L2 (46); max abelian index4,4,3,3; best new bound grig012 R16 d_N≥24.75 vs global11.94/strat20.09/exact47, c≥3.09; basilica R16 16 ties; gs3 global |N'|71.67 stronger; a2t9 ties. All-n bounded-index/ball-mass GOAL.
- **Status:** o_{Q'}=4 residual dim2 unchanged; H2/H2-o; Basilica depth11 quotient7545 not certified; deep strata/C12-3 realization GOAL.
- **Audit:** class-size/index inequality valid; one-subgroup no double-count issue; finite tiny levels only; no overclaim.


## 2026-12-17 Route D15 integration (audited)
Files: `docs/agent_routeD15_report.md`, `scripts/routeD15_audit.py`, `output/routeD15_audit.json`.
- **D15-1 (PROVED):** GS3 rigid h=tATATATAtAtA (A=a^-1,T=t^-1) exponent sums (0,0) mod3 ⇒ h∈G′=K; regular branch K³≤K gives (h,1,1)∈K and arbitrary deep rigid copies.
- **D15-2 (COMPT):** level6 ord(h)=9; per branch 9 powers 3 cycle types; top-branch 9³=729 products 10 cycle types (multiset wall); no general obstruction/exponential family.
- **D15-3 (PROVED formal/COMPT/GOAL):** new candidate a3_094aa47880 A=(C,A),B=(B,A)σ,C=(B,A); T=BC^{-1} pure swap; w=acb²ca^{-1}b^{-2}c^{-2} formal sections (CBABBC^{-1}B^{-1}A^{-1}B^{-2},1) ⇒ w∈rist(0); orders levels5-14 2,2,2,4,8^6; GAP |G_n| 2^13,2^25,2^47; branch-0 rist sizes 2^5,2^11,2^21 n4-6; derived length3 n3-4. 2-group quotients verified n3-6 only (pro-2 all-n not proved; logged). Classification OPEN.
- **D15-4 (PROVED):** a2t_a15 all-level branch-pointwise fixing at level n ⇒ trivial level n-2 via positive word, T_a²=id (A24 Lemma1). Checked n4,5: 8 stabilizers/branch, 0 violations.
- **D15-5 (COMPT):** kernels K_n levels4,5 order8 C2^3 disjoint branch blocks (support4/8); R_n branch-0 order2 levels4-8, projects trivially to G_{n-1}, connecting maps trivial ⇒ transient rigid kernels; all-n decomposition/D6-D GOAL.
- **Audit:** D15-1 exponent sums valid; D15-4 proof valid; D15-3 formal sections exact, finite order through14 not all-n, pro-2 caveat logged; D15-5 finite n≤8. D gates open.


## 2026-12-17 Route B31 integration (audited)
Files: `docs/agent_routeB31_report.md`, `scripts/routeB31_*.py`, `output/routeB31_*.json`.
- **RB109 (PROVED/COMPT):** L_j=ord(Y_{j-1})=lcm odd integers5..j+3; Y_j^{L_j}∈K_j constant section b_{j+4}^{L_j}; nonidentity iff j+4 odd prime power; then g_j≤L_j (g5≤35,g7≤315), h_j≤2L_j+2; along prime powers L_j^{1/j}→e ⇒ limsup g_j^{1/j},h_j^{1/j}≤e. Checked j≤61 and W3-5.
- **RB110 (PROVED/COMPT):** exact single-block support formula w=Y^a c_ε Y^{-a}, c_ε=X^ε B^{-1}X^{-ε}B; fixed points X_D iff c1∈{3,4}; Y-orbit length L_j hits 2L_j/5 fixed points, disjoint orbits 4L_j/5. Exact j3 10/4,j5 70/28; j7 W6 orbits disjoint length315 each126 fixed ⇒ 252 commuting K7^α length632<729 ⇒ h7≤632, |K7^α∩B632|≥253,g7≤315.
- **RB111 (PROVED template scope):** subset products lower binomial; template subgroup upper min(2L log|A_m|, (R/(2L+2))log(4L+1)); sum O(√R(logR)^2)=o(R); not arbitrary K_j^α bound; no exp obstruction from RB108 templates.
- **RB112 (PROVED):** D_δ≥max(1+floorlog3(2R), max prime-power j with L_j≤2R) ⇒ (1-o(1))ln(2R); nonidentity kernel length≤R ⇒ f_j(R)≥f_{j-1}(R)+1 ⇒ D_f≥(1-o(1))lnR; coefficient obstruction c≤e, C≥1. No O(logR)/o(R) upper D_δ, no D_f=o(R), no shell counterexample.
- **Audit:** RB109 prime-power equivalence valid (odd non-prime-power factors covered); RB110 support/orbit formulas and finite checks vetted (orbit length uses coordinate orders; disjoint all-j not claimed); RB111 bounds valid template-only; RB112 PNT asymptotic/class-lift valid. No errors.


## 2026-12-17 Route D16 integration (audited)
Files: `docs/agent_routeD16_report.md`, `scripts/routeD16_*.py`, `output/routeD16_*.json`.
- **Convention correction (major, logged):** D15 formal section function correct standard wreath convention, but finite word evaluator reversed word. D15-3 true standard-convention w orders levels5-16 are 4,4,8,8,16,...,16 (not 2,2,2,4,8,...); group GAP data/formal sections unaffected. D16 verified sections vs extracted tree sections n5,6.
- **D16-1/D16-2 (PROVED/COMPT):** a3_094aa47880 all-n pro-2 (root image C2, kernel⊆G_{n-1}×G_{n-1}, induction); T pure swap; x=AC^{-1}=CA^{-1}=(T,1) order2; G=<A,x,T>, T normally generates; exact relation TgT=g^{-1}. w=(g,1) exact support; finite orders only.
- **D16-3/4/5 (COMPT):** exact GAP n3-5 orders 2^7,2^13,2^25; derived lengths3,3,4 (refutes ell≤3 at n5); ab C2^3,C2^3,C2^2×C4; R_n projection images 1,2,4,32 (R5→R4 surjective); supported commutator R=(u,1), ord_n(u)=8,16,32,64,128 n=8,10,12,14,16. Infinite order/rist still OPEN.
- **D16-6/7 (PROVED):** a2t_a15 z=xy^{-1}=(z,z,z)τ_z, z²=1; y=(y,y,zy)τ. All-n rist_G(v)={1}: g∈rist(v) fixes opposite top branch b pointwise; at level n D15-4 ⇒ g_n trivial level n-2; n=m+2 plus faithfulness ⇒ g=1. Strong: removes D-C infinite-rigid route for a2t_a15; does not decide tame/type-rich/solvable/VS.
- **D16-8 (COMPT/GOAL):** a2t kernels n3-5 C2^3 blocks recurrence n3-5; all-n open.
- **D16-9/10 (PROVED UNDER HYP/ PROVED):** GS3 infinite rist via regular branch K=G′ K³≤ψ(K), K infinite; Basilica infinite rist from C12-4 and G′ infinite. D-C rate/multiset obstruction/Basilica localization still GOAL.
- **Audit:** all-n pro-2 proof valid; minimal-level z² proof valid; trivial-rist proof valid; convention bug confirmed; finite GAP data exact; GS3 depends on standard regular-branch input. Logged D15 order correction.


## 2026-12-17 Route C20 integration (audited)
Files: `docs/agent_routeC20_report.md`, `scripts/routeC20_*.py`, `output/routeC20_*.json`.
- **C20-1 (PROVED):** H_{n-1}^d≤ψ(H_n) ⇒ maximal abelian index I_n≥I_{n-1}^d (normal K_n≈H_{n-1}^d; |A∩K_n|≤M_{n-1}^d; quotient injects into H_n/K_n). Basilica unconditional via C12-4: I_n≥2^{2^{n-3}}=2^{R/8} at R=2^n; base I4=4 exact (N4 order256, max abelian64, all 7 index2 nonabelian). Grigorchuk conditional over K=< (ab)^2>^G: I^K_n≥2^{R/8}, I^N_n≥I^K_n (I^K4=I^N4=4; N4 order512 max128; N_{n-1}² containment fails n4). GS3 conditional over G': I_n≥3^{R/27} at R=3^n (base I3=3, N3 order243 max81). Kills slow-index abelian branch; nonabelian A not excluded.
- **C20-2 (PROVED):** centralizer-rate criterion log|L∩C_N(A)|−log[N:A]−log o_N≥cR ⇒ c_N≥e^{cR} ⇒ SD/T; removes subexp-index restriction; missing metric access C20-R3.
- **C20-3 (PROVED MAJOR):** o_{Q'}≠4 for all finite 2-groups with nonabelian Q', combined C14-1 gives o_{Q'}≥8; closes p=2 o=4 open question with no order512 search. Proof: third lift s=t1t2 acts trivially on M; s² residue n12∈{z,z+w}, u(n12)=w≠0; [s²,t1]=[s,t1]^s[s,t1] maps0 in M contradiction. Module arithmetic/S5 identities checked.
- **Priority3 unchanged:** H2/H2-o separating depth; deep lower-central superlog factor; C12-3 non-p realization GOAL.
- **Audit:** C20-1 proof valid (only abelian A; exponential index does not kill C19 numerator); C20-3 algebra valid, conventions/signs mod exponent2; base certificates exact; note adversary prose pairs order 2^8/2^9 for N4 Basilica/Grig (max64/128), K4 both order256 max64; theorem unaffected. Logged slow-index abelian branch dead.


## 2026-12-17 Route B32 integration (audited)
Files: `docs/agent_routeB32_report.md`, `scripts/routeB32_*.py`, `output/routeB32_*.json`.
- **RB113 (PROVED MAJOR):** universal reduced length-18 relator r0=[X^3,u], u=YXYXY^{-2}: r0=X^3YXYXY^{-2}X^{-3}Y^2X^{-1}Y^{-1}X^{-1}Y^{-1}=1 in all W_j. Coordinate-action proof: ten X hit blocks reduce to five blocks Z,A1,A2,B0,B1; masks 33,66,132,520,272 local words freely trivial; mask0 Y-word bbBBbbBB =1; induction from X1^3=1. All 18 length18 W3 collision relators are cyclic r0±. Hence R_def(W_j)≤18 all j; ∩Rel(W_j) nontrivial; relator girth cannot lower-bound g_j. Checked exact W1-6 and coordinate d≤60.
- **RB114 (PROVED/COMPT):** each reduced word finite first-failure at exactly one kernel level ⇒ packing sum_{j≥2}(|K_j∩B_L|-1)≤2·3^L−2; exact fast hit-block first-failure test validated X3→2,Y5→3,X9→3,Y35→5,r0 law through60.
- **RB115 (PROVED):** support-size distinct conjugacy classes: f_{W_j}(R)-f_{W_{j-1}}(R)≥min(2L_j/5,floor(R/(2L_j+2))); total Theta(√R) (157 at1e5); polynomial, no D_f=o(R)/shell.
- **RB116 (COMPT negative):** [X3,v] 4372 words len≤7 and [P,v] 1456 len≤6; failures only early j2-5 or RB113 law consequences; no new short kernel words j≥6 in cutoffs.
- **Audit:** RB113 coordinate/mask algebra validated (not just scans; checked local free reductions and coordinate formulas; minor prose tuple typo in one pattern does not affect table/certificate); RB114 disjointness/packing valid; RB115 support invariant/new classes valid; RB116 finite negative. Logged RB67 lower-end vacuity.


## 2026-12-17 Route A27 integration (audited)
Files: `docs/agent_routeA27_report.md`, `scripts/routeA27_*.py`, `output/routeA27_*.json`.
- **GS3 CSP (PROVED COMPUTATIONAL CERTIFICATE):** 60 true relators in FR GuptaSidkiGroups(3) (bad0) ⇒ H surjects G; H_ab=C3²; Fox/metabelian module over Z[C3²] relation ideal closure matrix 567x9 SNF [1^5,3^4] order81 ⇒ |H'/H''|≤81 ⇒ |G/G''|≤729. Exact level3 G3 log3=(7,5,1) ⇒ G3/G3'' order729 ⇒ equality |G/G''|=729, St_G(3)≤G'', optimal (r≤2 excluded A11). G''/St3≅G3'' order3.
- **FG r=3 CSP (PROVED CERTIFICATE):** 14 true relators in FabrykowskiGuptaGroup (bad0); H_ab=C3²; Fox matrix 135x9 SNF same order81 ⇒ |G/G''|≤729; exact level3 logs(10,8,4) ⇒ G3/G3'' order729 ⇒ St_G(3)≤G''=K'; optimal r=3.
- **Grigorchuk (PROVED bounds/COMPT/OPEN):** 12 relators, exact Laurent Fox coordinates verified; mod C2³ closure 264 vectors SNF [1^20,2,2,2,4] order32 ⇒ |G'/G''|≤32, |G/G''|≤256. Exact levels4-6 |G_n/G_n''|=128; K4 logs8/4,K5 18/12. Hence 128≤|G/G''|≤256; St4≤G''/K' CSP OPEN. Early mod2 order16 shortcut invalid caught/withdrawn.
- **Binary a3 (COMPT/OPEN):** level8 orders a3_b A64,B128,C32,AB=AC=256 full cycles; a3_cc tested orders16 AB34 cycles; wpp orders; finite branching over G'' n4-6; solvable/VF/infinite OPEN, D'-NF conditional.
- **Audit:** Fox module direction upper bound valid; level3 exact quotient cross-checks; relators true in infinite FR; no circularity; invalid Grig shortcut logged in corrections. Major closures GS3/FG CSP.


## 2026-12-17 Route D17 integration (audited)
Files: `docs/agent_routeD17_report.md`, `scripts/routeD17_*.py`, `output/routeD17_*.json`.
- **D17-1/D17-2 (PROVED / conditional):** a2t_a15 c=[z,y] exact order3 all-n via c³ sections (c³, zc³z, c³), root id, minimal-level+faithfulness; root3 ⇒c≠1. Thus <z,s>≅S3, s=yzy^{-1}, and G=<z,y> is quotient of virtually free HNN H=<S3,y|yzy^{-1}=s>. If H→G faithful ⇒ G VF non-elementary/non-solvable/D-A′; injectivity OPEN, no unconditional VF claim.
- **D17-3/D17-4 (PROVED lemma/COMPT CERT):** finite section truncation exact order criterion; g depth9 sections empty level9 order16 ⇒ exact ord(g)=16; u depth15 empty level15 order128 ⇒ exact ord(u)=128. REFUTES D16 infinite-order suspicion (finite plateau); w and R finite rigid elements orders16/128.
- **D17-5 (PROVED lift/COMPT n≤6):** q_n=g(C^n g C^{-n}); w(A^n w A^{-n})=(q_n,1)∈rist(0) all n. n1-6 exact support depth2n+9, deepest swap CB^{-1} at2n+8; distinct n≤6; orders q1..q5=32,64,128,128,512 (q4=128 not256). Infinite rist/unbounded q_n/G infinite/solvable/VF OPEN.
- **D17-6:** C12-4 identities rechecked; multiset wall and B/B′≅Z² localization obstruction; D-C GOAL.
- **Audit:** c³ minimal-level proof valid; HNN quotient logic conditional only; finite truncation lemma valid fixed words; q_n certificate only n≤6; D16 order correction logged in corrections ledger.


## 2026-12-17 Route C21 integration (audited)
Files: `docs/agent_routeC21_report.md`, `scripts/routeC21_*.py`, `output/routeC21_*.json`.
- **C21-1 (CONDITIONAL S1-S3/COMPT):** Basilica structure S1-S3 verified n≤4, predicts order bits n≤6: Q_n≅Z_{2^{ceil(n/2)}}×Z_{2^{floor(n/2)}}; section image b-coordinate equality; ψ(N_n)/N_{n-1}² diagonal inversion in <a>; c_n=2^{floor(n/2)} ⇒ L_n=2L_{n-1}+floor(n/2), L_n/2^n→2/3, log|N_n|=(2/3+o)R. Product lift A_n rate3/8, index7/24, margin1/12R; A5 NOT maximal: exact level4/5 centralizer M5=8192=2^13 (rate13/32, index25/96, margin7/48R); C20-1 upper rate13/24 max gain5/12R. Route is ball-fraction threshold.
- **C21-2 (PROVED inequality/COMPT):** for arbitrary A≤N, A∩C_N(A)=Z(A), |C_N(A)|/[N:A]=|AC_N(A)|/|N|·|Z(A)|≤|Z(A)|; reduces nonabelian A gain to center. Centers: Basilica N4 Z4, Grig N4 Z4, GS3 N3 Z27; Basilica |Z1(N4)|=2 and under S3 |Z(N5)|=4; all-n open.
- **C21-3 (PROVED/computational):** exact free emitter identities; bidirectional BFS min lengths (a,ε)3 excess2,(Bab,baB)12 excess6,(Baba,baBa)14 excess6; restricted excess4k+2 model only; sampled A4 pairs 72/89 lifts≤32 at level5 (not asymptotic). Separating-depth: St_G(M) word first lands in K_n n>M ⇒ |w|≥min λ_n; conditional monotone λ and λ_n=2^{floor((n-1)/2)}, depth10 (λ10=32>16) separates B8; consistent 7543→7544→7545→7545; unconditional λ GOAL.
- **Audit:** S1-S3 conditional only; M5 correction valid under S3; inequality (15) re-derived valid (A∩C=Z(A)); free-emitter not group lower bound; separating indexing conditional; logged A_n nonmaximal correction.


## 2026-12-17 Route B33 integration (audited)
Files: `docs/agent_routeB33_report.md`, `scripts/routeB33_*.py`, `output/routeB33_*.json`.
- **RB117 (PROVED MAJOR):** local parity stability in A_m (m>2l+4 same parity; infinite models P_odd/P_even); exact-last-depth m(d)≥(d-1)/2 via nested hit masks; mask refinement strict steps give q len≤2L-2 exact depth J-3/J-2. Theorem every non-law reduced length L has first failure J(w)≤4L+4. Proof detail patched: untouched mask via product growth |Ω_{J-3}|≥151200·5^{J-9}>L under J>4L+4. Consequences: law decidability at level4L+4 and truncation stabilization; g_j≥ceil((j-4)/4) first all-level linear lower; D_δ(R)≤8R+5=O(R); W_j relators length≤18 exactly 18 r0± for j≥3; singleton-mask obstruction. Checked 118586 stability pairs, BFS table, no short laws len≤6, r0 trivial level76.
- **RB118 (PROVED mechanism/COMPT):** conjugate fixed-point split gives single-block K_j^α at reachable fixed point length≤2r+L0; fixed-point supports commute with X. BFS counts: j3 12/12 dist5 cost22; j5 672/672 dist20 cost112; j7 60480/60480 dist59 cost750. Binomial lower bounds huge fixed-level (j7 R1e6 ln≥6464.7 vs174.7); exact W5 split/conjugate verified; j7 seed cited. Saturates fixed j; no asymptotic counterexample/upper bound.
- **RB119 (COMPT):** lamplighter Q5-10 shell ratios1 via diameter saturation.
- **Audit:** RB117 proof valid after growth patch; RB118 conjugation algebra valid, finite BFS exact, j7 W7 not built; RB119 diagnostic only. Logged untouched-mask detail correction.


## 2026-12-17 Route A28 integration (audited)
Files: `docs/agent_routeA28_report.md`, `scripts/routeA28_*.py`, `output/routeA28_*.json`.
- **Grig St4≤G'' (PROVED CERT MAJOR):** exact Lyndon relation module K=ker(Z[C2³]^3→Z[C2³]) rank17; J full Fox of 10 true relators (base+sigma, IsOne bad0); SNF of 80×24 matrix rank17 invariants [1^14,2,2,4] order16 ⇒ |K/J|=16=|H'/H''| ⇒ |G/G''|≤8·16=128. Level4 |G4/G4''|=2^(12-5)=128 ⇒ equality, |G'/G''|=16, St4≤G''; level3 order64 excludes St3≤G'' ⇒ r=4 optimal. Supersedes A27 order32 bound.
- **Grig K′ CSP (PROVED CERT MAJOR):** Index[G,K]=16, K=preimage K4. 14 true relators base+sigma+sigma²; RS 48 Schreier gens 15 trivial 33 basis (free rank33); 224×33 SNF [1^30,2,4,8] order64 ⇒ |K/K′|≤64. Exact level5 K5/K5′ order2^(18−12)=64 ⇒ |K/K'|=64, |G/K'|=1024=|G5/K5'| ⇒ St5≤K′; GAP St4 not≤K5′, St3 not≤K4′ ⇒ r5 optimal. Distinguishes St4≤G'' vs not≤K′.
- **Binary a3 (PROVED all-n/COMPT/OPEN):** full-cycle criterion root-swap g full 2^n-cycle iff s1s0 full 2^{n-1}; mod2 map M. a3_b epsilon=y+z M cols A110,B011,C000; only v=(1,1,0),(1,0,1) with all iterates epsilon1 (and k0), M swaps them ⇒ AB,AC full cycles all n, ord_n=2^n, infinite order. Finite orders n≤12 pattern. a3_cc epsilon=y M same cols A/B/C; no admissible v ⇒ no all-n full-cycle element; finite orders pattern n≤12. Solvability/VF/ell/branching OPEN.
- **Audit:** Lyndon module direction valid (K saturated rank17, torsion of Z^24/J =K/J); relators true; RS trivial gens removed/free rank match; K preimage check; finite level quotient exact; full-cycle parity proof valid; no circularity. A27 correction logged.


## 2026-12-17 Route C22 integration (audited)
Files: `docs/agent_routeC22_report.md`, `scripts/routeC22_*.py`, `output/routeC22_*.json`.
- **C22-1/2/3 (PROVED ALL-n MAJOR):** exact infinite section image H=ψ(St_B(1))={(u,v):β(u)=β(v)} from Schreier generators b,x=a^-1ba,a² sections (1,a),(a,1),(b,b); K=kerβ normally generated by a. S1 all n: Λ_n=π(St_B(n))=2^{ceil(n/2)}Z×2^{floor(n/2)}Z, Q_n≅Z_{2^{ceil(n/2)}}×Z_{2^{floor(n/2)}} (recurrence (p_n,q_n)=(2q_{n-1},p_{n-1})). S2/S3 all n via C12-4 N_{n-1}²≤ψ(N_n) and c=[a,b] class ((1,0),(-1,0)): equal-b pairs and diagonal-inverse D; c_n=2^{floor(n/2)}; L_n=2L_{n-1}+floor(n/2), L_n/2^n→2/3. All C21 rates unconditional.
- **C22-4 (PROVED ALL-n):** Basilica center C_{G_n}(N_n)=Z(N_n), |Z(N_n)|=4, |Z(G_n)|=|H_n|=2, H_n={z∈Z(N_n):[z,a_n]=1}, Z(G_n)=H_n⊆N_n n≥4; ψ(Z(N_{n+1}))=H_n×H_n. Base n4 GAP certificate; induction N_{n+1}=K<c>, sections c=(bab^-1,a^-1), conjugation formulas (15), root-swap inversion on cyclic D order≥4. Kills A=N center route; proper A centers open.
- **C22-5 (PROVED/COMPT/CONDITIONAL):** downward inequality |g|_G_n≥|g0|+|g1|; iterates |g|≥sum leaf distances; ball fraction ≤Pr(Σ D_i≤R) with A4 leaf mean11.53; tends1 no obstruction. Exact G5 BFS certificate: |G5|=2^23, diameter36, |B32|=8383406 (0.99938), all A5 4096 elements distance≤32 (histogram), A4² lift excess max8 mean2.5806. If uniform E_k≤9 all k (or S≲0.59), Chernoff gives ball fraction exp(-(rate(16-K)+o)N) beating 1/12 margin (K=8 loss0.0423 bits/R; K=9 0.0662), positive C20-2 rate c≈0.0284R/0.0119R nats. All-n E_k and strict ball threshold GOAL.
- **Audit:** C22-1 normal-closure/sections valid; S1 recurrence reverse inclusion uses H surjectivity; S2/S3 exact; center induction valid incl inversion nontrivial p_n≥4; downward inequality valid; Chernoff table arithmetic checked; level5 BFS 70MB single-thread light. Priority3 unchanged. C21 conditional/emitter notes updated in corrections.


## 2026-12-17 Route B34 integration (audited)
Files: `docs/agent_routeB34_report.md`, `scripts/routeB34_*.py`, `output/routeB34_*.json`.
- **RB120 (PROVED):** RB118 product-sum expression over levels is o(R) (T=2R). Exact N_j*=(j+3)!/60, L0_j=2L_j+2, elementary L_j≥e^{c0 j}, threshold J_T logJ_T+c0J_T=logT; per-level binomial bound by N_j*,K_j; sums j≤J and j>J both o(T). Numerical U(R)/R falls0.2477→0.000644 R1e3→1e12, S_lb/R0.1123→5.4e-7. Scope only RB118 expression not arbitrary K_j^α. Audit: Stirling equality typo jlogj-j+O(logj) vs report jlogj+O(logj); proof uses valid upper, logged.
- **RB121 (PROVED/COMPT):** sharper same-parity stability m>l+5 (prefix b-factorization supports width≤l+2<period); cert 691112 pairs; cross-parity first diff len8. Exact-depth BFS radius30 m(d) table unchanged. PROVED h=2 kernel lemma: must share mask all trivial levels ⇒ local identity in A_5..A_{j+3}; exhaustive h=2 len≤48 kernels only levels2(6),3(7),5(37:XY^{-35}X^{-1}); g4∈[21,27],g5∈[21,35],g6∈[21,243].
- **RB122 (PROVED partial/COMPT):** small-X sector reduced words form Y^{a0}X^{e1}...Y^{ah}, count≤2^{2h+1}C(L,h); total kernel words length≤2R with≤H X ≤exp(O(HlogR)); H=o(R/logR) gives global exp(o(R)), not cR product bound due O(R) active levels and large-X sector untouched. DP L14 ratio0.1046 unchanged; lamplighter ratios1.
- **Audit:** RB120 upper-bound direction and asymptotics valid despite equality typo; RB121 threshold proof sketch sound and h=2 lemma valid; RB122 count valid partial only. Logged typo correction.


## 2026-12-17 Route D18 integration (audited)
Files: `docs/agent_routeD18_report.md`, `scripts/routeD18_*.py`, `output/routeD18_*.json`.
- **D18-1/2 (PROVED MAJOR):** a2t_a15 u=c^{-1}y=yzy^{-1}zy root τ_z sections (u,zu,u); literal [z,u]=c³⇒[z,u]=1; (zu)²=u²; u² root id sections all u² in G; minimal-level+faithfulness ⇒u²=1; u exact order2. In H, u infinite (no y^-1/Britton pinch) so u²∈ker(H→G), H→G NOT injective. G quotient of virtually free non-elementary A=H/<<u²>>≅<S3,u|u²=1,[z,u]=1>≅S3 *_<z> V4 via y=cu; <c,u>≅C3*C2. A→G injectivity OPEN.
- **D18-3 (COMPT):** canonical amalgam normal forms; section preserves syllable length/start; reverse BFS k≤28 229362 states zero kernel candidates; all-n injectivity GOAL.
- **D18-4/5 (PROVED ALL-n MAJOR):** support depth sd(XhY^{-1})=d+2 for nonidentity h depth d via single-letter last-two-digit automaton rule; Fin_d subgroup. θ_n=C^n g C^{-n}, q_n=gθ_n: group support depth exact 2n+9 all n (upper Fin_{2n+9}; lower group product with θ_n depth; formal sections at depth lower give nonidentity BC^-1/CB^-1). q_n distinct; w_n=(q_n,1)∈rist_G(0) all n distinct ⇒ rist_G(0) infinite torsion and G infinite. (Audit note: invariance uses formal-empty upper + evaluated nonidentity lower/group-product, not just formal sd difference.)
- **D18-6/7 (COMPT/GOAL):** q_n orders n1-6 32,64,128,128,512,1024; exact depths; 405 tests. Unbounded orders/VF/solvability open; D-C obstructions/multiset/B/B′ unchanged, new a3 infinite-torsion-rigid candidate.
- **Audit:** u² proof valid independent of finite truncation; Britton noninjectivity valid; amalgam normality valid; support-depth lemma reviewed and valid (group-depth invariance clarified); scan finite; D-C no overclaim. Logged D17 HNN correction.


## 2026-12-17 Route A29 integration (audited)
Files: `docs/agent_routeA29_report.md`, `scripts/routeA29_*.py`, `output/routeA29_*.json`.
- **a3_cc (PROVED MAJOR):** S=BC^{-1} pure root swap S²=1; h=CA^{-1}=(S,p), p=AB^{-1} root-swap s1s0=h; order recurrence E_n(h)=1+E_{n-2}(h), bases E1=0,E2=1 ⇒ ord_n(h)=2^{floor(n/2)}, ord_n(p)=2^{ceil(n/2)} all n ⇒ infinite order. w=A S C^{-1}S=(h,1), SwS=(1,h); disjoint support => <w,SwS>≅Z² ⇒ NOT virtually free. Self-replicating via branch0 sections C,B,AB from A,C,B² ⇒ level-transitive all n.
- **a3_b (PROVED MAJOR):** parity full-cycle criterion applies to every word parity (1,1,0)/(1,0,1) ⇒ p=BA^{-1},q=CA^{-1} full 2^n-cycles all n. wb=A B^{-1}A C^{-1}=(hb,1), hb=BC^{-1}=(p,q) ⇒ ord_n(hb)=2^{n-1}, ord_n(wb)=2^{max(n-2,0)} n≥2 ⇒ infinite order. B wb B^{-1} gives disjoint infinite-order copy ⇒ Z² ⇒ NOT virtually free. Self-replicating via sections B,BC^{-1},BA ⇒ level-transitive all n.
- **COMPT/GOAL:** exact GAP ell_n=1+floor(n/2) n≤9 both (n8/9 derived logs); solvability/all-n ell/branching OPEN. Basilica level8 derived logs [174,166,156,134,96,16,0] ell8=6; ell_n=ceil(2n/3) n≤8; PROVED reduction P_n=π0(B_n') quotient, ell_n≥1+ell(P_n); sufficient ell(P_n)≥ceil((2n-3)/3) all n ⇒ WB-R; P_n ell 2,3,3,4 n4-7 verifies bound; all-n (*) GOAL.
- **Audit:** S pure swap and h,p,w section identities vetted; recurrence bases/convention valid; Z² injectivity/disjoint support valid; non-VF argument valid; self-replicating transitivity valid; Basilica projection reduction valid; finite GAP data only. No errors.


## 2026-12-17 Route C23 integration (audited)
Files: `docs/agent_routeC23_report.md`, `scripts/routeC23_*.py`, `output/routeC23_*.json`.
- **C23-1 (COMPT CERT / REFUTES E_k≤9):** E4*=4 hist {0:20,2:39,4:5}; E5*=8 hist {0:725,2:1831,4:1216,6:274,8:50}; excess8 pairs all one-coordinate identity. Level6: w5=(ab)^16∈A5 d5=32; T=(0,w5,1) pair(w5,1); exact A* on G6 section-pair graph admissible downward/root-swap heuristics, cap f≤46 exhausted 1,056,920 popped not capped ⇒ d6≥47; greedy valid word length48; abelianization parity even ⇒ d6=48 exact ⇒ E6*≥16. Uniform E_k≤9 hypothesis FALSE at k6; partial weighted S≥0.5 vs integer grid threshold0.5625 not refuted; E_k=2^{k-2} conjecture k≥4 GOAL.
- **C23-2 (PROVED UNDER HYPOTHESES):** A5-leaf Chernoff criterion: if Σ_{k≥6}E_k/2^k≤0.5 then leaf avg threshold16 rate1.75838<allowance1.84839 (bits loss0.079275<1/12 margin0.00406) ⇒ positive C20-2 rate. Average-excess Markov criterion Σ_{k≥5}e_k/2^k<0.279297 (or A5 base Σ_{k≥6}e_k/2^k<0.198654) ⇒ E|W|<R constant positive ball fraction. Depth n-5 downward bound mean0.801346R no obstruction; max|A6|>64 open; all-n criteria GOAL.
- **C23-3 (COMPT/audit):** geodesic beta intervals contain0 all A5 diagnostic; positive monoid all G5; short lifts; C21 helper pair_ops bug omitted root parity, corrected BFS reproduces lengths3,12,14; numerical C21 values survive, helper not reused. Priority3 unchanged.
- **Audit:** A* heuristic admissibility and exhaustion certificate checked (JSON d6=48 excess16); parity argument exact via abelianization; E6 lower bound only; weighted not refuted correctly caveated; new Chernoff/Markov arithmetic checked. Logged C22 E_k≤9 refutation and C21 helper bug.


## 2026-12-17 Route C24 single-target audit (GOAL)
Files: `docs/agent_routeC24_report.md` only (no compute). Target C23-2 average-excess Markov gate. Proved elementary lifts (a^m,1)=a^{-1}b^m a overhead2, (b^m,b^m)=a^{2m} overhead0, c=[a,b] overhead0; general pairs need β-aligned geodesic representatives and control of unmatched a-conjugates, not provided by S1-S3. Extremal (w5,1) isolated contribution ~9.5e-7 to e6 if unique; no average bound or obstruction. Two further main-thread attempts (β-fibre/geodesic control; word-volume/equidistribution in A_k) also lack all-n inputs. Gate remains GOAL; report accurate, no overclaim.


## 2026-12-17 Route C25 hourly single-gate integration (audited)
File: `docs/agent_routeC25_report.md`, `scripts/routeC25_n4_abelian.py`.
- **Attempts1/2 (FAILED closure, reductions):** L_n:N_{n-1}²→N_n isomorphism, A_n≅A_4^{2^{n-4}}; telescoping m_k=2m_{k-1}+e_k gives average criterion=limsup m_n/2^n<1; peeling needs geodesic suffix/equidistribution; Markov limsup<1-δ⇒constant ball fraction; quotient transfer operator missing.
- **C25-1 (PROVED ALL-n/COMPT):** base G4 exact A4 maximal abelian/self-centralizing N4 (order64), |C_G4(A4)|=128 quotient by a². C_n=C_{G_n}(A_n), C^N_n=C_{N_n}(A_n): |C^N_n|=2^{E_n}, E4=6, E_n=2E_{n-1}+1_{n odd}, |C_n|=2|C^N_n|, E_n/2^n→5/12. C20-2 margin improves to1/8 bits if centralizer-coset ball fraction≥2^{-(ε+o)R}, ε<1/8; caveat C^N_n larger than A_n by rate1/24. λ_n^B monotone side lemma.
- **Audit:** centralizer recurrence parity counting at n5/6 checked; base certificate exact; caveat correct; no overclaim. C-MH2a sharply reduced, not closed.


## 2026-12-17 Route C26 hourly single-gate integration (audited)
File: `docs/agent_routeC26_report.md` (light G4 base compute).
- **C26-1 (PROVED structural/COMPT/GOAL):** two-coset recursion U_n^eps in C_n (even: sections U_{n-1}^eps²; odd: U0²/U1² for U0 and cross for U1); mean equations with nonnegative excess; μ4^0=11.53125, μ4^1=11.625, μ6? lower μ_n^0/2^n≥0.72363; (w5,1) in 00 branch ⇒e6^00≥16 no uniform bound. Explicit γ_m powers ρ_m=a_m^k (even)/b_m^k (odd), k_m=2^{floor(m/2)-1}, exact distance k_m; odd flips τ_m=a^{-1}b_m^k a b_m^k∈C^N_m\A_m with 2^r≤d≤2^r+2; quotient C^N_n/A_n order2^{F_n}, F_n/2^n→1/24 independent bits; local cost 1/6 heuristic only; λ_n unresolved.
- **Audit:** parity recursion checked n4/5; τ section identity and class0 valid; quotient recurrence checked; heuristic correctly caveated; no closure. C-MH2a remains GOAL.


## 2026-12-17 Route D27 hourly D-A′ integration (audited)
File: `docs/agent_routeD27_report.md` (inline light compute).
- **D27-1/2/3 (PROVED all-n reductions):** root map φ:A→S3, A=N⋊S3 index6, N=C2*C2*C2=<w0,w1,w2> via Kurosh/χ; ker(A→G)⊂N. Exact section transducers T0,T1,T2 on reduced N-words length-preserving involutions/block swaps; section root trivial iff symbol count even; kernel elements correspond to nonempty reduced N-words whose entire Γ-orbit lies in S_m (all symbol counts even). COMPT m≤10 3 prefix orbits none in S_m; order data. Conj D27-4 Γ transitivity all m would prove A→G injective and resolve a2t_a15 VF/non-solvable/D-A′; all-n open.
- **Audit:** free-product/Euler char reduction valid; section table verified against D18 states; parity/block-swap equivalence valid; computational limits correctly labeled GOAL. D-A′ remains open but sharply reduced to finite combinatorial transitivity.


## 2026-12-17 Route D28 hourly D-A′ integration (audited, major closure)
File: `docs/agent_routeD28_report.md` (light inline checks).
- **D28-1 (PROVED ALL-m MAJOR):** Γ=<T0,T1,T2> transitive on C01/C02/CC all m≥2. Prefix equivariance; local-toggle lemma; explicit toggle families: CC alt(1,0;m-1)2 via T0 (base1 via T2), C01 0alt(1,2;m-2)0 via T1 (base01 via T2), C02 0alt(2,1;m-2)0 via T1 (base02 via T0); induction by conjugating toggle. Explicit words outside S_m each even class (split m mod4); S_m empty odd m. Thus no Γ-orbit⊂S_m.
- **D28-2 (PROVED):** D27-3 ⇒ N→G and A→G injective all-n; G≅A=S3 *_<z> V4 virtually free, non-elementary (<c,u>≅C3*C2), non-solvable. With D16-7 trivial rigid stabilizers, a2t_a15 positively resolves D-A′ sharp test case.
- **Audit:** toggle representative fix/parity/conjugacy induction checked algebraically; outside-S_m witness counts checked; no finite truncation; D27-1..3 assumptions all PROVED. Major closure of D-A′ test, general D-A′ theorem still open.


## 2026-12-17 Route C29 hourly single-gate integration (audited)
File: `docs/agent_routeC29_report.md` (light arithmetic).
- **Attempts:** register-scheduling lemma; C26 local1/6 + lower0.7236 leaves0.1097R ancestor localization budget, linear-depth per node fatal without shared traversal. Sharpened μ5^0 using C23 exact e5^00=2.580566: μ5^0≥24.446533, ratio≥0.763954. Low-distance A4 subset S={d≤12}, |S|39, mean370/39, density loss0.086329<1/8, base ratio0.592949, excess budget0.40705R; conditional Markov closure of C-MH2a if S_n average excess below budget uniformly. Table arithmetic checked; no all-n lift bound/closure.
- **Audit:** equations/entropy formula correct; caveat not to add full1/6 to sharpened level5; no errors. C-MH2a remains GOAL.


## 2026-12-17 Route A31 hourly WB-R integration (audited, major closure)
File: `docs/agent_routeA31_report.md` (light inline GAP m3-6).
- **Theorem A31 (PROVED ALL-n MAJOR):** Basilica WB-R ell(G_{n+3})≥ell(G_n)+2 all n; projection bound ell(P_n)≥ceil((2n-3)/3) n≥4; ell(G_n)≥ceil(2n/3) lower bound. Proof: K_m=kerβ_m, L_m=<a_m²,N_m> normal; P_n=K_{n-1} via S3 and N_{n-1}² correction; commutator formula ψ([a_m,n])=(b y b^-1 x^-1,xy^-1) gives N_{m-1}⊆π0(K_m') and class a² from (-a,a) ⇒L_{m-1}⊆π0(K_m'); normality + [a_m²,n] first section [b,a] ⇒N_{m-1}⊆π0(L_m'); derived chain; base n1. Light GAP m3-6 matches equalities. No equality/upper claimed.
- **Audit:** L_m normal/inside St1 valid; formula convention matches C22 c; exact S2 correction valid; normality of image H valid; derived-length chain and bases checked; proof noncircular. WB-R resolved.


## 2026-12-17 Route A32 hourly A-O3 binary integration (audited)
File: `docs/agent_routeA32_report.md` (light GAP degree<=64).
- **A32-1 (COMPT CERT/GOAL):** supported A29 words nontrivial in G5/G5',G6/G6' ⇒ not in G'; finite derived section structure data n5,6. If ell(R_n)≥ell(G_{n-1}) all n≥3 then ell_m≥1+floor(m/2) all m ⇒ non-solvable; holds R4,R5 only.
- **A32-2 (COMPT CERT/GOAL):** G' not regular branch over itself (pairs [A,B],1 absent levels5,6); H=<<h>> vs K=<<u>>: ψ(K)≥H×H, H_n≠K_n n4-6 ⇒K≠H; H not branch over itself n5,6. Other finite-index branching/solvability/all-n ell OPEN.
- **Audit:** one-way nonmembership/naturality valid; conditional ell induction valid; branching contradiction naturality valid; finite data labeled. No errors.


## 2026-12-18 Route C30 hourly C-MH2a integration (audited)
File: `docs/agent_routeC30_report.md` (light G4/existing data).
- **C30-1 (COMPT/CONDITIONAL/GOAL):** G4 geodesic b-weight unique histogram {0:1,2:4,4:14,6:20,8:25}, matches C23 one-coordinate excess histogram. Conditional SCHED+Variance criterion: Cauchy excess tail≤0.106694√(2C)+c0/16; c0=2 leaf-var margins S26 .1089,S27 .1094,S32 .0488,S39 .0100. Subset tradeoffs: min admissible |S|=26 eps.122889 budget.480769 margin.002111; A5 base no better; quotient bits cost≥3 vs leaf~2.48; U4^1 mean11.625. Sparse worst cases no average obstruction; no variance lower bound. SCHED c0, Var≤C2^{m-4}, all-n lift bound remain GOAL. C-MH2a not closed.


## 2026-12-18 Route C31 hourly C-MH1' integration (audited MAJOR)
File: `docs/agent_routeC31_report.md`, `scripts/routeC31_lambda_check.py`.
- **C31-1..6 (PROVED/COMPT/GOAL):** finite λ_n monotonic; explicit kernel words w2k=b^{2^{k-1}}, w2k+1=a^{2^k} (C31-2 proof patched using actual orders p_n,q_n recursion); abelianization lower bounds; B' one-coordinate excess+2; β_n≥2n-4, β11≥18; λ11≥18>16 ⇒ St_B(10)∩B_16={1}, depth10 separates B8 and certifies exact |B8(B)|=7545 with C18 count. Exact λ_n proved n2-8,10; COMPT λ9=16; n≥11 18≤λ11≤32 open; all-n formula/H2 remain GOAL.
- **Audit:** monotonicity via infinite downward inequality valid; β recurrence sections/abelianization valid; C31-4 equality classification checked; patched C31-2; logged exact7545 status update.


## 2026-12-18 Route A33 hourly A-O3 integration (audited)
File: `docs/agent_routeA33_report.md` (light GAP degree<=128).
- **A33-1 (PROVED ALL-n):** D_{n-1}=G_{n-1}'≤Q_n=π0(D_n)≤G_{n-1}; commutator section words force quotient cyclic via relations; implies ell_{n-1}-1≤ell(Q_n)≤ell_{n-1}; A32 hypothesis automatic on growth steps ell_n=ell_{n-1}+1, only plateaus open. n7 computational data and fiber observations. No all-n closure/solvability; plateau OPEN.
- **Audit:** normal-generator section argument valid; quotient substitutions B=A=C valid; self-replication used correctly; finite data labeled. No errors.


## 2026-12-18 Route C32 hourly C-MH2a integration (audited)
File: `docs/agent_routeC32_report.md` (light G4/BFS diagnostic).
- **C32-1 (PROVED partial/COMPT/GOAL):** signed b-exponent invariant beta_b(P)=beta_b(Q) for even-parity free register lifts (obstruction (1,bb)); c0≥2 necessary via (a,1); free root BFS len11 74057 pairs residual≤2; G4 joint check; ideal variance recursion diagnostic S26/S27 stable ~2.5-2.8, S39 rises to9.94 (not proof; missing overhead0.44385). No all-m SCHED/variance bound/obstruction; C-MH2a GOAL.
- **Audit:** invariant proof valid; witness/caveats correct; ideal recursion labeled diagnostic; no overclaim.


## 2026-12-18 Route B36 hourly B-G4 integration (audited)
File: `docs/agent_routeB36_report.md` (light mod-5 enumeration).
- **RB127 (PROVED necessary/COMPT):** K_j^α element constant on X_{j-1} orbits with special orbit twist; orbit sizes3^{k}, fixed points (j+3)!/60. E=0 support orbits≤h; h≤5,j≥3 => fixed points only. Nonzero E h≤4 ⇒ lcm o_m|E ⇒j=O(logL), contribution O((logT)^2)=o(T). h4 E0 mod5 census matches1040/190; fixed-hit histogram gives66/190 cannot contribute; 124 unresolved.
- **RB128 (PROVED):** J>L+3 forces mask refinement at J or J-1 via RB121; J≤4L+4/m(d) bound unchanged. h≥6 4420 patterns; direct counting/D_f route no cR; B-G4 OPEN. B35 full audit still pending; B36 cites B35 counts reproduced independently.


## 2026-12-18 Route D29 hourly D-C integration (audited)
File: `docs/agent_routeD29_report.md` (inline light compute).
- **D29-1..8 (PROVED partial/COMPT/GOAL):** a3_094 simplified presentation T pure swap, P=CA^{-1}=(T,1) rigid involution, A=(PA,A); pro-2 power collapse powers depend v2(k), q_n powers≤2n+10 types; explicit q_n independent decoration count exp(O(R^{2/3})) via multiset N(c)=O(c^d)⇒exp(O(R^{(d+1)/(d+2)})); q_n orders reproduced n1-6, n7 timeout; GS3 reduction to local H5/linear localization; Basilica B' localization blocked; D-C exact missing local exponential variety implication. D-C OPEN.


## 2026-12-18 Agent G1r hourly F8-H8 integration (audited)
File: `docs/agent_g1r_report.md` (light finite checks).
- **G1r (REFUTED scope/PROVED/COMPT):** literal level-local F8-H8 m=1 refuted by 3-state degree-7 A7 automaton g1=(06)(23),g2=7-cycle, a section a at0 only; |G1|=2520,B8=554,B7=308,beta.78965,ratio1.7987,sat.21984,E_cl9; ord(a_m)=2^m non-finite. Fails m2/global H8. H8⇔K∩B8=1⇔π injective B4; not injective B8/|B8|≤B4(P)²; E_cl≥E_P; root screens E_P6-9 possible; global-H8 short-presentation criterion; safe R2 E_P≥17⇒E_cl≥17. m≥2/global delayed/tight branches GOAL.
- **Audit:** A7 computations/finite tower recursion valid; scope caveats honest; H8 bound correction accepted. Logged F8-H8 level-local scope correction.


## 2026-12-18 Route B37 hourly B-G1 integration (audited)
File: `docs/agent_routeB37_report.md`, `scripts/routeB37_shell_check.py`.
- **RB129/RB130 (PROVED UNDER HYP/COMPT/GOAL):** class-split witness k∈K_D length≤2|t|+2R; SCP(C)⇒g_D≤2(1+C)R⇒D_f≤floor(8(1+C)R+4); plus g_j≥φ(j), φ/j→∞ ⇒D_f=o(R) (polynomial girth gives O(R^{1/(1+η)})); RB117/RB128 only linear, B35 R8 split with g4>20 shows longer conjugator needed. SCP(C) at R8+B35 data ⇒C≥5/16. Basilica finite shell ratios>1 depths3,4; adding machine warning. B-G1 OPEN.
- **Audit:** witness reduction/conditional bounds valid; B37.4 relies on B35 reported exact data (B35 full audit pending); computational finite only. No errors.


## 2026-12-18 Route B38 hourly B-G2 integration (audited)
File: `docs/agent_routeB38_report.md` (light inline BFS).
- **RB138 (PROVED/COMPT/GOAL):** exact-depth dichotomy improves constant branch L≥d-2 but strict decrease keeps m(d)≥min(d-2,1+m(d-1),1+m(d-2)); induction still linear (d-1)/2, J≤4L+4,g_j≥ceil((j-4)/4),D_δ≤8R+5 unchanged. g_j superlinear⇒D_δ=o(R), exponential⇒O(logR). Tuple BFS reproduces m table; h-decomposition isolates h4/h≥6; no g4-6 tightening. B-G2 OPEN.
- **Audit:** recurrence/induction valid; D_delta implication valid; BFS finite diagnostic. No errors.


## 2026-12-18 Route A34 hourly A-O3 integration (audited)
File: `docs/agent_routeA34_report.md`, `scripts/routeA34_checks.g`.
- **A34-1 (PROVED ALL-n/COMPT/GOAL):** S_n=π0(Q_n')≥Q_{n-1}'≥D_{n-2}' ⇒ell(S_n)≥ell_{n-2}-2, ell(Q_n)≥ell_{n-2}-1 all n≥4; final +1 open. n8 data Q8 ell4=ell6; A32 hypothesis verified n4-7; S_n/M_n logs match ell(D_{n-2}); b normal generator x=cbAA finite n5-8. No all-n closure/solvability.
- **Audit:** section derived-image argument valid; A33 containment application/indices valid; degree128 data labeled computational. No errors.


## 2026-12-18 Route C33 hourly C-MH2b integration (audited)
File: `docs/agent_routeC33_report.md` (light GAP/Python).
- **C33-1 (PROVED/COMPT):** W=C_p wr C_{p^e} lower-central uniserial γ_k=J^{k-1}V, strict factors order p; non-p Q=W⋊C2 stabilized caveat. Route1 ternary depth2 order162 p3m3 finite-state o2,Q'=G; no all-e realization. **C33-2 (PROVED):** Q_s=D_{2^s} wr C2 s≥4: |Q|=2^{2s+1},|N|=2^{2s-2},o_N=8,|N'|=|Q|/64=max inner class; order512 GAP cert; order128 hits tiny. o=8 alone no obstruction; tower/deep strata OPEN.
- **Audit:** lower-central/derived computations valid; caveats honest; no errors.


## 2026-12-18 Route B39 hourly B-G4 integration (audited)
File: `docs/agent_routeB39_report.md` (light C/Python censuses).
- **RB139 (PROVED partial/COMPT/CONDITIONAL/GOAL):** h4 E0:112 pair patterns killed exponential via adjacent pair+RB123 persistence,8 block4 split killed, residual28 mod35; h6:3600/4420 killed, RB127 removes276, residual544; nonzero-E fixed-h sector O_h(log²T); parity-law-like separation; conditional m(d)≥c d^{1+η} fixed-h product O_h(T^{1/(1+η)}logT). Large-h/uniform/m(d) open; B-G4 GOAL.
- **Audit:** persistence lcm/nonzero middle argument valid; finite mod censuses computational; conditional constants nonuniform correctly caveated. No errors.


## 2026-12-18 Route D30 hourly general D-A′ integration (audited)
File: `docs/agent_routeD30_report.md`, `scripts/routeD30_scan.py`.
- **D30-1/D30-2 (PROVED conditional/COMPT/GOAL):** binary LT self-similar finite-rigid K_i=G ⇒ VF non-elementary impossible by Euler char 2χ(G)=χ(G)/|R0|; VF⇒VS. Missing M1 proper K_i, M2 non-VF non-solvable; profinite rigid filtration lifting L1/L2. Small 2/3-state binary raw scan patterns/proper K examples. General D-A′ OPEN.
- **Audit:** Euler characteristic argument valid; scan raw/computational; caveats honest. No errors.


## 2026-12-18 Route C34 hourly C-MH2a integration (audited)
File: `docs/agent_routeC34_report.md`.
- **C34-1..4 (PROVED/COMPT COR/GOAL):** mixed nonabelian A_n^mix with center rate3/8, index64; full centralizer recurrence f_n=f_{n-1}+E_{n-1}+1odd rate5/12 ratio1/8; level5 F5⊂A5 gives d_N5≥16; center-domination inequality subexp [A:Z] reduces to abelian center. Exponential-[A:Z]/all-n ball access/H2 open; no closure.
- **Audit:** direct product leaf expansion, centralizer parity recurrence, level5 containment, inequality (7) valid; caveats honest. No errors.


## 2026-12-18 Route D31 hourly D-C integration (audited)
File: `docs/agent_routeD31_report.md` (inline light compute).
- **D31-1..8 (COMPT/PROVED/GOAL):** a3_094 finite-level commutator types/support depth retained; P_m telescope pair types10/budget18; ordered-orbit scrambler reduces to local product H5; moved-support commutator collapses to duplicated local multiset; only same-vertex overlapping local words remain; D-C OPEN. Audit: finite data labeled; reductions valid; no overclaim.


## 2026-12-18 Route A35 hourly A-O5/A-G5 integration (audited)
File: `docs/agent_routeA35_report.md` (light GAP≤243).
- **A35-1..6 (PROVED/COMPT/GOAL):** E(b) inversion small-only improvement; exact small p-group/Burnside data; beta(d) multi-prime watershed; bounded ell_n⇒solvable; St(m)≤G^(k)⇒finite abelianization; ell_n=o(√n) or p-order 2^{o√n} contradicts D'-NF. No asymptotic rate/closure; residual branch/no-Cover genuine.
- **Audit:** bound inversion/computations valid; caveats T_*/beta open/branch correct. No errors.


## 2026-12-18 Route B40 hourly B-G3 integration (audited)
File: `docs/agent_routeB40_report.md` (analytical).
- **B40.2/B40.3 (PROVED):** ball filtration |C_D(R)|≤|C_1(R)|∏|K_j^α∩B_{2R}| ⇒ log≤log3+Σ_{j≤8R+4} log; high-height bijection C_j(R)↔C_{j-1}(R) for j≥8R+13 ⇒ |C_D(R)|=|C_{8R+12}(R)|. Reduces B-G3 to large-h kernel product-sum/low-window synthesis.
- **B40.1 (REFUTED/corrected):** orbit count c_D wrong (15,101,803 vs correct RB91 16,110,878); correct recurrence c_D=(D+4)c_{D-1}-2; B40.1 kernel formula with wrong c withdrawn; B40.4 uses wrong exponent not cited. B-G3 OPEN.
- **Audit:** caught B40.1 discrepancy against RB91/RB98; B40.2/3 valid independent. Logged correction.


## 2026-12-18 Route C35 hourly C-MH1' integration (audited)
File: `docs/agent_routeC35_report.md`; script `scripts/routeC35_lambda_search.py`.
- **C35-1 (PROVED):** w∈B'∩K_n with α(root section)≠0 ⇒ |w|≥2p_{n-2}+2=C_n=2L_n+2.
- **C35-2 (PROVED UNDER H_lift):** odd-level one-coordinate lift bound ⇒ beta_n≥C_n all n ⇒ λ_n=L_n=2^{floor((n-1)/2)} all n. Naive |w|≥2|u|-2 refuted by length-12 B'∩K5 word with section length8.
- **C35-3 (PROVED + MITM CERT):** beta_2..8=4,6,6,10,10,18,18; beta_9≥22; beta_n≥2n+4 n≥9, beta10≥24, beta11≥26, λ11∈[26,32].
- **C35-4/C35-5 (PROVED):** exact recursive K_n pair structure/ranks; kernel-ball entropy criterion f_n(R+s)≥f_{n-1}(R)q_n(s), f_n(R)≤q_n(2R); H2-o Basilica equivalent up to factor4 radius to kernel-ball saturation. H_lift/saturation OPEN.
- **Audit:** proofs checked; MITM scope finite-quotient; no overclaim; C-MH1' remains open.


## 2026-12-18 Route D32 hourly D-A' integration (audited)
File: `docs/agent_routeD32_report.md` (light inline computation).
- **D32-1 (PROVED):** binary Goursat/Euler constraints; ker π0=R1, K_i conjugate; non-elementary VF with finite-index K_i has m=[G:K_i]=2|rist(1-i)|, so K_i=G impossible. Bellaterra exact proper-K VF model K0=K1=H=ker χ_c index2, trivial discrete rigid.
- **D32-2 (PROVED):** K_i=G & trivial level1 rigid ⇒ S≅G index2 injective endomorphism, χ(G)=0 and all L² Betti vanish; abstract F2×Z shows finite-state input needed.
- **D32-4 (PROVED/COMPT):** unbounded R_n=1 ⇒ \hat R=1. Bellaterra R_n≠1 through n=10, formula |R_n|=|G_n|/|G_{n-1}| n≥4 (level3 cert); inverse limit undecided. M1/M2/L1 OPEN; D-A' remains open.
- **Audit:** Euler/finite-index and Goursat steps valid; Bellaterra computations finite; no closure overclaim.


## 2026-12-18 Route B41 hourly B-G2 integration (audited)
File: `docs/agent_routeB41_report.md` (light inline BFS diagnostics).
- **B41-1 (PROVED):** suffix-cost lemma (strict mask drop at j∈{D,D+1} forces suffix≥2) ⇒ recurrence m(d)≥min(d-2,3+m(d-1),3+m(d-2)) ⇒ m(d)≥d-2 all d (slope 1 vs 1/2). Consequences: J≤2L+3, g_j≥ceil((j-3)/2), D_δ≤4R+3, law decidability 2L+3; under SCP(C) D_f≤4(1+C)R+3.
- **Sharpness/diagnostics:** Y^{d+3} saturates local point stability up to O(1) (superlinear m needs cross-level mask nesting); BFS D16 R30 reproduces m values; exact g4/g5 not cheap. B-G2 OPEN.
- **Audit:** suffix lemma cases and induction checked; finite diagnostics not premises; no overclaim.


## 2026-12-18 Route A36 hourly A-O3 integration (audited MAJOR closure of binary solvability)
File: `docs/agent_routeA36_report.md`.
- **A36-L (PROVED all n):** normal closures Q_m=<<V>>_{G_{m-1}} equal for both candidates (V_b={acBB,abAA}, V_cc={cB,bA}); quotient cyclic and abelianization lattices equal.
- **A36-1 (PROVED all n):** ell(S_n)≥ell(Q_{n-2}) (n≥5) via exact sections sec(x_b)=(acBB,abAA), sec(x_cc)=(cB,bA), K=<<x>>≤S_n and Q_{n-2}≤π0(K).
- **A36-2/A36-3:** ell(Q_n)≥1+ell(Q_{n-2}); base GAP ell(Q4)=ell(Q5)=2 ⇒ ell(Q_n)≥floor(n/2) ⇒ ell(G_n)≥1+floor(n/2) all n. Hence both binary candidates non-solvable, δ(k)≤2k; A-O3 binary solvability CLOSED. Exact all-n equality/upper bound and general D'-NF remain OPEN.
- **Audit:** normal-closure algebra, root-swap/section/normality steps and induction valid; finite base certified; no exact-equality overclaim.


## 2026-12-18 Route G1s hourly F8-H8 repair integration (audited)
File: `docs/agent_g1s_report.md`.
- **G1s-1 (PROVED):** cyclic-section level-2 cycle-sum conjugacy invariant (root P-class + profile); reduces tight one-section case but no exclusion.
- **Explicit lifts (COMPT CERT + PROVED non-finite/H8):** global-H8 non-finite m=2 window lifts with delayed kernel 9/11: A9 lift E_P=16, B8=12097, ratio2.948, β1.175, sat<0.008, E_cl≥582; PSL2(11) lift E_P=8, B8=718, sat<0.1, E_cl≥74. Branch (i) nonempty/non-tight, both still E_cl≥17; not counterexamples.
- **Root screen (COMPT):** A7/A9/PSL2(11) root pairs have infinite F/N8, standard (2,3,p) fail window. Tight branch remains GOAL; F8-H8 OPEN.
- **Audit:** invariant correct; initial 613 count corrected to 582; global H8 and non-finiteness arguments checked; no overclaim.


## 2026-12-18 Route B42 hourly B-G1 integration (audited correction)
File: `docs/agent_routeB42_report.md`.
- **B42-1 (PROVED correction):** r0=A8B10 with A8=X^3YXYXY^-1 (cyc len8), C10=B10^-1=YXYXY^-1Y^-1XXXY (cyc len10) equal in every W_j but distinct free classes; left-multiplication family yields constant-fraction deficit δ_R=c_R(F2)-L(R)≥εc_R(F2) and f_{W_D}(R)≤c_R(F2)-1 for all R≥10,D. RB62 free-saturation step and RB34 transfer to stable L(R) FALSE; corrected criterion needs L(R) shell inequality. Correction logged.
- **B42-2:** split-pair bound M(R) gives D_f(R)≤4M(R)+4R+6; M=o(R) or superlinear girth needed; SCP(C) open.
- **B42-3:** no exponential-shell counterexample; lamplighter ratio1 finite saturation. B-G1 OPEN.
- **Audit:** word split, cyclic lengths, counting and constant-fraction deficit checked; correction valid.


## 2026-12-18 Route C36 hourly C-MH2b integration (audited)
File: `docs/agent_routeC36_report.md` (light GAP, degree≤81).
- **C36-1 (PROVED + correction):** ternary Basilica depth3 |G3|=3^11, |G3'|=3^8 (corrects C33's 3^4), |G3''|=27, class9; W3=C3 wr C9 has Q''=W3' abelian, so natural extension cannot realize C12-3 e=2. C33 qualitative conclusion survives; correction logged.
- **C36-2 (PROVED):** W_{m,r} orbit counts A_{r+1}=binom(A_r+m-1,m); positive exponential rate lower bound c_m^0=(1/m)(log(m+1)-log(m!)/(m-1))>0. **Audit correction:** claimed exact limit equality is false (positive early-step terms accumulate; true limit larger), inequality/positivity and C36-3 survive; logged.
- **C36-3 (PROVED UNDER HYP):** tree-aligned chief layer + ball-addressable 2-color product cube ⇒ ≥A_{m,r}(2) classes, no outer-fusion estimate; Sym(k)/p-group limits noted.
- **C36-4/5 (PROVED + GAP cert):** Q_s LCS factors [8,4,2,2,...], M_lc=8 constant while |N'|=2^{2s-5}, [Q:Q'']=64,o=8; C12-1 stratified bound ≤8s-10=O(R). C-MH2b OPEN.
- **Audit:** C33 value and C36-2 limit equality corrected; other claims valid.


## 2026-12-19 Route D33 hourly D-C integration (audited MAJOR correction)
File: `docs/agent_routeD33_report.md`.
- **D33-1..4:** PROVED every f.g. residually 2 group acts faithfully level-transitively on binary coset tree with regular levels (cycle type determined by quotient order); CONDITIONAL type-poor action from torsion non-VS with log rho=o(R) (none identified); bounded exponent impossible via Restricted Burnside.
- **D33-5/6 (PROVED + correction):** Basilica B'=<c,d,e> is 3-generated; generators have B-length 4,6,6 ⇒ B'→B bilipschitz. Corrects D29-6 claim that infinite index B/B'≅Z² blocks word-metric transfer; only level-stabilizer statement remains. Correction logged.
- **D33-7/8 (PROVED):** B' non-VS and Basilica D-C reduces exactly to local H5 for f.g. B'; signed-permutation support-filtration commutator/cycle-parity theorem for a3_094. D-C OPEN.
- **Audit:** identities/normalization algebra checked; D29 correction valid; no closure overclaim.


## 2026-12-19 Route C37 hourly C-MH2a integration (audited)
File: `docs/agent_routeC37_report.md`.
- **C37-1 (PROVED):** all-n C_n=C_{G_n}(A_n) abelian (base C4+C25 section recursion) ⇒ C^N_n=C_{N_n}(A_n) abelian self-centralizing/maximal abelian. A=C^N_n in C19-1 ⇒ d_N≥|L_R∩C^N_n|/[N_n:C^N_n], margin 1/8→1/6 bits/R; level5 d_N5(L32)≥128 (C22 BFS).
- **C37-2 (COND/GOAL):** S⊂A4 with |S|≥17 (relaxed from 26) and all-n mean lift length ≤(1-η)2^n closes C-MH2a via Markov; budgets recomputed.
- **COMPT CERT:** 4503-subgroup N4 lattice max ratio16 unique A4=C^N4; K4∩A4 order16. No all-n lift bound; C-MH2a OPEN.
- **Audit:** C37-1 abelianity/self-centralization and rate bookkeeping valid; level5 and lattice finite; no overclaim.


## 2026-12-19 Route D34 literature-first D-C integration (audited)
File: `docs/agent_routeD34_report.md`. Literature: Fink arXiv:1409.8222v3 Thm4.3/4.5/5.9.
- **Applicability:** Grigorchuk, GS3 (G' index9), Hanoi3 (H' index8) regular branch; Basilica/B' weakly branch/non-branch (Fink not applicable); a3_094 unproved.
- **D34-1/2:** regular branch finite-index decomposition cannot amplify subexponential cycle-type supply to exponential (multiset wall); Fink recursion exponent σ=log d/log(dM)<1 if M>1; matched-cost branching needed.
- **D34-3 (CORRECTION):** Grigorchuk intermediate growth ⇒ type-poor, yet infinite rigid/non-VS/BCW; literal D-C and local H5 without exponential-growth hypothesis are FALSE. Restated with exponential word growth hypothesis; remains OPEN.
- **Audit:** Fink statements verified; correction valid; no gate closed.


## 2026-12-19 Route D35 D-C push integration (audited)
File: `docs/agent_routeD35_report.md`.
- **D35-1/2 (PROVED):** GS3 branch commutator length14 sections (z,1,1), z normal-generates G'; section budget and root-cycle recursion show branch copies yield only localized/multiset types.
- **D35-4 (PROVED):** Basilica unique-ray section budget sum sectors ≤R and exact cycle-type recursion.
- **D35-5 (COMPT):** Basilica nonidentity cycle types L1..14 = 2,5,7,11,17,24,40,58,86,118,177,254,393,541, increments partition-like p(L) ⇒ suggests exp Θ(√L), not proved; GS3 also partition-like; B' intrinsic counts. Stabilization caveats noted.
- **D35-7/8 (COND/GOAL):** if T_B(R)=exp(o(R)) then corrected D-C is REFUTED by Basilica (exp word growth, infinite rigid, non-VS); strand-forest reduction but Catalan shapes need collapse/partition proof or explicit exponential family. GS3 growth literature conflict flagged for verification. D-C remains OPEN; decisive Basilica test is next.


## 2026-12-19 Route D36 Basilica decisive test integration (audited)
File: `docs/agent_routeD36_report.md`.
- **D36-1/2 (PROVED):** even-length P(w)=1 words are full 2^n-cycles; terminal descriptor decomposition E/F/G_A/G_B with formulas, leaf budget, o≤e+1.
- **D36-3 (PROVED positive subfamily):** positive words {a,b}*: section split (A,B)→(a0,A/2),(B−a0,A/2); Ψ=log(A+1)+log(B+1) drops ≥log(3/2) per split except pure-b two-step ⇒ split depth O(log R) ⇒ T^+_B(R)=exp(O(log³R))=exp(o(R)).
- **D36-4 (OPEN D36-H):** general cyclic words height lemma μ=m+max(U,V) halves every ≤3 splits (finite/random evidence only). Proving gives T_B=exp(o(R)) ⇒ refutes corrected D-C via Basilica. D35 even-level parity caveat logged. D-C OPEN.


## 2026-12-19 Route D37 integration (audited MAJOR REFUTATION)
File: `docs/agent_routeD37_report.md`.
- **D36-H PROVED** via Φ=log2((U+1)(V+1)): encoding/multiplicativity, Lemma C V(c)≤U(parent)/2 for cyclic children (2-U chunk + separator lemma), Φ decreases ≥log2(3/2) per nonpure split; pure/unary controlled ⇒ split depth O(log R), descriptor leaves R^{O(1)}, O(log²R) types ⇒ T_B(R)≤exp(O(log³R))=exp(o(R)).
- **Consequences:** Basilica B is type-poor; hence corrected D-C REFUTED by Basilica (exp growth, infinite rigid, not VS), and A-O4 S′-NF REFUTED (Basilica type-poor non-VF non-solvable exp-growth). Route D S''/T-D and Route A recipe need replacement.
- **Audit:** μ-halving candidate refuted explicitly; Φ proof checked; descriptor/cycle-type pipeline relies on D36-1/2 and D35-6 literature, labelled PROVED UNDER LITERATURE for refutation. No exponential family possible.


## 2026-12-19 Route C38 literature/contraction C-MH1' integration (audited)
File: `docs/agent_routeC38_report.md`. Literature: p-Basilica arXiv:2105.12443 Thm3.8 contraction λ=2/3,C=1; Thm4.4/4.7/4.8; no diameter bound.
- **C38-1 (PROVED):** contraction recursions λ_n≥max(λ_{n-1},ceil(3(λ_{n-2}-1)/2)), β_n four-branch recurrence. β10≥26, β11≥32 ⇒ λ11=32, λ12=32 (exact λ_n=L_n n≤12); λ13∈[47,64],λ14∈[56,64],λ15∈[69,128],λ16∈[83,128]; all-n exponential lower.
- **C38-2 (PROVED):** explicit W_k=[b,a^{2^k}] sections (1,[a,b^{2^{k-1}}]), displayed length C_{2k+1} ⇒ β_{2k+1}≤C_{2k+1}; H_lift threshold attained numerically, still open.
- **Audit:** contraction/level-indexing recurrences checked; convention swap handled; kernel entropy unchanged. C-MH1' OPEN.


## 2026-12-19 Route D38 literature D-A' integration (audited)
File: `docs/agent_routeD38_report.md`. Literature: Grigorchuk-Savchuk arXiv:1212.0605 Prop3.7, Thm1.1.
- **D38-1 (PROVED UNDER LIT HYP):** essential freeness ⇔ Rist_G(1)=1 for binary finite-automaton groups; all 3-state binary trivial-Rist(1) automata give 16 types, each VF or VS: 6 both, 8 VS not VF, 2 VF not VS (F3, Bellaterra); none neither. Thus D-A′ holds for ≤3-state binary trivial-rigid stratum.
- **Caveats:** only trivial (not finite nontrivial) rigid, binary, ≤3 states; Prop3.12/3.13 give no VF/VS or L1. General D-A′ M1/M2/L1 OPEN.
- **Audit:** theorem list/classification checked; no overclaim.


## 2026-12-19 Route B43 literature B-G2 integration (audited)
File: `docs/agent_routeB43_report.md`. Literature Mishra arXiv:2610.10925v1.
- **Non-translation (PROVED):** infinite-girth sup_S/marked finite quotient criterion cannot bound fixed-generator layer girth g_j/D_δ; r(W_j)≤18 makes RB64 g_D≥r(W_{D-1}) vacuous.
- **B43-1 (PROVED):** post-drop suffix bound |R|≥min(j−4,1+m(j−4),1+m(j−3)) via RB121 stability/injectivity; strict-top-drop exact-depth words L≥2d−8 (j=d) or 2d−6 (j=d+1); below that constant top-chain, local Y^{d+3} sharp.
- **Qualification:** superlinear m(d) alone gives J≤L+3 branch and only linear g_j≥j−3 unless near-linear branch excluded; correction logged.
- No sub-superlinear family; small girths unchanged. B-G2 OPEN.


## 2026-12-19 Route A37 A-O3 integration (audited MAJOR exact theorem)
File: `docs/agent_routeA37_report.md`.
- **A37-1 (PROVED all n):** parity lemma φ([x,y])=α(x)β(y)+β(x)α(y) mod2 ⇒ π0(K_m')=L_{m-1}; derived-length equalities ⇒ ell(G_n)=ell(G_{n-3})+2; bases (1,2,2) ⇒ **ell(B_n)=ceil(2n/3)**, δ_B(k)=floor(3k/2)+1 all n.
- **Route A consequence:** Basilica satisfies all S'-NF hypotheses (type-poor D37, exp growth, non-VF, non-solvable) and optimal linear D'-NF; Recipe T-A dead as stated; no polynomial D'-NF strengthening repairs S'-NF; A-O1/A-O2 fail by contradiction. Classical towers linear D'-NF (Grigorchuk ≤5t+1, GS3/FG ≤3t+1). General D'-NF and binary upper remain OPEN.
- **Audit:** parity table/section identities/derived length equalities valid; bases checked; literature primary fetches failed and unused.
