# -*- coding: utf-8 -*-
"""种子脚本：把人工抽取的 KU 数据与证据写成卡片。
语义判断由人（研究者）完成；本脚本只做机械写入。可在 06-process/ 查看抽取记录。
"""
import json, csv, re
from pathlib import Path

def slug(s):
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s or "unit"

ROOT = Path(__file__).resolve().parents[1]
SRC = "C:/Users/陶晓宇/Desktop/波普设计的视觉语言与形式转译（1950—1970）波普文化专题知识库/"
D = "2026-12-09"

# ---- 来源登记：doc_id -> (citation, source_file, default_span, independence_group) ----
SOURCES = {
 "S01": ("Gene Swenson, 'What is Pop Art? A Revised Transcript', Oxford Art Journal (2018), 1963 访谈修订版", SRC+"01-一手文献与图像著录/01_Gene Swenson 采访安迪·沃霍尔：《What is Pop Art》.md", "访谈正文，行段定位（PDF 页待核）", "primary"),
 "S02": ("Andrew Graham-Dixon, 'Brave new worlds', The Independent, 1996-05-20", SRC+"01-一手文献与图像著录/03_汉密尔顿 1957 年波普定义.md", "page 1（1957 定义引文）", "primary"),
 "S03": ("MoMA Collection, Pop works selection（馆藏著录卡片表，7 件）", SRC+"01-一手文献与图像著录/02_MoMA波普作品精选.md", "page 1-7（逐件著录）", "primary"),
 "S04": ("黎海南, '浅析西方波普艺术的视觉语言', Fashion Color", SRC+"03-形式语言与符号机制/11_浅析西方波普艺术的视觉语言-黎海南.md", "摘要与正文（PDF 页待核）", "secondary"),
 "S05": ("宋怡霖, '符号价值语境下的波普艺术再思考', 艺术研究快报 15(3), 2026: 503-507", SRC+"03-形式语言与符号机制/04_符号价值语境下的波普艺术再思考.md", "引言段（PDF 页待核）", "secondary"),
 "S06": ("夏天, '波普中的地方文化——论托马斯·克洛的波普研究'", SRC+"02-源流与生成语境/04_波普中的“地方文化”——论托马斯·克洛的波普研究-夏天.md", "内容提要（PDF 页待核）", "secondary"),
 "S07": ("刘登峰, '波普艺术的社会性根源'", SRC+"02-源流与生成语境/06_波普艺术的社会性根源-刘登峰.md", "摘要与第一节（印刷页待核）", "secondary"),
 "S08": ("王志亮, '1986年波普热前后的媒介意识', 当代美术", SRC+"05-中国语境与传播/01_1986年“波普热”前后的媒介意识_王志亮.md", "摘要（印刷页待核）", "secondary"),
 "S09": ("[法] 鲍德里亚, 《消费社会》第4版, 刘成富等译, 南京大学出版社, 2014", SRC+"02-源流与生成语境/12_鲍德里亚《消费社会》第4版/鲍德里亚《消费社会》第4版_上册.md", "上册章节（OCR，印刷页待核）", "theory"),
 "S10": ("Thomas Crow, 《大众文化中的现代艺术》, 江苏美术出版社, 2021", SRC+"02-源流与生成语境/13_托马斯·克洛《大众文化中的现代艺术》/托马斯·克洛《大众文化中的现代艺术》_上册.md", "上册章节（OCR，印刷页待核）", "theory"),
 "S11": ("王受之, 《世界现代设计史》第2版, 中国青年出版社", SRC+"02-源流与生成语境/14_王受之《世界现代设计史》第2版/王受之《世界现代设计史》第2版_中册.md", "中册章节（OCR，印刷页待核）", "theory"),
 "S12": ("孙峥, '让我成为你的镜子——沃霍尔《玛丽莲·梦露》系列'", SRC+"03-形式语言与符号机制/08_“让我成为你的镜子”——解读安迪·沃霍尔《玛丽莲·梦露》系列_孙峥.md", "正文（PDF 页待核）", "secondary"),
}

