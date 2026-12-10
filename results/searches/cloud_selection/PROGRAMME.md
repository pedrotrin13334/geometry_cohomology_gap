# Programme: continuous optimization of class growth on self-similar towers

This directory contains the runnable pipeline that combines the exact
Nottingham tower, the cloud/arrangement geometry, continuous
optimization, the variational layer, the extrapolation, the weighted
self-similar family, the self-similar automaton space, the
tower-relative action, and the large-state template search.

## Layers

1. Inner exact layer: the arrangement of a node, the continuous split
   relaxation, the lift formula, and the resulting class numbers.
2. Compatibility layer: the exact natural split set from the true N11
   and N12 groups, the Jaccard distance, and the Fisher/transport
   coordinates.
3. Variational layer: the Bellman recursion with the cloud action
   (Fisher plus class growth plus compatibility), and its log/max-plus
   asymptotic form.
4. Extrapolation layer: a backtested rolling exponential fit of the
   class numbers with prediction bands.
5. Outer well-posed layer: the weighted filtration family, where every
   parameter point is a self-similar filtration and the objective is the
   polynomial exponent c(theta).
6. Automaton layer: the space of d-state Mealy automata over q letters,
   where every atom is an actual self-similar group. The exact level
   class numbers, the tower-relative action, the gauge transformations,
   and the continuous relaxation with exact snapping live here. A
   low-dimensional bitwise template carries the large-state machines,
   and the search objective is the slope rho of log(k_n / k_n^ref).

## Stage commands

True quotients and arrangements:

    python3 -I make_nott_perms.py DEG nott_perms_DEG.g
    gap -q -b export_729_arrangement.g          # 729_arrangement.txt
    gap -q -b export_n12_arrangement.g          # n12_arrangement.txt
    gap -q -b natural_n11_split.g               # n11_arrangement.txt, n11_natural.txt

Inner continuous solver:

    python3 -I continuous_opt.py n12_arrangement.txt 6
    python3 -I continuous_opt.py 729_arrangement.txt 6

Compatibility metric and Pareto sweep:

    python3 -I metric_opt.py n11_arrangement.txt n11_natural.txt 0,0.5,2,10,100

Variational layer:

    python3 -I variational.py n11_arrangement.txt n11_natural.txt

Extrapolation:

    python3 -I extrapolate.py [abundance.csv] [window] [horizon]

Weighted self-similar family:

    python3 -I weighted_family.py 7 subsets
    python3 -I weighted_family.py 7 weights 2,3,4,5,6,7

Asymptotic layer and growth evidence:

    python3 -I asymptotic.py          # log-split density, finite rates, bounds
    python3 -I growth_evidence.py     # model comparison and rate scaling
    python3 -I extrapolate.py         # backtested rolling forecast

Continuous automaton family (dual numbers):

    python3 -I dual_numbers.py 4      # full deformation and special fiber
    python3 -I dual_scan.py 4         # tangent-direction scan

Lookahead and dynamic program:

    gap -q -b true_n11_lookahead.g
    shard_n12_s8_*.g, shard_n12_s32_*.g         # parallel N12 sweeps

Self-similar automaton family and action:

    python3 -I automata.py selftest
    python3 -I automata_c.py selftest          # builds and checks automata_core.so
    python3 -I automata.py scan 2 3 8 scan_binary_d3.csv 2000 10000000000 1000000 8
    python3 -I automata.py scan 3 2 6 scan_ternary_d2.csv 2000 10000000000 1000000 8
    python3 -I automaton_action.py tower
    python3 -I automaton_action.py analyze scan_ternary_d2.csv
    python3 -I automaton_action.py invariance q2d2t0101o0110
    python3 -I automaton_action.py match scan_ternary_d2.csv 6
    python3 -I automaton_action.py search 3 2 6 24 6 scan_ternary_d2.csv search_ternary_seeded.json

The scan is the fast path: the C core evaluates every group below the
order cap (100000 by default) and the remaining large groups are spread
over parallel GAP shards.  Rows are appended and flushed per chunk and
per shard, so the CSV is readable while the scan runs.  The GAP chunks
are small (8 atoms) so one slow atom cannot block a large batch.

