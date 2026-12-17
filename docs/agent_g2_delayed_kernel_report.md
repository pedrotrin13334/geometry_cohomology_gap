# Agent G2 report: delayed/derived kernels in standard cyclic seeds (2026-12-17)

Scope: attack G2 from `docs/no_automata_survives_proof_plan.md` — elimination
of delayed section/derived kernels in class-tight candidates, for standard
cyclic seeds q=5,9,11, including the composite q=9 proper-divisor caveat,
the Corollary 25.2 normal-generation condition, and the Expert A/B notes.
All items are labelled with the standing epistemic statuses.

New script/data:
- `scripts/g2_delayed_kernel_audit.py`
- `output/g2_delayed_kernel_audit.json`

## 1. PROVED lemma — kernel transfer homomorphism Phi

Let q be odd, P=V semidirect C_q acting faithfully on the 2q letters
(i,b), i in Z/q, b in {0,1}, where V is the even-weight flip subgroup and
pi_q:P->C_q is the cyclic rotation quotient. Let G be any finite level group
with root map rho:G->P (e.g. G=G_2) and J=ker(rho). For g in J its
first-level sections are elements g_a in P (a in the 2q letters). Define

    Phi(g) = sum_{a in A} pi_q(g_a)  in C_q (additive notation).

Then:
(a) Phi is a group homomorphism J -> C_q: for g,h in J, the root
    permutation of h is trivial on A, so (gh)|_a = g|_a h|_a
    coordinatewise and pi_q is additive;
(b) Phi is G-conjugation invariant: for x in G and g in J,
    Phi(x g x^{-1}) = Phi(g). Indeed, with the section convention
    (uv)|_a = u|_{v(a)} v|_a, the x-section factors at a and x^{-1}|_a are
    inverse elements of P (since (x x^{-1})|_a=1) and cancel under pi_q;
    the remaining terms are the permuted g-sections.
(c) Consequently any two G-conjugate elements of J have equal Phi-value;
    Phi is a conjugacy invariant on J (not a homomorphism on all of G).

Status: PROVED (elementary wreath-recursion computation; no hidden
hypothesis beyond root sections lying in P for J=ker(G->P)). It generalizes
the transfer/rotation sum used informally in the Expert A parity argument.
For a state H with root rotation part of order q and w=H^q, the sections of
w have C_q-vector constant on the two q-cycles O0,O1 with values k0,k1, so
Phi(w)=q(k0+k1)=0 mod q: Phi does not detect the full-order q-power word
(consistent with Lemma 24). For proper-divisor rotation parts it can in
principle be nonzero (cycles of length d<q give d * sum_cycles k_c); see
item 3 for the exact inversion tests.

## 2. PROVED lemma — short-relator normal-generation reduction

Let S_eff be a reduced effective state generating set at level m, F the
free group on S_eff, theta:F->G_m the evaluation map, rho:F->P the root
map, R=ker(rho), so K=ker(G_m->P)=theta(R). Suppose R is normally generated
in F by a set Rel. Let Rel_short={r in Rel : word length |r| <= 8}. In the
tight zero-excess case E_cl^{G_m}(B_8)=E_P(B_8) (e.g. E_P=16):
theta(r)=1 for every r in Rel_short. Hence K is normally generated as a
subgroup of G_m by theta(Rel \ Rel_short). With general budget
b=16-E_P, the distinct G_m-conjugacy classes of nonidentity theta(r)
(r in Rel_short) number at most b. In particular if R is normally generated
by words of length <= 8, then K=1.

Proof: every theta(r) with |r|<=8 and rho(r)=1 is a word of length <=8 in
the state generators lying in ker(G_m->P) cap B_8. If theta(r)!=1, Lemma 19
counts at least one extra G_m-class over the root classes; tight equality
forbids it (general budget bounds the number of distinct classes by b).
Removing identity images of Rel_short from the normal generating set leaves
Rel \ Rel_short normally generating K. QED.

Status: PROVED. This supplies the exact normal-generation statement behind
Corollary 25.2: a class-tight candidate has K determined by long relators;
the gap is proving in each seed family that the q-primary part of K is
normally generated only by lifts of h^q (or by relators whose images are
either short-visible or abelianization-visible), including extra states.

## 3. COMPUTATIONAL lemma — inversion parity extends to all nonzero rotation
states for the standard q=5,9,11 seeds

