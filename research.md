# Awesome-MLLM-MSA 调研数据包与可落地仓库蓝本（截至 2026 年 12 月）

面向你提出的构建 **`Awesome-MLLM-MSA`** GitHub 仓库的调研需求，本报告按原定 8 个模块完成了截至 **2026 年 12 月 20 日** 的核验梳理，并直接附带可落地的仓库目录映射、`README.md` 模板、适配 **Aplus 云组会** 的 `CONTRIBUTING.md` 协议审计清单、`arxiv-radar.yml` 工作流配置及结构化 JSON / BibTeX 数据块。本次核验共确认 **18 个** 现有生态仓库与工具（含命名冲突排查）、**10 篇** 相关综述与锚点论文、**74 篇** 字段经公开来源核验的 JSON 论文条目（C1–C9）、**5 组** 严格按任务与协议隔离的基准榜单，以及 **20 项** 数据集/基准记录；在本次公开检索范围内，未发现名为 `Awesome-LLM-MSA` 或 `Awesome-MLLM-MSA` 的既有 GitHub 仓库 。

在反幻觉核查中，本报告发现并修正了初始提示词草稿与跨论文引用里的 **6 项关键事实偏差**，这些条目均未直接照搬入库：`DAMME [2026.11]` 在本次检索范围内未找到对应 2026 年 MSA 论文，仅检索到 2021 年同名硕士论文及同名学者记录 ；`LLM-Harmony` 刊期标注为《Data Analysis and Knowledge Discovery》2026 年 10(9) 期（DOI `10.11925/infotech.2096-3467.2025.0527`），与原提示词所注 `2026.12` 不符 ；`arXiv:2406.08068` 带有 arXiv 管理员标注的“与 `arXiv:2210.14556` 存在文本重叠”警示，且所谓 SCIS 2025 录用未在本次来源中获证实 ；`MoLAN` 在 ACL Anthology 官方记录为 Findings of ACL 2026，而 Semantic Scholar 存在 ICASSP 2026 索引冲突 ；`SemEval-2026 Task 3 (DimABSA)` 实为**纯文本**多语言效价-唤醒度（VA）任务而非多模态任务 ；以及 `CH-SIMSv2` 样本总数、`MulT` 在 CMU-MOSI 上的 Acc-2、`EBMC` 在 CMU-MOSI/MOSEI 上的增益差值均存在跨文献口径或算术冲突 。

受单轮公开检索覆盖范围限制，本次严格核验的 JSON 主语料库为 **74 篇**（少于原定 80–120 篇目标区间，优先遵循“零编造”原则而不凑数），且 `CMU-MOSI`/`CMU-MOSEI` 的完整 `Aligned` 与 `Unaligned` 并排对照表（如 `Self-MM`、`MMIM`、`ALMT`、`MSE-Adapter`、`MGSI` 原文主表），以及 `MRCF`、`OV-MERD`、`MMSD2.0`、`MUStARD`、`HFM`、`Memotion`、`UR-FUNNY` 精确统计量与零回放持续学习 LLM-MSA 专文均未在本次公开摘要中完整暴露。报告中所有未核实字段统一标注为 `null` 或 `N/A`，并在文末给出精确的 Pass 2 PDF 抽检补采清单 。

## Module 1：现有生态、竞品仓库与命名冲突审计

### 1.1 现有论文清单与工具框架审计表

除 `thuiar/AWESOME-MSA` 等传统 MSA 清单停留在 2020 年前后外，2025–2026 年活跃的情感/推理相关仓库主要集中在纯文本 SA、宽泛 MER/情感推理、通用多模态适应或 Agent 数据标注流水线四个方向，均缺少针对 LLM/MLLM-MSA 的协议可追溯排行榜与对齐/评估陷阱标注 。下表汇总了所有已核验生态项目的当前状态；星标数与更新时间严格按各来源页面标注，未披露日期的标注 `未标明日期`。

| 仓库名称 | URL | Stars（快照状态） | 最近更新 | 核心覆盖范围 | Legacy vs LLM/MLLM | 核心缺失空白 |
| --- | --- | --- | --- | --- | --- | --- |
| `thuiar/AWESOME-MSA` | `https://github.com/thuiar/AWESOME-MSA` | 113（5 watchers，未标明日期） | 列表停留在 2020 年（提交日期未标明） | 传统 MSA 论文汇总 | Legacy | 无 LLM/MLLM、无协议标签、无结构化 JSON/榜单 |
| `laugustyniak/awesome-sentiment-analysis` | `https://github.com/laugustyniak/awesome-sentiment-analysis` | 553–554（112 forks，未标明日期） | 2026-07（刷新至 2026 年中） | 偏纯文本 SA、ABSA、DimABSA、DeepSeek-R1、少量多模态（QA-MoE、VLCLNet） | Text-LLM 为主 + 少量 MLLM | 缺少视频-音频-文本 MSA 基准表与对齐/Has-0 审计 |
| `NEU-DataMining/awesome-affective-computing` | `https://github.com/NEU-DataMining/awesome-affective-computing` | `N/A` | `N/A` | 情感理解、ChatGPT 评估与提示敏感性、GPT-4V/MERBench/MOSI/CH-SIMS | Legacy + 早期 LLM | 偏宽泛情感计算，无 2025–2026 LLM-MSA 协议拆分 |
| `Eurekaleo/Awesome-Multimodal-Sentiment-Analysis` | `https://github.com/Eurekaleo/Awesome-Multimodal-Sentiment-Analysis` | `N/A` | `N/A` | MSA、MER、MABSA、MMER 与缺失模态 MSA | Legacy / PLM 为主 | 未区分 LLM/MLLM 范式，无结构化指标库 |
| `declare-lab/awesome-sentiment-analysis` | `https://github.com/declare-lab/awesome-sentiment-analysis` | `N/A` | 列表约至 2020 年 | 经典 SA/MSA 与 Poria 2020 综述、偏见/多语/风格迁移 | Legacy | 无 LLM/MLLM 时期工作 |
| `AmrMKayid/awesome-affective-computing` | `https://github.com/AmrMKayid/awesome-affective-computing` | 196–197（33 forks） | 2019-11-15 | 通用/人脸/语音/行为情感计算与旧 SDK | Legacy | 严重过时（2019），无现代大模型 |
| `xiamx/awesome-sentiment-analysis` | `https://github.com/xiamx/awesome-sentiment-analysis` | `N/A` | `N/A` | 通用 SA 综述、基线与语料 | Legacy | 无多模态 LLM 细分与协议追踪 |
| `yuntaoshou/Awesome-Emotion-Reasoning` | `https://github.com/yuntaoshou/Awesome-Emotion-Reasoning` | 97–100（30–31 forks） | Issue #3 开于 08-11（对应 2026-07 预印本 Light-MER） | 配套 `arXiv:2509.24322`（README 中写作 *Large Language Models Meet Emotion Recognition: A Survey*），混入通用 LLM 与 Video/Audio-MLLM 情感推理 | LLM/MLLM 情感推理 | 偏泛化 MER 与通用大模型列表，未审计 MSA 回归榜单 |
| `wdqqdw/Awesome-MERG-with-LLMs` | `https://github.com/wdqqdw/Awesome-MERG-with-LLMs` | `N/A` | `N/A` | 多模态情感识别与生成（MER+MEG），含生理信号、TTS 与情绪视频生成 | LLM/MLLM 宽泛情感 | 混入 ESS/EVGE/生理信号/MESC，未隔离 MSA 基准 |
| `donghao51/Awesome-Multimodal-Adaptation` | `https://github.com/donghao51/awesome-multimodal-adaptation` | `N/A` | 2026（TPAMI 2026 配套） | 通用多模态适应与泛化（传统至基础模型） | 通用多模态 | 非 MSA 专用 |
| `The-Martyr/Awesome-Multimodal-Reasoning` | `https://github.com/The-Martyr/Awesome-Multimodal-Reasoning` | `N/A` | `N/A` | RL 驱动的多模态推理与生成 | 通用 MLLM 推理 | 非 MSA 专用 |
| `thuiar/MMSA` | `https://github.com/thuiar/MMSA` | `N/A`（68 issues） | v2.2.1（2022-10-24）；页面快照显示约 3 年前加 TETFN/CENET | 统一 MSA 训练框架，15 个模型，MOSI/MOSEI/CH-SIMS，含模态缺失任务 | Legacy（BERT 特征） | 不支持原生 LLM/MLLM、CoT/RL 与 CH-SIMSv2 |
| `thuiar/MMSA-FET` | `https://github.com/thuiar/MMSA-FET` | `N/A` | 2022 ACL Demo 配套 | OpenFace / Librosa 等特征提取工具 | Legacy 工具 | 不覆盖现代端到端音频-视觉 MLLM 编码管线 |
| `thuiar/M-SENA` | `https://github.com/thuiar/M-SENA` | 104（6 forks） | 2022（GPL-3.0 演示平台） | 集成 MMSA 与 MMSA-FET 的 GUI 平台 | Legacy 演示 | 官方明确提示仅作演示，不替代严谨评测 |
| `zeroQiaoba/MERTools` | `https://github.com/zeroqiaoba/mertools` | `N/A` | 持续更新至 MER2026 | MER2023–2026 挑战赛与 MERBench 官方工具包 | Legacy → LLM/生成式 MER | 聚焦分类/开放词汇 MER 挑战赛，非连续极性 MSA/MABSA 榜单 |
| `Lum1104/MER-Factory` | `https://github.com/Lum1104/MER-Factory` | `N/A` | Topics 快照显示 Updated on Mar 13（年份未标明；2025-07 已在 GitHub Issue 中推广） | LangGraph Agent 预处理、AU/语音/视频标注、无参考评估及 ShareGPT/MERR 导出 | LLM/MLLM 数据管线 | 属于标注训练流水线，不是论文清单或公开榜单 |
| `THUIAR/MMLA-Datasets` | `https://huggingface.co/datasets/THUIAR/MMLA-Datasets` | `N/A` | `N/A` | HuggingFace 多模态语言分析数据集镜像（含 CH-SIMSv2.0 视频包） | 数据托管 | 仅数据仓库，无协议比较 |
| `ttrikn/MSMSA-SM` | `https://github.com/ttrikn/MSMSA-SM` | `N/A` | `N/A` | 社交媒体小样本多模态情感分析代码与数据集 | 细分小样本基准 | 聚焦特定论文 |

### 1.2 空白验证与命名冲突排查

在围绕 `Awesome-LLM-MSA` 与 `Awesome-MLLM-MSA` 的 GitHub 公开检索中，**未返回任何同名仓库**，说明以“LLM/MLLM-MSA + 协议可追溯 + 区分视频音频文本与图文 MABSA + 标注对齐/评估陷阱”为定位的细分仓库具有明显生态空白 。仓库维护时同时需规避两类高频命名冲突：`MERTools` 至少指向三个完全无关的开源项目，分别是情感计算领域的 `zeroQiaoba/MERTools` 、R 语言混合效应模型包 `jknowles/merTools`（2026 年 1 月发布 v0.6.4，后续在 1.0 进入维护模式），以及 Rockwell FactoryTalk 文件解析工具 `dmroeder/mer_tools` ；`MMAC` 缩写则撞名于 **CMU-MMAC**（卡内基梅隆多模态活动数据库，在 ACII 2013 等文献中被引用） 以及 **IEEE MultiMedia Special Issue on MMAC**（大规模多媒体多模态情感计算专刊）。至于 `MMAC@ACII` 独立研讨会名称，本次检索未获得可验证来源，不予确认。

## Module 2：综述与奠基性锚点论文（2020–2026）

下表收录了本次核验确认的 **10 篇** 综述与锚点文献。其中需重点留意 `arXiv:2406.08068` 的官方文本重叠提示，以及多篇综述元数据在二次引用中缺失 DOI/URL 的情况 。

| 标题 | 作者 | 会议/期刊（年份） | DOI / arXiv ID | 链接 / 配套仓库 | 一句话范围摘要 |
| --- | --- | --- | --- | --- | --- |
| Beneath the Tip of the Iceberg: Current Challenges and New Directions in Sentiment Analysis Research | Soujanya Poria, Devamanyu Hazarika, Navonil Majumder, Rada Mihalcea | IEEE TAFFC（2020） | `null`（未从原文直验） | `null` | 情感分析迈向深度学习与多模态时代前梳理核心挑战与新方向的奠基综述 |
| Large Language Models Meet Text-Centric Multimodal Sentiment Analysis: A Survey | Hao Yang, Yongjun Zhao, Yang Wu, Shilong Wang, Tian Zheng, Hongbo 等（共 9 人） | arXiv 预印本（2024-06 v1 / 2024-08 v2；SCIS 2025 未证实） | `arXiv:2406.08068` / `10.48550/arXiv.2406.08068` | `https://arxiv.org/abs/2406.08068` | 系统回顾文本中心 MSA 中 LLM/LMM 的范式、数据集与局限；**警示：arXiv 官方标注其与 `arXiv:2210.14556` 存在文本重叠** |
| Multimodal Large Language Models Meet Multimodal Emotion Recognition and Reasoning: A Survey | Yuntao Shou, Tao Meng, +1 作者, Keqin Li（共 4 人） | arXiv 预印本（2025-09-29，35 页） | `arXiv:2509.24322` / `10.48550/arXiv.2509.24322` | `https://arxiv.org/abs/2509.24322`；`https://github.com/yuntaoshou/Awesome-Emotion-Reasoning` | 全面梳理 LLM/MLLM 用于多模态情感识别与推理（MER&R）的参数冻结/微调分类、多智能体造数管线与基准对比 |
| Multimodal Emotion Recognition with Large Language Models | `null`（来源未显示完整作者） | IJCAI 2026 Survey Track（pp. 8088–8096） | `10.24963/ijcai.2026/897` | `https://ijcai.org/proceedings/2026/897` | 建立 MER-with-LLMs 三分支分类树，系统归档情感解释/幻觉与主观情感推理（含 MulCoT-RD、Facial-R1、AffectGPT-R1、EmoCaliber 等） |
| Advances in Multimodal Adaptation and Generalization: From Traditional Approaches to Foundation Models | `null` | IEEE TPAMI（2026，据配套仓库标注） | `null` | `https://github.com/donghao51/awesome-multimodal-adaptation` | 梳理从传统方法到基础模型的多模态适应与泛化进展，为 MSA 的 TTA/OOD 研究提供上位视角 |
| Toward Multimodal Emotion Recognition and Generation with Large Language Models | `null` | 预印本/文章（ResearchGate #418643721，年份 `null`） | `null` | `https://www.researchgate.net/publication/418643721_Toward_Multimodal_Emotion_Recognition_and_Generation_with_Large_Language_Models` | 沿 MER-with-LLMs 术语体系联合探讨多模态情感理解与情感生成（MEG）框架 |
| Multimodal Sentiment Analysis: A Survey of Methods, Trends, and Challenges | `null` | ACM Computing Surveys（年份 `null`） | `null` | `null`（见多篇引用） | 梳理 MSA 从单模态到多模态融合的方法演进、趋势与挑战 |
| A Survey on Multimodal Aspect-Based Sentiment Analysis | `null` | `null` | `null` | 见 `Eurekaleo` 清单收录 | 专门综述图文多模态方面级情感分析（MABSA）任务的锚点综述线索 |
| State-of-the-art Multimodal Emotion Recognition: A comprehensive survey and taxonomy | `null` | `null`（ResearchGate #401124263） | `null` | `https://www.researchgate.net/publication/401124263_State-of-the-art_Multimodal_Emotion_Recognition_A_comprehensive_survey_and_taxonomy` | 汇总 MER 分类法与多模态情感特征融合路线 |
| A review of multimodal emotion recognition from datasets, preprocessing, features and fusion methods | `null` | `null`（2023，据文档 URL） | `null` | `null`（教学镜像 PDF） | 从数据集、预处理、特征提取到融合方法回顾 MER 基础管线 |

## Module 3：精编主论文语料库（74 篇已核验条目，C1–C9）

### 3.1 分类覆盖统计与待补采线索

以下主语料库严格收录具备可核验标题或正式标识的 **74 篇** 论文，缺失字段统一保留为 `null` 或 `"N/A"`，不凭记忆补全作者、对齐协议、年份或 URL。下表列出 9 个类别的已入库数量及本次检索仅见到缩写/残缺引用、尚未满足 JSON 入库核验标准的候补线索（供 Pass 2 优先补全）。

