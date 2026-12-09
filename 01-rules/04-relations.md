# 04 关系契约：受控谓词

> 唯一机器事实源：COPYS `relation-types.yml`（v1，authority: controlled-relation-vocabulary）。本文件为可读投影，共 67 个受控类型，其中成对 inverse 32 组。脚本校验以此表为准。

## 1. 使用规则

1. `predicate` 必须取自下表；不得自造、不得用历史 generic 类型（`relates_to_*`、`related_to`、`involves_person` 等）。
2. source/target KU 必须存在且满足方向语义；要求 inverse 的类型自动补反向边，但不构成第二次语义裁决。
3. 每条关系至少具备 `evidence_ref`、`claim_id` 或 `needs_evidence` 状态之一。
4. 共现、同章、同标签、正文链接不自动成为正式关系。
5. 关系不写进 KU 的 frontmatter.relations；权威在 `relations.csv`。

## 2. 受控谓词与 inverse

| 谓词 | inverse | 谓词 | inverse |
|---|---|---|---|
| author_of | authored_by | authored_by | author_of |
| text_author_of | text_authored_by | text_authored_by | text_author_of |
| created_by | creator_of | creator_of | created_by |
| contributed_by | contributor_to | contributor_to | contributed_by |
| compiled_by | compiler_of | compiler_of | compiled_by |
| illustrated_by | illustrator_of | illustrator_of | illustrated_by |
| published_by | publisher_of | publisher_of | published_by |
| commissioned_by | commissioner_of | commissioner_of | commissioned_by |
| cites | cited_by | cited_by | cites |
| challenges_claim | challenged_by | challenged_by | challenges_claim |
| supports_claim | supported_by | supported_by | supports_claim |
| commentary_by | commentator_on | commentator_on | commentary_by |
| introduced_by | introducer_of | introducer_of | introduced_by |
| popularized_by | popularizer_of | popularizer_of | popularized_by |
| influenced | influenced_by | influenced_by | influenced |
| derived_from | source_of | source_of | derived_from |
| instantiates | exemplified_by | exemplified_by | instantiates |
| visualizes | visualized_in | visualized_in | visualizes |
| has_subject | subject_of | subject_of | has_subject |
| uses_procedure | procedure_used_by | procedure_used_by | uses_procedure |
| operationalizes | operationalized_by | operationalized_by | operationalizes |
| part_of | contains | contains | part_of |
| member_of | includes_unit | includes_unit | member_of |
| hosted_by | host_of | host_of | hosted_by |
| located_at | location_of | location_of | located_at |
| occurred_at | scene_of | scene_of | occurred_at |
| operated_by | operates | operates | operated_by |
| predecessor_of | successor_of | successor_of | predecessor_of |
| variant_of | — | translation_of | — |
| same_as | — | disambiguates | — |
| merges_into / renamed_from / replaces / name_authority_for | —（见 yml 原文） | associated_institution/person/work | — |

## 3. 关系来源与审查状态

`relation_source`: `explicit` / `inferred_by_model` / `inferred_by_rule` / `migrated_from_related`
`review_status`: `evidence_backed_relation` / `needs_evidence` / `weak_inference` / `conflict`

`relations.csv` 的 `status` 三值：`formal`（可展示）、`pending`（待证）、`rejected`（已否定）。本库图谱只渲染 `formal`。

## 4. 本专题常用的方向约定

- `person --created_by??` 不用：作品是被动方，写作 `work --created_by--> person`。
- 术语定义：`term --introduced_by--> person`；`publication --introduces` 用 `introducer_of`。
- 影响链：`person A --influenced--> person B`，方向为影响源 → 受影响者。
- 视觉语法：`work --instantiates--> term`（作品例证某视觉术语）；`work --has_subject--> term/person`。
- 出处：`work --derived_from--> work`（图像挪用），须有明确原文依据，否则标 `pending`。
