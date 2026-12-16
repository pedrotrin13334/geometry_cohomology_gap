# Higher-state synthetic near-miss search (2026-12-16)

Script: `scripts/higher_state_synthetic_search.py`.

Construction: state 0 fixed trivial identity; active states (k1_v2>=3)
carry 3-cycle root outputs (all finite level quotients remain 3-groups)
and transitions over the state set.  3,707 unique tables from random
S=4,5,6/A=3,4 families and structured lifts (extra 1-3 active states) of
the Osin near-miss seeds and the A=3 two-active-state synthetic family.
Screen: Myhill-Nerode k1_v2>=3, C-core levels 1-3 (order cap12000);
350 candidates ball-censused (A=3 m4; A=4 m3), R=8, cap8000.

## Results

- Screened 3,707; higher minimal-state valid 3,385; ball-evaluated 350.
- 13 stage-1 proxy records; **0 stage-2 proxy; 0 stage-1&2**.
- Best uncapped stage-1 records are lifts of `osin_05_7ecf8567`
  (`lift_osin_05_7ecf8567_1`, S=5,A=3,k1=4):
  - `e7b553b623`: h=0.421, margin=0.146, beta=1.069, ratio=2.50, ball=5165,
    exact level-3 ORDER_BOUND (>10000).
  - Others: h=0.381-0.461, margin=0.148-0.166, ratios 2.38-2.60.
- Several A=4 S=4-7 candidates hit the cap8000 with h~0.35-0.38 and
  margin~0.047-0.054, but are capped (stage flags false). One uncapped
  candidate `c3fa42244f` (S=4,A=4,k1=3) had h=0.300, margin=0.0507,
  beta=1.099 but ratio=1.0 (plateau/slow growth).
- No higher-state synthetic candidate crossed both stage 1 and stage 2;
  forcing the 3-cycle/3-group characteristics at larger minimal state
  counts mainly produced higher type entropies (h~0.35-0.46) or capped
  ball growth, not an improved near-miss.

Files: `output/higher_state_synthetic_results.json`,
`data/higher_state_synthetic_results.json`.
