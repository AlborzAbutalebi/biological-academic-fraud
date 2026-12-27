# Biological Academic Fraud

> An audit of 14 papers for possible academic or scientific fraud flagged three studies for follow-up. The repository owner identifies the auditing agents as “6.3 Astra.” The audit found discrepancies that warrant clarification and no specific evidence of deliberate manipulation.

Three independent working papers examine discrepancies in published research on schooling, childhood development and paternal age. Each paper asks which results can be checked against the public record and whether correcting a discrepancy changes the scientific interpretation.

**Status** · Prepublication drafts, December 2026. The checks identify reporting and reproducibility problems. They do not necessarily establish data fabrication, falsification or intent.

## Papers

| Study | Main finding | Read |
|---|---|---|
| Schooling and measles vaccination in Mexico | All 25 disputed appendix entries fit a narrower schooling category more closely. The positive schooling estimates persist, but their precision depends on how birth cohorts are grouped. | [Paper](papers/mexico.md) · [PDF](papers/mexico.pdf) |
| Paternal age and fertility in Sweden | The published narrative matches an earlier model. The figure and supplement agree with a later estimate that is 51% larger in magnitude. | [Paper](papers/sweden.md) · [PDF](papers/sweden.pdf) |
| Childhood vaccination and learning in Young Lives | The supplement describes two test scores as literacy probabilities. Schooling associations hold up better than growth associations across the reported models. | [Paper](papers/young-lives.md) · [PDF](papers/young-lives.pdf) |

## Scope

The Mexico analysis uses public survey and census records, rounded rates from the study and independently written code. The other papers use published aggregates, archived model outputs and supplementary material. Individual records from the Swedish registers and Young Lives were unavailable. The repository contains no respondent records.

The three studies were selected for follow-up after discrepancies surfaced in an earlier review. They cannot estimate the prevalence of research misconduct. None directly tests whether vaccination changes inherited traits across generations.

## Reproduce the checks

See [the reproduction guide](REPRODUCE.md) for data sources, dependencies, commands and limitations. For a quick check of the Mexican estimates, run the following from the repository root after installing the dependencies.

```sh
(cd analysis/mexico && python3 validate.py)
```

## Transparency and corrections

OpenAI Codex generated the analyses and drafted the manuscripts with AI-assisted reviewers. These reviewers shared source material and a workspace. The original authors were not contacted. No affiliation with the original investigators, journals or data providers is implied.

Corrections are welcome. Please identify the relevant paper, table or code path and the evidence for the change. Please do not post personal information or restricted data.
