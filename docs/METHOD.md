# METHOD — 学术与专利前置包的检索与判定协议

本文件定义 `scholar-ip-kit` 的证据口径。它描述「怎样把一条来源、一条专利、一条主张记成可复核的记录」，不判断科学真伪，也不提供法律意见。

## 0. 适用范围与免责声明

- 适用对象：本团队仓库在写论文、报奖、申请专利或对外发布前的**前置评估**。
- 输出物：`dossiers/<repo>/dossier.yaml`（机器可读）与 `DOSSIER.md`（人类可读），二者必须一致。
- 本协议**不构成法律意见**，不判断可专利性、不判断侵权、不做 FTO 结论。涉及权利要求的最终判断必须由具备资质的专利代理机构/律师复核。
- 检索是**有时点**的。任何「没有检索到」只能写成「截至 `YYYY-MM-DD` 未检索到」，不得写成「不存在」。

## 1. 文献检索协议

### 1.1 数据库与分工

| 数据库 | 用途 | 访问方式 | 备注 |
| :--- | :--- | :--- | :--- |
| OpenAlex | 跨学科主题检索、引文网络 | `api.openalex.org` | 有共享额度；额度耗尽时改用 Crossref/Europe PMC |
| Crossref | DOI 元数据核验、期刊/会议论文检索 | `api.crossref.org`，或 `doi.org` 内容协商 | 高频请求会 429，必须限速 |
| PubMed / Europe PMC | 生物医学、药理学、临床证据 | E-utilities / Europe PMC REST | 药品线主库 |
| arXiv | 预印本、最新形式化与 ML 工作 | `export.arxiv.org/api/query` | 预印本 DOI 前缀 `10.48550/arXiv.` |
| DBLP | CS 会议/作者/venue 核对 | `dblp.org/search/publ/api` | 可能有反爬；失败时改用 DOI 元数据 |
| 出版社页面 | 全文与作者版本 | DOI 解析 | 只记录可公开解析的 DOI/URL |

### 1.2 检索式构造

按「概念块」组合，不把整句自然语言直接丢进检索框：

```
("formal verification" OR "interactive theorem proving" OR "proof assistant")
AND (physics OR "quantum theory" OR "reaction network")
AND (Lean OR Coq OR Isabelle)
```

规则：

1. 至少 2 个同义词/拼写变体进入同一概念块。
2. 记录数据库、检索式、执行日期、命中数、筛选后数量。
3. 预印本与同行评议分开统计；不得用预印本冒充同行评议。
4. 综述只用于定位原始文献，主张的证据必须落到原始研究或标准文本。

### 1.3 纳入 / 排除

纳入：

- 直接回答研究问题，或提供被复用的定义/算法/基准/标准；
- 有 DOI 或稳定 URL，且元数据可解析；
- 时间窗默认 `2015-01-01` 至检索日；奠基性工作（如 Flyspeck、MoleculeNet）可突破时间窗，但要注明理由。

排除：

- 只有厂商博客/新闻稿、无法核对方法细节的条目（如必须引用，标记 `corporate-disclosure`）；
- 无法解析的 DOI、只有摘要页且无稳定标识的条目；
- 与仓库主张仅有措辞相似、没有方法或数据关联的文献；
- 二手转述（除非研究对象就是转述本身）。

### 1.4 筛选与去重

1. 标题/摘要筛选，记录排除原因（主题不符、无方法、无法获取全文、重复）。
2. DOI 归一化去重（小写、去 `https://doi.org/` 前缀）。
3. 对关键文献做前向/后向滚雪球，最多两轮；新增条目同样走纳入/排除。
4. 每条来源必须有 `verified_at`：至少完成「DOI 解析成功 + 标题/年份/venue 与记录一致」。
5. 只读了摘要的记录，在 `note` 中写 `abstract-only`；不得据此写强主张。

### 1.5 证据分级

| 级别 | 定义 | `peer_review` 字段 | 允许的结论 |
| :--- | :--- | :--- | :--- |
| E1 | 同行评议期刊/会议论文、正式标准 | `peer-reviewed` | 可作为主证据 |
| E2 | 预印本（arXiv/medRxiv 等），未确认同行评议 | `preprint` | 只能作辅助或「最新进展」 |
| E3 | 企业披露、产品文档、专利说明书 | `corporate-disclosure` | 只能证明「有人这样主张/实现」 |
| E4 | 未核验来源、无法解析的条目 | `unverified` | 不得进入 claims 的证据链 |

校验器对 E4 输出 `NOT_VERIFIED`；`--strict` 下视为失败。

## 2. 专利检索协议

### 2.1 数据库

| 数据库 | 用途 | 备注 |
| :--- | :--- | :--- |
| Google Patents | 全文/分类号/申请人检索，快速定位 | 页面可能对自动化访问不友好；以能打开的镜像/著录页交叉核对 |
| Espacenet | 世界专利库、法律状态、同族 | 法律状态以 Espacenet 的 Legal status 为准 |
| CNIPA（专利检索及分析系统） | 中国专利、同族、法律状态 | 中文关键词与分类号需分别检索 |
| WIPO Patentscope | PCT 国际申请 | 与 US/EP 同族合并 |
| USPTO Patent Center / EPO Register | 授权后状态、审查历史 | 用于复核 granted/lapsed |