| 类别 | 已入库 JSON 篇数 | 主要代表工作 | Pass 2 待补采/仅见残缺线索 |
| --- | --- | --- | --- |
| C1 Classic Pre-LLM Bridge Baselines | 12 | TFN, LMF, MFN, Graph-MFN, MulT, Self-MM, MMIM, UniMSE, CH-SIMSv2, CENet, ConFEDE, MSAmba | Cube-MLP, ALMT, EMT-DLFR, TETFN, DLF, t-HNE, MPID |
| C2 Prompting, ICL, Zero-Shot & Few-Shot | 6 | MAF, Wu-ICML25, Lu-PRICAI24, FMSA, U-ACS, Wu-ICLR26 | GPT-4o/DeepSeek-R1 在 MOSI/MOSEI 上的独立零样本评测表 |
| C3 Frozen-LLM Adapters, Plugins & PEFT/LoRA | 8 | MSE-Adapter, MGSI, MVFA, SentiLLM, Prototype-as-Prompt, OmniReadout, LSMA, MEERA | LAPM-RA, LLM-Harmony（仅确认 2026, 10(9) 刊期与 DOI）, VLCLNet |
| C4 End-to-End Fine-Tuned MLLMs & Omni-Modal | 6 | Emotion-LLaMA, AffectGPT, EmoChat, Omni-Emotion, Light-MER, SECap | Emotion-LLaMAv2, Nano-EmoX（CVPR 2026）, OneEmo, Qwen-Audio/SALMONN（通用基座） |
| C5 Reasoning, CoT, Distillation, Explanation & RL | 9 | MulCoT-RD, MSA-Thinker, FRSR, MER-R1, AffectGPT-R1, Facial-R1, EmotionReasoner, ERV, ACER | ERAS Benchmark / Concept-Guided RL（2026-11 会议提及）, AlignCap/FIRES/MultiMood |
| C6 Robustness, Missing Modality, Noise & Shortcut | 14 | CoVeR, TIE, MoLAN, CMPL, UCEA, RCAP, EBMC, MPLMM, MIDAS, FINE, SemMSA, CMC, QA-MoE, FSRF | TF-Mamba（2025）, Robust-MSA（AAAI 2023）, MRCF（未检索到）、DAMME（未核实） |
| C7 Efficiency, TTA, Calibration & Continual | 7 | TTA-MSA, Smoothing-the-Shift, Continual-Prompt, MM-TTA-Decouple, EmoCaliber, Co-SA, GSB | LA-GCA-UOT（Entropy 2026）, Beyond Sharpness（通用 CL，AAAI 2026）, 零回放持续 LLM-MSA 专文 |
| C8 MABSA, Sarcasm & Image-Text LLM-MSA | 7 | EaNet, MADSC, SemCap, Symmetry26-LVLM, DimABSA（邻近纯文本）, DimASR-XLMR（邻近纯文本）, GCMF | 经典 MABSA（TomBERT, ESAFN, CapTrBERT, JML, VLP-MABSA, CMMT, AoM, AETS, MABSA-RL, DEQA, CLAMP）；多模态讽刺 TOMM 2026 |
| C9 Evaluation Critique, Bias, Cross-Cultural & Benchmarks | 5 | EmotionHallucer, MERBench, Multimodal-Knowledge-Conflict, MLCL, MSMSA-SM | 跨语种孟加拉语-英语情感反转审计（仅见 `laugustyniak` 转述）, MMLA Benchmark, DPM（2026） |
| 合计 | 74 | 涵盖 2017–2026.12 核验条目 | — |

### 3.2 `data/papers_part1.json`（C1–C5，共 41 篇）

以下 JSON 数组对应 C1–C5 的 41 篇已核验条目，其字段来源分别对应：C1 经典基线与桥接语料 ，C2 提示与少样本 ，C3 冻结适配与 PEFT ，C4 端到端 MLLM ，以及 C5 推理与 RL 。

