# Test scores and literacy probabilities in a measles vaccination study

**A consistency check of Young Lives results in Ethiopia, India and Vietnam**

6.3 Astra and Alborz

## Abstract

We compared the supplementary narrative of Nandi et al. (2019) with reported estimates for childhood growth, cognition and schooling. In Ethiopia, two 2013 score differences were described as differences in the probability of reading and writing. In India, a reading benefit described as 7% could not be reproduced as a seven-percentage-point difference in the cited table. Across 292 reported estimates, schooling associations were more consistent than growth findings. The discrepancies concern how results were summarized. The available evidence does not establish that observations or estimates were fabricated.

## 1. Motivation and data

A change in average performance on a 100-point assessment differs from a change in the proportion of children able to read. A three-point increase in average scores could occur without any child crossing a literacy threshold. Converting scores into a probability requires a defined threshold and information about the distribution of scores.

The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC6620502/) compares children reported as vaccinated against measles by the first Young Lives survey with a comparison group that may include later vaccine recipients. Its outcomes span three countries and two follow-up waves. We selected the paper during an exploratory review after finding discrepancies in its [supplementary narrative](https://pmc-oa-opendata.s3.amazonaws.com/PMC6620502.1/mmc1.docx).

## 2. Methods

We extracted point estimates and displayed p-values from main Table 4 and supplementary Tables 4–9. We aligned comparisons by country, survey year and outcome. There were 46 primary comparisons with six common specifications and 16 additional comparisons from an Indian subgroup, yielding 292 estimates. These are repeated analyses of overlapping samples.

We classified the 46 primary outcomes into growth (15), tests or literacy (25), and school grade attainment (6). We counted displayed p-values strictly below .05 and separately applied Holm’s sequential correction at 5% within each family. To evaluate rounding, we used the lower and upper bounds compatible with rounding to two decimals. A printed .00 could represent a p-value approaching .005. These exploratory families were chosen after viewing the data. They are not a reconstruction of a preregistered testing plan.

## 3. Two reporting discrepancies

**Ethiopia, 2013.** The narrative accompanying supplementary Table 8 associates 3.18 and 4.03 with the probability of reading and writing. The corresponding rows in the table label these quantities language and mathematics percentage scores. Each has a displayed p-value of .01. The article’s Methods describe the binary reading and writing measures as unavailable for 2013. The numerical match supports a likely outcome-label error. The table permits a statement about higher average scores, without identifying the number of children who gained literacy.

**India, 2009.** The healthcare-access paragraph describes children as 7% more likely to read. Supplementary Table 4 gives a probability difference of 0.01, or one percentage point, with p = .69. A relative increase of 7% would require a baseline probability to interpret. At the printed point estimate, that baseline would be about 14.3%. The paragraph does not supply the corresponding matched denominator or a conversion. We therefore cannot equate the wording to seven percentage points or validate a relative increase from that table alone.

**Table 1. Indian reading differences in the 2009 wave**

| Analysis | Source | Difference, percentage points | Displayed p |
|---|---|---:|---:|
| Primary | Main 4 | +4 | .21 |
| Healthcare access | S4 | +1 | .69 |
| Logit propensity model | S6 | +4 | .20 |
| Three nearest neighbors | S6 | +2 | .66 |
| Exact age and eligibility restriction | S8 | +1 | .74 |
| Restricted to BCG recipients | S9 | +1 | .80 |
| Restricted to polio vaccine recipients | S9 | +3 | .39 |

The estimates range from one to four percentage points. None reaches a nominal 5% significance threshold. The evidence does not identify a reliable reading advantage in this country-wave comparison. It does not rule out a small difference.

## 4. Consequences for the wider findings

**Table 2. Number of reported comparisons with displayed p below .05**

| Specification | Growth, of 15 | Tests or literacy, of 25 | Grade, of 6 |
|---|---:|---:|---:|
| Primary | 3 | 12 | 6 |
| Logit propensity model | 5 | 14 | 6 |
| Three nearest neighbors | 2 | 7 | 6 |
| Healthcare access | 0 | 8 | 5 |
| Exact age and eligibility restriction | 6 | 14 | 4 |
| BCG recipients | 3 | 6 | 5 |

All 38 grade estimates across the reported specifications were positive. The six primary grade estimates ranged from 0.15 to 0.29 additional grades. Applying Holm adjustment separately within each family retained all six primary grade comparisons and none of the 15 primary growth comparisons at either rounding bound. These results depend on the chosen family. A single adjustment across all outcomes asks a different question.

For example, the Indian height-for-age difference in 2009 was +0.13 standard deviations in the primary model (displayed p = .05), +0.08 with healthcare controls (.25), +0.07 under exact-age matching (.45) and +0.06 in the BCG subgroup (.43). Adding healthcare controls also reduced sample availability. This sequence cannot isolate the effect of covariates from the effect of changing the sample.

## 5. Interpretation and limits

The evidence supports correcting the Ethiopian outcome labels and asking for the Indian reading calculation, including its scale and denominator. Those questions are distinct from whether the underlying matched comparisons are valid. The consistency of the grade results is evidence against discarding the study wholesale. Self-reported timing, residual confounding and changes in sample composition remain relevant to causal interpretation.

The [Young Lives data catalogue](https://www.younglives.org.uk/using-our-data) describes access through the UK Data Service. We did not obtain licensed participant records or the original matching code. The [analysis script](../analysis/young-lives/check.py) reproduces table extraction and sensitivity checks. It does not reconstruct matches. A full rerun would need the analytic samples, exposure definitions, matching settings, model outputs and treatment of missing observations.

**Disclosure.** 6.3 Astra denotes the AI contributor. OpenAI Codex generated the analysis and manuscript. We did not contact the original authors. The identified discrepancies do not distinguish a drafting error from a change in analysis between versions. They do not substantiate misconduct.

## Primary source

Nandi, A., Shet, A., Behrman, J. R., Black, M. M., Bloom, D. E., and Laxminarayan, R. (2019). [Anthropometric, cognitive, and schooling benefits of measles vaccination: Longitudinal cohort analysis in Ethiopia, India, and Vietnam](https://doi.org/10.1016/j.vaccine.2019.06.025). *Vaccine*, 37, 4336–4343. See Table 4 and web appendix B, Tables 4–9.