Setup: standard faithful degree-2q even-flip realizations
- q=5:  M mask flips pairs (0,1);
- q=9:  M mask flips pairs (0,3) (the C9 near-miss seed mask 0b1001);
- q=11: M mask flips pairs (0,1) (the C11 seed mask).

Take any state root sigma_H=(v,h^d) in P (all even flip masks v and all
rotation parts d in Z/q). Let w=H^e be a word with root identity whose
C_q-section-coordinate vector k(a)=pi_q(section_a(w)) is constant on the
cycles of sigma_H (this holds for w=H^e whenever sigma_H^e=1, because
sections around a cycle have the same C_q sum). Suppose M w M^{-1}=w^{-1}
(M is the weight-2 translation state/root of the seed). As in Lemma 24,
conjugation by M acts on coordinates by the letter permutation sigma_M and
pi_q-conjugation cancels, so k must satisfy

    k(a) = - k(M^{-1}(a))  for all letters a,

together with k constant on sigma_H-cycles. Encoding cycles as vertices and
edges between cycle(a) and cycle(M^{-1}a) with sign -1, a nonzero C_q-valued
solution exists iff some connected component has no odd sign cycle (a
self-loop counts as odd; since 2 is invertible mod q for odd q, odd cycle
forces k=0 on that component).

Exhaustive check (`g2_delayed_kernel_audit.py`) over all even masks:
- q=5: 16 even masks x 5 rotations: rotations 1,2,3,4 have 0 masks with
  nonzero solution; rotation 0 has 12 masks with solution.
- q=9: 256 even masks x 9 rotations: rotations 1..8 (including the
  proper-divisor rotation d=3 and d=6) have 0 masks with nonzero solution;
  rotation 0 has 192 masks with solution.
- q=11: 1024 even masks x 11 rotations: rotations 1..10 have 0 masks with
  nonzero solution; rotation 0 has 768 masks with solution.

Status: COMPUTATIONAL (exhaustive finite verification over all P-elements
for the three standard masks). Consequence (PROVED UNDER COMPUTATIONAL
HYPOTHESIS for these seeds): the composite-q=9 proper-divisor caveat of
Lemma 24/Expert A is removed for nonzero rotation parts on the standard
q=9 mask: any state H with rotation part d!=0 satisfies k=0 under
M-inversion, so all sections of w=H^e lie in V (elementary abelian
2-group), hence w^2=1; if moreover H^N=1 with e|N and N/e odd (e.g.
H^{81}=1 for e=3, or H^9=1), then w^{N/e}=1 forces w=1. For rotation part
d=0, sigma_H lies in the 2-group V (order<=2); if H^1 or H^2 is a
nontrivial kernel word it has length<=2<=8 and is already governed by the
short kernel tariff (Lemma 19/Lemma 63). Thus a nonzero q-primary delayed
word detectable by its C_q-section vector cannot satisfy M-inversion for
these standard seeds.

### Data note: q=11 pure-V level-2 H-order
Direct check on the explicit q11 pure-V 3-state table (A_H/A_M from worklog)
gives order(H_2)=11 and M_2^2=1, so H^11=1 at level 2: the pure-V q11
realization carries no delayed q-kernel element (and stabilizes at level 2
via Lemma 25). In contrast the T={0} H-section candidate has
G_2^ab=C_121 and H of order 121 (existing audit), so H^11 nontrivial and
abelianization-visible (class lower bound 22). No new derived-invisible
q11 example was found.

## 4. Relator-length accounting and remaining relation-module gap

Standard 2-generator presentations P=<h,m> with conjugates m_i=h^i m h^{-i}:

- q=11 (mask 0,1): V generated by m_i (i=0..10) with single relation
  product_{i=0}^{10} m_i = 1 (orbit vectors e_i+e_{i+1}); relations:
  h^11=1 (len 11), m^2=1 (len 2), [m,m^{h^k}]=1 (len 4k+4; k=1 is
  length 8, k>=2 length >=12), and the module product relation (long).
- q=9 (mask 0,3): orbit vectors e_i+e_{i+3} span dim 6 with 3 relations
  product over residue classes r mod 3 of m_r m_{r+3} m_{r+6}=1 (long),
  plus h^9=1 (len 9), m^2=1 (len 2), commutators [m,m^{h^k}]
  (length 4k+4; k=1 short length 8, k>=2 long).
- q=5 analogous.