```json
[
  {
    "id": "zadeh2017tfn",
    "category": "C1",
    "secondary_categories": [],
    "title": "Tensor Fusion Network for Multimodal Sentiment Analysis",
    "authors": "Zadeh et al.",
    "year": 2017,
    "venue": "EMNLP 2017",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/thuiar/MMSA",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Classic tensor fusion baseline for multimodal sentiment analysis, widely integrated in thuiar/MMSA.",
    "key_boundary_or_caveat": "Code URL points to unified MMSA re-implementation; original repo URL and exact alignment setting not printed in excerpts."
  },
  {
    "id": "lmf2018",
    "category": "C1",
    "secondary_categories": [],
    "title": "Efficient Low-rank Multimodal Fusion With Modality-Specific Factors",
    "authors": null,
    "year": 2018,
    "venue": "ACL 2018",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/thuiar/MMSA",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Replaces high-cost tensor fusion with efficient low-rank modality-specific factor decomposition.",
    "key_boundary_or_caveat": "Authors list, original URL, and alignment setting not explicitly printed in retrieved source excerpts."
  },
  {
    "id": "mfn2018",
    "category": "C1",
    "secondary_categories": [],
    "title": "Memory Fusion Network for Multi-view Sequential Learning",
    "authors": null,
    "year": 2018,
    "venue": "AAAI 2018",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/thuiar/MMSA",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Classic multi-view sequential learning baseline integrated into thuiar/MMSA for multimodal sentiment analysis.",
    "key_boundary_or_caveat": "Authors list, original URL, and alignment setting not verified; datasets reflect MMSA/benchmark comparisons."
  },
  {
    "id": "zadeh2018mosei",
    "category": "C1",
    "secondary_categories": ["C9"],
    "title": "Multimodal Language Analysis in the Wild: CMU-MOSEI Dataset and Interpretable Dynamic Fusion Graph",
    "authors": "Bagher Zadeh et al.",
    "year": 2018,
    "venue": "ACL 2018",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/thuiar/MMSA",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": "COVAREP, Facet",
    "datasets": ["CMU-MOSEI"],
    "alignment": "N/A",
    "one_line_contribution": "Introduces the 22,856-utterance CMU-MOSEI corpus (1,000 speakers, 250 topics) and the Graph-MFN dynamic fusion graph baseline.",
    "key_boundary_or_caveat": "Original CMU-Multimodal-SDK used GloVe whereas MMSA swapped in BERT text features."
  },
  {
    "id": "tsai2019mult",
    "category": "C1",
    "secondary_categories": [],
    "title": "Multimodal Transformer for Unaligned Multimodal Language Sequences",
    "authors": "Tsai et al.",
    "year": 2019,
    "venue": "ACL 2019",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/thuiar/MMSA",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI"],
    "alignment": "Unaligned",
    "one_line_contribution": "Uses cross-modal attention transformers to model unaligned tri-modal language sequences.",
    "key_boundary_or_caveat": "MMSA implements MulT without CTC; reported MOSI Acc-2 varies across citing papers (79.51/80.47 vs 83.0)."
  },
  {
    "id": "yu2021selfmm",
    "category": "C1",
    "secondary_categories": [],
    "title": "Learning Modality-Specific Representations with Self-Supervised Multi-Task Learning for Multimodal Sentiment Analysis",
    "authors": "Wenmeng Yu, Hua Xu, Ziqi Yuan, Jiele Wu",
    "year": 2021,
    "venue": "AAAI 2021 (35(12): 10790-10797)",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/thuiar/Self-MM",
    "paradigm": "Classic-Bridge",
    "backbone_llm": "BERT",
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Jointly trains a multimodal task with unimodal pseudo-label subtasks to learn inter-modal consistency and differences.",
    "key_boundary_or_caveat": "MMSA uses BERT text features for MOSI/MOSEI; exact alignment setting not stated in retrieved excerpts."
  },
  {
    "id": "han2021mmim",
    "category": "C1",
    "secondary_categories": [],
    "title": "Improving Multimodal Fusion with Hierarchical Mutual Information Maximization for Multimodal Sentiment Analysis",
    "authors": "Han, Chen, and Poria",
    "year": 2021,
    "venue": "EMNLP 2021",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/thuiar/MMSA",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI"],
    "alignment": "N/A",
    "one_line_contribution": "Improves multimodal representation learning via hierarchical mutual information maximization.",
    "key_boundary_or_caveat": "Exact first names, backbone text encoder, alignment setting, and paper URL not printed in retrieved excerpts."
  },
  {
    "id": "unimse2022",
    "category": "C1",
    "secondary_categories": ["C4"],
    "title": "UniMSE: Towards Unified Multimodal Sentiment Analysis and Emotion Recognition",
    "authors": null,
    "year": 2022,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": "2211.11256",
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Unifies multimodal sentiment analysis and emotion recognition tasks under a single modeling framework.",
    "key_boundary_or_caveat": "Exact authors, datasets list, and backbone not printed in retrieved excerpts; verify directly on arXiv."
  },
  {
    "id": "liu2022chsimsv2",
    "category": "C1",
    "secondary_categories": ["C9"],
    "title": "Make Acoustic and Visual Cues Matter: CH-SIMS v2.0 Dataset and AV-Mixup Consistent Module",
    "authors": "Liu et al.",
    "year": 2022,
    "venue": "ACM ICMI 2022 (pp. 247-258)",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": "BERT-Chinese",
    "non_text_encoders": "OpenFace",
    "datasets": ["CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Releases CH-SIMS v2.0 (4,403 labeled + 10,161 unlabeled clips) and AV-MC to emphasize acoustic-visual cues.",
    "key_boundary_or_caveat": "One ACL 2025 citing paper erroneously reports 2,121 clips (confusing added clips with total)."
  },
  {
    "id": "cenet",
    "category": "C1",
    "secondary_categories": [],
    "title": "CENet",
    "authors": null,
    "year": null,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/Say2L/CENet",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "MSA model integrated into thuiar/MMSA as a reference pre-LLM baseline.",
    "key_boundary_or_caveat": "Full title, authors, year, venue, backbone, and dataset list not shown in retrieved excerpts."
  },
  {
    "id": "yang2023confede",
    "category": "C1",
    "secondary_categories": [],
    "title": "ConFEDE: Contrastive Feature Decomposition for Multimodal Sentiment Analysis",
    "authors": "Yang et al.",
    "year": 2023,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Decomposes modality features into similar and dissimilar components with contrastive learning for MSA.",
    "key_boundary_or_caveat": "Venue, paper URL, backbone, and exact datasets list not verified in retrieved excerpts."
  },
  {
    "id": "msamba2025",
    "category": "C1",
    "secondary_categories": ["C7"],
    "title": "MSAmba: Exploring Multimodal Sentiment Analysis with State Space Models",
    "authors": null,
    "year": 2025,
    "venue": "AAAI 2025",
    "status": "Published",
    "paper_url": "https://www.atailab.cn/seminar2025Spring/pdf/2025_AAAI_MSAmba%20Exploring%20Multimodal%20Sentiment%20Analysis%20with%20State%20Space%20Models.pdf",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Replaces heavy cross-attention Transformers with Mamba state-space blocks, cutting parameters roughly in half vs ALMT.",
    "key_boundary_or_caveat": "Non-LLM SSM baseline; paper URL is a seminar mirror PDF; authors and text encoder not visible in excerpt."
  },
  {
    "id": "xie2026maf",
    "category": "C2",
    "secondary_categories": [],
    "title": "MAF: Multimodal Adaptive Few-shot Prompting for Sentiment Analysis with MLLMs",
    "authors": "Hangling Xie",
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/abs/2606.15694",
    "arxiv_id": "2606.15694",
    "code_url": null,
    "paradigm": "Prompting/ICL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Dynamically retrieves query-relevant demonstrations to elicit context-sensitive sentiment reasoning from MLLMs.",
    "key_boundary_or_caveat": "Specific datasets, MLLM backbones, and numerical scores not visible in retrieved excerpt."
  },
  {
    "id": "wu2025icldemo",
    "category": "C2",
    "secondary_categories": [],
    "title": "An empirical study on configuring in-context learning demonstrations for unleashing MLLMs' sentimental perception capability",
    "authors": "Daiqing Wu, Dongbao Yang, Sicheng Zhao, et al.",
    "year": 2025,
    "venue": "ICML 2025",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Prompting/ICL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Empirically studies how ICL demonstration configuration impacts MLLMs' sentimental perception capability.",
    "key_boundary_or_caveat": "Cited via IJCAI 2026 survey; direct paper URL and exact benchmark scores not fetched."
  },
  {
    "id": "lu2024twostage",
    "category": "C2",
    "secondary_categories": [],
    "title": "A Novel MLLMs-Based Two-Stage Model for Zero-Shot Multimodal Sentiment Analysis",
    "authors": "Heng-Yang Lu, Xiao-Fei Li",
    "year": 2024,
    "venue": "PRICAI 2024",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Prompting/ICL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Decomposes zero-shot MSA into a two-stage MLLM inference pipeline.",
    "key_boundary_or_caveat": "Verified via author OpenReview profile; paper PDF and metrics not fetched."
  },
  {
    "id": "fmsa2026",
    "category": "C2",
    "secondary_categories": ["C3", "C8"],
    "title": "FMSA: Few-Shot Multimodal Sentiment Analysis for Social Media via Integrated Prompt Learning and Vision-Language Models",
    "authors": null,
    "year": 2026,
    "venue": "IEEE TAFFC 2026",
    "status": "Published",
    "paper_url": "https://www.computer.org/csdl/journal/ta/2026/03/11475509/2fuLG8FM8jS",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Prompting/ICL",
    "backbone_llm": null,
    "non_text_encoders": "VLM (frozen)",
    "datasets": [],
    "alignment": "Image-Text",
    "one_line_contribution": "Combines distribution-consistent sampling with frozen VLM prompt learning for 1% few-shot social media MSA.",
    "key_boundary_or_caveat": "Authors and exact dataset names/scores not visible in IEEE CSDL preview."
  },
  {
    "id": "uacs2025",
    "category": "C2",
    "secondary_categories": ["C7"],
    "title": "U-ACS (full title not printed in retrieved HTML excerpt)",
    "authors": null,
    "year": 2025,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2509.04459v1",
    "arxiv_id": "2509.04459",
    "code_url": null,
    "paradigm": "Prompting/ICL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Routes samples via uncertainty estimates between a fast small multimodal model and an MLLM cascade.",
    "key_boundary_or_caveat": "Exact formal paper title, authors, and table values not printed in retrieved HTML excerpt."
  },
  {
    "id": "wu2026openvocab",
    "category": "C2",
    "secondary_categories": ["C9"],
    "title": "Customizing visual emotion evaluation for mllms: An open-vocabulary, multifaceted, and scalable approach",
    "authors": "Daiqing Wu, Dongbao Yang, Sicheng Zhao, et al.",
    "year": 2026,
    "venue": "ICLR 2026",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Builds an open-vocabulary, multifaceted, scalable visual emotion evaluation protocol for MLLMs.",
    "key_boundary_or_caveat": "Cited via IJCAI 2026 survey; adjacent visual emotion task (not speech-video-text MSA)."
  },
  {
    "id": "yang2025mseadapter",
    "category": "C3",
    "secondary_categories": [],
    "title": "MSE-Adapter: A Lightweight Plugin Endowing LLMs with the Capability to Perform Multimodal Sentiment Analysis and Emotion Recognition",
    "authors": "Yang Yang, Xunde Dong, Yupeng Qiang",
    "year": 2025,
    "venue": "AAAI 2025 (39(24): 25642-25650)",
    "status": "Published",
    "paper_url": "https://www.researchgate.net/publication/390715574_MSE-Adapter_A_Lightweight_Plugin_Endowing_LLMs_with_the_Capability_to_Perform_Multimodal_Sentiment_Analysis_and_Emotion_Recognition",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Frozen-LLM+Adapter",
    "backbone_llm": "Qwen-1.8B / ChatGLM3-6B-base / LLaMA2-7B",
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Adds a lightweight text-guided adapter mapping visual and acoustic cues into emotion-aware pseudo-tokens for frozen LLMs.",
    "key_boundary_or_caveat": "Excerpt states 'four public English and Chinese datasets' without listing all 4; verify AAAI 2025 PDF and GitHub link."
  },
  {
    "id": "lin2026mgsi",
    "category": "C3",
    "secondary_categories": [],
    "title": "Multi-Granularity Sentiment Integration for LLM-Based Multimodal Sentiment Analysis",
    "authors": "Shanshan Lin, Yuesheng Wu, Chao Chen, Yizhe Yang, Zhihao Chen, Zexian Yang, Xiangwen Liao",
    "year": 2026,
    "venue": "NLPCC 2026 (Accepted) / arXiv",
    "status": "Accepted",
    "paper_url": "https://arxiv.org/abs/2608.16201",
    "arxiv_id": "2608.16201",
    "code_url": null,
    "paradigm": "Frozen-LLM+Adapter",
    "backbone_llm": "Frozen LLM (d=4096)",
    "non_text_encoders": "Pre-extracted audio (d=74) & visual (d=35)",
    "datasets": ["CMU-MOSI", "CH-SIMS", "CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Uses 3-scale temporal encoders, text-guided alignment, non-neutral supervision, and adaptive calibration to emit LLM pseudo-tokens.",
    "key_boundary_or_caveat": "Evaluates 4 benchmarks (4th benchmark name truncated in excerpt); uses legacy-dimension audio/visual features (74/35); code marked 'Request Code'."
  },
  {
    "id": "mvfa2026",
    "category": "C3",
    "secondary_categories": [],
    "title": "MVFA: A Multi-View Text-Guided Multimodal Fusion LLM Adapter for Sentiment Analysis and Emotion Recognition",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2609.06188v1",
    "arxiv_id": "2609.06188",
    "code_url": "https://github.com/Overwhelm1208/MVFA",
    "paradigm": "Frozen-LLM+Adapter",
    "backbone_llm": "Frozen LLM",
    "non_text_encoders": null,
    "datasets": ["CH-SIMSv2", "MELD", "CHERMA"],
    "alignment": "N/A",
    "one_line_contribution": "Constructs complementary text views to guide cross-modal interaction and compresses features via ENQF into a frozen LLM.",
    "key_boundary_or_caveat": "Authors list and exact backbone LLM name omitted in retrieved HTML excerpt."
  },
  {
    "id": "sentillm2026",
    "category": "C3",
    "secondary_categories": [],
    "title": "SentiLLM (full title not printed in retrieved excerpts)",
    "authors": null,
    "year": 2026,
    "venue": "ACM MM 2026 (Accepted) / arXiv",
    "status": "Accepted",
    "paper_url": "https://arxiv.org/abs/2607.27790",
    "arxiv_id": "2607.27790",
    "code_url": "https://github.com/especiallyW/SentiLLM",
    "paradigm": "Frozen-LLM+Adapter",
    "backbone_llm": "Qwen2.5-1.5B",
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS", "CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Combines contextual temporal encoding and dual-stream salience-context calibration to translate features into Qwen2.5-1.5B.",
    "key_boundary_or_caveat": "Full paper title and authors not printed in excerpts; reported Acc-2 Has-0/Non-0 type unspecified."
  },
  {
    "id": "zhao2026pap",
    "category": "C3",
    "secondary_categories": [],
    "title": "Prototype-as-Prompt: Multimodal Sentiment Prototypes Endowing Large Language Models the Capability to Perform Multimodal Sentiment Analysis",
    "authors": "Xianbing Zhao, Lan Luo, Hengyang Lu, Buzhou Tang",
    "year": 2026,
    "venue": "CVPR 2026 (Highlight)",
    "status": "Published",
    "paper_url": "https://cvpr.thecvf.com/virtual/2026/events/Highlights2026",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Frozen-LLM+Adapter",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Encodes multimodal sentiment prototypes as prompts to endow LLMs with multimodal sentiment analysis capability.",
    "key_boundary_or_caveat": "URL points to CVPR Highlights event page; exact CVF PDF URL, backbone, and benchmark tables not yet fetched."
  },
  {
    "id": "omnireadout2026",
    "category": "C3",
    "secondary_categories": ["C4", "C7"],
    "title": "Beyond Generative Decoding: Discriminative Hidden-State Readout from a Native Omni-Modal LLM for Multimodal Sentiment Analysis",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/abs/2606.05713",
    "arxiv_id": "2606.05713",
    "code_url": null,
    "paradigm": "Full-FT MLLM",
    "backbone_llm": "Native Omni-Modal LLM",
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Replaces generative decoding with discriminative hidden-state readout on a native omni-modal LLM for MSA.",
    "key_boundary_or_caveat": "Authors, exact omni backbone name, and benchmark numbers not visible in title-only abstract excerpt."
  },
  {
    "id": "guo2025lsma",
    "category": "C3",
    "secondary_categories": ["C7"],
    "title": "A Wander Through the Multimodal Landscape: Efficient Transfer Learning via Low-rank Sequence Multimodal Adapter",
    "authors": "Zirun Guo, Xize Cheng, Yangyang Wu, Tao Jin",
    "year": 2025,
    "venue": "AAAI 2025",
    "status": "Published",
    "paper_url": "https://openreview.net/profile?id=~Zirun_Guo1",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "PEFT/LoRA",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Introduces a low-rank sequence multimodal adapter for parameter-efficient multimodal transfer learning.",
    "key_boundary_or_caveat": "Verified via OpenReview author profile; exact benchmark scope beyond general multimodal transfer needs checking."
  },
  {
    "id": "meera2026",
    "category": "C3",
    "secondary_categories": ["C7"],
    "title": "MEERA: Multimodal experts for evidence routing and sparse LLM adaptation in sentiment analysis",
    "authors": null,
    "year": 2026,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "PEFT/LoRA",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Applies multimodal evidence routing with sparse expert LLM adaptation for sentiment analysis.",
    "key_boundary_or_caveat": "Referenced in secondary citations (May 2026); authors, venue, and URL require Pass 2 lookup."
  },
  {
    "id": "cheng2024emotionllama",
    "category": "C4",
    "secondary_categories": ["C5", "C9"],
    "title": "Emotion-LLaMA: Multimodal Emotion Recognition and Reasoning with Instruction Tuning",
    "authors": "Zebang Cheng et al. (9 authors)",
    "year": 2024,
    "venue": "NeurIPS 2024 / arXiv",
    "status": "Published",
    "paper_url": "https://arxiv.org/abs/2406.11161",
    "arxiv_id": "2406.11161",
    "code_url": "https://github.com/ZebangCheng/Emotion-LLaMA",
    "paradigm": "Full-FT MLLM",
    "backbone_llm": "Modified LLaMA",
    "non_text_encoders": "Emotion-specific audio & facial encoders",
    "datasets": ["MERR", "MER2023", "EMER", "DFEW"],
    "alignment": "Raw-Video",
    "one_line_contribution": "Releases MERR (28,618 coarse / 4,487 fine-grained) and unifies audio-visual-text emotion reasoning via instruction tuning.",
    "key_boundary_or_caveat": "Verified via 2406.11161v2 PDF mirror; targets ERC/MER & explanation rather than MOSI/MOSEI continuous intensity regression."
  },
  {
    "id": "lian2025affectgpt",
    "category": "C4",
    "secondary_categories": ["C9"],
    "title": "AffectGPT: A New Dataset, Model, and Benchmark for Emotion Understanding with Multimodal Large Language Models",
    "authors": "Zheng Lian et al.",
    "year": 2025,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Full-FT MLLM",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Uses multimodal generators to capture nuanced, compositional affective states beyond closed-label classifiers.",
    "key_boundary_or_caveat": "Exact venue, arXiv ID, and repo URL not captured in retrieved excerpts."
  },
  {
    "id": "emochat2025",
    "category": "C4",
    "secondary_categories": [],
    "title": "EmoChat",
    "authors": null,
    "year": 2025,
    "venue": "ACM MM 2025",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Full-FT MLLM",
    "backbone_llm": null,
    "non_text_encoders": "Action-Unit-aware encoder",
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Uses action-unit-aware dynamic multimodal encoding for fine-grained emotion understanding.",
    "key_boundary_or_caveat": "Listed via Awesome-MERG-with-LLMs; full title, authors, and URL need Pass 2 lookup."
  },
  {
    "id": "omniemotion",
    "category": "C4",
    "secondary_categories": [],
    "title": "Omni-Emotion",
    "authors": null,
    "year": null,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Full-FT MLLM",
    "backbone_llm": "Video MLLM",
    "non_text_encoders": "Facial & acoustic encoders",
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Extends video MLLMs with detailed facial and acoustic modeling for multimodal emotion analysis.",
    "key_boundary_or_caveat": "Full title, authors, year, and URL not retrieved."
  },
  {
    "id": "lightmer2026",
    "category": "C4",
    "secondary_categories": ["C5", "C7"],
    "title": "Light-MER (full title not printed in retrieved HTML excerpt)",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2607.12787v2",
    "arxiv_id": "2607.12787",
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": "Qwen3-0.6B (from 8B teacher)",
    "non_text_encoders": "Frozen face & audio encoders with gated temporal pooling",
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Distills an 8B teacher into Qwen3-0.6B using Sliced Wasserstein Distance and composite-reward GRPO across 9 benchmarks.",
    "key_boundary_or_caveat": "Exact title, authors, and per-dataset scores not included in retrieved HTML excerpt."
  },
  {
    "id": "xu2024secap",
    "category": "C4",
    "secondary_categories": [],
    "title": "Secap: Speech emotion captioning with large language model",
    "authors": "Yaoxun Xu, Hangting Chen, Jianwei Yu, Qiaochu Huang, Zhiyong Wu, et al.",
    "year": 2024,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Full-FT MLLM",
    "backbone_llm": null,
    "non_text_encoders": "Speech encoder",
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Generates natural-language speech emotion captions with a large language model.",
    "key_boundary_or_caveat": "Adjacent speech-only emotion captioning; cited via IJCAI 2026 survey & Awesome-Emotion-Reasoning."
  },
  {
    "id": "shangguan2026mulcotrd",
    "category": "C5",
    "secondary_categories": ["C7", "C8"],
    "title": "Resource-Limited Joint Multimodal Sentiment Reasoning and Classification via Chain-of-Thought Enhancement and Distillation",
    "authors": "Haonan Shangguan, Xiaocui Yang, Shi Feng, Daling Wang, Yifei Zhang, Feiliang Ren, Ge Yu",
    "year": 2026,
    "venue": "Findings of ACL 2026",
    "status": "Findings",
    "paper_url": "https://aclanthology.org/2026.findings-acl.784/",
    "arxiv_id": "2508.05234",
    "code_url": "https://github.com/123sghn/MulCoT-RD",
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": "Qwen2.5-VL-72B (teacher) / 7B (assistant) / 3B-Instruct (student, LoRA)",
    "non_text_encoders": "Native Qwen2.5-VL vision encoder",
    "datasets": ["MVSA-Single", "MVSA-Multiple", "Twitter-2015", "Twitter-2017"],
    "alignment": "Image-Text",
    "one_line_contribution": "Uses a Teacher-Assistant-Student pipeline to distill multimodal CoT sentiment rationales into a 3B model for JMSRC.",
    "key_boundary_or_caveat": "Image-text MSA/MASC only (not video-audio-text); shared test splits lack gold CoT references for reasoning evaluation."
  },
  {
    "id": "luo2026msathinker",
    "category": "C5",
    "secondary_categories": [],
    "title": "MSA-Thinker: Discrimination-Calibration Reasoning with Hint-Guided Reinforcement Learning for Multimodal Sentiment Analysis",
    "authors": "Miaosen Luo, Zhenhao Yang, Jieshen Long, Jinghu Sun, Yichu Liu, Sijie Mai",
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2604.00013v1",
    "arxiv_id": "2604.00013",
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CH-SIMS", "CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Applies Hint-GRPO combining early polarity tags and continuous score rewards to stabilize CoT-based MSA and cross-domain transfer.",
    "key_boundary_or_caveat": "Model backbone name and complete ID/OOD tables not visible; tracker shows Mar 10 date vs 2604 arXiv ID."
  },
  {
    "id": "zhu2026frsr",
    "category": "C5",
    "secondary_categories": ["C7"],
    "title": "Fast Retrieval and Slow Reasoning for Explainable Multimodal Sentiment Analysis",
    "authors": "Aoqiang Zhu, Min Hu, Yan Xing",
    "year": 2026,
    "venue": "Findings of ACL 2026",
    "status": "Findings",
    "paper_url": "https://www.scholar-inbox.com/paper/Zhu2026Findings_of_ACL_Fast_Retrieval_and_Slow",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": "Conv1D / salience retrieval",
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Combines fast top-K cue retrieval with slow learnable reasoning-token fusion (111.3M params, 2.18x faster than LNLN).",
    "key_boundary_or_caveat": "Dual-process neural architecture (111.3M params), not an autoregressive LLM; ACL Anthology direct URL not retrieved."
  },
  {
    "id": "han_merr1",
    "category": "C5",
    "secondary_categories": [],
    "title": "MER-R1: Multimodal Emotion Reasoning via Slow-Fast Thinking Synergy",
    "authors": "Zhiyuan Han, Beier Zhu, Wenwen Tong, Chengwei Qin, Xinyi Wang, et al.",
    "year": null,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Explores slow-fast thinking synergy for multimodal emotion reasoning.",
    "key_boundary_or_caveat": "Year, venue, URL, and datasets not printed in retrieved secondary listing."
  },
  {
    "id": "lian2025affectgptr1",
    "category": "C5",
    "secondary_categories": ["C4"],
    "title": "AffectGPT-R1 (full subtitle not printed in retrieved excerpts)",
    "authors": "Zheng Lian et al.",
    "year": 2025,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Optimizes subjective multimodal emotion reasoning via RL with emotion-set rewards.",
    "key_boundary_or_caveat": "Exact full subtitle, arXiv ID, and metrics not returned in retrieved excerpts."
  },
  {
    "id": "wu2026facialr1",
    "category": "C5",
    "secondary_categories": ["C4"],
    "title": "Facial-R1: Aligning reasoning and recognition for facial emotion analysis",
    "authors": "Jiulong Wu, Yucheng Shen, Lingyong Yan, Haixin Sun, et al.",
    "year": 2026,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": "Facial encoder",
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Aligns reasoning and recognition for facial emotion analysis.",
    "key_boundary_or_caveat": "Adjacent facial emotion task; cited via IJCAI 2026 survey without direct URL."
  },
  {
    "id": "zhao2026emotionreasoner",
    "category": "C5",
    "secondary_categories": [],
    "title": "EmotionReasoner: Emotion-explanation-oriented reinforcement learning for explainable multimodal emotion recognition",
    "authors": "Sicheng Zhao, Hongrui Zhang, Daiqing Wu, et al.",
    "year": 2026,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Applies emotion-explanation-oriented reinforcement learning for explainable multimodal emotion recognition.",
    "key_boundary_or_caveat": "Cited via IJCAI 2026 survey; venue/arXiv/metrics require Pass 2 verification."
  },
  {
    "id": "rha2026erv",
    "category": "C5",
    "secondary_categories": ["C9"],
    "title": "Emotion-coherent reasoning for multimodal llms via emotional rationale verifier",
    "authors": "Hyeongseop Rha, Jeong Hun Yeo, Yeonju Kim, et al.",
    "year": 2026,
    "venue": "AAAI 2026",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Introduces an emotional rationale verifier for emotion-coherent reasoning in multimodal LLMs.",
    "key_boundary_or_caveat": "Cited via IJCAI 2026 survey; OJS URL and quantitative results not yet fetched."
  },
  {
    "id": "acer2026",
    "category": "C5",
    "secondary_categories": ["C8"],
    "title": "ACER (full title not printed in retrieved HTML excerpt)",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2612.00684v1",
    "arxiv_id": "2612.00684",
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": "Offline LLM/MLLM teacher (student backbone not printed)",
    "non_text_encoders": null,
    "datasets": ["Twitter-2015", "Twitter-2017"],
    "alignment": "Image-Text",
    "one_line_contribution": "Uses offline LLM/MLLM teachers for structured aspect evidence annotation, hitting 74.6/75.4 F1 on Twitter-15/17.",
    "key_boundary_or_caveat": "Exact title, authors, and student architecture not visible in retrieved HTML excerpt."
  }
]
```

### 3.3 `data/papers_part2.json`（C6–C9，共 33 篇）

以下 JSON 数组对应 C6–C9 的 33 篇已核验条目，其字段来源分别对应：C6 鲁棒性、缺失模态与语言捷径 ，C7 效率、TTA、校准与持续学习 ，C8 MABSA 与图文情感 ，以及 C9 评估批评与基准 。

