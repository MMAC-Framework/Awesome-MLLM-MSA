<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.webp">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.webp">
    <img src="assets/banner-light.webp" alt="Awesome-MLLM-MSA — protocol-audited papers, benchmarks and radar for multimodal sentiment analysis" width="100%">
  </picture>
</div>

<div align="center">

<!-- BEGIN:BADGES -->
<!-- END:BADGES -->

# Awesome-MLLM-MSA

**Multimodal sentiment analysis papers, code and benchmarks for LLMs and multimodal large language models.**

[Research website](https://mmac-framework.github.io/Awesome-MLLM-MSA/) · [Papers & code](https://mmac-framework.github.io/Awesome-MLLM-MSA/code/) · [Leaderboards](#protocol-separated-leaderboards) · [中文指南](https://mmac-framework.github.io/Awesome-MLLM-MSA/zh/) · [★ Star on GitHub](https://github.com/MMAC-Framework/Awesome-MLLM-MSA#start-of-content)

**Contributor #1 / primary submitter** · **Aplus 云组会** ([@Aplus-Nexus](https://github.com/Aplus-Nexus))

</div>

Use this list to find a baseline, check a score against the original table, or choose a dataset. Each paper links to its primary source. The tables separate alignment, neutral labels, missing inputs and seed counts.

| Research question | Start here |
| --- | --- |
| Why does the same model have two Acc-2 scores on CMU-MOSI or CMU-MOSEI? | [Has-0 vs Non-0 with a worked example](https://mmac-framework.github.io/Awesome-MLLM-MSA/guides/cmu-mosi-mosei-benchmarks/) |
| Which Chinese multimodal sentiment dataset should I use? | [CH-SIMS vs CH-SIMSv2 splits and labels](https://mmac-framework.github.io/Awesome-MLLM-MSA/guides/ch-sims-benchmarks/) |
| What happens when audio or video is incomplete? | [Missing-modality experiments and SemMSA results](https://mmac-framework.github.io/Awesome-MLLM-MSA/guides/missing-modality/) |
| How is aspect extraction scored on Twitter-2015 and Twitter-2017? | [MABSA, JMASA and MASC metrics](https://mmac-framework.github.io/Awesome-MLLM-MSA/guides/mabsa/) |
| How can I reuse the tables and metadata? | [Download JSON and BibTeX](https://mmac-framework.github.io/Awesome-MLLM-MSA/downloads/) |

多模态情感分析（MSA）与多模态大语言模型（MLLM）研究资料，由 **Aplus 云组会** 发起。可按任务查找[论文与代码](https://mmac-framework.github.io/Awesome-MLLM-MSA/code/)，按数据集核对[评测结果与原始出处](https://mmac-framework.github.io/Awesome-MLLM-MSA/leaderboards/)。

For earlier work, see [thuiar/AWESOME-MSA](https://github.com/thuiar/AWESOME-MSA). For a shared baseline framework, see [thuiar/MMSA](https://github.com/thuiar/MMSA).

## Contents

- [Taxonomy of the field](#taxonomy)
- [Contributors](CONTRIBUTORS.md)
- [Protocol-separated leaderboards](#protocol-separated-leaderboards)
- [Surveys and anchor papers](#surveys--anchor-papers)
- [Curated C1–C9 paper lists](#curated-paper-lists)
- [Aplus reading-group path](#aplus-reading-group-path)
- [Open research problems](#open-research-problems-for-2027)
- [Dataset directory](#dataset-directory)
- [Ecosystem audit](#ecosystem--toolkits)
- [Evaluation protocol guide](docs/evaluation-protocols.md)
- [Pass 2 wanted list](docs/pass2-wanted.md)
- [Verified BibTeX](bibtex/references.bib)
- [Contribution pipeline](#contribute)

## Taxonomy

![Four-stage C1–C9 evolution from classic bridges to native MLLM reasoning, robustness, and evaluation](assets/taxonomy.webp)

| Stage | Categories | What changed |
| --- | --- | --- |
| Classic bridges | C1 | Tensor/attention fusion and aligned-vs-unaligned baselines established the evaluation vocabulary. |
| Frozen adaptation and prompting | C2–C3 | LLM priors, prompts, adapters, and PEFT made text-side scaling practical without replacing the full stack. |
| Native MLLM and reasoning | C4–C5 | End-to-end modality encoders, CoT, distillation, and RL shifted the method frontier. |
| Robustness and audit | C6–C9 | Missing modalities, language shortcuts, TTA/calibration, MABSA, and benchmark critique became central. |

<!-- BEGIN:CATEGORY_NAV -->
<!-- END:CATEGORY_NAV -->

## Protocol-Separated Leaderboards

These snapshots are intentionally narrow. Each table states the task, metric family, alignment, Acc-2/F1 protocol, seed policy, and source table. A dash in the source packet is rendered as **Not reported**; it is never inferred from another row.

<!-- BEGIN:LEADERBOARD_SNAPSHOT -->
<!-- END:LEADERBOARD_SNAPSHOT -->

## Surveys & Anchor Papers

The anchor set connects legacy MSA, LLM-era surveys, evaluation critique, and current MLLM reasoning work. Every entry is linked to its publisher or archival record and carries complete verified metadata.

<!-- BEGIN:SURVEYS -->
<!-- END:SURVEYS -->

## Curated Paper Lists

All <!-- BEGIN:PAPER_COUNT -->109<!-- END:PAPER_COUNT --> verified records appear below. Paper pages under [`docs/by-category/`](docs/by-category/) expose the same records with wider contribution and caveat text. Primary categories are mutually exclusive; secondary categories are cross-links.

<!-- BEGIN:PAPER_LISTS -->
<!-- END:PAPER_LISTS -->

## Aplus Reading Group Path

A 16-paper progression for the Aplus 云组会 / MMAC reading group: foundations → adaptation and MLLM agents → reasoning and RL → robustness and shortcut diagnosis.

<!-- BEGIN:READING_PATH -->
<!-- END:READING_PATH -->

### Open Research Problems for 2027

<details>
<summary><strong>Expand the eight evidence-backed gaps</strong></summary>

<!-- BEGIN:OPEN_GAPS -->
<!-- END:OPEN_GAPS -->

</details>

### 2027 Top-Venue Calendar

The dates below are reproduced from the Pass 2 verification packet. Third-party estimates are labeled; recheck official calls before submission.

<!-- BEGIN:VENUES_2027 -->
<!-- END:VENUES_2027 -->

## Dataset Directory

All audited rows are visible. `SemEval-2026 Task 3 (DimABSA)` is explicitly **text-only adjacent**, not an MSA benchmark. Challenge datasets retain their licensing caveats.

<!-- BEGIN:DATASETS -->
<!-- END:DATASETS -->

## Ecosystem & Toolkits

The comparison distinguishes paper lists, training frameworks, feature extractors, challenge toolkits, and data pipelines. Read the full [ecosystem and naming audit](docs/ecosystem-audit.md) for source notes and resolved naming collisions.

<!-- BEGIN:ECOSYSTEM -->
<!-- END:ECOSYSTEM -->

**Naming disambiguation:** this project is not `CMU-MMAC` (an activity dataset) and is not `merTools` (an R mixed-effects package). `MMAC` here refers to the MMAC-Framework / Aplus research community.

## Evaluation Protocol Checklist

Before comparing any two MSA numbers, verify:

1. **Alignment:** aligned or unaligned?
2. **Binary protocol:** Has-0 (`<0 vs ≥0`) or Non-0 (`<0 vs >0`)?
3. **Input stack:** GloVe, BERT, COVAREP, Facet, OpenFace, CLIP, Whisper, or raw encoder?
4. **Task/metric:** end-to-end MABSA P/R/F1 versus MASC Acc/Macro-F1?
5. **Aggregation:** single best run or multi-seed mean/std, and how many seeds?
6. **Provenance:** original PDF table, page, and table number?

Read the complete [evaluation protocol and failure-mode guide](docs/evaluation-protocols.md).

## Contribute

The preferred route is the structured Issue Form. Maintainers review provenance and protocol completeness before adding `approved-for-pr`; the bot then creates a pull request and reruns validation.

- [Submit a paper](https://github.com/MMAC-Framework/Awesome-MLLM-MSA/issues/new?template=add-paper.yml)
- [Submit a benchmark row](https://github.com/MMAC-Framework/Awesome-MLLM-MSA/issues/new?template=add-leaderboard.yml)
- [Report an erratum](https://github.com/MMAC-Framework/Awesome-MLLM-MSA/issues/new?template=errata-report.yml)
- Read [CONTRIBUTING.md](CONTRIBUTING.md) for the anti-hallucination checklist and authorship boundary.
- Check the open [Pass 2 wanted list](docs/pass2-wanted.md) before starting a benchmark audit.

## Automated Contribution Pipeline

![Issue Form or arXiv radar to maintainer approval, bot PR, CI audit, and rendered README](assets/workflow.webp)

1. A contributor submits a structured form, or the weekly radar proposes recent arXiv candidates.
2. A maintainer checks the primary source and protocol fields, then adds `approved-for-pr`.
3. The bot updates JSON/BibTeX, rerenders Markdown, runs CI, and opens a reviewable PR. Human maintainers keep control of all unverified radar records.

## Citation and License

If this directory saves you time, cite the original papers and surveys rather than this curation. A starter BibTeX library is available at [`bibtex/references.bib`](bibtex/references.bib), and repository-level citation metadata is available in [`CITATION.cff`](CITATION.cff).

Curated data and documentation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); scripts, schemas, and workflows use the MIT license. See [LICENSE](LICENSE).

Primary contributor and maintainer: **Aplus 云组会** ([@Aplus-Nexus](https://github.com/Aplus-Nexus)), with the [MMAC-Framework](https://github.com/MMAC-Framework) community. See [CONTRIBUTORS.md](CONTRIBUTORS.md).
