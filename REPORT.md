# 《波普设计的视觉语言与形式转译（1950—1970）》专题知识库建设报告

> 设计史论课程任务一｜建设完成日期：2026-12-09
> 知识库形态：规则契约 + 来源登记 + 知识元卡片 + 关系表 + 工作台前端（GitHub Pages）

---

## 模块一 文献来源与数量

### 1.1 专题边界

以波普设计的**视觉语言与形式转译**为唯一主线，时间界定 1950—1970 年。纳入标准：直接讨论形式语言（色彩、复制、拼贴、符号挪用、丝网印刷）或转译机制（艺术→设计、日常物→设计符号）；讨论生成的社会／理论语境且可支撑视觉分析；波普在具体设计媒介中的应用；一手文字与官方图像著录。

### 1.2 数量清单

| 类别 | 条数 | 性质 |
|---|---|---|
| 一手文字文献 | 2 | 1963 沃霍尔访谈、汉密尔顿 1957 定义（转引） |
| 图像著录 | 1（含 7 件作品） | MoMA 官方馆藏著录卡片 |
| 理论原典 | 2 | 《消费社会》《大众文化中的现代艺术》 |
| 通史坐标 | 1 | 王受之《世界现代设计史》 |
| 二手论文／学位论文 | 34 | 核心期刊＋学位论文＋普通期刊 |
| 备查（不计核心） | 4 | 偏离主线或来源存疑，剔除理由留档 |
| **合计** | **44 条文献记录** | 磁盘 48 个 PDF（三本书拆为 7 册）＋48 个同名 MD |

其中 12 条进入来源登记（`02-sources/registry.csv`，S01–S12）：3 条一手、7 条论文、2 条理论原典、1 条通史；独立性分组区分 `primary / secondary / theory`，防止同源重复计为独立支持。

### 1.3 剔除依据

06 类 4 份（1 页错字件、民族工艺个案、园林方向、霍克尼关联弱）不参与知识元抽取；MoMA 12 件中另剔除 5 件（符号功能重复、手法重复、艺术家冷门、归属前卫艺术、地域时间双重边缘），理由留档。损坏 PDF《波普艺术与当代大众文化研究》已移出。

---

## 模块二 制作流程

### 2.1 流程链

**定契约 → 来源登记 → 语义抽取 → 关系连接 → 人工核验 → 呈现 → 报告**，严格遵循搭建手册七步契约：

1. **定契约**：先定 9 类 KU、准入四问、44 谓词、证据 9 列、状态派生，再定数据与检查（`01-rules/`）。
2. **来源登记**：48 份 PDF 转同名 MD，保留 YAML 头与 `<!-- page N -->` 锚点；三本扫描大书拆分（消费社会 2 册、克洛 2 册、王受之 3 册），由用户提供 OCR 正文，补 `extraction_status: ocr` 与 `page_anchor: false`。
3. **语义抽取**：AI 提出候选陈述，人工逐条定稿为 24 张 KU 卡，每卡至少一条可定位来源。
4. **关系连接**：用受控谓词连接，22 条 `formal`、11 条 `pending`（候选边进池，不冒充正式事实）。
5. **人工核验**：`validate.py` 校验谓词受控性、端点存在性、来源存在性、状态合法性，退出码 0；语义审阅由人完成。
6. **呈现**：工作台前端（侧栏＋看板＋面板）＋ D3 力导向散点图，纯静态适配 GitHub Pages。
7. **报告**：统计由脚本从数据现场生成，非手工填写。

### 2.2 人机分工（铁律）

**Agent 做语义，脚本做机械**。AI 负责阅读提炼、候选关系、措辞与发现叙述；脚本只校验受控值、端点、inverse 与计数，不判类型、不判关系方向、不判结构。退出码 0 不等于语义正确，仍需人工审阅。

### 2.3 四证记录

每张视觉语法卡保留四项：来源（文件＋锚点）、AI 参与（哪一步由模型生成）、人工决策（采纳／修改／驳回）、核验责任（核对者与日期，未核验标 `needs_evidence`）。样例见 `06-process/PROCESS.md`。

---

## 模块三 知识标准与分类体系

### 3.1 九类知识元

`person / family / institution / place / work / archive / term / procedure / event`。`topic/theme/dimension/domain` 为涌现结构，不作实体模板；`claim/evidence` 不另立类型。本库实际启用 7 类（无 family / place 实例）。

### 3.2 字段契约

