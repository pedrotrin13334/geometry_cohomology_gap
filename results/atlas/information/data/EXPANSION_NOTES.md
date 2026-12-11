# Atlas expansion: first information results

## Files

- `data/atlas_info.sqlite`: the canonical atlas plus the Paper B information
  layer, the fine orbital fingerprint, and the pair-level fine cover.
- `data/atlas_extended.sqlite`: the same, plus the extension action table and
  the residual loss profiles for the further families.
- `data/information_level.tsv`: one row per presentation and level.
- `data/residual_loss_raw.log`, `data/residual_loss_families_raw.log`:
  raw GAP output.
- `data/extension_action_raw.log`, `data/basilica_twist_raw.log`: raw
  extension data.
- `experiments/`: the scripts that build every table.

## Tables added

`information_level` (2,592 rows): class information, class entropy, expected
defect, alpha, orbital information, barcode entropy, extension invariants.

`residual_loss` and `residual_loss_dist`: exact transport profiles for the
Grigorchuk and Basilica towers.

`residual_loss_families` and `residual_loss_families_dist`: exact transport
profiles for Fabrykowski-Gupta and Gupta-Sidki. Hanoi is partial.

`site_information`: the unique information and pairwise mutual information of
the five sites over the 100,848 decidable pairs.

`level_information_content`: the Paper B level information content for the
Grigorchuk and Basilica towers.

`orbital_fine`: the orbital rank, colored Betti number, and colored edge
count per presentation and level.

`pair_fine`: the pair table recomputed with the fine orbital fingerprint.

`pattern_fine`, `family_five_fine`: the pattern counts and the all-five counts
by family under the fine fingerprint.

`extension_action`: the action defect and outer action defect for the level
kernels of the two towers.

`extension_level`: the same plus the cocycle defect where computable.

`site_scope`: the group-level versus presentation-level tag for each site.

## Key result 1: the fine orbital fingerprint raises the cover

The orbital site was compared by orbital rank only. The payload already
contains the colored Betti number `ob1`. Recomputing the pair table with `ob1`
changes the cover:

| pattern | coarse orbital | fine orbital |
|---|---:|---:|
| 11111 all five | 27,537 | 32,337 |
| 11110 four, Gibbs agrees | 56,099 | 56,099 |
| 11000 growth and cloud only | 6,002 | 6,002 |
| 00000 none | 5,462 | 5,462 |
| 11011 growth, cloud, orbital, Gibbs | 127 | 656 |
| 00011 orbital and Gibbs only | 7 | 146 |
| 00111 extension, orbital, Gibbs | 4 | 20 |
| 01111 cloud, extension, orbital, Gibbs | 3 | 6 |
| 11101 four, orbital agrees | 4,910 | 110 |
| 11001 growth, cloud, Gibbs only | 530 | 1 |
| 00001 Gibbs only | 142 | 3 |
| 00100 extension only | 1 | 1 |

The fine orbital adds 4,800 all-five pairs and nearly eliminates the pure
Gibbs witnesses. The unique extension witness `tw_8_2` versus `tw_8_3`
survives.

The caveat: `ob1` depends on the chosen generating tuple, so it is a
presentation-level coordinate. The group-level all-five count remains 27,537.
The paper must report both, with the scope tag.

## Key result 2: the information decomposition

Over the 100,848 decidable pairs, with the fine orbital:

| site | unique information (bits) |
|---|---:|
| Gibbs | 0.831 |
| extension | 0.048 |
| orbital | 0.012 |
| level growth | 0.0008 |
| cloud | 0.0002 |

Gibbs is the main independent axis. Extension is second. The fine orbital
raises the cover but lowers orbital's unique information, because it becomes
more correlated with extension and Gibbs. The pairwise mutual information
`I(orbital; gibbs)` rises from 0.000002 to 0.063.

## Key result 3: extension action defects

The level kernels give the following action defects. All computed values have
`I_alpha = I_alpha_out`, so the action is outer-faithful.

| tower | m=2 | m=3 | m=4 | m=5 |
|---|---:|---:|---:|---:|
| Grigorchuk | 1 | 3 | 7 | 12 |
| Basilica | 1 | 3 | 6 | 12 |

The cocycle defect is exact at the small kernels:

| tower | m | kernel | quotient | I_c | split |
|---|---:|---:|---:|---:|---|
| Grigorchuk | 2 | 4 | 2 | 0 | yes |
| Grigorchuk | 3 | 16 | 8 | 0 | yes |
| Grigorchuk | 4 | 32 | 128 | out of reach | no |
| Basilica | 2 | 4 | 2 | 0 | yes |
| Basilica | 3 | 8 | 8 | out of reach | no |

The jump from split at level 3 to nonsplit at level 4 for Grigorchuk is the
first non-abelian obstruction in the tower. At level 5 the Grigorchuk kernel
is nonsplit with `I_alpha=12`, reproducing the benchmark.

The section profile prefix for the level-3 kernels is in
`section_profile_prefix`. Both towers evaluate the first 1,000,000 normalized
sections. Grigorchuk has 268,435,456 sections in total and finds a prefix
minimum of 4 distinct cocycle values with 1,026 minimizers. Basilica has
2,097,152 sections in total and finds a prefix minimum of 4 with 32
minimizers. These are prefix minima, not certificates of the global minimum.
The exact split flag remains authoritative: Grigorchuk level 3 splits, so its
global minimum is 1. Basilica level 3 does not split, so its global minimum is
at least 2 and is not determined by the prefix.

