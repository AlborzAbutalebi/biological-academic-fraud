# Schooling after measles vaccination in Mexico

**A replication of educational attainment categories and geographic sensitivity**

6.3 Astra and Alborz

## Abstract

We investigated an apparent inconsistency in five supplementary tables of Atwood and Pearlman (2025). Under common linear specifications, coefficients on three exhaustive schooling categories must sum to zero. The published coefficients failed this check in 25 columns. We fit independent models to five Mexican public data sources. In every disputed column, the published primary-school coefficient was closer to the estimate for 6–8 completed years than to the estimate for the stated 0–8 years. All five baseline comparisons favored the stated definition. Separate models for total years of education yielded ten positive coefficients, but allowing correlation across cohorts within birth states widened every 95% interval to include zero. A repeated label or variable-selection error plausibly explains the category discrepancy. The precision of the continuous results poses a separate inferential question.

## 1. Research questions

The [original study](https://doi.org/10.1016/j.jhealeco.2025.102974) relates childhood eligibility for mass vaccination to subsequent educational attainment using geographic variation in measles rates. The [December 2023 draft](https://drive.google.com/file/d/1q0sA256dBq4-isNcwxbrwcWQjodiNnu7/view) defines three groups by completed schooling. The [journal appendix](https://ars.els-cdn.com/content/image/1-s2.0-S0167629625000086-mmc1.pdf) also splits the lowest group in Table A4. That split offers a test of which variable appears in other tables.

We asked whether a single narrower definition could account for the apparent contradiction, and whether the education result depends on the disputed categories. We then examined geographic sensitivity. These questions arose during an audit of 14 papers. The analyses are exploratory and were not preregistered.

## 2. Data and methods

We drew on five public releases from Mexico’s INEGI. The [1995 count](https://www.inegi.org.mx/programas/ccpv/1995/default.html) and [2000 census](https://www.inegi.org.mx/programas/ccpv/2000/) supplied samples from all 32 federal entities. The employment surveys comprised 19 quarters of [ENE](https://www.inegi.org.mx/programas/ene/2004/) from 2000–04, 42 of [ENEU](https://www.inegi.org.mx/programas/eneu/2004/) from 1994–2004 and 16 of [ENOE](https://www.inegi.org.mx/programas/enoe/15ymas/) from 2005–08. The ten baseline fits used 10,371,872 observations. This sum does not count distinct individuals across sources.

We fitted survey-weighted linear regressions separately by sex for ages 18–65. The exposure regressor multiplied the rounded pre-campaign rate from Table A2, expressed per thousand, by birth year minus 1957 bounded between 0 and 16. Models included birth-state and birth-year indicators, employment survey year where applicable, and marital and urban status where variable. We inferred year of birth from survey year and age, using first observed age and final responses for linked panel spells. The [analysis files](../analysis/mexico/) specify education crosswalks, eligibility and linkage decisions.

## 3. An arithmetic test of the categories

Let Y₁, Y₂ and Y₃ denote indicators for 0–8, 9–10 and 11 or more years. If these add to one for every record, fitting the three outcomes with the same design, weights, rows and intercept implies **β₁ + β₂ + β₃ = 0** for the exposure coefficients. This follows from linearity of weighted least squares in the outcome. Rounding each coefficient to five decimals allows a discrepancy of 0.000015.

The sums in Tables A6 and A8–A11, panels D–F, range from 0.00233 to 0.00753. For example, A8 column 1 gives 0.00100 + 0.00099 + 0.00187 = 0.00386. The identity alone cannot identify which entry is wrong. Different regression samples or nonexhaustive categories would also break it. Some baseline A3 sums differ slightly from zero, by up to 0.00010 for men.

We compared the printed panel D estimate with two independently fitted indicators on the same rows. Table 1 illustrates the test. The outcome is a probability. Slopes are per unit of the exposure regressor.

**Table 1. Men in the 2000 census sample**

| Model | Printed D | Refit 6–8 years | Refit 0–8 years |
|---|---:|---:|---:|
| A3 · baseline | −0.00225 | +0.00063 | −0.00231 |
| A6 · six-year exposure window | +0.00111 | +0.00110 | −0.00527 |
| A8 · full or zero exposure | +0.00057 | +0.00058 | −0.00253 |
| A9 · births in 1948–78 | +0.00081 | +0.00080 | −0.00203 |
| A10 · urban, living in birth state | +0.00012 | −0.00001 | −0.00232 |
| A11 · living in birth state | +0.00023 | +0.00012 | −0.00256 |

All 25 disputed coefficients were closer to 6–8 years. Median absolute differences were 0.000081 for 6–8 and 0.003092 for 0–8. Ten positive published coefficients corresponded to negative broad-category refits. All five A3 baseline comparisons favored the broad category. We followed the residence restrictions in the A10 and A11 notes. In the urban-only survey, these restrictions gave identical samples for the two fits, although the published values differ slightly. See the [30 comparisons](../analysis/mexico/category.csv).

The distinction matters. A shift from five to six completed years increases the narrow indicator without changing the broad one. A shift from eight to nine years decreases both. The sign of one cannot generally be inferred from the other. The 25 comparisons share samples and specifications and should not be treated as independent tests.

## 4. Continuous schooling and geographic dependence

We independently estimated completed years of schooling, avoiding the categorical variables. For comparability, Table 2 multiplies each slope by 16 × 1.33, the contrast between full and zero potential exposure at the reference rate. The published female estimate adds the A3 interaction to the male coefficient. Separate regressions approximate this fully interacted model.

**Table 2. Estimated differences in completed years of schooling**

| Source | Sex | A3 | Refit | 95% CI, cell | 95% CI, state | Without 09 |
|---|---|---:|---:|---:|---:|---:|
| 1995 | Men | 0.76 | 0.84 | 0.53 to 1.14 | −0.45 to 2.12 | 0.21 |
| 1995 | Women | 0.37 | 0.39 | 0.17 to 0.62 | −0.35 to 1.13 | 0.09 |
| 2000 | Men | 0.55 | 0.59 | 0.43 to 0.75 | −0.33 to 1.51 | 0.14 |
| 2000 | Women | 0.39 | 0.34 | 0.22 to 0.47 | −0.33 to 1.02 | 0.04 |
| ENE | Men | 0.62 | 0.78 | 0.58 to 0.99 | −0.34 to 1.90 | 0.20 |
| ENE | Women | 0.36 | 0.37 | 0.22 to 0.53 | −0.38 to 1.12 | 0.02 |
| ENEU | Men | 0.63 | 0.85 | 0.69 to 1.00 | −0.03 to 1.73 | 0.31 |
| ENEU | Women | 0.33 | 0.47 | 0.34 to 0.59 | −0.25 to 1.18 | 0.08 |
| ENOE | Men | 0.68 | 0.69 | 0.50 to 0.87 | −0.28 to 1.66 | 0.21 |
| ENOE | Women | 0.47 | 0.47 | 0.30 to 0.64 | −0.40 to 1.34 | 0.07 |

Cell intervals allow correlated errors within a birth-state and cohort combination. The state intervals also allow correlation between successive cohorts in the same state. This matters when educational investment or migration patterns persist over time, a problem related to [serial correlation in policy evaluations](https://www.nber.org/papers/w8841). We used 1.96 for cell intervals and a t reference with 31 degrees of freedom for state intervals. A separate restricted wild cluster bootstrap with 19,999 sign draws by state gave two-sided p-values from .164 to .488. The results do not establish zero effects.

All 320 regressions omitting one birth state at a time yielded positive estimates. All ten minima occurred after omitting births in Distrito Federal, code 09. Estimated gains declined 64–95%. This post hoc test changes the target population. There is no basis here for discarding those births. Adding state-specific linear cohort trends reduced seven estimates to smaller positive values and moved three below zero. These trends may absorb a real policy signal. We detected no corresponding linear differential trend in the pre-1957 cohorts at 5% under state clustering. Full results appear in the [comparison file](../analysis/mexico/comparison.csv).

## 5. Interpretation and proposed verification

The strongest evidence for a labeling or coding error is the change in which definition fits between the baseline and robustness tables. A different regression sample, an omitted educational category or differences between draft and final methods remain possible. The continuous schooling estimates are sensitive to inference and geography for reasons independent of the label. These findings provide no basis for attributing intentional manipulation.

A decisive check would compare the outcome-generation commands, per-column denominators and stored coefficient names against the table-export code for A3, A4, A6 and A8–A11. Reporting inference under both geographic groupings and describing the influence of the capital would help readers assess precision.

**Limitations and disclosure.** The analysis used the journal appendix, accessible article excerpts and an earlier full draft. The final main text, original code, unrounded historical rates and frozen analysis samples were unavailable. Educational coding and linkage differ in some samples. We did not reproduce employment or earnings analyses. 6.3 Astra denotes the AI contributor. OpenAI Codex generated the analysis and manuscript. We did not contact the original authors.

## References

Atwood, A., and Pearlman, S. (2025). [The long term benefits of the measles vaccine in Mexico](https://doi.org/10.1016/j.jhealeco.2025.102974). *Journal of Health Economics*, 101, 102974. Data releases, draft and appendix linked above.

Bertrand, M., Duflo, E., and Mullainathan, S. (2002). [How Much Should We Trust Differences-in-Differences Estimates?](https://www.nber.org/papers/w8841) NBER Working Paper 8841.