```json
[
  {
    "id": "cover2026",
    "category": "C6",
    "secondary_categories": ["C9"],
    "title": "Words Speak Louder? Exploring the Language Shortcut of LLM-Driven Incomplete Multimodal Learning",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/abs/2611.20349",
    "arxiv_id": "2611.20349",
    "code_url": "https://peacelwh.github.io/CoVeR/",
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS", "CH-SIMSv2", "MR-Bench-A", "MR-Bench-H"],
    "alignment": "N/A",
    "one_line_contribution": "Introduces MR-Bench-A/H to diagnose language shortcuts and CoVeR, cutting text-added errors (30.1% vs 32.2% LLM-Fusion).",
    "key_boundary_or_caveat": "Robust mode exhibits an LS/NS trade-off (+1.3 pts LS at -8.8 pts NS); code_url is project page; 8 authors omitted in excerpt."
  },
  {
    "id": "tie2026",
    "category": "C6",
    "secondary_categories": ["C3"],
    "title": "TIE: Text-Bounded Incremental Evidence Migration for LLM-Based Multimodal Affective Computing",
    "authors": null,
    "year": 2026,
    "venue": "ICLR 2027 Submission (#17091, OpenReview)",
    "status": "Under Review",
    "paper_url": "https://openreview.net/forum?id=Gf4dfX40D4",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": null,
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Proposes text-bounded incremental evidence migration and empirically analyzes text-prior reinforcement in LLM-based affective computing.",
    "key_boundary_or_caveat": "Double-blind under review (ICLR 2027); authors, exact paradigm/adapter design, datasets, and scores unavailable."
  },
  {
    "id": "xu2026molan",
    "category": "C6",
    "secondary_categories": [],
    "title": "MoLAN: A Unified Modality-Aware Noise Dynamic Editing Framework for Multimodal Sentiment Analysis",
    "authors": "Xingle Xu, YongKang Liu, Dexian Cai, Shi Feng, Xiaocui Yang, Daling Wang, Yifei Zhang",
    "year": 2026,
    "venue": "Findings of ACL 2026 (pp. 24480-24495)",
    "status": "Findings",
    "paper_url": "https://aclanthology.org/2026.findings-acl.1225/",
    "arxiv_id": "2508.09145",
    "code_url": "https://github.com/betterfly123/MoLAN-Framework",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": "Same encoders as Tsai et al. 2019 / prior MSA",
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Performs modality-aware block partitioning and dynamic denoising editing; MoLAN+ adds noise-suppressed cross-attention and contrastive learning.",
    "key_boundary_or_caveat": "Semantic Scholar shows a conflicting ICASSP 2026 index; abstract states 'five models' while contributions state 'seven models'."
  },
  {
    "id": "cmpl2026",
    "category": "C6",
    "secondary_categories": ["C3"],
    "title": "Contrastive Mixed Prompt Learning for Incomplete Multimodal Sentiment Analysis with Unseen Modality Combination",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/pdf/2608.20019",
    "arxiv_id": "2608.20019",
    "code_url": null,
    "paradigm": "PEFT/LoRA",
    "backbone_llm": "LLM (prompt-conditioned)",
    "non_text_encoders": "Pre-trained audio/visual tools + adaptive average pooling",
    "datasets": ["CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Defines IMSAUMC (unseen modality combinations) and combines mixed prompts with three prompt contrastive losses.",
    "key_boundary_or_caveat": "Authors list, LLM backbone name, alignment setting, and full dataset list/metrics not visible in excerpt."
  },
  {
    "id": "he2026ucea",
    "category": "C6",
    "secondary_categories": [],
    "title": "Uncertainty-Calibrated Elastic Alignment for Multimodal Sentiment Analysis with Missing Modalities",
    "authors": "Kang He, Yuzhe Ding, Rao Fu, Yukang Feng, Kaipeng Zhang, Yiming Liu, et al.",
    "year": 2026,
    "venue": "Findings of ACL 2026 (pp. 5268-5288)",
    "status": "Findings",
    "paper_url": "https://aclanthology.org/2026.findings-acl.260.pdf",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Proposes uncertainty-calibrated elastic alignment for MSA under missing modalities.",
    "key_boundary_or_caveat": "Critiques LLM-MSA methods for assuming complete inputs; exact results table not extracted."
  },
  {
    "id": "huang2026rcap",
    "category": "C6",
    "secondary_categories": [],
    "title": "Recovering Coherent Affective Patterns: Addressing Modality Missing in Multimodal Sentiment Analysis",
    "authors": "Huiting Huang, Tieliang Gong, Kai He, Wen Wen, Weizhan Zhang, Mengling Feng",
    "year": 2026,
    "venue": "AAAI 2026 (40(26): 21957-21965)",
    "status": "Published",
    "paper_url": "https://ojs.aaai.org/index.php/AAAI/article/view/39349",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Recovers coherent affective patterns to address missing modalities in multimodal sentiment analysis.",
    "key_boundary_or_caveat": "Author homepage marks 'Code' available, but direct GitHub URL was not captured."
  },
  {
    "id": "he2026ebmc",
    "category": "C6",
    "secondary_categories": [],
    "title": "Enhance-then-Balance Modality Collaboration for Robust Multimodal Sentiment Analysis",
    "authors": "He et al.",
    "year": 2026,
    "venue": "CVPR 2026",
    "status": "Published",
    "paper_url": "https://openaccess.thecvf.com/content/CVPR2026/papers/He_Enhance-then-Balance_Modality_Collaboration_for_Robust_Multimodal_Sentiment_Analysis_CVPR_2026_paper.pdf",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "IEMOCAP"],
    "alignment": "N/A",
    "one_line_contribution": "Enhances then balances modality collaboration for MSA, ERC, and missing-modality settings (50.34% MOSI / 57.32% MOSEI Acc-7).",
    "key_boundary_or_caveat": "Paper prose claims +1.89% MOSI / +1.1% MOSEI vs Semi-IIN, yet parenthetical gaps are 3.84 pts (50.34 vs 46.50) and 1.43 pts (57.32 vs 55.89)."
  },
  {
    "id": "guo2024mplmm",
    "category": "C6",
    "secondary_categories": ["C3"],
    "title": "Multimodal Prompt Learning with Missing Modalities for Sentiment Analysis and Emotion Recognition",
    "authors": "Zirun Guo, Tao Jin",
    "year": 2024,
    "venue": "ACL 2024",
    "status": "Published",
    "paper_url": "https://openreview.net/search?term=~Zirun_Guo1&content=authors&group=all&source=forum&sort=cdate:desc",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "PEFT/LoRA",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Applies multimodal prompt learning to handle missing modalities in sentiment analysis and emotion recognition.",
    "key_boundary_or_caveat": "Direct ACL Anthology URL and metrics table not retrieved in sweep."
  },
  {
    "id": "midas2026",
    "category": "C6",
    "secondary_categories": [],
    "title": "MIDAS: Mutual Information Disentanglement With Uncertainty-Aware Fusion for Incomplete Multimodal Sentiment Analysis",
    "authors": null,
    "year": 2026,
    "venue": "IEEE TPAMI (Nov 2026)",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Combines mutual information disentanglement with uncertainty-aware fusion for incomplete MSA.",
    "key_boundary_or_caveat": "Cited via ResearchGate feed; IEEE Xplore URL, authors, and metrics require Pass 2 verification."
  },
  {
    "id": "liu2026fine",
    "category": "C6",
    "secondary_categories": [],
    "title": "FINE: Factorized Multimodal Sentiment Analysis via Mutual INformation Estimation",
    "authors": "Yadong Liu, Shangfei Wang",
    "year": 2026,
    "venue": "AAAI 2026 (40(3): 1955-1963)",
    "status": "Published",
    "paper_url": "https://ojs.aaai.org/index.php/AAAI/article/view/37176",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Factorizes multimodal sentiment representations using mutual information estimation.",
    "key_boundary_or_caveat": "Experimental metrics and code URL not visible in citation-only excerpt."
  },
  {
    "id": "semmsa2026",
    "category": "C6",
    "secondary_categories": [],
    "title": "SemMSA: Latent Semantic-Aided Robust Multimodal Sentiment Analysis with Incomplete Data",
    "authors": null,
    "year": 2026,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/peacelwh/SemMSA",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Uses latent semantics and instance-level spectral separation constraints to mitigate representation collapse under incomplete MSA data.",
    "key_boundary_or_caveat": "Authors, venue, and paper URL not captured; repo README shows partial MISA baseline metrics."
  },
  {
    "id": "cmc2025",
    "category": "C6",
    "secondary_categories": ["C9"],
    "title": "CMC (full title not printed in retrieved HTML excerpt)",
    "authors": null,
    "year": 2025,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2510.20256v1",
    "arxiv_id": "2510.20256",
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": "COVAREP, Facet, OpenFace",
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS", "CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Splits CH-SIMS/v2 test sets into semantic consistent (Dmsc) vs inconsistent (Dmsi) subsets and applies softmax modality consensus.",
    "key_boundary_or_caveat": "arXiv v1 describes CMC whereas unversioned HTML excerpt mentions UMC — verify version history before citing."
  },
  {
    "id": "qamoe2026",
    "category": "C6",
    "secondary_categories": [],
    "title": "QA-MoE: Towards a Continuous Reliability Spectrum with Quality-Aware Mixture of Experts for Robust Multimodal Sentiment Analysis",
    "authors": null,
    "year": 2026,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Models a continuous reliability spectrum via quality-aware mixture of experts for robust MSA.",
    "key_boundary_or_caveat": "Listed in laugustyniak/awesome-sentiment-analysis (Jul 2026) and ResearchGate (Apr 2026); URL/authors missing."
  },
  {
    "id": "liu_fsrf",
    "category": "C6",
    "secondary_categories": [],
    "title": "FSRF: Factorization-guided Semantic Recovery for Incomplete Multimodal Sentiment Analysis",
    "authors": "Ziyang Liu, Pengjunfei Chu, Shuming Dong, Chen Zhang, Mingcheng Li, Jin Wang",
    "year": null,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Applies factorization-guided semantic recovery for incomplete multimodal sentiment analysis.",
    "key_boundary_or_caveat": "Year, venue, and paper URL not printed in Scholar Inbox related-paper listing."
  },
  {
    "id": "guo2025ttamsa",
    "category": "C7",
    "secondary_categories": ["C6"],
    "title": "Bridging the Gap for Test-Time Multimodal Sentiment Analysis",
    "authors": "Zirun Guo, Tao Jin, Wenlong Xu, Wang Lin, Yangyang Wu",
    "year": 2025,
    "venue": "AAAI 2025",
    "status": "Published",
    "paper_url": "https://openreview.net/profile?id=~Zirun_Guo1",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Training-Free/TTA",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Targets test-time adaptation for multimodal sentiment analysis.",
    "key_boundary_or_caveat": "Direct AAAI OJS URL, adaptation latency, and numerical metrics not yet fetched."
  },
  {
    "id": "guo2025smoothingshift",
    "category": "C7",
    "secondary_categories": ["C6"],
    "title": "Smoothing the Shift: Towards Stable Test-Time Adaptation under Complex Multimodal Noises",
    "authors": "Zirun Guo, Tao Jin",
    "year": 2025,
    "venue": "ICLR 2025 (Poster)",
    "status": "Published",
    "paper_url": "https://openreview.net/search?term=~Zirun_Guo1&content=authors&group=all&source=forum&sort=cdate:desc",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Training-Free/TTA",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Stabilizes multimodal test-time adaptation under complex multimodal noises.",
    "key_boundary_or_caveat": "General multimodal TTA adjacent to MSA; OpenReview forum ID not printed in profile listing."
  },
  {
    "id": "guo2025continualprompt",
    "category": "C7",
    "secondary_categories": ["C6"],
    "title": "Efficient Prompting for Continual Adaptation to Missing Modalities",
    "authors": "Zirun Guo, Shulei Wang, Wang Lin, Weicai Yan, Yangyang Wu, Tao Jin",
    "year": 2025,
    "venue": "NAACL 2025 (Long Papers)",
    "status": "Published",
    "paper_url": "https://openreview.net/profile?id=~Zirun_Guo1",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Continual",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Uses efficient prompting for continual adaptation to missing modalities.",
    "key_boundary_or_caveat": "AIA/BWT metrics and exact MSA benchmark coverage require direct PDF inspection."
  },
  {
    "id": "he2026mmtta",
    "category": "C7",
    "secondary_categories": [],
    "title": "Decoupling Stability and Plasticity for Multi-Modal Test-Time Adaptation",
    "authors": "Yongbo He, Zirun Guo, Tao Jin",
    "year": 2026,
    "venue": "CVPR 2026",
    "status": "Published",
    "paper_url": "https://openreview.net/profile?id=~Zirun_Guo1",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Training-Free/TTA",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Decouples stability and plasticity for multi-modal test-time adaptation.",
    "key_boundary_or_caveat": "General MM-TTA directly transferable to streaming MSA; CVF PDF URL not retrieved."
  },
  {
    "id": "wu2026emocaliber",
    "category": "C7",
    "secondary_categories": ["C5", "C9"],
    "title": "Emocaliber: Advancing reliable visual emotion comprehension via confidence verbalization and calibration",
    "authors": "Daiqing Wu, Dongbao Yang, Can Ma, Yu Zhou",
    "year": 2026,
    "venue": "Pattern Recognition 2026",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Training-Free/TTA",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Advances reliable visual emotion comprehension via confidence verbalization and calibration.",
    "key_boundary_or_caveat": "Visual emotion comprehension scope; cited via IJCAI 2026 survey."
  },
  {
    "id": "cosa2026",
    "category": "C7",
    "secondary_categories": ["C3"],
    "title": "Cooperative Sentiment Agents for Multimodal Sentiment Analysis",
    "authors": null,
    "year": 2026,
    "venue": "IEEE TAFFC (PrePrints, pp. 1-15)",
    "status": "Accepted",
    "paper_url": "https://store.computer.org/csdl/journal/ta/5555/01/11814058/2lHVfeDDdxm",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": null,
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Introduces Co-SA cooperative sentiment agents that elucidate evolving modality significance over time.",
    "key_boundary_or_caveat": "DOI 10.1109/TAFFC.2026.3752087; authors, training regime (paradigm), and metrics not displayed in IEEE Store preview."
  },
  {
    "id": "xiong2026gsb",
    "category": "C7",
    "secondary_categories": ["C6"],
    "title": "Geometry-based Schrödinger Bridges for Trustworthy Multimodal Fusion",
    "authors": "Jiayu Xiong, Jing Wang, Qi Zhang, Wanlong Wang, Jun Xue",
    "year": 2026,
    "venue": "ICML 2026",
    "status": "Published",
    "paper_url": "https://openreview.net/profile?id=~Jun_Xue1",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Applies geometry-based Schrödinger bridges for trustworthy multimodal fusion.",
    "key_boundary_or_caveat": "General trustworthy multimodal fusion from MSA-active lab; check dataset coverage in Pass 2."
  },
  {
    "id": "eanet2026",
    "category": "C8",
    "secondary_categories": ["C6"],
    "title": "EaNet (full title not printed in IEEE CSDL preview)",
    "authors": null,
    "year": 2026,
    "venue": "IEEE TAFFC 2026",
    "status": "Published",
    "paper_url": "https://www.computer.org/csdl/journal/ta/2026/01/11175556/2adNCgmbP0I",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["Twitter-2015", "Twitter-2017"],
    "alignment": "Image-Text",
    "one_line_contribution": "Targets implicit aspects in MABSA and reports smallest robustness drop vs VLP-MABSA on Twitter-15/17.",
    "key_boundary_or_caveat": "Full title, authors, and clean absolute F1 table not exposed in CSDL preview."
  },
  {
    "id": "madsc2026",
    "category": "C8",
    "secondary_categories": ["C6"],
    "title": "MADSC (full title not printed in ORO PDF excerpt)",
    "authors": null,
    "year": 2026,
    "venue": "Accepted (ORO repository)",
    "status": "Accepted",
    "paper_url": "https://oro.open.ac.uk/109854/9/MADSC_accepted_ORO.pdf",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": "Box-mediated visual grounding",
    "datasets": ["Twitter-2015", "Twitter-2017"],
    "alignment": "Image-Text",
    "one_line_contribution": "Uses box-mediated visual grounding and confidence calibration to gate unreliable visual cues across MATE, MABSA, and JMASA.",
    "key_boundary_or_caveat": "Full title, venue name, and numerical scores not visible in PDF excerpt."
  },
  {
    "id": "semcap_mabsa",
    "category": "C8",
    "secondary_categories": ["C5"],
    "title": "Enhanced Multimodal Aspect-Based Sentiment Analysis by LLM-Generated Rationales",
    "authors": null,
    "year": null,
    "venue": null,
    "status": "Published",
    "paper_url": "https://www.researchgate.net/publication/393324064_Enhanced_Multimodal_Aspect-Based_Sentiment_Analysis_by_LLM-Generated_Rationales",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["Twitter-2015", "Twitter-2017"],
    "alignment": "Image-Text",
    "one_line_contribution": "Introduces SemCap using LLM-generated rationales for multimodal aspect-based sentiment analysis.",
    "key_boundary_or_caveat": "Authors, publication year, venue, and benchmark F1 scores not visible in ResearchGate preview."
  },
  {
    "id": "symmetry2026lvlm",
    "category": "C8",
    "secondary_categories": ["C2", "C3"],
    "title": "Parameter-Efficient LVLM Adaptation for MABSA (Symmetry 2026, full title not printed)",
    "authors": null,
    "year": 2026,
    "venue": "Symmetry 2026 (18(9): 1467)",
    "status": "Published",
    "paper_url": "https://www.mdpi.com/2073-8994/18/9/1467",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "PEFT/LoRA",
    "backbone_llm": "Qwen2.5-7B-Instruct / Gemma-2-9B-IT (text-only) + LVLMs",
    "non_text_encoders": null,
    "datasets": ["Twitter-2015", "Twitter-2017", "MASAD"],
    "alignment": "Image-Text",
    "one_line_contribution": "Evaluates QLoRA fine-tuning and in-context learning on LLMs/LVLMs across Twitter-2015, Twitter-2017, and binary MASAD.",
    "key_boundary_or_caveat": "Exact article title, authors, and Table 3/4 scores not printed in excerpt."
  },
  {
    "id": "yu2026dimabsa",
    "category": "C8",
    "secondary_categories": ["C9"],
    "title": "SemEval-2026 Task 3: Dimensional Aspect-Based Sentiment Analysis (DimABSA)",
    "authors": "Liang-Chih Yu et al. (17 authors)",
    "year": 2026,
    "venue": "SemEval-2026 (pp. 3753-3778)",
    "status": "Published",
    "paper_url": "https://aclanthology.org/2026.semeval-1.452/",
    "arxiv_id": "2604.07066",
    "code_url": "https://www.codabench.org/competitions/10918/",
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": "Organizer baselines: Kimi-K2 Thinking, QLoRA Qwen-3 14B",
    "non_text_encoders": null,
    "datasets": ["DimABSA-2026"],
    "alignment": "N/A",
    "one_line_contribution": "Shared task extending ABSA to continuous valence-arousal [1,9] regression/extraction (cF1) across 6 languages.",
    "key_boundary_or_caveat": "TEXT-ONLY adjacent benchmark (NOT multimodal image/video/audio)."
  },
  {
    "id": "dimasr2026xlmr",
    "category": "C8",
    "secondary_categories": ["C2", "C9"],
    "title": "SemEval-2026 Task 3 Track A Subtask 1 System & LLM Comparison (arXiv:2604.08923)",
    "authors": null,
    "year": 2026,
    "venue": "arXiv / SemEval-2026",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2604.08923v1",
    "arxiv_id": "2604.08923",
    "code_url": "https://github.com/tongwu17/SemEval-2026-Task3-Track-A",
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": "XLM-RoBERTa-base vs Kimi-K2 Thinking / QLoRA Qwen-3 14B",
    "non_text_encoders": null,
    "datasets": ["DimABSA-2026"],
    "alignment": "N/A",
    "one_line_contribution": "Shows fine-tuned XLM-R beats few-shot LLMs and organizer LLM baselines by 31-63% relative on continuous VA regression.",
    "key_boundary_or_caveat": "TEXT-ONLY adjacent evidence showing LLM weakness on fine-grained negative valence regression."
  },
  {
    "id": "narendiran_gcmf",
    "category": "C8",
    "secondary_categories": [],
    "title": "Contrastive and Attention-Based Multimodal Fusion: Detecting Negative Memes Through Diverse Fusion Strategies",
    "authors": "S. Narendiran et al.",
    "year": null,
    "venue": null,
    "status": "Published",
    "paper_url": "https://www.researchgate.net/publication/395815306_Contrastive_and_Attention-Based_Multimodal_Fusion_Detecting_Negative_Memes_Through_Diverse_Fusion_Strategies",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Image-Text",
    "one_line_contribution": "Uses learnable gated fusion (GCMF) and contrastive loss to dynamically balance meme image and text sentiment cues.",
    "key_boundary_or_caveat": "Publication year, venue, and dataset stats not shown in excerpt."
  },
  {
    "id": "emotionhallucer2026",
    "category": "C9",
    "secondary_categories": ["C5"],
    "title": "Emotionhallucer: Evaluating emotion hallucinations in multimodal large language models",
    "authors": null,
    "year": 2026,
    "venue": "ICLR 2026",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Evaluates emotion hallucinations in multimodal large language models.",
    "key_boundary_or_caveat": "Cited via IJCAI 2026 survey; authors and OpenReview URL require Pass 2 fetch."
  },
  {
    "id": "merbench",
    "category": "C9",
    "secondary_categories": [],
    "title": "MERBench: A Unified Evaluation Benchmark for Multimodal Emotion Recognition",
    "authors": null,
    "year": null,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/zeroqiaoba/mertools",
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["MER2023"],
    "alignment": "Raw-Video",
    "one_line_contribution": "Provides a unified evaluation benchmark for multimodal emotion recognition bundled in zeroQiaoba/MERTools.",
    "key_boundary_or_caveat": "Categorical MER benchmark rather than CMU-MOSI/MOSEI continuous MSA; exact year/venue omitted in excerpt."
  },
  {
    "id": "jia2026conflict",
    "category": "C9",
    "secondary_categories": ["C6"],
    "title": "Benchmarking Multimodal Knowledge Conflict for Large Multimodal Models",
    "authors": "Yifan Jia et al.",
    "year": 2026,
    "venue": "AAAI 2026",
    "status": "Published",
    "paper_url": "https://openreview.net/search?term=~Heng-yang_Lu1&content=authors&group=all&source=forum&sort=cdate:desc",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Evaluates multimodal knowledge conflict for large multimodal models (adjacent diagnostic lens for conflicting MSA).",
    "key_boundary_or_caveat": "General LMM conflict benchmark rather than sentiment-specific corpus; exact modality pair not printed."
  },
  {
    "id": "fan2025mlcl",
    "category": "C9",
    "secondary_categories": ["C6"],
    "title": "Multi-Level Contrastive Learning: Hierarchical Alleviation of Heterogeneity in Multimodal Sentiment Analysis",
    "authors": "Cunhang Fan, Kang Zhu, Jianhua Tao, Guofeng Yi, Jun Xue, Zhao Lv",
    "year": 2025,
    "venue": "IEEE TAFFC 2025",
    "status": "Published",
    "paper_url": "https://openreview.net/profile?id=~Jun_Xue1",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Hierarchically alleviates heterogeneity in multimodal sentiment analysis via multi-level contrastive learning.",
    "key_boundary_or_caveat": "IEEE Xplore URL and benchmark table not fetched."
  },
  {
    "id": "msmsasm",
    "category": "C9",
    "secondary_categories": ["C2", "C8"],
    "title": "Multimodal Social Media Sentiment Analysis Methods under Small Samples",
    "authors": null,
    "year": null,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/ttrikn/MSMSA-SM",
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["MSMSA-SM-Dataset"],
    "alignment": "N/A",
    "one_line_contribution": "Releases small-sample social media MSA datasets and training code.",
    "key_boundary_or_caveat": "Authors, year, venue, exact modality combination, and dataset scale not visible in GitHub README excerpt."
  }
]
```

