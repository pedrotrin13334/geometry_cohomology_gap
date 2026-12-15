# Plan: from the fiber bound to the general statement

## The goal

Prove the **entropy-gap theorem**:

> A finitely generated branch group of exponential word growth has
> exponential conjugacy growth.  Concretely, the ball of radius
> \(cR\) in the level quotient \(Q_n\) meets at least \(e^{\alpha R}\)
> classes for some \(\alpha>0\) and infinitely many \(n\).

By the transfer principle \(f_G(R)\ge f_{Q_n}(R)\), this implies the
branch-group conjecture.

## The reduction (current state)

1. **Transfer.** \(f_G(R)\ge f_{Q_n}(R)\) for every level quotient.
   Proved and general.
2. **Conditional theorem.** If the ball has \(|B(R)|\ge e^{\beta R}\)
   elements, the level-\(n\) action is faithful on the ball, and every
   cycle-type fiber has size at most \(e^{\gamma R}\) with
   \(\gamma<\beta\), then the ball meets at least \(e^{(\beta-\gamma)R}\)
   classes.  Proved from the definitions.
3. **Missing lemma.** Prove the fiber bound \(\gamma<\beta\) from the
   branch-group structure.  The proposed route is the dual of Fink's
   recursion: a dependence-aware portrait recursion, with the
   section-length budget counting shared letters once, and the
   top-data entropy \(\eta\) bounded below \(\beta\).

## Evidence collected

- Fiber margins \(\beta-\gamma_{\max}\):
  alternating \(W_3\) \(0.405\), \(W_4\) \(0.462\), Bishop--Schesler
  level 3 \(0.408\); a2t sample gaps \(0.39\)--\(0.70\).
- Exact-class diagonal \(16,174,1107\) with rates
  \(0.693,0.860,0.879\).
- Whole-atlas automata sweep (112 exponential presentations: 36 a3,
  25 a2t, 32 a3t, 19 a4b), running with incremental output.
- First candidate: `a3_af24d37a59` (index 98), \(R=8\), ball 246,
  types 5, max fiber 182, \(\beta=0.688\),
  \(\gamma_{\max}=0.651\), margin \(0.038\), last ball ratio \(1.17\).
  The low ratio suggests a slow or intermediate group; it needs
  triage before being called a falsifier.

## The plan

1. **Finish the sweep.** Complete all 112 presentations and record
   every row in the atlas.
2. **Triage candidates.** A candidate is real only if it keeps
   \(\beta>0\) and margin \(\to0\) as the radius grows.  Rerun each
   candidate at a higher level (two more levels) and a larger radius;
   compare the ball growth ratio to classify exponential versus
   intermediate growth.
3. **If no candidate survives:** the fiber bound holds on the atlas
   class.  Then:
   - state the entropy-gap conjecture for self-similar branch groups
     of bounded section growth;
   - prove the dual recursion: portrait counting, shared-letter
     budget, top-data entropy \(\eta<\beta\);
   - extend first to self-similar bounded-section branch groups, then
     to the stated branch-group hypothesis (subdirect level
     quotients, unbounded simple local factors).
4. **If a candidate survives:** compute its actual conjugacy growth
   with exact-class counts.  It refutes the entropy-gap strengthening;
   whether it refutes the branch-group conjecture depends on whether
   its class growth is subexponential.
4b. **Cycle-type degeneracy check.**  A type-poor group is not
   automatically a falsifier.  The case `a2t_ef03468c01` has ball
   ratio about 2, but the cycle-type and wreath-class invariants both
   saturate at 8, while the level class numbers \(3,11,35,107\) grow
   at rate \(1.188\).  The cycle-type bound is sufficient but not
   necessary.  Candidates must be checked against the exact level
   class budget; the exact-class entropy is the right object.
5. **Record everything** in `atlas.sqlite`: `ball_census`,
   `fiber_census`, the sweep table, and the notes.

## What the plan would give

- **If the sweep passes:** exponential conjugacy growth for every
  tested exponential family, no counterexample in the atlas, and the
  general statement reduced to one lemma with measured constants.
  The original branch-group conjecture still needs the lemma proved
  for all branch groups, not only the tested class.
- **If the sweep fails:** a counterexample candidate and a precise
  boundary for the general statement, which is equally valuable.

## Files

- `GENERAL_PATH.md`, `ATLAS_SYNTHESIS.md`: the reduction and the data.
- `ball_fiber_census.md`: the fiber margins.
- `automata_ball_census.md`: the automaton samples.
- `automata_fiber_sweep.py`: the sweep; output
  `automata_fiber_sweep.tsv`, log `automata_fiber_sweep.log`.
- `atlas.sqlite`: tables `ball_census`, `fiber_census`.
