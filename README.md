<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.webp">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.webp">
    <img src="assets/banner-light.webp" alt="Awesome-MLLM-MSA — protocol-audited papers, benchmarks and radar for multimodal sentiment analysis" width="100%">
  </picture>
</div>

<div align="center">

![Verified papers](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FMMAC-Framework%2FAwesome-MLLM-MSA%2Fmain%2Fdata%2Fstats.json)
![Code and project links](https://img.shields.io/badge/Code_or_project_links-30-0D9488)
![Benchmark rows](https://img.shields.io/badge/Benchmark_rows-76-D97706)
![Missing-modality rows](https://img.shields.io/badge/Missing--modality_rows-30-0E7490)
![Datasets](https://img.shields.io/badge/Datasets-24-3730A3)
![Last audited](https://img.shields.io/badge/Audited-2026-12-27-475569)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-0D9488)](CONTRIBUTING.md)
[![License: CC BY 4.0 + MIT](https://img.shields.io/badge/License-CC_BY_4.0_%2B_MIT-3730A3)](LICENSE)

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

[C1 · Classic Pre-LLM Bridge Baselines (25)](docs/by-category/C1-classic-bridge.md) · [C2 · Prompting (6)](docs/by-category/C2-prompting-few-shot.md) · [C3 · Frozen-LLM Adapters (8)](docs/by-category/C3-frozen-llm-adapters.md) · [C4 · End-to-End Fine-Tuned MLLMs & Omni-Modal Models (12)](docs/by-category/C4-end-to-end-mllm.md) · [C5 · Reasoning (16)](docs/by-category/C5-reasoning-rl.md)

[C6 · Robustness (16)](docs/by-category/C6-robustness-shortcuts.md) · [C7 · Efficiency (10)](docs/by-category/C7-efficiency-tta.md) · [C8 · MABSA (7)](docs/by-category/C8-mabsa-image-text.md) · [C9 · Evaluation Critique (7)](docs/by-category/C9-evaluation-benchmarks.md)

## Protocol-Separated Leaderboards

These snapshots are intentionally narrow. Each table states the task, metric family, alignment, Acc-2/F1 protocol, seed policy, and source table. A dash in the source packet is rendered as **Not reported**; it is never inferred from another row.

### CMU-MOSI Unaligned

**Protocol:** complete modality · unaligned · BERT-base-uncased / librosa / OpenFace · Has-0 and Non-0 displayed separately · seeds not stated in source table.

| Model | Year | Acc-2 Has-0 | Acc-2 Non-0 | F1 Has-0 | F1 Non-0 | Acc-5 | Acc-7 | MAE | Corr | Seeds | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| TFN | Not reported | 77.99 | 79.08 | 77.95 | 79.11 | Not reported | 34.46 | 0.947 | 0.673 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| LMF | Not reported | 77.9 | 79.18 | 77.8 | 79.15 | Not reported | 33.82 | 0.95 | 0.651 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| MulT | Not reported | 79.71 | 80.98 | 79.63 | 80.95 | 42.68 | 36.91 | 0.88 | 0.702 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| MISA | Not reported | 81.84 | 83.54 | 81.82 | 83.58 | 47.08 | 41.37 | 0.777 | 0.778 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| Self-MM | Not reported | 83.44 | 85.46 | 83.36 | 85.43 | 53.47 | 46.67 | 0.708 | 0.796 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| ALMT | Not reported | 83.24 | 85.37 | 83.41 | 85.46 | 50.29 | 44.75 | 0.738 | 0.776 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| EUAR | Not reported | 83.24 | 84.58 | 84.22 | 84.58 | Not reported | 48.18 | 0.711 | 0.789 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| DIB | Not reported | Not reported | 85.6 | Not reported | 85.6 | Not reported | 47.4 | 0.715 | 0.8 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| DashFusion | Not reported | 84.26 | 85.82 | 84.17 | 85.78 | Not reported | 45.63 | 0.709 | 0.796 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| DLF | Not reported | Not reported | 85.06 | Not reported | 85.04 | 52.33 | 47.08 | 0.731 | 0.781 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| SMCIR | Not reported | 83.15 | 84.82 | 83.12 | 84.8 | Not reported | Not reported | 0.696 | 0.804 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| FUSE-Net | Not reported | 83.53 | 85.83 | 83.75 | 85.96 | Not reported | 49.27 | 0.688 | 0.798 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| HCG-MoE | Not reported | 83.67 | 86.08 | 83.49 | 85.81 | 56.85 | 49.91 | 0.687 | 0.805 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |

### CMU-MOSEI Unaligned

**Protocol:** complete modality · unaligned · BERT-base-uncased / librosa / OpenFace · Has-0 and Non-0 displayed separately · seeds not stated in source table.

| Model | Year | Acc-2 Has-0 | Acc-2 Non-0 | F1 Has-0 | F1 Non-0 | Acc-5 | Acc-7 | MAE | Corr | Seeds | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| TFN | Not reported | 78.5 | 81.89 | 78.96 | 81.74 | Not reported | 51.6 | 0.572 | 0.714 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| LMF | Not reported | 80.54 | 83.48 | 80.94 | 83.36 | Not reported | 51.59 | 0.575 | 0.716 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| MulT | Not reported | 81.15 | 84.63 | 81.56 | 84.52 | 54.18 | 52.84 | 0.559 | 0.733 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| MISA | Not reported | 80.67 | 84.67 | 81.12 | 84.66 | 53.63 | 52.05 | 0.557 | 0.751 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| Self-MM | Not reported | 82.09 | 84.76 | 82.43 | 84.67 | 53.54 | 53.65 | 0.535 | 0.761 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| ALMT | Not reported | 82.34 | 85.94 | 81.85 | 85.93 | 55.05 | 53.32 | 0.534 | 0.771 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| EUAR | Not reported | 82.2 | 85.64 | 82.02 | 85.46 | Not reported | 51.07 | 0.596 | 0.785 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| DIB | Not reported | Not reported | 86.0 | Not reported | 86.0 | Not reported | 53.5 | 0.588 | 0.79 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| DashFusion | Not reported | 82.27 | 86.3 | 82.7 | 86.24 | Not reported | 53.12 | 0.524 | 0.784 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| DLF | Not reported | Not reported | 85.42 | Not reported | 85.27 | 55.7 | 53.9 | 0.536 | 0.764 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| SMCIR | Not reported | 83.34 | 86.35 | 83.76 | 86.35 | Not reported | Not reported | 0.523 | 0.777 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| FUSE-Net | Not reported | 84.52 | 85.88 | 84.5 | 86.14 | Not reported | 54.32 | 0.527 | 0.772 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |
| HCG-MoE | Not reported | 83.95 | 86.42 | 84.04 | 86.5 | 55.91 | 54.54 | 0.52 | 0.776 | Not reported | [arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1) Table 1 |

### CH-SIMS & CH-SIMSv2 — MGSI Table 2

**Protocol warning:** `Aligned/Unaligned`, `Has-0/Non-0`, and seed count are **Not Stated** in the source excerpt. These rows remain isolated from fully specified CMU leaderboards.

| Dataset | Model | Acc-2 | F1 | Acc-5 | MAE | Corr | Seeds | Source |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| CH-SIMS | TFN | 78.38 | 78.62 | 39.3 | 0.432 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | LMF | 77.77 | 77.88 | 40.53 | 0.441 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | MulT | 78.56 | 79.66 | 37.94 | 0.453 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | Self-MM | 80.04 | 80.44 | 41.53 | 0.425 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | TETFN | 81.18 | 80.24 | 41.79 | 0.42 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | CENet | 77.9 | 77.53 | 33.92 | 0.471 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | Qwen2.5-7B (direct prompting) | 76.59 | 77.23 | 41.14 | 0.474 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | Qwen2.5-7B + MSE-Adapter | 79.26 | 77.22 | 44.9 | 0.393 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | Qwen2.5-7B + MGSI | 81.93 | 81.26 | 48.14 | 0.377 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | ChatGLM3-6B (direct prompting) | 75.93 | 72.63 | 33.05 | 0.471 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | ChatGLM3-6B + MSE-Adapter | 79.3 | 76.95 | 42.23 | 0.39 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMS | ChatGLM3-6B + MGSI | 82.67 | 81.81 | 46.92 | 0.359 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | TFN | 80.14 | 80.14 | 52.55 | 0.303 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | LMF | 74.18 | 73.88 | 47.79 | 0.367 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | MulT | 80.68 | 80.73 | 54.81 | 0.291 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | Self-MM | 79.69 | 79.76 | 52.77 | 0.311 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | TETFN | 79.73 | 79.81 | 54.47 | 0.31 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | CENet | 79.56 | 79.63 | 53.04 | 0.31 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | Qwen2.5-7B (direct prompting) | 78.63 | 78.72 | 41.59 | 0.396 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | Qwen2.5-7B + MSE-Adapter | 80.81 | 80.59 | 55.57 | 0.293 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | Qwen2.5-7B + MGSI | 81.53 | 81.34 | 59.26 | 0.286 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | ChatGLM3-6B (direct prompting) | 73.31 | 67.7 | 44.49 | 0.37 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | ChatGLM3-6B + MSE-Adapter | 81.39 | 81.1 | 52.49 | 0.304 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |
| CH-SIMSv2 | ChatGLM3-6B + MGSI | 83.37 | 83.23 | 61.49 | 0.267 | Not reported | Not reported | [arXiv:2608.16201](https://arxiv.org/abs/2608.16201) Table 2 |

### Twitter-2015 / 2017 End-to-End MABSA

**Micro-F1** for exact aspect span and sentiment matches. [ACER Tables 1 and 2](https://arxiv.org/pdf/2612.00684v1#page=6) cover 10 main results and 3 additional zero-shot models. [Appendix A.4](https://arxiv.org/pdf/2612.00684v1#page=11) defines the separate MASC evaluation with gold aspects.

| Model | Year | T15 P | T15 R | T15 F1 | T17 P | T17 R | T17 F1 | Seeds | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| UMT | 2021 | 58.4 | 61.3 | 59.8 | 62.3 | 62.4 | 62.4 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |
| JML | 2022 | 65.0 | 63.2 | 64.1 | 66.5 | 65.5 | 66.0 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |
| VLP | 2022 | 65.1 | 68.3 | 66.6 | 66.9 | 69.2 | 68.0 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |
| CMMT | 2022 | 64.6 | 68.7 | 66.5 | 67.6 | 69.4 | 68.5 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |
| AoM | 2023 | 67.9 | 69.3 | 68.6 | 68.4 | 71.0 | 69.7 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |
| DEQA | 2025 | 64.0 | 64.7 | 64.4 | 64.3 | 63.9 | 64.1 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |
| CLAMP | 2025 | 67.2 | 68.3 | 67.7 | 68.2 | 69.7 | 68.9 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |
| MABSA-RL | 2025 | 70.3 | 71.7 | 71.0 | 73.2 | 73.1 | 73.1 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |
| AETS | 2025 | 69.7 | 74.7 | 72.1 | 72.6 | 73.7 | 73.1 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |
| Qwen3.7-Plus | 2026 | 50.2 | 53.4 | 51.8 | 55.1 | 56.9 | 56.0 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 2 |
| Claude Opus 4.8 | 2026 | 53.7 | 59.7 | 56.5 | 57.4 | 58.9 | 58.1 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 2 |
| GPT-5.5 | 2026 | 53.9 | 62.2 | 57.8 | 58.2 | 60.7 | 59.4 | Not reported | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 2 |
| ACER | 2026 | 73.6 | 75.6 | 74.6 | 75.1 | 75.6 | 75.4 | 3 | [arXiv:2612.00684v1](https://arxiv.org/abs/2612.00684v1) Table 1 |

### MR-Bench-H Language-Shortcut Diagnosis

| Model | LS Accuracy | NS Accuracy | Text-added LS errors | Source |
| --- | ---: | ---: | ---: | --- |
| CoVeR (standard) | 61.7 | 93.6 | 30.1 | [arXiv:2611.20349](https://arxiv.org/abs/2611.20349) |
| CoVeR (robust) | 63.0 | 84.8 | Not reported | [arXiv:2611.20349](https://arxiv.org/abs/2611.20349) |

<details>
<summary><strong>Missing-Modality / Intra-Modal Missingness Benchmarks (Isolated Protocol)</strong></summary>

These rows come from SemMSA and test missingness **inside each modality**. They are intentionally stored separately from complete-modality leaderboards in `data/leaderboards.json`.

#### CMU-MOSI · Intra-modal missingness

| Model | Year | Acc-2 Has-0 | Acc-2 Non-0 | F1 Has-0 | F1 Non-0 | Acc-5 | Acc-7 | MAE | Corr | Seeds | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| MISA | Not reported | 70.33 | 71.49 | 70.0 | 71.28 | 33.08 | 29.85 | 1.085 | 0.524 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| Self-MM | Not reported | 69.26 | 70.51 | 67.54 | 66.6 | 34.67 | 29.55 | 1.07 | 0.512 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| MMIM | Not reported | 67.06 | 69.14 | 64.04 | 66.65 | 33.77 | 31.3 | 1.077 | 0.507 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| TETFN | Not reported | 67.68 | 69.76 | 63.29 | 65.69 | 34.34 | 30.3 | 1.087 | 0.507 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| TFR-Net | Not reported | 66.35 | 68.15 | 60.06 | 61.73 | 34.67 | 29.54 | 1.2 | 0.459 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| ALMT | Not reported | 68.39 | 70.4 | 71.8 | 72.57 | 33.42 | 30.3 | 1.083 | 0.498 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| LNLN | Not reported | 70.94 | 72.55 | 71.25 | 72.73 | 38.27 | 34.26 | 1.046 | 0.527 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| P-RMF | Not reported | 71.53 | 72.81 | 71.69 | 72.93 | 38.5 | 34.19 | 1.038 | 0.525 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| TF-Mamba | Not reported | 73.46 | 72.54 | 73.59 | 72.57 | 37.74 | 33.95 | 1.035 | 0.548 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| SemMSA | Not reported | 74.36 | 73.91 | 74.18 | 73.82 | 40.93 | 36.49 | 1.011 | 0.55 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |

#### CMU-MOSEI · Intra-modal missingness

| Model | Year | Acc-2 Has-0 | Acc-2 Non-0 | F1 Has-0 | F1 Non-0 | Acc-5 | Acc-7 | MAE | Corr | Seeds | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| MISA | Not reported | 75.82 | 71.27 | 68.73 | 63.85 | 39.39 | 40.84 | 0.78 | 0.503 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| Self-MM | Not reported | 77.42 | 73.89 | 72.31 | 68.92 | 45.38 | 44.7 | 0.695 | 0.498 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| MMIM | Not reported | 75.89 | 73.32 | 70.32 | 68.72 | 41.74 | 40.75 | 0.739 | 0.489 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| TETFN | Not reported | Not reported | Not reported | Not reported | Not reported | Not reported | Not reported | Not reported | Not reported | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| TFR-Net | Not reported | 77.23 | 73.62 | 71.99 | 68.8 | 34.67 | 46.83 | 0.697 | 0.489 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| ALMT | Not reported | 77.54 | 76.64 | 78.03 | 77.14 | 41.64 | 40.92 | 0.674 | 0.481 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| LNLN | Not reported | 78.19 | 76.3 | 79.95 | 77.77 | 46.17 | 45.42 | 0.692 | 0.53 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| P-RMF | Not reported | 78.83 | 78.14 | 80.39 | 79.33 | 45.87 | 44.63 | 0.658 | 0.589 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| TF-Mamba | Not reported | 77.34 | 77.61 | 77.18 | 77.43 | 46.64 | 45.66 | 0.673 | 0.578 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| SemMSA | Not reported | 79.61 | 79.38 | 80.62 | 79.87 | 48.12 | 47.06 | 0.648 | 0.601 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |

#### CH-SIMS · Intra-modal missingness

| Model | Year | Acc-2 Has-0 | Acc-2 Non-0 | F1 Has-0 | F1 Non-0 | Acc-5 | Acc-7 | MAE | Corr | Seeds | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| MISA | Not reported | Not reported | Not reported | Not reported | Not reported | 31.53 | Not reported | 0.539 | 0.348 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| Self-MM | Not reported | Not reported | Not reported | Not reported | Not reported | 32.28 | Not reported | 0.508 | 0.376 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| MMIM | Not reported | Not reported | Not reported | Not reported | Not reported | 31.81 | Not reported | 0.544 | 0.339 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| TETFN | Not reported | Not reported | Not reported | Not reported | Not reported | 33.42 | Not reported | 0.505 | 0.387 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| TFR-Net | Not reported | Not reported | Not reported | Not reported | Not reported | 26.52 | Not reported | 0.661 | 0.169 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| ALMT | Not reported | Not reported | Not reported | Not reported | Not reported | 34.16 | Not reported | 0.509 | 0.372 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| LNLN | Not reported | Not reported | Not reported | Not reported | Not reported | 34.68 | Not reported | 0.515 | 0.387 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| P-RMF | Not reported | Not reported | Not reported | Not reported | Not reported | 34.83 | Not reported | 0.5 | 0.414 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| TF-Mamba | Not reported | Not reported | Not reported | Not reported | Not reported | 34.46 | Not reported | 0.512 | 0.386 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |
| SemMSA | Not reported | Not reported | Not reported | Not reported | Not reported | 35.68 | Not reported | 0.474 | 0.501 | Not reported | [arXiv:2609.30238v2](https://arxiv.org/abs/2609.30238v2) |

</details>

<details>
<summary><strong>Additional verified protocol-isolated rows</strong></summary>

#### Complete-modality regression · CMU-MOSI / CMU-MOSEI / CH-SIMS / CH-SIMSv2

Protocol: alignment **Not Stated**, Acc-2 **Non-0**, F1 **Weighted-F1**.

| Model | Year | Dataset | Acc2 Non0 | F1 Weighted | Acc5 | Acc7 | Mae | Corr | Seeds | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| UMC | Not reported | CMU-MOSI | 86.59 | 86.52 | 55.1 | 47.81 | 0.7067 | 0.8074 | Not reported | [arXiv:2510.20256](https://arxiv.org/abs/2510.20256) Table 1 |
| UMC | Not reported | CMU-MOSEI | 86.1 | 86.05 | 56.58 | 54.73 | 0.5248 | 0.7761 | Not reported | [arXiv:2510.20256](https://arxiv.org/abs/2510.20256) Table 1 |
| UMC | Not reported | CH-SIMS | Not reported | Not reported | 50.11 | Not reported | 0.3632 | 0.7052 | Not reported | [arXiv:2510.20256](https://arxiv.org/abs/2510.20256) Table 1 |
| UMC | Not reported | CH-SIMSv2 | Not reported | Not reported | 58.9 | Not reported | 0.2627 | 0.7878 | Not reported | [arXiv:2510.20256](https://arxiv.org/abs/2510.20256) Table 1 |

#### Complete-modality reference rows · CMU-MOSI / CMU-MOSEI

Protocol: alignment **Not Stated**, Acc-2 **Not Stated**, F1 **Not Stated**.

| Model | Year | Dataset | Acc2 Raw | F1 Raw | Acc7 | Mae | Corr | Seeds | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| MulT | Not reported | CMU-MOSI | 79.51/80.47 | 79.46/80.49 | 36.74 | 0.892 | 0.667 | Not reported | [arXiv:2604.12518v2](https://arxiv.org/abs/2604.12518v2) Table 1 |
| Self-MM | Not reported | CMU-MOSI | 82.54/84.77 | 84.42/85.95 | 45.79 | 0.712 | 0.795 | Not reported | [arXiv:2604.12518v2](https://arxiv.org/abs/2604.12518v2) Table 1 |
| MulT | Not reported | CMU-MOSEI | 81.10/83.63 | 81.05/83.46 | 52.34 | 0.671 | 0.605 | Not reported | [arXiv:2604.12518v2](https://arxiv.org/abs/2604.12518v2) Table 1 |
| Self-MM | Not reported | CMU-MOSEI | 82.68/84.96 | 82.95/84.93 | 53.46 | 0.529 | 0.767 | Not reported | [arXiv:2604.12518v2](https://arxiv.org/abs/2604.12518v2) Table 1 |

#### Single-metric protocol-incomplete rows · CMU-MOSI / CH-SIMS

Protocol: alignment **Not Stated**, Acc-2 **Not Stated**, F1 **Not Stated**.

| Model | Year | Dataset | Acc2 | Protocol | Seeds | Source |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| SCEF | Not reported | CMU-MOSI | 90.85 | Not Stated | Not reported | IEEE TAFFC 2026 Early Access 11662382 |
| SCEF | Not reported | CH-SIMS | 83.0 | Not Stated | Not reported | IEEE TAFFC 2026 Early Access 11662382 |

</details>

> **Transparent Pass 2 queue — complete aligned CMU-MOSI / CMU-MOSEI tables.** No mixed Has-0/Non-0 row is admitted until alignment, metric protocol, feature stack, seeds, and source table are verified.

| Dataset | Split | Status |
| --- | --- | --- |
| CMU-MOSI | Aligned | Pass 2 PDF-table audit pending |
| CMU-MOSEI | Aligned | Pass 2 PDF-table audit pending |

[Submit a fully tagged benchmark row](https://github.com/MMAC-Framework/Awesome-MLLM-MSA/issues/new?template=add-leaderboard.yml).

## Surveys & Anchor Papers

The anchor set connects legacy MSA, LLM-era surveys, evaluation critique, and current MLLM reasoning work. Every entry is linked to its publisher or archival record and carries complete verified metadata.

| Year / Venue | Survey or Anchor | Authors | Identifier / Link | Scope |
| --- | --- | --- | --- | --- |
| IEEE Transactions on Affective Computing 14(1), pp. 108–132 · online 2020, issue 2023 | [Beneath the Tip of the Iceberg: Current Challenges and New Directions in Sentiment Analysis Research](https://doi.org/10.1109/TAFFC.2020.3038167) | Soujanya Poria, Devamanyu Hazarika, Navonil Majumder, Rada Mihalcea | [DOI: 10.1109/TAFFC.2020.3038167](https://doi.org/10.1109/TAFFC.2020.3038167) | 情感分析迈向深度学习与多模态时代前梳理核心挑战与新方向的奠基综述 |
| Science China Information Sciences 68(10), article 200101 · 2025 | [Large language models meet text-centric multimodal sentiment analysis: a survey](https://doi.org/10.1007/s11432-024-4593-8) · [arXiv](https://arxiv.org/abs/2406.08068) | Hao Yang, Yanyan Zhao, Yang Wu, Shilong Wang, Tian Zheng, Hongbo Zhang, Zongyang Ma, Wanxiang Che, Shijin Wang, Si Wei, Bing Qin | [DOI: 10.1007/s11432-024-4593-8](https://doi.org/10.1007/s11432-024-4593-8) · arXiv: 2406.08068 | 系统回顾文本中心 MSA 中 LLM/LMM 的范式、数据集与局限；警示：arXiv 官方标注其与 [arXiv:2210.14556](https://arxiv.org/abs/2210.14556) 存在文本重叠。 |
| arXiv preprint · 2025-09-29 | [Multimodal Large Language Models Meet Multimodal Emotion Recognition and Reasoning: A Survey](https://doi.org/10.48550/arXiv.2509.24322) · [arXiv](https://arxiv.org/abs/2509.24322) · [Code](https://github.com/yuntaoshou/Awesome-Emotion-Reasoning) | Yuntao Shou, Tao Meng, Wei Ai, Keqin Li | [DOI: 10.48550/arXiv.2509.24322](https://doi.org/10.48550/arXiv.2509.24322) · arXiv: 2509.24322 | 全面梳理 LLM/MLLM 用于多模态情感识别与推理（MER&R）的参数冻结/微调分类、多智能体造数管线与基准对比 |
| IJCAI 2026 Survey Track, pp. 8088–8096 | [Multimodal Emotion Recognition with Large Language Models](https://doi.org/10.24963/ijcai.2026/897) · [Proceedings](https://ijcai.org/proceedings/2026/897) | Hongrui Zhang, Daiqing Wu, Yangyang Li, Kuien Liu, Yuhui Wang, Yu Zhou, Sicheng Zhao | [DOI: 10.24963/ijcai.2026/897](https://doi.org/10.24963/ijcai.2026/897) | 建立 MER-with-LLMs 三分支分类树，系统归档情感解释/幻觉与主观情感推理（含 MulCoT-RD、Facial-R1、AffectGPT-R1、EmoCaliber 等） |
| IEEE Transactions on Pattern Analysis and Machine Intelligence 48(5), pp. 5672–5691 · 2026-05 | [Advances in Multimodal Adaptation and Generalization: From Traditional Approaches to Foundation Models](https://doi.org/10.1109/TPAMI.2026.3651319) · [Code](https://github.com/donghao51/awesome-multimodal-adaptation) | Hao Dong, Moru Liu, Kaiyang Zhou, Eleni Chatzi, Juho Kannala, Cyrill Stachniss, Olga Fink | [DOI: 10.1109/TPAMI.2026.3651319](https://doi.org/10.1109/TPAMI.2026.3651319) | 梳理从传统方法到基础模型的多模态适应与泛化进展，为 MSA 的 TTA/OOD 研究提供上位视角 |
| arXiv preprint · 2026-11-30 | [Toward Multimodal Emotion Recognition and Generation with Large Language Models](https://doi.org/10.48550/arXiv.2611.40573) | Daiqing Wu, Hongrui Zhang, Yuman Wang, Siyuan Liu, Hangshek Lau, Shuo Lu, Guiguang Ding, Björn Schuller, Sicheng Zhao | [DOI: 10.48550/arXiv.2611.40573](https://doi.org/10.48550/arXiv.2611.40573) · arXiv: 2611.40573 | 沿 MER-with-LLMs 术语体系联合探讨多模态情感理解与情感生成（MEG）框架 |
| ACM Computing Surveys 55(13s), pp. 1–38 · 2023 | [Multimodal Sentiment Analysis: A Survey of Methods, Trends, and Challenges](https://doi.org/10.1145/3586075) | Ringki Das, Thoudam Doren Singh | [DOI: 10.1145/3586075](https://doi.org/10.1145/3586075) | 梳理 MSA 从单模态到多模态融合的方法演进、趋势与挑战 |
| IEEE Access 12, pp. 12039–12052 · 2024 | [A Survey on Multimodal Aspect-Based Sentiment Analysis](https://doi.org/10.1109/ACCESS.2024.3354844) | Hua Zhao, Manyu Yang, Xueyang Bai, Han Liu | [DOI: 10.1109/ACCESS.2024.3354844](https://doi.org/10.1109/ACCESS.2024.3354844) | 专门综述图文多模态方面级情感分析（MABSA）任务的锚点综述线索 |
| Intelligent Systems with Applications 30, article 200642 · 2026-05 | [State-of-the-art Multimodal Emotion Recognition: A comprehensive survey and taxonomy](https://doi.org/10.1016/j.iswa.2026.200642) | Adnan Yazıcı, Tayfun Küçükyılmaz, Tansel Dökeroğlu, Aidana Sharipbay, Min-Ho Lee, Benjamin Tyler | [DOI: 10.1016/j.iswa.2026.200642](https://doi.org/10.1016/j.iswa.2026.200642) | 汇总 MER 分类法与多模态情感特征融合路线 |
| Neurocomputing 561, article 126866 · 2023-12 | [A review of multimodal emotion recognition from datasets, preprocessing, features, and fusion methods](https://doi.org/10.1016/j.neucom.2023.126866) | Bei Pan, Kaoru Hirota, Zhiyang Jia, Yaping Dai | [DOI: 10.1016/j.neucom.2023.126866](https://doi.org/10.1016/j.neucom.2023.126866) | 从数据集、预处理、特征提取到融合方法回顾 MER 基础管线 |

## Curated Paper Lists

All 107 verified records appear below. Paper pages under [`docs/by-category/`](docs/by-category/) expose the same records with wider contribution and caveat text. Primary categories are mutually exclusive; secondary categories are cross-links.

<details>
<summary><strong>C1 · Classic Pre-LLM Bridge Baselines (25)</strong></summary>

Tensor fusion, cross-modal attention, self-supervised unimodal auxiliaries, and Chinese video-audio-text baselines. [Open the full category page](docs/by-category/C1-classic-bridge.md).

| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |
| --- | --- | --- | --- | --- | --- |
| 2017 | [Tensor Fusion Network for Multimodal Sentiment Analysis](https://doi.org/10.18653/v1/d17-1115)<br>[Paper](https://doi.org/10.18653/v1/d17-1115) · [Code](https://github.com/thuiar/MMSA) | EMNLP 2017 | Classic-Bridge | Not reported | Classic tensor fusion baseline for multimodal sentiment analysis, widely integrated in thuiar/MMSA.<br><sub><strong>Caveat:</strong> Code URL points to unified MMSA re-implementation; original repo URL and exact alignment setting not printed in excerpts.</sub> |
| 2018 | [Efficient Low-rank Multimodal Fusion With Modality-Specific Factors](https://doi.org/10.18653/v1/p18-1209)<br>[Paper](https://doi.org/10.18653/v1/p18-1209) · [Code](https://github.com/thuiar/MMSA) | ACL 2018 | Classic-Bridge | Not reported | Replaces high-cost tensor fusion with efficient low-rank modality-specific factor decomposition.<br><sub><strong>Caveat:</strong> Authors list, original URL, and alignment setting not explicitly printed in retrieved source excerpts.</sub> |
| 2018 | [Memory Fusion Network for Multi-view Sequential Learning](https://doi.org/10.1609/aaai.v32i1.12021)<br>[Paper](https://doi.org/10.1609/aaai.v32i1.12021) · [Code](https://github.com/thuiar/MMSA) | AAAI 2018 | Classic-Bridge | Not reported | Classic multi-view sequential learning baseline integrated into thuiar/MMSA for multimodal sentiment analysis.<br><sub><strong>Caveat:</strong> Authors list, original URL, and alignment setting not verified; datasets reflect MMSA/benchmark comparisons.</sub> |
| 2018 | [Multimodal Language Analysis in the Wild: CMU-MOSEI Dataset and Interpretable Dynamic Fusion Graph](https://doi.org/10.18653/v1/p18-1208)<br>[Paper](https://doi.org/10.18653/v1/p18-1208) · [Code](https://github.com/thuiar/MMSA) | ACL 2018 | Classic-Bridge | Not reported | Introduces the 22,856-utterance CMU-MOSEI corpus (1,000 speakers, 250 topics) and the Graph-MFN dynamic fusion graph baseline.<br><sub><strong>Caveat:</strong> Original CMU-Multimodal-SDK used GloVe whereas MMSA swapped in BERT text features.</sub> |
| 2019 | [Multimodal Transformer for Unaligned Multimodal Language Sequences](https://doi.org/10.18653/v1/p19-1656)<br>[Paper](https://doi.org/10.18653/v1/p19-1656) · [Code](https://github.com/thuiar/MMSA) | ACL 2019 | Classic-Bridge | Not reported | Uses cross-modal attention transformers to model unaligned tri-modal language sequences.<br><sub><strong>Caveat:</strong> MMSA implements MulT without CTC; reported MOSI Acc-2 varies across citing papers (79.51/80.47 vs 83.0).</sub> |
| 2020 | [MISA: Modality-Invariant and -Specific Representations for Multimodal Sentiment Analysis](https://arxiv.org/abs/2005.03545)<br>[arXiv](https://arxiv.org/abs/2005.03545) | ACM MM 2020 | Classic-Bridge | BERT | Disentangles multimodal inputs into modality-invariant and modality-specific subspaces prior to fusion.<br><sub><strong>Caveat:</strong> Foundational pre-LLM baseline; exact original repo URL not captured in excerpt.</sub> |
| 2021 | [Improving Multimodal Fusion with Hierarchical Mutual Information Maximization for Multimodal Sentiment Analysis](https://doi.org/10.18653/v1/2021.emnlp-main.723)<br>[Paper](https://doi.org/10.18653/v1/2021.emnlp-main.723) · [Code](https://github.com/thuiar/MMSA) | EMNLP 2021 | Classic-Bridge | Not reported | Improves multimodal representation learning via hierarchical mutual information maximization.<br><sub><strong>Caveat:</strong> Backbone text encoder, alignment setting, and exact benchmark protocol still require direct paper-table review.</sub> |
| 2021 | [Learning Modality-Specific Representations with Self-Supervised Multi-Task Learning for Multimodal Sentiment Analysis](https://doi.org/10.1609/aaai.v35i12.17289)<br>[Paper](https://doi.org/10.1609/aaai.v35i12.17289) · [Code](https://github.com/thuiar/Self-MM) | AAAI 2021 (35(12): 10790-10797) | Classic-Bridge | BERT | Jointly trains a multimodal task with unimodal pseudo-label subtasks to learn inter-modal consistency and differences.<br><sub><strong>Caveat:</strong> MMSA uses BERT text features for MOSI/MOSEI; exact alignment setting not stated in retrieved excerpts.</sub> |
| 2022 | [CubeMLP: An MLP-based model for multimodal sentiment analysis and depression estimation](https://doi.org/10.1145/3503161.3548025)<br>[Paper](https://doi.org/10.1145/3503161.3548025) | ACM MM 2022 | Classic-Bridge | Not reported | Mixes multimodal features across three axes using lightweight MLP units.<br><sub><strong>Caveat:</strong> Venue, paper URL, and code URL not printed in retrieved excerpts.</sub> |
| 2022 | [Make Acoustic and Visual Cues Matter: CH-SIMS v2.0 Dataset and AV-Mixup Consistent Module](https://doi.org/10.1145/3536221.3556630)<br>[Paper](https://doi.org/10.1145/3536221.3556630) | ACM ICMI 2022 (pp. 247-258) | Classic-Bridge | BERT-Chinese | Releases CH-SIMS v2.0 (4,403 labeled + 10,161 unlabeled clips) and AV-MC to emphasize acoustic-visual cues.<br><sub><strong>Caveat:</strong> One ACL 2025 citing paper erroneously reports 2,121 clips (confusing added clips with total).</sub> |
| 2022 | [UniMSE: Towards Unified Multimodal Sentiment Analysis and Emotion Recognition](https://doi.org/10.18653/v1/2022.emnlp-main.534)<br>[arXiv](https://arxiv.org/abs/2211.11256) | EMNLP 2022 | Classic-Bridge | Not reported | Unifies multimodal sentiment analysis and emotion recognition tasks under a single modeling framework.<br><sub><strong>Caveat:</strong> Crossref and ACL Anthology confirm the exact title, full author list, and EMNLP 2022 publication. Dataset and backbone fields still require direct paper reading.</sub> |
| 2023 | [ConFEDE: Contrastive Feature Decomposition for Multimodal Sentiment Analysis](https://doi.org/10.18653/v1/2023.acl-long.421)<br>[Paper](https://doi.org/10.18653/v1/2023.acl-long.421) | ACL 2023 | Classic-Bridge | Not reported | Decomposes modality features into similar and dissimilar components with contrastive learning for MSA.<br><sub><strong>Caveat:</strong> Venue, paper URL, backbone, and exact datasets list not verified in retrieved excerpts.</sub> |
| 2023 | [Cross-modal Enhancement Network for Multimodal Sentiment Analysis](https://doi.org/10.1109/TMM.2022.3183830)<br>[Paper](https://doi.org/10.1109/TMM.2022.3183830) · [Code](https://github.com/Say2L/CENet) | IEEE Transactions on Multimedia | Classic-Bridge | Not reported | MSA model integrated into thuiar/MMSA as a reference pre-LLM baseline.<br><sub><strong>Caveat:</strong> The official CENet repository cites DOI 10.1109/TMM.2022.3183830 and confirms the full title and author list.</sub> |
| 2023 | [Efficient Multimodal Transformer with Dual-Level Feature Restoration for Robust Multimodal Sentiment Analysis](https://ieeexplore.ieee.org/document/10122560)<br>[arXiv](https://arxiv.org/abs/2208.07589) · [Code](https://github.com/sunlicai/EMT-DLFR) | IEEE Transactions on Affective Computing · 2023 | Classic-Bridge | Not reported | Applies Siamese representation learning to align complete and incomplete multimodal semantics.<br><sub><strong>Caveat:</strong> Official code repository and IEEE/arXiv records confirm the title and authors. Benchmark protocols remain tied to the individual source tables.</sub> |
| 2023 | [Learning Language-guided Adaptive Hyper-modality Representation for Multimodal Sentiment Analysis](https://doi.org/10.18653/v1/2023.emnlp-main.49)<br>[Paper](https://doi.org/10.18653/v1/2023.emnlp-main.49) | EMNLP 2023 | Classic-Bridge | BERT | Uses multi-scale language features via Adaptive Hyper-modality Learning (AHL) to filter conflicting non-verbal cues.<br><sub><strong>Caveat:</strong> ACL Anthology and Crossref verify the title, authors, venue, and DOI; protocol labels still follow the cited benchmark table.</sub> |
| 2023 | [TETFN: A text enhanced transformer fusion network for multimodal sentiment analysis](https://doi.org/10.1016/j.patcog.2022.109259)<br>[Paper](https://doi.org/10.1016/j.patcog.2022.109259) · [Code](https://github.com/thuiar/MMSA) | Pattern Recognition | Classic-Bridge | Not reported | Learns unified representations via text-enhanced cross-modal transformer mapping.<br><sub><strong>Caveat:</strong> Code URL points to the shared thuiar/MMSA integration rather than a dedicated project repository.</sub> |
| 2024 | [TMBL: Transformer-based multimodal binding learning model for multimodal sentiment analysis](https://doi.org/10.1016/j.knosys.2023.111346)<br>[Paper](https://doi.org/10.1016/j.knosys.2023.111346) | Knowledge-Based Systems | Classic-Bridge | Not reported | Applies dual and triple binding mechanisms to learn modality-specific and modality-invariant features.<br><sub><strong>Caveat:</strong> Venue and exact baseline table not visible in excerpt.</sub> |
| 2025 | [Hierarchical Text-Guided Refinement Network for Multimodal Sentiment Analysis](https://www.mdpi.com/1099-4300/27/8/834)<br>[Paper](https://www.mdpi.com/1099-4300/27/8/834) | Entropy 2025 (27(8): 834) | Classic-Bridge | Not reported | Uses text-guided progressive alignment (TAL) and shuffle tokens, reporting 86.3% / 86.7% / 80.3% Acc-2.<br><sub><strong>Caveat:</strong> Primary MDPI metadata confirms the exact title and full author list; the Has-0/Non-0 protocol remains unspecified in the audited source.</sub> |
| 2025 | [KD-MSA: A Multimodal Implicit Sentiment Analysis Approach Based on KAN and Asymmetric Contribution-Aware Dynamic Fusion](https://www.mdpi.com/2073-8994/17/9/1401)<br>[Paper](https://www.mdpi.com/2073-8994/17/9/1401) | Symmetry 2025 (17(9): 1401) | Classic-Bridge | Not reported | Reports 85.89% F1 and 0.5299 MAE on CMU-MOSEI across English and Chinese MSA benchmarks.<br><sub><strong>Caveat:</strong> Primary MDPI metadata confirms the exact title and full author list; alignment and F1 definitions still require direct table review.</sub> |
| 2025 | [MPID: A Modality-Preserving and Interaction-Driven Fusion Network for Multimodal Sentiment Analysis](https://aclanthology.org/2025.coling-main.291.pdf)<br>[Paper](https://aclanthology.org/2025.coling-main.291.pdf) | COLING 2025 (pp. 4313-4322) | Classic-Bridge | Not reported | Balances modality preservation and interaction-driven fusion across MOSI, MOSEI, and CH-SIMS.<br><sub><strong>Caveat:</strong> ACL Anthology metadata confirms the exact title and full author list; full table headers and protocol details still require direct paper review.</sub> |
| 2025 | [MSAmba: Exploring Multimodal Sentiment Analysis with State Space Models](https://doi.org/10.1609/aaai.v39i2.32120)<br>[Paper](https://doi.org/10.1609/aaai.v39i2.32120) | AAAI 2025 | Classic-Bridge | Not reported | Replaces heavy cross-attention Transformers with Mamba state-space blocks, cutting parameters roughly in half vs ALMT.<br><sub><strong>Caveat:</strong> Crossref and AAAI OJS verify the title, authors, venue, and DOI. Non-LLM SSM baseline; protocol details remain tied to the source table.</sub> |
| 2026 | [Label-Aware Entropic Distributional Contrastive Alignment for Multimodal Sentiment Analysis](https://www.mdpi.com/1099-4300/28/10/1062)<br>[Paper](https://www.mdpi.com/1099-4300/28/10/1062) | Entropy 2026 (28(10): 1062) | Classic-Bridge | Not reported | Applies shared-private decoupling with label-aware optimal transport contrastive alignment (0.708 MAE on MOSI).<br><sub><strong>Caveat:</strong> Primary MDPI metadata confirms the exact title and full author list; protocol and metric definitions still require direct table review.</sub> |
| 2026 | [Multimodal sentiment analysis based on dual perspective modeling](https://doi.org/10.1007/s00530-026-02213-0)<br>[Paper](https://doi.org/10.1007/s00530-026-02213-0) | Multimedia Systems 32:154 (Mar 2026) | Classic-Bridge | Not reported | Combines global and sparse-MoE local features via gated selection; DOI 10.1007/s00530-026-02213-0.<br><sub><strong>Caveat:</strong> Exact benchmark scores and code URL not visible in excerpt.</sub> |
| 2026 | [Semantic Purification and Time-Causal Stabilization With Energy-Inspired Arbitration for Multimodal Sentiment Analysis](https://www.computer.org/csdl/journal/ta/5555/01/11662382/2j8uBwHbMf6)<br>[Paper](https://www.computer.org/csdl/journal/ta/5555/01/11662382/2j8uBwHbMf6) | IEEE TAFFC (Early Access) | Classic-Bridge | Not reported | Reports 90.85% Acc-2 on CMU-MOSI and 83.00% Acc-2 on CH-SIMS in cross-lingual experiments.<br><sub><strong>Caveat:</strong> Primary IEEE metadata confirms the exact title and full author list; feature details and the Has-0/Non-0 protocol remain unverified in the audited preview.</sub> |
| 2027 | [HCG-MoE: A Harsanyi Coalition Game Framework for Multimodal Sentiment Analysis](https://arxiv.org/abs/2612.29280)<br>[arXiv](https://arxiv.org/abs/2612.29280) · [Code](https://github.com/lz0513/HCG-MoE) | AAAI 2027 | Classic-Bridge | BERT-base-uncased / BERT-base-Chinese | Reaches 0.687 MAE / 49.91 Acc-7 (MOSI) and 0.520 MAE / 54.54 Acc-7 (MOSEI) under unaligned MMSA protocol.<br><sub><strong>Caveat:</strong> Accepted at AAAI 2027; the arXiv preprint is dated 2026. Non-LLM MoE baseline.</sub> |

</details>

<details open>
<summary><strong>C2 · Prompting, In-Context Learning, Zero-Shot & Few-Shot (6)</strong></summary>

LLM/MLLM prompting and few-shot work that uses language priors without a full end-to-end multimodal finetune. [Open the full category page](docs/by-category/C2-prompting-few-shot.md).

| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |
| --- | --- | --- | --- | --- | --- |
| 2025 | [A Novel MLLMs-Based Two-Stage Model for Zero-Shot Multimodal Sentiment Analysis](https://doi.org/10.1007/978-981-96-0119-6_41)<br>[Paper](https://doi.org/10.1007/978-981-96-0119-6_41) | PRICAI 2024 (LNCS) | Prompting/ICL | Not reported | Decomposes zero-shot MSA into a two-stage MLLM inference pipeline.<br><sub><strong>Caveat:</strong> Verified via author OpenReview profile; paper PDF and metrics not fetched.</sub> |
| 2025 | [An empirical study on configuring in-context learning demonstrations for unleashing MLLMs' sentimental perception capability](https://arxiv.org/abs/2505.16193)<br>[arXiv](https://arxiv.org/abs/2505.16193) | ICML 2025 | Prompting/ICL | Not reported | Empirically studies how ICL demonstration configuration impacts MLLMs' sentimental perception capability.<br><sub><strong>Caveat:</strong> Cited via IJCAI 2026 survey; direct paper URL and exact benchmark scores not fetched.</sub> |
| 2025 | [Uncertainty-Aware Collaborative System of Large and Small Models for Multimodal Sentiment Analysis](https://arxiv.org/abs/2509.04459)<br>[arXiv](https://arxiv.org/abs/2509.04459) | arXiv | Prompting/ICL | Not reported | Routes samples via uncertainty estimates between a fast small multimodal model and an MLLM cascade.<br><sub><strong>Caveat:</strong> Benchmark protocol and exact table settings require direct full-text review.</sub> |
| 2026 | [Customizing visual emotion evaluation for mllms: An open-vocabulary, multifaceted, and scalable approach](https://arxiv.org/abs/2509.21950)<br>[arXiv](https://arxiv.org/abs/2509.21950) | ICLR 2026 | Analysis/Benchmark | Not reported | Builds an open-vocabulary, multifaceted, scalable visual emotion evaluation protocol for MLLMs.<br><sub><strong>Caveat:</strong> Cited via IJCAI 2026 survey; adjacent visual emotion task (not speech-video-text MSA).</sub> |
| 2026 | [FMSA: Few-Shot Multimodal Sentiment Analysis for Social Media via Integrated Prompt Learning and Vision-Language Models](https://doi.org/10.1109/TAFFC.2026.3681216)<br>[Paper](https://doi.org/10.1109/TAFFC.2026.3681216) | IEEE TAFFC 2026 | Prompting/ICL | Not reported | Combines distribution-consistent sampling with frozen VLM prompt learning for 1% few-shot social media MSA.<br><sub><strong>Caveat:</strong> Crossref verifies the title, authors, venue, and DOI. Few-shot protocol details remain tied to the paper table.</sub> |
| 2026 | [MAF: Multimodal Adaptive Few-shot Prompting for Sentiment Analysis with MLLMs](https://arxiv.org/abs/2606.15694)<br>[arXiv](https://arxiv.org/abs/2606.15694) | arXiv | Prompting/ICL | Not reported | Dynamically retrieves query-relevant demonstrations to elicit context-sensitive sentiment reasoning from MLLMs.<br><sub><strong>Caveat:</strong> Specific datasets, MLLM backbones, and numerical scores not visible in retrieved excerpt.</sub> |

</details>

<details open>
<summary><strong>C3 · Frozen-LLM Adapters, Plugins & PEFT/LoRA (8)</strong></summary>

Frozen backbones, lightweight adapters, pseudo-tokens, prototype prompts, and parameter-efficient multimodal integration. [Open the full category page](docs/by-category/C3-frozen-llm-adapters.md).

| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |
| --- | --- | --- | --- | --- | --- |
| 2025 | [A Wander Through the Multimodal Landscape: Efficient Transfer Learning via Low-rank Sequence Multimodal Adapter](https://doi.org/10.1609/aaai.v39i16.33868)<br>[Paper](https://doi.org/10.1609/aaai.v39i16.33868) | AAAI 2025 | PEFT/LoRA | Not reported | Introduces a low-rank sequence multimodal adapter for parameter-efficient multimodal transfer learning.<br><sub><strong>Caveat:</strong> Verified via OpenReview author profile; exact benchmark scope beyond general multimodal transfer needs checking.</sub> |
| 2025 | [MSE-Adapter: A Lightweight Plugin Endowing LLMs with the Capability to Perform Multimodal Sentiment Analysis and Emotion Recognition](https://ojs.aaai.org/index.php/AAAI/article/view/34755/36910)<br>[arXiv](https://arxiv.org/abs/2502.12478) · [Code](https://github.com/AZYoung233/MSE-Adapter) | AAAI 2025 (39(24): 25642-25650) | Frozen-LLM+Adapter | Qwen-1.8B / ChatGLM3-6B-base / LLaMA2-7B | Adds a lightweight text-guided adapter mapping visual and acoustic cues into emotion-aware pseudo-tokens for frozen LLMs.<br><sub><strong>Caveat:</strong> CORRECTION vs Pass 1: original AAAI 2025 paper evaluates on MOSEI/MELD/SIMS-V2/CHERMA (~2.6M-2.8M trainable params; TGM + MSF + 2 sLSTMs + projector), NOT MOSI/CH-SIMS v1.</sub> |
| 2026 | [Beyond Generative Decoding: Discriminative Hidden-State Readout from a Native Omni-Modal LLM for Multimodal Sentiment Analysis](https://arxiv.org/abs/2606.05713)<br>[arXiv](https://arxiv.org/abs/2606.05713) | arXiv | Full-FT MLLM | Native Omni-Modal LLM | Replaces generative decoding with discriminative hidden-state readout on a native omni-modal LLM for MSA.<br><sub><strong>Caveat:</strong> Authors, exact omni backbone name, and benchmark numbers not visible in title-only abstract excerpt.</sub> |
| 2026 | [MEERA: Multimodal experts for evidence routing and sparse LLM adaptation in sentiment analysis](https://doi.org/10.1016/j.patcog.2026.113922)<br>[Paper](https://doi.org/10.1016/j.patcog.2026.113922) | Pattern Recognition | PEFT/LoRA | Not reported | Applies multimodal evidence routing with sparse expert LLM adaptation for sentiment analysis.<br><sub><strong>Caveat:</strong> Referenced in secondary citations (May 2026); authors, venue, and URL require Pass 2 lookup.</sub> |
| 2026 | [Multi-Granularity Sentiment Integration for LLM-Based Multimodal Sentiment Analysis](https://arxiv.org/abs/2608.16201)<br>[arXiv](https://arxiv.org/abs/2608.16201) | NLPCC 2026 (Accepted) / arXiv | Frozen-LLM+Adapter | Frozen LLM (d=4096) | Uses 3-scale temporal encoders, text-guided alignment, non-neutral supervision, and adaptive calibration to emit LLM pseudo-tokens.<br><sub><strong>Caveat:</strong> Evaluates 4 benchmarks (4th benchmark name truncated in excerpt); uses legacy-dimension audio/visual features (74/35); code marked 'Request Code'.</sub> |
| 2026 | [MVFA: A Multi-View Text-Guided Multimodal Fusion LLM Adapter for Sentiment Analysis and Emotion Recognition](https://arxiv.org/abs/2609.06188)<br>[arXiv](https://arxiv.org/abs/2609.06188) | arXiv | Frozen-LLM+Adapter | Frozen LLM | Constructs complementary text views to guide cross-modal interaction and compresses features via ENQF into a frozen LLM.<br><sub><strong>Caveat:</strong> Authors list and exact backbone LLM name omitted in the retrieved HTML excerpt. The previously listed GitHub URL returned 404 during the Dec 21, 2026 link audit, so no code link is asserted.</sub> |
| 2026 | [Prototype-as-Prompt: Multimodal Sentiment Prototypes Endowing Large Language Models the Capability to Perform Multimodal Sentiment Analysis](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhao_Prototype-as-Prompt_Multimodal_Sentiment_Prototypes_Endowing_Large_Language_Models_the_Capability_CVPR_2026_paper.pdf)<br>[Paper](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhao_Prototype-as-Prompt_Multimodal_Sentiment_Prototypes_Endowing_Large_Language_Models_the_Capability_CVPR_2026_paper.pdf) | CVPR 2026 (Highlight) | Frozen-LLM+Adapter | Not reported | Encodes multimodal sentiment prototypes as prompts to endow LLMs with multimodal sentiment analysis capability.<br><sub><strong>Caveat:</strong> The direct CVF Open Access PDF is verified; backbone details and benchmark tables still require direct paper review.</sub> |
| 2026 | [Semantic-Aligned Structural Abstraction for Multimodal Sentiment Analysis](https://arxiv.org/abs/2607.27790)<br>[arXiv](https://arxiv.org/abs/2607.27790) · [Code](https://github.com/especiallyW/SentiLLM) | ACM MM 2026 (Accepted) / arXiv | Frozen-LLM+Adapter | Qwen2.5-1.5B | Combines contextual temporal encoding and dual-stream salience-context calibration to translate features into Qwen2.5-1.5B.<br><sub><strong>Caveat:</strong> The Has-0/Non-0 Acc-2 boundary remains unspecified in the accessible record.</sub> |

</details>

<details open>
<summary><strong>C4 · End-to-End Fine-Tuned MLLMs & Omni-Modal Models (12)</strong></summary>

Native multimodal models finetuned for sentiment/emotion, including audio-video-text and omni-modal systems. [Open the full category page](docs/by-category/C4-end-to-end-mllm.md).

| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |
| --- | --- | --- | --- | --- | --- |
| 2024 | [Emotion-LLaMA: Multimodal Emotion Recognition and Reasoning with Instruction Tuning](https://arxiv.org/abs/2406.11161)<br>[arXiv](https://arxiv.org/abs/2406.11161) · [Code](https://github.com/ZebangCheng/Emotion-LLaMA) | NeurIPS 2024 / arXiv | Full-FT MLLM | Modified LLaMA | Releases MERR (28,618 coarse / 4,487 fine-grained) and unifies audio-visual-text emotion reasoning via instruction tuning.<br><sub><strong>Caveat:</strong> Verified via 2406.11161v2 PDF mirror; targets ERC/MER & explanation rather than MOSI/MOSEI continuous intensity regression.</sub> |
| 2024 | [Secap: Speech emotion captioning with large language model](https://doi.org/10.1609/aaai.v38i17.29902)<br>[Paper](https://doi.org/10.1609/aaai.v38i17.29902) | AAAI 2024 | Full-FT MLLM | Not reported | Generates natural-language speech emotion captions with a large language model.<br><sub><strong>Caveat:</strong> Adjacent speech-only emotion captioning; cited via IJCAI 2026 survey & Awesome-Emotion-Reasoning.</sub> |
| 2025 | [AffectGPT: A New Dataset, Model, and Benchmark for Emotion Understanding with Multimodal Large Language Models](https://proceedings.mlr.press/v267/lian25a.html)<br>[Paper](https://proceedings.mlr.press/v267/lian25a.html) · [Code](https://github.com/zeroQiaoba/AffectGPT) | ICML 2025 (Oral) | Full-FT MLLM | Not reported | Uses multimodal generators to capture nuanced, compositional affective states beyond closed-label classifiers.<br><sub><strong>Caveat:</strong> Apache 2.0, non-commercial research preview; repo also hosts EMER, OV-MER, EmoPrefer (ICLR 2026), and AffectGPT-RL (NeurIPS 2026).</sub> |
| 2025 | [FEALLM: Advancing Facial Emotion Analysis in Multimodal Large Language Models with Emotional Synergy and Reasoning](https://doi.org/10.1145/3746027.3755352)<br>[Paper](https://doi.org/10.1145/3746027.3755352) | ACM MM 2025 | Full-FT MLLM | Not reported | Advances MLLM facial emotion analysis with emotional synergy and reasoning.<br><sub><strong>Caveat:</strong> Primary ACM/DOI metadata confirms the exact title, full author list, venue, and paper URL; a paper-specific code release is not asserted.</sub> |
| 2025 | [From Subtle Hints to Grand Expressions: Mastering Fine-grained Emotions with Dynamic Multimodal Analysis](https://doi.org/10.1145/3746027.3754762)<br>[Paper](https://doi.org/10.1145/3746027.3754762) | ACM MM 2025 | Full-FT MLLM | Not reported | Uses action-unit-aware dynamic multimodal encoding for fine-grained emotion understanding.<br><sub><strong>Caveat:</strong> Listed via Awesome-MERG-with-LLMs; full title, authors, and URL need Pass 2 lookup.</sub> |
| 2025 | [Omni-Emotion: Extending Video MLLM with Detailed Face and Audio Modeling for Multimodal Emotion Analysis](https://arxiv.org/abs/2501.09502)<br>[arXiv](https://arxiv.org/abs/2501.09502) | arXiv | Full-FT MLLM | Video MLLM | Extends video MLLMs with detailed facial and acoustic modeling for multimodal emotion analysis.<br><sub><strong>Caveat:</strong> Full title, authors, year, and URL not retrieved.</sub> |
| 2026 | [A Graph-Enhanced MLLM for Hierarchical Multimodal Emotion Understanding and Support in Conversations](https://doi.org/10.1145/3805712.3809910)<br>[Paper](https://doi.org/10.1145/3805712.3809910) | SIGIR 2026 | Full-FT MLLM | Not reported | Enhances an MLLM with hierarchical graphs for conversational emotion understanding and support.<br><sub><strong>Caveat:</strong> Adjacent conversational ERC/ESC; authors/URL pending.</sub> |
| 2026 | [Do We Really Need Multimodal Emotion Language Models Larger Than 1B Parameters?](https://arxiv.org/abs/2607.12787)<br>[arXiv](https://arxiv.org/abs/2607.12787) | arXiv | Reasoning/CoT/RL | Qwen3-0.6B (from 8B teacher) | Distills an 8B teacher into Qwen3-0.6B using Sliced Wasserstein Distance and composite-reward GRPO across 9 benchmarks.<br><sub><strong>Caveat:</strong> Per-dataset scores and the benchmark protocol require direct paper-table review.</sub> |
| 2026 | [EmoOmni: Bridging Emotional Understanding and Expression in Omni-Modal LLMs](https://arxiv.org/abs/2602.21900)<br>[arXiv](https://arxiv.org/abs/2602.21900) | arXiv | Full-FT MLLM | Omni-Modal LLM | Bridges emotional understanding and expressive generation in omni-modal LLMs.<br><sub><strong>Caveat:</strong> arXiv ID, authors, and URL not printed in awesome list.</sub> |
| 2026 | [Emotion-LLaMAv2 and MMEVerse: A New Framework and Benchmark for Multimodal Emotion Understanding](https://arxiv.org/abs/2601.16449)<br>[arXiv](https://arxiv.org/abs/2601.16449) · [Code](https://github.com/ooochen-30/Emotion-LLaMA-v2) | arXiv | Full-FT MLLM | Not reported | Introduces MMEVerse consolidating 12 emotion datasets and a Perception-to-Cognition training framework.<br><sub><strong>Caveat:</strong> The LLM backbone and per-benchmark evaluation protocol require direct full-text review.</sub> |
| 2026 | [Nano-EmoX: Unifying Multimodal Emotional Intelligence from Perception to Empathy](https://arxiv.org/html/2603.02123)<br>[arXiv](https://arxiv.org/abs/2603.02123) · [Code](https://github.com/waHAHJIAHAO/Nano-EmoX) | CVPR 2026 | Full-FT MLLM | Not reported | Applies staged alignment, fusion, and multitask adaptation for unified emotion, intent, and empathic interaction.<br><sub><strong>Caveat:</strong> Dataset-level metrics and protocol details require direct paper-table review.</sub> |
| 2026 | [OneEmo: A Unified Multimodal Reasoning Model for Emotion Perception, Understanding, and Interaction](https://arxiv.org/abs/2608.06013)<br>[arXiv](https://arxiv.org/abs/2608.06013) · [Code](https://github.com/waHAHJIAHAO/OneEmo) | arXiv (Aug 2026) | Reasoning/CoT/RL | Not reported | Unifies sentiment, basic/OV emotion, sarcasm, humor, and empathetic dialogue via Emo-Chord GRPO training.<br><sub><strong>Caveat:</strong> The base model and evaluation protocol require direct paper-table review.</sub> |

</details>

<details open>
<summary><strong>C5 · Reasoning, CoT, Distillation, Explanation & RL (16)</strong></summary>

Structured reasoning, chain-of-thought distillation, explanation evaluation, and reinforcement-learning methods. [Open the full category page](docs/by-category/C5-reasoning-rl.md).

| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |
| --- | --- | --- | --- | --- | --- |
| 2025 | [Affective-CoT: Decomposing Multimodal Emotion Reasoning through a Hierarchical Cognitive Workflow](https://doi.org/10.1145/3746027.3762009)<br>[Paper](https://doi.org/10.1145/3746027.3762009) | ACM MM 2025 | Reasoning/CoT/RL | Not reported | Decomposes multimodal emotion reasoning via a hierarchical cognitive CoT workflow.<br><sub><strong>Caveat:</strong> Primary ACM/DOI metadata confirms the exact title, full author list, venue, and paper URL; a paper-specific code release is not asserted.</sub> |
| 2025 | [Agent-MER: A Cognitive Agent with Hierarchical Deliberation for Open-Vocabulary Multimodal Emotion Recognition](https://doi.org/10.1145/3746027.3762011)<br>[Paper](https://doi.org/10.1145/3746027.3762011) | ACM MM 2025 | Reasoning/CoT/RL | Not reported | Uses a hierarchical-deliberation cognitive agent for open-vocabulary multimodal emotion recognition.<br><sub><strong>Caveat:</strong> Open-vocabulary MER (adjacent to MSA); exact URLs not printed.</sub> |
| 2025 | [Flexible Thinking for Multimodal Emotional Support Conversation via Reinforcement Learning](https://doi.org/10.18653/v1/2025.findings-emnlp.70)<br>[Paper](https://doi.org/10.18653/v1/2025.findings-emnlp.70) | Findings of EMNLP 2025 | Reasoning/CoT/RL | Not reported | Applies RL for flexible thinking in multimodal emotional support conversations.<br><sub><strong>Caveat:</strong> Adjacent MESC dialogue task; exact URLs pending.</sub> |
| 2025 | [MERMAID: Multi-perspective Self-reflective Agents with Generative Augmentation for Emotion Recognition](https://doi.org/10.18653/v1/2025.emnlp-main.1252)<br>[Paper](https://doi.org/10.18653/v1/2025.emnlp-main.1252) | EMNLP 2025 | Reasoning/CoT/RL | Not reported | Combines multi-perspective self-reflective agents with generative augmentation for emotion recognition.<br><sub><strong>Caveat:</strong> Listed in Awesome-Affective-Intelligence-in-MLLMs; URLs/authors pending.</sub> |
| 2026 | [Alignment Is Not Usefulness: Aspect-Centered Evidence Reasoning for Multimodal Aspect-Based Sentiment Analysis](https://arxiv.org/abs/2612.00684)<br>[arXiv](https://arxiv.org/abs/2612.00684) | arXiv | Reasoning/CoT/RL | RoBERTa-base text encoder with GPT-5.5 as an offline evidence teacher | ACER learns to select evidence for each aspect. It reports 74.6 micro-F1 on Twitter-2015 and 75.4 on Twitter-2017 for end-to-end aspect and sentiment prediction.<br><sub><strong>Caveat:</strong> Table 1 reports ACER over three seeds. Table 2 uses direct zero-shot prompting for the general-purpose models. MASC supplies gold aspects and uses a separate scoring protocol.</sub> |
| 2026 | [AffectAgent: Collaborative Multi-Agent Reasoning for Retrieval-Augmented Multimodal Emotion Recognition](https://arxiv.org/abs/2604.12735)<br>[arXiv](https://arxiv.org/abs/2604.12735) · [Code](https://github.com/Wz1h1NG1/AffectAgent) | ACM MM 2026 | Reasoning/CoT/RL | Not reported | Uses collaborative multi-agent reasoning with retrieval augmentation for multimodal emotion recognition.<br><sub><strong>Caveat:</strong> Benchmark protocol and dataset-level metrics require direct paper-table review; the author-linked code URL is verified.</sub> |
| 2026 | [AffectGPT-RL: Revealing Roles of Reinforcement Learning in Open-Vocabulary Emotion Recognition](https://arxiv.org/abs/2605.06126)<br>[arXiv](https://arxiv.org/abs/2605.06126) · [Code](https://github.com/zeroQiaoba/AffectGPT) | NeurIPS 2026 (listed as AffectGPT-RL) | Reasoning/CoT/RL | Not reported | Uses EW-based metrics as RL reward functions (GRPO / AffectGPT-R1) to align generative emotion understanding with evaluation.<br><sub><strong>Caveat:</strong> The official AffectGPT repository links [arXiv:2605.06126](https://arxiv.org/abs/2605.06126) and provides the NeurIPS 2026 citation and full author list.</sub> |
| 2026 | [C2F-Thinker: Coarse-to-Fine Reasoning with Hint-Guided Reinforcement Learning for Multimodal Sentiment Analysis](https://arxiv.org/abs/2604.00013)<br>[arXiv](https://arxiv.org/abs/2604.00013) | arXiv | Reasoning/CoT/RL | Not reported | Applies Hint-GRPO combining early polarity tags and continuous score rewards to stabilize CoT-based MSA and cross-domain transfer.<br><sub><strong>Caveat:</strong> The official arXiv title is C2F-Thinker; model backbone details and complete ID/OOD tables still require full-text review, and the arXiv timestamp remains inconsistent with the 2604 ID.</sub> |
| 2026 | [CERA: Conflict-Explicit Reflective Agent for Multimodal Emotion Reasoning](https://doi.org/10.1145/3805622.3810634)<br>[Paper](https://doi.org/10.1145/3805622.3810634) | ICMR 2026 | Reasoning/CoT/RL | Not reported | Models cross-modal conflicts explicitly within a reflective agent for emotion reasoning.<br><sub><strong>Caveat:</strong> Listed in Awesome-Affective-Intelligence-in-MLLMs; authors/URL pending.</sub> |
| 2026 | [Emotion-coherent reasoning for multimodal llms via emotional rationale verifier](https://doi.org/10.1609/aaai.v40i3.37184)<br>[Paper](https://doi.org/10.1609/aaai.v40i3.37184) | AAAI 2026 | Reasoning/CoT/RL | Not reported | Introduces an emotional rationale verifier for emotion-coherent reasoning in multimodal LLMs.<br><sub><strong>Caveat:</strong> Cited via IJCAI 2026 survey; OJS URL and quantitative results not yet fetched.</sub> |
| 2026 | [EmotionReasoner: Emotion-explanation-oriented reinforcement learning for explainable multimodal emotion recognition](https://doi.org/10.1109/taffc.2026.3700274)<br>[Paper](https://doi.org/10.1109/taffc.2026.3700274) | IEEE Transactions on Affective Computing | Reasoning/CoT/RL | Not reported | Applies emotion-explanation-oriented reinforcement learning for explainable multimodal emotion recognition.<br><sub><strong>Caveat:</strong> Cited via IJCAI 2026 survey; venue/arXiv/metrics require Pass 2 verification.</sub> |
| 2026 | [Facial-R1: Aligning reasoning and recognition for facial emotion analysis](https://doi.org/10.1609/aaai.v40i32.39906)<br>[Paper](https://doi.org/10.1609/aaai.v40i32.39906) | AAAI 2026 | Reasoning/CoT/RL | Not reported | Aligns reasoning and recognition for facial emotion analysis.<br><sub><strong>Caveat:</strong> Adjacent facial emotion task; cited via IJCAI 2026 survey without direct URL.</sub> |
| 2026 | [Fast Retrieval and Slow Reasoning for Explainable Multimodal Sentiment Analysis](https://doi.org/10.18653/v1/2026.findings-acl.1519)<br>[Paper](https://doi.org/10.18653/v1/2026.findings-acl.1519) | Findings of ACL 2026 | Reasoning/CoT/RL | Not reported | Combines fast top-K cue retrieval with slow learnable reasoning-token fusion (111.3M params, 2.18x faster than LNLN).<br><sub><strong>Caveat:</strong> Crossref and ACL Anthology DOI metadata verify the title, authors, and Findings of ACL 2026 venue. Dual-process neural architecture, not an autoregressive LLM.</sub> |
| 2026 | [LongEmo: Towards Emotion Understanding and Reasoning in Long Videos](https://arxiv.org/abs/2609.40079)<br>[arXiv](https://arxiv.org/abs/2609.40079) | arXiv | Reasoning/CoT/RL | Not reported | Extends MLLM emotion understanding and reasoning to long-form videos.<br><sub><strong>Caveat:</strong> arXiv ID, authors, and URL not printed.</sub> |
| 2026 | [Resource-Limited Joint Multimodal Sentiment Reasoning and Classification via Chain-of-Thought Enhancement and Distillation](https://aclanthology.org/2026.findings-acl.784/)<br>[arXiv](https://arxiv.org/abs/2508.05234) · [Code](https://github.com/123sghn/MulCoT-RD) | Findings of ACL 2026 | Reasoning/CoT/RL | Qwen2.5-VL-72B (teacher) / 7B (assistant) / 3B-Instruct (student, LoRA) | Uses a Teacher-Assistant-Student pipeline to distill multimodal CoT sentiment rationales into a 3B model for JMSRC.<br><sub><strong>Caveat:</strong> Image-text MSA/MASC only (not video-audio-text); shared test splits lack gold CoT references for reasoning evaluation.</sub> |
| 2026 | [MER-R1: Multimodal Emotion Reasoning via Slow-Fast Thinking Synergy](https://arxiv.org/abs/2606.27652)<br>[arXiv](https://arxiv.org/abs/2606.27652) | arXiv | Reasoning/CoT/RL | Not reported | Explores slow-fast thinking synergy for multimodal emotion reasoning.<br><sub><strong>Caveat:</strong> Year, venue, URL, and datasets not printed in retrieved secondary listing.</sub> |

</details>

<details open>
<summary><strong>C6 · Robustness, Missing Modality, Noise & Shortcut (16)</strong></summary>

Missing-modality combinations, semantic conflict, noise editing, visual shortcuts, and language-shortcut diagnosis. [Open the full category page](docs/by-category/C6-robustness-shortcuts.md).

| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |
| --- | --- | --- | --- | --- | --- |
| 2024 | [Multimodal Prompt Learning with Missing Modalities for Sentiment Analysis and Emotion Recognition](https://doi.org/10.18653/v1/2024.acl-long.94)<br>[Paper](https://doi.org/10.18653/v1/2024.acl-long.94) | ACL 2024 | PEFT/LoRA | Not reported | Applies multimodal prompt learning to handle missing modalities in sentiment analysis and emotion recognition.<br><sub><strong>Caveat:</strong> Direct ACL Anthology URL and metrics table not retrieved in sweep.</sub> |
| 2025 | [Benchmarking and Bridging Emotion Conflicts for Multimodal Emotion Reasoning](https://doi.org/10.1145/3746027.3754856)<br>[Paper](https://doi.org/10.1145/3746027.3754856) | ACM MM 2025 | Reasoning/CoT/RL | Not reported | Benchmarks and bridges cross-modal emotion conflicts for multimodal emotion reasoning.<br><sub><strong>Caveat:</strong> Crossref confirms the ACM MM 2025 title and DOI. MoSEAR and CA-MER are aliases used in secondary indexes.</sub> |
| 2025 | [Uncertainty-Guided Multimodal Consensus for Multimodal Sentiment Analysis](https://arxiv.org/abs/2510.20256)<br>[arXiv](https://arxiv.org/abs/2510.20256) | arXiv | Classic-Bridge | Not reported | Splits CH-SIMS/v2 test sets into semantic consistent (Dmsc) vs inconsistent (Dmsi) subsets and applies softmax modality consensus.<br><sub><strong>Caveat:</strong> [arXiv:2510.20256v1](https://arxiv.org/abs/2510.20256v1) names method CMC while unversioned HTML names method UMC; pin version before citing.</sub> |
| 2025 | [FSRF: Factorization-guided Semantic Recovery for Incomplete Multimodal Sentiment Analysis](https://doi.org/10.1109/icme59968.2025.11210154)<br>[Paper](https://doi.org/10.1109/icme59968.2025.11210154) | IEEE International Conference on Multimedia and Expo (ICME) 2025 | Classic-Bridge | Not reported | Applies factorization-guided semantic recovery for incomplete multimodal sentiment analysis.<br><sub><strong>Caveat:</strong> Missing-modality settings and benchmark protocol still require direct paper-table review.</sub> |
| 2025 | [t-HNE: A Text-guided Hierarchical Noise Eliminator for Multimodal Sentiment Analysis](https://aclanthology.org/2025.coling-main.192/)<br>[Paper](https://aclanthology.org/2025.coling-main.192/) | COLING 2025 (pp. 2834-2844) | Classic-Bridge | Not reported | Eliminates irrelevant visual and acoustic noise via text-guided hierarchical filtering.<br><sub><strong>Caveat:</strong> ACL Anthology confirms the title, authors, venue, and pages. Reported metrics remain tied to the paper table.</sub> |
| 2026 | [Contrastive Mixed Prompt Learning for Incomplete Multimodal Sentiment Analysis with Unseen Modality Combination](https://arxiv.org/pdf/2608.20019)<br>[arXiv](https://arxiv.org/abs/2608.20019) | arXiv | PEFT/LoRA | LLM (prompt-conditioned) | Defines IMSAUMC (unseen modality combinations) and combines mixed prompts with three prompt contrastive losses.<br><sub><strong>Caveat:</strong> Authors list, LLM backbone name, alignment setting, and full dataset list/metrics not visible in excerpt.</sub> |
| 2026 | [Enhance-then-Balance Modality Collaboration for Robust Multimodal Sentiment Analysis](https://openaccess.thecvf.com/content/CVPR2026/papers/He_Enhance-then-Balance_Modality_Collaboration_for_Robust_Multimodal_Sentiment_Analysis_CVPR_2026_paper.pdf)<br>[Paper](https://openaccess.thecvf.com/content/CVPR2026/papers/He_Enhance-then-Balance_Modality_Collaboration_for_Robust_Multimodal_Sentiment_Analysis_CVPR_2026_paper.pdf) | CVPR 2026 | Classic-Bridge | Not reported | Enhances then balances modality collaboration for MSA, ERC, and missing-modality settings (50.34% MOSI / 57.32% MOSEI Acc-7).<br><sub><strong>Caveat:</strong> Paper prose claims +1.89% MOSI / +1.1% MOSEI vs Semi-IIN, yet parenthetical gaps are 3.84 pts (50.34 vs 46.50) and 1.43 pts (57.32 vs 55.89).</sub> |
| 2026 | [FINE: Factorized Multimodal Sentiment Analysis via Mutual INformation Estimation](https://ojs.aaai.org/index.php/AAAI/article/view/37176)<br>[Paper](https://ojs.aaai.org/index.php/AAAI/article/view/37176) | AAAI 2026 (40(3): 1955-1963) | Classic-Bridge | Not reported | Factorizes multimodal sentiment representations using mutual information estimation.<br><sub><strong>Caveat:</strong> Experimental metrics and code URL not visible in citation-only excerpt.</sub> |
| 2026 | [MIDAS: Mutual Information Disentanglement With Uncertainty-Aware Fusion for Incomplete Multimodal Sentiment Analysis](https://doi.org/10.1109/tpami.2026.3713694)<br>[Paper](https://doi.org/10.1109/tpami.2026.3713694) | IEEE TPAMI (Nov 2026) | Classic-Bridge | Not reported | Combines mutual information disentanglement with uncertainty-aware fusion for incomplete MSA.<br><sub><strong>Caveat:</strong> Cited via ResearchGate feed; IEEE Xplore URL, authors, and metrics require Pass 2 verification.</sub> |
| 2026 | [MoLAN: A Unified Modality-Aware Noise Dynamic Editing Framework for Multimodal Sentiment Analysis](https://aclanthology.org/2026.findings-acl.1225/)<br>[arXiv](https://arxiv.org/abs/2508.09145) · [Code](https://github.com/betterfly123/MoLAN-Framework) | Findings of ACL 2026 (pp. 24480-24495) | Classic-Bridge | Not reported | Performs modality-aware block partitioning and dynamic denoising editing; MoLAN+ adds noise-suppressed cross-attention and contrastive learning.<br><sub><strong>Caveat:</strong> Semantic Scholar shows a conflicting ICASSP 2026 index; abstract states 'five models' while contributions state 'seven models'.</sub> |
| 2026 | [QA-MoE: Towards a Continuous Reliability Spectrum with Quality-Aware Mixture of Experts for Robust Multimodal Sentiment Analysis](https://doi.org/10.18653/v1/2026.acl-long.1461)<br>[Paper](https://doi.org/10.18653/v1/2026.acl-long.1461) | ACL 2026 | Classic-Bridge | Not reported | Models a continuous reliability spectrum via quality-aware mixture of experts for robust MSA.<br><sub><strong>Caveat:</strong> Listed in laugustyniak/awesome-sentiment-analysis (Jul 2026) and ResearchGate (Apr 2026); URL/authors missing.</sub> |
| 2026 | [Recovering Coherent Affective Patterns: Addressing Modality Missing in Multimodal Sentiment Analysis](https://ojs.aaai.org/index.php/AAAI/article/view/39349)<br>[Paper](https://ojs.aaai.org/index.php/AAAI/article/view/39349) | AAAI 2026 (40(26): 21957-21965) | Classic-Bridge | Not reported | Recovers coherent affective patterns to address missing modalities in multimodal sentiment analysis.<br><sub><strong>Caveat:</strong> Author homepage marks 'Code' available, but direct GitHub URL was not captured.</sub> |
| 2026 | [SemMSA: Latent Semantic-Aided Robust Multimodal Sentiment Analysis with Incomplete Data](https://arxiv.org/abs/2609.30238)<br>[arXiv](https://arxiv.org/abs/2609.30238) · [Code](https://github.com/peacelwh/SemMSA) | NeurIPS 2026 | Classic-Bridge | Not reported | Addresses intra-modal missingness via latent semantics and spectral separation; verified tables across MOSI/MOSEI/SIMS.<br><sub><strong>Caveat:</strong> Intra-modal missing-modality experiments use missing rates 0.0–0.9, seeds 1111–1113, and best-checkpoint-per-metric selection at missing rate 0.5; keep these results isolated from complete-modality tables.</sub> |
| 2026 | [Uncertainty-Calibrated Elastic Alignment for Multimodal Sentiment Analysis with Missing Modalities](https://aclanthology.org/2026.findings-acl.260.pdf)<br>[Paper](https://aclanthology.org/2026.findings-acl.260.pdf) | Findings of ACL 2026 (pp. 5268-5288) | Classic-Bridge | Not reported | Proposes uncertainty-calibrated elastic alignment for MSA under missing modalities.<br><sub><strong>Caveat:</strong> Critiques LLM-MSA methods for assuming complete inputs; exact results table not extracted.</sub> |
| 2026 | [Words Speak Louder? Exploring the Language Shortcut of LLM-Driven Incomplete Multimodal Learning](https://arxiv.org/abs/2611.20349)<br>[arXiv](https://arxiv.org/abs/2611.20349) · [Code](https://peacelwh.github.io/CoVeR/) | arXiv | Analysis/Benchmark | Not reported | Introduces MR-Bench-A/H to diagnose language shortcuts and CoVeR, cutting text-added errors (30.1% vs 32.2% LLM-Fusion).<br><sub><strong>Caveat:</strong> Robust mode exhibits an LS/NS trade-off (+1.3 pts LS at -8.8 pts NS); code_url is project page; 8 authors omitted in excerpt.</sub> |
| 2026 | [Beyond Invariance: Factor-wise Selective Treatment of Shifts for Multimodal Learning](https://arxiv.org/abs/2610.21403)<br>[arXiv](https://arxiv.org/abs/2610.21403) | arXiv | Classic-Bridge | Not reported | Reports +1.5/+3.6 OOD Acc/F1 on MOSI and +1.7/+2.7 on MOSEI via factor-wise shift handling.<br><sub><strong>Caveat:</strong> MSA benchmark coverage and the distribution-shift protocol require direct paper-table review.</sub> |

</details>

<details open>
<summary><strong>C7 · Efficiency, TTA, Calibration & Continual Learning (10)</strong></summary>

Test-time adaptation, calibration, compact deployment, efficiency, and continual-learning protocols. [Open the full category page](docs/by-category/C7-efficiency-tta.md).

| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |
| --- | --- | --- | --- | --- | --- |
| 2025 | [Analytic Continual Test-Time Adaptation for Multi-Modality Corruption](https://doi.org/10.1145/3746027.3755545)<br>[Paper](https://doi.org/10.1145/3746027.3755545) · [Code](https://github.com/donghao51/awesome-multimodal-adaptation) | ACM MM 2025 | Continual | Not reported | Adjacent analytic continual TTA method for multi-modality corruption (not MSA-specific).<br><sub><strong>Caveat:</strong> Code URL points to survey repo listing; arXiv ID and MSA applicability require verification.</sub> |
| 2025 | [Bridging the Gap for Test-Time Multimodal Sentiment Analysis](https://doi.org/10.1609/aaai.v39i16.33867)<br>[Paper](https://doi.org/10.1609/aaai.v39i16.33867) | AAAI 2025 | Training-Free/TTA | Not reported | Targets test-time adaptation for multimodal sentiment analysis.<br><sub><strong>Caveat:</strong> Direct AAAI OJS URL, adaptation latency, and numerical metrics not yet fetched.</sub> |
| 2025 | [Efficient Prompting for Continual Adaptation to Missing Modalities](https://doi.org/10.18653/v1/2025.naacl-long.219)<br>[Paper](https://doi.org/10.18653/v1/2025.naacl-long.219) | NAACL 2025 (Long Papers) | Continual | Not reported | Uses efficient prompting for continual adaptation to missing modalities.<br><sub><strong>Caveat:</strong> AIA/BWT metrics and exact MSA benchmark coverage require direct PDF inspection.</sub> |
| 2025 | [Smoothing the Shift: Towards Stable Test-Time Adaptation under Complex Multimodal Noises](https://arxiv.org/abs/2503.02616)<br>[arXiv](https://arxiv.org/abs/2503.02616) | ICLR 2025 (Poster) | Training-Free/TTA | Not reported | Stabilizes multimodal test-time adaptation under complex multimodal noises.<br><sub><strong>Caveat:</strong> General multimodal TTA adjacent to MSA; OpenReview forum ID not printed in profile listing.</sub> |
| 2026 | [CASE: Confusion-Aware Skill Evolution for Frozen Multimodal Emotion Models](https://arxiv.org/abs/2610.32481)<br>[arXiv](https://arxiv.org/abs/2610.32481) | arXiv | Training-Free/TTA | Not reported | Evolves confusion-aware skills on top of frozen multimodal emotion models.<br><sub><strong>Caveat:</strong> arXiv ID, authors, and URL not printed.</sub> |
| 2026 | [Cooperative Sentiment Agents for Multimodal Sentiment Analysis](https://doi.org/10.1109/TAFFC.2026.3752087)<br>[Paper](https://doi.org/10.1109/TAFFC.2026.3752087) | IEEE TAFFC (PrePrints, pp. 1-15) | Not reported | Not reported | Introduces Co-SA cooperative sentiment agents that elucidate evolving modality significance over time.<br><sub><strong>Caveat:</strong> Crossref verifies the title, authors, and DOI. Training regime and metrics still require direct paper-table review.</sub> |
| 2026 | [Decoupling Stability and Plasticity for Multi-Modal Test-Time Adaptation](https://doi.org/10.1109/cvpr54509.2026.01403)<br>[Paper](https://doi.org/10.1109/cvpr54509.2026.01403) | CVPR 2026 | Training-Free/TTA | Not reported | Decouples stability and plasticity for multi-modal test-time adaptation.<br><sub><strong>Caveat:</strong> General MM-TTA directly transferable to streaming MSA; CVF PDF URL not retrieved.</sub> |
| 2026 | [Emocaliber: Advancing reliable visual emotion comprehension via confidence verbalization and calibration](https://doi.org/10.1016/j.patcog.2026.113716)<br>[Paper](https://doi.org/10.1016/j.patcog.2026.113716) | Pattern Recognition 2026 | Training-Free/TTA | Not reported | Advances reliable visual emotion comprehension via confidence verbalization and calibration.<br><sub><strong>Caveat:</strong> Visual emotion comprehension scope; cited via IJCAI 2026 survey.</sub> |
| 2026 | [Emotion Understanding in Streaming Video with Trajectory-Aware Reliability](https://doi.org/10.18653/2026.emnlp-main.554)<br>[Paper](https://doi.org/10.18653/2026.emnlp-main.554) | EMNLP 2026 | Training-Free/TTA | Not reported | Tracks trajectory-aware reliability for streaming-video emotion understanding.<br><sub><strong>Caveat:</strong> Crossref confirms the exact EMNLP 2026 title and DOI; TRACE-Streaming is not part of the official paper title.</sub> |
| 2026 | [Geometry-based Schrödinger Bridges for Trustworthy Multimodal Fusion](https://arxiv.org/abs/2605.31193)<br>[arXiv](https://arxiv.org/abs/2605.31193) | ICML 2026 | Classic-Bridge | Not reported | Applies geometry-based Schrödinger bridges for trustworthy multimodal fusion.<br><sub><strong>Caveat:</strong> General trustworthy multimodal fusion from MSA-active lab; check dataset coverage in Pass 2.</sub> |

</details>

<details>
<summary><strong>C8 · MABSA, Sarcasm & Image-Text LLM-MSA (7)</strong></summary>

Image-text aspect sentiment, multimodal sarcasm, and adjacent dimensional sentiment tasks; task metrics remain separate. [Open the full category page](docs/by-category/C8-mabsa-image-text.md).

| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |
| --- | --- | --- | --- | --- | --- |
| 2025 | [Contrastive and Attention-Based Multimodal Fusion: Detecting Negative Memes Through Diverse Fusion Strategies](https://doi.org/10.1109/access.2025.3613694)<br>[Paper](https://doi.org/10.1109/access.2025.3613694) | IEEE Access | Classic-Bridge | Not reported | Uses learnable gated fusion (GCMF) and contrastive loss to dynamically balance meme image and text sentiment cues.<br><sub><strong>Caveat:</strong> Publication year, venue, and dataset stats not shown in excerpt.</sub> |
| 2025 | [Enhanced Multimodal Aspect-Based Sentiment Analysis by LLM-Generated Rationales](https://doi.org/10.1007/978-981-96-6599-0_16)<br>[Paper](https://doi.org/10.1007/978-981-96-6599-0_16) | Neural Information Processing (LNCS) | Reasoning/CoT/RL | Not reported | Introduces SemCap using LLM-generated rationales for multimodal aspect-based sentiment analysis.<br><sub><strong>Caveat:</strong> Springer DOI metadata confirms the exact title, full author list, year, and venue; benchmark F1 scores still require direct table review.</sub> |
| 2026 | [EaNet: Enhanced Multimodal Awareness Alignment Network for Multimodal Aspect-Based Sentiment Analysis](https://www.computer.org/csdl/journal/ta/2026/01/11175556/2adNCgmbP0I)<br>[Paper](https://www.computer.org/csdl/journal/ta/2026/01/11175556/2adNCgmbP0I) | IEEE TAFFC 2026 | Classic-Bridge | Not reported | Targets implicit aspects in MABSA and reports smallest robustness drop vs VLP-MABSA on Twitter-15/17.<br><sub><strong>Caveat:</strong> Primary IEEE/DOI metadata confirms the exact title and full author list; clean absolute F1 values still require direct PDF/table review.</sub> |
| 2026 | [MADSC: Aspect-aware description and calibrated alignment for unified Multimodal Aspect-Based Sentiment Analysis](https://oro.open.ac.uk/109854/9/MADSC_accepted_ORO.pdf)<br>[Paper](https://oro.open.ac.uk/109854/9/MADSC_accepted_ORO.pdf) | Pattern Recognition | Classic-Bridge | Not reported | Uses box-mediated visual grounding and confidence calibration to gate unreliable visual cues across MATE, MABSA, and JMASA.<br><sub><strong>Caveat:</strong> DOI and Crossref metadata confirm the exact title, full author list, year, and venue in Pattern Recognition; numerical scores still require direct table review.</sub> |
| 2026 | [NCL-BU at SemEval-2026 Task 3: Fine-tuning XLM-RoBERTa for Multilingual Dimensional Sentiment Regression](https://arxiv.org/abs/2604.08923)<br>[arXiv](https://arxiv.org/abs/2604.08923) · [Code](https://github.com/tongwu17/SemEval-2026-Task3-Track-A) | arXiv / SemEval-2026 | Analysis/Benchmark | XLM-RoBERTa-base vs Kimi-K2 Thinking / QLoRA Qwen-3 14B | Shows fine-tuned XLM-R beats few-shot LLMs and organizer LLM baselines by 31-63% relative on continuous VA regression.<br><sub><strong>Caveat:</strong> TEXT-ONLY adjacent evidence showing LLM weakness on fine-grained negative valence regression.</sub> |
| 2026 | [Parameter-Efficient Adaptation and Benchmarking of Large Vision-Language Models for Multimodal Aspect-Based Sentiment Analysis](https://www.mdpi.com/2073-8994/18/9/1467)<br>[Paper](https://www.mdpi.com/2073-8994/18/9/1467) | Symmetry 2026 (18(9): 1467) | PEFT/LoRA | Qwen2.5-7B-Instruct / Gemma-2-9B-IT (text-only) + LVLMs | Evaluates QLoRA fine-tuning and in-context learning on LLMs/LVLMs across Twitter-2015, Twitter-2017, and binary MASAD.<br><sub><strong>Caveat:</strong> MDPI metadata confirms the exact title and full author list; Table 3/4 scores still require direct table review.</sub> |
| 2026 | [SemEval-2026 Task 3: Dimensional Aspect-Based Sentiment Analysis (DimABSA)](https://aclanthology.org/2026.semeval-1.452/)<br>[arXiv](https://arxiv.org/abs/2604.07066) · [Code](https://www.codabench.org/competitions/10918/) | SemEval-2026 (pp. 3753-3778) | Analysis/Benchmark | Organizer baselines: Kimi-K2 Thinking, QLoRA Qwen-3 14B | Shared task extending ABSA to continuous valence-arousal [1,9] regression/extraction (cF1) across 6 languages.<br><sub><strong>Caveat:</strong> TEXT-ONLY adjacent benchmark (NOT multimodal image/video/audio).</sub> |

</details>

<details>
<summary><strong>C9 · Evaluation Critique, Bias, Cross-Cultural & Benchmarks (7)</strong></summary>

Hallucination probes, benchmark suites, knowledge conflict, low-resource bias, and evaluation-governance work. [Open the full category page](docs/by-category/C9-evaluation-benchmarks.md).

| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |
| --- | --- | --- | --- | --- | --- |
| 2025 | [Multi-Level Contrastive Learning: Hierarchical Alleviation of Heterogeneity in Multimodal Sentiment Analysis](https://doi.org/10.1109/taffc.2024.3423671)<br>[Paper](https://doi.org/10.1109/taffc.2024.3423671) | IEEE TAFFC 2025 | Classic-Bridge | Not reported | Hierarchically alleviates heterogeneity in multimodal sentiment analysis via multi-level contrastive learning.<br><sub><strong>Caveat:</strong> IEEE Xplore URL and benchmark table not fetched.</sub> |
| 2026 | [Benchmarking Multimodal Knowledge Conflict for Large Multimodal Models](https://doi.org/10.1609/aaai.v40i27.39385)<br>[Paper](https://doi.org/10.1609/aaai.v40i27.39385) | AAAI 2026 | Analysis/Benchmark | Not reported | Evaluates multimodal knowledge conflict for large multimodal models (adjacent diagnostic lens for conflicting MSA).<br><sub><strong>Caveat:</strong> General LMM conflict benchmark rather than sentiment-specific corpus; exact modality pair not printed.</sub> |
| 2026 | [EmoPrefer: Can Large Language Models Understand Human Emotion Preferences?](https://arxiv.org/abs/2507.04278)<br>[arXiv](https://arxiv.org/abs/2507.04278) · [Code](https://github.com/zeroQiaoba/AffectGPT) | ICLR 2026 | Analysis/Benchmark | Not reported | Benchmarks MLLMs and prompting techniques on human emotion preference prediction.<br><sub><strong>Caveat:</strong> Official AffectGPT repository and the arXiv paper confirm the title, authors, and ICLR 2026 venue.</sub> |
| 2026 | [EmotionHallucer: Evaluating Emotion Hallucinations in Multimodal Large Language Models](https://arxiv.org/abs/2505.11405)<br>[arXiv](https://arxiv.org/abs/2505.11405) | ICLR 2026 | Analysis/Benchmark | Not reported | Evaluates emotion hallucinations in multimodal large language models.<br><sub><strong>Caveat:</strong> Cited via IJCAI 2026 survey; authors and OpenReview URL require Pass 2 fetch.</sub> |
| 2026 | [MERBench: A Unified Evaluation Benchmark for Multimodal Emotion Recognition](https://doi.org/10.1109/tpami.2026.3653457)<br>[Paper](https://doi.org/10.1109/tpami.2026.3653457) · [Code](https://github.com/zeroqiaoba/mertools) | IEEE Transactions on Pattern Analysis and Machine Intelligence | Analysis/Benchmark | Not reported | Provides a unified evaluation benchmark for multimodal emotion recognition bundled in zeroQiaoba/MERTools.<br><sub><strong>Caveat:</strong> Categorical MER benchmark rather than CMU-MOSI/MOSEI continuous MSA; DOI metadata verifies the year and venue, while the task mismatch remains the key boundary.</sub> |
| 2026 | [MME-Emotion: A Holistic Evaluation Benchmark for Emotional Intelligence in Multimodal Large Language Models](https://arxiv.org/abs/2508.09210)<br>[arXiv](https://arxiv.org/abs/2508.09210) · [Code](https://github.com/QwenAudio/MME-Emotion) | ICLR 2026 | Analysis/Benchmark | Not reported | Holistic benchmark evaluating emotional intelligence across MLLMs.<br><sub><strong>Caveat:</strong> The official MME-Emotion repository and arXiv API confirm the title, full author list, and links.</sub> |
| 2026 | [Multi-Faceted Evaluation and Mitigation of Emotion Hallucinations in MLLMs](https://arxiv.org/abs/2609.11154)<br>[arXiv](https://arxiv.org/abs/2609.11154) | arXiv | Analysis/Benchmark | Not reported | Evaluates and mitigates emotion hallucinations in MLLMs across multiple facets.<br><sub><strong>Caveat:</strong> arXiv API confirms the exact title and full author list. Benchmark construction details still require direct paper-table review.</sub> |

</details>

## Aplus Reading Group Path

A 16-paper progression for the Aplus 云组会 / MMAC reading group: foundations → adaptation and MLLM agents → reasoning and RL → robustness and shortcut diagnosis.

| Step | Paper | Why it is in the path |
| ---: | --- | --- |
| 1 | Poria et al. (IEEE TAFFC 2020)<br><sub>Poria et al. (IEEE TAFFC 2020)</sub> | **Poria et al. (IEEE TAFFC 2020)** Not reported *Beneath the Tip of the Iceberg*（理解前 LLM 时代情感分析挑战）。 |
| 2 | Bagher Zadeh et al. (ACL 2018)<br><sub>Bagher Zadeh et al. (ACL 2018)</sub> | **Bagher Zadeh et al. (ACL 2018)** Not reported *CMU-MOSEI & Graph-MFN*（确立连续强度 MSA 基准）。 |
| 3 | Tsai et al. (ACL 2019)<br><sub>Tsai et al. (ACL 2019)</sub> | **Tsai et al. (ACL 2019)** Not reported *MulT*（非对齐跨模态注意力范式基线）。 |
| 4 | Yu et al. (AAAI 2021)<br><sub>Yu et al. (AAAI 2021)</sub> | **Yu et al. (AAAI 2021)** Not reported *Self-MM*（自监督单模态伪标签标杆）。 |
| 5 | Liu et al. (ACM ICMI 2022)<br><sub>Liu et al. (ACM ICMI 2022)</sub> | **Liu et al. (ACM ICMI 2022)** Not reported *CH-SIMS v2.0 & AV-MC*（显式标注非文本线索的中文基准）。 |
| 6 | Yang et al. (\[arXiv:2406.08068\](https://arxiv.org/abs/2406.08068), 2024)<br><sub>Yang et al. ([arXiv:2406.08068](https://arxiv.org/abs/2406.08068), 2024)</sub> | **Yang et al. ([arXiv:2406.08068](https://arxiv.org/abs/2406.08068), 2024)** Not reported 文本中心 LLM-MSA 综述（阅读时需留意官方文本重叠警示）。 |
| 7 | Shou et al. (\[arXiv:2509.24322\](https://arxiv.org/abs/2509.24322), 2025)<br><sub>Shou et al. ([arXiv:2509.24322](https://arxiv.org/abs/2509.24322), 2025)</sub> | **Shou et al. ([arXiv:2509.24322](https://arxiv.org/abs/2509.24322), 2025)** Not reported MLLM 情感识别与推理综述（配套 `Awesome-Emotion-Reasoning`）。 |
| 8 | IJCAI 2026 Survey Track (`10.24963/ijcai.2026/897`)<br><sub>IJCAI 2026 Survey Track (10.24963/ijcai.2026/897)</sub> | **IJCAI 2026 Survey Track (`10.24963/ijcai.2026/897`)** Not reported MER-with-LLMs 推理与幻觉分类树 。 |
| 9 | Cheng et al. (NeurIPS 2024, \[arXiv:2406.11161\](https://arxiv.org/abs/2406.11161))<br><sub>Cheng et al. (NeurIPS 2024, [arXiv:2406.11161](https://arxiv.org/abs/2406.11161))</sub> | **Cheng et al. (NeurIPS 2024, [arXiv:2406.11161](https://arxiv.org/abs/2406.11161))** Not reported *Emotion-LLaMA*（端到端 MLLM + MERR 解释数据集）。 |
| 10 | Yang et al. (AAAI 2025)<br><sub>Yang et al. (AAAI 2025)</sub> | **Yang et al. (AAAI 2025)** Not reported *MSE-Adapter*（轻量冻结 LLM 插件代表作）。 |
| 11 | Lin et al. (NLPCC 2026 / \[arXiv:2608.16201\](https://arxiv.org/abs/2608.16201))<br><sub>Lin et al. (NLPCC 2026 / [arXiv:2608.16201](https://arxiv.org/abs/2608.16201))</sub> | **Lin et al. (NLPCC 2026 / [arXiv:2608.16201](https://arxiv.org/abs/2608.16201))** Not reported *MGSI*（多粒度时序结构编码 + 冻结 LLM 伪 token）。 |
| 12 | Zhao et al. (CVPR 2026 Highlight)<br><sub>Zhao et al. (CVPR 2026 Highlight)</sub> | **Zhao et al. (CVPR 2026 Highlight)** Not reported *Prototype-as-Prompt*（情感原型提示驱动 LLM）。 |
| 13 | Shangguan et al. (Findings ACL 2026, \[arXiv:2508.05234\](https://arxiv.org/abs/2508.05234))<br><sub>Shangguan et al. (Findings ACL 2026, [arXiv:2508.05234](https://arxiv.org/abs/2508.05234))</sub> | **Shangguan et al. (Findings ACL 2026, [arXiv:2508.05234](https://arxiv.org/abs/2508.05234))** Not reported *MulCoT-RD*（教师-助教-学生 CoT 蒸馏至 3B）。 |
| 14 | Luo et al. (\[arXiv:2604.00013\](https://arxiv.org/abs/2604.00013), 2026)<br><sub>Luo et al. ([arXiv:2604.00013](https://arxiv.org/abs/2604.00013), 2026)</sub> | **Luo et al. ([arXiv:2604.00013](https://arxiv.org/abs/2604.00013), 2026)** Not reported *C2F-Thinker*（Hint-GRPO 解决连续情感 RL 稀疏奖励）。 |
| 15 | Xu et al. (Findings ACL 2026, \[arXiv:2508.09145\](https://arxiv.org/abs/2508.09145))<br><sub>Xu et al. (Findings ACL 2026, [arXiv:2508.09145](https://arxiv.org/abs/2508.09145))</sub> | **Xu et al. (Findings ACL 2026, [arXiv:2508.09145](https://arxiv.org/abs/2508.09145))** Not reported *MoLAN / MoLAN+*（模态感知分块动态去噪）。 |
| 16 | CoVeR (\[arXiv:2611.20349\](https://arxiv.org/abs/2611.20349), 2026-11)<br><sub>CoVeR ([arXiv:2611.20349](https://arxiv.org/abs/2611.20349), 2026-11)</sub> | **CoVeR ([arXiv:2611.20349](https://arxiv.org/abs/2611.20349), 2026-11)** Not reported *Words Speak Louder?*（语言捷径诊断基准 MR-Bench-A/H 与 LS/NS 权衡）。 |

### Open Research Problems for 2027

<details>
<summary><strong>Expand the eight evidence-backed gaps</strong></summary>

1. **打破 LS/NS 权衡困境** — `CoVeR` 在鲁棒模式下仅把语言捷径（LS）准确率从 `61.7%` 提到 `63.0%`（`+1.3` 点），却伴随非捷径（NS）准确率从 `93.6%` 跌至 `84.8%`（`-8.8` 点），且加入文本仍破坏超过 30% 原本纯非文本可解的样本 。如何在不损伤正常样本的前提下实现条件化反捷径推理仍待突破。

2. **弥合 LLM 在连续维度情感回归上的短板** — `SemEval-2026 DimASR` 表明即便推理型与微调型大模型（Kimi-K2 Thinking、QLoRA Qwen-3 14B）仍显著落后轻量编码器 `XLM-R` 达 31%–63%，且强负向情感易向正向均值回归 。

3. **隐状态判别读出 vs 自回归生成解码** — [arXiv:2606.05713](https://arxiv.org/abs/2606.05713) 探索用原生全模态 LLM 隐状态直接做判别读出而非生成式解码 ；这一范式在解释性与精度间的边界尚待大规模验证。

4. **未见模态组合与长程异步时序建模** — 现实部署普遍遭遇训练未见的模态缺失组合（IMSAUMC ）与跨模态异步情绪滞后/惯性（[arXiv:2509.24322](https://arxiv.org/abs/2509.24322) ）。

5. **情感推理链的忠实度与金标准评测缺失** — `MulCoT-RD` 揭示公共测试集无黄金 CoT ，同时 `EmotionHallucer`、`ERV` 与 `EmoCaliber` 指出幻觉与校准仍是 MLLM 可靠性瓶颈 。

6. **轻量级（3B 及以下乃至 sub-1B）端侧部署** — `Light-MER` 探索了 sub-1B 规模（`Qwen3-0.6B`，SWD 蒸馏 + GRPO），`SentiLLM`（`Qwen2.5-1.5B`） 与 `MulCoT-RD`（`3B`） 推进了 1.5B–3B 资源受限部署，但这类紧凑模型在连续强度与重度噪声下的性能下界尚不清晰。

7. **跨文化、低资源多模态情感偏见审计** — 已有论文坦言当前基准偏重中英双语 ；据 `laugustyniak/awesome-sentiment-analysis`（2026-07 刷新版）转述的受控基准，四款多语言 Transformer 在方言分层的孟加拉语-英语平行对上，某蒸馏多语言模型出现高达 `28.7%` 的跨语言情感反转率 （系二手 README 摘要，原文待直验），多模态语料上的跨文化失配亟待建库。

8. **彻底消除评估污染的自动化基准治理** — 如本报告所实证，特征版次（GloVe/BERT/COVAREP vs 原生多模态）、`Has-0`/`Non-0` 与引用漂移使横向排行榜频现矛盾（如 `MulT` MOSI `79.51/80.47` vs `83.0`）。

</details>

### 2027 Top-Venue Calendar

The dates below are reproduced from the Pass 2 verification packet. Third-party estimates are labeled; recheck official calls before submission.

| Venue | Status | Abstract | Full Paper | Notification / Venue | Source |
| --- | --- | --- | --- | --- | --- |
| [ICML 2027](https://icml.cc/Conferences/2027/CallForPapers) | Open | 2027-01-14 AoE | 2027-01-22 AoE | $20 submission fee due 2027-01-28 AoE; see the official call and dates pages. | Official ICML call, dates, and author instructions (verified 2026-12-24) |
| [ACL 2027 ARR](https://www.aclweb.org/portal/content/acl-2027-first-call-papers) | Open | No separate abstract deadline | 2027-01-04 AoE | ACL 2027 in Kyoto, 2027-08-17 to 2027-08-22; commitment deadline remains TBD in the official first call. | Official ACL first call (verified 2026-12-24) |
| [IJCAI 2027](https://ijcai.org/future_conferences/) | Open | 2027-01-04 | 2027-01-11 | IJCAI 2027 in Kyoto, 2027-08-07 to 2027-08-13; official site confirms the venue and dates. | Deadlines from the verified Pass 2 calendar; recheck the official call before submitting |

## Dataset Directory

All audited rows are visible. `SemEval-2026 Task 3 (DimABSA)` is explicitly **text-only adjacent**, not an MSA benchmark. Challenge datasets retain their licensing caveats.

| Dataset | Year / Venue | Language | Modalities | Verified Scale | Labels | Access | Caveat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CH-SIMS | 2020 / ACL 2020 | ZH | text, audio, video | 1368 / 456 / 457 (2281 total; 60 raw videos) | 多模态 + 独立单模态 `[-1, 1]` | [Official](https://github.com/thuiar/MMSA) | 可切分语义一致（Dmsc）与冲突（Dmsi）子集；二分类常为 `≤0 vs >0` Source: Entropy 2025, 27(8):834 Table 2. |
| CH-SIMSv2（v2.0） | 2022 / ACM ICMI 2022 | ZH | text, audio, video | 4,402 labeled in the paper text, 4,403 by Table 1 (2,722 / 647 / 1,034), plus 10,161 unlabeled | 多模态 + 独立单模态 `[-1, 1]` | [Official](https://huggingface.co/datasets/THUIAR/MMLA-Datasets) | CH-SIMS v2.0 ([arXiv:2209.02604](https://arxiv.org/abs/2209.02604)), pp. 5 and 9. Report the split counts and release used. |
| CHERMA | Not stated | zh | text, audio, video | Not stated | discrete emotions (ERC) | Official release not located | 缺规模与官网 URL 核验 Cited via MSE-Adapter (Sun et al.); exact year, counts, and download URL not verified. |
| CMU-MOSEI | 2018 / ACL 2018 | EN | text, audio, video | 16326 / 1871 / 4659 (22856 total; 23453 raw clips in 3228 videos, 1000 speakers) | 连续 `[-3, 3]` + 离散情感 | [Official](https://github.com/thuiar/MMSA) | 同样受 COVAREP/Facet 与 BERT/GloVe 特征版本混杂影响 Discrepancy between 23,453 raw annotated clips and 22,856 standard split sum. Source: Entropy 2025, 27(8):834 Table 2. |
| CMU-MOSEI-OOD | Science Data Bank V1 | en | text, audio, video | Not stated | OOD test partitions for Acc-2 (CMU-MOSEI*) and Acc-7 (CMU-MOSEI**) | [Official](https://cstr.cn/31253.11.sciencedb.j00133.00608) | Constructed via adaptive simulated annealing to shift word-emotion correlation. |
| CMU-MOSI | 2016（Zadeh et al.） | EN | text, audio, video | 1284 / 229 / 686 (2199 total; 93 vlogs; 89 speakers) | 连续 `[-3, 3]` | [Official](https://github.com/thuiar/MMSA) | 规模小；历史特征有 GloVe 与 BERT 两版混用；Has-0/Non-0 口径分化 Source: Entropy 2025, 27(8):834 Table 2. |
| EmoWorld-130K | [arXiv:2608.06013](https://arxiv.org/abs/2608.06013) | Not stated | text, audio, video | 130K total; official split breakdown not reported | multi-task emotion perception, understanding, and interaction | [Official](https://github.com/waHAHJIAHAO/OneEmo) | Requires conversion into ms-swift multimodal message format. |
| IEMOCAP | Not stated | en | text, audio, video | Not stated | categorical emotions (>=3 annotators) + SAMs | [Official](https://sail.usc.edu/iemocap/) | 同上；表演数据域分布异于 YouTube 独白 Acted dyadic conversations (domain differs from YouTube monologues); exact counts and USC URL not verified in excerpt. |
| MASAD | Not stated | Not stated | image, text | Not stated | binary {negative, positive} aspect-level | Official release not located | 仅在 Symmetry 2026 研究中核验存在，缺规模与官网链接 Exact counts, year, and URL not verified. |
| MC-EIU | Not stated | Not stated | text, audio, video | Not stated | joint emotion and intent understanding | [Official](https://github.com/AI-S2-Lab/MC-EIU) | Reference name only; exact stats and URL not verified. |
| MELD | [arXiv:1810.02508](https://arxiv.org/abs/1810.02508) | en | text, audio, video | >1400 dialogues, >13000 utterances (exact 13708 / train-dev-test counts not in excerpt) | discrete emotions (3 annotators watching video) + 3-class sentiment (pos/neg/neu) | [Official](https://github.com/declare-lab/MELD) | 属 ERC 邻近任务，不可与 MOSI/MOSEI 回归榜混排 GPL-3.0; Friends sitcom multi-party dialogues; 89 utterances (11 dialogues) dropped on full disagreement; original EmotionLines text-only Fleiss kappa = 0.34. |
| MER2023 | 2023 / MER Challenge | Not stated | text, audio, video | Not stated | 多标签 / 鲁棒 / 半监督情绪 | [Official](https://huggingface.co/datasets/MERChallenge/MER2023) | 严格 EULA：仅限学术研究，禁止修改或再上传样本 |
| MER2024 | 2024 / MER Challenge | Not stated | text, audio, video | Not stated | 半监督 / 噪声鲁棒 / 开放词汇（OV-MER） | [Official](https://huggingface.co/datasets/MERChallenge/MER2024) | 同上 EULA 限制 |
| MER2025 | 2025 / MER Challenge | Not stated | text, audio, video | Not stated | 当情感计算遇上 LLM | [Official](https://huggingface.co/datasets/MERChallenge/MER2025) | 同上 EULA 限制 |
| MER2026 | 2026 / MER Challenge | Not stated | text, audio, video | Not stated | 从判别式识别到生成式理解 | [Official](https://huggingface.co/datasets/MERChallenge/MER2026) | 同上 EULA 限制 |
| MERR | 2024 / NeurIPS 2024 | Not stated | text, audio, video | 28,618 粗粒度 + 4,487 细粒度标注 | 情绪类别 + 自然语言解释 + AU/峰值 | [Official](https://github.com/ZebangCheng/Emotion-LLaMA) | 面向 MER 推理；MER-Factory 已内置其格式导出 |
| MMEVerse | [arXiv:2601.16449](https://arxiv.org/abs/2601.16449) | Not stated | text, audio, video | 130k training clips / 36k testing clips across 18 evaluation benchmarks (12 aggregated datasets) | unified multimodal descriptions (audio, visual clues, AUs) + categorical emotions | [Official](https://github.com/ooochen-30/Emotion-LLaMA-v2) | Original train splits -> MMEVerse-Train; val/test -> MMEVerse-Bench. Scale corrected by the Dec 20, 2026 manual spot-check. |
| MR-Bench-A | [arXiv:2611.20349](https://arxiv.org/abs/2611.20349) | en/zh | text, audio, video | Every test sample of CMU-MOSI, CMU-MOSEI, CH-SIMS, CH-SIMSv2 | LS vs NS typed via unimodal confidence \|u\| >= kappa (0.2 on [-1,1]; 0.5 on [-3,3]) | [Official](https://peacelwh.github.io/CoVeR/) | Diagnostic partition overlaid on existing test sets. |
| MR-Bench-A / MR-Bench-H | 2026-11 / [arXiv:2611.20349](https://arxiv.org/abs/2611.20349) | 多源（含 EN/ZH） | text, audio, video | A：标注 MOSI/MOSEI/SIMS/SIMSv2 测试集；H：900 人工核验剪辑（620 LS + 280 NS，7 来源） | 语言捷径（LS）vs 非捷径（NS）分层 | [Official](https://peacelwh.github.io/CoVeR/) | 基于单模态判断阈值 `κ`（`[-1,1]` 上 `0.2`，`[-3,3]` 上 `0.5`）划分 |
| MVSA-Multiple | Not stated | EN | image, text | 13,619 train / 1,702 dev / 1,702 test（合计 17,023） | 极性分类（评估常报 Weighted-F1） | Official release not located | 同上 |
| MVSA-Single | Not stated | EN | image, text | 3,608 train / 451 dev / 452 test（合计 4,511） | 极性分类（评估常报 Weighted-F1） | Official release not located | 需区分 MulCoT-RD（Liu et al. 2024 预处理）与早期划分 |
| SemEval-2026 Task 3（DimABSA） <sub>`TEXT-ONLY`</sub> | 2026 / SemEval-2026 | eng/zho/jpn/rus/tat/ukr | 仅文本（非多模态） | Four domains: laptop, restaurant, finance, hotel | 连续效价-唤醒度 VA `[1.00, 9.00]` | [Official](https://www.codabench.org/competitions/10918/) | **重要核验**：非多模态基准，仅作连续维度情感邻近参考 |
| Twitter-2015 | 2019（Yu & Jiang） | EN | image, text | 3,502 posts (2,101 / 727 / 674) · 5,338 aspects (3,179 / 1,122 / 1,037) | 方面级 `{neg, neu, pos}` | Official release not located | ACER 附录 A.4 中，端到端 JMABSA 按方面跨度和情感极性计算 Micro-F1。MASC 使用给定的方面跨度，报告准确率和 Macro-F1。 |
| Twitter-2017 | 2019（Yu & Jiang） | EN | image, text | 2,910 posts (1,746 / 577 / 587) · 5,972 aspects (3,562 / 1,176 / 1,234) | 方面级 `{neg, neu, pos}` | Official release not located | ACER 附录 A.4 中，端到端 JMABSA 按方面跨度和情感极性计算 Micro-F1。MASC 使用给定的方面跨度，报告准确率和 Macro-F1。 |

## Ecosystem & Toolkits

The comparison distinguishes paper lists, training frameworks, feature extractors, challenge toolkits, and data pipelines. Read the full [ecosystem and naming audit](docs/ecosystem-audit.md) for source notes and resolved naming collisions.

| Repository | Snapshot | Coverage | Type | Boundary / Gap |
| --- | --- | --- | --- | --- |
| [thuiar/AWESOME-MSA](https://github.com/thuiar/AWESOME-MSA)<br><sub>Snapshot: 113 stars · 22 forks · 5 watchers · 2 open issues（GitHub API，2026-12-24） · 最近 push：2021-01-14（UTC）</sub> | Legacy | 传统 MSA 论文汇总 | 无 LLM/MLLM、无协议标签、无结构化 JSON/榜单 |
| [laugustyniak/awesome-sentiment-analysis](https://github.com/laugustyniak/awesome-sentiment-analysis)<br><sub>Snapshot: 553 stars · 116 forks · 32 watchers · 8 open issues（GitHub API，2026-12-24） · 最近 push：2026-07-20（UTC）</sub> | Text-LLM 为主 + 少量 MLLM | 偏纯文本 SA、ABSA、DimABSA、DeepSeek-R1、少量多模态（QA-MoE、VLCLNet） | 缺少视频-音频-文本 MSA 基准表与对齐/Has-0 审计 |
| [NEU-DataMining/awesome-affective-computing](https://github.com/NEU-DataMining/awesome-affective-computing)<br><sub>Snapshot: 35 stars · 4 forks · 0 watchers · 1 open issue（GitHub API，2026-12-24） · 最近 push：2024-08-07（UTC）</sub> | Legacy + 早期 LLM | 情感理解、ChatGPT 评估与提示敏感性、GPT-4V/MERBench/MOSI/CH-SIMS | 偏宽泛情感计算，无 2025–2026 LLM-MSA 协议拆分 |
| [Eurekaleo/Awesome-Multimodal-Sentiment-Analysis](https://github.com/Eurekaleo/Awesome-Multimodal-Sentiment-Analysis)<br><sub>Snapshot: 11 stars · 0 forks · 1 watcher · 1 open issue（GitHub API，2026-12-24） · 最近 push：2025-06-04（UTC）</sub> | Legacy / PLM 为主 | MSA、MER、MABSA、MMER 与缺失模态 MSA | 未区分 LLM/MLLM 范式，无结构化指标库 |
| [declare-lab/awesome-sentiment-analysis](https://github.com/declare-lab/awesome-sentiment-analysis)<br><sub>Snapshot: 540 stars · 89 forks · 19 watchers · 0 open issues（GitHub API，2026-12-24） · 最近 push：2023-03-14（UTC）</sub> | Legacy | 经典 SA/MSA 与 Poria 2020 综述、偏见/多语/风格迁移 | 无 LLM/MLLM 时期工作 |
| [AmrMKayid/awesome-affective-computing](https://github.com/AmrMKayid/awesome-affective-computing)<br><sub>Snapshot: 197 stars · 32 forks · 18 watchers · 2 open issues（GitHub API，2026-12-24） · 最近 push：2019-11-15（UTC）</sub> | Legacy | 通用/人脸/语音/行为情感计算与旧 SDK | 严重过时（2019），无现代大模型 |
| [xiamx/awesome-sentiment-analysis](https://github.com/xiamx/awesome-sentiment-analysis)<br><sub>Snapshot: 935 stars · 160 forks · 56 watchers · 2 open issues（GitHub API，2026-12-24） · 最近 push：2018-10-10（UTC）</sub> | Legacy | 通用 SA 综述、基线与语料 | 无多模态 LLM 细分与协议追踪 |
| [yuntaoshou/Awesome-Emotion-Reasoning](https://github.com/yuntaoshou/Awesome-Emotion-Reasoning)<br><sub>Snapshot: 100 stars · 31 forks · 1 watcher · 3 open issues（GitHub API，2026-12-24） · 最近 push：2025-12-16（UTC）</sub> | LLM/MLLM 情感推理 | 配套 [arXiv:2509.24322](https://arxiv.org/abs/2509.24322)（README 中写作 *Large Language Models Meet Emotion Recognition: A Survey*），混入通用 LLM 与 Video/Audio-MLLM 情感推理 | 偏泛化 MER 与通用大模型列表，未审计 MSA 回归榜单 |
| [wdqqdw/Awesome-MERG-with-LLMs](https://github.com/wdqqdw/Awesome-MERG-with-LLMs)<br><sub>Snapshot: 1 star · 0 forks · 0 watchers · 0 open issues（GitHub API，2026-12-24） · 最近 push：2026-09-15（UTC）</sub> | LLM/MLLM 宽泛情感 | 多模态情感识别与生成（MER+MEG），含生理信号、TTS 与情绪视频生成 | 混入 ESS/EVGE/生理信号/MESC，未隔离 MSA 基准 |
| [donghao51/Awesome-Multimodal-Adaptation](https://github.com/donghao51/awesome-multimodal-adaptation)<br><sub>Snapshot: 198 stars · 7 forks · 2 watchers · 0 open issues（GitHub API，2026-12-24） · 最近 push：2026-11-09（UTC）</sub> | 通用多模态 | 通用多模态适应与泛化（传统至基础模型） | 非 MSA 专用 |
| [The-Martyr/Awesome-Multimodal-Reasoning](https://github.com/The-Martyr/Awesome-Multimodal-Reasoning)<br><sub>Snapshot: 111 stars · 17 forks · 3 watchers · 3 open issues（GitHub API，2026-12-24） · 最近 push：2026-12-18（UTC）</sub> | 通用 MLLM 推理 | RL 驱动的多模态推理与生成 | 非 MSA 专用 |
| [thuiar/MMSA](https://github.com/thuiar/MMSA)<br><sub>Snapshot: 1085 stars · 141 forks · 8 watchers · 69 open issues（GitHub API，2026-12-24） · 最近 push：2025-01-15（UTC）</sub> | Legacy（BERT 特征） | 统一 MSA 训练框架，15 个模型，MOSI/MOSEI/CH-SIMS，含模态缺失任务 | 不支持原生 LLM/MLLM、CoT/RL 与 CH-SIMSv2 |
| [thuiar/MMSA-FET](https://github.com/thuiar/MMSA-FET)<br><sub>Snapshot: 231 stars · 27 forks · 5 watchers · 30 open issues（GitHub API，2026-12-24） · 最近 push：2023-02-11（UTC）</sub> | Legacy 工具 | OpenFace / Librosa 等特征提取工具 | 不覆盖现代端到端音频-视觉 MLLM 编码管线 |
| [thuiar/M-SENA](https://github.com/thuiar/M-SENA)<br><sub>Snapshot: 103 stars · 6 forks · 3 watchers · 1 open issue（GitHub API，2026-12-24） · 最近 push：2022-03-30（UTC）</sub> | Legacy 演示 | 集成 MMSA 与 MMSA-FET 的 GUI 平台 | 官方明确提示仅作演示，不替代严谨评测 |
| [zeroQiaoba/MERTools](https://github.com/zeroqiaoba/mertools)<br><sub>Snapshot: 349 stars · 35 forks · 3 watchers · 0 open issues（GitHub API，2026-12-24） · 最近 push：2026-06-05（UTC）</sub> | Legacy → LLM/生成式 MER | MER2023–2026 挑战赛与 MERBench 官方工具包 | 聚焦分类/开放词汇 MER 挑战赛，非连续极性 MSA/MABSA 榜单 |
| [Lum1104/MER-Factory](https://github.com/Lum1104/MER-Factory)<br><sub>Snapshot: 120 stars · 11 forks · 6 watchers · 0 open issues（GitHub API，2026-12-24） · 最近 push：2026-03-13（UTC）</sub> | LLM/MLLM 数据管线 | LangGraph Agent 预处理、AU/语音/视频标注、无参考评估及 ShareGPT/MERR 导出 | 属于标注训练流水线，不是论文清单或公开榜单 |
| [THUIAR/MMLA-Datasets](https://huggingface.co/datasets/THUIAR/MMLA-Datasets)<br><sub>Snapshot: 5 likes · 2,222 downloads（Hugging Face API，2026-12-24） · 最近修改：2025-08-13</sub> | 数据托管 | HuggingFace 多模态语言分析数据集镜像（含 CH-SIMSv2.0 视频包） | 仅数据仓库，无协议比较 |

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
