# scholar-ip-kit

> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-24 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/scholar-ip-kit/commits/main) · **横向基础设施**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

学术与专利前置包（academic & patent pre-dossier）工具与试点 dossier。

目标：在写论文或报专利之前，先把「研究问题、主张与边界、先验艺术、新颖性、可证伪证据计划、专利 landscape、许可/FTO、发表路径、局限」固定成可复核的记录。**不编引用，不编专利号，不把「未检索到」写成「不存在」，不提供法律意见。**

## 目录

```text
schema/dossier.schema.json     # dossier 的 JSON Schema（2020-12）
templates/DOSSIER.md           # 人类可读模板
templates/dossier.yaml         # 机器可读模板（含 TODO，未填完会 FAIL）
tools/dossier_check.py         # 零业务依赖校验 CLI（YAML 需 PyYAML）
docs/METHOD.md                 # 文献/专利检索协议、证据分级、判定规则
dossiers/<repo>/dossier.yaml   # 试点前置包
dossiers/<repo>/DOSSIER.md     # 同上，人类可读版本
tests/                         # 校验器单元测试
```

## 快速开始

```bash
python3 -m pip install -r requirements.txt
python3 tools/dossier_check.py dossiers/TOE-SYLVA/dossier.yaml
python3 tools/dossier_check.py dossiers/*/dossier.yaml --min-sources 10
python3 tools/dossier_check.py dossiers/*/dossier.yaml --json > report.json
python3 tools/dossier_check.py dossiers/*/dossier.yaml --strict   # 发表前
python3 -m unittest discover -s tests -v
```

校验器**离线**运行：它检查记录是否完整、引用格式是否合法、claims 是否有证据与边界、patent 是否记录检索式与法律状态来源；它不联网核验 DOI/专利，也不判断内容真伪。

## 状态语义

| 状态 | 含义 | 退出码 |
| :--- | :--- | :--- |
| `PASS` | 该项通过结构检查 | — |
| `FAIL` | 缺字段、格式错误、引用悬空、claims 无证据/边界、patent 无检索式/状态 | 1 |
| `NOT_VERIFIED` | 记录存在，但未在官方库/全文核验（如专利状态「未确认」、预印本、仅有 DOI 未解析 URL） | 默认 0；`--strict` 下为 1 |

`NOT_VERIFIED` 不是失败，而是必须保留在报告里的不确定性。把它改成 `PASS` 需要证据，不是改措辞。

## dossier 字段

`schema/dossier.schema.json` 定义以下必填字段：

| 字段 | 内容 |
| :--- | :--- |
| `repo` / `repo_name` | 目标仓库 URL 与名称 |
| `research_question` | 可检验的研究问题（含明确不回答什么） |
| `verdict` | `paper` / `patent_candidate` / `tool_archive` |
| `claims` | 每条含 `statement`、`evidence`（来源编号）、`boundary`（非主张/边界） |
| `prior_art` | 文献与专利编号 |
| `novelty` | 新颖性等级、最接近工作、差异点 |
| `evidence_plan` | 预注册判据、对照、零模型、失败条件 |
| `patent_landscape` | 检索式（数据库/检索式/日期）、公开号、申请人、状态与状态来源 |
| `license_fTO` | 许可、FTO 风险、说明、免责声明 |
| `publication_path` | 目标 venue、预印本、可复现产物 |
| `limitations` | 局限与未验证项（≥3） |
| `sources` | ≥10 条可解析来源，含 DOI/URL、年份、类型、证据级别、核验日期 |

## 试点 dossier

| 仓库 | 结论 | 说明 |
| :--- | :--- | :--- |
| [TOE-SYLVA](dossiers/TOE-SYLVA/DOSSIER.md) | `tool_archive` | 贡献是小型形式化证明资产与证据治理，不是「万物理论」；不足以支撑 TOE 论文，也不建议申请专利 |
| [score-universal-ir](dossiers/score-universal-ir/DOSSIER.md) | `paper` | 规则即数据的跨记谱法无损 IR + 原生确定性 MIDI + 复现胶囊，可做系统/资源论文；专利先验艺术密集，不建议 |
| [drug-line](dossiers/drug-line/DOSSIER.md) | `tool_archive` | 「度量衡 + 账本」目前是 3 个 ADMET 数据集的可复算基线，够做资料仓；升级为 benchmark 论文需扩数据集与独立复现 |

每份 dossier 的结论均附证据编号与专利公开号；未确认项在文末列出。

## 设计约束

1. **不编造**：DOI 必须能解析；专利公开号必须来自检索结果；状态未知就写「未确认」。
2. **主张必须可证伪**：每条 claim 必须有 evidence 与 boundary；没有边界的主张视为 `FAIL`。
3. **区分公开与授权**：`US...A1` 是申请公开，不是授权；法律状态必须写来源。
4. **不是法律意见**：`license_fTO.disclaimer` 必须包含免责声明；FTO 结论需专业机构复核。
5. **不改目标仓库**：dossier 只放在本仓 `dossiers/` 下，不修改被评估仓库。

## CI

`.github/workflows/ci.yml` 在 Python 3.11/3.12/3.13 上运行：

- 单元测试；
- JSON Schema 校验；
- `dossier_check.py --min-sources 10`（非 strict，保留 `NOT_VERIFIED`）。

## 许可

MIT，见 [LICENSE](LICENSE)。第三方文献与专利的版权归各自权利人；本仓只记录元数据与链接。
