## What is JMASA?

Joint Multimodal Aspect-Sentiment Analysis (JMASA) is the end-to-end image-text task that jointly identifies aspect terms and assigns each aspect its sentiment polarity. Twitter-2015 and Twitter-2017 are the two standard JMASA benchmarks most often used for this comparison. A JMASA score is therefore not interchangeable with an MASC-only score or a video-audio-text CMU-MOSI result.

## MABSA is an image-text task, not video MSA

Multimodal aspect-based sentiment analysis identifies the sentiment toward an aspect in a text-image pair. Common benchmarks use precision, recall, and F1 over aspect sentiment. They should not be merged with video-audio-text CMU-MOSI or CMU-MOSEI Acc-2, MAE, and correlation results.

## Common benchmark families

| Benchmark family | Typical task | Reported metrics |
|---|---|---|
| Twitter-2015 / Twitter-2017 | End-to-end MABSA | Precision, Recall, F1 |
| MASC | Multimodal aspect sentiment classification | Accuracy or Macro-F1 depending on the paper |
| Adjacent dimensional tasks | Valence-arousal or aspect-level dimensional sentiment | Regression and classification metrics |

The index currently keeps the Twitter-2015 / Twitter-2017 comparison slice at [Twitter-2015 / 2017 End-to-End MABSA](/leaderboards/#twitter_mabsa_jmasa_f1). Each row links to its source table where available.

## Questions to ask before comparing MABSA systems

1. Is the task end-to-end MABSA, MASC, or aspect-level dimensional sentiment?
2. Does the metric aggregate over aspects, sentences, or images?
3. Are precision, recall, and F1 macro-averaged?
4. Is the input image-text only, or does the paper add external knowledge?
5. Does the system use a frozen vision-language model, a task-specific encoder, or an LLM API?

## Start with these records

- [Alignment Is Not Usefulness: Aspect-Centered Evidence Reasoning for Multimodal Aspect-Based Sentiment Analysis](/papers/acer2026/)
- [Parameter-Efficient Adaptation and Benchmarking of Large Vision-Language Models for Multimodal Aspect-Based Sentiment Analysis](/papers/symmetry2026lvlm/)
- [MADSC: Aspect-aware description and calibrated alignment for unified Multimodal Aspect-Based Sentiment Analysis](/papers/madsc2026/)
- [EaNet: Enhanced Multimodal Awareness Alignment Network for Multimodal Aspect-Based Sentiment Analysis](/papers/eanet2026/)

Browse all [MABSA and image-text papers](/categories/mabsa-image-text/). Do not compare these F1 values with CH-SIMS Acc-2 or CMU-MOSI MAE.
