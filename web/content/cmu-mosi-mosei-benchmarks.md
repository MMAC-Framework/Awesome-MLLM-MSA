## Has-0 vs Non-0 Acc-2 on CMU-MOSI and CMU-MOSEI

A single model can have two binary accuracy scores because the evaluation changes which examples count and how a prediction of zero is classified. The [MMSA regression evaluator](https://github.com/thuiar/MMSA/blob/698bae04263663296d07cf77b6a16174b7b1e7a9/src/MMSA/utils/metricsTop.py#L81-L125) uses the following rules for both datasets.

| Protocol | Examples included | Positive class | Prediction of zero |
|---|---|---|---|
| Has-0 | All reference labels | Score ≥ 0 | Non-negative |
| Non-0 | Only nonzero reference labels | Score > 0 | Negative |

For a reference label of **+1** and a prediction of **0**, Has-0 counts a correct prediction and Non-0 counts an error. A reference label of **0** drops out of Non-0 entirely.

## Reading a pair of scores in a paper

[HCG-MoE, Section 4.1 and Table 1](https://arxiv.org/pdf/2612.29280v1#page=6) reports unaligned inputs with BERT, librosa and OpenFace. The authors put Has-0 first and Non-0 second for both Acc-2 and F1.

| HCG-MoE | Acc-2 Has-0 | Acc-2 Non-0 | F1 Has-0 | F1 Non-0 |
|---|---:|---:|---:|---:|
| [CMU-MOSI](/leaderboards/#cmu_mosi_unaligned) | 83.67 | 86.08 | 83.49 | 85.81 |
| [CMU-MOSEI](/leaderboards/#cmu_mosei_unaligned) | 83.95 | 86.42 | 84.04 | 86.50 |

The 2.41 percentage point gap between the two CMU-MOSI accuracy scores comes from changing the scoring rule for the same model. To compare models, stay in one column on the same dataset. Table 1 also marks which baselines the authors reproduced and which they took from earlier publications.

## The four checks before comparing a row

| Check | What to record | Why it matters |
|---|---|---|
| Alignment | Aligned or unaligned | Changes both the task and the fusion architecture |
| Acc-2 protocol | Has-0 or Non-0 | Changes the negative/positive test set |
| Feature stack | Text, audio, visual extractors | Explains a large part of benchmark movement |
| Seeds | Count and aggregation | Prevents a single favorable run from becoming a leaderboard claim |

See the [CMU-MOSI](/datasets/#dataset-cmu_mosi) and [CMU-MOSEI](/datasets/#dataset-cmu_mosei) dataset records and the [evaluation checklist](/protocols/).

## Rows that should stay separate

Aligned results, intra-modal missingness, incomplete-modality combinations, and test-time adaptation experiments answer different questions. Do not place SemMSA missingness rows in the same ranking as complete-modality work. The [missing-modality guide](/guides/missing-modality/) explains that boundary in more detail.

## Primary papers to anchor the protocol

- [Tensor Fusion Network for Multimodal Sentiment Analysis](/papers/zadeh2017tfn/)
- [Multimodal Transformer for Unaligned Multimodal Language Sequences](/papers/tsai2019mult/)
- [Multimodal Language Analysis in the Wild: CMU-MOSEI Dataset and Interpretable Dynamic Fusion Graph](/papers/zadeh2018mosei/)
- [Learning Modality-Specific Representations with Self-Supervised Multi-Task Learning for Multimodal Sentiment Analysis](/papers/yu2021selfmm/)