Large-state template search:

    python3 -I large_search.py 6 2 10 16 8 4 /tmp/large_m6.json
    python3 -I large_search.py 8 2 10 16 8 4 /tmp/large_m8.json

The template is the bitwise cellular family of `large_search.py`: d =
2^m states, k generators, 5m binary parameters, sections
s_j' = s_j XOR (a[x][j] AND s_{j+1}) XOR b[x][j], and output swap iff
the parity of (s AND omask) is one.  Every parameter point is an actual
d-state self-similar group.  The action is the tower-relative rho with
the three-level growth certificate.

## Data files

- `true_quotients.csv`: levels 6 to 12, class numbers, spectra, minima,
  natural splits, strata.
- `729_arrangement.txt`, `n11_arrangement.txt`, `n12_arrangement.txt`:
  the arrangements (constraint vectors per class).
- `n11_natural.txt`: the exact natural split set at N11 (26 of 218).
- `extrapolation.csv`, `weighted_family.csv`: forecast and family scans.
- `scan_binary_d2_fast.csv`, `scan_binary_d3_fast.csv`: exact level
  orders and class numbers from the accelerated scans.
- `scan_ternary_d2.csv`, `scan_ternary_d2_partial.csv`: the ternary
  scan and its preserved partial state.
- `large_search_m6.json`: the d=64 template cross-entropy history and
  best parameter point.
- `template_ce_validation_m2.txt`: the exhaustive m=2 ground truth and
  the cross-entropy comparison.
- `search_binary_d4.json`: relaxed search history and best atom.
- `binary_two_state_ext.log`: the extended binary two-state sequence.
- `ground_truth_m2.json.gz`, `ground_truth_m3.json.gz`: the exhaustive
  template ground truths, compressed.
- `large_search_m10_cloud.json`: the economical 1024-state candidate.
- `search_quick_m4.json` to `search_quick_m13.json`: the ten-level
  rung searches, including the m=11, 12, 13 probes.
- `seed_m11_from_m10.json`, `seed_m12_from_m10.json`,
  `seed_m13_from_m10.json`: the zero-filled cross-size seeds.
- `champion_fast.log`, `champion_fast2.log`: the order-first,
  pc-group champion profile at levels 21 to 25.
- `champion_m3.json`: the self-contained champion record with the
  parameter point, the state table, the affine data and the exact
  level orders and class numbers.
- `champion_structure.py`, `gap_champion_invariants.py`,
  `champion_invariants.log`: the automaton structure and the
  metabelian level-group invariants at levels 8 to 18.
- `seed_m3_activity.log`, `seed_m3_activity2.log`: the champion
  ActivityPerm profile at levels 16 to 21.
- `split_val_10_11_v2.log`: the split-test validation at levels 10 to
  11, k11 = 92 + 1 + 7.
- `cloud_split_pilot2.log`: the five-class level-19 pilot.
- `split_l19_s0.log` to `split_l19_s3.log`: the partial level-19
  split run that failed on memory.
- Scripts: `gap_split_sweep.py`, `gap_champion_fast.py`,
  `gap_seed_m3_activity.py`, `long_window_report.py`, and
  `run_split_l19.sh`.

## Current status

- The inner solver finds the exact minimum split 8 at N12 in 12 s and
  the exact minimum 0 at 729.
- The natural split reference at N11 is 26, validated by the truncation
  homomorphism, and the Pareto front has anchors (2, 0.923) and (26, 0).
- The variational layer reproduces the transport identity W1 = dk and
  ranks the natural and minimal paths with an explicit action.
- The toy prediction chain gives 43 and 81 exactly; the one-step minimum
  is degenerate, so the dynamic program is required for the path.
- The weighted-family scan at N6 shows the full natural group has the
  smallest exponent, 2.073; the proper subgroups are worse.
- The local exponential extrapolation is backtested to about 10 percent
  over one to three steps.
- The automaton engine reproduces the Grigorchuk spectrum exactly at all
  six levels, so the exact class evaluator is validated.
- State relabeling and alphabet conjugation leave every level class
  number exactly invariant, verified on the binary two-state atom.
- The relaxed cross-entropy search finds the exhaustive optimum of the
  binary two-state family.
