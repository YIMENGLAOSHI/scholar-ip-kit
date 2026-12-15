# DOSSIER — score-universal-ir

> 机器可读版本：[dossier.yaml](dossier.yaml)。本文件不构成法律意见，也不宣称任何方案可专利。

## 0. 元信息

| 字段 | 值 |
| :--- | :--- |
| 仓库 | https://github.com/yimeng2026/score-universal-ir |
| 生成日期 | 2026-12-15 |
| 检索截止 | 2026-12-15 |
| 结论 | **paper**（值得写系统/资源论文） |
| 一句话理由 | 「规则即数据的跨记谱法无损 IR + 原生确定性 SMF + 哈希复现胶囊」是可发表的系统集成贡献，但专利先验艺术密集，不建议申请。 |

## 1. 研究问题

一个「规则即数据」的通用乐谱 IR，加上原生确定性 MIDI/版面导出与哈希复现胶囊，能否为符号音乐生成与评测提供可复现、可审计的底层基座，并形成可发表的系统/资源贡献？

明确不回答：生成音乐是否好听；是否优于某个特定生成模型；是否覆盖所有历史记谱法。

## 2. 主张与边界

| ID | 主张 | 证据 | 边界 / 非主张 |
| :--- | :--- | :--- | :--- |
| C1 | 对已提供规则的记谱系统，ScoreIR 支持源文本 → 统一 IR → 还原，规则以 JSON 声明而非硬编码。 | S13, S1, S2 | 只覆盖实际提供规则并纳入测试的系统；不声称「任意乐谱」。 |
| C2 | 原生 SMF Type-1 导出确定性：同一 IRBundle 产生恒定字节串，不依赖外部刻谱程序。 | S13, S3, S12 | 确定性不等于音乐质量；跨 OS/Python 版本仍需独立复现。 |
| C3 | MusicXML/MEI/ABC 解决记谱编码，但未同时提供可执行 IR、规则驱动双向编解码、确定性渲染与复现胶囊；差异在集成与可审计性。 | S1, S2, S9, S10, S12 | 不是新记谱标准；未做系统互操作基准，也未做用户研究。 |

## 3. 先验艺术

### 3.1 文献（12 条外部 + 1 条仓库自述）

| 编号 | 年份 | 类型 | 标题 | venue | DOI/URL | 证据级别 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | 2021 | 标准 | MusicXML 4.0 | W3C CG Final Report | https://www.w3.org/2021/06/musicxml40/ | peer-reviewed（标准） |
| S2 | 2026 | 标准 | MEI Guidelines 5.1 | Music Encoding Initiative | https://music-encoding.org/guidelines/ | peer-reviewed（标准） |
| S3 | 2026 | 标准 | MIDI 1.0 Detailed Specification | MIDI.org | https://midi.org/midi-1-0-detailed-specification | peer-reviewed（标准） |
| S4 | 2026 | 标准 | Introducing SMuFL | SMuFL | https://www.smufl.org/ | peer-reviewed（标准） |
| S5 | 2018 | 预印本 | Music Transformer | arXiv | 10.48550/arXiv.1809.04281 | preprint |
| S6 | 2018 | 预印本 | MAESTRO | arXiv | 10.48550/arXiv.1810.12247 | preprint |
| S7 | 2024 | 预印本 | PDMX | arXiv | 10.48550/arXiv.2409.10831 | preprint |
| S8 | 2024 | 预印本 | Fréchet Music Distance | arXiv | 10.48550/arXiv.2412.07948 | preprint |
| S9 | 2026 | 预印本 | Does Notation Matter? MusicXML Tokenisation… | arXiv | 10.48550/arXiv.2610.34247 | preprint |
| S10 | 2026 | 预印本 | Prismriver: Formalization of Music Theory… in Lean 4 | arXiv | 10.48550/arXiv.2606.19936 | preprint |
| S11 | 2021 | 会议 | MusicBERT | Findings of ACL-IJCNLP 2021 | 10.18653/v1/2021.findings-acl.70 | peer-reviewed |
| S12 | 2020 | 预印本 | Improving Reproducibility in ML Research | arXiv | 10.48550/arXiv.2003.12206 | preprint |
| S13 | 2026 | 仓库自述 | Score Universal IR README | GitHub | https://github.com/yimeng2026/score-universal-ir/blob/main/README.md | unverified（自述） |

### 3.2 专利

