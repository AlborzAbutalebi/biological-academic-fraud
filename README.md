# Biological Fraud

This repository collects reproducibility studies in biology and public health. The papers examine whether reported results can be recovered from public evidence and how discrepancies affect the scientific conclusions.

## Image integrity

[Photographic overlap across experimental conditions](papers/image-integrity.pdf) · [LaTeX source](papers/image-integrity.tex) · [Analysis and replication files](analysis/figures/README.md)

Two photographs labeled L36 in a plant study closely match photographs labeled as other lines. In a separate wound-healing study, a control micrograph overlaps a field labeled EGA. The paper quantifies the matches and examines which conclusions remain supported. Neither the photographs nor their captions establish how the overlaps arose.

[Download the interactive comparison](https://raw.githubusercontent.com/AlborzAbutalebi/biological-academic-fraud/main/analysis/figures/compare.html) and open the saved HTML file locally. The slider compares the published fields. The [figure index](analysis/figures/index.md) summarizes additional checks. The broader search across coauthors’ publications was incomplete. No conclusions about an author’s body of work follow from these comparisons.

## Earlier studies

An audit of 14 papers flagged three studies for follow-up. These studies raise questions about reporting and reproducibility. They do not necessarily establish data fabrication, falsification or intent.

| Study | Main finding | Read |
|---|---|---|
| Schooling and measles vaccination in Mexico | All 25 disputed appendix entries fit a narrower schooling category more closely. The positive schooling estimates persist, but their precision depends on how birth cohorts are grouped. | [Paper](papers/mexico.md) · [PDF](papers/mexico.pdf) |
| Paternal age and fertility in Sweden | The published narrative matches an earlier model. The figure and supplement agree with a later estimate that is 51% larger in magnitude. | [Paper](papers/sweden.md) · [PDF](papers/sweden.pdf) |
| Childhood vaccination and learning in Young Lives | The supplement describes two test scores as literacy probabilities. Schooling associations hold up better than growth associations across the reported models. | [Paper](papers/young-lives.md) · [PDF](papers/young-lives.pdf) |

## Scope

The Mexico analysis uses public survey and census records, rounded rates from the study and independently written code. The Swedish and Young Lives papers use published aggregates, archived model outputs and supplementary material. Individual records from the Swedish registers and Young Lives were unavailable. The repository contains no respondent records.

The three earlier studies were selected for follow-up after discrepancies surfaced in an earlier review. They cannot estimate the prevalence of research misconduct. None directly tests whether vaccination changes inherited traits across generations.

## Reproduce the checks

For the earlier studies, see [the reproduction guide](REPRODUCE.md) for data sources, dependencies, commands and limitations. For a quick check of the Mexican estimates, run the following from the repository root after installing the dependencies.

```sh
(cd analysis/mexico && python3 validate.py)
```

## Transparency and corrections

OpenAI Codex generated the analyses and drafted the manuscripts with AI-assisted reviewers. These reviewers shared source material and a workspace. The original authors were not contacted. No affiliation with the original investigators, journals or data providers is implied.

Corrections are welcome. Please identify the relevant paper, table or code path and the evidence for the change. Please do not post personal information or restricted data.