- The tower holdout forecast (fit levels 1 to 9, predict 10 to 12)
  confirms the exponential law overpredicts and the intermediate law is
  best at the three-step horizon.
- The C core reproduces the Grigorchuk spectrum and matches the GAP scan
  exactly on the binary two-state family, 252 of 252 values.
- The hybrid scan of binary three-state levels 1 to 5 runs in 179 s
  against 583 s of accumulated GAP level time, with identical survivors.
  Lowering the order cap from 1000000 to 100000 cuts the C time at level
  5 from 37.5 s to 1.67 s.
- The relaxed search is connected to the C core and uses an elitist
  archive across generations, so the cross-entropy update cannot regress.
- The relative action t_n = log(k_n / k_n^ref) is implemented.  The
  four-state transient has rho = +0.402 and is rejected, and the finite
  order-16 template point is rejected by the three-level certificate.
- The d=64 template cross-entropy improves rho from +0.101 to -0.1525
  with k = [2, 5, 5, 10, 11, 13, 13, 26, 28, 32].  Extended, the order
  plateaus at 2048 and the certificate fails at levels 14 and 15.
- The m=2 validation initially failed: exhaustive enumeration gives the
  best growing point rho = -0.0914 with k = [1, 2, 4, 5, 10, 11, 11,
  13, 26, 28], while the cross-entropy found only rho = +0.0145.  An
  entropy floor on the Bernoulli probabilities fixes it: with 32
  samples and 15 generations both seeds find -0.0914, while 16 by 12
  still misses it.  The d=64 candidate remains provisional until the
  m=3 check and the fixed large-budget rerun.
- The m=2 and m=3 ground truths are stored compressed.  The m=3 ground
  truth has 4946 passing points and best key -0.12424.
- The ten-level objective is not a valid selection criterion.  Its
  champion at m=3 grows in steps, so the four-level test either misses
  the coming plateau or rejects a live group depending on where the
  window ends.  At nmax 12 the four-level test rejects the champion
  because levels 9 to 12 are 256, 512, 512, 512, while the six-level
  window over 7 to 12 accepts it.
- The champion is infinite.  The order is 16384 at levels 18 to 20,
  32768 at 21, 65536 at 22 to 24 and 131072 at 25, with classes 160,
  160, 160, 224, 352 and 608.  The level-23 and level-24 kernels are
  trivial.  The class rate over 16 to 25 is 0.188 per level against
  the tower's 0.316, and the relative slope is -0.150 over 22 to 25,
  -0.085 over 20 to 25, and -0.123 over 18 to 25.  It was wrongly
  called a finite trap earlier.
- The champion automaton is affine over F_2^3.  The state maps
  p_x(s) = t_x XOR L_x s have linear parts that generate a Sylow
  2-subgroup of GL(3,2), the state permutation group has order 8, and
  the output is the linear form s_0 XOR s_1.  The level groups at 8
  to 24 are metabelian with G/G' = C_2 x C_8 at levels 8 to 14 and
  C_2 x C_16 at levels 16 to 24, so the abelianization has rank two
  and is constant at order 32 for the last nine levels.  The derived
  subgroup orders are 8, 32, 32, 128, 128, 512, 512, 2048, 2048 at
  levels 8 to 24, so its exponent gains 2 every four levels.  The
  class/derived exponent alpha = log k / log |G'| falls from 0.97 at
  level 16 to 0.77 and stays there through level 25.  The record is
  `champion_m3.json`.
- The order exponent power-law fit is most likely distorted by the
  early transient.  With the derived subgroup growing at about the
  square root of 2 per level and alpha at 0.77, the class growth is
  exponential at about 0.27 per level, below the tower's 0.32 but not
  subexponential.  The subexponential reading requires alpha to keep
  falling as |G'| grows, which levels 22 to 25 do not show.  The
  module orbit structure is the next test.
- Level 26 could not be computed.  GAP reached its workspace limit
  in StabChainRandomPermGroup at degree 67108864, after 22.5 GB
  resident, so the level-26 point remains open.
