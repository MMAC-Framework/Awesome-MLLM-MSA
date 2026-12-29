## 从研究问题选论文

**多模态情感分析（MSA）** 研究如何结合文本、语音、视频或图像判断情感。复现实验时，先确定模型要预测什么，再选能回答同一个问题的基线。

- **视频情感强度预测**。从 [CMU-MOSI 非对齐榜单](/leaderboards/#cmu_mosi_unaligned) 和 [CMU-MOSEI 非对齐榜单](/leaderboards/#cmu_mosei_unaligned) 入手，核对语音和视频特征是否按词对齐。
- **中文多模态情感分析**。对照 [CH-SIMS 与 CH-SIMSv2 数据划分](/guides/ch-sims-benchmarks/)，区分多模态标签与单模态标签。
- **图文方面级情感分析（MABSA）**。查看 [Twitter-2015 和 Twitter-2017 的联合抽取结果](/leaderboards/#twitter_mabsa_jmasa_f1)。模型需要同时找出评价对象和情感极性。若题目已经给出评价对象，请看 [MASC 与 JMASA 的区别](/guides/mabsa/)。
- **缺失模态**。对照 [SemMSA 的模态内缺失实验](/guides/missing-modality/)，检查丢失的是整路输入，还是某一模态的部分时间片段。

## 为什么同一个模型会有两个 Acc-2？

以 [HCG-MoE 原文表 1](https://arxiv.org/pdf/2612.29280v1#page=6) 为例，CMU-MOSI 的两个二分类准确率分别是 **83.67%（Has-0）** 和 **86.08%（Non-0）**。前者保留真实标签为零的样本，将零归入非负类。后者去掉这些样本，预测值必须大于零才算正类。两者相差 2.41 个百分点，来自评测口径变化。

[查看两种口径的计算示例和原始评测代码](/guides/cmu-mosi-mosei-benchmarks/)

## 中文数据集怎么选？

[CH-SIMS 原论文](https://aclanthology.org/2020.acl-main.343/) 提供 2,281 个片段。[CH-SIMSv2 原论文正文](https://arxiv.org/pdf/2209.02604#page=5) 报告 4,402 个有标注片段和 10,161 个无标注片段。[表 1](https://arxiv.org/pdf/2209.02604#page=9) 列出的训练集 2,722、验证集 647、测试集 1,034 相加为 4,403，与正文相差一个片段。做半监督实验时，请分别说明用了哪些有标注和无标注样本，并核对[数据集目录](/datasets/)中的训练、验证和测试划分。

## 如何开始复现？

1. 从[综述](/surveys/)或[组会阅读路线](/reading/)选择研究方向，查找[多模态大模型论文](/papers/)。
2. 在[代码与项目目录](/code/)查找实现。共享框架可能使用不同的特征提取器，请记录具体版本。
3. [下载论文元数据、评测表和 BibTeX](/downloads/)，按原文表号、随机种子和评测指标核对结果。

本项目由 [Aplus 云组会](https://github.com/Aplus-Nexus) 发起。欢迎到 [GitHub 仓库](https://github.com/MMAC-Framework/Awesome-MLLM-MSA) 点 Star 或提交带原始出处的更正。
