## Three problems often share one label

“Missing-modality” research currently covers at least three different evaluation setups:

- **Complete-modality evaluation:** all three modalities are present at inference time.
- **Missing-modality combinations:** a model is tested with a subset of available modalities.
- **Intra-modal missingness:** individual portions of a modality are dropped at controlled rates while the overall input remains multimodal.

Scores from these settings are not interchangeable.

## Intra-modal missingness in SemMSA

The SemMSA tables in this index use intra-modal missing rates from **0.0 to 0.9 in steps of 0.1**, with seeds **1111, 1112, and 1113**. The reported protocol selects the best checkpoint per metric at missing rate 0.5. Because that selection rule differs from a standard fixed-checkpoint complete-modality run, the tables are stored in a separate section.

- [CMU-MOSI missingness table](/leaderboards/#missing_modality_cmu_mosi)
- [CMU-MOSEI missingness table](/leaderboards/#missing_modality_cmu_mosei)
- [CH-SIMS missingness table](/leaderboards/#missing_modality_ch_sims)
- [SemMSA paper record](/papers/semmsa2026/)

## What to record in a missing-modality paper

| Field | Required detail |
|---|---|
| Modality subset | Which modalities are removed or retained |
| Missing rate | Rate, step size, and whether missingness is sample-level or intra-modal |
| Checkpoint policy | Fixed epoch, final checkpoint, or best checkpoint per metric |
| Seeds | Number of seeds and aggregation rule |
| Metric | Separate Has-0/Non-0 or raw protocol as applicable |
| Selection set | Whether model selection uses validation or test behavior |

## Robustness work worth reading together

- [MISA: Modality-Invariant and -Specific Representations for Multimodal Sentiment Analysis](/papers/hazarika2020misa/)
- [Contrastive Mixed Prompt Learning for Incomplete Multimodal Sentiment Analysis with Unseen Modality Combination](/papers/cmpl2026/)
- [SemMSA: Latent Semantic-Aided Robust Multimodal Sentiment Analysis with Incomplete Data](/papers/semmsa2026/)
- [Robustness and missing-modality category](/categories/robustness-shortcuts/)

Do not infer a missing-modality result from a complete-modality row, even when the same model family appears in both tables.