- The abelianization acts on the derived subgroup with orbit sizes
  bounded by 16.  At |A| = 512 there are 52 orbits, and at |A| = 2048
  there are 148, so the orbit count grows like |A|^0.75.  The class
  number grows like |A|^0.6 to 0.8, exponential at about 0.19 to 0.27
  per level.  The module structure is regular but does not supply a
  slowdown.  The script is `gap_champion_module.py` and the log is
  `champion_module.log`.
- The first evolutionary rung, m=4 from the exact lift of the
  champion, improved the search key from -0.1742 to -0.2255 with
  k = [2, 4, 4, 5, 5, 11, 11, 13, 13, 28, 28, 32, 32, 40, 40].
  Extended, the winner grows to order 65536 and 352 classes at level
  25, against the champion's 131072 and 608.  Pointwise it has at most
  as many classes as the champion at every level from 16 to 25,
  strictly fewer at eight of the ten.  The aligned rates are -0.1243
  against -0.1129 over 10 to 25 (winner better), -0.1090 against
  -0.1390 over 16 to 25 (champion better), and -0.1342 against
  -0.0850 over 20 to 25 (winner better).  Under the longest-window
  rule it is the first evolutionary champion.  Its a[1][3] is one, so
  it does not lift exactly into m=5.
- The constrained rerun held a[x][3] = 0 and returned the projected
  winner with the same profile through level 20, aligned rate -0.1294
  and tail plateau zero.  The projected winner is exactly embeddable
  and, extended to level 25, matches the unconstrained twin exactly.
- The m=5 constrained rung found no embeddable improvement.  The
  search reached the flat candidate at -0.2640, rejected with tail
  plateau 3, and the seed came back at -0.2255.  A third proposal at
  -0.2191 had rate -0.1184, worse than the seed's -0.1294.
- The m=6 rung, embedding the projected champion two sizes up,
  returned the seed itself at -0.2255 in every generation.  The gate
  rejected the other proposals: a second at -0.2191 had rate -0.1184,
  worse than the seed's -0.1294, and a third stopped at level 14 in
  the C core.  The two-size jump does not escape the family.
- The tower-guided embedding step enumerated the 32 settings of the
  new column at m=5.  Among the 19 nontrivial C_2 extensions the
  level-16 increment is exactly 16 in every case, k15 = 40 to
  k16 = 56, so the split set at the step from 15 to 16 is invariant
  and the zero-fill is already tower-optimal.  The only zero
  increment belongs to a trivial-kernel plateau, not a tower
  extension.  The tower method does not give a better last step.
- A full tower-guided cross-entropy search at m=5, scoring every kept
  mutant by k16 - k15, found increment 8 with the raw criterion, but
  on an abelian machine of order 8.  With the size band 512 to 20000
  it found no improvement.  Most generations had no valid in-band
  mutant, and the kept ones tied the seed at increment 16 with order
  1024, 40 classes at level 15 and order 2048, 56 classes at level
  16.  The champion is tower-optimal within its size class.
- The extension cloud at G13 was scanned with the early
  `scan_splitting` machinery and GAP's `TwoCocycles` with p = 2.
  There are 64 central C_2 extensions, since dim H^2 = 6 from the
  C_2 x C_8 abelianization and the C_2^4 Schur multiplier.  The
  minimum split set is 1, attained by 12 codes, and the built
  extensions have order 1024 and 34 classes, against the champion's
  40.  This is the first positive result of the cloud-lifting
  pipeline.  The next steps are the recursive cloud tower from the
  better extension and the automaton realisation.
- Iterating the greedy minimum-split lift from G13 gives class
  numbers 32, 34, 38, 40 and 65 at levels 13 to 17, with split sets
  1, 3, 1 and 24.  The m=4 champion has 32, 40, 40, 56 and 56.  The
  cloud tower is better at levels 14, 15 and 16, by 6, 2 and 16
  classes, and worse at level 17, 65 against 56.  The split set jumps
  to 24 at the step from 16 to 17, so the greedy choice loses its
  advantage there.  A lookahead over the cloud choices and the
  automaton realisation are the next questions.
