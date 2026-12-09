# Exhaustive 4-state binary automaton screen

Screens all `4^8 * 2^4 = 1,048,576` invertible Mealy machines with four
states and a binary alphabet. For each machine it computes the level
quotients `G_1,G_2,G_3`, keeps the growing ones, and records the class
numbers and the exponent

    eta_n = log(k_n / k_{n-1}) / log(|G_n| / |G_{n-1}|).

The machine index is sharded modulo 8, so eight GAP processes cover the
space in parallel. The probe measured about 0.41 ms per machine, so the
full space is about 43 minutes on one core.

## Reproduce

```bash
for i in 0 1 2 3 4 5 6 7; do
  sed "s/SHARD := 0;/SHARD := $i;/" aut4_shard.g > /tmp/aut4_$i.g
  gap -q -A /tmp/aut4_$i.g > /tmp/aut4_$i.txt 2>&1 &
done
wait
python3 parse_aut4.py
```

The parser joins the wrapped GAP output, ranks the machines by `eta_3`,
and writes `aut4_scored.csv`.

## Result

All 1,048,576 machines were processed in 21 minutes on eight shards.
882,345 have growing level orders. The maximum level-3 order in the whole
space is 128, and the maximum number of level-3 classes is 20. The best
nontrivial pattern is

    |G1|,|G2|,|G3| = 2, 8, 128,   k = 2, 5, 20,   eta3 = 0.5.

No 4-state binary automaton in this space has a level-3 quotient larger
than 128. The space is too small to host higher-order growth; the
Grigorchuk group requires its fifth trivial state. The exhaustive route is
closed at four states.

Compressed outputs: `aut4_scored.csv.gz` and the eight raw shard files
`aut4_0.txt.gz` to `aut4_7.txt.gz`.