元数据 11 项最小字段（title、name_en、type、evidence_status、sources 及子字段、created、updated），内容三分（描述／名称／基本信息），关系与证据单列。来源子字段含 citation、location、sentence_summary、original_quotes、evidence_ref（doc_id / source_file / source_span）。

### 3.3 关系标准

受控谓词 67 个（32 组 inverse），来自 COPYS `relation-types.yml` 唯一机器源。本库实际使用 9 种：`created_by / located_at / instantiates / uses_procedure / introduced_by / derived_from / author_of / has_subject / cited_by`。禁止自造谓词与历史 generic 类型；共现、同标签、正文链接不自动成边。

### 3.4 证据与状态

`evidence_status` 五值由证据派生：`unverified / source_backed / partially_verified / externally_verified / model_supported`；`consensus` 三值 `tentative / disputed / confirmed`。OCR 来源无逐页锚点，上限 `partially_verified`，不臆造页码、不因字段填满自动晋级。

### 3.5 分类来源

分类体系融合三份材料：搭建手册（七步契约、15 类骨架、总原则）、COPYS.zip（KDS v5.3、8 类 KU、44 谓词、状态诚实）、知识元分析包（9 类字段、来源 9 列、双语模板、relations.csv 权威表）。本专题按九类落地。

---

## 模块四 成果描述与有效性评估

### 4.1 真实统计（脚本现场生成，见 `03-knowledge/tables/stats.json`）

| 指标 | 数值 |
|---|---|
| 知识元（KU） | **24** |
| 正式关系（formal） | **22** |
| 待证关系（pending） | 11 |
| 来源登记 | 12 |
| 校验错误 | 0 |

KU 类型分布：work 7、person 5、term 5、archive 3、institution 2、event 1、procedure 1。
关系谓词分布：located_at 7、created_by 3、introduced_by 3、instantiates 2、has_subject 2、author_of 2、uses_procedure 1、derived_from 1、cited_by 1。

### 4.2 成果形态

- **仓库**：README 总索引＋规则＋来源＋KU＋关系＋脚本＋图谱＋工作台前端。
- **图谱**：`gallery/index.html` 工作台界面——左侧按类型导航、顶部统计看板、中间 D3 力导向散点图（节点按类型着色、可拖拽缩放、点击看证据、按类型筛选、hover 高亮关联）、右侧知识面板显示描述／来源／关系。
- **截图**：见 `gallery/screenshots/`（图谱全景、类型筛选、节点证据面板三张局部高清图）。

### 4.3 知识发现实例

1. **术语命名—定义—图像例证链**：阿洛维（KU-P003）命名「波普艺术」（KU-T001）→ 汉密尔顿（KU-P002）1957 给出十一项定义 → MoMA 7 件作品（KU-W001~007）以馆藏著录例证形式语言。链条由 `introduced_by / introduced_by(pending) / instantiates` 连接，展示"术语—定义—图像"的转译路径。
2. **符号价值的跨文本流变**：鲍德里亚《消费社会》（KU-A002）提出符号价值（KU-T002）→ 宋怡霖论文（S05）将其用于重释波普 → 沃霍尔访谈中的"机器"自述（KU-P001）与丝网印刷（KU-T003）提供艺术家侧证据。该链含一条 `pending`（二手应用非原典直证），体现状态诚实。
3. **媒介意识的中国转译**：1986「波普热」（KU-E001）→ 媒介讨论，与波普术语（KU-T001）关联标 `pending`，说明跨语境传播需外部证据，不臆断因果。

### 4.4 有效性评估与局限

- **可核验性**：每条关系带 source_id 与 source_span；校验脚本零错误；图谱只渲染 formal 边。
- **状态诚实**：OCR 来源不晋级；pending 边不进统计；候选关系进池不删除。
- **局限**：三本大书 OCR 无逐页锚点，印刷页待人工回核；图片引用约 1450 行指向缺失 images/ 目录，本轮未抽图，图像证据以 MoMA 官方链接替代；一手资料获取清单缺失待重建。
- **结论**：知识库达成任务一要求——来源真实可核、流程可复现、标准有契约、成果可统计、发现可论证；局限已在 PROCESS.md 如实归档，不掩盖。

---

## 仓库链接

> GitHub 仓库：https://github.com/2585028846tt/pop-design-1950-1970
> 工作台页面：https://2585028846tt.github.io/pop-design-1950-1970/gallery/ （开启 Pages 后访问）
