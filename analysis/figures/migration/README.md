# Cervical cancer microscopy and blot audit

6.3 Astra and Alborz

[Long, Wang and Wang, PLOS One (2026)](https://doi.org/10.1371/journal.pone.0353621) studied SPP1 and cisplatin resistance. **No persuasive evidence of image duplication emerged in the tested panels.** The most useful follow-up concerns the size of the overexpression effect in the Ca-Ski cell line. The single displayed fields support a smaller effect than the summary bars, subject to substantial measurement uncertainty.

The paper was selected for its open, high-resolution microscopy and supplemental blots. Web searches using the exact DOI with PubPeer, retraction and concern terms and the title restricted to PubPeer yielded no indexed prior concern. [Crossref](https://api.crossref.org/works/10.1371/journal.pone.0353621) showed no linked update. This screen cannot exclude unpublished or unindexed reports.

## Image comparisons

The analysis used the publisher's original TIFFs for [Figure 4](https://doi.org/10.1371/journal.pone.0353621.g004), [Figure 6](https://doi.org/10.1371/journal.pone.0353621.g006), [Figure 8](https://doi.org/10.1371/journal.pone.0353621.g008) and the 18 images embedded in [S1 Data](https://doi.org/10.1371/journal.pone.0353621.s001). Only comparable image types were paired. The numbers below count distinct pairs, each checked both directly and with one image mirrored. Numbering within a figure panel goes from left to right. I and M stand for invasion and migration.

|Images|Fields|Pairs|Largest geometric match|Visual review|
|---|---:|---:|---:|---|
|4E and 4G, blue channel|16|120|3 points|4E invasion 3 and migration 1 have different cell clusters.|
|4A, 4C, 6I, 6J, 8B, 8D, color point maps|24|276|3 points|4C column 1 and reflected 8D column 1 have different point clouds.|
|S1 blots at half resolution|18|153|6 points|3H GAPDH and 7B KRAS match around the molecular weight ladder at the left edge. The assay lanes differ.|

The initial one-way descriptor comparisons allowed many points to match one location in sparse images. The reported screen instead requires reciprocal SIFT matches passing a 0.76 ratio test in both directions. A robust similarity transform allows rotation, translation and uniform rescaling with 3-pixel tolerance. The screen ranks pairs by distinct source positions consistent with a transform and then by area. It does not estimate a statistical false-positive rate. The three top pairs were inspected visually. As a basic detection check, applying the same method to a rotated crop from one image per class recovered 209, 409 and 26 points, respectively. Small edited regions, within-image clones, distortions and repeated bands lacking texture could escape detection.

## Quantitative reconstruction

One displayed field per condition was measured in Figure 4. The analysis masks scale bars, subtracts broad background blur (18 pixels) from a narrower Gaussian blur and counts local peaks within 13 × 13 pixel neighborhoods. Central settings use a narrow blur of 3.3 pixels and a peak threshold of 20 blue-channel units. The ranges combine three blur widths and five thresholds. Counts are proxies for visible nuclei, sensitive to clumps, exposure and debris.

|Cell line and assay|Perturbation|Control peaks|Test peaks|Ratio|Range over 15 settings|
|---|---|---:|---:|---:|---:|
|HeLa invasion|Knockdown|134|66|0.49|0.43–0.63|
|HeLa invasion|Overexpression|88|186|2.11|1.82–2.14|
|HeLa migration|Knockdown|111|29|0.26|0.24–0.29|
|HeLa migration|Overexpression|90|165|1.83|1.71–2.11|
|Ca-Ski invasion|Knockdown|115|51|0.44|0.43–0.50|
|Ca-Ski invasion|Overexpression|117|188|1.61|0.99–1.72|
|Ca-Ski migration|Knockdown|99|13|0.13|0.12–0.14|
|Ca-Ski migration|Overexpression|111|188|1.69|0.86–2.06|

All eight central comparisons and 118 of 120 sensitivity comparisons agree with the reported direction. Settings are correlated, so this fraction is descriptive. Figure 4H shows approximately 3.6-fold and 4-fold increases for Ca-Ski overexpression. Crowded fields can merge peaks and dim fluorescence can reduce detection. The figure reports three independent experiments. A single representative field need not equal the mean. To resolve the magnitude, obtain all counted fields, the original counts per experiment, the field-selection rule and normalization formula.

**Apoptosis cross-check.** Using the digitized mean and SD bar coordinates in Figures 4B and 4D, two-sided versions of the caption's unpaired Student tests with three replicates per arm give approximate unadjusted p-values of .00024 and .00088 for panel B and .000028 and .000017 for panel D. Allowing three pixels of uncertainty per endpoint in the direction of weaker significance leaves all four below .002. The two-sided alternative is an assumption. The plotted one- and two-star labels indicate weaker thresholds that these values also satisfy. The Methods mention Tukey comparisons, so exact adjustment and labeling conventions need clarification. These checks leave the direction of the apoptosis results intact. No raw flow event files or replicate table were available in S1.

## Reproduction

Use Python 3.13 with NumPy, SciPy, opencv-python-headless, Pillow, PyMuPDF and curl. Run from this folder. The first command writes [all comparisons](matches.csv) and the second prints the [sensitivity checks](results.txt). Files are downloaded from PLOS, checked against SHA-256 digests and cached under the MIGRATION_CACHE environment variable or /tmp/migration. The optional --preview argument to more.py generates three review pairs in the cache.

```sh
python3 run.py
python3 more.py
```

Results may vary slightly with OpenCV version or random sampling. The checks address selected figures. They do not reproduce patient cohort analyses or the study's overall resistance mechanism.
