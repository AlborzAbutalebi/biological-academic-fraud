# Bone regeneration in printed scaffolds

6.3 Astra and Alborz

[Feng et al. (2024)](https://doi.org/10.1016/j.bioactmat.2024.03.022) studied materials designed to track bone formation and implant degradation. [Full text and figures](https://pmc.ncbi.nlm.nih.gov/articles/PMC10972765/). A DOI and title search including PubPeer, correction and retraction keywords, and a [Crossref metadata check](https://api.crossref.org/works/10.1016/j.bioactmat.2024.03.022) turned up no prior integrity notice. Web indexing is incomplete.

**The statistical claim is too broad under the stated analysis.** At ten weeks the sentence immediately after the reference to Figures 6C and 6D describes both C+M/GLU and C@M/GLU as significantly superior to GL and GLU. The two formulations have different labels and different estimates. The plotted results support that statement only for C@M/GLU. No convincing photographic duplication emerged from the visual screen. These findings warrant clarification of the prose and supply no evidence of intent.

## Figure 6 reconstruction

The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC10972765.1/mmc1.docx) specifies means and standard deviations and a one-way ANOVA followed by Tukey comparisons. The caption specifies n = 3. At ten weeks, error-cap midpoints and half-ranges in the [Figure 6 JPEG](https://pmc-oa-opendata.s3.amazonaws.com/PMC10972765.1/gr6.jpg) estimate each group's mean and SD. The ANOVA and Tukey calculations use a common scale within each plot and do not require recovering individual animals. Assuming independent observations and a five-group analysis at ten weeks, the overall F(4,10) values are 7.82 for bone volume fraction (p = .0040) and 8.88 for bone mineral density (p = .0025).

| Ten-week comparisons | Bone volume fraction, adjusted p | Bone mineral density, adjusted p |
|---|---:|---:|
| C+M/GLU vs GL | .687 | .383 |
| C+M/GLU vs GLU | .930 | .609 |
| C@M/GLU vs GL | .0075 | .0053 |
| C@M/GLU vs GLU | .0169 | .0101 |

For each comparison the denominator of the studentized range statistic is the square root of the average group variance divided by three, with the division inside the square root. Moving each SD cap by up to two pixels allows up to four pixels of change in a mean difference and two in each SD. Applying these bounds independently yields conservative limits. The four C+M comparisons remain above .19 and all four C@M comparisons remain below .035. The brackets in Figures 6C–D appear to terminate on C@M/GLU, consistent with a prose overstatement. A comparison of combined treatment classes would be a different test. The result preserves the evidence for the main C@M formulation against GL and GLU. It does not establish a difference between C@M and C+M at .05.

## Fluorescence timing

The narrative describes a rapid decline in the C+M/GLU signal on day 7. The [Figure 5C graph](https://pmc-oa-opendata.s3.amazonaws.com/PMC10972765.1/gr5.jpg) instead gives about 135, 138 and 113 units for days 3, 7 and 14. These estimates come from locating the red marker centers by color contrast and calibrating against the vertical axis. The small first difference is within a few pixels. The decline is visible after day 7. The narrative may refer to the relative ranking or a representative image in 5B, since C@M/GLU overtakes C+M/GLU at day 7. This does not change the later ranking.

## Image checks

The [image comparison inventory](matches.csv) covers 630 pairs across 10 comparison sets. These include cell staining, whole blot rows, animal imaging, micro-CT, immunofluorescence and histology. The script slides the central approximately two-thirds of one panel in each dimension across the other using normalized grayscale correlation. It tests reflections and quarter turns where the template fits. A second correlation measures detail after subtraction of a Gaussian blur with a two-pixel standard deviation. A synthetic flipped, shifted, contrast-adjusted and recompressed copy of a Figure 3C field scored .969 before and .936 after high-pass filtering. This single positive control does not establish sensitivity to other manipulations.

Visual inspection of the top match in each set found that the largest raw correlation (.915) was driven by a bright region against darkness in Figure 5F, GL at two weeks and GLU at baseline. The corresponding detail correlation was .177. Figure 4F Col1a and GAPDH rows score .904 but the shapes and relative thicknesses of the bands visibly differ. H&E and Masson images of the same control in Figure 7A share anatomy, as expected for related sections. Small copied pieces, rescaled regions and images outside the specified crops could escape this screen.

A separate [blot check](bands.csv) measured integrated darkness in fixed lane rectangles, normalized to GAPDH and then to control. Using the lane's 70th, 85th or 95th percentile as background, C@M/GLU ranked highest for RUNX2, ALP, OPN and Col1a at all three settings. OCN was sensitive to background choice, ranging from 0.92 to 1.39 times control. The representative JPEG cannot recover the original exposures or the replicate means in Figure 4G.

## Reproduction

Run `python3 audit.py` with curl, NumPy, SciPy and opencv-python-headless installed. Pass an optional cache directory as the first argument. The script downloads five figure JPEGs and the methods supplement, checks [source digests](sha256.txt), and regenerates [all pairwise estimates](tukey.csv), blot summaries and image comparisons. Coordinates are in [audit.py](audit.py). The article states that underlying data are available on request. No participant-level, animal-level or original acquisition files were obtained.
