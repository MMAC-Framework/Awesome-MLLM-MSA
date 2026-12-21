# Ecosystem and Survey Audit

> Generated from the verified research packet (2026-12-20). This page preserves the source audit and uses verified publisher metadata for the survey table.

## Repository Audit

除 `thuiar/AWESOME-MSA` 等传统 MSA 清单停留在 2020 年前后外，2025–2026 年活跃的情感/推理相关仓库主要集中在纯文本 SA、宽泛 MER/情感推理、通用多模态适应或 Agent 数据标注流水线四个方向，均缺少针对 LLM/MLLM-MSA 的协议可追溯排行榜与对齐/评估陷阱标注 。下表汇总了所有已核验生态项目的当前状态；星标数与更新时间严格按各来源页面标注，未披露日期的标注 `未标明日期`。

| 仓库名称 | URL | Stars（快照状态） | 最近更新 | 核心覆盖范围 | Legacy vs LLM/MLLM | 核心缺失空白 |
| --- | --- | --- | --- | --- | --- | --- |
| `thuiar/AWESOME-MSA` | [https://github.com/thuiar/AWESOME-MSA](https://github.com/thuiar/AWESOME-MSA) | 113（5 watchers，未标明日期） | 列表停留在 2020 年（提交日期未标明） | 传统 MSA 论文汇总 | Legacy | 无 LLM/MLLM、无协议标签、无结构化 JSON/榜单 |
| `laugustyniak/awesome-sentiment-analysis` | [https://github.com/laugustyniak/awesome-sentiment-analysis](https://github.com/laugustyniak/awesome-sentiment-analysis) | 553–554（112 forks，未标明日期） | 2026-07（刷新至 2026 年中） | 偏纯文本 SA、ABSA、DimABSA、DeepSeek-R1、少量多模态（QA-MoE、VLCLNet） | Text-LLM 为主 + 少量 MLLM | 缺少视频-音频-文本 MSA 基准表与对齐/Has-0 审计 |
| `NEU-DataMining/awesome-affective-computing` | [https://github.com/NEU-DataMining/awesome-affective-computing](https://github.com/NEU-DataMining/awesome-affective-computing) | `N/A` | `N/A` | 情感理解、ChatGPT 评估与提示敏感性、GPT-4V/MERBench/MOSI/CH-SIMS | Legacy + 早期 LLM | 偏宽泛情感计算，无 2025–2026 LLM-MSA 协议拆分 |
| `Eurekaleo/Awesome-Multimodal-Sentiment-Analysis` | [https://github.com/Eurekaleo/Awesome-Multimodal-Sentiment-Analysis](https://github.com/Eurekaleo/Awesome-Multimodal-Sentiment-Analysis) | `N/A` | `N/A` | MSA、MER、MABSA、MMER 与缺失模态 MSA | Legacy / PLM 为主 | 未区分 LLM/MLLM 范式，无结构化指标库 |
| `declare-lab/awesome-sentiment-analysis` | [https://github.com/declare-lab/awesome-sentiment-analysis](https://github.com/declare-lab/awesome-sentiment-analysis) | `N/A` | 列表约至 2020 年 | 经典 SA/MSA 与 Poria 2020 综述、偏见/多语/风格迁移 | Legacy | 无 LLM/MLLM 时期工作 |
| `AmrMKayid/awesome-affective-computing` | [https://github.com/AmrMKayid/awesome-affective-computing](https://github.com/AmrMKayid/awesome-affective-computing) | 196–197（33 forks） | 2019-11-15 | 通用/人脸/语音/行为情感计算与旧 SDK | Legacy | 严重过时（2019），无现代大模型 |
| `xiamx/awesome-sentiment-analysis` | [https://github.com/xiamx/awesome-sentiment-analysis](https://github.com/xiamx/awesome-sentiment-analysis) | `N/A` | `N/A` | 通用 SA 综述、基线与语料 | Legacy | 无多模态 LLM 细分与协议追踪 |
| `yuntaoshou/Awesome-Emotion-Reasoning` | [https://github.com/yuntaoshou/Awesome-Emotion-Reasoning](https://github.com/yuntaoshou/Awesome-Emotion-Reasoning) | 97–100（30–31 forks） | Issue #3 开于 08-11（对应 2026-07 预印本 Light-MER） | 配套 [arXiv:2509.24322](https://arxiv.org/abs/2509.24322)（README 中写作 *Large Language Models Meet Emotion Recognition: A Survey*），混入通用 LLM 与 Video/Audio-MLLM 情感推理 | LLM/MLLM 情感推理 | 偏泛化 MER 与通用大模型列表，未审计 MSA 回归榜单 |
| `wdqqdw/Awesome-MERG-with-LLMs` | [https://github.com/wdqqdw/Awesome-MERG-with-LLMs](https://github.com/wdqqdw/Awesome-MERG-with-LLMs) | `N/A` | `N/A` | 多模态情感识别与生成（MER+MEG），含生理信号、TTS 与情绪视频生成 | LLM/MLLM 宽泛情感 | 混入 ESS/EVGE/生理信号/MESC，未隔离 MSA 基准 |
| `donghao51/Awesome-Multimodal-Adaptation` | [https://github.com/donghao51/awesome-multimodal-adaptation](https://github.com/donghao51/awesome-multimodal-adaptation) | `N/A` | 2026（TPAMI 2026 配套） | 通用多模态适应与泛化（传统至基础模型） | 通用多模态 | 非 MSA 专用 |
| `The-Martyr/Awesome-Multimodal-Reasoning` | [https://github.com/The-Martyr/Awesome-Multimodal-Reasoning](https://github.com/The-Martyr/Awesome-Multimodal-Reasoning) | `N/A` | `N/A` | RL 驱动的多模态推理与生成 | 通用 MLLM 推理 | 非 MSA 专用 |
| `thuiar/MMSA` | [https://github.com/thuiar/MMSA](https://github.com/thuiar/MMSA) | `N/A`（68 issues） | v2.2.1（2022-10-24）；页面快照显示约 3 年前加 TETFN/CENET | 统一 MSA 训练框架，15 个模型，MOSI/MOSEI/CH-SIMS，含模态缺失任务 | Legacy（BERT 特征） | 不支持原生 LLM/MLLM、CoT/RL 与 CH-SIMSv2 |
| `thuiar/MMSA-FET` | [https://github.com/thuiar/MMSA-FET](https://github.com/thuiar/MMSA-FET) | `N/A` | 2022 ACL Demo 配套 | OpenFace / Librosa 等特征提取工具 | Legacy 工具 | 不覆盖现代端到端音频-视觉 MLLM 编码管线 |
| `thuiar/M-SENA` | [https://github.com/thuiar/M-SENA](https://github.com/thuiar/M-SENA) | 104（6 forks） | 2022（GPL-3.0 演示平台） | 集成 MMSA 与 MMSA-FET 的 GUI 平台 | Legacy 演示 | 官方明确提示仅作演示，不替代严谨评测 |
| `zeroQiaoba/MERTools` | [https://github.com/zeroqiaoba/mertools](https://github.com/zeroqiaoba/mertools) | `N/A` | 持续更新至 MER2026 | MER2023–2026 挑战赛与 MERBench 官方工具包 | Legacy → LLM/生成式 MER | 聚焦分类/开放词汇 MER 挑战赛，非连续极性 MSA/MABSA 榜单 |
| `Lum1104/MER-Factory` | [https://github.com/Lum1104/MER-Factory](https://github.com/Lum1104/MER-Factory) | `N/A` | Topics 快照显示 Updated on Mar 13（年份未标明；2025-07 已在 GitHub Issue 中推广） | LangGraph Agent 预处理、AU/语音/视频标注、无参考评估及 ShareGPT/MERR 导出 | LLM/MLLM 数据管线 | 属于标注训练流水线，不是论文清单或公开榜单 |
| `THUIAR/MMLA-Datasets` | [https://huggingface.co/datasets/THUIAR/MMLA-Datasets](https://huggingface.co/datasets/THUIAR/MMLA-Datasets) | `N/A` | `N/A` | HuggingFace 多模态语言分析数据集镜像（含 CH-SIMSv2.0 视频包） | 数据托管 | 仅数据仓库，无协议比较 |
| `ttrikn/MSMSA-SM` | [https://github.com/ttrikn/MSMSA-SM](https://github.com/ttrikn/MSMSA-SM) | `N/A` | `N/A` | 社交媒体小样本多模态情感分析代码与数据集 | 细分小样本基准 | 聚焦特定论文 |



## Surveys and Anchor Papers

| Year / Venue | Survey or Anchor | Authors | Identifier / Link | Scope |
| --- | --- | --- | --- | --- |
| IEEE Transactions on Affective Computing 14(1), pp. 108–132 · online 2020, issue 2023 | [Beneath the Tip of the Iceberg: Current Challenges and New Directions in Sentiment Analysis Research](https://doi.org/10.1109/TAFFC.2020.3038167) | Soujanya Poria, Devamanyu Hazarika, Navonil Majumder, Rada Mihalcea | [DOI: 10.1109/TAFFC.2020.3038167](https://doi.org/10.1109/TAFFC.2020.3038167) | 情感分析迈向深度学习与多模态时代前梳理核心挑战与新方向的奠基综述 |
| Science China Information Sciences 68(10) · 2025 | [Large Language Models Meet Text-Centric Multimodal Sentiment Analysis: A Survey](https://doi.org/10.1007/s11432-024-4593-8) · [arXiv](https://arxiv.org/abs/2406.08068) | Hao Yang, Yanyan Zhao, Yang Wu, Shilong Wang, Tian Zheng, Hongbo Zhang, Zongyang Ma, Wanxiang Che, Shijin Wang, Si Wei, Bing Qin | [DOI: 10.1007/s11432-024-4593-8](https://doi.org/10.1007/s11432-024-4593-8) · arXiv: 2406.08068 | 系统回顾文本中心 MSA 中 LLM/LMM 的范式、数据集与局限；**警示：arXiv 官方标注其与 [arXiv:2210.14556](https://arxiv.org/abs/2210.14556) 存在文本重叠** |
| arXiv preprint · 2025-09-29 | [Multimodal Large Language Models Meet Multimodal Emotion Recognition and Reasoning: A Survey](https://doi.org/10.48550/arXiv.2509.24322) · [arXiv](https://arxiv.org/abs/2509.24322) · [Code](https://github.com/yuntaoshou/Awesome-Emotion-Reasoning) | Yuntao Shou, Tao Meng, Wei Ai, Keqin Li | [DOI: 10.48550/arXiv.2509.24322](https://doi.org/10.48550/arXiv.2509.24322) · arXiv: 2509.24322 | 全面梳理 LLM/MLLM 用于多模态情感识别与推理（MER&R）的参数冻结/微调分类、多智能体造数管线与基准对比 |
| IJCAI 2026 Survey Track, pp. 8088–8096 | [Multimodal Emotion Recognition with Large Language Models](https://doi.org/10.24963/ijcai.2026/897) · [Proceedings](https://ijcai.org/proceedings/2026/897) | Hongrui Zhang, Daiqing Wu, Yangyang Li, Kuien Liu, Yuhui Wang, Yu Zhou, Sicheng Zhao | [DOI: 10.24963/ijcai.2026/897](https://doi.org/10.24963/ijcai.2026/897) | 建立 MER-with-LLMs 三分支分类树，系统归档情感解释/幻觉与主观情感推理（含 MulCoT-RD、Facial-R1、AffectGPT-R1、EmoCaliber 等） |
| IEEE Transactions on Pattern Analysis and Machine Intelligence 48(5), pp. 5672–5691 · 2026-05 | [Advances in Multimodal Adaptation and Generalization: From Traditional Approaches to Foundation Models](https://doi.org/10.1109/TPAMI.2026.3651319) · [Code](https://github.com/donghao51/awesome-multimodal-adaptation) | Hao Dong, Moru Liu, Kaiyang Zhou, Eleni Chatzi, Juho Kannala, Cyrill Stachniss, Olga Fink | [DOI: 10.1109/TPAMI.2026.3651319](https://doi.org/10.1109/TPAMI.2026.3651319) | 梳理从传统方法到基础模型的多模态适应与泛化进展，为 MSA 的 TTA/OOD 研究提供上位视角 |
| arXiv preprint · 2026-11-30 | [Toward Multimodal Emotion Recognition and Generation with Large Language Models](https://doi.org/10.48550/arXiv.2611.40573) | Daiqing Wu, Hongrui Zhang, Yuman Wang, Siyuan Liu, Hangshek Lau, Shuo Lu, Guiguang Ding, Björn Schuller, Sicheng Zhao | [DOI: 10.48550/arXiv.2611.40573](https://doi.org/10.48550/arXiv.2611.40573) · arXiv: 2611.40573 | 沿 MER-with-LLMs 术语体系联合探讨多模态情感理解与情感生成（MEG）框架 |
| ACM Computing Surveys 55(13s), pp. 1–38 · 2023 | [Multimodal Sentiment Analysis: A Survey of Methods, Trends, and Challenges](https://doi.org/10.1145/3586075) | Ringki Das, Thoudam Doren Singh | [DOI: 10.1145/3586075](https://doi.org/10.1145/3586075) | 梳理 MSA 从单模态到多模态融合的方法演进、趋势与挑战 |
| IEEE Access 12, pp. 12039–12052 · 2024 | [A Survey on Multimodal Aspect-Based Sentiment Analysis](https://doi.org/10.1109/ACCESS.2024.3354844) | Hua Zhao, Manyu Yang, Xueyang Bai, Han Liu | [DOI: 10.1109/ACCESS.2024.3354844](https://doi.org/10.1109/ACCESS.2024.3354844) | 专门综述图文多模态方面级情感分析（MABSA）任务的锚点综述线索 |
| Intelligent Systems with Applications 30, article 200642 · 2026-05 | [State-of-the-art Multimodal Emotion Recognition: A comprehensive survey and taxonomy](https://doi.org/10.1016/j.iswa.2026.200642) | Adnan Yazıcı, Tayfun Küçükyılmaz, Tansel Dökeroğlu, Aidana Sharipbay, Min-Ho Lee, Benjamin Tyler | [DOI: 10.1016/j.iswa.2026.200642](https://doi.org/10.1016/j.iswa.2026.200642) | 汇总 MER 分类法与多模态情感特征融合路线 |
| Neurocomputing 561, article 126866 · 2023-12 | [A review of multimodal emotion recognition from datasets, preprocessing, features and fusion methods](https://doi.org/10.1016/j.neucom.2023.126866) | Bei Pan, Kaoru Hirota, Zhiyang Jia, Yaping Dai | [DOI: 10.1016/j.neucom.2023.126866](https://doi.org/10.1016/j.neucom.2023.126866) | 从数据集、预处理、特征提取到融合方法回顾 MER 基础管线 |

## Naming Disambiguation

- This project is not affiliated with `CMU-MMAC` (the activity dataset).
- This project is not affiliated with `jknowles/merTools` (an R mixed-effects package).
- `SemEval-2026 Task 3 (DimABSA)` is text-only and is included solely as an adjacent benchmark.
