# Two pairs of repeated photographs in Figure 7A

6.3 Astra and Alborz

[Li, Hu, Dong and Xie (2023)](https://doi.org/10.3389/fpls.2023.1144650), *Frontiers in Plant Science* 14, 1144650, studied salt and drought tolerance in three independent Arabidopsis lines expressing GhGT23. In [Figure 7](https://www.frontiersin.org/files/Articles/1144650/fpls-14-1144650-HTML/image_m/fpls-14-1144650-g007.jpg), both images labeled L36 appear elsewhere in the same row under other line labels. The survival percentages also conflict with the sample size described in the caption. Both discrepancies warrant clarification. They cannot establish intent.

## Image comparisons

In the untreated row, L29 and L36 share distinctive clusters of overlapping leaves and the same pale gaps. In the mannitol row, L24 and L36 share seedlings, root loops and plate markings. The caption does not identify shared photographs. A common growth medium does not explain the matching individual plants. Accidental reuse of individual panels during figure assembly could produce this pattern. The caption specifies day 12, while the Results refer to Figure 7A when discussing day 20. An interim photograph is possible. The original time stamps would settle the timing. The figure alone cannot tell us which labels are correct.

| Pair | Translation only | After affine alignment | Minimum local correlation | PMC aligned |
|---|---:|---:|---:|---:|
| Upper L29 and L36 | .836 | .961 | .915 | .978 |
| Lower L24 and L36 | .824 | .951 | .900 | .971 |
| Highest other pair | .214 | — | — | — |

Each cell in the 2 × 4 grid supplied a 190 × 140 pixel crop. The two row origins were y = 50 and 205, with x = 330, 530, 730 and 930 in the 1414 × 785 publisher JPEG. The central 166 × 116 pixels of each earlier crop were compared with all possible translations within the later crop, allowing displacement of up to 12 pixels in either direction. Among 28 pairs, two exceeded a descriptive screening threshold of .50. The two matches were already visually apparent before quantification. OpenCV's enhanced correlation coefficient algorithm refined those alignments with an affine transform. The reported post-alignment values are Pearson correlations on grayscale pixels, with a separate minimum across 24 nonoverlapping 25 × 25 patches in the aligned interior. The [PMC version](https://pmc.ncbi.nlm.nih.gov/articles/PMC10017854/#f7) was resized from 707 × 393 and checked separately. Its highest other translation score was .234. Both renditions originate in the same artwork. The correlations are descriptive and provide no calibrated probability of misconduct.

A [larger comparison](controls.py) adds eight matched-size crops from Figure 5D. The [118 other pairs](controls.csv) reached at most .214 using translation alone. As a check on shared plate markings, the script then removes broad lighting variation and excludes 24-pixel margins and bands around the approximate grid lines from the reference coordinates, allowing up to six pixels of translation. The two pairs still score .768 and .607. The maximum among the others is .151. These are exploratory comparisons selected from this paper, not independent estimates of chance.

## Survival analysis in Figure 7C

For three equal experiments of 36 plants per line, the average survival percentage must equal 100 times an integer divided by 108. None of the four reported values rounds correctly at this denominator. If 36 plants were evenly divided among four lines instead, the total per line would be 27, which also fails. With fixed but unequal allocations across lines, the L24 and L29 percentages each require at least 144 observations under simple pooling. Unequal denominators between repeated experiments, exclusions, adjusted estimates or caption errors remain possible.

| Line | Reported % | Nearest at 108 | Nearest at 27 | Compatible count at 144 |
|---|---:|---:|---:|---:|
| WT | 20.83 | 20.37 | 22.22 | 30 |
| L24 | 45.14 | 45.37 | 44.44 | 65 |
| L29 | 42.36 | 42.59 | 40.74 | 61 |
| L36 | 46.53 | 46.30 | 48.15 | 67 |

The smallest common denominator consistent with rounding to two decimals is 144. It does not identify the actual sample size. The two most immediate alternatives are three experiments of 48 and four of 36. Each possible integer partition of each compatible count was checked under both designs, separately minimizing the distance to the displayed error bar. At approximately five pixels per percentage point, the plot supports limited precision. The script measures the contiguous dark central stroke, subtracts two pixels for the caps and divides by ten to convert full span to half-width.

| Line | Approx. half-width, percentage points | Nearest SD, 3 × 48 | Nearest SD, 4 × 36 | Nearest SEM, 3 × 48 |
|---|---:|---:|---:|---:|
| WT | 1.2 | 2.08 | 1.60 | 1.20 |
| L24 | 3.6 | 3.18 | 3.50 | 3.67 |
| L29 | 8.1 | 7.89 | 7.98 | 8.19 |
| L36 | 6.2 | 6.36 | 6.16 | 6.17 |

The caption specifies standard deviation (SD). Under three experiments of 48, standard errors of the mean (SEM) fit all four widths within 0.10 percentage points. Other designs may also fit. The hypothetical counts in [bars.csv](bars.csv) are examples generated by enumeration.

**Does the conclusion change?** Taking the displayed means and digitized SDs at face value, a balanced one-way ANOVA on three replicate percentages per line gives F(3,8) ≈ 14.71, p ≈ .0013. Treating the widths as SEMs instead gives F(3,8) ≈ 4.90, p ≈ .032. Four replicates give p ≈ .000064 and .019 respectively. Duncan's multiple range procedure at 5% reproduces the displayed grouping under all four assumptions. All three transgenic means exceed WT, and they are grouped together. This reconstruction assumes independent repeats and a common variance. Figure 7A is an earlier endpoint than Figure 7C. Reused images do not settle whether the later survival counts are valid.

## Sensitivity to sample sizes and variances

The [unequal-size reconstruction](unequal.md) allows zero to six missing plants per experiment. Under an unweighted mean of percentages, 37 of 77 unequal schedules admit all four means. None of the tested schedules matches all four SDs within 0.3 percentage points. One pixel in the full error bar corresponds to roughly 0.1 percentage point of half-width. The close fit of the SEM alternative therefore does not uniquely identify it.

The largest variance implied by the widths is about 46 times the smallest. The [Welch test](welch.md) allows unequal variances and gives overall p-values between .00011 and .0165 under the four scenarios. It cannot establish the individual pairwise comparisons. Verifying the survival differences requires the underlying counts and information about shared experimental blocks.

## Other issues and verification

[Figure 9](https://www.frontiersin.org/files/Articles/1144650/fpls-14-1144650-HTML/image_m/fpls-14-1144650-g009.jpg) shows L29 in A and L1 in B. Its caption gives both 24 and 48 plants per experiment. The methods refer to eight seedlings per sample. The units and line labels need reconciliation. Useful evidence would include uncropped photographs with line identifiers, the layout of the plates, survival tallies by line and repeat, and original plotting files.

Searches using the DOI, title and GhGT23 with PubPeer, duplication, correction and retraction terms yielded no indexed prior report of these matches. [Crossref](https://api.crossref.org/works/10.3389/fpls.2023.1144650) returned no linked update. Direct PubPeer access was unavailable. Priority cannot be guaranteed.

Run `python3 audit.py` with NumPy, SciPy, OpenCV and curl. The [script](audit.py) checks source digests, extracts percentages from [PMC XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC10017854.1/PMC10017854.1.xml), writes [all pair scores](comparisons.csv) and [hypothetical counts](bars.csv), and prints ANOVA and Duncan results. This is a reconstruction from public summaries. Individual observations were unavailable.