- The cloud action search used the cloud tower's levels 13 to 17 as
  the reference of the relative action, seeded by the m=4 champion.
  Without a size guard the m=4 search found a finite order-32 trap at
  slope -0.158.  With the guard, final order at least 512 and
  nondecreasing, the m=5 exact-lift search returned the seed at
  -0.0124 with [32, 40, 40, 56, 56].  The cloud tower's levels 14 to
  16 are not realised in the champion's neighbourhood.
- The two-level profile scan over the 63 cocycles of G13, with the
  optimal second lift for each, gives a 7-state cloud automaton with
  fibres 3, 32, 8, 4, 4, 8 and 4.  The states with first-lift split 1
  are states 6 and 7.  The second-lift split is 3 on most branches
  and 15 on some, and the transitions are nondeterministic: each
  state has two to four next clouds.  The 7-state table is the
  compact base-path mapping of the extended cloud.
- Marking each child cloud by its first cocycle and adding the optimal
  second lift gives a functional graph with 63 first nodes, 26
  distinct next nodes and 89 nodes, with no recurrent node and no
  cycle.  The unmarked clouds do not recur either: 7 level-14 clouds
  and 14 level-15 clouds with empty intersection.  The extended cloud
  does not close into a finite-state cloud automaton at these levels,
  unlike the Nottingham tower.  The realisation gap persists.
- The m=8 rung, lifting the projected champion four sizes up with
  twenty new bits, returned the seed at -0.2255 in every generation.
  The gate found no improvement; the two other proposals stopped at
  level 14 in the C core.  The four-size jump does not escape the
  family either.
- The tower mapping search targeted the cloud tower's levels 13 to 15,
  (order, classes) = (512, 32), (1024, 34), (2048, 38), over the m-bit
  template with the exact champion lift as the seed.  At m = 5, 8 and
  10 the best cost stayed at 0.5144 in every generation.  The best
  machine is the seed itself, with classes [32, 40, 40] and orders
  [512, 1024, 1024].  The residual is the level-15 order, 1024 against
  the target 2048, and the level-14 class excess, 40 against 34.  The
  cloud tower's path is not reached by the cross-entropy at any of the
  three sizes.  The reason is structural: the champion lift's
  reachable states repeat bits 2 and 3, a[x][2] = 0 decouples the
  higher columns, and flipping all column-3-and-above bits together
  leaves the level data up to 15 unchanged, and the decoupling is
  structural: the low bits never use a higher bit, the output ignores
  bits above 2 and the higher bits never feed back, so they are
  passive at every level.  The target levels depend only on the
  effective 3-bit core, and larger m adds exact flat directions of the
  whole action rather than new reach.
- The rate-invariant mapping search replaced the exact level target by
  the cloud tower's two rates, order exponent 1.0 per level and class
  rate log(38/32)/2, with a factor-2 band around each level value.
  At m = 5, 8 and 10 it returned the seed at cost 0.3391 in every
  generation.  Even allowing bounded-factor changes of the level data,
  no machine near the champion lift matches the cloud's growth class.
- The open-chain nested template removes the cyclic wrap, so the old
  top coefficient a[x][m-1] becomes the coupling from the new bit into
  the old top.  The cloud-reference search over levels 13 to 15 ran at
  m = 4, 5, 8 and 10 and returned the champion lift at cost 0.0256 in
  every generation.  The only machine below the seed was a finite
  plateau with classes flat at 40 and orders 1024, 1024, 1024, rejected
  by a doubled-order guard.  The coupling is gated by a[x][2] = 0 in
  the core: single flips of the new column leave levels 13 to 15
  unchanged, and flipping a[x][2] alone destroys the tower.
- The full 16-state table space was tested by an exhaustive one-entry
  sweep: 496 single transition or output changes, 272 survive the
  level-10 screen and 266 are valid at the cloud levels.  The best
  cost is 0.0256, the champion's own, so no single table entry
  improves.  A prefilted table cross-entropy produced no valid mutant
  in a small run, since random table mutations blow up early.
- The affine F_2^m template, with arbitrary L_x and one output form
  per state, contains the champion exactly.  The cloud-reference
  search at m = 4 (45 bits) and m = 5 (66 bits) returned the champion
  at 0.0256 in every generation, and at m = 8 (153 bits) every
  generation had no valid machine.  The affine couplings do not reach
  the cloud band.