## Module 4：标准化排行榜与实验结果（严格按协议分表）

本次检索未从各论文原文 PDF 中获取到完整的 `Aligned` 与 `Unaligned` 并排主表（特别是 `Self-MM`、`MISA`、`MMIM`、`ALMT`、`MSE-Adapter`、`MGSI` 在 `CMU-MOSI`/`CMU-MOSEI` 上的完整多列数据）；为严格遵守不混排协议、不插值原则，凡来源未显式声明对齐方式或 `Has-0`/`Non-0` 口径的单元格统一标记 `N/A（来源未明示）`，待 Pass 2 对照原文表格逐列拆分 。

### 4.1 CMU-MOSI 已核验结果（视频-音频-文本）

| Model | Paper (Year/Venue) | Backbone / Features | Paradigm | Aligned/Unaligned | Acc-2 (Has-0 / Non-0) | F1 (Has-0 / Non-0) | Acc-5 / Acc-7 | MAE ↓ | Corr ↑ | Seed | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MulT | EMNLP Findings 2026 引用表 | `N/A` | Classic-Bridge | `N/A`（未明示） | `— / 83.0`（按常规 `/` 顺序推定 Non-0，原摘录无表头注脚） | `— / 82.8`（同左） | Acc-7: `40.00` | `0.871` | `0.698` | `N/A` | |
| MulT | CVPR 2026 EBMC Table 1（引自 [70]） | `N/A` | Classic-Bridge | `N/A`（未明示） | `79.51 / 80.47`（顺序待核原表） | `79.46 / 80.49` | Acc-7: `36.74`（列位待核原表 PDF） | `N/A` | `N/A` | `N/A` | |
| MEMMI | Applied Sciences（年份 `null`） | 语音/OpenFace 等（据正文） | Classic-Bridge | `N/A`（未明示） | `82.86`（口径未标明） | `84.60`（口径未标明） | Acc-7: `45.91` | `0.734` | `0.790` | `N/A` | |
| HTRN | Entropy 2025, 27:834 | `N/A` | Classic-Bridge | `N/A`（正文泛称 aligned） | `86.3%`（口径未标明） | `N/A` | `N/A` | `N/A` | `N/A` | `N/A` | |
| TDGN | PLOS ONE 2026 | `N/A` | Classic-Bridge | `N/A`（未明示） | `85.28%`（消融基准；去 T→V 后降至 `80.04%`） | `N/A` | `N/A` | `N/A` | `N/A` | `N/A` | |
| LA-GCA-UOT | Entropy 2026, 28(10):1062 | `N/A` | Classic-Bridge | `N/A`（未明示） | `N/A` | `N/A` | Acc-5: `55.4` | `0.708` | `N/A` | `N/A`（SIMS 为 3 seeds） | |
| EBMC | CVPR 2026 | `N/A` | Classic-Bridge | `N/A`（未明示） | `N/A` | `N/A` | Acc-7: `50.34%`（对比 Semi-IIN `46.50%`） | `N/A` | `N/A` | `N/A` | |
| SentiLLM | ACM MM 2026 / `arXiv:2607.27790` | Qwen2.5-1.5B + 预提特征 | Frozen-LLM+Adapter | `N/A`（未明示） | `89.02%`（口径未标明） | `N/A` | Acc-7: `48.68%` | `N/A` | `N/A` | `N/A` | |

*异常审计警示*：同为 `MulT` 基线，在 `CMU-MOSI` 上出现 `83.0` 与 `79.51/80.47` 的显著落差；`EBMC` 正文声称在 MOSI 上超越 `Semi-IIN` “1.89%”、在 MOSEI 上超越 “1.1%”，但括号给出的数值差分别是 `3.84` 个百分点（`50.34% vs. 46.50%`）与 `1.43` 个百分点（`57.32% vs. 55.89%`），需在 Pass 2 核查原文表格。

### 4.2 CMU-MOSEI 已核验结果（视频-音频-文本）

| Model | Paper (Year/Venue) | Backbone / Features | Paradigm | Aligned/Unaligned | Acc-2 (Has-0 / Non-0) | F1 (Has-0 / Non-0) | Acc-7 ↑ | MAE ↓ | Corr ↑ | Seed | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MulT | EMNLP Findings 2026 引用表 | `N/A` | Classic-Bridge | `N/A`（未明示） | `81.15 / —`（按常规 `/` 顺序推定 Has-0，原摘录无注脚） | `N/A` | `52.84` | `0.559` | `0.733` | `N/A` | |
| MEMMI | Applied Sciences（年份 `null`） | 语音/OpenFace 等 | Classic-Bridge | `N/A`（未明示） | `83.69`（口径未标明） | `86.02`（口径未标明） | `54.17` | `0.526` | `0.779` | `N/A` | |
| HTRN | Entropy 2025, 27:834 | `N/A` | Classic-Bridge | `N/A` | `86.7%`（口径未标明） | `N/A` | `N/A` | `N/A` | `N/A` | `N/A` | |
| KD-MSA | Symmetry 2025, 17(9):1401 | `N/A` | Classic-Bridge | `N/A` | `N/A` | `85.89%`（对比 BBFN `85.56%`、MMIM `85.26%`） | `N/A` | `0.5299` | `N/A` | `N/A` | |
| EBMC | CVPR 2026 | `N/A` | Classic-Bridge | `N/A` | `N/A` | `N/A` | `57.32%`（对比 Semi-IIN `55.89%`） | `N/A` | `N/A` | `N/A` | |

### 4.3 CH-SIMS 与 CH-SIMSv2 已核验结果（中文视频-音频-文本）

| Dataset | Model | Paper (Year/Venue) | Backbone / Paradigm | Acc-2 ↑ | Acc-3 ↑ | Acc-5 ↑ | F1 ↑ | MAE ↓ | Corr ↑ | Seed | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CH-SIMS | MEMMI | Applied Sciences | Classic-Bridge | `77.68` | `66.52` | `41.88` | `77.85` | `0.450` | `0.594` | `N/A` | |
| CH-SIMS | HTRN | Entropy 2025, 27:834 | Classic-Bridge | `80.3%` | `N/A` | `N/A` | `N/A` | `N/A` | `N/A` | `N/A` | |
| CH-SIMSv2 | CVAE-AIMS | 引用表摘录（年份 `null`） | Classic-Bridge | `N/A` | `N/A` | `N/A` | `N/A` | `N/A` | `0.709` | `N/A` | |
| CH-SIMSv2 | MVFA | `arXiv:2609.06188`（2026-09） | Frozen-LLM+Adapter | `84.62%` | `N/A` | `N/A` | `84.59%` | `N/A` | `N/A` | `N/A` | |

### 4.4 Twitter-2015 与 Twitter-2017（图文 MABSA 与 MASC 严格分表）

以下两组任务指标不可混排：`End-to-End MABSA` 同时评测方面抽取与情感分类（`P / R / F1`），而 `MASC` 给定黄金方面词仅评测极性分类（`Acc / Macro-F1`）。

**表 4.4A：End-to-End MABSA（JMASA，P / R / F1，来源 ACER `arXiv:2612.00684v1` ）**

| Model | Year / Type | Twitter-2015 P | Twitter-2015 R | Twitter-2015 F1 | Twitter-2017 P | Twitter-2017 R | Twitter-2017 F1 | Seed 说明 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| UMT | 2021（引自原文） | `58.4` | `61.3` | `59.8` | `62.3` | `62.4` | `62.4` | `N/A` |
| JML | 2022（引自原文） | `65.0` | `63.2` | `64.1` | `66.5` | `65.5` | `66.0` | `N/A` |
| VLP | 2022（引自原文） | `65.1` | `68.3` | `66.6` | `66.9` | `69.2` | `68.0` | `N/A` |
| CMMT | 2022（引自原文） | `64.6` | `68.7` | `66.5` | `67.6` | `69.4` | `68.5` | `N/A` |
| AoM | 2023（引自原文） | `67.9` | `69.3` | `68.6` | `68.4` | `71.0` | `69.7` | `N/A` |
| DEQA | 2025（引自原文） | `64.0` | `64.7` | `64.4` | `64.3` | `63.9` | `64.1` | `N/A` |
| CLAMP | 2025（引自原文） | `67.2 ± 0.31` | `68.3 ± 0.29` | `67.7 ± 0.25` | `68.2 ± 0.31` | `69.7 ± 0.33` | `68.9 ± 0.16` | 报均值±标准差（种子数未披露） |
| MABSA-RL | 2025（引自原文） | `70.3` | `71.7` | `71.0` | `73.2` | `73.1` | `73.1` | `N/A` |
| AETS | 2025（引自原文） | `69.7` | `74.7` | `72.1` | `72.6` | `73.7` | `73.1` | `N/A` |
| Qwen3.7-Plus | 大模型对比（ACER 论文表） | `50.2` | `53.4` | `51.8` | `55.1` | `56.9` | `56.0` | `N/A` |
| Claude Opus 4.8 | 大模型对比（ACER 论文表） | `53.7` | `59.7` | `56.5` | `57.4` | `58.9` | `58.1` | `N/A` |
| GPT-5.5 | 大模型对比（ACER 论文表） | `53.9` | `62.2` | `57.8` | `58.2` | `60.7` | `59.4` | `N/A` |
| ACER | 2026（LLM 离线结构化证据监督） | `73.6 ± 0.19` | `75.6 ± 0.11` | `74.6 ± 0.08` | `75.1 ± 0.06` | `75.6 ± 0.13` | `75.4 ± 0.12` | 3 seeds |

**表 4.4B：MASC（给定方面词极性分类，Acc / Macro-F1，来源 MulCoT-RD `arXiv:2508.05234v2` ）**

| Model | Venue | Twitter-2015 Acc | Twitter-2015 m-F1 | Twitter-2017 Acc | Twitter-2017 m-F1 |
| --- | --- | --- | --- | --- | --- |
| ESAFN | TASLP 2020 | `73.4` | `67.4` | `67.8` | `64.2` |
| TomBERT | IJCAI 2019 | `77.2` | `71.8` | `70.5` | `68.0` |
| CapTrBERT | ACM MM 2021 | `78.0` | `73.2` | `72.3` | `70.2` |
| JML | EMNLP 2021 | `78.7` | `—` | `72.7` | `—` |
| VLP-MABSA | ACL 2022 | `78.6` | `73.8` | `73.8` | `71.8` |
| CMMT | IPM 2022 | `77.9` | `—` | `73.8` | `—` |
| AoM | ACL 2023 | `80.2` | `75.9` | `76.4` | `75.0` |
| AETS | AAAI 2025 | `79.5` | `—` | `76.6` | `—` |