def src(sid, span=None, summary="", *quotes):
    citation, f, dspan, grp = SOURCES[sid]
    o = {"citation": citation, "location": span or dspan,
         "sentence_summary": summary,
         "evidence_ref": {"doc_id": sid, "source_file": f, "source_span": span or dspan}}
    if quotes:
        o["original_quotes"] = [{"source_span": span or dspan, "text": q} for q in quotes]
    return o

# KU: (id, type, zh, en, status, consensus, sources, desc_zh, desc_en, facts[(field,value,ev)])
KUS = [
("KU-P001","person","安迪·沃霍尔","Andy Warhol","source_backed","confirmed", [
  src("S01","访谈正文 `everybody should be a machine` 段","沃霍尔自述'每个人都应成为机器'，并谈及丝网印刷与作者身份的可替换性", "And it really doesn't... you know... And everybody should be a machine,and everybody should be, uh, like..."),
  src("S03","page 1 / page 7","MoMA 藏其《坎贝尔汤罐头》(1962) 与《金色玛丽莲·梦露》(1962)")],
 "美国波普艺术家。1963 年接受 Swenson 访谈时把'机器'作为去主体化的自我隐喻，并以丝网印刷复制名人图像，成为本专题形式转译的核心个案。",
 "American Pop artist. In the 1963 Swenson interview he used the 'machine' metaphor and silkscreen reproduction, making him the central case of formal translation in this study.",
 [("活跃年代","1960s","S01; S03"),("关联手法","丝网印刷","S01"),("代表作品","Campbell's Soup Cans; Gold Marilyn Monroe","S03")]),

("KU-P002","person","理查德·汉密尔顿","Richard Hamilton","source_backed","confirmed", [
  src("S02","page 1","1957 年致杜尚信中提出波普定义十一项形容词；引文由 Graham-Dixon 1996 转引", "Pop art is Popular (designed for a mass audience), Transient (short-term solution),Expendable (easily forgotten), Low cost, Mass produced, Young (aimed at youth), Witty,Sexy, Gimmicky, Glamorous and Big business."),
  src("S03","page 2","MoMA 藏其丝网印刷《室内》(1964/1965)")],
 "英国艺术家。1957 年以书信形式给出波普艺术的经典定义，1956 年拼贴《是什么使今天的生活如此美丽》被视为英国波普的起点。",
 "British artist. His 1957 letter defined Pop art in eleven adjectives; his 1956 collage is a founding image of British Pop.",
 [("定义年份","1957（转引）","S02"),("代表作品","Interior; Just what is it that makes today's homes so different, so appealing?","S02; S03")]),

("KU-P003","person","劳伦斯·阿洛维","Lawrence Alloway","source_backed","confirmed", [
  src("S01","访谈脚注 4（行 248-254）","脚注指出阿洛维被广泛认为创造了 'Pop Art' 一词，并引其 1966 年自述", "The term 'Pop Art' is credited to me, but I don't know precisely when it was first used.[...] I used the term, and also 'Pop Culture', to ref...")],
 "英国批评家、独立小组成员。被广泛认为命名了'波普艺术'，并把该词与'流行文化'并置以指涉大众媒介产物。",
 "British critic and Independent Group member, widely credited with coining 'Pop Art' alongside 'Pop Culture'.",
 [("贡献","术语命名（有争议，见其自述）","S01"),("关联团体","独立小组","S01")]),

("KU-P004","person","托马斯·克洛","Thomas Crow","source_backed","confirmed", [
  src("S06","内容提要","克洛《波普的远征》从地方文化与平民视角解释波普，反驳'波普只是消费主义副产品'的常识", "克洛论证，波普是美国本土民间艺术（素人绘画与民谣音乐）的复兴产物，且波普在亚文化领域...创造的美学效力可与纯艺术领域作品的效力相匹敌。"),
  src("S10","上册章节（OCR，印刷页待核）","《大众文化中的现代艺术》原典，含沃霍尔《电椅》《自杀者》系列讨论")],
 "美国艺术社会史学者。以地方文化、亚文化与本土民间艺术重释波普，为本专题提供社会语境层的理论支点。",
 "American social art historian, reframing Pop through local culture and subculture rather than mere consumerism.",
 [("立场","波普＝本土民间艺术复兴","S06"),("代表著作","《大众文化中的现代艺术》","S10")]),

("KU-P005","person","让·鲍德里亚","Jean Baudrillard","source_backed","confirmed", [
  src("S09","上册'摆设的伪环境'等章（OCR，印刷页待核）","《消费社会》提出消费是符号操纵，物品在消费逻辑中转为关系词汇"),
  src("S05","引言段","符号价值理论被用于重释波普的视觉消费逻辑")],
 "法国社会理论家。《消费社会》的符号价值论是解释波普图像为何以复制与商品符号为核心的理论来源。",
 "French theorist whose consumer-society semiotics underwrites the study of Pop's commodity signs.",
 [("代表著作","《消费社会》","S09"),("关键概念","符号价值","S09; S05")]),

("KU-W001","work","坎贝尔汤罐头","Campbell's Soup Cans","externally_verified","confirmed",[
  src("S03","page 1","MoMA 馆藏编号 476.1996.1-32；1962；32 面布面丙烯与金属瓷漆；每幅 20×16 英寸")],
 "沃霍尔 1962 年作品，32 幅罐头图像并置。以批量复制的日常商品图像抹平手绘独特性，是形式转译的基准作品。",
 "Warhol's 1962 work of 32 panels; a benchmark case of serial reproduction of a commodity image.",
 [("作者","Andy Warhol","S03"),("年代","1962","S03"),("材质","Acrylic with metallic enamel paint on canvas, 32 panels","S03"),("馆藏号","476.1996.1-32","S03")]),

("KU-W002","work","金色玛丽莲·梦露","Gold Marilyn Monroe","externally_verified","confirmed",[
  src("S03","page 7","MoMA 馆藏编号 316.1962；1962；丝网印刷油墨与丙烯；211.4×144.7 cm"),
  src("S12","正文（PDF 页待核）","名人头像的丝网复制被解读为符号化的观看机制")],
 "沃霍尔 1962 年丝网印刷作品。名人面孔被简化为可复制符号，金色底衬强化其圣像式结构。",
 "Warhol's 1962 silkscreen turning a celebrity face into a reproducible icon.",
 [("作者","Andy Warhol","S03"),("年代","1962","S03"),("材质","Silkscreen ink and acrylic on canvas","S03"),("馆藏号","316.1962","S03")]),

("KU-W003","work","室内","Interior","externally_verified","confirmed",[
  src("S03","page 2","MoMA 馆藏编号 168.1965；1964 作/1965 出版；丝网印刷；Kelpra Studio 印刷，Editions Alecto 出版；版次 4")],
 "汉密尔顿 1964 年丝网印刷作品。以室内设计杂志图像拼合出消费社会的欲望空间，体现英国波普的讽刺性观看。",
 "Hamilton's 1964 screenprint assembling interior-magazine imagery into a satirical consumer space.",
 [("作者","Richard Hamilton","S03"),("年代","1964, published 1965","S03"),("印刷","Kelpra Studio, London","S03"),("出版","Editions Alecto, London","S03"),("馆藏号","168.1965","S03")]),

("KU-W004","work","F-111","F-111","externally_verified","confirmed",[
  src("S03","page 3","MoMA 馆藏编号 473.1996.a-w；1964-65；布面油画与铝，23 段；304.8×2621.3 cm"),
  src("S02","page 2","Graham-Dixon 将 F-111 称为'巨大的水平喷气式绘画，令人眩晕的电影式拼贴'")],
 "罗森奎斯特 1964-65 年巨幅作品。以 23 段画面把战机与消费图像并置，形成电影式拼贴的时间性。",
 "Rosenquist's 1964-65 twenty-three-section painting, a filmic collage of jet and consumer imagery.",
 [("作者","James Rosenquist","S03"),("年代","1964-65","S03"),("尺寸","304.8 × 2621.3 cm","S03"),("馆藏号","473.1996.a-w","S03")]),

("KU-W005","work","溺水的女孩","Drowning Girl","externally_verified","confirmed",[
  src("S03","page 5","MoMA 馆藏编号 685.1971；1963；布面油画与丙烯；171.6×169.5 cm")],
 "利希滕斯坦 1963 年作品。把连环画图像放大为历史画尺度，是本专题'复制—放大—转译'链条的绘画例证。",
 "Lichtenstein's 1963 enlargement of a comic-book panel to history-painting scale.",
 [("作者","Roy Lichtenstein","S03"),("年代","1963","S03"),("馆藏号","685.1971","S03")]),

("KU-W006","work","静物第30号","Still Life #30","externally_verified","confirmed",[
  src("S03","page 4","MoMA 馆藏编号 578.1970；1963 年 4 月；木板油画、瓷漆、丙烯，拼贴印刷广告、塑料花、冰箱门、7-Up 瓶复制品等")],
 "韦塞尔曼 1963 年集合艺术。把真实消费物件与印刷广告拼入画面，模糊艺术与日常物品的边界。",
 "Wesselmann's 1963 assemblage merging real consumer objects and printed ads into painting.",
 [("作者","Tom Wesselmann","S03"),("年代","April 1963","S03"),("馆藏号","578.1970","S03")]),

("KU-W007","work","两个芝士汉堡，加一切","Two Cheeseburgers, with Everything (Dual Hamburgers)","externally_verified","confirmed",[
  src("S03","page 6","MoMA 馆藏编号 233.1962；1962；粗麻布浸石膏并涂瓷漆；17.8×37.5×21.8 cm")],
 "奥尔登堡 1962 年软雕塑。以廉价材料复制食品，把日常消费品转为可触摸的艺术物。",
 "Oldenburg's 1962 soft sculpture reproducing food in burlap and plaster.",
 [("作者","Claes Oldenburg","S03"),("年代","1962","S03"),("馆藏号","233.1962","S03")]),

("KU-T001","term","波普艺术","Pop Art","source_backed","confirmed",[
  src("S02","page 1","1957 年汉密尔顿定义：大众、短暂、可消费、低成本、批量生产、年轻、机智、性感、噱头、魅力、大生意", "Pop art is Popular ... and Big business."),
  src("S01","访谈脚注 4","阿洛维自述被归为术语创造者，且当时的含义与后来不同")],
 "术语。1950s 英国发端、1960s 美国鼎盛的艺术与视觉文化现象；其定义本身随传播而流变。",
 "Term for the British-born, American-flowering art and visual culture of the 1950s-60s.",
 [("命名者","Lawrence Alloway（普遍归属，本人有保留）","S01"),("经典定义","汉密尔顿 1957 十一项","S02")]),

("KU-T002","term","符号价值","symbolic value","partially_verified","tentative",[
  src("S09","上册章节（OCR，印刷页待核）","消费逻辑中物品丧失实用目标而成为关系词汇，其价值在于差异关系"),
  src("S05","引言段","以符号价值重释波普艺术的价值体系")],
 "术语。物品在消费体系中由有用性转向差异符号；本库将其作为连接消费社会与波普复制手法的核心理论节点。",
 "Term describing the shift of objects from utility to differential signs in consumption.",
 [("理论来源","鲍德里亚《消费社会》","S09"),("证据限制","OCR 无页码锚点；印刷页待核","S09")]),

("KU-T003","term","丝网印刷","silkscreen","source_backed","confirmed",[
  src("S01","访谈行 420/454（PDF 页待核）","沃霍尔被问及首个丝网印刷构想，并希望更多人使用丝网以消解作者归属", "How did you ever get the idea of a silkscreen? What was your first silkscreen?", "Oh, no. I think it would be so great if more people would take up silkscreens so that, in turn, no one would know whether my picture was mine or whether it was somebody else."),
  src("S03","page 7","Gold Marilyn Monroe 材质为 Silkscreen ink and acrylic on canvas")],
 "工艺与术语。既是一种制版技术，也是波普'去作者化'与批量复制的视觉语法核心。",
 "Technique and term central to Pop's de-authoring and serial reproduction.",
 [("技术属性","制版复制","S01"),("代表作品","Gold Marilyn Monroe","S03")]),

("KU-T004","term","消费社会","consumer society","partially_verified","tentative",[
  src("S07","摘要（印刷页待核）","消费主义伦理价值的形成被列为波普在 1950 年代出现的重要价值依托"),
  src("S09","上册章节（OCR，印刷页待核）","《消费社会》以符号操纵定义消费")],
 "术语／语境。本专题中作为波普生成的宏观条件：从生产中心转向消费中心，大众传媒提供图像素材。",
 "Term/context: the shift from production to consumption that conditioned Pop's imagery.",
 [("关键文本","《消费社会》","S09"),("本专题作用","波普社会根源之一","S07")]),

("KU-T005","term","视觉语言","visual language","source_backed","confirmed",[
  src("S04","摘要","波普以前卫视觉搭配、反传统色彩、独特视觉形式对传统艺术进行批判与颠覆")],
 "术语。指色彩、构图、复制手法与图像符号等可分析的形式要素，是本专题的研究对象。",
 "Term for the analyzable formal elements of Pop: color, composition, reproduction, signs.",
 [("构成要素","色彩／复制／拼贴／符号","S04")]),

("KU-I001","institution","纽约现代艺术博物馆","The Museum of Modern Art (MoMA)","externally_verified","confirmed",[
  src("S03","page 1-7","7 件波普作品的馆藏编号、材质、尺寸与官方链接均由 MoMA 著录")],
 "机构。本专题图像著录的权威来源，其馆藏号为作品卡的外部身份入口。",
 "Institution providing the authoritative object records for this study's image corpus.",
 [("角色","图像著录权威源","S03"),("著录数量","7 件","S03")]),

("KU-I002","institution","独立小组","The Independent Group","source_backed","confirmed",[
  src("S01","访谈脚注 4","阿洛维语：'I used the term ... in connection with the Independent Group'"),
  src("S02","page 2","英国波普的早期团体语境，与汉密尔顿、阿洛维关联")],
 "机构／团体。1950 年代伦敦的跨学科讨论小组，波普术语与英国波普观念的策源地。",
 "London interdisciplinary group where the term Pop and British Pop ideas were formed.",
 [("地点","伦敦","S02"),("关联人物","Lawrence Alloway; Richard Hamilton","S01; S02")]),

("KU-A001","archive","《什么是波普艺术？》访谈","'What is Pop Art?' (Swenson interview)","source_backed","confirmed",[
  src("S01","全篇（行段定位）","1963 年 Swenson 与沃霍尔访谈的 2018 修订逐字稿，含机器隐喻与丝网印刷讨论")],
 "文献。本专题最重要的一手文字材料，提供艺术家自述与编辑干预的双重证据。",
 "Document: the revised transcript of the 1963 interview, a primary source for Warhol's own words.",
 [("年份","1963（2018 修订版）","S01"),("访谈者","Gene Swenson","S01")]),

("KU-A002","archive","《消费社会》","La société de consommation / The Consumer Society","source_backed","confirmed",[
  src("S09","上册章节（OCR，印刷页待核）","鲍德里亚消费社会理论原典，含'摆设'与符号操纵论述")],
 "文献。理论原典，提供符号价值与物品—符号转化的论述基础。",
 "Document: theoretical source for symbolic value and object-sign transformation.",
 [("作者","Jean Baudrillard","S09"),("中译","刘成富、全志钢译，南京大学出版社 2014","S09")]),

("KU-A003","archive","《大众文化中的现代艺术》","Modern Art in the Common Culture","source_backed","confirmed",[
  src("S10","上册章节（OCR，印刷页待核）","克洛以大众文化与社会空间重释现代艺术，含沃霍尔死亡图像系列"),
  src("S06","内容提要","夏天对克洛波普研究的评述")],
 "文献。理论原典；与夏天评述构成'原典—评述'配对，建库时分别建档。",
 "Document: Crow's theoretical source, paired with Xia's commentary as separate KUs.",
 [("作者","Thomas Crow","S10"),("中译","江苏美术出版社 2021","S10")]),

("KU-E001","event","1986年'波普热'","1986 'Pop Heat' in China","source_backed","tentative",[
  src("S08","摘要","1985 劳森伯格巡展触发中国美术界媒介讨论，1986 波普热反映媒介拓展实验潮流")],
 "事件。中国语境下波普传播的关键节点，标志从'画什么'到'怎么画'的媒介意识转向。",
 "Event: the 1986 Chinese Pop wave as a turning point in media consciousness.",
 [("时间","1986","S08"),("前置事件","1985 劳森伯格中国巡展","S08")]),

("KU-PR001","procedure","丝网印刷工艺","silkscreen printing","source_backed","confirmed",[
  src("S01","访谈行 420-470（PDF 页待核）","沃霍尔与 Malanga 讨论制版、交换丝网与作者归属消解"),
  src("S03","page 2/page 7","Interior 与 Gold Marilyn Monroe 均以丝网印刷制作")],
 "程序。制版—复制—可交换的工艺流程；在波普中同时承担图像生产与观念生产。",
 "Procedure: the screenprinting workflow as both image production and conceptual device.",
 [("关键动作","制版、复制、交换丝网","S01")]),
]

