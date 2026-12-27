# Evaluation Protocols and Failure Modes

> Generated from the verified Pass 1 and Pass 2 research packets (2026-12-20). Missing source details remain explicitly marked; do not infer them.

## Protocol Audit Guide

### 6.1 标准协议不一致与跨表不可比四大陷阱

第一是 **`Has-0` 与 `Non-0` 二分类口径混写**。`CMU-MOSI` 与 `CMU-MOSEI` 的 `Acc-2` 与 `F1` 并行存在 `negative/non-negative`（`<0 vs ≥0`，含零值 `Has-0`）与 `negative/positive`（`<0 vs >0`，去零值 `Non-0`）两套算法 ，而 `CH-SIMS` 常采用 `non-positive (≤0) vs positive (>0)` 。许多近期论文仅在摘要或正文中给出单个 Acc-2 数值而不注明 `/` 左右口径 ，容易造成虚高误比；本报告第 4.1 节中 `MulT` 在 `CMU-MOSI` 上 `83.0` 与 `79.51/80.47` 的差距即为典型例证。

第二是 **特征版本与编码器时代污染**。`thuiar/MMSA` 明确提示其预提 `CMU-MOSI`/`MOSEI` 文本特征基于 **BERT**，不同于 `CMU-Multimodal-SDK` 原始 **GloVe** ；历史非文本特征多采用 **COVAREP**（74 维） 与 **Facet**（35 维），`CH-SIMS/v2` 采用 **BERT-Chinese** 与 **OpenFace** 。而 2025–2026 年 LLM-MSA 方法往往混入 `d=4096` 冻结大模型嵌入 或原生端到端视频/音频编码器，不同输入特征栈之间的增益不能简单归因于融合模块 。

