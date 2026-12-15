# DOSSIER — TOE-SYLVA

> 机器可读版本：[dossier.yaml](dossier.yaml)。本文件不构成法律意见，也不宣称任何方案可专利。

## 0. 元信息

| 字段 | 值 |
| :--- | :--- |
| 仓库 | https://github.com/yimeng2026/TOE-SYLVA |
| 生成日期 | 2026-12-15 |
| 检索截止 | 2026-12-15 |
| 结论 | **tool_archive**（工具/资料仓） |
| 一句话理由 | 可构建核心是教科书级结论的小型机器证明，没有新物理预言或独立验证；仓库自身也否认已完成 TOE。 |

## 1. 研究问题

TOE-SYLVA 的可构建 Lean 4 核心，是否构成可复用、可审计的「形式化方法 / 证明资产」？这些资产是否支持任何「万物理论（TOE）」层面的物理主张？

明确不回答：标准模型是否能从某个统一框架导出；连续极限是否存在；任何新粒子或新相互作用的实验预言。

## 2. 主张与边界

| ID | 主张 | 证据 | 边界 / 非主张 |
| :--- | :--- | :--- | :--- |
| C1 | 在钉版 Lean 4 + mathlib 下，核心模块对 CHSH 实内积界（\|S\| ≤ 2√2）、replicator 增量守恒、反应网络秩/deficiency 给出机器检查的证明。 | S13, S1, S2, S7 | 只证明编码后的数学命题；不证明其物理本体；不覆盖复 Hilbert 空间 Tsirelson 界。 |
| C2 | 仓库公开定位明确否认已完成万物理论，并否认以文件数/定理数证明物理真实性。 | S13, S8, S5, S6 | 自述不是独立审计；否认 TOE 不等于否认证明有效。 |
| C3 | 相对 HepLean、指标记号形式化、CHSH rigidity、TrotterZoo，本仓核心在深度与物理语义上更小，新颖性不足。 | S5, S6, S7, S12, S4 | 新颖性低不等于证明错误；未做系统文献计量。 |

## 3. 先验艺术

### 3.1 文献（12 条外部 + 1 条仓库自述）

| 编号 | 年份 | 类型 | 标题 | venue | DOI/URL | 证据级别 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | 2021 | 会议 | The Lean 4 Theorem Prover and Programming Language | CADE 28 | 10.1007/978-3-030-79876-5_37 | peer-reviewed |
| S2 | 2020 | 会议 | The Lean mathematical library | CPP 2020 | 10.1145/3372885.3373824 | peer-reviewed |
| S3 | 2017 | 期刊 | A Formal Proof of the Kepler Conjecture | Forum of Mathematics, Pi | 10.1017/fmp.2017.1 | peer-reviewed |
| S4 | 2023 | 会议 | LeanDojo: Theorem Proving with Retrieval-Augmented Language Models | NeurIPS 36 | 10.52202/075280-0944 | peer-reviewed |
| S5 | 2024 | 预印本 | HepLean: Digitalising high energy physics | arXiv | 10.48550/arXiv.2405.08863 | preprint |
| S6 | 2024 | 预印本 | Formalization of physics index notation in Lean 4 | arXiv | 10.48550/arXiv.2411.07667 | preprint |
| S7 | 2026 | 预印本 | Formalizing CHSH Rigidity in Lean 4 | arXiv | 10.48550/arXiv.2604.03884 | preprint |
| S8 | 2026 | 预印本 | The Future of AI-assisted Physics | arXiv | 10.48550/arXiv.2610.14059 | preprint |
| S9 | 2025 | 期刊 | Formalization of derived categories in Lean/mathlib | Annals of Formalized Mathematics | 10.46298/afm.13609 | peer-reviewed |
| S10 | 2020 | 会议 | A formal proof of the independence of the continuum hypothesis | CPP 2020 | 10.1145/3372885.3373826 | peer-reviewed |
| S11 | 2024 | 期刊 | Solving olympiad geometry without human demonstrations | Nature | 10.1038/s41586-023-06747-5 | peer-reviewed |
| S12 | 2026 | 预印本 | TrotterZoo: A Lean 4 Library for Product Formulas | arXiv | 10.48550/arXiv.2611.27359 | preprint |
| S13 | 2026 | 仓库自述 | TOE-SYLVA README | GitHub | https://github.com/yimeng2026/TOE-SYLVA/blob/main/README.md | unverified（自述） |

### 3.2 专利

