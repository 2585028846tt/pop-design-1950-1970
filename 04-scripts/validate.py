# -*- coding: utf-8 -*-
"""机械校验 + 统计 + graph.json 生成。脚本不判类型、不判关系方向、不判知识结构。"""
import csv, json, re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT/"03-knowledge/units"
RELS = ROOT/"03-knowledge/tables/relations.csv"
REG  = ROOT/"02-sources/registry.csv"
OUT  = ROOT/"05-graph/graph.json"

# 受控谓词（来自 01-rules/04-relations.md，权威 yml 投影）
PRED = set("""author_of authored_by text_author_of text_authored_by created_by creator_of
contributed_by contributor_to compiled_by compiler_of illustrated_by illustrator_of
published_by publisher_of commissioned_by commissioner_of cites cited_by challenges_claim
challenged_by supports_claim supported_by commentary_by commentator_on introduced_by
introducer_of popularized_by popularizer_of influenced influenced_by derived_from source_of
instantiates exemplified_by visualizes visualized_in has_subject subject_of uses_procedure
procedure_used_by operationalizes operationalized_by part_of contains member_of includes_unit
hosted_by host_of located_at location_of occurred_at scene_of operated_by operates
predecessor_of successor_of variant_of translation_of same_as disambiguates""".split())

# 读 KU
kus=[]
for f in sorted(UNITS.rglob("*.md")):
    t=f.read_text(encoding="utf-8")
    m=re.search(r'^title:\s*"([^"]+)"',t,re.M)
    ty=re.search(r'^type:\s*(\w+)',t,re.M)
    es=re.search(r'^evidence_status:\s*(\w+)',t,re.M)
    kus.append({"id":f.name.split("__")[0], "title":m.group(1) if m else f.stem,
                "type":ty.group(1) if ty else "unknown",
                "status":es.group(1) if es else "unknown", "file":str(f.relative_to(ROOT)).replace("\\","/")})
ids={k["id"] for k in kus}

# 读关系
rels=[]
with open(RELS,encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        rels.append(r)

# 读来源
srcs=[]
with open(REG,encoding="utf-8-sig") as fh:
    srcs=list(csv.DictReader(fh))
srcids={s["doc_id"] for s in srcs}

errors=[]
formal=[]
for i,r in enumerate(rels,1):
    if r["predicate"] not in PRED: errors.append(f"R{i}: 非受控谓词 {r['predicate']}")
    if r["subject_ku_id"] not in ids: errors.append(f"R{i}: 主语端点不存在 {r['subject_ku_id']}")
    if r["object_ku_id"] not in ids: errors.append(f"R{i}: 宾语端点不存在 {r['object_ku_id']}")
    if r["source_id"] and r["source_id"] not in srcids: errors.append(f"R{i}: 来源不存在 {r['source_id']}")
    if r["status"] not in ("formal","pending","rejected"): errors.append(f"R{i}: 非法状态 {r['status']}")
    if r["status"]=="formal": formal.append(r)

# 统计
type_count=Counter(k["type"] for k in kus)
status_count=Counter(k["status"] for k in kus)
rel_status=Counter(r["status"] for r in rels)
pred_count=Counter(r["predicate"] for r in formal)

# graph.json（只渲染 formal 关系）
nodes=[{"id":k["id"],"label":k["title"],"type":k["type"],"status":k["status"],"file":k["file"]} for k in kus]
links=[{"source":r["subject_ku_id"],"target":r["object_ku_id"],"predicate":r["predicate"],
        "note":r["note"],"source_id":r["source_id"]} for r in formal]
graph={"meta":{"topic":"波普设计的视觉语言与形式转译（1950—1970）",
               "ku_count":len(kus),"relation_count":len(formal),"pending_count":rel_status.get("pending",0),
               "source_count":len(srcs)},
       "nodes":nodes,"links":links,
       "stats":{"by_type":dict(type_count),"by_status":dict(status_count),
                "by_predicate":dict(pred_count),"relation_status":dict(rel_status)}}
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps(graph,ensure_ascii=False,indent=2),encoding="utf-8")

(ROOT/"03-knowledge/tables/stats.json").write_text(json.dumps(graph["stats"],ensure_ascii=False,indent=2),encoding="utf-8")

print("=== 校验结果 ===")
print("错误数:",len(errors))
for e in errors[:30]: print("  -",e)
print("=== 真实统计 ===")
print("KU:",len(kus),"| formal relations:",len(formal),"| pending:",rel_status.get("pending",0),"| rejected:",rel_status.get("rejected",0))
print("来源:",len(srcs))
print("类型分布:",dict(type_count))
print("谓词分布:",dict(pred_count))
raise SystemExit(1 if errors else 0)
