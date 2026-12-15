# DOSSIER — drug-line

> 机器可读版本：[dossier.yaml](dossier.yaml)。本文件不构成法律意见，也不宣称任何方案可专利。

## 0. 元信息

| 字段 | 值 |
| :--- | :--- |
| 仓库 | https://github.com/yimeng2026/drug-line |
| 生成日期 | 2026-12-15 |
| 检索截止 | 2026-12-15 |
| 结论 | **tool_archive**（资料/工具仓，暂不投稿） |
| 一句话理由 | 3 个 ADMET 数据集、单一种子、L0–L2 证据，够做可复算资料仓；不足以支撑 benchmark 论文，也不构成专利候选。 |

## 1. 研究问题

在固定数据快照、固定 scaffold split 与固定种子下，预注册的零模型/朴素基线、评测卡与主张审计，能否为 ADMET 与多药安全研究提供可复算、可审计的「度量衡 + 账本」，而不越界为药物发现或临床结论？

明确不回答：某个分子是否有效/安全；临床如何用药；多药相互作用在真实人群中如何因果作用。

## 2. 主张与边界

| ID | 主张 | 证据 | 边界 / 非主张 |
| :--- | :--- | :--- | :--- |
| C1 | 三个 ADMET 数据集上，Morgan + RF 相对均值零模型的测试集 MAE 改善为 23.73%、26.43%、26.38%，均超过预注册 ≥10%。 | S15, S1, S3 | 单种子点估计；不做显著性；不是药物发现结论；未做 L3 外部验证。 |
| C2 | 证据账本只登记 L0 预注册、L1 可复算、L2 零模型对照；L3/L4 未做，禁止把计算预测升格为实验事实。 | S14, S8, S9, S7 | 证据等级是自述，未独立审计；报告框架不证明结果正确。 |
| C3 | 现有 ADMET 平台/基准提供数据、预测或生成评测，但未提供「预注册 + 快照哈希 + 零模型 + 主张审计」的同一账本；差异在治理而非精度。 | S2, S3, S11, S12, S13 | 未做精度头对头；账本是流程贡献，不是新模型/新化学发现。 |

## 3. 先验艺术

### 3.1 文献（13 条外部 + 2 条仓库自述）

| 编号 | 年份 | 类型 | 标题 | venue | DOI/URL | 证据级别 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | 2018 | 期刊 | MoleculeNet | Chemical Science | 10.1039/C7SC02664A | peer-reviewed |
| S2 | 2024 | 期刊 | ADMET-AI | Bioinformatics | 10.1093/bioinformatics/btae416 | peer-reviewed |
| S3 | 2021 | 预印本 | Therapeutics Data Commons | arXiv | 10.48550/arXiv.2102.09548 | preprint |
| S4 | 2018 | 期刊 | Deep learning improves prediction of drug–drug and drug–food interactions | PNAS | 10.1073/pnas.1803294115 | peer-reviewed |
| S5 | 2022 | 期刊 | DDInter | Nucleic Acids Research | 10.1093/nar/gkab880 | peer-reviewed |
| S6 | 2017 | 期刊 | What is polypharmacy? A systematic review of definitions | BMC Geriatrics | 10.1186/s12877-017-0621-2 | peer-reviewed |
| S7 | 2008 | 期刊 | GRADE | BMJ | 10.1136/bmj.39489.470347.AD | peer-reviewed |
| S8 | 2024 | 期刊 | TRIPOD+AI | BMJ | 10.1136/bmj-2023-078378 | peer-reviewed |
| S9 | 2019 | 期刊 | PROBAST | Annals of Internal Medicine | 10.7326/M18-1376 | peer-reviewed |
| S10 | 2015 | 期刊 | Reproducibility in Science | Circulation Research | 10.1161/CIRCRESAHA.114.303819 | peer-reviewed |
| S11 | 2019 | 期刊 | GuacaMol | J. Chem. Inf. Model. | 10.1021/acs.jcim.8b00839 | peer-reviewed |
| S12 | 2020 | 期刊 | MOSES | Frontiers in Pharmacology | 10.3389/fphar.2020.565644 | peer-reviewed |
| S13 | 2024 | 期刊 | ADMETlab 3.0 | Nucleic Acids Research | 10.1093/nar/gkae236 | peer-reviewed |
| S14 | 2026 | 仓库自述 | drug-line README | GitHub | https://github.com/yimeng2026/drug-line/blob/main/README.md | unverified |
| S15 | 2026 | 仓库生成 | ADMET 基线指标表 | GitHub | https://github.com/yimeng2026/drug-line/blob/main/reports/admet_baseline_metrics.md | unverified |

### 3.2 专利

