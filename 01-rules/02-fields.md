# 02 字段契约

> 来源：知识元分析包 `PNP-KU/按类型/00-通用规则与元数据.md` §2；搭建手册 §四。

## 1. 三部分分工（铁律）

| 部分 | 存储 | 写什么 |
|---|---|---|
| 元数据 | YAML frontmatter | 双语标题、类型、证据状态、来源与来源定位 |
| 内容 | `## 内容` | 双语描述、字段表、重复条目、散文；每项事实带证据 |
| 关系与证据 | `## 关系与证据` | 身份入口、正式关系；待证关系明确区分 |

**Agent 做语义，脚本做机械**：脚本只校验受控值、端点存在、inverse 一致、统计计数，不判类型、不判关系方向。

## 2. 最小元数据字段

| 字段 | 形式 | 要求 |
|---|---|---|
| `title` | 字符串 | `中文名（English name）` |
| `name_en` | 字符串 | 与 title 英文名一致 |
| `type` | 受控字符串 | person/family/institution/place/work/archive/term/procedure/event |
| `evidence_status` | 受控字符串 | unverified/source_backed/partially_verified/externally_verified/model_supported |
| `sources` | 对象列表 | citation / location / sentence_summary / evidence_ref(doc_id,source_file,source_span) |
| `created` / `updated` | YYYY-MM-DD | 实际日期 |

启用字段：`sub_type`、`tags`、`confidence`、`consensus`、`process_ref`；不填 `relations` 作为正式关系入口（正式关系只写 `relations.csv`）。

## 3. 来源子字段（9 列证据模型的卡内投影）

`sources[].citation`、`location`、`sentence_summary`、`original_quotes[]`、`evidence_ref.doc_id` / `source_file` / `source_span`。
外部网页来源按真实 URL 与访问日期登记，不伪填本地路径。OCR 来源的 `source_span` 写"文件名＋章节（PDF 印刷页待核）"，不得编造页码。

## 4. 正文骨架

```
## 内容
### 描述   （**中文：** / **English:** 语义对应）
### 名称   （字段｜值｜证据）
### 基本信息（字段｜值｜证据）
### 本章相关内容
## 关系与证据
### 身份与外部链接
### 关系记录（由 relations.csv 渲染，不手抄副本）
```

## 5. 关系记录字段（relations.csv 权威）

`relation_id, subject_ku_id, object_ku_id, predicate, time, role, scope, origin, status, source_id, source_span, source_file, note`
`status`: `formal` / `pending` / `rejected`。待证与被否定项不作为正式事实展示。
谓词 domain/range 与 inverse 见 `04-relations.md`；唯一机器事实源为 COPYS `relation-types.yml`。
