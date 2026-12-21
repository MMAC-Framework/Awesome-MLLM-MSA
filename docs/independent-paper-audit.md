# Independent Paper-Source Audit

- 审计日期：**2026-12-21（Asia/Taipei）**
- 审计对象：`data/papers.json` 全部 **109** 条记录
- 被审计文件 SHA-256：`2B825513F6F69D6A9CE23A14A01D8A9AEA92AFA87A90BFBD975E199ACFD24B9C`
- 审计方法：先使用 Crossref Works API、arXiv Atom API 与出版社/会议页的 citation metadata；对 arXiv 记录核对 arXiv 标题、作者和 ID；对 ACL/AAAI/IEEE/ACM/CVF/MDPI/PMLR/ORO 记录回到官方出版社或会议页；对 OpenReview 记录尝试官方 forum/API；对每条 `paper_url` 做 HTTP 解析，对 31 个 `code_url` 做可达性检查。标题比较仅忽略大小写、标点和空白；作者按完整名单和顺序比较。
- 说明：Google 搜索只用于发现候选直链，最终证据均为 Crossref、arXiv、ACL Anthology、PMLR、IEEE Xplore、CVF、AAAI OJS、MDPI、ORO 或作者官方项目页。未使用 ResearchGate 或 Semantic Scholar 作为最终证据。
- 审计边界：本报告只新增审计文件；`data/papers.json`、生成器和 README 均未修改。

## 结论摘要

| 判定 | 数量 | 含义 |
|---|---:|---|
| **EXACT** | 47 | 标题、完整作者、年份/venue、主论文链接和标识符与原始来源一致；允许大小写、标点和空白差异。 |
| **MINOR** | 5 | 有非实质性缺口或出版日期口径差异，标题/作者/论文链接本身可验证。 |
| **MISMATCH** | 55 | 至少一个标题、作者、年份、venue、主链接或关键标识符不一致或不完整。 |
| **UNVERIFIABLE** | 2 | 原始官方页受验证挑战或仓库无完整论文元数据，无法确认完整作者/venue。 |

合计：**109** 条（47 + 5 + 55 + 2）。

### 最严重问题

- **最严重不是“链接打不开”，而是元数据把论文身份写错**：`luo2026msathinker` 当前标题写成 `MSA-Thinker`，arXiv 官方标题为 `C2F-Thinker`；`dimasr2026xlmr` 当前标题是概括性标签，arXiv 官方标题是 `NCL-BU at SemEval-2026 Task 3: ...`。这两条会让读者搜到错误题名。
- 有 7 条标题仍是占位/摘要（`HTRN`、`KD-MSA / KAN-MSA`、`LA-GCA-UOT`、`SCEF`、`EaNet`、`MADSC`、`Symmetry`），另有大量作者为 `null`、`et al.` 或漏作者。
- `paper_url` 中最明确的结构性错误是 `zhao2026pap`：当前链接指向 CVPR 2026 Highlights 总表，不是论文页。
- 31 个 `code_url` 全部返回 HTTP 200；但 `zadeh…`/`lmf…`/`mfn…`/`zadeh2018mosei`/`tsai…`/`han…`/`wang2023tetfn` 指向统一复现仓库 `thuiar/MMSA`，不是各论文独立官方实现；记录中的 caveat 已说明这一点。`zhang2024analytic_ctta` 指向综述索引仓库，亦不是该方法专用实现。
- HTTP 层：87 个主链接返回 200，11 个返回 202（IEEE 正常异步页），11 个返回 403（ACM Cloudflare/ORO 反自动化）。11 个 403 的 DOI/Crossref 或 ORO 浏览器页面均已另行验证，**不是死链**。
- 当前数据字段缺口：`authors=null` **25** 条、包含 `et al.` 的截断作者 **25** 条、占位标题 **7** 条、`venue` 为空 **16** 条、`year` 为空 **5** 条。

## 非 EXACT 记录逐条证据与修正

> `MINOR` 也列在此表中，因为用户要求“不要 null/N/A”和“全部可追溯”。表格中的 `authors ←` 是原始来源的完整姓名序列，不是推测。

