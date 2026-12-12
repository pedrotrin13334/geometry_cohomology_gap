# The clean hold-out test

Each family is held out in turn. The order and class models
are refitted on the remaining families. The tier centroid is
refitted in the training Mahalanobis metric. The wreath grid
is fixed by the class-number formula and is not refitted. The
sandwich is a theorem and is checked on the held-out levels.
The next-level alpha is fitted on the earlier levels of the
same family and tested on the last level.

## Scorecard

The thresholds are stated, not derived. They are a reading
guide for the out-of-sample performance.

| prediction | metric | value | pass if | verdict |
|---|---|---|---|---|
| order | LOO MAE (bits) | 1.807 | <= 2 | pass |
| order | within 2 bits | 0.909 | >= 0.7 | pass |
| class | LOO MAE (bits) | 0.552 | <= 2 | pass |
| class | within 2 bits | 0.943 | >= 0.6 | pass |
| tier | exact accuracy | 0.534 | >= 0.5 | pass |
| tier | coarse accuracy | 0.636 | >= 0.7 | partial |
| wreath | median distance | 0.044 | <= 0.06 | pass |
| wreath | within 0.10 | 0.943 | >= 0.8 | pass |
| slope | sign accuracy | 0.956 | >= 0.6 | pass |
| slope | MAE versus persistence | -0.027 | <= 0 | pass |
| sandwich | upper-bound violations | 0.000 | <= 0 | pass |

## Detailed results

### Order and class forecasts

* 88 families with complete profiles.
* Log order: MAE 1.807 bits, RMSE 6.708, R2 0.667, bias -0.187.
* Within 1 bit 86%, within 2 bits 91%.
* Log class count: 88 families, MAE 0.552 bits, RMSE 1.214, R2 0.593, bias -0.018.
* Classes within 1 bit 90%, within 2 bits 94%.
* Median absolute error: order 0.458 bits,
  class 0.254 bits. The RMSE is larger
  because the tower tiers produce a few large order misses.

| tier | families | order MAE | order medAE | order within 2 | class MAE | class within 2 |
|---|---|---|---|---|---|---|
| alternating wreath towers | 3 | 15.612 | 19.261 | 0% | 2.214 | 33% |
| binary automata | 65 | 0.417 | 0.333 | 100% | 0.291 | 100% |
| branch groups | 5 | 2.765 | 2.907 | 40% | 1.734 | 80% |
| fiber tower | 1 | 14.749 | 14.749 | 0% | 5.025 | 0% |
| generalized Grigorchuk | 13 | 0.372 | 0.293 | 100% | 0.191 | 100% |
| growing rank | 1 | 51.624 | 51.624 | 0% | 6.840 | 0% |

### Tier forecast

* Exact accuracy 53.4%, coarse accuracy 63.6%.
* Coarse groups merge generalized Grigorchuk with branch,
  and alternating towers with the fiber tower.

Confusion matrix, true tier to predicted tier:

| true | predictions |
|---|---|
| 1 | 1: 42, 2: 18, 5: 5 |
| 2 | 1: 5, 2: 2, 5: 6 |
| 3 | 3: 1, 4: 2 |
| 4 | 3: 1 |
| 5 | 2: 2, 4: 1, 5: 2 |
| 6 | 3: 1 |

### Wreath template

* Median distance 0.044, mean 0.055.
* Within 0.05 56%, within 0.10 94%, within 0.15 94%.

| tier | families | median distance | within 0.10 |
|---|---|---|---|
| alternating wreath towers | 3 | 0.259 | 0% |
| binary automata | 65 | 0.047 | 100% |
| branch groups | 5 | 0.036 | 100% |
| fiber tower | 1 | 0.284 | 0% |
| generalized Grigorchuk | 13 | 0.037 | 100% |
| growing rank | 1 | 0.213 | 0% |

### Next-level alpha

* 81 families with at least three levels.
* Last-level MAE 0.045, persistence MAE 0.072.
* Slope model better than persistence on 58% of the families.
* Sign accuracy on non-zero changes: 95.6% (68 families).

### Sandwich

* 165 consecutive level pairs checked.
* Upper-bound violations: 0.
* Ratio k(G_n)/(|N| k(G_{n-1})): min 0.001, median 0.438, max 1.000.

### Feasibility

* 113/269 levels (42.0%) satisfy alpha+2iota<=1.
* 24/88 families (27.3%) satisfy it.
* This is a structural verdict, not a scored prediction.

## Reading the test

* The order and class forecasts are core predictions. The
  automata and Grigorchuk tiers have order MAE about 0.4
  bits and class MAE about 0.2 to 0.3 bits, with 100% within
  2 bits. The tower, fiber and growing-rank tiers fail, with
  order errors of 15 to 52 bits. The aggregate 1.8-bit MAE
  is carried by the outliers, and the median 0.46 bits is
  the typical core error.
* The order forecast is the strongest fitted prediction. The
  wreath template is the strongest structural prediction
  because its grid is not fitted.
* The tier forecast is coarse. The exact tier is not
  recoverable from the three axes. The main confusion is
  automata against Grigorchuk, and the branch tier overlaps
  both.
* The next-level alpha test is a genuinely within-family
  hold-out. It is the cleanest test of the level-slope law.
* The sandwich is a theorem. Zero violations is the expected
  result and confirms the data pipeline.
* The feasibility line classifies the families but does not
  predict a label. It is reported for completeness.

## Caveats

* The family profiles are means over levels. The test is at
  the family level, not the level level.
* The class forecast is partly algebraic: log2 k = alpha
  log2 |G|, and alpha is an input. It mostly tests the order
  forecast, not a separate class law.
* The slope model beats persistence on 58% of the families.
  The aggregate MAE gain comes from the families with large
  level changes.
* The atlas is unbalanced, with 65 of the 88 complete
  families in the binary automata tier.
* The tier labels are the atlas taxonomy, not intrinsic
  invariants.
* The tier score uses a training Mahalanobis metric. The
  reverse atlas reports 59.1% with a slightly different LOO
  scheme, so 53.4% here is consistent within the protocol
  difference.
* The wreath template is a two-axis template. It does not
  test q.
* The thresholds are a reading guide, not a statistical
  significance test.

The tables are `clean_test_predictions`, `clean_test_summary`
and `clean_test_scorecard`.
