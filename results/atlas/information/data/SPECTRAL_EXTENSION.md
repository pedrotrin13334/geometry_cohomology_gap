# Extended full spectra: channel levels 3 and 4 and deeper named levels

C116 covered 36 levels. This run adds 22 rows: the eight
channel candidates at levels 3 and 4, Grigorchuk and Basilica
at levels 5 and 6, FG3 at level 4, and GS3 at level 4. The
spectral table now has 58 rows. The summary is rebuilt from
the whole table.

## New rows

| source | name | n | degree | q | gap | g | d_s peak | C peak |
|---|---|---|---|---|---|---|---|---|
| channel | auto_001223 | 3 | 27 | 0.1996 | 0.1866 | 0.5094 | 2.433 | 0.0638 |
| channel | auto_001223 | 4 | 81 | 0.1722 | 0.1437 | 0.4415 | 3.139 | 0.0265 |
| channel | auto_002498 | 3 | 27 | 0.3367 | 0.1359 | 0.6055 | 1.902 | 0.0479 |
| channel | auto_002498 | 4 | 81 | 0.3059 | 0.0823 | 0.5682 | 2.383 | 0.0210 |
| channel | auto_011953 | 3 | 27 | 0.3747 | 0.0256 | 1.1123 | 1.604 | 0.0351 |
| channel | auto_011953 | 4 | 81 | 0.3503 | 0.0059 | 1.1662 | 1.805 | 0.0126 |
| channel | auto_015357 | 3 | 27 | 0.3642 | 0.1059 | 0.6812 | 1.713 | 0.0376 |
| channel | auto_015357 | 4 | 81 | 0.3560 | 0.0467 | 0.6971 | 2.033 | 0.0153 |
| channel | auto_022118 | 3 | 27 | 0.2287 | 0.0949 | 0.7144 | 2.086 | 0.0501 |
| channel | auto_022118 | 4 | 81 | 0.2091 | 0.0587 | 0.6452 | 2.573 | 0.0190 |
| channel | auto_025434 | 3 | 27 | 0.3519 | 0.0713 | 0.8012 | 1.721 | 0.0372 |
| channel | auto_025434 | 4 | 81 | 0.3395 | 0.0146 | 0.9611 | 1.783 | 0.0128 |
| channel | auto_039152 | 3 | 27 | 0.2592 | 0.1682 | 0.5408 | 1.957 | 0.0476 |
| channel | auto_039152 | 4 | 81 | 0.2030 | 0.1583 | 0.4195 | 2.845 | 0.0257 |
| channel | auto_047678 | 3 | 27 | 0.2268 | 0.0703 | 0.8054 | 1.767 | 0.0431 |
| channel | auto_047678 | 4 | 81 | 0.2041 | 0.0525 | 0.6706 | 2.376 | 0.0188 |
| named | basilica | 5 | 32 | 0.3437 | 0.0123 | 1.2685 | 1.270 | 0.0214 |
| named | basilica | 6 | 64 | 0.3437 | 0.0046 | 1.2966 | 1.307 | 0.0114 |
| named | fg3 | 4 | 81 | 0.2476 | 0.0039 | 1.2626 | 1.348 | 0.0094 |
| named | grigorchuk | 5 | 32 | 0.3115 | 0.0032 | 1.6567 | 1.050 | 0.0174 |
| named | grigorchuk | 6 | 64 | 0.3123 | 0.0008 | 1.7137 | 1.076 | 0.0088 |
| named | gs3 | 4 | 81 | 0.2543 | 0.0159 | 0.9424 | 1.912 | 0.0146 |

## Validation against the channel follow-up

| name | level | q | q ref | gap | gap ref |
|---|---|---|---|---|---|
| auto_011953 | 3 | 0.3747 | 0.3747 | 0.0256 | 0.0256 |
| auto_011953 | 4 | 0.3503 | 0.3503 | 0.0059 | 0.0059 |
| auto_025434 | 3 | 0.3519 | 0.3519 | 0.0713 | 0.0713 |
| auto_025434 | 4 | 0.3395 | 0.3395 | 0.0146 | 0.0146 |
| auto_002498 | 3 | 0.3367 | 0.3367 | 0.1359 | 0.1359 |
| auto_002498 | 4 | 0.3059 | 0.3059 | 0.0823 | 0.0823 |

The q and gap values reproduce the channel follow-up. The
spectra use the same generator images, so the full spectra
are consistent with the earlier q pass.

## The channel class at levels 2, 3 and 4

| name | level | q | gap | g | d_s peak |
|---|---|---|---|---|---|
| auto_011953 | 2 | 0.4275 | 0.1376 | 0.9026 | 1.298 |
| auto_011953 | 3 | 0.3747 | 0.0256 | 1.1123 | 1.604 |
| auto_011953 | 4 | 0.3503 | 0.0059 | 1.1662 | 1.805 |
| auto_025434 | 2 | 0.3889 | 0.2168 | 0.6957 | 1.460 |
| auto_025434 | 3 | 0.3519 | 0.0713 | 0.8012 | 1.721 |
| auto_025434 | 4 | 0.3395 | 0.0146 | 0.9611 | 1.783 |
| auto_002498 | 2 | 0.3858 | 0.2292 | 0.6705 | 1.418 |
| auto_002498 | 3 | 0.3367 | 0.1359 | 0.6055 | 1.902 |
| auto_002498 | 4 | 0.3059 | 0.0823 | 0.5682 | 2.383 |

The sibling `auto_011953`, Hanoi3 `auto_025434` and the dense
group `auto_002498` keep distinct spectral profiles at levels
3 and 4. The sibling has the smallest gap and the largest gap
exponent. The dense group has the largest gap. The ordering is
the same as at level 2.

## The named trends

| group | levels | q sequence | gap exponent sequence | d_s peak sequence |
|---|---|---|---|---|
| grigorchuk | 1 to 6 | 0.062 0.250 0.297 0.309 0.312 0.312 | 1.00 1.19 1.44 1.57 1.66 1.71 | 0.56 0.82 0.92 1.00 1.05 1.08 |
| basilica | 1 to 6 | 0.250 0.437 0.375 0.344 0.344 0.344 | 0.00 0.89 1.11 1.19 1.27 1.30 | 0.56 0.84 1.08 1.20 1.27 1.31 |
| fg3 | 1 to 4 | 0.125 0.222 0.242 0.248 | 0.26 0.90 1.14 1.26 | 0.93 1.20 1.31 1.35 |
| gs3 | 1 to 4 | 0.125 0.264 0.261 0.254 | 0.26 0.52 0.80 0.94 | 0.93 1.50 1.78 1.91 |

The Grigorchuk and Basilica q sequences continue the decline
seen in C116. The gap exponent continues to rise and the
spectral dimension grows. The deeper levels do not change the
qualitative picture.

## Coverage

The spectral table has 58 rows and
52 connected levels. The channel class now has
full spectra at levels 2, 3 and 4. The named groups have full
spectra through level 6 for Grigorchuk and Basilica and
through level 4 for FG3 and GS3.

This closes the spectral coverage gap for the Guba-Sapir
target. The finite spectra remain generating-set dependent.
The KNS limit and the spectral type are still the structural
replacements.

Tables: `spectral_measures` (extended) and
`spectral_measure_summary` (rebuilt).