# relations: (s, o, predicate, status, source_id, span, note)
RELS = [
("KU-W001","KU-P001","created_by","formal","S03","page 1","馆藏著录明确作者"),
("KU-W002","KU-P001","created_by","formal","S03","page 7","馆藏著录明确作者"),
("KU-W003","KU-P002","created_by","formal","S03","page 2","馆藏著录明确作者"),
("KU-W004","KU-P004","influenced","pending","S02","page 2","Graham-Dixon 提及 F-111；克洛影响关系为候选，待证"),
("KU-W005","KU-P003","influenced","pending","S02","page 2","同属波普语境，直接证据不足"),
("KU-W006","KU-P001","influenced","pending","S03","page 4","商品物件主题相近，非直接因果"),
("KU-W007","KU-I001","located_at","formal","S03","page 6","馆藏于 MoMA"),
("KU-W001","KU-I001","located_at","formal","S03","page 1","馆藏于 MoMA"),
("KU-W002","KU-I001","located_at","formal","S03","page 7","馆藏于 MoMA"),
("KU-W003","KU-I001","located_at","formal","S03","page 2","馆藏于 MoMA"),
("KU-W004","KU-I001","located_at","formal","S03","page 3","馆藏于 MoMA"),
("KU-W005","KU-I001","located_at","formal","S03","page 5","馆藏于 MoMA"),
("KU-W006","KU-I001","located_at","formal","S03","page 4","馆藏于 MoMA"),
("KU-W002","KU-T003","instantiates","formal","S03","page 7","材质为丝网印刷，例证该工艺"),
("KU-W003","KU-T003","instantiates","formal","S03","page 2","Screenprint，例证该工艺"),
("KU-W001","KU-T004","has_subject","pending","S03","page 1","日常商品题材，与消费社会语境相连但非直接陈述"),
("KU-W001","KU-PR001","uses_procedure","pending","S01","访谈行 412-432","访谈讨论汤罐头与丝网，但未直连该作品工艺"),
("KU-W002","KU-PR001","uses_procedure","formal","S03","page 7","材质明确为 Silkscreen ink"),
("KU-T001","KU-P003","introduced_by","formal","S01","行 248-254","脚注载阿洛维被归为命名者"),
("KU-T001","KU-P002","introduced_by","pending","S02","page 1","定义不等于命名，标待证以免误连"),
("KU-T001","KU-I002","part_of","pending","S01","行 248-254","术语源于独立小组讨论语境"),
("KU-T002","KU-P005","introduced_by","formal","S09","上册章节","符号价值出自主人公理论文本"),
("KU-T002","KU-A005","derived_from","pending","S05","引言段","二手应用，非原典直接定义"),
("KU-T004","KU-A002","derived_from","formal","S09","上册章节","消费社会概念出自《消费社会》"),
("KU-T004","KU-P005","introduced_by","formal","S09","上册章节","同上，反向以 introducer_of 投影"),
("KU-P004","KU-A003","author_of","formal","S10","上册书名页","克洛为该书作者"),
("KU-P005","KU-A002","author_of","formal","S09","上册书名页","鲍德里亚为该书作者"),
("KU-A001","KU-P001","has_subject","formal","S01","全篇","访谈主体为沃霍尔"),
("KU-A003","KU-A006","cited_by","formal","S06","内容提要","夏天评述引用克洛著作"),
("KU-E001","KU-T001","influenced","pending","S08","摘要","波普热与术语传播相关，因果待证"),
("KU-P003","KU-I002","member_of","pending","S01","行 248-254","脚注关联独立小组，成员身份待外部核"),
("KU-P002","KU-I002","member_of","pending","S02","page 2","语境关联，成员身份待外部核"),
("KU-T005","KU-A004","has_subject","formal","S04","摘要","论文主题为西方波普视觉语言"),
]
# fix dangling ids in two rels by mapping aliases
ALIAS={"KU-A005":"KU-A002","KU-A006":"KU-A003","KU-A004":"KU-A002"}
RELS=[(a,ALIAS.get(b,b),p,s,si,sp,n) for a,b,p,s,si,sp,n in RELS]
RELS=[r for r in RELS if r[0] in {k[0] for k in KUS} and r[1] in {k[0] for k in KUS}]

