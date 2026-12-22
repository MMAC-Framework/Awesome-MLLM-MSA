## The field changed in stages

LLM and multimodal LLM research did not replace classic multimodal sentiment analysis in one step. The architecture, training regime, and evaluation assumptions changed across several overlapping stages.

| Stage | Main change | What to inspect |
|---|---|---|
| C1 Classic bridge | Tensor, attention, and self-supervised fusion | Feature stack and alignment protocol |
| C2 Prompting | Frozen LLM or MLLM used through prompts | Prompt sensitivity and demonstration count |
| C3 Adapters / PEFT | Frozen backbone plus modality adapters | Trainable parameter count and adapter placement |
| C4 End-to-end MLLMs | Joint multimodal instruction tuning | Native modality encoder and training data |
| C5 Reasoning / RL | CoT, distillation, explanations, reinforcement learning | Final-label accuracy versus reasoning faithfulness |
| C6 Robustness | Missing modalities, conflict, shortcuts | Missing-rate and modality-subset protocol |
| C7 Adaptation / efficiency | TTA, calibration, continual learning | Shift protocol and compute budget |
| C8 MABSA | Image-text aspect sentiment | Task metrics and averaging |
| C9 Evaluation critique | Hallucination, bias, benchmark governance | Controlled probe design and error analysis |

## Why “LLM” is not a complete method label

Two papers can both claim LLM-based MSA while using very different systems:

- a frozen language model over pre-extracted audio and visual features;
- a lightweight adapter that maps modality features into an LLM;
- an instruction-tuned omni-modal model trained end to end;
- a multi-agent pipeline with retrieval, reasoning, and verification.

The index records backbones, non-text encoders, datasets, and boundary conditions so these designs do not collapse into a single comparison label.

## A practical reading order

1. [Classic bridge baselines](/categories/classic-bridge/)
2. [Prompting and few-shot work](/categories/prompting-few-shot/)
3. [Frozen-LLM adapters](/categories/frozen-llm-adapters/)
4. [End-to-end MLLMs](/categories/end-to-end-mllm/)
5. [Reasoning and reinforcement learning](/categories/reasoning-rl/)
6. [Robustness and missing modality](/categories/robustness-shortcuts/)
7. [Efficiency, TTA, and calibration](/categories/efficiency-tta/)
8. [Evaluation critique](/categories/evaluation-benchmarks/)

Use the [Aplus reading path](/reading/) for a 16-paper progression, and check the [evaluation protocol guide](/protocols/) before comparing numbers from different stages.
