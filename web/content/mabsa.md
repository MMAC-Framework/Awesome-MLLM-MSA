## How does JMASA differ from MASC?

In joint multimodal aspect-sentiment analysis (JMASA), a system must find the aspect in the text and predict its sentiment. In the gold-aspect MASC setting, the evaluator supplies the aspect and scores the sentiment prediction. [ACER, Appendix A.4](https://arxiv.org/pdf/2612.00684v1#page=11) calls the joint task **JMABSA**.

For example, consider a photo of a phone with the caption “Love the camera, hate the battery.” The joint task expects two pairs, **camera → positive** and **battery → negative**. Predicting only the first pair misses the battery. A MASC classifier receives both aspect spans as inputs.

| Task in ACER | What the model predicts | Reported metrics |
|---|---|---|
| MATE | Aspect spans | Micro-averaged precision, recall and F1 |
| MASC | Sentiment for each supplied aspect span | Accuracy and Macro-F1 |
| JMABSA | Aspect spans paired with sentiment | Micro-averaged precision, recall and F1 |

Check how each paper selects aspects. [VLP-MABSA, Table 6](https://aclanthology.org/2022.acl-long.152.pdf#page=7) distinguishes evaluation on all gold aspects from evaluation restricted to correctly extracted aspects.

## Twitter-2015 and Twitter-2017 Micro-F1

The [13-row JMASA leaderboard](/leaderboards/#twitter_mabsa_jmasa_f1) combines [ACER Tables 1 and 2](https://arxiv.org/pdf/2612.00684v1#page=6). A match requires both the exact aspect span and the correct polarity. Micro-F1 pools matching, missed and extra pairs across examples.

Table 1 contains ten results, including ACER at **74.6** on Twitter-2015 and **75.4** on Twitter-2017, averaged over three seeds. Table 2 adds three [zero-shot comparisons](https://arxiv.org/pdf/2612.00684v1#page=13) with Qwen3.7-Plus, Claude Opus 4.8 and GPT-5.5. The shared ACER row appears once.

## How many test examples are there?

[ACER Table 6](https://arxiv.org/pdf/2612.00684v1#page=11) counts posts and annotated aspects separately. The [Twitter-2015 test set](/datasets/#dataset-twitter_2015) has 674 posts with 1,037 aspects. The [Twitter-2017 test set](/datasets/#dataset-twitter_2017) has 587 posts with 1,234 aspects. A post can contribute several predictions.

## Start with these records

- [Alignment Is Not Usefulness: Aspect-Centered Evidence Reasoning for Multimodal Aspect-Based Sentiment Analysis](/papers/acer2026/)
- [Parameter-Efficient Adaptation and Benchmarking of Large Vision-Language Models for Multimodal Aspect-Based Sentiment Analysis](/papers/symmetry2026lvlm/)
- [MADSC: Aspect-aware description and calibrated alignment for unified Multimodal Aspect-Based Sentiment Analysis](/papers/madsc2026/)
- [EaNet: Enhanced Multimodal Awareness Alignment Network for Multimodal Aspect-Based Sentiment Analysis](/papers/eanet2026/)

Browse all [MABSA and image-text papers](/categories/mabsa-image-text/). Do not compare these F1 values with CH-SIMS Acc-2 or CMU-MOSI MAE.
