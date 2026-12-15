# Named-family ball census

The named exponential branch groups tested with the entropy-gap
sieve, using explicit level actions exported from the FR package.

## Method

A GAP script builds the group with FR (`GuptaSidkiGroups(3)`,
`HanoiGroup(3)`, `BasilicaGroup`, `FabrykowskiGuptaGroups(3)`),
computes `ActivityPerm` of the generators at level \(m\), and writes
the permutations to a text file.  `named_family_ball_census.py` then
BFS the ball with the generators and inverses and reports
\(\beta\), \(h_{\text{type}}\), \(\gamma_{\max}\) and the margin.

## Results at \(R=8\)

| family | level \(m\) | points | ball | types | \(\beta\) | \(h_{\text{type}}\) | margin |
|---|---|---|---|---|---|---|---|
| Gupta--Sidki \(G(3)\) | 6 | 729 | 1,021 | 19 | 0.866 | 0.368 | 0.220 |
| Hanoi \(H(3)\) | 6 | 729 | 766 | 13 | 0.830 | 0.321 | 0.136 |
| Basilica | 8 | 256 | 7,543 | 58 | 1.116 | 0.508 | 0.127 |
| Fabrykowski--Gupta | 6 | 729 | 1,021 | 10 | 0.866 | 0.288 | 0.105 |

All four have exponential ball growth and a positive margin.  The
named exponential families tested so far (alternating tower,
Bishop--Schesler, Gupta--Sidki, Hanoi, Basilica, Fabrykowski--Gupta)
all survive the sieve.

## The different tower sources

1. **The paper's growing tower:** \(G_n=L_n\wr G_{n-1}\) with
   \(L_n=A_{n+4}\) varying.  No finitely presented realization
   (direct limit not f.g., dense subgroup not f.p.).  The measured
   conjugacy growth of the dense subgroup has a positive gap.
2. **The atlas `tw_{d,i}` family:** iterated wreath products
   \(A\wr G_{n-1}\) with a fixed transitive group \(A\), scanned over
   all transitive groups of degrees 2--8.  A different group source;
   class-poor candidates by the growth table but no ball actions yet.
3. **The fixed towers \(V_d(H)\):** finitely presented, never
   class-poor.
4. **The generalized Grigorchuk family:** all non-dihedral members
   have intermediate word growth by FR's documentation, so excluded
   by the exponential hypothesis.

Data: `ball_census` table of `atlas.sqlite` under `named_gs3`,
`named_hanoi`, `named_basilica`, `named_fg`.  Scripts:
`named_family_ball_census.py` and the FR export scripts.
