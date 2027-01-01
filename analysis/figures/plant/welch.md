# Unequal variances in Figure 7C

**The omnibus result survives all four assumptions.** Welch’s one-way ANOVA gives evidence against equal mean survival across the four lines in every scenario. This test allows different variances across lines. It cannot establish that each transgenic line differs from wild type (WT).

| Repeats per line | Bar interpretation | Welch F | Numerator df | Denominator df | Approximate p |
|---:|---|---:|---:|---:|---:|
| 3 | SD | 43.722 | 3 | 3.649 | .002482 |
| 3 | SEM | 14.574 | 3 | 3.649 | .016456 |
| 4 | SD | 64.005 | 3 | 5.474 | .000114 |
| 4 | SEM | 16.001 | 3 | 5.474 | .003963 |

The [calculation](welch.py) uses the published percentages and digitized half-widths in [bars.csv](bars.csv). Each half-width is either a sample standard deviation (SD) or a standard error (SEM) multiplied by the square root of the repeat count to recover the SD. The caption describes three repeats and SD. The other scenarios are sensitivity checks. The hypothetical survivor counts play no role.

Each line’s weight is the repeat count divided by its estimated variance. WT has the smallest bar and receives 85.4% of the weight in the weighted mean. With so few repeats, these variance estimates are uncertain. The approximate test assumes independent, roughly normal replicate percentages. Shared experimental blocks could invalidate independence. The test cannot resolve the [sample-size and image discrepancies](README.md) or establish that the reported data are authentic.

Run `python3 welch.py` with NumPy and SciPy. When the installed SciPy supports unequal variances, the script checks the formula against `f_oneway(equal_var=False)` using artificial vectors with the same means and sample SDs.