- The greedy cloud tower was extended to level 20: orders 16384,
  32768, 65536, classes 124, 164, 268, split sets 58, 39, 103.  The
  full class sequence is 32, 34, 38, 40, 65, 124, 164, 268 over levels
  13 to 20.  The derived subgroup doubles every level, and alpha =
  log k / log |G'| stabilizes at 0.67 to 0.70 over levels 17 to 20.
  The class rate is 0.304 over 13 to 20 and 0.472 over 17 to 20, and
  the last jump ratios are 1.63, 1.91, 1.32 and 1.63.  All 64
  extensions at G13 were scanned: alpha is minimized exactly by the
  min-split codes, so the subexponentiality policy agrees with the
  greedy rule at the first step.  The refined tower is exponential,
  not subexponential.
- Explicit product automaton verification: the full 136-state product
  automaton (champion with an added identity, times the 8-state W3
  Mealy automaton) over the 4-letter alphabet was built and evaluated.
  Levels 3-6 give orders 512, 1024, 1024, 4096 and classes 80, 100,
  100, 220 with derived subgroup squared of order 2 at every level,
  matching G_n x W3 and 20 k(G_n).  A first version placed the W3 root
  swap on the identity state instead of tau and was corrected.  The
  verification is recorded in nonmetabelian_analog.json.
- Product-space search: the verified 136-state product automaton was
  relabelled so the nine generators come first and used as the seed of
  a table cross-entropy over the 4-ary tree at levels 4-7, with the
  reference 17 k(champion).  The seed reproduces the product with W3,
  orders 1024, 1024, 4096, 4096 and classes 100, 100, 220, 220.  No
  sampled machine passes the below-reference guards in 8 generations.
  The local-mutation rerun (alpha 0.99, about five flips per sample,
  10 x 10) also found no machine below the benchmark.  The product
  benchmark is not beaten in this space.
- Non-metabelian reference search: the product benchmark 17 k(champion)
  was used as the reference in the 16-state table space with the 9
  non-metabelian seeds.  At a level-6 horizon the best score is
  -1.1868, but the machine is a finite order-32 metabelian group with
  the class number flat at 11.  At a level-15 horizon with reach level
  12 required, only one machine is valid, score +0.1071, and it is
  below the reference at level 15 (log ratio -0.19) but catching up
  from -2.8.  No genuine non-metabelian machine beats the product
  benchmark with a negative trend in this space.
- Finite factor search: among the 14 non-metabelian groups of order
  128, the minimum number of classes is 17, at SmallGroup(128,134).
  It embeds in W4 with 7 embedding classes, so it is a realizable
  finite self-similar factor.  The product champion x K has class
  numbers 17 k(G_n) instead of 20 k(G_n), a better non-metabelian
  analog, with the same champion rate.  The product is a valid
  non-explosive seed for the non-metabelian search.
- Non-metabelian subexponential tower: because k(G x H) = k(G)k(H),
  the champion factor dominates any product, so the subexponential
  factor must take the main slot.  Taking the Nottingham quotients
  N_n (subexponential, about n^3) times W3 (order 128, 20 classes,
  derived length 3) gives level groups N_n x W3 with class numbers
  20 k(N_n).  At exponents 12-18 these are 5460, 6780, 8820, 9180,
  13140, 19260, 23220, still about 20 n^3 and subexponential.  The
  level groups are non-metabelian.  This is a genuine non-metabelian
  subexponential class-growth tower, but it is abstract: the
  Nottingham tower is not known to be self-similar.  Saved in
  nonmetabelian_subexp_tower.json.
- Direct product non-metabelian analog: instead of mixing generators
  on one tree, take the direct product of the champion with the finite
  non-metabelian group W3 = C2 wr C2 wr C2 (order 128, 20 classes,
  derived length 3) on a second binary tree.  The product automaton
  acts on the product tree, and the level groups are G_n x W3 with
  class numbers 20 k(G_n) at levels 3 and above.  Levels 3-6 have
  orders 512, 1024, 1024, 4096 and classes 80, 100, 100, 220 against
  the champion's 4, 5, 5, 11.  The class-growth ratios are the
  champion's exactly, and every level group is non-metabelian.  This
  is the direct non-metabelian analog; it lives on the 4-ary product
  tree, encodable on the binary tree as an even subtree.  Saved in
  nonmetabelian_analog.json.
