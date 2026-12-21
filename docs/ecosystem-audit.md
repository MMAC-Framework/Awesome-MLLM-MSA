# Ecosystem and Survey Audit

> Generated from the verified research packet (2026-12-20). This page preserves the source audit and does not assert unlisted metadata.

## Repository Audit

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



## Surveys and Anchor Papers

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



## Naming Disambiguation

- This project is not affiliated with `CMU-MMAC` (the activity dataset).
- This project is not affiliated with `jknowles/merTools` (an R mixed-effects package).
- `SemEval-2026 Task 3 (DimABSA)` is text-only and is included solely as an adjacent benchmark.
