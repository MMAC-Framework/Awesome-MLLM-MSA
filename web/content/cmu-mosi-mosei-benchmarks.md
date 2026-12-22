## Why these benchmarks are easy to misread

CMU-MOSI and CMU-MOSEI are the most cited video-audio-text sentiment benchmarks, but a single “MOSI F1” number is not a complete result. Four choices usually decide whether two papers are comparable:

1. **Alignment.** Aligned word-level features preserve a fixed word-to-audio-to-video correspondence. Unaligned sequences preserve variable-length modality streams and require a fusion method that handles different temporal lengths.
2. **Binary label boundary.** Has-0 and Non-0 Acc-2 use different treatment of neutral zero labels. The tick labels are not interchangeable.
3. **Input stack.** GloVe, BERT, COVAREP, Facet, OpenFace, and newer encoders produce different feature distributions. A stronger model does not erase a feature mismatch.
4. **Aggregation.** A best single run, a multi-seed mean, or a mean with standard deviation are not the same evidence.

## The four checks before comparing a row

| Check | What to record | Why it matters |
|---|---|---|
| Alignment | Aligned or unaligned | Changes both the task and the fusion architecture |
| Acc-2 protocol | Has-0 or Non-0 | Changes the negative/positive test set |
| Feature stack | Text, audio, visual extractors | Explains a large part of benchmark movement |
| Seeds | Count and aggregation | Prevents a single favorable run from becoming a leaderboard claim |

The repository keeps complete-modality CMU-MOSI and CMU-MOSEI tables separately:

- [CMU-MOSI unaligned leaderboard](/leaderboards/#cmu_mosi_unaligned)
- [CMU-MOSEI unaligned leaderboard](/leaderboards/#cmu_mosei_unaligned)
- [Dataset directory](/datasets/)
- [Full evaluation protocol guide](/protocols/)

## Rows that should stay separate

Aligned results, intra-modal missingness, incomplete-modality combinations, and test-time adaptation experiments answer different questions. Do not place SemMSA missingness rows in the same ranking as complete-modality work. The [missing-modality guide](/guides/missing-modality/) explains that boundary in more detail.

## Primary papers to anchor the protocol

- [Tensor Fusion Network for Multimodal Sentiment Analysis](/papers/zadeh2017tfn/)
- [Multimodal Transformer for Unaligned Multimodal Language Sequences](/papers/tsai2019mult/)
- [Multimodal Language Analysis in the Wild: CMU-MOSEI Dataset and Interpretable Dynamic Fusion Graph](/papers/zadeh2018mosei/)
- [Learning Modality-Specific Representations with Self-Supervised Multi-Task Learning for Multimodal Sentiment Analysis](/papers/yu2021selfmm/)
