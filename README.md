# 波普设计知识库｜Pop Design Knowledge Base

**专题**：波普设计的视觉语言与形式转译（1950—1970）
**用途**：《设计史论》课程任务一 · 专题知识库建设

> 本仓库采用「规则契约 + 来源登记 + 知识元 + 关系 + 工作台」双层结构：
> 上半是可机读的知识库，下半是 GitHub Pages 展示的工作台前端。

## 快速导航

| 入口 | 说明 |
|---|---|
| [REPORT.md](REPORT.md) | 建设报告（与 Word 交付版同稿，四模块／五表／两张局部高清子图） |
| [deliverables/波普设计知识库建设报告.docx](deliverables/波普设计知识库建设报告.docx) | 可打印 Word 报告（最终交付版） |
| [deliverables/波普设计知识库建设报告-表格汇总.xlsx](deliverables/波普设计知识库建设报告-表格汇总.xlsx) | 报告表格汇总（Excel） |
| [01-rules/](01-rules/) | 规则契约：9 类 KU、字段、44 谓词、证据 9 列、八原则七步契约 |
| [02-sources/registry.csv](02-sources/registry.csv) | 来源登记（29 条，S01–S29） |
| [02-sources/fulltext/](02-sources/fulltext/) | 48 份来源全文 MD（含 OCR 版本） |
| [03-knowledge/units/](03-knowledge/units/) | 82 张知识元卡片（按 9 类分目录） |
| [03-knowledge/tables/relations.csv](03-knowledge/tables/relations.csv) | 关系表（92 条：65 formal / 27 pending） |
| [03-knowledge/tables/stats.json](03-knowledge/tables/stats.json) | 真实统计 |
| [04-scripts/](04-scripts/) | 校验与图数据生成脚本 |
| [05-graph/graph.json](05-graph/graph.json) | 图谱数据（供前端读取） |
| [06-process/PROCESS.md](06-process/PROCESS.md) | 制作流程与人机分工、四证记录 |
| [gallery/index.html](gallery/index.html) | 工作台前端（侧栏＋看板＋D3 散点图＋证据面板） |

## 真实统计

- 知识元 **82** ｜ 正式关系 **65** ｜ 待证关系 **27** ｜ 来源登记 **29** ｜ 校验错误 **0**
- KU 分布：term 22 · person 17 · work 14 · publication 9 · institution 5 · place 5 · procedure 4 · event 3 · archive 3

## 工作台页面

GitHub Pages 已开启（Settings → Pages → Deploy from a branch → main / root）。仓库首页自动跳转到工作台：

`https://2585028846tt.github.io/pop-design-1950-1970/`

工作台直达地址：

`https://2585028846tt.github.io/pop-design-1950-1970/gallery/`

## 设计说明

- 铁律：**Agent 做语义，脚本做机械**。脚本只校验受控值、端点、inverse 与计数。
- 状态诚实：OCR 来源无逐页锚点，上限 `partially_verified`；pending 边不进正式统计；不臆造页码。
- 视觉语法：MoMA 7 件作品按三层观看／四类陈述／四证记录留档。
- PDF 原件因体积过大不入库，全文以同名 MD 形式保存于 `02-sources/fulltext/`。
- 交付同步：`REPORT.md` 与 `deliverables/` 内 Word 报告为同一最终稿；纸面报告只保留两张核心关联子图，全景网络在线查看。
