# Photoaging and estrogen delivery

6.3 Astra and Alborz

[Li et al. 2025](https://doi.org/10.2147/IJN.S511388) report changes in oxidative stress in mouse skin. [Article and figures](https://pmc.ncbi.nlm.nih.gov/articles/PMC12002076/). DOI and title searches including PubPeer, correction and retraction terms and [Crossref](https://api.crossref.org/works/10.2147/IJN.S511388) yielded no prior integrity flag. Search coverage is incomplete.

## Visual comparisons

The [script](audit.py) extracts equal interiors from HE, Masson, DAPI and DHE fields in Figures 1 and [6](https://pmc-oa-opendata.s3.amazonaws.com/PMC12002076.1/IJN-20-4571-g0006.jpg). Within each modality it compares all 28 pairs across the eight fields, searching horizontal or vertical reflection, a half turn, and translations up to 16 pixels horizontally and 10 vertically. The largest normalized grayscale or channel correlation was .444 for two Masson sections in Figure 1, which both have a prominent horizontal tissue edge. In contrast, 16 expected matches of the fluorescence fields against their own merged channels scored .834–.982. The [112 comparisons and controls](fields.csv) give no strong evidence of whole-field reuse. This screen can miss small copied areas, arbitrary rotations, scaling or local edits. It did not examine the blots.

## Reconstructed comparisons

The paper specifies one-way ANOVA with Tukey comparisons, mean ± SD, six mice per group in Figures 1C–E and 7A–C. The [source for Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12002076.1/IJN-20-4571-g0001.jpg) and [source for Figure 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC12002076.1/IJN-20-4571-g0007.jpg) show four groups each. Manual bar and upper cap readings give the mean and SD up to a common scale. Assuming independent groups, the pooled variance is the mean squared SD. Each comparison uses the absolute difference divided by the square root of pooled variance over six, with the studentized range distribution for four groups and 20 residual degrees of freedom.

All six omnibus tests were significant. All 18 annotated comparisons in the [21 reconstructed contrasts](tests.csv) met the indicated thresholds at the central readings. In Figure 7B, group III versus I has no symbol and an estimated adjusted p of .0089, with a conservative range of .0023–.0263 allowing each top and cap to move one pixel. This is consistent with the stated legend. The legend specifies only three stars for comparisons with I and omits conventions for weaker results. The prose legend also repeats the loaded formulation while the embedded key distinguishes groups III and IV.

The comparison between IV and II in Figures 7B and 7C gives p near .024 and .030, respectively. Both can cross .05 under the same conservative pixel bounds. These are digitization sensitivities, not confidence intervals. The main differences from I for IV remain clear. Exact data, independence and the intended family of comparisons cannot be verified from the charts.

Run `python3 audit.py` with curl, OpenCV, NumPy and SciPy. Original measurements were not available. This analysis identifies no evidence of intentional manipulation.