| 编号 | 公开号 | 标题 | 申请人 | 公开日 | 法律状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P1 | US20260378564A1 | Comprehensive EHR System with Pharmacogenomic… Data | Mostafa Abdallah Abdelmonem | 2026-11-26 | 申请中（未确认） |
| P2 | US11996192B2 | Digital human replicas for remote patient monitoring | Sanctiphi Tech Inc. | 2024-05-28 | 授权（PatentGuru 标注；未复核） |
| P3 | US11869645B2 | Safe and accurate self administration of medications | Illuminate Health, Inc. | 2024-01-09 | 授权（PatentGuru 标注；未复核） |
| P4 | US12818972B2 | Compound-protein ML representations for bioactivity predictions | Recursion Pharmaceuticals | 2026-12-01 | 授权（PatentGuru 标注；未复核） |
| P5 | US20260038647A1 | Compound-protein ML representations for bioactivity predictions | Recursion Pharmaceuticals | 2026-02-05 | 申请中（未确认） |

## 4. 新颖性判断

- 等级：**low**
- 最接近：S1（MoleculeNet）、S2（ADMET-AI）、S3（TDC）、S11（GuacaMol）。
- 差异点：预注册先于结果；快照带 SHA-256/MD5 与许可；零模型先钉死；评测卡 + RIA 主张审计把「能声称什么」机器化。
- 反向检验：去掉治理层，只剩「3 个 ADMET 数据集上的 RF 基线」，属于常规工程复现，不构成论文主张。

## 5. 可证伪的证据计划

- **预注册判据**：三数据集分别判定 `MAE_rf ≤ 0.90 × MAE_mean`；seed=42；scaffold split 0.7/0.1/0.2；快照哈希与 manifest 一致；骨架无交集；单次拟合不做调参。
- **对照**：均值/中位数零模型；打乱标签的 RF（应退化）；重复 scaffold/泄漏检查；`DummyRegressor` 交叉核对。
- **零模型**：训练均值、训练中位数、常数 0。
- **失败条件**：任一数据集未达 10% 改善；快照哈希不符；骨架交集非空；换种子后改善消失；任何 L1/L2 被写成 L3/L4。

## 6. 专利 landscape

| ID | 数据库 | 检索式 | 日期 | 结果 |
| :--- | :--- | :--- | :--- | :--- |
| Q1 | PatentGuru（Google Patents 索引） | `"drug-drug interaction" alert` | 2026-12-15 | 32 |
| Q2 | PatentGuru（Google Patents 索引） | `ADMET prediction` | 2026-12-15 | 33 |

结果集中在 DDI 告警/临床决策支持与 ADMET 生物活性预测，均要求具体模型、数据或临床工作流特征。本仓的「度量衡 + 账本」是流程与记录层，缺少可保护的技术效果；**未检索到**直接覆盖该组合的公开号，**不建议申请**。

> 以上不是权利要求书，不构成可专利性判断。

## 7. 许可与 FTO

- 本仓许可：MIT。
- 数据许可：TDC 页面 CC BY 4.0，部分上游 Dataverse 为 CC0 1.0，原始作者存在「Not Specified」；再分发前逐项核对，不得简化。
- 风险点：DDI/ADMET 专利存在；数据许可不确定。
- FTO 风险：**medium**。
- 免责声明：本文件不构成法律意见；FTO 需专业机构复核。

## 8. 发表路径

- 当前：**不投稿**。
- 升级条件：≥10 个端点、多种子、L3 外部验证、与 ADMET-AI/ADMETlab 的头对头；之后可考虑 Journal of Cheminformatics data note / ReScience / NeurIPS Datasets & Benchmarks。
- 可复现产物：钉版环境与 lock、快照 + SHA-256 + manifest、预注册文件、评测卡与 RIA 回执。

## 9. 局限与未验证项

1. 只有 3 个 ADMET 回归数据集，单一种子，无多种子敏感性分析。
2. 未做 L3 外部验证或 L4 湿实验；所有数字都是计算结果。
3. 未与 ADMET-AI/ADMETlab 做预测精度头对头。
4. TDC/Dataverse 许可存在「Not Specified」不确定点。
5. 专利状态仅来自 PatentGuru，未在 Espacenet/CNIPA 官方登记簿复核。

## 10. 结论

**tool_archive** — 「度量衡 + 账本」作为可复算基础设施是成立的，但目前规模与证据等级不足以支撑 benchmark 论文，也不构成专利候选。建议先扩端点、加种子、做独立复现与外部验证；在此之前，定位为药品线的资料/工具仓。

未验证项：三个数据集的指标未独立重跑、专利法律状态（P1–P5）、数据许可的「Not Specified」项。