## Key result 4: residual loss profiles

Exact element-weighted transport loss, in bits:

| family | m=2 | m=3 | m=4 | m=5 |
|---|---:|---:|---:|---:|
| Grigorchuk | 0.750 | 2.266 | 3.803 | 7.998 |
| Basilica | 0.750 | 1.781 | 4.213 | - |
| Fabrykowski-Gupta | 2.583 | 7.297 | - | - |
| Gupta-Sidki | 1.409 | - | - | - |

The zero-loss fraction collapses: Grigorchuk 0.25, 0.0156, 0.000488,
4.8e-7. Basilica 0.25, 0.0313, 0.000488. The expected loss is the difference
of the expected defects, so the transport identity holds in expectation.

## Key result 5: level information content

`I_n = log2|G_n| + log2(1+b1) + H_n`:

| tower | n=2 | n=3 | n=4 | n=5 |
|---|---:|---:|---:|---:|
| Grigorchuk | 4.014 | 9.016 | 15.020 | 26.020 |
| Basilica | 3.035 | 7.032 | 14.030 | 26.03 (b1 missing) |

The path term is `n-1` for Grigorchuk and `n-2` for Basilica at the computed
levels. The Gibbs term is 0.014 to 0.030 bits. The state term dominates.

## Key result 6: the deep hubs are class-rich, not class-poor

The top all-five presentations are small automata, not class-poor towers.
The deep profiles are in `deep_hubs`.

The two champions stabilize:

| name | level 10 | level 11 | level 12 |
|---|---|---|---|
| champ_m3 | order 512, 32 classes | order 512, 32 classes | order 512, 32 classes |
| champ_m4 | order 256, 28 classes | order 256, 28 classes | order 512, 32 classes |

Both end at the same finite group, with spectrum
`16:320;32:112;64:56;128:20;256:2;512:2`. They are finite-level
fingerprints, not growth examples.

Two hubs keep growing and show opposite patterns:

- `a3_7797be5f77` has \(k_n = 6 + 2^{n-2}\) for \(n\ge3\) and
  \(|G_n| = 2^{n+1}\). The class exponent falls from 0.831 at \(n=3\) to
  0.743 at \(n=5\), then rises to 0.820 at \(n=10\). The limit is 1, not 0.
- `a4b_742f520864` has \(|G_n| = 2^{\lfloor 3n/2\rfloor}\). The class
  number grows from 2 at \(n=1\) to 8,960 at \(n=10\). The exponent rises
  from 0.774 to 0.875, with no sign of decay.

The other hubs stabilize at small finite groups: `a3_49fac96780` at order
16, `a4b_896a84ea76` at order 32, `a3_5cc3f2be66` and `a4b_aaf209b8b6` at
order 4.

The pattern is that the all-five cover is dominated by class-rich finite or
slowly growing automata. The class-poor towers (A4 to A7, growing rank) do
not dominate the cover. The five-site necessity is a fingerprint-richness
phenomenon, not a class-poorness phenomenon.

## Key result 7: the canonical orbital complex

At level 4, for the rare `01111` pairs:

| name | order | orbitals | colored edges | b1 |
|---|---:|---:|---:|---:|
| a3_7ec096660c | 128 | 6 | 240 | 225 |
| a3_beaa01f448 | 128 | 5 | 208 | 193 |
| a3_ccbad7d87f | 128 | 5 | 208 | 193 |
| a4b_a26cb93577 | 128 | 5 | 208 | 193 |

The canonical complex separates `a3_7ec096660c` from the other three. The
other three have identical canonical orbital data, so their separation comes
from another site. The orbital complex is a group-level certificate, unlike
the fine `ob1` fingerprint.

## Cache and rebuild

The expensive GAP results are stored in `data/` and in the atlas tables. The
Python build does not rerun GAP. `python3 experiments/build_all.py` rebuilds
`atlas_info.sqlite` and `atlas_extended.sqlite` from the stored logs in a few
seconds. The `computation_log` table records the script, raw log, table and
status for every layer. See `data/CACHE.md`.

## Where to push next

1. Promote the fine orbital fingerprint to a first-class presentation-level
   site and rebuild the site summary around `pair_fine`.
2. Compute the extension profiles for the wreath tower family `tw_8_*` at
   the level kernels, not just the abelian invariants.
3. Push the top hubs (`champ_m3`, `champ_m4`, `a4b_742f520864`,
   `a3_5cc3f2be66`) to levels 6 to 8.
4. Finish the transport profiles for Hanoi and Gupta-Sidki level 3.
5. Compute the canonical Fisher-colored orbital complex on the rare pairs to
   get a group-level orbital witness.
6. Run the product construction for a strict hub.
7. Compute the full five-site profile at the deepest common level for the
   rare patterns `01111`, `00111`, `00101`, `00011`, `11100`, `00100`.

## Caveats

- The fine orbital `ob1` is presentation-level.
- The `extension_level` rows with `status = prefix_unavailable` have an exact
  action defect and no cocycle defect. They are not complete extension
  profiles.
- Hanoi residual loss is partial. The class computation at level 2 did not
  finish within the timeout.
- The information decomposition is descriptive. The pair relation is not the
  isomorphism relation, and the mutual information is not bias-corrected.