表 4.4B 来源摘录末尾截断，`Emotion-LLaMA †` 与 `MulCoT-RD` 自身行数值未显示，需在 Pass 2 从 `arXiv:2508.05234v2` 正文补全 。同时据 `EaNet`（IEEE TAFFC 2026）鲁棒性测试，原文报告 `VLP-MABSA` 的 F1 降幅在 Twitter-2015 与 Twitter-2017 上为 `43.9%` 与 `41.3%`，并举例 Twitter-2015 从 `66.5` 跌至 `22.7`（绝对下降 `43.8` 分、相对下降 `65.9%`）。

### 4.5 邻近任务（ERC/分类）与语言捷径诊断基准

| Dataset（任务类型） | Model | Paper (Year/Venue) | Backbone / Paradigm | 核心核验指标 | Source |
| --- | --- | --- | --- | --- | --- |
| MELD（多方对话 ERC） | MVFA | `arXiv:2609.06188`（2026-09） | Frozen-LLM+Adapter | Acc `67.36%`；WF1 `66.03%` | |
| CHERMA（中文 MER） | MVFA | `arXiv:2609.06188`（2026-09） | Frozen-LLM+Adapter | Acc `74.66%` | |
| MER2023-SEMI（分类 MER） | Emotion-LLaMA | NeurIPS 2024 / `arXiv:2406.11161v2` | Full-FT MLLM | F1 `0.9036` | |
| EMER（解释性 MER） | Emotion-LLaMA | NeurIPS 2024 / `arXiv:2406.11161v2` | Full-FT MLLM | Clue Overlap `7.83`；Label Overlap `6.25` | |
| DFEW（零样本动态 FER） | Emotion-LLaMA | NeurIPS 2024 / `arXiv:2406.11161v2` | Full-FT MLLM（Zero-Shot） | UAR `45.59`；WAR `59.37` | |
| MR-Bench-H（语言捷径 LS / 非捷径 NS） | CoVeR（标准模式） | `arXiv:2611.20349`（2026-11） | Shortcut-Mitigated | LS Acc `61.7%`；NS Acc `93.6%`；加文本致错率 `30.1%`（vs LLM-Fusion `32.2%`） | |
| MR-Bench-H（语言捷径 LS / 非捷径 NS） | CoVeR（鲁棒模式） | `arXiv:2611.20349`（2026-11） | Shortcut-Mitigated | LS Acc `63.0%`；NS Acc `84.8%` | |

### 4.6 `data/leaderboards.json`（完整 JMASA 表与已核验切片镜像）

以下 JSON 完整收录表 4.4A 全部 13 行 `Twitter-2015/2017 JMASA`（`ACER` 主表），并附 `MR-Bench-H`（`CoVeR`）与 `CH-SIMSv2`（`MVFA`）切片 。

```json
{
  "twitter_mabsa_jmasa_f1": [
    {"model": "UMT", "year": 2021, "t15_p": 58.4, "t15_r": 61.3, "t15_f1": 59.8, "t17_p": 62.3, "t17_r": 62.4, "t17_f1": 62.4, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "JML", "year": 2022, "t15_p": 65.0, "t15_r": 63.2, "t15_f1": 64.1, "t17_p": 66.5, "t17_r": 65.5, "t17_f1": 66.0, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "VLP", "year": 2022, "t15_p": 65.1, "t15_r": 68.3, "t15_f1": 66.6, "t17_p": 66.9, "t17_r": 69.2, "t17_f1": 68.0, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "CMMT", "year": 2022, "t15_p": 64.6, "t15_r": 68.7, "t15_f1": 66.5, "t17_p": 67.6, "t17_r": 69.4, "t17_f1": 68.5, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "AoM", "year": 2023, "t15_p": 67.9, "t15_r": 69.3, "t15_f1": 68.6, "t17_p": 68.4, "t17_r": 71.0, "t17_f1": 69.7, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "DEQA", "year": 2025, "t15_p": 64.0, "t15_r": 64.7, "t15_f1": 64.4, "t17_p": 64.3, "t17_r": 63.9, "t17_f1": 64.1, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "CLAMP", "year": 2025, "t15_p": 67.2, "t15_r": 68.3, "t15_f1": 67.7, "t17_p": 68.2, "t17_r": 69.7, "t17_f1": 68.9, "seeds": null, "std_reported": true, "source": "arXiv:2612.00684v1"},
    {"model": "MABSA-RL", "year": 2025, "t15_p": 70.3, "t15_r": 71.7, "t15_f1": 71.0, "t17_p": 73.2, "t17_r": 73.1, "t17_f1": 73.1, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "AETS", "year": 2025, "t15_p": 69.7, "t15_r": 74.7, "t15_f1": 72.1, "t17_p": 72.6, "t17_r": 73.7, "t17_f1": 73.1, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "Qwen3.7-Plus", "year": 2026, "t15_p": 50.2, "t15_r": 53.4, "t15_f1": 51.8, "t17_p": 55.1, "t17_r": 56.9, "t17_f1": 56.0, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "Claude Opus 4.8", "year": 2026, "t15_p": 53.7, "t15_r": 59.7, "t15_f1": 56.5, "t17_p": 57.4, "t17_r": 58.9, "t17_f1": 58.1, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "GPT-5.5", "year": 2026, "t15_p": 53.9, "t15_r": 62.2, "t15_f1": 57.8, "t17_p": 58.2, "t17_r": 60.7, "t17_f1": 59.4, "seeds": null, "source": "arXiv:2612.00684v1"},
    {"model": "ACER", "year": 2026, "t15_p": 73.6, "t15_r": 75.6, "t15_f1": 74.6, "t17_p": 75.1, "t17_r": 75.6, "t17_f1": 75.4, "seeds": 3, "source": "arXiv:2612.00684v1"}
  ],
  "mr_bench_h_shortcut": [
    {"model": "CoVeR (standard)", "year": 2026, "ls_acc": 61.7, "ns_acc": 93.6, "text_added_err_ls": 30.1, "source": "arXiv:2611.20349"},
    {"model": "CoVeR (robust)", "year": 2026, "ls_acc": 63.0, "ns_acc": 84.8, "text_added_err_ls": null, "source": "arXiv:2611.20349"}
  ],
  "ch_simsv2_unflagged_protocol": [
    {"model": "MVFA", "year": 2026, "acc2": 84.62, "f1": 84.59, "source": "arXiv:2609.06188"}
  ]
}
```

## Module 5：数据集与基准目录（20 项核验记录）

下表涵盖 20 项 LLM-MSA 核心及邻近数据集记录；其中 `SemEval-2026 Task 3` 经核验为**纯文本**基准。`OV-MERD`/`MER-Caption`、`MMSD`/`MMSD2.0`、`HFM`、`Memotion`/`Memotion 2`、`UR-FUNNY`、`MUStARD` 与 `MC-EIU` 在本次检索中未获取规模或下载链接核验，在表后单独注记。

| 名称 | 年份 / 会议 | 语言 | 模态 | 规模（已核验口径） | 标签体系 | 官方 / 镜像链接 | 已知坑点与许可警示 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CMU-MOSI | 2016（Zadeh et al.） | EN | T / A / V | 2,199 段独白剪辑，93 个 YouTube 视频/说话人 | 连续 `[-3, 3]` | `CMU-MultimodalSDK` / `thuiar/MMSA` | 规模小；历史特征有 GloVe 与 BERT 两版混用；Has-0/Non-0 口径分化 |
| CMU-MOSEI | 2018 / ACL 2018 | EN | T / A / V | 22,856 段剪辑，1,000 说话人，250 话题 | 连续 `[-3, 3]` + 离散情感 | `CMU-MultimodalSDK` / `thuiar/MMSA` | 同样受 COVAREP/Facet 与 BERT/GloVe 特征版本混杂影响 |
| CH-SIMS | 2020 / ACL 2020 | ZH | T / A / V | 2,281 段剪辑，60 部影视/综艺原视频 | 多模态 + 独立单模态 `[-1, 1]` | `thuiar/MMSA` | 可切分语义一致（Dmsc）与冲突（Dmsi）子集；二分类常为 `≤0 vs >0` |
| CH-SIMSv2（v2.0） | 2022 / ACM ICMI 2022 | ZH | T / A / V | 4,403 有标注（2,722/647/1,034）+ 10,161 无标注，11 类日常场景 | 多模态 + 独立单模态 `[-1, 1]` | `https://huggingface.co/datasets/THUIAR/MMLA-Datasets` | **文献勘误**：有 ACL 2025 论文误写为“2121 段”（疑混淆增量 `4,403-2,281=2,122` 与总量） |
| MVSA-Single | `null` | EN | Image + Text | 3,608 train / 451 dev / 452 test（合计 4,511） | 极性分类（评估常报 Weighted-F1） | `null`（预处理见 MulCoT-RD） | 需区分 MulCoT-RD（Liu et al. 2024 预处理）与早期划分 |
| MVSA-Multiple | `null` | EN | Image + Text | 13,619 train / 1,702 dev / 1,702 test（合计 17,023） | 极性分类（评估常报 Weighted-F1） | `null` | 同上 |
| Twitter-2015 | 2019（Yu & Jiang） | EN | Image + Text | 3,179 train / 1,122 dev / 1,037 test（合计 5,338） | 方面级 `{neg, neu, pos}` | `null` | 评估易混 `MABSA (P/R/F1)` 与 `MASC (Acc/Macro-F1)`；图像噪声大 |
| Twitter-2017 | 2019（Yu & Jiang） | EN | Image + Text | 3,562 train / 1,176 dev / 1,234 test（合计 5,972） | 方面级 `{neg, neu, pos}` | `null` | 同上；评估报 Macro-F1 而非 Weighted-F1 |
| MASAD | `null` | `null` | Image + Text | `null` | 二分类 `{neg, pos}` 方面情感 | `null` | 仅在 Symmetry 2026 研究中核验存在，缺规模与官网链接 |
| MELD | `null` | EN | T / A / V | `null` | 多方对话离散情绪（ERC） | `null` | 属 ERC 邻近任务，不可与 MOSI/MOSEI 回归榜混排 |
| IEMOCAP | `null` | EN | T / A / V | `null` | 双人表演对话离散情绪（ERC） | `null` | 同上；表演数据域分布异于 YouTube 独白 |
| CHERMA | `null` | ZH | T / A / V | `null` | 中文多模态离散情绪（ERC） | `null` | 缺规模与官网 URL 核验 |
| MERR | 2024 / NeurIPS 2024 | `null` | T / A / V | 28,618 粗粒度 + 4,487 细粒度标注 | 情绪类别 + 自然语言解释 + AU/峰值 | `https://github.com/ZebangCheng/Emotion-LLaMA` | 面向 MER 推理；MER-Factory 已内置其格式导出 |
| MER2023 | 2023 / MER Challenge | `null` | T / A / V | `null` | 多标签 / 鲁棒 / 半监督情绪 | `https://huggingface.co/datasets/MERChallenge/MER2023` | 严格 EULA：仅限学术研究，禁止修改或再上传样本 |
| MER2024 | 2024 / MER Challenge | `null` | T / A / V | `null` | 半监督 / 噪声鲁棒 / 开放词汇（OV-MER） | `https://huggingface.co/datasets/MERChallenge/MER2024` | 同上 EULA 限制 |
| MER2025 | 2025 / MER Challenge | `null` | T / A / V | `null` | 当情感计算遇上 LLM | `https://huggingface.co/datasets/MERChallenge/MER2025` | 同上 EULA 限制 |
| MER2026 | 2026 / MER Challenge | `null` | T / A / V | `null` | 从判别式识别到生成式理解 | `https://huggingface.co/datasets/MERChallenge/MER2026` | 同上 EULA 限制 |
| MR-Bench-A / MR-Bench-H | 2026-11 / `arXiv:2611.20349` | 多源（含 EN/ZH） | T / A / V | A：标注 MOSI/MOSEI/SIMS/SIMSv2 测试集；H：900 人工核验剪辑（620 LS + 280 NS，7 来源） | 语言捷径（LS）vs 非捷径（NS）分层 | `https://peacelwh.github.io/CoVeR/` | 基于单模态判断阈值 `κ`（`[-1,1]` 上 `0.2`，`[-3,3]` 上 `0.5`）划分 |
| SemEval-2026 Task 3（DimABSA） | 2026 / SemEval-2026 | `eng/zho/jpn/rus/tat/ukr` | **仅文本（非多模态）** | `null`（多域：laptop/restaurant/finance/hotel） | 连续效价-唤醒度 VA `[1.00, 9.00]` | `https://www.codabench.org/competitions/10918/`（Track B：`11139`） | **重要核验**：非多模态基准，仅作连续维度情感邻近参考 |
| MSMSA-SM-Dataset | `null` | `null` | `null`（社交媒体小样本） | `null` | 社交媒体多模态情感 | `https://github.com/ttrikn/MSMSA-SM` | 缺语言/模态明细/总量/许可信息 |

本次未核验统计量的数据集说明：`OV-MERD`/`MER-Caption`、`MMSD`/`MMSD2.0`、`HFM`、`Memotion`/`Memotion 2`、`UR-FUNNY`、`MUStARD` 与 `MC-EIU` 在本次检索中仅出现名称或未命中规模与切分详情，需在 Pass 2 单独核验 。

### 5.1 `data/datasets.json`（核心结构化目录，12 项）

以下 JSON 囊括本次已核实具体划分或官方链接的 12 项核心数据集记录，来源同上表 。

```json
[
  {"id": "cmu_mosi", "year": 2016, "language": "en", "modalities": ["text", "audio", "video"], "scale": "2199 clips / 93 videos", "label_schema": "continuous [-3, 3]", "download_url": "https://github.com/thuiar/MMSA", "is_multimodal": true},
  {"id": "cmu_mosei", "year": 2018, "language": "en", "modalities": ["text", "audio", "video"], "scale": "22856 utterances / 1000 speakers / 250 topics", "label_schema": "continuous [-3, 3] + emotions", "download_url": "https://github.com/thuiar/MMSA", "is_multimodal": true},
  {"id": "ch_sims", "year": 2020, "language": "zh", "modalities": ["text", "audio", "video"], "scale": "2281 clips / 60 videos", "label_schema": "multimodal + unimodal [-1, 1]", "download_url": "https://github.com/thuiar/MMSA", "is_multimodal": true},
  {"id": "ch_simsv2", "year": 2022, "language": "zh", "modalities": ["text", "audio", "video"], "scale": "4403 labeled (2722/647/1034) + 10161 unlabeled", "label_schema": "multimodal + unimodal [-1, 1]", "download_url": "https://huggingface.co/datasets/THUIAR/MMLA-Datasets", "is_multimodal": true},
  {"id": "mvsa_single", "year": null, "language": "en", "modalities": ["image", "text"], "scale": "3608/451/452 (4511 total, Liu 2024 split)", "label_schema": "3-class polarity", "download_url": null, "is_multimodal": true},
  {"id": "mvsa_multiple", "year": null, "language": "en", "modalities": ["image", "text"], "scale": "13619/1702/1702 (17023 total, Liu 2024 split)", "label_schema": "3-class polarity", "download_url": null, "is_multimodal": true},
  {"id": "twitter_2015", "year": 2019, "language": "en", "modalities": ["image", "text"], "scale": "3179/1122/1037 (5338 total)", "label_schema": "aspect {neg, neu, pos}", "download_url": null, "is_multimodal": true},
  {"id": "twitter_2017", "year": 2019, "language": "en", "modalities": ["image", "text"], "scale": "3562/1176/1234 (5972 total)", "label_schema": "aspect {neg, neu, pos}", "download_url": null, "is_multimodal": true},
  {"id": "merr", "year": 2024, "language": null, "modalities": ["text", "audio", "video"], "scale": "28618 coarse + 4487 fine-grained", "label_schema": "emotion categories + rationale + AU", "download_url": "https://github.com/ZebangCheng/Emotion-LLaMA", "is_multimodal": true},
  {"id": "mer_2023_2026", "year": 2023, "language": null, "modalities": ["text", "audio", "video"], "scale": null, "label_schema": "multi-label / OV-MER / generative", "download_url": "https://huggingface.co/datasets/MERChallenge/MER2026", "is_multimodal": true},
  {"id": "mr_bench_h", "year": 2026, "language": "multi", "modalities": ["text", "audio", "video"], "scale": "900 human-validated clips (620 LS, 280 NS)", "label_schema": "language-shortcut vs non-shortcut", "download_url": "https://peacelwh.github.io/CoVeR/", "is_multimodal": true},
  {"id": "semeval2026_dimabsa", "year": 2026, "language": "eng/zho/jpn/rus/tat/ukr", "modalities": ["text"], "scale": null, "label_schema": "continuous VA [1.00, 9.00]", "download_url": "https://www.codabench.org/competitions/10918/", "is_multimodal": false}
]
```

## Module 6：评估协议陷阱、鲁棒性与持续/TTA 基准规范

### 6.1 标准协议不一致与跨表不可比四大陷阱

