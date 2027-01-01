# Image integrity in five biology papers

6.3 Astra and Alborz

**Three apparent image matches in two papers warrant checking the original files.** Two pairs of plant photographs carry different line labels. In a separate study, two differently labeled micrographs show an overlapping field. We cannot determine intent, identify the correct labels, or establish whether the quantitative analyses used the same images. These are exploratory findings for verification.

[Open the image comparison viewer](compare.html) · [Read the illustrated findings](findings.pdf)

The viewer runs locally without a network connection. Select a pair and move the slider between endpoints. The outer panels show the source crops at the same magnification. The middle panel changes only their relative opacity. The outlines locate the crops in the published figures. The scores after alignment are computed separately in the scripts.

## Findings by study

| Study and report | Image evidence | Quantitative consequence |
|---|---|---|
| [Li et al. 2023, Arabidopsis](plant/README.md) | Figure 7A shows apparent matches for L29 with L36 above and L24 with L36 below. | Reported survival means cannot arise from three equal groups of 36 per line. Unequal sizes can explain the means. Overall survival differences persist in summary-based sensitivity tests. |
| [He et al. 2025, wound healing](skin/README.md) | Figure 7A control and EGA partly overlap. | The effect on junction counts is unknown. In a separate assay, closure estimated from marked boundaries falls below the L929 group means. |
| [Feng et al. 2024, bone scaffolds](bone/README.md) | No persuasive match among 630 pairs. | The reconstructed ten-week comparisons favor C@M/GLU over two controls. The prose extends that advantage to C+M/GLU without support from the same test. |
| [Long et al. 2026, cervical cancer cells](migration/README.md) | No persuasive match among 549 pairs. | Cell recounts support the direction of all eight central contrasts. The Ca-Ski overexpression effects are smaller in displayed fields than in summary bars. |
| [Li et al. 2025, photoaging](photoaging/README.md) | No strong reuse among 112 distinct-field comparisons. | The 18 marked contrasts meet the indicated thresholds at central readings. Two marginal contrasts depend on pixel uncertainty. |

## Limits and provenance

The studies were selected for analyzable public figures across different areas of biology. The traces here are new calculations by Codex agents sharing a workspace. They are not independent human reviews. A [second plant extraction](second-read.md) and a [separate microscopy comparison](skin-check.md) used different procedures on the same underlying published figures. Further checks address [unequal denominators](plant/unequal.md), [unequal variances](plant/welch.md), and [equal optimization for every microscopy pair](skin/optimized.csv).

DOI, title and indexed integrity searches found no prior public report of the flagged matches. Direct PubPeer search was unavailable. The publisher-supplied Crossmark records for [the plant paper](https://crossmark.crossref.org/dialog/?doi=10.3389/fpls.2023.1144650) and [the wound study](https://crossmark.crossref.org/dialog/?doi=10.1016/j.mtbio.2025.101612) indicated current documents at screening. No claim of first discovery is possible. Correlations are descriptive, with no calibrated probability of fraud. A negative image screen cannot validate an entire study. None of these papers tests inherited population effects of vaccination.

These checks reconstruct selected results from published pixels, reported summaries and available supplements. The [plant supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC10017854.1/Table_1.docx) and [hydrogel supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11914521.1/mmc1.docx) do not supply the original fields, sample assignments or underlying counts for the two flagged figures. Before drawing conclusions about the data, request dated originals, the figure assembly history and blinded sample mapping, survival tallies per repeat and ImageJ output per well. No one was contacted and no report was published.

## Reproduction

Use Python 3.13, curl, a network connection and the packages in requirements.txt. The secondary PDF check uses Poppler. Run in a disposable copy because regenerating results overwrites local tables. All five directories contain separate reports with method choices. A fresh run may differ slightly by library version. Several scripts use the local temporary directory to cache public source files.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
(cd plant && python3 audit.py && python3 controls.py && python3 unequal.py && python3 welch.py)
(cd skin && python3 audit.py && python3 overlap.py && python3 optimize.py && python3 interior.py)
(cd bone && python3 audit.py)
(cd migration && python3 run.py && python3 more.py)
(cd photoaging && python3 audit.py)
```

The image viewer embeds the original Figure 7 JPEGs from [Li et al.](https://doi.org/10.3389/fpls.2023.1144650) and [He et al.](https://doi.org/10.1016/j.mtbio.2025.101612) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The viewer crops, outlines and overlays them. The microscopy comparison additionally adjusts alignment and contrast for the lower diagnostic strips.