- Direct non-metabelian joins with the champion: the reflection sigma
  is already in the champion's low-level groups.  The root swap tau
  doubles orders and class numbers and stays metabelian.  The finite
  group D8 = C2 wr C2 of rooted automorphisms gives orders 16, 128, 128,
  1024 and classes 10, 32, 32, 82 against the champion's 4, 5, 5, 11,
  and stays metabelian.  The adding machine is non-metabelian from
  level 5 but explosive, with order 131072 and 212 classes at level 5
  and order 4.29e9 and 94336 classes at level 6.  Metabelian joins
  preserve metabelianity and the class rate; non-metabelian joins
  explode.
- Longer horizon: the guarded search was rerun with the horizon at
  level 15 and the requirement that the machine reach level 12.  No
  machine passed in ten generations, because the non-metabelian seeds
  die before level 12.  A diagnostic on the 1522 level-10 m=3
  candidates shows 1386 reach level 12 and none has fewer than 32
  classes there, the champion's value.  The champion is at the
  class-number minimum at level 12 in this family.
- Guarded non-metabelian search: the corrected objective requires
  reaching level 8, strict order and class growth, k <= order^0.9
  (which rejects abelian machines) and a final class number below the
  champion.  With the 9 non-metabelian 16-state seeds and 10
  generations of 16 samples, no machine passes in any generation.  The
  champion-reference search line is closed in this form.
- Larger m: the 16-state champion-reference search with the strict
  guards and the 9 non-metabelian 16-state seeds.  The best score is
  0.2198 against the champion's zero.  The best machine is again
  abelian, below the champion up to level 7, crossing at level 8 and
  reaching +2.5 in log ratio by level 15.  The low-level advantage is a
  trap, not an asymptotic improvement.
- Bounded-activity champion-reference search: 8-state general tables,
  seeded by the 48 non-metabelian m=3 machines, with the champion class
  numbers levels 1-15 as reference.  An early finite order-32 plateau
  scored -0.3932 and was rejected by the strict-growth guards.  The
  final best is 0.1273 against the champion's zero, and the machine is
  abelian, with derived subgroup trivial and order and class number
  doubling every two levels.  No genuine machine beats the champion in
  this family yet.
- Champion-reference non-metabelian search: the champion class numbers
  at levels 1-15 are the reference, and the atoms are the 9
  non-metabelian 16-state seeds from the random scan.  The table
  cross-entropy (8 x 12, alpha 0.9) improved the best seed score from
  0.64 to 0.4056, but the champion's own score is zero, so no machine
  beats the champion on the relative action yet.  The data are saved
  in nonmeta_seeds_d16.json, scan_d16_level6_survivors.json and
  nonmeta_champion_best.json.