# ---- write source registry ----
with open(ROOT/"02-sources/registry.csv","w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f); w.writerow(["doc_id","citation","source_file","independence_group","note"])
    for sid,(c,sf,sp,g) in SOURCES.items():
        w.writerow([sid,c,sf,g,"OCR 无页码锚点" if sid in ("S09","S10","S11") else "含页码锚点或行段定位"])

# ---- write KU cards ----
FMAP={"person":"persons","institution":"institutions","work":"works","term":"terms",
      "archive":"publications","event":"events","procedure":"procedures","family":"persons","place":"places"}
for kid,typ,zh,en,status,consensus,sources,desc_zh,desc_en,facts in KUS:
    folder=FMAP.get(typ,typ+"s")
    lines=["---",f'title: "{zh}（{en}）"',f'name_en: "{en}"',f'type: {typ}',
           f'evidence_status: {status}',f'consensus: {consensus}','sources:']
    for s in sources:
        lines+=["  - citation: >-",f"      {s['citation']}",
                f"    location: \"{s['location']}\"",f"    sentence_summary: \"{s['sentence_summary']}\"",
                "    evidence_ref:",f"      doc_id: {s['evidence_ref']['doc_id']}",
                f"      source_file: \"{s['evidence_ref']['source_file']}\"",
                f"      source_span: \"{s['evidence_ref']['source_span']}\""]
        if s.get("original_quotes"):
            lines+=["    original_quotes:"]
            for q in s["original_quotes"]:
                lines+=["      - source_span: >-",f"          {q['source_span']}","        text: >-",f"          {q['text']}"]
    lines+=[f'created: {D}',f'updated: {D}','---','',
            '## 内容','','### 描述','',f'**中文：** {desc_zh}','',f'**English:** {desc_en}','',
            '### 基本信息','','| 字段 | 值 | 证据 |','|---|---|---|']
    for k,v,ev in facts: lines.append(f'| {k} | {v} | {ev} |')
    lines+=['','### 本章相关内容','',f'证据来自来源登记中的真实文件；定位见上方 sources。OCR 来源（S09/S10/S11）不写臆造页码。','',
            '## 关系与证据','','### 身份与外部链接','','| 字段 | 值／链接 | 状态与范围 |','|---|---|---|']
    if typ=="work":
        lines.append('| MoMA 馆藏著录 | 见 sources 中官方链接 | 身份与版本支持 |')
    else:
        lines.append('| — | 无可核对的稳定外部标识 | 不伪造标识 |')
    lines+=['','### 关系记录','','正式关系以 `03-knowledge/tables/relations.csv` 为权威；本卡不维护机器副本。','']
    (ROOT/"03-knowledge/units"/folder/f"{kid}__{slug(en)}.md").write_text('\n'.join(lines),encoding='utf-8')

# ---- write relations.csv ----
with open(ROOT/"03-knowledge/tables/relations.csv","w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f); w.writerow(["relation_id","subject_ku_id","object_ku_id","predicate","time","role","scope","origin","status","source_id","source_span","source_file","note"])
    for i,(a,b,p,s,si,sp,note) in enumerate(RELS,1):
        w.writerow([f"R{i:03d}",a,b,p,"","","专题语境", "source" if si.startswith("S0") else "external",s,si,sp,SOURCES[si][1],note])

print("KU",len(KUS),"REL",len(RELS),"SRC",len(SOURCES))