### 2.2 检索式

至少覆盖「分类号 + 关键词 + 申请人/时间窗」三类入口：

```
# Google Patents 风格
(CPC=G06F8/30 OR CPC=G06F11/36) AND ("formal verification" OR "theorem proving")

# Espacenet 风格（title/abstract）
ti="music notation" AND ab=(conversion OR interchange)

# 中国专利
(音乐 记谱 OR 乐谱) AND (转换 OR 编码) AND IPC:G10H
```

分类号起点（按主题调整，不构成穷举）：

- 形式化/软件验证：`G06F 8/30`、`G06F 11/36`、`G06F 30/20`、`G06N 5/04`
- 乐谱/音乐信息：`G10H 1/00`、`G10H 7/00`、`G06F 16/68`、`G06F 40/00`
- 药物/临床决策：`G16H 20/10`、`G16H 50/20`、`G16H 70/20`、`G06F 19/00`（旧版）、`A61P`

每条检索必须记录：`id`、`database`、`query`、`executed_at`、结果数、语言、分类号、筛选理由。

### 2.3 法律状态口径

| 记录值 | 含义 | 复核来源 |
| :--- | :--- | :--- |
| `授权` | 已授予专利权 | Espacenet Legal status / USPTO Patent Center |
| `申请中` | 已公开、未授权（A1/A2 等） | Espacenet / Google Patents 著录页 |
| `期限届满` | 因未缴费/到期失效 | Espacenet Legal status |
| `撤回/驳回` | 程序终止 | EPO Register / CNIPA |
| `未确认` | 只看到公开号，未在官方法律状态库复核 | 必须写 `status_source` 与未复核原因 |

硬规则：

1. **公开号 ≠ 授权**。`US2026xxxxxxA1` 是申请公开，不得写成「专利已授权」。
2. 同族只计一次，优先记录与目标市场相关的成员（US/EP/CN）。
3. 专利有 18 个月公开延迟；检索日之后的申请不可能出现，结论必须限定检索日。
4. 法律状态可能滞后；`未确认` 是合法且必要的记录，不是失败。
5. 不把「未检索到」写成「不存在」；应写「截至检索日，在 X 库以 Y 检索式未检索到」。

### 2.4 专利到主张的映射

- 对每条候选专利记录：公开号、标题、申请人、公开日、状态、状态来源、URL、对应检索式。
- 候选权利要求方向只作讨论素材：写清「技术特征 → 技术效果 → 与最接近专利的差异」，不写权利要求书。
- 若差异只落在「用通用计算机实现」或「业务规则」，在 `license_fTO.fto_risk` 与 `limitations` 中明确记录抽象概念/客体适格性风险。

## 3. FTO 与许可

- 记录本仓 SPDX 许可、上游数据/依赖许可、是否 copyleft、是否允许再分发。
- `fto_risk` 只能是 `low / medium / high / unknown`；没有做专业检索时必须是 `unknown`，不得用 `low` 冒充。
- 每条 dossier 必须包含「本文件不构成法律意见」的免责声明。

## 4. 结论判定规则

| 结论 | 最低条件 | 不满足时 |
| :--- | :--- | :--- |
| `paper` | 有可证伪的新主张；与最接近工作有方法级差异；有对照/零模型/失败条件；≥10 条可核验来源；有匹配的 venue | 降级 |
| `patent_candidate` | 有明确技术特征与技术效果；完成检索式与最接近专利对比；FTO 风险已标注；无抽象概念硬伤 | 降级为 `tool_archive` 或仅做防御性公开 |
| `tool_archive` | 贡献主要是工程拼接/复现/资料整理，缺少新颖主张或证据计划 | — |

判定必须回答：「如果删掉工程实现，还剩下什么可发表的命题？」答不上来就不是论文。

## 5. 记录与复现

- 每份 dossier 固定 `generated_at` 与每条来源的 `verified_at`。
- 检索式、命中数、筛选决定可复跑；不记录「凭印象」的引用。
- 提交前运行：

```bash
python3 tools/dossier_check.py dossiers/*/dossier.yaml --min-sources 10
python3 tools/dossier_check.py dossiers/*/dossier.yaml --strict   # 发表前
```

- `FAIL` 必须修复；`NOT_VERIFIED` 必须保留在报告中，直到被官方库或全文核验。

## 6. 已知局限

1. 本协议只校验记录格式与自洽性，不校验论文结论的正确性。
2. 专利法律状态依数据库更新频率而异；`未确认` 不能替代官方登记簿。
3. 预印本可能未同行评议，且可能被撤稿；引用时必须保留 `preprint` 标记。
4. 检索式无法覆盖所有语言与同族；中文/日文/韩文文献需单独检索。
5. 本文件不构成法律意见；可专利性、侵权与 FTO 需专业机构复核。