第一是 **`Has-0` 与 `Non-0` 二分类口径混写**。`CMU-MOSI` 与 `CMU-MOSEI` 的 `Acc-2` 与 `F1` 并行存在 `negative/non-negative`（`<0 vs ≥0`，含零值 `Has-0`）与 `negative/positive`（`<0 vs >0`，去零值 `Non-0`）两套算法 ，而 `CH-SIMS` 常采用 `non-positive (≤0) vs positive (>0)` 。许多近期论文仅在摘要或正文中给出单个 Acc-2 数值而不注明 `/` 左右口径 ，容易造成虚高误比；本报告第 4.1 节中 `MulT` 在 `CMU-MOSI` 上 `83.0` 与 `79.51/80.47` 的差距即为典型例证。

第二是 **特征版本与编码器时代污染**。`thuiar/MMSA` 明确提示其预提 `CMU-MOSI`/`MOSEI` 文本特征基于 **BERT**，不同于 `CMU-Multimodal-SDK` 原始 **GloVe** ；历史非文本特征多采用 **COVAREP**（74 维） 与 **Facet**（35 维），`CH-SIMS/v2` 采用 **BERT-Chinese** 与 **OpenFace** 。而 2025–2026 年 LLM-MSA 方法往往混入 `d=4096` 冻结大模型嵌入 或原生端到端视频/音频编码器，不同输入特征栈之间的增益不能简单归因于融合模块 。

第三是 **对齐方式（Aligned vs Unaligned）与种子方差混排**。`MMSA` 内置的是 `MulT (without CTC)` ，且不同对齐设定不宜直接横向排名 。在随机种子规范上，`MMSA` 示范使用多种子（如 `[1111, 1112, 1113]`），`ACER` 报告 3 种子均值±标准差 ，`LA-GCA-UOT` 在 `CH-SIMS` 上采用 3 匹配种子均值 ，但大量排行榜仍混排单次最优、原文摘录（`†`/`♡`/`♢`）与本地复现值（`*`）。第四是在 **MABSA** 领域，务必区分 `End-to-End MABSA (P/R/F1)` 与 `MASC (Acc/Macro-F1)`，以及 `MulCoT-RD` README 特别提醒的 **`MVSA` 用 Weighted-F1、`Twitter` 用 Macro-F1** 规则 。而在邻近维度任务 `SemEval-2026 DimABSA` 中，`Subtask 1` 用 RMSE，`Subtasks 2/3` 用连续 F1（`cF1`），其单样本真阳性折算为 `cTP = 1 - dist(VA_pred, VA_gold) / sqrt(128)`（对应 `[1, 9]²` 空间对角线），完全不同于 `MOSI/MOSEI` 的 `[-3, 3]` MAE/Corr。

### 6.2 缺失模态、噪声与语义冲突评测标准

2025–2026 年文献正从传统缺失模式走向三类更具诊断性的鲁棒基准：**未见模态组合泛化（IMSAUMC）**——`CMPL`（`arXiv:2608.20019`）将模态组合划分为单模态 `P_u`、双模态 `P_d` 与全模态 `P_f`，专门评估测试时遇到训练阶段未出现过的模态缺失组合 ；**跨模态语义冲突切分**——`CMC`（`arXiv:2510.20256v1`）把 `CH-SIMS`/`CH-SIMSv2` 测试集拆为语义一致 `D_msc` 与语义冲突 `D_msi` 两个互斥子集 ；**语言捷径分层诊断**——`MR-Bench-A`/`MR-Bench-H` 依据单模态情感判断置信度 `|u| ≥ κ`（`CH-SIMS` 为 `κ=0.2`，`MOSI/MOSEI` 为 `κ=0.5`）把样本划分为语言捷径（LS）与非捷径（NS）两类 。同时需区分“将指定模态置零后**重新训练**的消融”（如 `LA-GCA-UOT` Table 6） 与“推理期随机丢弃”。至于原调研清单提及的随机缺失率扫描（如 `η ∈ {0.1, ..., 0.7}`）与具体信噪比（SNR/dB）分档表，本次摘录未返回逐行明细，建议在 Pass 2 直接从 `RCAP`、`UCEA`、`MoLAN`、`MPLMM` 原文附录提取 。

### 6.3 LLM/MLLM 特有失效模式

综合 2024–2026 年多项实证研究，LLM/MLLM 在 MSA 上的退化机制呈现四类高频共性：第一是 **语言捷径 / 文本主导（Language Shortcut）**，`CoVeR` 在 `MR-Bench-H` 上揭示，即使对于不看文本即可做对的 LS 片段，加入文本后仍会导致 `30.1%`（CoVeR）乃至 `32.2%`（LLM-Fusion）的样本反而判错 ；`TIE` 同样围绕文本先验强化（text-prior reinforcement）展开分析 ，`EMT-DLFR` 在语义冲突样例中也退回文本极性 。第二是 **零样本落后与细粒度情感盲区**，`IJCAI 2026` 综述指出零样本 MLLM 在 MER 上远逊于常规多模态任务 ；`Emotion-LLaMA` 指出 GPT-4V 面临无音频输入与微表情漏检难题 ；`ACER` 论文对比表显示 **GPT-5.5（57.8 / 59.4 F1）、Claude Opus 4.8（56.5 / 58.1 F1）、Qwen3.7-Plus（51.8 / 56.0 F1）在 Twitter-15/17 上均大幅落后监督式微调蒸馏模型 ACER（74.6 / 75.4 F1）** 。第三是 **极负样本向正向均值回归**，`SemEval-2026 DimASR` 误差分析显示效价（Valence）比唤醒度（Arousal）更难预测，且强负向样本会被拉向训练集偏正均值，使微调 `XLM-R` 相对领先 `Kimi-K2 Thinking` 与 `QLoRA Qwen-3 14B` 基线 **31%–63%** 。第四是 **情感幻觉、推理缺乏金标准与提示敏感性**，这正是 `EmotionHallucer`（ICLR 2026）、`ERV`（AAAI 2026）、`EmoCaliber`（PR 2026） 以及早期 ChatGPT 提示敏感性审计 重点揭示的问题；同时 `MulCoT-RD` README 明确提示公共测试集并无黄金 CoT 推理链，推理质量尚难统一自动化打分 。

### 6.4 持续学习与测试时适应（TTA）MSA 协议

已核验的该赛道演进链条包括：面向 MSA 分布偏移的 **TTA-MSA**（AAAI 2025）、面向复杂多模态噪声稳定适应的 **Smoothing the Shift**（ICLR 2025）、面向动态缺失模态的持续提示适应（NAACL 2025），以及解耦稳定性与可塑性的 **MM-TTA**（CVPR 2026）。但本次检索摘要未涵盖 `AIA`、`BWT`/遗忘率、端到端适应延迟与零回放 vs 回放对比的具体数值表，故在仓库中将此板块标为 `Protocol Pending Pass 2`。

## Module 7：入门精读路线、2027 开放问题与核验版 BibTeX

### 7.1 组会必读 16 篇进阶路径（奠基 → 适配/MLLM → 推理/RL → 鲁棒/捷径）

1. **Poria et al. (IEEE TAFFC 2020)** — *Beneath the Tip of the Iceberg*（理解前 LLM 时代情感分析挑战）。
2. **Bagher Zadeh et al. (ACL 2018)** — *CMU-MOSEI & Graph-MFN*（确立连续强度 MSA 基准）。
3. **Tsai et al. (ACL 2019)** — *MulT*（非对齐跨模态注意力范式基线）。
4. **Yu et al. (AAAI 2021)** — *Self-MM*（自监督单模态伪标签标杆）。
5. **Liu et al. (ACM ICMI 2022)** — *CH-SIMS v2.0 & AV-MC*（显式标注非文本线索的中文基准）。
6. **Yang et al. (arXiv:2406.08068, 2024)** — 文本中心 LLM-MSA 综述（阅读时需留意官方文本重叠警示）。
7. **Shou et al. (arXiv:2509.24322, 2025)** — MLLM 情感识别与推理综述（配套 `Awesome-Emotion-Reasoning`）。
8. **IJCAI 2026 Survey Track (`10.24963/ijcai.2026/897`)** — MER-with-LLMs 推理与幻觉分类树 。
9. **Cheng et al. (NeurIPS 2024, `arXiv:2406.11161`)** — *Emotion-LLaMA*（端到端 MLLM + MERR 解释数据集）。
10. **Yang et al. (AAAI 2025)** — *MSE-Adapter*（轻量冻结 LLM 插件代表作）。
11. **Lin et al. (NLPCC 2026 / `arXiv:2608.16201`)** — *MGSI*（多粒度时序结构编码 + 冻结 LLM 伪 token）。
12. **Zhao et al. (CVPR 2026 Highlight)** — *Prototype-as-Prompt*（情感原型提示驱动 LLM）。
13. **Shangguan et al. (Findings ACL 2026, `arXiv:2508.05234`)** — *MulCoT-RD*（教师-助教-学生 CoT 蒸馏至 3B）。
14. **Luo et al. (`arXiv:2604.00013`, 2026)** — *MSA-Thinker*（Hint-GRPO 解决连续情感 RL 稀疏奖励）。
15. **Xu et al. (Findings ACL 2026, `arXiv:2508.09145`)** — *MoLAN / MoLAN+*（模态感知分块动态去噪）。
16. **CoVeR (`arXiv:2611.20349`, 2026-11)** — *Words Speak Louder?*（语言捷径诊断基准 MR-Bench-A/H 与 LS/NS 权衡）。

### 7.2 面向 2027 的 8 个实证开放研究问题

1. **打破 LS/NS 权衡困境**：`CoVeR` 在鲁棒模式下仅把语言捷径（LS）准确率从 `61.7%` 提到 `63.0%`（`+1.3` 点），却伴随非捷径（NS）准确率从 `93.6%` 跌至 `84.8%`（`-8.8` 点），且加入文本仍破坏超过 30% 原本纯非文本可解的样本 。如何在不损伤正常样本的前提下实现条件化反捷径推理仍待突破。
2. **弥合 LLM 在连续维度情感回归上的短板**：`SemEval-2026 DimASR` 表明即便推理型与微调型大模型（Kimi-K2 Thinking、QLoRA Qwen-3 14B）仍显著落后轻量编码器 `XLM-R` 达 31%–63%，且强负向情感易向正向均值回归 。
3. **隐状态判别读出 vs 自回归生成解码**：`arXiv:2606.05713` 探索用原生全模态 LLM 隐状态直接做判别读出而非生成式解码 ；这一范式在解释性与精度间的边界尚待大规模验证。
4. **未见模态组合与长程异步时序建模**：现实部署普遍遭遇训练未见的模态缺失组合（IMSAUMC ）与跨模态异步情绪滞后/惯性（`arXiv:2509.24322` ）。
5. **情感推理链的忠实度与金标准评测缺失**：`MulCoT-RD` 揭示公共测试集无黄金 CoT ，同时 `EmotionHallucer`、`ERV` 与 `EmoCaliber` 指出幻觉与校准仍是 MLLM 可靠性瓶颈 。
6. **轻量级（3B 及以下乃至 sub-1B）端侧部署**：`Light-MER` 探索了 sub-1B 规模（`Qwen3-0.6B`，SWD 蒸馏 + GRPO），`SentiLLM`（`Qwen2.5-1.5B`） 与 `MulCoT-RD`（`3B`） 推进了 1.5B–3B 资源受限部署，但这类紧凑模型在连续强度与重度噪声下的性能下界尚不清晰。
7. **跨文化、低资源多模态情感偏见审计**：已有论文坦言当前基准偏重中英双语 ；据 `laugustyniak/awesome-sentiment-analysis`（2026-07 刷新版）转述的受控基准，四款多语言 Transformer 在方言分层的孟加拉语-英语平行对上，某蒸馏多语言模型出现高达 `28.7%` 的跨语言情感反转率 （系二手 README 摘要，原文待直验），多模态语料上的跨文化失配亟待建库。
8. **彻底消除评估污染的自动化基准治理**：如本报告所实证，特征版次（GloVe/BERT/COVAREP vs 原生多模态）、`Has-0`/`Non-0` 与引用漂移使横向排行榜频现矛盾（如 `MulT` MOSI `79.51/80.47` vs `83.0`）。

### 7.3 核验版 `bibtex/references.bib`（25 条，仅收录已核验字段）

以下 25 条 BibTeX（涵盖 3 篇综述、1 个基准平台与 21 篇关键论文）仅保留本次来源确凿印出的字段；字段分别核验自综述与奠基文献 、适配与端到端模型 、推理与提示方法 、鲁棒性与捷径诊断 、TTA 与邻近基准 。

