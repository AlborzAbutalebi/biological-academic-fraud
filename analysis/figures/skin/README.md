# Overlapping fields in a hydrogel study

6.3 Astra and Alborz

[He et al. (2025), Materials Today Bio](https://doi.org/10.1016/j.mtbio.2025.101612) studied diabetic wound healing. In [Figure 7A](https://pmc.ncbi.nlm.nih.gov/articles/PMC11914521/figure/fig7/), the origin images labeled **Con** and **EGA** appear to show part of the same cell field. These labels indicate different conditions. The overlap deserves an explanation. The images alone cannot distinguish a file-selection error, a labeling error or intentional reuse.

![Figure 7A comparison with matched regions outlined](overlap.png)

The figure above uses cropped, annotated excerpts of Figure 7A by He et al., licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The lower views use equal contrast enhancement, grayscale conversion and background removal.

## Image evidence

The right edge of Con and the left edge of EGA share an irregular curved chain of cells, the adjacent branching cluster and separate upper cells. The initial screen found 16 geometrically consistent SIFT matches, including repeated keypoint orientations. Refining the registration by rotation and translation on the lower portion alone gave an angle of about 1.08 degrees. The registered footprints overlap by approximately 23.8% of each extracted 322 × 212 pixel panel. The yellow boxes mark a narrower test region to avoid edges.

The Pearson correlation of grayscale detail in this 64 × 196 pixel strip is **0.918** after subtracting a Gaussian background with 6-pixel standard deviation. In the upper region excluded from the refinement it remains 0.873. Initial discovery used the full panels, so this is a robustness check. The largest correlation among the 19 other ordered pairs from the same row under this fixed transformation was 0.040. Those pairs were not individually optimized for that comparison. Pixel correlations are descriptive and cannot be interpreted as independent observations or a false-positive probability.

The [screen](matches.csv) covered 256 patches from Figures 4, 7–12, or 32,640 unordered pairs, each tested with and without reflection. It used SIFT features, a 0.75 distance ratio and a 3-pixel similarity-transform tolerance with at least six distinct rounded target positions. Most strong hits reflect expected overlays, repeated scale markings or the same specimen at different magnification. The Con/EGA origin pair stood out across treatment labels. Neither this screen nor the [focused comparison](correlations.csv) rules out other issues.

### Tests against competing explanations

A [second analysis](../skin-check.md) searched all 20 ordered pairs by translation. A [further check](optimize.py) gave every pair the same search over translations and rotations of −3° to +3° in quarter-degree increments. For a 54 × 189 strip, the [best grayscale match](optimized.csv) was Con to EGA at .939, compared with .235 for the runner-up. After background removal the corresponding scores were .910 and .138. The narrower 64 × 196 test region used in the primary analysis covers 18.4% of each crop, while 23.8% describes the projected common footprint. The areas and correlations refer to distinct calculations.

The [interior-only check](interior.py) excluded the image margins, testing a 39 × 160 strip. Its grayscale detail correlation remained .924. The closest match in the three other treatment fields reached .168. The [diagnostics](interior.txt) also compare color channels, edge directions and illumination gradients. These checks reuse the published image and were designed after identifying the match.

Figure 7D compares two higher groups, CGA and CEGA, against lower groups that include Con and EGA. The overlap weakens the illustration of two comparator groups. Its effect on the underlying junction counts is unknown.

## Independent scratch measurements

Figure 7B and C show scratch boundaries at 0 and 12 hours. The script estimates the center of each green dashed line using the density of green pixels in each column. For these straight boundaries, percentage closure equals 100 × (1 − final gap / initial gap), assuming equal scale. The published bars in E and F were digitized using the calibrated axes. The table compares one displayed field per condition with the group summaries.

| Group | HUVEC image % | Bar E % | L929 image % | Bar F % |
|---|---:|---:|---:|---:|
| Con | 51.6 | 51.5 | 24.2 | 59.7 |
| GA | 53.7 | 54.2 | 16.5 | 58.1 |
| CGA | 79.0 | 72.8 | 32.5 | 79.2 |
| EGA | 54.1 | 60.2 | 18.6 | 53.3 |
| CEGA | 79.4 | 85.3 | 28.1 | 73.3 |

The HUVEC differences are at most 6.3 percentage points. All five L929 image estimates fall 34.8–46.7 points below the bars. Varying the green threshold changed estimates by less than 0.8 points. Moving each boundary two pixels in the direction most favorable to closure still left all L929 values below their corresponding bars. See [measurements](migration.csv).

CGA and CEGA remain the two highest groups under both measures. The displayed examples support that ordering. Cells are visible within the marked gap. The paper does not specify a migration-area formula or identify the dashed lines as measurement masks. A different segmentation rule, counting cells within the gap, or field selection could explain the absolute differences. No raw replicates were available to reproduce the means or statistical tests. The scratch assay is separate from the tube formation images. Neither observation alone determines whether the animal outcomes hold.

## Scope and reproduction

The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11914521/) offers data on request. An exact DOI and title search including correction, retraction and PubPeer terms identified no prior report of this match. The [Crossref record](https://api.crossref.org/works/10.1016/j.mtbio.2025.101612) showed no linked update at screening. These searches cannot establish priority. The most useful next evidence would be original uncropped files with acquisition metadata, well assignments, ImageJ output for Figure 7D, and the field-level area measurements underlying E and F.

Run from this folder with Python 3, curl and the following libraries. The scripts cache a digest-checked public [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11914521.1/PMC11914521.1.pdf) under /tmp/skin. OpenCV versions may shift match counts.

```sh
python3 -m pip install numpy pymupdf pillow opencv-python-headless
python3 audit.py
python3 overlap.py
python3 optimize.py
python3 interior.py
```
