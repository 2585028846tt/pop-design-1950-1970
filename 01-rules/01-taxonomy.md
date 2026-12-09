# 01 分类契约：九类知识元

> 来源：知识元分析包 `PNP-KU/按类型/00-通用规则与元数据.md` 及各类型分文档；COPYS `taxonomy.md`。
> 本专题采用九类实体作为 KU 类型。`topic/theme/dimension/domain` 为涌现结构，不作为实体模板。

## 1. 九类定义与判定问题

| 类型 | 定义 | 判定问题 | 本专题例子 |
|---|---|---|---|
| person | 可识别的自然人 | 这是一个具体的人吗？ | 安迪·沃霍尔、理查德·汉密尔顿、劳伦斯·阿洛维 |
| family | 有据可查的家族 | 是否有稳定家族称谓与成员关系？ | 本专题暂无 |
| institution | 稳定机构／团体 | 是否有名称、场所或持续活动？ | MoMA、独立小组、Kelpra Studio |
| place | 地点／建筑／空间 | 是否有地理或建筑所指？ | 伦敦、纽约、洛杉矶 |
| work | 具体作品／造物 | 是否有作者、年代、材质、馆藏号？ | Campbell's Soup Cans、F-111 |
| archive | 文献／档案载体 | 是否是题名可定的Publication/档案？ | 《消费社会》、Swenson 访谈 |
| term | 术语／概念 | 是否有定义或用法史？ | 波普艺术、符号价值、丝网印刷 |
| procedure | 程序／工艺 | 是否是一套可复现的操作？ | 丝网印刷工艺、拼贴法 |
| event | 有日期的事件 | 是否有时间与发生地？ | 1956「这就是明天」展、1963 访谈 |

## 2. 准入四问（过问才建卡）

1. 有无一个可陈述的知识命题（不是名词堆砌）？
2. 有无至少一条可定位的证据（文件＋页段／行段／锚点）？
3. 与专题主线（视觉语言／形式转译）是否直接相关？
4. 是否与既有 KU 同一性重复（重复则并入，不另建卡）？

四问皆为"是"才建卡；否则进 06-process 候选池，标 `needs_evidence`，不进正式图谱。

## 3. 相邻类型边界

- **work vs archive**：有馆藏号／材质／尺寸的实物作品归 work；以文字题名与版本为核心的出版物、访谈稿归 archive（本专题 frontmatter 仍沿用 `publication` 显示名，type 写 `archive`）。
- **term vs procedure**：概念定义归 term；可操作的步骤序列归 procedure。
- **event vs work**：一次性时间场所发生的事归 event；其产物（展览图录、作品）另建 work/archive 卡，以关系连接。
- **institution vs place**：机构是有组织行为的主体；place 是其所在地，二者用 `located_at` 连接。

## 4. 状态诚实

`evidence_status` 只允许：`unverified` / `source_backed` / `partially_verified` / `externally_verified` / `model_supported`。
`consensus` 只允许：`tentative` / `disputed` / `confirmed`。
字段填满不等于状态晋级；模型判断不能冒充独立来源。OCR 无页码锚点的来源，证据定位写"文件名＋章节／印刷页待核"，并把 `evidence_status` 限制在 `source_backed` 及以下。
