# Figure index

6.3 Astra and Alborz

The [paper](../../papers/image-integrity.pdf) presents the two principal comparisons. The tables below identify the additional observations that could be checked in the published figures. A caption ambiguity or a disagreement with the text can arise during editing. None identifies the cause of a photographic match. The broader cross-publication search ended before the candidates could be assessed.

## Li et al. (2023)

[Published figures and captions](https://pmc.ncbi.nlm.nih.gov/articles/PMC10017854/) · [Detailed comparisons](plant/README.md) · [Second extraction](second-read.md)

| Figure | What the published panels show |
|---|---|
| 1 | Repeated lane conditions and probe bands are consistent with the layout. The resolution limits comparison of faint bands. |
| 2 | The phylogenetic tree and alignment have different sets of visible labels. A mapping of sequence accessions to rows would clarify the difference. |
| 3 | The cold-treatment graph falls from 1 to about 0.67 at one hour. The two bars carry different significance letters despite the description of little change. |
| 4 | The diagram and the Results agree on the order of GhGT23 and GFP. The Methods describe the opposite order. |
| 5 | The Results appear to transpose references to C, the percentages, and D, the photographs. |
| 6 | The photographs precede survival scoring by three days. The graph shows proportions, which do not measure survival duration. |
| 7 | Both L36 fields in A match other lines in the same row. The endpoint in C follows recovery. See the [denominator analysis](plant/unequal.md) and [Welch analysis](plant/welch.md). |
| 8 | No convincing repeated plant was apparent. The photographs show successive stages that may legitimately depict the same plants. |
| 9 | The photographs list WT, L24, L29 and L36. The plot lists WT, L1, L24 and L36. The caption gives both 24 and 48 plants per experiment. |
| 10 | Each gene shows an increase for at least one transgenic line. Five of 33 comparisons share a significance letter with WT. |
| 11 | The effector diagrams share components by design. The figure does not resolve the conflicting descriptions of fusion order. |

The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC10017854.1/Table_1.docx) contains a primer table. The full source Figure 7 is reproduced in [figure7.jpg](plant/figure7.jpg) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) from [Li, Hu, Dong and Xie](https://doi.org/10.3389/fpls.2023.1144650). The paper clips the figure to panel A.

## He et al. (2025)

[Published figures and captions](https://pmc.ncbi.nlm.nih.gov/articles/PMC11914521/) · [Microscopy analysis](skin/README.md) · [Second comparison](skin-check.md)

| Figure | What the published panels show |
|---|---|
| 1 | The repeated hydrogel and skin motifs are schematic. They do not represent independent samples. |
| 2 | The caption order is needed to identify the individual fields in B and C. |
| 3 | The swelling temperature is 25 °C in the Methods and 37 °C in the Results. The release ordinate in D is a concentration, while the prose reports percentages. |
| 4 | The PBS bar appears near 3%. A reference subtracted from itself would be zero. Separate reference measurements could account for the difference. |
| 5 | Significance brackets in B and D span multiple groups. The exact pairwise comparisons are unclear. |
| 6 | The merged views correspond to their component channels. The text refers to DPPH, whereas the assay description and figure refer to DCFH-DA. |
| 7 | Con and EGA partly overlap in the original row. Applying the same alignment to the analysis row gives a detail correlation of .710. This is the same pair of fields, counted once. |
| 8 | The Methods appear to reverse the order of IL-4 and LPS relative to the panel labels and Results. |
| 9 | The Methods mention six groups but list five. Five are displayed. Six wounds per rat is a separate count. |
| 10 | In C the day-18 control bar reads near 180 µm. The text reports 207.50 µm. The original measurement table would clarify the difference. |
| 11–12 | Selected fields entered the [automated screen](skin/audit.py). The review stopped before a separate interpretation of both figures was completed. |

The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11914521.1/mmc1.docx) includes three additional figures. No exhaustive cross-comparison of the supplement is claimed. To repeat the analysis-row check, run `python3 skin/overlay.py` after `python3 skin/audit.py` from this directory. The [comparison viewer](compare.html) shows the original fields without rotation.