| 编号 | 公开号 | 标题 | 申请人 | 公开日 | 法律状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P1 | US20250191558A1 | Digital music composition, performance and production studio system network and methods | BandLab Singapore Pte. Ltd. | 2025-06-12 | 申请中（未确认） |
| P2 | US12387700B2 | Systems and methods for score and screenplay based audio and video editing | William Frederick Moyer | 2025-08-12 | 授权（PatentGuru 标注；未复核） |
| P3 | US20220415289A1 | Mobile App riteTune… feedback on note pitch and rhythms accuracy | Steve Cheng | 2022-12-29 | 申请中（未确认） |
| P4 | US20210383781A1 | Systems and methods for score and screenplay based audio and video editing | William Frederick Moyer | 2021-12-09 | 申请中（未确认） |

## 4. 新颖性判断

- 等级：**moderate**
- 最接近：S1/S2（记谱标准）、S9（记谱 tokenisation 的影响）、S10（乐理规则形式化）、S12（复现性）。
- 差异点：
  1. 规则以 JSON 数据接入，新增记谱法不改引擎；
  2. 原生零依赖 SMF Type-1，同一 IRBundle 输出恒定字节串；
  3. 复现胶囊把命令、判据锚点、产物 SHA-256 封装并支持跨机器 replay；
  4. 同一判定器服务离线确定性与模型增强两档。
- 反向检验：去掉「确定性 + 胶囊」后，只剩一个多记谱法转换器，接近 MusicXML/MEI 转换器；novelty 主要来自可审计的流水线与跨文化规则数据。

## 5. 可证伪的证据计划

- **预注册判据**：
  - ≥100 份乐谱、≥5 种记谱系统（简谱、工尺、Sargam、五线谱钢琴、合奏总分谱）；
  - 支持系统的规范化往返 100% 一致，任何损失登记并计入分母；
  - Linux/macOS × Python 3.10/3.12 生成相同 SHA-256 的 MIDI/SVG/PDF；
  - 独立 MIDI 解析器可读，note-on/off 计数一致；
  - capsule verify/replay 哈希一致。
- **对照**：短曲阳性对照；删/改规则必须失败；MuseScore/LilyPond 外部基线（只记失败模式，不做真值）；关闭宏/骨架的消融。
- **零模型**：恒等变换（往返必过但无语义）、随机 token 洗牌（应大量失败）、常量输出（审计器应抓到）。
- **失败条件**：任一「支持」系统不可解释损失；同版本同输入哈希漂移；外部解析器拒绝；replay 需人工补步骤；互操作基准显示覆盖明显更窄却仍称通用。

## 6. 专利 landscape

| ID | 数据库 | 检索式 | 日期 | 结果 |
| :--- | :--- | :--- | :--- | :--- |
| Q1 | PatentGuru（Google Patents 索引） | `"music notation" conversion` | 2026-12-15 | 9 |
| Q2 | PatentGuru（Google Patents 索引） | `"optical music recognition"` | 2026-12-15 | 12 |

结果集中在乐谱驱动的编辑、识别与教学反馈；**未检索到**直接覆盖「规则即数据 IR + 确定性 SMF + 哈希复现胶囊」组合的公开号（截至检索日）。通用格式转换/渲染流水线先验艺术密集，专利候选价值低，**不建议申请**。

> 以上不是权利要求书，不构成可专利性判断。

## 7. 许可与 FTO

- 本仓许可：MIT。
- 风险点：MusicXML/MEI/SMuFL 规范与字体授权需分别核对；MIDI 规范与 SMF 实现的许可；landscape 中存在乐谱驱动编辑/识别专利。
- FTO 风险：**medium**。
- 免责声明：本文件不构成法律意见；FTO 需专业机构复核。

## 8. 发表路径

- 目标：ISMIR（系统/资源 track）；JOSS 作为工具论文备选。
- 预印本：arXiv（cs.SD / cs.SE）。
- 可复现产物：代码 tag + 冻结依赖、跨记谱法语料与规范化脚本、MIDI/SVG/PDF SHA-256 清单与 capsule、第二台机器 replay 记录。

## 9. 局限与未验证项

1. 仓库自报 994 项测试 + 758 子测试，尚未由外部独立复现。
2. 字节级确定性主要在自测环境验证，跨 OS/字体/库版本差异仍需系统测量。
3. 「无损」只对已提供规则并纳入测试的记谱系统成立。
4. 未做与 MusicXML/MEI 转换器的系统互操作基准，也未做用户研究。
5. 专利状态仅来自 PatentGuru，未在 Espacenet/CNIPA 官方登记簿复核。

## 10. 结论

**paper** — 系统集成与证据链足以支撑一篇 ISMIR 系统/资源论文或 JOSS 工具论文，前提是补齐跨记谱法语料、独立复现与外部互操作基准。不建议做专利候选：差异主要落在通用流水线组合，先验艺术密集，且抽象流程的客体适格性风险高。

未验证项：自报测试数字与确定性、跨平台哈希、专利法律状态（P1–P4）。
