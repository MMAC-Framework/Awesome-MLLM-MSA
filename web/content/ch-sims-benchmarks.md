## CH-SIMS and CH-SIMSv2 are different benchmarks

| Dataset | Language and inputs | Verified scale | Label space | Primary record |
|---|---|---|---|---|
| CH-SIMS | Chinese; text, audio, video | 1,368 / 456 / 457 clips (2,281 total; 60 raw videos) | Multimodal and independent unimodal labels in `[-1, 1]` | [ACL 2020 paper](https://aclanthology.org/2020.acl-main.343/) |
| CH-SIMSv2 | Chinese; text, audio, video | 4,403 labeled clips (2,722 / 647 / 1,034) plus 10,161 unlabeled clips across 11 everyday scenarios | Multimodal and independent unimodal labels in `[-1, 1]` | [ACM ICMI 2022 paper](https://doi.org/10.1145/3536221.3556630) |

CH-SIMSv2 is not simply a renamed rerun of CH-SIMS. Its labeled split is larger, and the dataset adds unlabeled video material. One later paper has incorrectly described CH-SIMSv2 as having 2,121 clips; that number is consistent with the added clips rather than the full labeled benchmark, so do not use it as the total.

## What does the MGSI Table 2 comparison contain?

The [isolated CH-SIMS table](/leaderboards/#ch_sims_protocol_unspecified) and [isolated CH-SIMSv2 table](/leaderboards/#ch_simsv2_protocol_unspecified) each contain 12 rows transcribed from Table 2 of [MGSI, arXiv:2608.16201](https://arxiv.org/abs/2608.16201).

The source table reports Acc-2, F1, Acc-5, MAE, and correlation for classic fusion baselines and frozen-LLM prompting variants. It does **not** state:

- whether evaluation is aligned or unaligned;
- whether Acc-2 uses a Has-0 or Non-0 boundary;
- which F1 aggregation is used;
- how many random seeds are averaged.

Those omissions are why this page is labeled `Has-0 / Non-0 Not Stated` and why the rows are not merged into a protocol-complete leaderboard.

## How to compare CH-SIMS results

1. **Keep the two datasets separate.** A CH-SIMS score is not a CH-SIMSv2 score.
2. **Compare within the source table first.** Acc-2, F1, MAE, and correlation answer different questions; do not rank methods by one metric while ignoring the rest.
3. **Do not infer the binary label boundary.** A higher Acc-2 value is not automatically comparable to a separate Has-0 or Non-0 result.
4. **Record seeds and feature stacks.** If the paper does not state them, mark them unknown rather than assuming the setting from another benchmark.
5. **Do not mix these rows with MABSA P/R/F1.** Twitter-2015 and Twitter-2017 JMASA evaluate image-text aspect sentiment, not Chinese video-audio-text regression.

## Which model families appear in MGSI Table 2?

The table includes classic MSA baselines such as TFN, LMF, MulT, Self-MM, TETFN, and CENet, followed by direct prompting and adapter variants using Qwen2.5-7B or ChatGLM3-6B. These method names identify the source table's comparison slice; they do not establish that every row used the same preprocessing or evaluation script.

## Start with the official records

- [CH-SIMS: A Chinese Multimodal Sentiment Analysis Dataset with Fine-grained Annotations of Modality](https://aclanthology.org/2020.acl-main.343/)
- [Make Acoustic and Visual Cues Matter: CH-SIMS v2.0 Dataset and AV-Mixup Consistent Module](https://doi.org/10.1145/3536221.3556630)
- [THUIAR/MMSA dataset access and baseline framework](https://github.com/thuiar/MMSA)
- [MGSI benchmark table](https://arxiv.org/abs/2608.16201)

For dataset-level provenance and licensing context, use the [curated dataset directory](/datasets/). For the full evaluation checklist, read [evaluation protocols and failure modes](/protocols/).