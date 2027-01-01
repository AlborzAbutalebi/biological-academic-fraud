# Unequal replicate sizes in Figure 7C

**The four percentages alone admit smaller samples.** If the plotted mean gives each of three experiments equal weight, 37 of 77 unequal sample-size triples from 30 to 36 can yield all four printed means with the same triple across lines. The minimum pooled denominator of 144 in the [main audit](README.md) applies to a different calculation.

The [enumeration](unequal.py) allows each replicate to lose up to six plants from a nominal 36. It tries all integer survivor counts, testing the unweighted mean against the printed two-decimal interval by exact integer arithmetic with half-up rounding. Replicate order is immaterial. The table shows the closest sample standard deviations (SD, divisor two), allowing a different triple per line and requiring at least two different sizes per triple. All counts below are hypothetical.

| Line | Survivors / observed | Mean % | Approx. bar | Closest SD | Absolute gap |
|---|---|---:|---:|---:|---:|
| WT | 8/33, 6/34, 7/34 | 20.82591 | 1.2 | 3.304 | 2.104 |
| L24 | 15/32, 15/32, 15/36 | 45.13889 | 3.6 | 3.007 | 0.593 |
| L29 | 11/30, 17/33, 14/36 | 42.35690 | 8.1 | 8.009 | 0.091 |
| L36 | 16/31, 13/33, 17/35 | 46.52609 | 6.2 | 6.361 | 0.161 |

All widths and gaps are percentage points. Even if equal sizes are permitted as well, WT has a minimum gap of 0.604 (6, 7 and 7 survivors from three groups of 32). Thus no model in this range fits all four SDs within 0.3 points, about 1.5 pixels per half-width. Treating the widths as standard errors still leaves a minimum L24 gap of 0.404. These are descriptive tolerances for a digitized plot. Raw counts and plotting conventions would resolve which assumptions apply.

Run `python3 unequal.py` with the standard library. It also reports results for three strictly distinct sizes and the best common schedule.