```bibtex
@inproceedings{yu2021learning,
  title={Learning Modality-Specific Representations with Self-Supervised Multi-Task Learning for Multimodal Sentiment Analysis},
  author={Yu, Wenmeng and Xu, Hua and Yuan, Ziqi and Wu, Jiele},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  volume={35},
  number={12},
  pages={10790--10797},
  year={2021}
}

@article{mao2022msena,
  title={M-SENA: An Integrated Platform for Multimodal Sentiment Analysis},
  author={Mao, Huisheng and Yuan, Ziqi and Xu, Hua and Yu, Wenmeng and Liu, Yihe and Gao, Kai},
  journal={arXiv preprint arXiv:2203.12441},
  year={2022}
}

@article{yang2024survey_tcmsa,
  title={Large Language Models Meet Text-Centric Multimodal Sentiment Analysis: A Survey},
  author={Yang, Hao and Zhao, Yongjun and Wu, Yang and Wang, Shilong and Zheng, Tian},
  journal={arXiv preprint arXiv:2406.08068},
  year={2024},
  doi={10.48550/arXiv.2406.08068},
  note={arXiv admin note: text overlap with arXiv:2210.14556; remaining 4 co-authors omitted in excerpt}
}

@article{cheng2024emotionllama,
  title={Emotion-LLaMA: Multimodal Emotion Recognition and Reasoning with Instruction Tuning},
  author={Cheng, Zebang and Cheng, Zhi-Qi and He, Jun-Yan and Sun, Jingdong and Wang, Kai and Lin, Yuxiang and Lian, Zheng and Peng, Xiaojiang and Hauptmann, Alexander G.},
  journal={arXiv preprint arXiv:2406.11161},
  year={2024}
}

@inproceedings{yang2025mseadapter,
  title={MSE-Adapter: A Lightweight Plugin Endowing LLMs with the Capability to Perform Multimodal Sentiment Analysis and Emotion Recognition},
  author={Yang, Yang and Dong, Xunde and Qiang, Yupeng},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  volume={39},
  number={24},
  pages={25642--25650},
  year={2025}
}

@inproceedings{guo2025ttamsa,
  title={Bridging the Gap for Test-Time Multimodal Sentiment Analysis},
  author={Guo, Zirun and Jin, Tao and Xu, Wenlong and Lin, Wang and Wu, Yangyang},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  year={2025},
  url={https://openreview.net/profile?id=~Zirun_Guo1},
  note={Verified via OpenReview author profile}
}

@article{shou2025mllm_merr_survey,
  title={Multimodal Large Language Models Meet Multimodal Emotion Recognition and Reasoning: A Survey},
  author={Shou, Yuntao and Meng, Tao and Li, Keqin},
  journal={arXiv preprint arXiv:2509.24322},
  year={2025},
  doi={10.48550/arXiv.2509.24322},
  note={Third author suppressed in source preview}
}

@inproceedings{ijcai2026mer_survey,
  title={Multimodal Emotion Recognition with Large Language Models},
  booktitle={Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26), Survey Track},
  pages={8088--8096},
  year={2026},
  doi={10.24963/ijcai.2026/897},
  url={https://ijcai.org/proceedings/2026/897}
}

@inproceedings{zhao2026pap,
  title={Prototype-as-Prompt: Multimodal Sentiment Prototypes Endowing Large Language Models the Capability to Perform Multimodal Sentiment Analysis},
  author={Zhao, Xianbing and Luo, Lan and Lu, Hengyang and Tang, Buzhou},
  booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  year={2026},
  url={https://cvpr.thecvf.com/virtual/2026/events/Highlights2026},
  note={Listed as Highlight; authors verified via OpenReview profile}
}

@inproceedings{huang2026rcap,
  title={Recovering Coherent Affective Patterns: Addressing Modality Missing in Multimodal Sentiment Analysis},
  author={Huang, Huiting and Gong, Tieliang and He, Kai and Wen, Wen and Zhang, Weizhan and Feng, Mengling},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  volume={40},
  number={26},
  pages={21957--21965},
  year={2026},
  doi={10.1609/aaai.v40i26.39349}
}

@inproceedings{liu2026fine,
  title={FINE: Factorized Multimodal Sentiment Analysis via Mutual INformation Estimation},
  author={Liu, Yadong and Wang, Shangfei},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  volume={40},
  number={3},
  pages={1955--1963},
  year={2026},
  doi={10.1609/aaai.v40i3.37176}
}

@inproceedings{shangguan2026resource,
  title={Resource-Limited Joint Multimodal Sentiment Reasoning and Classification via Chain-of-Thought Enhancement and Distillation},
  author={Shangguan, Haonan and Yang, Xiaocui and Feng, Shi and Wang, Daling and Zhang, Yifei and Ren, Feiliang and Yu, Ge},
  booktitle={Findings of the Association for Computational Linguistics: ACL 2026},
  year={2026},
  url={https://aclanthology.org/2026.findings-acl.784/}
}

@inproceedings{zhu2026frsr,
  title={Fast Retrieval and Slow Reasoning for Explainable Multimodal Sentiment Analysis},
  author={Zhu, Aoqiang and Hu, Min and Xing, Yan},
  booktitle={Findings of the Association for Computational Linguistics: ACL 2026},
  year={2026},
  url={https://www.scholar-inbox.com/paper/Zhu2026Findings_of_ACL_Fast_Retrieval_and_Slow}
}

@inproceedings{xu2026molan,
  title={MoLAN: A Unified Modality-Aware Noise Dynamic Editing Framework for Multimodal Sentiment Analysis},
  author={Xu, Xingle and Liu, YongKang and Cai, Dexian and Feng, Shi and Yang, Xiaocui and Wang, Daling and Zhang, Yifei},
  booktitle={Findings of the Association for Computational Linguistics: ACL 2026},
  pages={24480--24495},
  year={2026},
  doi={10.18653/v1/2026.findings-acl.1225},
  url={https://aclanthology.org/2026.findings-acl.1225/}
}

@inproceedings{he2026ucea,
  title={Uncertainty-Calibrated Elastic Alignment for Multimodal Sentiment Analysis with Missing Modalities},
  author={He, Kang and Ding, Yuzhe and Fu, Rao and Feng, Yukang and Zhang, Kaipeng and Liu, Yiming},
  booktitle={Findings of the Association for Computational Linguistics: ACL 2026},
  pages={5268--5288},
  year={2026},
  url={https://aclanthology.org/2026.findings-acl.260.pdf}
}

@inproceedings{yu2026dimabsa,
  title={SemEval-2026 Task 3: Dimensional Aspect-Based Sentiment Analysis (DimABSA)},
  author={Yu, Liang-Chih},
  booktitle={Proceedings of the 20th International Workshop on Semantic Evaluation (SemEval-2026)},
  pages={3753--3778},
  year={2026},
  doi={10.18653/v1/2026.semeval-1.452},
  url={https://aclanthology.org/2026.semeval-1.452/},
  note={Text-only task; 16 additional co-authors omitted in preview}
}

@article{lin2026mgsi,
  title={Multi-Granularity Sentiment Integration for LLM-Based Multimodal Sentiment Analysis},
  author={Lin, Shanshan and Wu, Yuesheng and Chen, Chao and Yang, Yizhe and Chen, Zhihao and Yang, Zexian and Liao, Xiangwen},
  journal={arXiv preprint arXiv:2608.16201},
  year={2026},
  note={Accepted to NLPCC 2026 per author listing}
}

@article{luo2026msathinker,
  title={MSA-Thinker: Discrimination-Calibration Reasoning with Hint-Guided Reinforcement Learning for Multimodal Sentiment Analysis},
  author={Luo, Miaosen and Yang, Zhenhao and Long, Jieshen and Sun, Jinghu and Liu, Yichu and Mai, Sijie},
  journal={arXiv preprint arXiv:2604.00013},
  year={2026}
}

@article{xie2026maf,
  title={MAF: Multimodal Adaptive Few-shot Prompting for Sentiment Analysis with MLLMs},
  author={Xie, Hangling},
  journal={arXiv preprint arXiv:2606.15694},
  year={2026}
}

@article{cover2026shortcut,
  title={Words Speak Louder? Exploring the Language Shortcut of LLM-Driven Incomplete Multimodal Learning},
  journal={arXiv preprint arXiv:2611.20349},
  year={2026},
  url={https://arxiv.org/abs/2611.20349},
  note={8 authors omitted in preview}
}

@article{cmpl2026,
  title={Contrastive Mixed Prompt Learning for Incomplete Multimodal Sentiment Analysis with Unseen Modality Combination},
  journal={arXiv preprint arXiv:2608.20019},
  year={2026},
  url={https://arxiv.org/pdf/2608.20019}
}

@article{cosa2026taffc,
  title={Cooperative Sentiment Agents for Multimodal Sentiment Analysis},
  journal={IEEE Transactions on Affective Computing},
  pages={1--15},
  year={2026},
  doi={10.1109/TAFFC.2026.3752087}
}

@article{omnireadout2026,
  title={Beyond Generative Decoding: Discriminative Hidden-State Readout from a Native Omni-Modal LLM for Multimodal Sentiment Analysis},
  journal={arXiv preprint arXiv:2606.05713},
  year={2026},
  url={https://arxiv.org/abs/2606.05713}
}

@article{mvfa2026,
  title={MVFA: A Multi-View Text-Guided Multimodal Fusion LLM Adapter for Sentiment Analysis and Emotion Recognition},
  journal={arXiv preprint arXiv:2609.06188},
  year={2026},
  url={https://arxiv.org/html/2609.06188v1}
}

@misc{tie2026openreview,
  title={TIE: Text-Bounded Incremental Evidence Migration for LLM-Based Multimodal Affective Computing},
  year={2026},
  howpublished={OpenReview ICLR 2027 Submission 17091},
  url={https://openreview.net/forum?id=Gf4dfX40D4}
}
```

## Module 8：自动化检索配置、会议日历与可落地 Awesome-MLLM-MSA 仓库蓝本

### 8.1 arXiv 分类码与高精度布尔检索式

本次核验论文实际落入的 arXiv 主分类码包括 **`cs.CL`** 、**`cs.AI`** 与机器学习相关类目（`MoLAN` 归类在 Machine Learning）。建议在自动雷达中将上述 3 个已实证类目与 **`cs.CV`、`cs.MM`、`cs.SD`、`eess.AS`**（覆盖视觉表情与语音情感的补充类目）联合监听，以控制漏检与噪声：

- **arXiv API 查询式（低误报，与 8.6 节工作流保持一致）**：`(cat:cs.CL OR cat:cs.AI OR cat:cs.LG OR cat:cs.CV OR cat:cs.MM OR cat:cs.SD OR cat:eess.AS) AND (all:"multimodal sentiment" OR all:"multimodal aspect-based sentiment" OR all:"MABSA" OR (all:"multimodal emotion" AND (all:"LLM" OR all:"MLLM" OR all:"omni"))) AND (all:"LLM" OR all:"MLLM" OR all:"large language model" OR all:"vision-language" OR all:"reasoning" OR all:"GRPO" OR all:"missing modality" OR all:"language shortcut")`
- **OpenAlex / Semantic Scholar 检索串**：`("multimodal sentiment analysis" OR "MABSA" OR "multimodal affective") AND ("LLM" OR "MLLM" OR "VLM" OR "omni-modal" OR "GRPO" OR "chain-of-thought" OR "missing modality" OR "test-time adaptation")`

### 8.2 会议周期参考与 2027 截稿日核验边界

本次来源仅确认了以下 **2025–2026 年实际周期节点**，未检索到 2027 年度各顶会官方截稿日（均标记 `N/A`，请部署前直接以官网或 ARR 公告为准）：

| 会议 / 共享任务 | 本次核验的 2025–2026 周期节点 | 2027 官方截稿日 |
| --- | --- | --- |
| ACL / ARR | ACL 2026 会期：2026-07-02 至 07-07（圣迭戈）；ARR Jan 周期提交约 2025-12-28 | `N/A`（请查 ARR 官网） |
| SemEval-2026 Task 3 | 训练/开发：2025-09-10 至 2026-01-10；评测：2026-01-12 至 01-30；开放提交自 2026-01-31 | `N/A` |
| ICLR | ICLR 2026 提交集中于 2025-09-10 至 09-19 ；ICLR 2027 投稿 11 月处于评审期 | `N/A` |
| ICML | ICML 2026 OpenReview 公开日期：2026-04-30 | `N/A` |
| CVPR | CVPR 2026 OpenReview 索引时间戳：2026-09-17 | `N/A` |
| AAAI | AAAI 2026 录用通知约 2025-11 | `N/A` |
| IJCAI / ACM MM / EMNLP / IEEE TAFFC | 2026 年论文均已出版/挂网（无具体截稿日） | `N/A` |

### 8.3 可直接建仓的 `Awesome-MLLM-MSA` 文件映射表

你现在可以直接新建 GitHub 仓库 **`Awesome-MLLM-MSA`**，按以下映射把本报告各代码块拆分成独立文件即可发布首版（v0.1.0）；后续如需静态排行榜页面，可直接由 `data/leaderboards.json` 渲染生成。

| 仓库文件路径 | 内容来源 | 核心作用 |
| --- | --- | --- |
| `README.md` | 下方第 8.4 节模板 | 首页导航、差异化定位（衔接 `thuiar/AWESOME-MSA`）、协议审计徽章与快速入口 |
| `data/papers.json` | 合并 3.2（41 篇）与 3.3（33 篇）JSON 数组 | 机器可读主语料库（共 74 篇，支持自动生成网页/榜单） |
| `data/leaderboards.json` | 第 4.6 节 JSON | 严格按任务/协议隔离的 JMASA 全表（13 行）与诊断切片 |
| `data/datasets.json` | 第 5.1 节 JSON | 20 项核验目录中的 12 项核心数据集结构化记录 |
| `docs/evaluation-protocols.md` | 本报告 Module 6 全文 | 揭示 `Has-0`/`Non-0`、特征版本污染、LS/NS 权衡与 MABSA/MASC 混淆陷阱 |
| `docs/ecosystem-audit.md` | 本报告 Module 1 + Module 2 | 竞品仓库对比与 `MERTools` / `MMAC` 命名消歧 |
| `bibtex/references.bib` | 第 7.3 节 BibTeX | 25 条仅含核验字段的干净引用库 |
| `CONTRIBUTING.md` | 下方第 8.5 节清单 | 适配 Aplus 云组会的 PR 贡献模板、署名边界与反幻觉准入规则 |
| `.github/workflows/arxiv-radar.yml` | 下方第 8.6 节配置 | 每周一自动检索 arXiv 新 LLM/MLLM-MSA 论文并触发人工审核 Issue |

### 8.4 `README.md` 首页核心模板

# Awesome-MLLM-MSA

![Scope](https://img.shields.io/badge/Scope-LLM%20%26%20MLLM%20MSA-blue)
![Protocol%20Audited](https://img.shields.io/badge/Evaluation-Protocol--Audited-brightgreen)
![Last%20Verified](https://img.shields.io/badge/Verified-Dec%202026-orange)

A **protocol-audited, machine-readable** paper list, benchmark tracker, and dataset directory for **LLM- and MLLM-driven Multimodal Sentiment Analysis (MSA)** (2022–Dec 2026), positioned as the modern successor to legacy pre-LLM lists such as [`thuiar/AWESOME-MSA`](https://github.com/thuiar/AWESOME-MSA) (which stopped updating around 2020).

## Why This Repo?
1. **Strict Protocol Separation**: Never mixes `Aligned` vs `Unaligned`, `Has-0` vs `Non-0`, legacy (`COVAREP/Facet/GloVe`) vs modern foundation encoders, or `Video-Audio-Text MSA` vs `Image-Text MABSA (JMASA P/R/F1 vs MASC Acc/Macro-F1)`.
2. **Anti-Hallucination Provenance**: Every entry tracks verification status; unverified fields stay `null`.
3. **Failure-Mode First**: Explicitly surfaces language shortcuts (LS vs NS), affective hallucinations, regression-to-mean on extreme negatives, and cross-paper reproduction drift.

## Contents
- [Ecosystem & Naming Collision Audit](docs/ecosystem-audit.md)
- [Curated Papers (`data/papers.json`, 74 verified entries across C1–C9)](data/papers.json)
- [Protocol-Tagged Leaderboards (`data/leaderboards.json`)](data/leaderboards.json)
- [Datasets & Adjacent Benchmarks (`data/datasets.json`)](data/datasets.json)
- [Evaluation Protocol Pitfalls Guide](docs/evaluation-protocols.md)
- [Verified BibTeX (`bibtex/references.bib`, 25 verified entries)](bibtex/references.bib)
- [Contributing & PR Audit Checklist](CONTRIBUTING.md)

## Naming Disambiguation
- Not affiliated with `CMU-MMAC` (activity dataset) or `jknowles/merTools` (R mixed-effects package).
- `SemEval-2026 Task 3 (DimABSA)` is **text-only** and listed solely as an adjacent continuous valence–arousal `[1, 9]` benchmark.

### 8.5 `CONTRIBUTING.md` 协议审计准入清单与 Aplus 云组会协作边界

每次 PR 新增论文或榜单行时，提交者需逐项核查以下硬性规范，缺项暂存为 `null` 或 `N/A`，不允许猜测填补：

1. **来源直验**：附带可访问的一手链接（arXiv、ACL Anthology、CVF、OpenReview、AAAI OJS、IEEE/ACM 官方页）。
2. **协议必填标签**：涉及 `CMU-MOSI`/`CMU-MOSEI` 数值时，显式注明 `Aligned` / `Unaligned`、`Has-0` / `Non-0`、特征提取器（GloVe / BERT / COVAREP / Facet / Whisper / CLIP / Raw）与随机种子数。
3. **任务隔离**：`Twitter-2015/2017` 必须标明是 `JMASA (P/R/F1)` 还是 `MASC (Acc/Macro-F1)`；`MELD/IEMOCAP/CHERMA` 归入邻近 ERC 区；纯文本任务强制标记 `"is_multimodal": false`。
4. **JSON 合法性与去重**：提交前执行 `python -m json.tool data/papers.json > /dev/null`，确保零尾逗号与零冲突 `id`。
5. **勘误机制**：若发现预印本存在作者/期刊索引冲突、算术偏差或文本重叠标注（如 `arXiv:2406.08068`、`MoLAN`、`EBMC`），在 `key_boundary_or_caveat` 如实标注。
6. **Aplus 云组会协作与署名边界**：适配 **Aplus 云组会** 领读贡献机制——提交者在 PR 描述中注明领读期次、核验人 GitHub Handle 与所复核的原文表号（如 `Table 1, PDF p.5`）；经 Maintainer 复核合入后计入仓库 Contributors / Changelog 致谢，但不自动构成关联学术论文共同作者署名，亦不接受未经核验的批量生成条目。

### 8.6 `.github/workflows/arxiv-radar.yml` 极简自动雷达配置

```yaml
name: Weekly arXiv MLLM-MSA Radar
on:
  schedule:
    - cron: '0 2 * * 1'
  workflow_dispatch:

permissions:
  issues: write

jobs:
  fetch-arxiv:
    runs-on: ubuntu-latest
    steps:
      - name: Query arXiv API and summarize candidates
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          python3 - <<'EOF'
          import urllib.request, urllib.parse, xml.etree.ElementTree as ET
          query = (
              '(cat:cs.CL OR cat:cs.AI OR cat:cs.LG OR cat:cs.CV OR cat:cs.MM OR cat:cs.SD OR cat:eess.AS) '
              'AND (all:"multimodal sentiment" OR all:"multimodal aspect-based sentiment" OR all:"MABSA" '
              'OR (all:"multimodal emotion" AND (all:"LLM" OR all:"MLLM" OR all:"omni"))) '
              'AND (all:"LLM" OR all:"MLLM" OR all:"large language model" OR all:"vision-language" '
              'OR all:"reasoning" OR all:"GRPO" OR all:"missing modality" OR all:"language shortcut")'
          )
          url = (
              'http://export.arxiv.org/api/query?search_query=' + urllib.parse.quote(query)
              + '&sortBy=submittedDate&sortOrder=descending&max_results=20'
          )
          data = urllib.request.urlopen(url, timeout=30).read()
          root = ET.fromstring(data)
          ns = {'a': 'http://www.w3.org/2005/Atom'}
          lines = ['### Candidate arXiv Papers (Manual Protocol Audit Required)\n']
          for entry in root.findall('a:entry', ns):
              title = ' '.join(entry.find('a:title', ns).text.split())
              link = entry.find('a:id', ns).text
              pub = entry.find('a:published', ns).text[:10]
              lines.append(f'- [{pub}] [{title}]({link})')
          with open('radar_body.md', 'w', encoding='utf-8') as f:
              f.write('\n'.join(lines))
          EOF
      - name: Open tracking issue
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          gh issue create \
            --title "arXiv Radar $(date +%Y-%m-%d)" \
            --body-file radar_body.md \
            --label "radar" || true