| 编号 | 公开号 | 标题 | 申请人 | 公开日 | 法律状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P1 | US12817592B1 | System and method for deterministic orchestration of formally verified software | Caustal, LLC | 2026-12-01 | 授权（PatentGuru 标注；未在 Espacenet/CNIPA 复核） |
| P2 | US12524327B2 | Automated public certification of specifications and software | Formal Vindications SL | 2026-01-13 | 同上 |
| P3 | US12801937B2 | Name-invariant graph neural representations for automated theorem proving | IBM | 2026-11-17 | 同上 |
| P4 | US12705250B2 | Verifiable logical reasoning using GenAI | Oracle | 2026-08-11 | 同上 |
| P5 | US20260030529A1 | Automatic theorem solver | Cavenwell Industrial AI Corp. | 2026-01-29 | 申请中（A1 公开；未确认） |

## 4. 新颖性判断

- 等级：**low**
- 最接近：S5（HepLean）、S6（指标记号）、S7（CHSH rigidity）、S12（TrotterZoo）。
- 差异点：把「证据分级、负结果登记、禁 sorry/禁新公理」写进治理；核心刻意保持小规模；明确区分编译、机器证明与物理语义。
- 反向检验：去掉「证据治理」外壳后，剩下的 CHSH/replicator/反应网络定理均是教科书结论的小型复述，不足以单独成文。

## 5. 可证伪的证据计划

- **预注册判据**：钉版工具链；零 sorry、零新增 axiom；`#print axioms` 仅允许 `propext`、`Classical.choice`、`Quot.sound`；CHSH 必须为实内积版本。
- **对照**：把界改成 2√2 + ε 必须失败；删掉单位向量/实内积假设必须失败；干净 checkout 重建。
- **零模型**：把陈述替换为 `True` 仍能构建，说明构建器不检查语义；随机采样只算数值支持；定理数/行数只作规模对照。
- **失败条件**：出现 sorry/新 axiom/未声明假设；陈述偷换为复 Hilbert 空间；无法从干净 checkout 重建；出现经实验支持的新物理预言（当前没有）。

## 6. 专利 landscape

检索式：

| ID | 数据库 | 检索式 | 日期 | 结果 |
| :--- | :--- | :--- | :--- | :--- |
| Q1 | PatentGuru（Google Patents 索引） | `"formal verification" software` | 2026-12-15 | 217 |
| Q2 | PatentGuru（Google Patents 索引） | `"theorem proving"` | 2026-12-15 | 329 |

结果集中在形式化验证编排、公开认证、神经/GenAI 辅助定理证明等软件方法；**未检索到**针对具体物理定理机器证明本身的专利（截至检索日）。任何候选权利要求都会落在通用软件/抽象数学方法，面临客体适格性与先验艺术双重风险。**不建议申请。**

> 以上不是权利要求书，不构成可专利性判断。

## 7. 许可与 FTO

- 本仓许可：CC-BY-4.0（LICENSE）。
- 风险点：CC-BY-4.0 主要面向文本/数据，未包含明确专利许可；Lean 4 与 mathlib 需分别核对；landscape 中存在授权软件专利。
- FTO 风险：**medium**。
- 免责声明：本文件不构成法律意见；FTO 需专业机构复核。

## 8. 发表路径

- 目标：**不投稿**。若未来出现独立可复用的新定理，可考虑 CPP/ITP 工具报告；当前不满足。
- 预印本：无。
- 可复现产物：钉版构建脚本、核心模块与 `#print axioms` 记录、失败对照构建日志。

## 9. 局限与未验证项

1. 未做独立第三方审计；构建 job 数与零 sorry 结论尚未外部复现。
2. 仓库含大量 generated/Proven 文件；本次只评估可构建核心。
3. CHSH 是实内积版本，不是复 Hilbert 空间/量子信息意义上的完整 Tsirelson 证明。
4. 专利状态仅来自 PatentGuru，未在 Espacenet/CNIPA 官方登记簿复核。
5. 未做系统文献计量，不能排除未检索到的同主题工作。

## 10. 结论

**tool_archive** — 证明资产可用于教学、回归与审计演练，但缺少新定理、新物理映射或独立验证，不足以支撑论文；专利方向只有通用软件方法，且先验艺术密集，不建议申请。若坚持投稿，需先给出相对 HepLean/CHSH rigidity 的新定理与独立复核记录。

未验证项：专利法律状态（P1–P5）、仓库自述构建数字、全部 Lean 文件的逐行审查。
