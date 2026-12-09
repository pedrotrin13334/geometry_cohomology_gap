# Results

## Grigorchuk group

- `grigorchuk/spectra.csv`: centralizer spectra of the level quotients
  `G_n` for `n = 1..6`. Columns: level, group order, number of conjugacy
  classes, centralizer size, multiplicity.
- `grigorchuk/orbitals.csv`: orbital ranks of the level actions on
  `X^n` for `n = 2..9`.
- `grigorchuk/twist_pairs_levels_2_4.csv`: twist pairs of the level
  extensions `1 -> N -> G_n -> G_{n-1} -> 1`. Levels 2 and 3 split. Level 4
  does not split and has faithful action defect `I_alpha = 7`. Its cocycle
  defect is not evaluated, since `32^127` normalized sections are out of
  reach of enumeration.
- `raw/`: raw GAP outputs. The level-6 spectrum took about 111 seconds and
  produced 61,216 conjugacy classes and 37 distinct centralizer sizes.

## Reproduce

From the package root:

```bash
gap -q -A results/grigorchuk/export_spectra.g
gap -q -A results/grigorchuk/export_orbitals.g
```

The scripts assume the package is installed in `~/.gap/pkg` or otherwise
visible to GAP.

## Notes

The level-6 calculation is the first value beyond the earlier paper. It uses
conjugacy classes of the pc group, not element enumeration of the
`2^42` elements.