| # | id | 判定 | 问题 | 精确修正 | 原始证据 |
|---:|---|---|---|---|---|
| 1 | `zadeh2017tfn` | **MISMATCH** | 作者被截断 | `authors ← Amir Zadeh; Minghai Chen; Soujanya Poria; Erik Cambria; Louis-Philippe Morency` | [来源](https://doi.org/10.18653/v1/d17-1115) |
| 2 | `lmf2018` | **MISMATCH** | 作者缺失 | `authors ← Zhun Liu; Ying Shen; Varun Bharadhwaj Lakshminarasimhan; Paul Pu Liang; AmirAli Bagher Zadeh; Louis-Philippe Morency` | [来源](https://doi.org/10.18653/v1/p18-1209) |
| 3 | `mfn2018` | **MISMATCH** | 作者缺失 | `authors ← Amir Zadeh; Paul Pu Liang; Navonil Mazumder; Soujanya Poria; Erik Cambria; Louis-Philippe Morency` | [来源](https://doi.org/10.1609/aaai.v32i1.12021) |
| 4 | `zadeh2018mosei` | **MISMATCH** | 作者被截断 | `authors ← AmirAli Bagher Zadeh; Paul Pu Liang; Soujanya Poria; Erik Cambria; Louis-Philippe Morency` | [来源](https://doi.org/10.18653/v1/p18-1208) |
| 5 | `tsai2019mult` | **MISMATCH** | 作者被截断 | `authors ← Yao-Hung Hubert Tsai; Shaojie Bai; Paul Pu Liang; J. Zico Kolter; Louis-Philippe Morency; Ruslan Salakhutdinov` | [来源](https://doi.org/10.18653/v1/p19-1656) |
| 7 | `han2021mmim` | **MISMATCH** | 作者不一致 | `authors ← Wei Han; Hui Chen; Soujanya Poria` | [来源](https://doi.org/10.18653/v1/2021.emnlp-main.723) |
| 9 | `cenet` | **MINOR** | 年份采用在线优先而非正式卷期 | `year ← 2023`（正式卷期年份；2022 为在线优先年份） | [来源](https://doi.org/10.1109/TMM.2022.3183830) |
| 10 | `sun2022cubemlp` | **MISMATCH** | 作者被截断、venue 缺失 | `authors ← Hao Sun; Hongyi Wang; Jiaqing Liu; Yen-Wei Chen; Lanfen Lin`<br>`venue ← ACM MM 2022` | [来源](https://doi.org/10.1145/3503161.3548025) |
| 11 | `liu2022chsimsv2` | **MISMATCH** | 作者被截断 | `authors ← Yihe Liu; Ziqi Yuan; Huisheng Mao; Zhiyun Liang; Wanqiuyue Yang; Yuanzhe Qiu; Tie Cheng; Xiaoteng Li; Hua Xu; Kai Gao` | [来源](https://doi.org/10.1145/3536221.3556630) |
| 13 | `yang2023confede` | **MISMATCH** | 作者被截断、venue 缺失 | `authors ← Jiuding Yang; Yakun Yu; Di Niu; Weidong Guo; Yu Xu`<br>`venue ← ACL 2023` | [来源](https://doi.org/10.18653/v1/2023.acl-long.421) |
| 16 | `wang2023tetfn` | **MISMATCH** | 作者被截断、venue 缺失 | `authors ← Di Wang; Xutong Guo; Yumin Tian; Jinhui Liu; LiHuo He; Xuemei Luo`<br>`venue ← Pattern Recognition` | [来源](https://doi.org/10.1016/j.patcog.2022.109259) |
| 17 | `huang2024tmbl` | **MISMATCH** | 作者被截断、venue 缺失 | `authors ← Jiehui Huang; Jun Zhou; Zhenchao Tang; Jiaying Lin; Calvin Yu-Chian Chen`<br>`venue ← Knowledge-Based Systems` | [来源](https://doi.org/10.1016/j.knosys.2023.111346) |
| 18 | `htrn2025` | **MISMATCH** | 标题、作者缺失 | `title ← Hierarchical Text-Guided Refinement Network for Multimodal Sentiment Analysis`<br>`authors ← Yue Su; Xuying Zhao`<br>`doi ← 10.3390/e27080834` | [来源](https://doi.org/10.3390/e27080834) |
| 19 | `kdmsa2025` | **MISMATCH** | 标题、作者缺失 | `title ← KD-MSA: A Multimodal Implicit Sentiment Analysis Approach Based on KAN and Asymmetric Contribution-Aware Dynamic Fusion`<br>`authors ← Zhiyuan Hou; Qiang Zhang; Ziwei Lei; Zheng Zeng; Ruijun Jia`<br>`doi ← 10.3390/sym17091401` | [来源](https://doi.org/10.3390/sym17091401) |
| 20 | `mpid2025` | **MISMATCH** | 作者缺失 | `authors ← Tianyi Li; Daming Liu` | [来源](https://aclanthology.org/2025.coling-main.291/) |
| 22 | `hcgmoe2026` | **MINOR** | 预印本年 2026 与 AAAI 2027 录用年混用 | year ← 2027（AAAI 2027；2026 仅可解释为 arXiv 预印本年） | [来源](https://github.com/lz0513/HCG-MoE) |
| 23 | `lagcauot2026` | **MISMATCH** | 标题、作者缺失 | `title ← Label-Aware Entropic Distributional Contrastive Alignment for Multimodal Sentiment Analysis`<br>`authors ← Mengyao Wang; Xiuyang Meng; Chunling Wang`<br>`doi ← 10.3390/e28101062` | [来源](https://doi.org/10.3390/e28101062) |
| 25 | `scef2026` | **MISMATCH** | 标题、作者缺失 | `title ← Semantic Purification and Time-Causal Stabilization With Energy-Inspired Arbitration for Multimodal Sentiment Analysis`<br>`authors ← Minghui Zhu; Yushan Pan; Zuhe Li; Yihong Wang; Di Wu; Kaiwei Wang`<br>`doi ← 10.1109/TAFFC.2026.3726054` | [来源](https://ieeexplore.ieee.org/document/11662382/) |
| 26 | `lu2024twostage` | **MINOR** | 会议年份与出版社出版年份口径混用 | `year ← 2025`；`venue ← PRICAI 2024 (LNCS)`（会议名 2024、出版社出版年 2025，需明确采用哪一口径） | [来源](https://doi.org/10.1007/978-981-96-0119-6_41) |
| 27 | `wu2025icldemo` | **MISMATCH** | 作者被截断 | `authors ← Daiqing Wu; Dongbao Yang; Sicheng Zhao; Can Ma; Yu Zhou` | [来源](https://arxiv.org/abs/2505.16193v1) |
| 29 | `wu2026openvocab` | **MISMATCH** | 作者被截断 | `authors ← Daiqing Wu; Dongbao Yang; Sicheng Zhao; Can Ma; Yu Zhou` | [来源](https://arxiv.org/abs/2509.21950v3) |
| 35 | `meera2026` | **MISMATCH** | 作者缺失、venue 缺失 | `authors ← Fuqiang Niu; Yong Liao; Xiaojiang Peng; Hu Huang; Bowen Zhang`<br>`venue ← Pattern Recognition` | [来源](https://doi.org/10.1016/j.patcog.2026.113922) |
| 38 | `zhao2026pap` | **MISMATCH** | paper_url 不是目标论文直达页 | `paper_url ← https://openaccess.thecvf.com/content/CVPR2026/papers/Zhao_Prototype-as-Prompt_Multimodal_Sentiment_Prototypes_Endowing_Large_Language_Models_the_Capability_CVPR_2026_paper.pdf`（当前仅链接到 Highlight 总表） | [来源](https://cvpr.thecvf.com/virtual/2026/poster/36299) |
| 40 | `cheng2024emotionllama` | **MISMATCH** | 作者被截断 | `authors ← Zebang Cheng; Zhi-Qi Cheng; Jun-Yan He; Jingdong Sun; Kai Wang; Yuxiang Lin; Zheng Lian; Xiaojiang Peng; Alexander Hauptmann` | [来源](https://arxiv.org/abs/2406.11161) |
| 41 | `xu2024secap` | **MISMATCH** | 作者被截断、venue 缺失 | `authors ← Yaoxun Xu; Hangting Chen; Jianwei Yu; Qiaochu Huang; Zhiyong Wu; Shi-Xiong Zhang; Guangzhi Li; Yi Luo; Rongzhi Gu`<br>`venue ← AAAI 2024` | [来源](https://doi.org/10.1609/aaai.v38i17.29902) |
| 42 | `lian2025affectgpt` | **MISMATCH** | 作者被截断 | `authors ← Zheng Lian; Haoyu Chen; Lan Chen; Haiyang Sun; Licai Sun; Yong Ren; Zebang Cheng; Bin Liu; Rui Liu; Xiaojiang Peng; Jiangyan Yi; Jianhua Tao`<br>`paper_url ← https://proceedings.mlr.press/v267/lian25a.html`（PMLR 正式论文集页比受阻的 OpenReview 页更直接） | [来源](https://proceedings.mlr.press/v267/lian25a.html) |
| 43 | `feallm2025` | **MISMATCH** | 作者缺失 | `authors ← Zhuozhao Hu; Kaishen Yuan; Xin Liu; Zitong Yu; Yuan Zong; Jingang Shi; Huanjing Yue; Jingyu Yang` | [来源](https://doi.org/10.1145/3746027.3755352) |
| 44 | `emochat2025` | **MISMATCH** | 作者缺失 | `authors ← Qinfu Xu; Liyuan Pan; Shaozu Yuan; Yiwei Wei; Chunlei Wu` | [来源](https://doi.org/10.1145/3746027.3754762) |
| 49 | `graphemo2026` | **MISMATCH** | 标题、作者缺失 | `title ← A Graph-Enhanced MLLM for Hierarchical Multimodal Emotion Understanding and Support in Conversations`<br>`authors ← Geng Tu; Taiyu Niu; Xi Zeng; Ruifeng Xu; Min Zhang` | [来源](https://doi.org/10.1145/3805712.3809910) |
| 52 | `affectivecot2025` | **MISMATCH** | 作者缺失 | `authors ← Yuesheng Huang; Jinming Liu; Jiajia Chen; Yihang Lin; Yanmei Chen; Jianwei Dong` | [来源](https://doi.org/10.1145/3746027.3762009) |
| 53 | `agentmer2025` | **MISMATCH** | 作者被截断 | `authors ← Zhengqin Lai; Zhilin Zhu; Xiaopeng Hong; Yaowei Wang` | [来源](https://doi.org/10.1145/3746027.3762011) |
| 54 | `fires2025` | **MISMATCH** | 标题、作者被截断 | `title ← Flexible Thinking for Multimodal Emotional Support Conversation via Reinforcement Learning`<br>`authors ← Fanfan Wang; Xiangqing Shen; Jianfei Yu; Rui Xia` | [来源](https://aclanthology.org/2025.findings-emnlp.70/) |
| 55 | `mermaid2025` | **MISMATCH** | 作者缺失 | `authors ← Zhongyu Yang; Junhao Song; Siyang Song; Wei Pang; Yingfang Yuan` | [来源](https://doi.org/10.18653/v1/2025.emnlp-main.1252) |
| 59 | `cera2026` | **MISMATCH** | 作者缺失 | `authors ← Kejun Liu; Yuanyuan Liu; Ke Wang; Jiahao Zhang; Lei Xu; Chang Tang; Zhe Chen; Yibing Zhan` | [来源](https://doi.org/10.1145/3805622.3810634) |
| 60 | `rha2026erv` | **MISMATCH** | 作者被截断 | `authors ← Hyeongseop Rha; Jeong Hun Yeo; Yeonju Kim; Yong Man Ro` | [来源](https://doi.org/10.1609/aaai.v40i3.37184) |
| 61 | `zhao2026emotionreasoner` | **MISMATCH** | 作者被截断、venue 缺失 | `authors ← Sicheng Zhao; Hongrui Zhang; Daiqing Wu; Duo Huang; Weicheng Hong; Jianyang Sun; Yifeng Chen; Yu Zhou; Guiguang Ding`<br>`venue ← IEEE Transactions on Affective Computing` | [来源](https://doi.org/10.1109/taffc.2026.3700274) |
| 62 | `wu2026facialr1` | **MISMATCH** | 作者被截断、venue 缺失 | `authors ← Jiulong Wu; Yucheng Shen; Lingyong Yan; Haixin Sun; Deguo Xia; Jizhou Huang; Min Cao`<br>`venue ← AAAI 2026` | [来源](https://doi.org/10.1609/aaai.v40i32.39906) |
| 65 | `luo2026msathinker` | **MISMATCH** | 标题 | `title ← C2F-Thinker: Coarse-to-Fine Reasoning with Hint-Guided Reinforcement Learning for Multimodal Sentiment Analysis` | [来源](https://arxiv.org/abs/2604.00013) |
| 67 | `han_merr1` | **MISMATCH** | 作者被截断、venue 缺失 | `authors ← Zhiyuan Han; Beier Zhu; Wenwen Tong; Chengwei Qin; Xinyi Wang; Jiayu Zhang; Jiangnan Chen; Hewei Guo; Dongchuan Ran; Lewei Lu; Xun Yang`<br>`venue ← arXiv` | [来源](https://arxiv.org/abs/2606.27652v1) |
| 68 | `guo2024mplmm` | **MISMATCH** | 作者不一致 | `authors ← Zirun Guo; Tao Jin; Zhou Zhao` | [来源](https://doi.org/10.18653/v1/2024.acl-long.94) |
| 69 | `mosear2025` | **MISMATCH** | 作者缺失 | `authors ← Zhiyuan Han; Beier Zhu; Yanlong Xu; Peipei Song; Xun Yang` | [来源](https://doi.org/10.1145/3746027.3754856) |
| 73 | `he2026ebmc` | **MISMATCH** | 作者被截断 | `authors ← Kang He; Yuzhe Ding; Xinrong Wang; Fei Li; Chong Teng; Donghong Ji` | [来源](https://openaccess.thecvf.com/content/CVPR2026/papers/He_Enhance-then-Balance_Modality_Collaboration_for_Robust_Multimodal_Sentiment_Analysis_CVPR_2026_paper.pdf) |
| 74 | `liu2026fine` | **MINOR** | DOI 缺失 | `doi ← 10.1609/aaai.v40i3.37176` | [来源](https://ojs.aaai.org/index.php/AAAI/article/view/37176) |
| 75 | `midas2026` | **MISMATCH** | 作者缺失 | `authors ← Yuhua Wen; Yingying Zhou; Qifei Li; Yingming Gao; Zhengqi Wen; Jianhua Tao; Ya Li` | [来源](https://doi.org/10.1109/tpami.2026.3713694) |
| 77 | `qamoe2026` | **MISMATCH** | 作者缺失、venue 缺失 | `authors ← Yitong Zhu; Yuxuan Jiang; Guanxuan Jiang; Bojing Hou; Peng Yuan Zhou; Ge Lin; Yuyang Wang`<br>`venue ← ACL 2026` | [来源](https://doi.org/10.18653/v1/2026.acl-long.1461) |
| 78 | `huang2026rcap` | **MINOR** | DOI 缺失 | `doi ← 10.1609/aaai.v40i26.39349` | [来源](https://ojs.aaai.org/index.php/AAAI/article/view/39349) |
| 80 | `tie2026` | **UNVERIFIABLE** | 官方论文页无法取得完整作者/年份/venue 证据 | 暂无法补全：OpenReview 官方记录仍被反自动化验证拦截，必须获取官方 note 中的完整作者列表 | [来源](https://openreview.net/forum?id=Gf4dfX40D4) |
| 81 | `he2026ucea` | **MISMATCH** | 作者被截断 | `authors ← Kang He; Yuzhe Ding; Rao Fu; Yukang Feng; Kaipeng Zhang; Yiming Liu; Fei Li; Chong Teng; Donghong Ji`<br>`doi ← 10.18653/v1/2026.findings-acl.260` | [来源](https://aclanthology.org/2026.findings-acl.260/) |
| 83 | `peng_beyond_invariance` | **MISMATCH** | 作者不一致、venue 缺失 | `authors ← Guimin Hu; Qiwei Peng; Boyan Xu; Ruichu Cai`<br>`venue ← arXiv` | [来源](https://arxiv.org/abs/2610.21403v2) |
| 84 | `liu_fsrf` | **MISMATCH** | venue 缺失、year 缺失 | `year ← 2025`<br>`venue ← IEEE International Conference on Multimedia and Expo (ICME) 2025` | [来源](https://doi.org/10.1109/icme59968.2025.11210154) |
| 85 | `zhang2024analytic_ctta` | **MISMATCH** | 作者被截断、year/venue 与登记出版版本不一致 | `authors ← Yufei Zhang; Yicheng Xu; Hongxin Wei; Zhiping Lin; Xiaofeng Zou; Cen Chen; Huiping Zhuang`<br>`year ← 2025`；`venue ← ACM MM 2025` | [来源](https://doi.org/10.1145/3746027.3755545) |
| 94 | `tracestreaming2026` | **MISMATCH** | 标题、作者缺失 | `title ← Emotion Understanding in Streaming Video with Trajectory-Aware Reliability`<br>`authors ← Qingsong Wang; Qigong Lei; Zitong Wang; Bohan Yu; Zhiang Dong; Jian Liu; Weiqiang Wang; Chang Yao; Jingyuan Chen` | [来源](https://aclanthology.org/2026.emnlp-main.554/) |
| 95 | `eanet2026` | **MISMATCH** | 标题、作者缺失 | `title ← EaNet: Enhanced Multimodal Awareness Alignment Network for Multimodal Aspect-Based Sentiment Analysis`<br>`authors ← Aoqiang Zhu; Min Hu; Xiaohua Wang; Yan Xing; Yiming Tang; Jiaoyun Yang`<br>`doi ← 10.1109/TAFFC.2025.3612991` | [来源](https://ieeexplore.ieee.org/document/11175556/) |
| 96 | `madsc2026` | **MISMATCH** | 标题、作者缺失 | `title ← MADSC: Aspect-aware description and calibrated alignment for unified Multimodal Aspect-Based Sentiment Analysis`<br>`authors ← Tianyu Zhao; Ling-Ang Meng; Dawei Song`<br>`doi ← 10.1016/j.patcog.2026.113712` | [来源](https://oro.open.ac.uk/109854/) |
| 97 | `symmetry2026lvlm` | **MISMATCH** | 标题、作者缺失 | `title ← Parameter-Efficient Adaptation and Benchmarking of Large Vision-Language Models for Multimodal Aspect-Based Sentiment Analysis`<br>`authors ← Ismail Ifakir; El Habib Nfaoui; Abderrahim Zannou`<br>`doi ← 10.3390/sym18091467` | [来源](https://doi.org/10.3390/sym18091467) |
| 98 | `dimasr2026xlmr` | **MISMATCH** | 标题 | `title ← NCL-BU at SemEval-2026 Task 3: Fine-tuning XLM-RoBERTa for Multilingual Dimensional Sentiment Regression` | [来源](https://arxiv.org/abs/2604.08923) |
| 99 | `yu2026dimabsa` | **MISMATCH** | 作者被截断 | `authors ← Liang-Chih Yu; Jonas Becker; Shamsuddeen Hassan Muhammad; Idris Abdulmumin; Lung-Hao Lee; Ying-Lung Lin; Jin Wang; Jan Philip Wahle; Terry Ruas; Natalia Loukachevitch; Alexander Panchenko; Ilseyar Alimova; Lilian Wanzare; Nelson Odhiambo; Bela Gipp; Kai-Wei Chang; Saif M. Mohammad` | [来源](https://aclanthology.org/2026.semeval-1.452/) |
| 100 | `narendiran_gcmf` | **MISMATCH** | 作者被截断、venue 缺失、year 缺失 | `authors ← B. S. Narendiran; Srividya; N. Sumith`<br>`year ← 2025`<br>`venue ← IEEE Access` | [来源](https://doi.org/10.1109/access.2025.3613694) |
| 101 | `semcap_mabsa` | **MISMATCH** | 作者缺失、venue 缺失、year 缺失 | `authors ← Jun Cao; Jiyi Li; Ziwei Yang; Renjie Zhou`<br>`year ← 2025`<br>`venue ← Neural Information Processing (LNCS)` | [来源](https://doi.org/10.1007/978-981-96-6599-0_16) |
| 103 | `jia2026conflict` | **MISMATCH** | 作者被截断 | `authors ← Yifan Jia; Yuntao Du; Kailin Jiang; Yuyang Liang; Qihan Ren; Yi Xin; Rui Yang; Fenze Feng; MingCai Chen; Hengyang Lu; Haozhe Wang; Xiaoye Qu; Qian Li; Dongrui Liu` | [来源](https://doi.org/10.1609/aaai.v40i27.39385) |
| 108 | `merbench` | **MISMATCH** | 作者缺失、venue 缺失、year 缺失 | `authors ← Zheng Lian; Licai Sun; Yong Ren; Hao Gu; Haiyang Sun; Lan Chen; Bin Liu; Jianhua Tao`<br>`year ← 2026`<br>`venue ← IEEE Transactions on Pattern Analysis and Machine Intelligence` | [来源](https://doi.org/10.1109/TPAMI.2026.3653457) |
| 109 | `msmsasm` | **UNVERIFIABLE** | 官方论文页无法取得完整作者/年份/venue 证据 | 无法补全：仓库只验证标题；作者、年份、venue 均无官方论文页证据 | [来源](https://github.com/ttrikn/MSMSA-SM) |

## 全部 109 条记录状态清单

| # | id | 判定 | 主要原始证据 |
|---:|---|---|---|
| 1 | `zadeh2017tfn` | **MISMATCH** | [https://doi.org/10.18653/v1/d17-1115](https://doi.org/10.18653/v1/d17-1115) |
| 2 | `lmf2018` | **MISMATCH** | [https://doi.org/10.18653/v1/p18-1209](https://doi.org/10.18653/v1/p18-1209) |
| 3 | `mfn2018` | **MISMATCH** | [https://doi.org/10.1609/aaai.v32i1.12021](https://doi.org/10.1609/aaai.v32i1.12021) |
| 4 | `zadeh2018mosei` | **MISMATCH** | [https://doi.org/10.18653/v1/p18-1208](https://doi.org/10.18653/v1/p18-1208) |
| 5 | `tsai2019mult` | **MISMATCH** | [https://doi.org/10.18653/v1/p19-1656](https://doi.org/10.18653/v1/p19-1656) |
| 6 | `hazarika2020misa` | **EXACT** | [https://arxiv.org/abs/2005.03545](https://arxiv.org/abs/2005.03545) |
| 7 | `han2021mmim` | **MISMATCH** | [https://doi.org/10.18653/v1/2021.emnlp-main.723](https://doi.org/10.18653/v1/2021.emnlp-main.723) |
| 8 | `yu2021selfmm` | **EXACT** | [https://doi.org/10.1609/aaai.v35i12.17289](https://doi.org/10.1609/aaai.v35i12.17289) |
| 9 | `cenet` | **MINOR** | [https://doi.org/10.1109/TMM.2022.3183830](https://doi.org/10.1109/TMM.2022.3183830) |
| 10 | `sun2022cubemlp` | **MISMATCH** | [https://doi.org/10.1145/3503161.3548025](https://doi.org/10.1145/3503161.3548025) |
| 11 | `liu2022chsimsv2` | **MISMATCH** | [https://doi.org/10.1145/3536221.3556630](https://doi.org/10.1145/3536221.3556630) |
| 12 | `unimse2022` | **EXACT** | [https://arxiv.org/abs/2211.11256](https://arxiv.org/abs/2211.11256) |
| 13 | `yang2023confede` | **MISMATCH** | [https://doi.org/10.18653/v1/2023.acl-long.421](https://doi.org/10.18653/v1/2023.acl-long.421) |
| 14 | `sun2023emtdlfr` | **EXACT** | [https://arxiv.org/abs/2208.07589](https://arxiv.org/abs/2208.07589) |
| 15 | `zhang2023almt` | **EXACT** | [https://doi.org/10.18653/v1/2023.emnlp-main.49](https://doi.org/10.18653/v1/2023.emnlp-main.49) |
| 16 | `wang2023tetfn` | **MISMATCH** | [https://doi.org/10.1016/j.patcog.2022.109259](https://doi.org/10.1016/j.patcog.2022.109259) |
| 17 | `huang2024tmbl` | **MISMATCH** | [https://doi.org/10.1016/j.knosys.2023.111346](https://doi.org/10.1016/j.knosys.2023.111346) |
| 18 | `htrn2025` | **MISMATCH** | [https://doi.org/10.3390/e27080834](https://doi.org/10.3390/e27080834) |
| 19 | `kdmsa2025` | **MISMATCH** | [https://doi.org/10.3390/sym17091401](https://doi.org/10.3390/sym17091401) |
| 20 | `mpid2025` | **MISMATCH** | [https://aclanthology.org/2025.coling-main.291/](https://aclanthology.org/2025.coling-main.291/) |
| 21 | `msamba2025` | **EXACT** | [https://doi.org/10.1609/aaai.v39i2.32120](https://doi.org/10.1609/aaai.v39i2.32120) |
| 22 | `hcgmoe2026` | **MINOR** | [https://arxiv.org/abs/2612.29280](https://arxiv.org/abs/2612.29280)；author project page: https://github.com/lz0513/HCG-MoE |
| 23 | `lagcauot2026` | **MISMATCH** | [https://doi.org/10.3390/e28101062](https://doi.org/10.3390/e28101062) |
| 24 | `gulanbaier2026dpm` | **EXACT** | [https://doi.org/10.1007/s00530-026-02213-0](https://doi.org/10.1007/s00530-026-02213-0) |
| 25 | `scef2026` | **MISMATCH** | [https://ieeexplore.ieee.org/document/11662382/](https://ieeexplore.ieee.org/document/11662382/) |
| 26 | `lu2024twostage` | **MINOR** | [https://doi.org/10.1007/978-981-96-0119-6_41](https://doi.org/10.1007/978-981-96-0119-6_41) |
| 27 | `wu2025icldemo` | **MISMATCH** | [https://arxiv.org/abs/2505.16193](https://arxiv.org/abs/2505.16193) |
| 28 | `uacs2025` | **EXACT** | [https://arxiv.org/abs/2509.04459](https://arxiv.org/abs/2509.04459) |
| 29 | `wu2026openvocab` | **MISMATCH** | [https://arxiv.org/abs/2509.21950](https://arxiv.org/abs/2509.21950) |
| 30 | `fmsa2026` | **EXACT** | [https://doi.org/10.1109/TAFFC.2026.3681216](https://doi.org/10.1109/TAFFC.2026.3681216) |
| 31 | `xie2026maf` | **EXACT** | [https://arxiv.org/abs/2606.15694](https://arxiv.org/abs/2606.15694) |
| 32 | `guo2025lsma` | **EXACT** | [https://doi.org/10.1609/aaai.v39i16.33868](https://doi.org/10.1609/aaai.v39i16.33868) |
| 33 | `yang2025mseadapter` | **EXACT** | [https://arxiv.org/abs/2502.12478](https://arxiv.org/abs/2502.12478) |
| 34 | `omnireadout2026` | **EXACT** | [https://arxiv.org/abs/2606.05713](https://arxiv.org/abs/2606.05713) |
| 35 | `meera2026` | **MISMATCH** | [https://doi.org/10.1016/j.patcog.2026.113922](https://doi.org/10.1016/j.patcog.2026.113922) |
| 36 | `lin2026mgsi` | **EXACT** | [https://arxiv.org/abs/2608.16201](https://arxiv.org/abs/2608.16201) |
| 37 | `mvfa2026` | **EXACT** | [https://arxiv.org/abs/2609.06188](https://arxiv.org/abs/2609.06188) |
| 38 | `zhao2026pap` | **MISMATCH** | [https://cvpr.thecvf.com/virtual/2026/poster/36299](https://cvpr.thecvf.com/virtual/2026/poster/36299) |
| 39 | `sentillm2026` | **EXACT** | [https://arxiv.org/abs/2607.27790](https://arxiv.org/abs/2607.27790) |
| 40 | `cheng2024emotionllama` | **MISMATCH** | [https://arxiv.org/abs/2406.11161](https://arxiv.org/abs/2406.11161) |
| 41 | `xu2024secap` | **MISMATCH** | [https://doi.org/10.1609/aaai.v38i17.29902](https://doi.org/10.1609/aaai.v38i17.29902) |
| 42 | `lian2025affectgpt` | **MISMATCH** | [https://proceedings.mlr.press/v267/lian25a.html](https://proceedings.mlr.press/v267/lian25a.html) |
| 43 | `feallm2025` | **MISMATCH** | [https://doi.org/10.1145/3746027.3755352](https://doi.org/10.1145/3746027.3755352) |
| 44 | `emochat2025` | **MISMATCH** | [https://doi.org/10.1145/3746027.3754762](https://doi.org/10.1145/3746027.3754762) |
| 45 | `omniemotion` | **EXACT** | [https://arxiv.org/abs/2501.09502](https://arxiv.org/abs/2501.09502) |
| 46 | `lightmer2026` | **EXACT** | [https://arxiv.org/abs/2607.12787](https://arxiv.org/abs/2607.12787) |
| 47 | `emoomni2026` | **EXACT** | [https://arxiv.org/abs/2602.21900](https://arxiv.org/abs/2602.21900) |
| 48 | `emotionllamav2_2026` | **EXACT** | [https://arxiv.org/abs/2601.16449](https://arxiv.org/abs/2601.16449) |
| 49 | `graphemo2026` | **MISMATCH** | [https://doi.org/10.1145/3805712.3809910](https://doi.org/10.1145/3805712.3809910) |
| 50 | `nanoemox2026` | **EXACT** | [https://arxiv.org/abs/2603.02123](https://arxiv.org/abs/2603.02123) |
| 51 | `oneemo2026` | **EXACT** | [https://arxiv.org/abs/2608.06013](https://arxiv.org/abs/2608.06013) |
| 52 | `affectivecot2025` | **MISMATCH** | [https://doi.org/10.1145/3746027.3762009](https://doi.org/10.1145/3746027.3762009) |
| 53 | `agentmer2025` | **MISMATCH** | [https://doi.org/10.1145/3746027.3762011](https://doi.org/10.1145/3746027.3762011) |
| 54 | `fires2025` | **MISMATCH** | [https://doi.org/10.18653/v1/2025.findings-emnlp.70](https://doi.org/10.18653/v1/2025.findings-emnlp.70) |
| 55 | `mermaid2025` | **MISMATCH** | [https://doi.org/10.18653/v1/2025.emnlp-main.1252](https://doi.org/10.18653/v1/2025.emnlp-main.1252) |
| 56 | `acer2026` | **EXACT** | [https://arxiv.org/abs/2612.00684](https://arxiv.org/abs/2612.00684) |
| 57 | `affectagent2026` | **EXACT** | [https://arxiv.org/abs/2604.12735](https://arxiv.org/abs/2604.12735) |
| 58 | `lian2025affectgptr1` | **EXACT** | [https://arxiv.org/abs/2605.06126](https://arxiv.org/abs/2605.06126)；author project page: https://github.com/zeroQiaoba/AffectGPT |
| 59 | `cera2026` | **MISMATCH** | [https://doi.org/10.1145/3805622.3810634](https://doi.org/10.1145/3805622.3810634) |
| 60 | `rha2026erv` | **MISMATCH** | [https://doi.org/10.1609/aaai.v40i3.37184](https://doi.org/10.1609/aaai.v40i3.37184) |
| 61 | `zhao2026emotionreasoner` | **MISMATCH** | [https://doi.org/10.1109/taffc.2026.3700274](https://doi.org/10.1109/taffc.2026.3700274) |
| 62 | `wu2026facialr1` | **MISMATCH** | [https://doi.org/10.1609/aaai.v40i32.39906](https://doi.org/10.1609/aaai.v40i32.39906) |
| 63 | `zhu2026frsr` | **EXACT** | [https://doi.org/10.18653/v1/2026.findings-acl.1519](https://doi.org/10.18653/v1/2026.findings-acl.1519) |
| 64 | `longemo2026` | **EXACT** | [https://arxiv.org/abs/2609.40079](https://arxiv.org/abs/2609.40079) |
| 65 | `luo2026msathinker` | **MISMATCH** | [https://arxiv.org/abs/2604.00013](https://arxiv.org/abs/2604.00013) |
| 66 | `shangguan2026mulcotrd` | **EXACT** | [https://arxiv.org/abs/2508.05234](https://arxiv.org/abs/2508.05234) |
| 67 | `han_merr1` | **MISMATCH** | [https://arxiv.org/abs/2606.27652](https://arxiv.org/abs/2606.27652) |
| 68 | `guo2024mplmm` | **MISMATCH** | [https://doi.org/10.18653/v1/2024.acl-long.94](https://doi.org/10.18653/v1/2024.acl-long.94) |
| 69 | `mosear2025` | **MISMATCH** | [https://doi.org/10.1145/3746027.3754856](https://doi.org/10.1145/3746027.3754856) |
| 70 | `cmc2025` | **EXACT** | [https://arxiv.org/abs/2510.20256](https://arxiv.org/abs/2510.20256) |
| 71 | `li2025thne` | **EXACT** | [https://aclanthology.org/2025.coling-main.192/](https://aclanthology.org/2025.coling-main.192/) |
| 72 | `cmpl2026` | **EXACT** | [https://arxiv.org/abs/2608.20019](https://arxiv.org/abs/2608.20019) |
| 73 | `he2026ebmc` | **MISMATCH** | [https://openaccess.thecvf.com/content/CVPR2026/papers/He_Enhance-then-Balance_Modality_Collaboration_for_Robust_Multimodal_Sentiment_Analysis_CVPR_2026_paper.pdf](https://openaccess.thecvf.com/content/CVPR2026/papers/He_Enhance-then-Balance_Modality_Collaboration_for_Robust_Multimodal_Sentiment_Analysis_CVPR_2026_paper.pdf) |
| 74 | `liu2026fine` | **MINOR** | [https://ojs.aaai.org/index.php/AAAI/article/view/37176](https://ojs.aaai.org/index.php/AAAI/article/view/37176) |
| 75 | `midas2026` | **MISMATCH** | [https://doi.org/10.1109/tpami.2026.3713694](https://doi.org/10.1109/tpami.2026.3713694) |
| 76 | `xu2026molan` | **EXACT** | [https://arxiv.org/abs/2508.09145](https://arxiv.org/abs/2508.09145) |
| 77 | `qamoe2026` | **MISMATCH** | [https://doi.org/10.18653/v1/2026.acl-long.1461](https://doi.org/10.18653/v1/2026.acl-long.1461) |
| 78 | `huang2026rcap` | **MINOR** | [https://ojs.aaai.org/index.php/AAAI/article/view/39349](https://ojs.aaai.org/index.php/AAAI/article/view/39349) |
| 79 | `semmsa2026` | **EXACT** | [https://arxiv.org/abs/2609.30238](https://arxiv.org/abs/2609.30238) |
| 80 | `tie2026` | **UNVERIFIABLE** | [https://openreview.net/forum?id=Gf4dfX40D4](https://openreview.net/forum?id=Gf4dfX40D4) |
| 81 | `he2026ucea` | **MISMATCH** | [https://aclanthology.org/2026.findings-acl.260/](https://aclanthology.org/2026.findings-acl.260/) |
| 82 | `cover2026` | **EXACT** | [https://arxiv.org/abs/2611.20349](https://arxiv.org/abs/2611.20349) |
| 83 | `peng_beyond_invariance` | **MISMATCH** | [https://arxiv.org/abs/2610.21403](https://arxiv.org/abs/2610.21403) |
| 84 | `liu_fsrf` | **MISMATCH** | [https://doi.org/10.1109/icme59968.2025.11210154](https://doi.org/10.1109/icme59968.2025.11210154) |
| 85 | `zhang2024analytic_ctta` | **MISMATCH** | [https://doi.org/10.1145/3746027.3755545](https://doi.org/10.1145/3746027.3755545) |
| 86 | `guo2025ttamsa` | **EXACT** | [https://doi.org/10.1609/aaai.v39i16.33867](https://doi.org/10.1609/aaai.v39i16.33867) |
| 87 | `guo2025continualprompt` | **EXACT** | [https://doi.org/10.18653/v1/2025.naacl-long.219](https://doi.org/10.18653/v1/2025.naacl-long.219) |
| 88 | `guo2025smoothingshift` | **EXACT** | [https://arxiv.org/abs/2503.02616](https://arxiv.org/abs/2503.02616) |
| 89 | `case2026` | **EXACT** | [https://arxiv.org/abs/2610.32481](https://arxiv.org/abs/2610.32481) |
| 90 | `cosa2026` | **EXACT** | [https://doi.org/10.1109/TAFFC.2026.3752087](https://doi.org/10.1109/TAFFC.2026.3752087) |
| 91 | `he2026mmtta` | **EXACT** | [https://doi.org/10.1109/cvpr54509.2026.01403](https://doi.org/10.1109/cvpr54509.2026.01403) |
| 92 | `wu2026emocaliber` | **EXACT** | [https://doi.org/10.1016/j.patcog.2026.113716](https://doi.org/10.1016/j.patcog.2026.113716) |
| 93 | `xiong2026gsb` | **EXACT** | [https://arxiv.org/abs/2605.31193](https://arxiv.org/abs/2605.31193) |
| 94 | `tracestreaming2026` | **MISMATCH** | [https://doi.org/10.18653/2026.emnlp-main.554](https://doi.org/10.18653/2026.emnlp-main.554) |
| 95 | `eanet2026` | **MISMATCH** | [https://ieeexplore.ieee.org/document/11175556/](https://ieeexplore.ieee.org/document/11175556/) |
| 96 | `madsc2026` | **MISMATCH** | [https://oro.open.ac.uk/109854/](https://oro.open.ac.uk/109854/) |
| 97 | `symmetry2026lvlm` | **MISMATCH** | [https://doi.org/10.3390/sym18091467](https://doi.org/10.3390/sym18091467) |
| 98 | `dimasr2026xlmr` | **MISMATCH** | [https://arxiv.org/abs/2604.08923](https://arxiv.org/abs/2604.08923) |
| 99 | `yu2026dimabsa` | **MISMATCH** | [https://arxiv.org/abs/2604.07066](https://arxiv.org/abs/2604.07066) |
| 100 | `narendiran_gcmf` | **MISMATCH** | [https://doi.org/10.1109/access.2025.3613694](https://doi.org/10.1109/access.2025.3613694) |
| 101 | `semcap_mabsa` | **MISMATCH** | [https://doi.org/10.1007/978-981-96-6599-0_16](https://doi.org/10.1007/978-981-96-6599-0_16) |
| 102 | `fan2025mlcl` | **EXACT** | [https://doi.org/10.1109/taffc.2024.3423671](https://doi.org/10.1109/taffc.2024.3423671) |
| 103 | `jia2026conflict` | **MISMATCH** | [https://doi.org/10.1609/aaai.v40i27.39385](https://doi.org/10.1609/aaai.v40i27.39385) |
| 104 | `emoprefer2026` | **EXACT** | [https://arxiv.org/abs/2507.04278](https://arxiv.org/abs/2507.04278)；ICLR 2026 official program: https://iclr.cc/virtual/2026/papers.html |
| 105 | `emotionhallucer2026` | **EXACT** | [https://arxiv.org/abs/2505.11405](https://arxiv.org/abs/2505.11405)；ICLR 2026 official program: https://iclr.cc/virtual/2026/papers.html |
| 106 | `mmeemotion2026` | **EXACT** | [https://arxiv.org/abs/2508.09210](https://arxiv.org/abs/2508.09210)；ICLR 2026 official program: https://iclr.cc/virtual/2026/papers.html |
| 107 | `hmer2026` | **EXACT** | [https://arxiv.org/abs/2609.11154](https://arxiv.org/abs/2609.11154) |
| 108 | `merbench` | **MISMATCH** | [https://doi.org/10.1109/tpami.2026.3653457](https://doi.org/10.1109/tpami.2026.3653457) |
| 109 | `msmsasm` | **UNVERIFIABLE** | [https://github.com/ttrikn/MSMSA-SM](https://github.com/ttrikn/MSMSA-SM) |

## 审计方法与可复核细节

### 数据源与校验规则

1. **Crossref**：对 50 个有 DOI 的记录请求 `api.crossref.org/works/{DOI}`，核对 DOI 返回的标题、作者、出版年份、container-title 和 DOI。`guo2025continualprompt` 在批量请求时遇到一次 429，随后以 ACL Anthology BibTeX 与 DOI 页面复核。
2. **arXiv API**：对有 `arxiv_id` 的记录按批次调用 `export.arxiv.org/api/query?id_list=...`；核对规范化后的标题、完整作者和 arXiv 基础 ID（版本号只用于链接，不把 `v1/v2` 当作不同论文）。
3. **ACL Anthology**：ACL/COLING/Findings/SemEval 记录读取官方 landing page 和 `.bib`；作者按 bib 的完整 `author` 字段核对。
4. **出版社官方页**：MDPI 读取 `citation_title/citation_author/citation_doi/citation_publication_date`；IEEE Xplore 读取页面正文的 title、authors、`Published in`、`Date of Publication`、`DOI`；CVF 读取 Open Access PDF 元数据；ORO 读取 EPrints metadata；PMLR 读取 citation metadata。
5. **OpenReview**：`xmbdACI0xu`（AffectGPT）和 `Gf4dfX40D4`（TIE）的 forum/API 被 OpenReview 反自动化 challenge 拦截；AffectGPT 已用 PMLR 267 的正式论文页替代验证，TIE 仍只能标记为 UNVERIFIABLE。`msmsasm` 按用户规则只允许作者官方 GitHub 项目页，能验证标题，但不能从 README 验证完整作者、年份或 venue。
6. **链接层**：对 109 个 `paper_url` 做 HTTP GET/redirect 检查；87 个 200、11 个 202、11 个 403。403 是 ACM Cloudflare 或 ORO 反自动化，不是“404”；对 403 记录另用 DOI Crossref 元数据或浏览器原始页复核。31 个 `code_url` 全部返回 200。
7. **标题相似度**：仅将大小写、标点和连续空白归一化。任何副标题、模型名前缀、词序或实质词措辞差异都判为 MISMATCH；例如 `FIRES:` / `TRACE-Streaming:` / `GraphEMO:` 前缀在官方 ACL/Crossref 标题中不存在时不当作等价。
8. **作者字段**：要求完整作者序列；`et al.`、`null`、仅保留第一作者或漏作者均不为 EXACT。作者姓名的大小写和常见标点差异可归一化，但不允许用“等”替换作者名单。

### 风险和备注

- `code_url` 可访问不等于“作者专用实现”：`thuiar/MMSA` 和 `awesome-multimodal-adaptation` 是汇总/复现索引，报告中按记录的 caveat 保留这一区别，不把它们伪装成官方论文代码。
- `paper_url` 中 `doi.org` 记录可由 DOI 解析到出版社；ACM 的 403 是站点防护，Crossref 仍确认 DOI 与标题/作者。
- `msmsasm` 的非论文页例外已严格按用户规则处理；其标题可从 GitHub README 验证，但 README 没有完整作者、年份、venue，故不臆造。

## 复核入口

- Crossref：<https://api.crossref.org/works>
- arXiv API：<https://export.arxiv.org/api/query>
- ACL Anthology：<https://aclanthology.org>
- PMLR：<https://proceedings.mlr.press>
- OpenReview：<https://openreview.net>
- IEEE Xplore：<https://ieeexplore.ieee.org>
- CVF Open Access：<https://openaccess.thecvf.com>
- ORO：<https://oro.open.ac.uk>
- MDPI：<https://www.mdpi.com>