第三是 **对齐方式（Aligned vs Unaligned）与种子方差混排**。`MMSA` 内置的是 `MulT (without CTC)` ，且不同对齐设定不宜直接横向排名 。在随机种子规范上，`MMSA` 示范使用多种子（如 `[1111, 1112, 1113]`），`ACER` 报告 3 种子均值±标准差 ，`LA-GCA-UOT` 在 `CH-SIMS` 上采用 3 匹配种子均值 ，但大量排行榜仍混排单次最优、原文摘录（`†`/`♡`/`♢`）与本地复现值（`*`）。第四是在 **MABSA** 领域，[ACER 附录 A.4](https://arxiv.org/pdf/2612.00684v1#page=11) 明确区分 `JMABSA (Micro-P/R/F1)` 与给定方面的 `MASC (Acc/Macro-F1)`，以及 `MulCoT-RD` README 特别提醒的 **`MVSA` 用 Weighted-F1、`Twitter` 用 Macro-F1** 规则 。而在邻近维度任务 `SemEval-2026 DimABSA` 中，`Subtask 1` 用 RMSE，`Subtasks 2/3` 用连续 F1（`cF1`），其单样本真阳性折算为 `cTP = 1 - dist(VA_pred, VA_gold) / sqrt(128)`（对应 `[1, 9]²` 空间对角线），完全不同于 `MOSI/MOSEI` 的 `[-3, 3]` MAE/Corr。

### 6.2 缺失模态、噪声与语义冲突评测标准

2025–2026 年文献正从传统缺失模式走向三类更具诊断性的鲁棒基准：**未见模态组合泛化（IMSAUMC）**——`CMPL`（`arXiv:2608.20019`）将模态组合划分为单模态 `P_u`、双模态 `P_d` 与全模态 `P_f`，专门评估测试时遇到训练阶段未出现过的模态缺失组合 ；**跨模态语义冲突切分**——`CMC`（`arXiv:2510.20256v1`）把 `CH-SIMS`/`CH-SIMSv2` 测试集拆为语义一致 `D_msc` 与语义冲突 `D_msi` 两个互斥子集 ；**语言捷径分层诊断**——`MR-Bench-A`/`MR-Bench-H` 依据单模态情感判断置信度 `|u| ≥ κ`（`CH-SIMS` 为 `κ=0.2`，`MOSI/MOSEI` 为 `κ=0.5`）把样本划分为语言捷径（LS）与非捷径（NS）两类 。同时需区分“将指定模态置零后**重新训练**的消融”（如 `LA-GCA-UOT` Table 6） 与“推理期随机丢弃”。至于原调研清单提及的随机缺失率扫描（如 `η ∈ {0.1, ..., 0.7}`）与具体信噪比（SNR/dB）分档表，本次摘录未返回逐行明细，建议在 Pass 2 直接从 `RCAP`、`UCEA`、`MoLAN`、`MPLMM` 原文附录提取 。

### 6.3 LLM/MLLM 特有失效模式

综合 2024–2026 年多项实证研究，LLM/MLLM 在 MSA 上的退化机制呈现四类高频共性：第一是 **语言捷径 / 文本主导（Language Shortcut）**，`CoVeR` 在 `MR-Bench-H` 上揭示，即使对于不看文本即可做对的 LS 片段，加入文本后仍会导致 `30.1%`（CoVeR）乃至 `32.2%`（LLM-Fusion）的样本反而判错 ；`EMT-DLFR` 在语义冲突样例中也退回文本极性 。第二是 **零样本落后与细粒度情感盲区**，`IJCAI 2026` 综述指出零样本 MLLM 在 MER 上远逊于常规多模态任务 ；`Emotion-LLaMA` 指出 GPT-4V 面临无音频输入与微表情漏检难题 ；`ACER` 论文对比表显示 **GPT-5.5（57.8 / 59.4 F1）、Claude Opus 4.8（56.5 / 58.1 F1）、Qwen3.7-Plus（51.8 / 56.0 F1）在 Twitter-15/17 上均大幅落后监督式微调蒸馏模型 ACER（74.6 / 75.4 F1）** 。第三是 **极负样本向正向均值回归**，`SemEval-2026 DimASR` 误差分析显示效价（Valence）比唤醒度（Arousal）更难预测，且强负向样本会被拉向训练集偏正均值，使微调 `XLM-R` 相对领先 `Kimi-K2 Thinking` 与 `QLoRA Qwen-3 14B` 基线 **31%–63%** 。第四是 **情感幻觉、推理缺乏金标准与提示敏感性**，这正是 `EmotionHallucer`（ICLR 2026）、`ERV`（AAAI 2026）、`EmoCaliber`（PR 2026） 以及早期 ChatGPT 提示敏感性审计 重点揭示的问题；同时 `MulCoT-RD` README 明确提示公共测试集并无黄金 CoT 推理链，推理质量尚难统一自动化打分 。

### 6.4 持续学习与测试时适应（TTA）MSA 协议

已核验的该赛道演进链条包括：面向 MSA 分布偏移的 **TTA-MSA**（AAAI 2025）、面向复杂多模态噪声稳定适应的 **Smoothing the Shift**（ICLR 2025）、面向动态缺失模态的持续提示适应（NAACL 2025），以及解耦稳定性与可塑性的 **MM-TTA**（CVPR 2026）。但本次检索摘要未涵盖 `AIA`、`BWT`/遗忘率、端到端适应延迟与零回放 vs 回放对比的具体数值表，故在仓库中将此板块标为 **Protocol Pending Pass 2**。



## Legacy MABSA Reference Set

The Pass 2 packet groups `TomBERT`, `ESAFN`, `CapTrBERT`, `JML`, `VLP-MABSA`, `CMMT`, `AoM`, `AETS`, `MABSA-RL`, `CLAMP`, and `DEQA` as a reference baseline set. They are intentionally not emitted as one synthetic paper record; use the concrete rows and primary sources during protocol comparison.

## Pass 2 Protocol Additions

### 4.1 缺失模态、噪声与 TTA/持续学习协议核验

- **`CMPL`（`arXiv:2608.20019`）— IMSAUMC 未见模态组合协议**：定义 7 种非空模态子集提示：单模态 $P_u = \{\hat{P}_1, \hat{P}_2, \hat{P}_3\}$、双模态 $P_d = \{\hat{P}_4, \hat{P}_5, \hat{P}_6\}$、全模态 $P_f = \{\hat{P}_7\}$，用于测试训练阶段隐藏某些组合（如 `{A,V}` 与 `{T,A,V}`）时推理期的泛化能力；具体 $\eta$ 扫描值未在可核验原文中报告。
- **`MoLAN`（Findings ACL 2026）— 模态分块动态去噪**：按 $P = m_v / k^*_v, Q = n_v / j^*_v$ 将视觉/声学张量分块，动态赋予去噪强度并注入跨模态注意力掩码；具体 SNR / 丢弃率表格未在可核验原文中报告。
- **`SemMSA`（`arXiv:2609.30238v2`）— 模态内缺失（Intra-Modal Missingness）**：在模态内部随机腐蚀部分 token、视频帧或声学片段（完整定量表已写入 `leaderboards_patch.json` 的 `missing_modality_intramodal`）；表头对应的确切缺失率 $\eta$ 数值在摘要中未显示 。
- **Reliability-Aware MSA（2026, RG#412268889）**：在 `CMU-MOSI` / `CMU-MOSEI` 官方说话人独立划分下提出统一协议（`Non-0` 二分类、固定缺失模式、分级腐蚀、未见算子、校准与选择性预测），但具体数值表未获取 。
- **`MPLMM`（ACL 2024）、`RCAP`（AAAI 2026）、`UCEA`（Findings ACL 2026）**：具体 $\eta$ 扫描表与 SNR/dB 分档表在本次可核验摘录中均未报告。
- **TTA 与持续学习指标（`TTA-MSA` AAAI 2025、`Smoothing the Shift` ICLR 2025、`Continual Prompt` NAACL 2025、`MM-TTA` CVPR 2026）**：论文元数据已确认，但具体的 `AIA`、`BWT` / 遗忘率、端到端适应延迟数值均未在可核验原文中报告。
