# Ledger of provable laws and atlas directions for Guba-Sapir

Two paths are tracked.

* **Counterexample path.** A finitely presented group with
  exponential word growth, positive gap-margin, and a
  distortion or support label that makes the class-growth rate
  vanish. The branch region is the target. Finite
  presentability is the barrier.
* **Proof path.** A theorem that finite presentability and
  exponential word growth force either a non-positive
  gap-margin or polynomial distortion, so the class count
  converts to exponential conjugacy growth. The contracting
  route uses Nekrashevych's question. The non-contracting route
  uses the torsion obstruction.

## Laws

| id | law | status | Guba-Sapir role | difficulty | priority |
|---|---|---|---|---|---|
| L1 | Class-growth conversion | theorem under distinctness and uniform distortion | final step from class count to exponential conjugacy growth | medium | P0 |
| L2 | Uniform distortion bound | known for torsion-free Baumslag and torsion lamplighters, open for general self-similar towers | polynomial distortion plus exponential k(G_n) gives exponential conjugacy growth, the proof path | hard/open | P0 |
| L3 | Gap exponent and q <= g | conditional, verified q <= g on 8/8 named levels | validates the q-margin and locates the branch candidate | medium | P0 |
| L4 | Expander safe-side lemma | conditional on L1 and the mixing-time hypothesis | proof path for the expander and finite-simple region | easy/medium | P1 |
| L5 | Support-label theorem | proved in special cases (two-class order invariant, field orbit), open in general | makes the source-channel-distortion inequality a theorem, counterexample path | hard | P1 |
| L6 | Finite presentability of branch groups | open | the branch counterexample needs a finitely presented representative, the proof path needs finite presentability to force polynomial growth or distortion | very hard | P0 |
| L7 | Torsion obstruction | known (Cleary, Kochloukova-Sidki, Dantas-Sidki, Bartholdi-Sunic) | rules out the hybrid tower with finite local groups, points the counterexample path to torsion-free self-similar groups | known | P1 |
| L8 | Class-information sandwich | theorem, upper bound checked 156/156, lower bound unchecked | bounds class richness and underpins the maximal-merging line | easy for the lower-bound verification | P1 |
| L9 | Maximal-merging feasibility | theorem, 42% of levels and 27% of families | classifies where the maximal-merging template works and where non-maximal actions are needed | easy | P2 |
| L10 | Wreath-product class number | theorem via Clifford theory, GAP 7/7 | exact non-maximal template, core/exceptional classifier | done | P2 |
| L11 | Two-step iterated feasibility | derivable | extends the template beyond one extension, tower region | medium | P2 |
| L12 | Source-channel criterion | theorem | forces class survival, the field-orbit obstruction | easy | P2 |
| L13 | L3 order law | empirical | quantitative forecast, not core to Guba-Sapir | easy | P3 |
| L14 | Level-slope sign law | empirical | direction of the class information along a tower | easy | P3 |
| L15 | q-distortion margin | conditional/empirical | locates the Guba-Sapir candidate region | easy | P1 |

## Atlas directions

| id | direction | measurement | law tested | decision | priority |
|---|---|---|---|---|---|
| D1 | Populate the q = g boundary | q, gap, g, alpha, iota, delta, delta_g | L3 | locate where the q-margin switches validity | P0 |
| D2 | Populate the q > g safe side | q, gap, g, iota, alpha | L4 | test whether delta_g <= 0 and the region is safe | P1 |
| D3 | Populate the q <= g branch side | q, gap, g, alpha, iota, delta_g | L3, L10, L15 | test whether the branch gap-margin stays positive with level | P0 |
| D4 | Measure distortion and mixing directly | word length of level classes, mixing time, lambda_1 | L1, L2, L3 | test the mixing-time hypothesis and the polynomial distortion route | P0 |
| D5 | Compute kernel class counts | k(N), lower sandwich bound, source-channel criterion | L8, L12 | tighten the class-information bounds and the maximal-merging region | P1 |
| D6 | Populate torsion-free self-similar groups | distortion, q, gap, alpha, iota | L2, L6, L7 | test whether exponential distortion coexists with self-similarity and finite presentability | P0 |
| D7 | Populate the iterated extension and tower region | alpha, iota, q, gap, order, classes | L9, L11 | test whether iterated extensions reach the non-maximal region | P2 |
| D8 | Run the q pass on the Monte Carlo sweep | q, gap, g, delta, q <= g | L3, L4, L15 | measure the q <= g distribution and the margin outside the atlas | P0 |

## The decision tree

1. Measure q, gap, g, alpha, iota on the branch and self-similar
   levels. The q pass does this for the named groups and the
   Monte Carlo sample.
2. If the branch region stays on `q <= g` with positive
   gap-margin as the level grows, the counterexample path
   requires a finitely presented branch group. That is L6,
   Kourovka 15.13, open.
3. If the branch region crosses to `q > g`, the safe-side lemma
   L4 applies and the class-growth bound survives. The proof
   path then needs polynomial distortion, L2.
4. If the distortion of the level classes is polynomial and
   the level classes are distinct, L1 converts the exponential
   class count into exponential conjugacy growth. That proves
   Guba-Sapir for the family.
5. The missing measurements are D4, direct distortion and
   mixing, and D5, the kernel class counts. The missing
   theorems are L2, L5 and L6.

## Immediate priorities

* D4: measure the distortion and mixing time on the named
  groups and small automata levels. This is the central
  Guba-Sapir input.
* D6: find torsion-free self-similar groups with exponential
  distortion. This is the known counterexample mechanism.
* D3 and D8: keep populating the branch side and the q pass.
* L8 and L12: compute the kernel class counts and close the
  sandwich lower bound. This is cheap and provable.
* L11: derive the two-step tower feasibility. This extends the
  template to the tower region.

## Caveats

* The status column is a reading of the literature and the
  atlas, not a formal proof assistant check.
* The q-margin is conditional on L3. The strong q-bridge is
  false for expanders.
* The branch candidate is not a counterexample. It is the
  region where the standard bound stops and finite
  presentability is open.

The tables are `law_ledger` and `atlas_directions`.