Under the tight budget E_P=16 (q=11), the short relators m^2 and
[m,m^h] lift trivially by Lemma 19/Cor 19.1. By the normal-generation lemma
(item 2), for the two-state generating set {H,M} the kernel K_2 is normally
generated by lifts of the **long** relators: H^q, long commutators
[M,M^{H^k}] (k>=2), and the long module product relations. The unresolved
point is that the q-primary part need not come only from H^q: long
commutator/product relators involving M-conjugates can in principle also
have odd-order images if H-components appear in sections (even though M^2=1
makes M_i involutions; commutators of involutions can have odd order).
No proof or counterexample was found for the claim that the q-primary
submodule is normally generated by the image of H^q alone.

### Obstruction to purely group-theoretic derivations
A naive derived-kernel example shows why relation-module generation is
essential. Take a cyclic q-group module M (additive) with H acting by a
unipotent Jordan block J of order q (in char q) and M acting trivially,
and consider G = M semidirect P where P acts on M through its C_q quotient
(so elements over V act trivially). Lift H to (k,h) with N k != 0, where
N = 1+J+...+J^{q-1} = (J-1)^{q-1}; then H^q = N k is nonzero and lies in
(J-1)M (hence in the derived part of the linear action). However:
- the subgroup generated by the two states H and (0,m) has image of the
  K-conjugates trivial and its kernel is generated only by the fixed
  vector Nk, so the quotient M by the normal closure of H^q still leaves
  the remaining q-1 dimensions outside the generated subgroup; the
  lift H^q often remains abelianization-visible in the 2-generated
  subgroup (order q^2 on H) unless an extra commutator relation kills it;
- if one imposes extra generators/kernel directions so that H^q becomes
  derived and abelianization-invisible (as in the full module M where
  coinvariants M/(J-1)M kill Nk), then those extra kernel directions are
  precisely kernel elements not normally generated by H^q.
Thus any G2 proof must either derive normal generation of the q-primary
kernel by H^q from the 2-state/Mealy structure, or handle the other long
relator images (commutator/module-product classes) by cycle-type/affine
orbit splitting. Purely from the abstract short-relator lifting plus
Lemma 23/24, a derived-invisible delayed kernel is not ruled out.

## 5. Expert A/B notes addressed
- Expert A parity obstruction: extended computationally to all nonzero
  rotation states (including q=9 proper-divisor d=3,6) for the standard
  masks (item 3). Rotation-zero states are 2-elements/short kernel words.
  The q-primary relation-module normally-generated-by-H^q hypothesis
  remains the key missing step; relator length accounting identifies the
  long relators involved (item 4).
- Expert B noncentral natural module q=11: the abstract delay-valid
  cocycle has B_8 cap ker={1} and exact E_cl(B_8)=16 but its pure-V
  Mealy realization stabilizes at level 2 (H order 11 at level 2, item 3).
  The remaining escapes (H-sections with C11-components/extra states) are
  not ruled out by the pure-V stabilization and still require the
  long-relator analysis above; however any such section directly adding
  an H-component creates a state/section word whose C_q-section vector is
  subject to item 3's parity if an inversion relation is imposed, and to
  the short-tariff if length<=8.

## 6. Status summary and next concrete tasks
Proved:
- G2-P1 kernel transfer hom Phi invariant (PROVED);
- G2-P2 short-relator normal-generation reduction (PROVED);
- G2-C exhaustive inversion-parity check for standard q=5,9,11 seeds
  (COMPUTATIONAL; output json above);
- G2-D inversion-parity elimination under M-inversion, odd vanishing
  H^N=1, and nonzero rotation part (PROVED UNDER HYPOTHESIS + COMPUTATIONAL
  for standard masks).
Open:
- normal generation of the q-primary part of K_2 by H^q (or proof that
  long commutator/module-product relator images are 2-primary or
  class-split) for arbitrary H-section patterns;
- derived-invisible delayed kernel without M-inversion (no abstract
  obstruction found but no elimination proof);
- arbitrary extra state generators with roots distinct in P (Lemma 26
  allows up to 16 tight); relation-module statements must extend beyond
  the two-state {H,M} presentation;
- class-count threshold for abelianization-visible H^q for arbitrary
  section patterns (the C_{q^2} factor exists, but the ball value count
  >=17 must be checked or proved in general; for standard T0 q11/q9/C5
  audits it is 22/21/26).