- Metabelian orbit bound: for a metabelian G with derived subgroup
  M and abelianization A, the classes inside M are the A-orbits on M,
  so k >= |M|/|A|.  With bounded |A| and exponential |M|, k is
  exponential and alpha = log k / log |G'| tends to one.  The champion
  is metabelian with |A| = 32, and its ratio k/(|G'|/|A|) falls from
  16 at level 18 to 5.5 at level 25.  The champion's asymptotic class
  rate is at least the derived-subgroup rate, about 0.385 per level.
- Non-metabelian seed scan: of 32768 m=3 machines, 5838 are moderate
  at level 6, and a 300-sample has 48 non-metabelian machines.  The
  best has order 1024, derived 128, abelianization 8, 37 classes and
  ratio 2.31, but the seeds explode by level 7.  A level-10 scan
  leaves 1522 machines, and a 352-sample is entirely metabelian.
  Slow machines are metabelian, non-metabelian machines are
  explosive, so the subexponential object is outside this family.
- Cloud-extension champion candidate.  `champion_cloud_extension.json`
  records the winner of the cloud lifting on the mutated m=4 champion
  with its construction script `cloud_tower_g13_record.g` and log.
  The parent G13 has order 512, 32 classes, abelianization C_2 x C_8,
  derived subgroup 32, center 2 and nilpotency class 6.  The scan has
  dim H^2 = 6 and the minimum split set 1, attained by twelve codes.
  The greedy code 22, coefficients [0, 1, 1, 0, 1, 0], splits the
  unique class of size 16 and centralizer 32, so k(E) = 34.  The
  extension E14 has order 1024, 34 classes, abelianization C_2 x C_8,
  derived subgroup 64, center 2 and nilpotency class 7.  The greedy
  tower continues 38, 40, 65 at orders 2048, 4096, 8192 with codes
  16, 16, 2 and minimum splits 3, 1, 24.  It beats the champion's
  32, 40, 40, 56, 56 at levels 14 to 16 and loses at 17.  This is an
  abstract central-extension tower, not a self-similar group, and it
  is the last cloud candidate.  The m=4 projected champion remains
  the best realised automaton candidate.
- The validation gate requires a tail plateau of at most two levels,
  a passing certificate and a better aligned rate.
  `validate_proposals.py` automates it, and the search records the
  top archive points in its output.
- Structural comparison.  The evolutionary champion is affine over
  F_2^4, but only eight of its sixteen states are reachable from the
  generators, so its effective core is three-dimensional like the m=3
  champion, with different tables, equal translations t0 = t1 = 14
  and output s_0 XOR s_2.  At level 12 both champions have order 512,
  abelianization C_2 x C_8, derived subgroup 32 and center 2.  The
  growth laws are the same shifted by one order bit: the order
  exponent gains about 0.556 per level over levels 16 to 25 and
  k scales as |G|^0.53 in both.  The lower class numbers are an
  offset, not a slower rate, so the evolutionary champion is a close
  sibling, not an escape.
- Level-26 attempts failed at the memory ceiling, first at -o 26g and
  then at the machine maximum -o 28g -K 30g.  Level 25 is the verified
  horizon.  The way past it is the metabelian reduction to the abelian
  derived subgroup.
- The long-window certificate is implemented in `automaton_action.py`
  and wired into `large_search.py` as `cert_window` and `budget`.
- The economical 1024-state candidate has k19 = 1552, order 2^24, and
  a positive relative slope, +0.067 over 14 to 19, so it does not beat
  the tower.
- The central-extension split test is validated at levels 10 to 11:
  k11 = 92 + 1 + 7 = 100.  The four-shard level-19 count failed on
  memory, with two shards killed, and needs a one- or two-process
  rerun.
- Zero-fill embedding is exact exactly when a[x][m-1] = 0.  The
  champion satisfies it and reproduces its exact sequence at m=4, 5
  and 8.  The candidate has a[1][9] = 1 and its m=11 zero fill
  collapses to [1, 2, 4, 4, 8, 8, 8, 8, 16, 16, 16].
- The fast champion profile computes the order first and counts
  classes in a pc-group image.  At level 21 the pc class count takes
  5.7 s against 73.7 s for the direct permutation-group classes.

## Caveats

The continuous split space maps to central-extension towers, not
directly to self-similar groups. The compatibility coordinate is a
certified necessary condition at the natural node, not a full feasible
set. The outer weighted family is the layer where the map back to a
self-similar group is structural. The asymptotic rate requires the
log/max-plus form and a stationary family; the finite data cannot
determine it.

The automaton tables are discrete. The continuous automaton layer is a
relaxation whose atoms are the actual automata, and the action is
integer-valued at the atoms. Finite-level data can rank candidates but
cannot certify subexponential growth. The m=2 ground truth is reached
with the entropy floor at a larger budget, while the m=3 check remains
coverage-limited, so large-state results from the cross-entropy remain
provisional. The template family itself limits what the search can
reach, and the cyclic template is not nested, so cross-size warm starts
are exact only under the top-coefficient condition.

The champion's lead is not yet asymptotic.  Its most recent two-level
rate at the 21 and 22 growth steps is 0.39, above the tower's 0.32, so
the negative long-window slope is partly a low intercept.  The class
growth is stepwise and mirrors the order growth, so the rate depends
on the window.  Level 25 is the next test, and after it the question
is whether the order at 65536 is another temporary plateau or a
ceiling.  The level-19 split count is also pending after the memory
failure of the four-way run.
