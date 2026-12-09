# 05 证据契约：9 列与状态派生

> 来源：搭建手册 §05-evidence / 05-evidence-record / 05-status-derivation；知识元分析包 §2、§4.3。

## 1. 证据 9 列（evidence table）

| 列 | 含义 |
|---|---|
| evidence_id | 稳定证据行 ID |
| ku_id | 所支持的 KU |
| claim | 被支持的知识陈述（一句可判真假的话） |
| claim_scope | 范围五级：exact / paragraph / section / chapter / work |
| source_id | 来源登记 ID（对应 02-sources/registry.csv） |
| source_file | 实际文件路径，不得为假路径 |
| source_span | 页码／行段／锚点；OCR 来源写"章节（印刷页待核）" |
| independence_group | 独立性分组，同源不重复计为独立支持 |
| note | 限定、冲突、缺口说明 |

## 2. 状态派生（脚本算，不手填晋级）

- `source_backed`：至少一条可定位来源直接支持。
- `partially_verified`：有来源但范围不覆盖整条陈述，或存在待核限定。
- `externally_verified`：经外部权威记录（MoMA 官方页、公开档案）独立核对。
- `model_supported`：仅模型语义判断，无独立来源；不得单独支撑 formal 关系。
- `unverified`：无可用证据。

`consensus` 的 `confirmed` 需至少两条独立来源或一条权威外部记录；来源多但同源不算独立。OCR 来源（本专题 9 份）因无逐页锚点，上限为 `partially_verified`，除非外部页核对完成。

## 3. 四证记录（风格克隆方法，用于视觉语法卡）

每条视觉语法卡保留四项责任记录：
1. **来源**：文件＋页码／锚点（或外部 URL＋访问日期）。
2. **AI 参与**：说明哪一步由模型生成（如"三类观看的候选陈述由模型提出"）。
3. **人工决策**：用户／研究者采纳、修改、驳回的记录。
4. **核验责任**：最终核对者与核验日期；未核验则明确写 `needs_evidence`。

## 4. 三层观看与四类陈述（MoMA 作品视觉语法）

- 三层观看：画面内形式层 → 图像生产层 → 社会语境层。
- 四类陈述：`observation`（可见事实）、`inference`（可争议的推断）、`design_choice`（设计决策归因）、`context`（语境说明）。每类均须带来源定位；不得把 inference 写成 observation。
