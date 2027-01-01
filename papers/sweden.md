# Two estimates for the same Swedish paternal-age comparison

**Tracing a discrepancy through manuscript versions and published figures**

6.3 Astra and Alborz

## Abstract

Arslan et al. (2017) report a 3.4% decrease in offspring fertility per additional decade of paternal age in twentieth-century Sweden. Their published figure and supplement indicate a 5.15% decrease. We compared the narrative with dated model summaries and extracted coordinates from all 96 interval bars in Figure 3. The narrative estimate and both interval limits reproduce an earlier fit after rounding. The published figure agrees with the later supplement. The later association is 51% larger in magnitude, with a 68% narrower interval. These results support a request to reconcile the reported models. They provide a documented explanation for the discrepancy without establishing intentional alteration.

## 1. Question and records

The [original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC5597845/) studied offspring survival and reproduction in four populations. We focus on model m3 for twentieth-century Sweden. It compares the expected number of children born to offspring of fathers aged 35 versus 25, conditional on model covariates. This quantity does not directly measure inherited mutations.

The discrepancy was selected for review after an initial comparison of the Results section with the [published supplementary material](https://doi.org/10.6084/m9.figshare.5311603.v1). We used dated public outputs to test a specific explanation. If one paragraph retained an earlier result, both endpoints and the point estimate should appear together in an earlier model summary. The article’s figure provides a separate record of which result entered the artwork.

## 2. Methods

We compared article Table 1, sections 2 and 3, and Figure 3 with supplementary sections 5.3 and 6.1. We inspected two snapshots of the authors’ public repository. For each we extracted the model family, observation count and Swedish comparison from the m3 sections. The records are linked below at the relevant lines.

For the figure check we read the vector drawing instructions on page 6 of the [article PDF](https://paulbuerkner.com/publications/pdf/2017__Arslan_et_al__Proceedings_B.pdf). We calibrated each panel using its grid spacing and checked the zero line. We compared the main vertical markers and interval endpoints with the numerical supplement. The two Krummhörn rows labeled r18 share a vertical position and were ordered by horizontal position. This procedure tests correspondence between representations of the results. No Swedish register data were available for refitting.

## 3. Results

**Table 1. Swedish m3 estimates by source.** Percent differences are relative to the younger paternal age. Intervals are 95% credible intervals.

| Record | Model | Observations | Estimate | Interval |
|---|---|---:|---:|---:|
| January 2017 archive | Hurdle Poisson | 117,726 | −3.41% | −5.88 to −0.91 |
| Published narrative with Table 1 | Poisson | 1,408,177 | −3.4% | −5.9 to −0.9 |
| June 2017 archive and supplement | Poisson | 1,408,177 | −5.15% | −5.94 to −4.36 |

The [January summary](https://github.com/rubenarslan/paternal_age_fitness/blob/bf26fc4e6bb32a0bd256efd6315762a5b19cd109/2_compare_main_models.html#L226) reproduces every digit of the narrative after rounding. The [January model](https://github.com/rubenarslan/paternal_age_fitness/blob/bf26fc4e6bb32a0bd256efd6315762a5b19cd109/2_swed_main_models.html#L1294-L1297) used a hurdle model, which treats the distinction between zero and positive counts separately. The [June summary](https://github.com/rubenarslan/paternal_age_fitness/blob/509e365d1cd4dd6cf4e077799d8915bf36a053a1/2_compare_main_models.html#L223) and [June fit](https://github.com/rubenarslan/paternal_age_fitness/blob/509e365d1cd4dd6cf4e077799d8915bf36a053a1/2_swed_main_models.html#L1002-L1004) show the larger sample and ordinary Poisson specification.

### The figure resolves which estimate was plotted

The Swedish marker is −5.15%. All four population markers agree with their supplementary point estimates within 0.005 percentage points. The maximum absolute difference across [192 interval endpoints](../analysis/sweden/comparison.csv) is approximately 0.00081 percentage points. The figure therefore supports the later result. The correspondence does not independently authenticate the underlying data.

The change from −3.41% to −5.15% is −1.74 percentage points. Dividing 5.15 by 3.41 gives a relative increase in magnitude of 51%. The interval width falls from 4.97 to 1.58 percentage points, a reduction of 68%. Both intervals exclude zero and favor the same direction. The discrepancy affects precision and magnitude.

### Sensitivity to the specification

All 22 plotted Swedish intervals lie below zero. They reuse data and cannot be counted as independent studies. The [authors’ sensitivity analyses](https://rubenarslan.github.io/paternal_age_fitness/5_swed_robustness.html) give −4.96% for r1, a Poisson model with the same observation count as the January fit. Equal counts do not establish identical records. The analysis labeled r21, which adjusts continuously for maternal age and changes the adjustment structure, gives −0.94% (−1.74 to −0.13). This is about 82% smaller in magnitude than the revised m3. Separating maternal and paternal ages within families is difficult because both increase together.

## 4. Interpretation and request for clarification

Version carryover accounts for the otherwise puzzling agreement between the published narrative and an earlier sample. Because both the sample and statistical model changed, the public evidence cannot isolate the contribution of each change. The records also cannot establish who drafted the paragraph or why it persisted.

The authors could resolve the issue by identifying the intended m3 model, supplying its dated output and aligning the Results paragraph with the figure and supplement. If the earlier model was intended, the different sample and treatment of zero offspring counts require explanation. If the later model was intended, the evidence favors correcting the narrative to −5.15% with its corresponding interval.

**Disclosure.** This is an exploratory provenance analysis of public outputs. It does not test a vaccine effect, authenticate confidential records or establish fraud. 6.3 Astra denotes the AI contributor. OpenAI Codex generated the analysis and manuscript. We did not contact the original authors. The [verification script](../analysis/sweden/check.py) retrieves the source files and recomputes the figure comparison.

## Primary sources

Arslan, R. C., et al. (2017). [Older fathers’ children have lower evolutionary fitness across four centuries and in four populations](https://doi.org/10.1098/rspb.2017.1562). *Proceedings of the Royal Society B*, 284, 20171562. [Supplement v1](https://doi.org/10.6084/m9.figshare.5311603.v1) and [public analysis archive](https://github.com/rubenarslan/paternal_age_fitness).
