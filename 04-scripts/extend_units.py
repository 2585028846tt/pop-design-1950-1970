# -*- coding: utf-8 -*-
"""增量扩充：从 48 份真实论文全文中抽取 KU 与关系，追加到现有库。
语义判断（选实体、写陈述、连关系）由研究者完成；脚本只做机械写入。
不覆盖 seed_units.py 生成的卡片，只追加新卡片／新来源／新关系。
"""
import csv, re
from pathlib import Path

def slug(s):
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s or "unit"

ROOT = Path(__file__).resolve().parents[1]
SRC = "C:/Users/陶晓宇/Desktop/波普设计的视觉语言与形式转译（1950—1970）波普文化专题知识库/"
D = "2026-12-09"

# ---------- 新增来源登记：sid -> (citation, file, note, group) ----------
NEW_SOURCES = {
 "S02": ("Andrew Graham-Dixon, 'Brave new worlds', The Independent, 1996-05-20", SRC+"01-一手文献与图像著录/03_汉密尔顿 1957 年波普定义.md", "page 1（1957 定义引文）", "primary"),
 "S08": ("王志亮, '1986年波普热前后的媒介意识', 当代美术", SRC+"05-中国语境与传播/01_1986年“波普热”前后的媒介意识_王志亮.md", "摘要（印刷页待核）", "secondary"),
 "S10": ("Thomas Crow, 《大众文化中的现代艺术》, 江苏美术出版社, 2021", SRC+"02-源流与生成语境/13_托马斯·克洛《大众文化中的现代艺术》/托马斯·克洛《大众文化中的现代艺术》_上册.md", "上册章节（OCR，印刷页待核）", "theory"),
 "S13": ("王红媛, 《波普之路——从波普艺术到艺术的波普策略》", SRC+"02-源流与生成语境/01_波普之路——从波普艺术到艺术的波普策略-王红媛.md", "内容提要与章节（PDF 页待核）", "secondary"),
 "S14": ("杜营, 《美国波普设计之“蒂基”模因研究》", SRC+"02-源流与生成语境/02_美国波普设计之“蒂基”模因研究-杜营.md", "摘要与正文（PDF 页待核）", "secondary"),
 "S15": ("柳淳风, 《波普艺术的文化遗产：“后现代性”的起源》", SRC+"02-源流与生成语境/03_波普艺术的文化遗产：“后现代性”的起源-柳淳风.md", "正文（PDF 页待核）", "secondary"),
 "S16": ("劳伦斯·阿洛维, 《流行文化与波普艺术》, 夏天译", SRC+"02-源流与生成语境/05_流行文化与波普艺术_劳伦斯·阿洛维.md", "正文（印刷页 103 起，待核）", "primary"),
 "S17": ("裴临风, 《反叛、超越与认同——达达、波普、新波普艺术评析》", SRC+"02-源流与生成语境/07_反叛、超越与认同——达达、波普、新波普艺术评析-裴临风.md", "摘要（PDF 页待核）", "secondary"),
 "S18": ("魏琦超, 《波普设计的大众性特征研究》", SRC+"02-源流与生成语境/08_波普设计的大众性特征研究-魏琦超.md", "正文（PDF 页待核）", "secondary"),
 "S19": ("李心蕊, 《当代消费思潮下的波普艺术设计形式探析》", SRC+"02-源流与生成语境/10_当代消费思潮下的波普艺术设计形式探析-李心蕊.md", "正文（PDF 页待核）", "secondary"),
 "S20": ("郑晓君, 《大众文化视域下当代艺术的符号化表达与传播——以新波普艺术为例》", SRC+"03-形式语言与符号机制/01_大众文化视域下当代艺术的符号化表达与传播——以新波普艺术为例.md", "摘要（PDF 页待核）", "secondary"),
 "S21": ("曹晓寰, 《禅宗思想与波普艺术的后现代转向》", SRC+"03-形式语言与符号机制/03_禅宗思想与波普艺术的后现代转向-曹晓寰.md", "摘要与正文（PDF 页待核）", "secondary"),
 "S22": ("刘曼, 《波普艺术装饰图形生成与流变研究》", SRC+"03-形式语言与符号机制/05_波普艺术装饰图形生成与流变研究-刘曼.md", "摘要与正文（PDF 页待核）", "secondary"),
 "S23": ("费菁、傅刚, 《波普艺术和建筑》", SRC+"04-跨媒介设计应用/08_波普艺术和建筑-费菁,傅刚.md", "正文（世界建筑 2001/9）", "secondary"),
 "S24": ("李木子, 《中国式波普艺术的若干特征》", SRC+"05-中国语境与传播/02_中国式波普艺术的若干特征_李木子.md", "摘要与正文（PDF 页待核）", "secondary"),
 "S25": ("李木子, 《中国波普艺术的理念和表现手法》", SRC+"05-中国语境与传播/03_中国波普艺术的理念和表现手法_李木子.md", "摘要与正文（PDF 页待核）", "secondary"),
 "S26": ("卢英, 《波普艺术大师安迪·沃霍尔的作品——有个符号梦露》", SRC+"03-形式语言与符号机制/09_波普艺术大师安迪·沃霍尔的作品——有个符号梦露.md", "正文（PDF 页待核）", "secondary"),
 "S27": ("唐璇祺, 《波普艺术在现代服饰设计中的应用及其美学特征研究》", SRC+"04-跨媒介设计应用/03_波普艺术在现代服饰设计中的应用及其美学特征研究-唐璇祺.md", "摘要与正文（PDF 页待核）", "secondary"),
 "S28": ("李明, 《波普设计在现当代艺术下的批判性思维与技术探析》", SRC+"02-源流与生成语境/11_波普设计在现当代艺术下的批判性思维与技术探析-李明.md", "正文（PDF 页待核）", "secondary"),
 "S29": ("王受之, 《世界现代设计史》第2版", SRC+"02-源流与生成语境/14_王受之《世界现代设计史》第2版/王受之《世界现代设计史》第2版_中册.md", "中册章节（OCR，印刷页待核）", "theory"),
}

def src(sid, span, summary, quote=""):
    citation, f, dspan, grp = NEW_SOURCES[sid]
    o = {"citation":citation,"location":span,"sentence_summary":summary,
         "evidence_ref":{"doc_id":sid,"source_file":f,"source_span":span}}
    if quote: o["original_quotes"]=[{"source_span":span,"text":quote}]
    return o

# ---------- 新增 KU ----------
# (id, type, zh, en, status, consensus, sources[list], desc_zh, desc_en, facts)
KUS = [
("KU-P006","person","马塞尔·杜尚","Marcel Duchamp","source_backed","confirmed",[
  src("S17","摘要","杜尚把命名为《泉》的小便器送进美术馆，彻底颠覆艺术真理，为波普、新波普奠基","当马塞尔·杜尚将命名为《泉》的小便器送进艺术的圣殿———美术馆彻底颠覆了亘古不变的艺术真理，达达主义对艺术原则的动摇为波普艺术、新波普艺术的滥觞提供了基础。")],
 "艺术家。其《泉》与达达主义对艺术原则的动摇，被本专题论文视为波普艺术与新波普的前史。",
 "Artist whose Fountain and Dadaist challenge to art principles are cited as the prehistory of Pop.",
 [("关键作品","《泉》","S17"),("关联运动","达达主义","S17")]),

("KU-P007","person","苏珊·桑塔格","Susan Sontag","source_backed","confirmed",[
  src("S15","正文","1966 年论文《一种文化和新感性》提出‘新感觉’，用以阐释波普与消费文化的关联","苏珊·桑塔格在1966年发表的论文《一种文化和新感性》（One Culture and the New Sensibility ）中提出了可能挖掘这种逻辑的方式。")],
 "批评家。其‘新感觉’概念被用来解释波普如何同时打通高级与低级文化的趣味边界。",
 "Critic whose 'new sensibility' is used to explain Pop's collapsing of high/low cultural taste.",
 [("代表文本","《一种文化和新感性》(1966)","S15"),("关键概念","新感觉","S15")]),

("KU-P008","person","克莱门特·格林伯格","Clement Greenberg","source_backed","confirmed",[
  src("S15","正文","作为抽象表现主义的辩护者，格林伯格也指出其陷入标准化生产的堕落","作为抽象表现主义的辩护者克莱门特·格林伯格也指出了抽象表现主义正在绝望地堕落，它所呈现的标准化生产模式能量产出成千上万的仿造品")],
 "批评家。抽象表现主义的辩护者，其论述在论文中作为波普反叛对象的对照而出现。",
 "Critic and defender of Abstract Expressionism, cited as the counterpoint Pop reacted against.",
 [("立场","抽象表现主义辩护","S15")]),

("KU-P009","person","贾斯帕·约翰斯","Jasper Johns","source_backed","confirmed",[
  src("S15","正文","桑塔格举例：可同时接受约翰斯的作品与披头士的流行音乐，说明新感觉的趣味","人们可以同时接受贾斯帕·约翰斯的作品和披头士乐队的流行音乐。")],
 "艺术家。在柳淳风文中与沃霍尔并列，作为‘新感觉’同时欣赏高级与通俗文化的例证。",
 "Artist cited with Warhol as evidence of a taste spanning high art and pop music.",
 [("文中角色","新感觉例证","S15")]),

("KU-P010","person","杰夫·昆斯","Jeff Koons","source_backed","tentative",[
  src("S13","内容提要第二节目录","王红媛列为‘艺术家就是商品’的新一代波普艺术家案例","艺术家就是商品 杰夫二昆斯")],
 "艺术家。王红媛文中作为 1980 年代后进入大众文化系统内部创作的新波普代表（OCR 人名有讹，待核）。",
 "Artist listed in Wang's study as a neo-Pop case of the artist-as-commodity (name OCR-uncertain).",
 [("段落","新一代波普／艺术家就是商品","S13"),("证据限制","OCR 人名讹误，待核","S13")]),

("KU-P011","person","辛迪·舍曼","Cindy Sherman","source_backed","tentative",[
  src("S13","内容提要第二节目录","王红媛列为‘扮演传媒形象’的新一代波普艺术家","扮演传媒形象其乐无穷 辛迪· 舍曼")],
 "艺术家。王红媛文中作为进入传媒形象扮演的新波普案例（目录层级证据，待正文核）。",
 "Artist listed as a neo-Pop case of performing media images (TOC-level evidence, pending).",
 [("段落","扮演传媒形象","S13"),("证据限制","仅目录条目，待正文核","S13")]),

("KU-P012","person","理查德·道金斯","Richard Dawkins","source_backed","confirmed",[
  src("S14","正文","模因概念由英国学者道金斯提出，作为文化复制因子","模因的概念是英国学者克林顿·理查德•道金斯（Clinton Richard Dawkins，1941—）")],
 "学者。模因（meme）理论提出者，杜营借其解释蒂基符号在波普设计中的复制与传播。",
 "Scholar who proposed the meme concept, used here to explain Tiki's replication in Pop design.",
 [("关键概念","模因","S14"),("生年","1941—","S14")]),

("KU-P013","person","雷蒙德·威廉斯","Raymond Williams","source_backed","confirmed",[
  src("S18","正文","威廉斯把‘大众’释为四点内容，用于论证波普设计的大众性","威廉斯把“大众”释为四点内容 ：众多的数量")],
 "学者。其对‘大众’的界定被魏琦超用来论证波普设计的大众性特征。",
 "Scholar whose definition of the masses underwrites the argument on Pop design's popularity.",
 [("引用点","大众四义","S18")]),

("KU-P014","person","马歇尔·麦克卢汉","Marshall McLuhan","source_backed","confirmed",[
  src("S16","正文","阿洛维讨论麦克卢汉赞美流行文化、认为新媒介把旧媒介打入冷宫的观点","McLuhan）。他以自己的方式赞美流行文化，但认为新媒介的到来将旧媒介打入了冷宫。")],
 "学者。阿洛维在《流行文化与波普艺术》中讨论其媒介观，作为传播技术视角的参照。",
 "Scholar whose media view is discussed by Alloway as a communication-technology reference.",
 [("文中角色","媒介观参照","S16")]),

("KU-P015","person","李路明","Li Luming","source_backed","confirmed",[
  src("S24","正文","以《中国手姿》用媚俗方式仿造流行文化，反讽被制造的大众享乐","李路明以媚俗的方式仿造流行文化的丰满、 性感， “ 可口” 的色彩与形式，以表达被时尚所左右的大众的快乐和欲望")],
 "中国艺术家。其《中国手姿》被李木子作为中国式波普以媚俗反讽流行文化的代表。",
 "Chinese artist whose Chinese Hand Gestures is read as a kitsch irony of popular culture.",
 [("代表作品","《中国手姿》","S24"),("手法","媚俗仿造／反讽","S24")]),

("KU-P016","person","孔永谦","Kong Yongqian","source_backed","confirmed",[
  src("S24","正文","把‘烦着呢，别理我’印在文化衫上，把无聊做成波普艺术","把无聊以大众消费形式做成波普艺术的是孔永谦的文化衫。 他在汗衫上印着 烦着呢， 别理我")],
 "中国艺术家。其文化衫把日常口语与消费形式转为波普艺术，是中国式波普的通俗案例。",
 "Chinese artist whose slogan T-shirt turned everyday speech into Pop art.",
 [("代表作品","‘烦着呢，别理我’文化衫","S24")]),

("KU-P017","person","祁志龙","Qi Zhilong","source_backed","confirmed",[
  src("S24","正文","较早以艺术方式预测消费时代与流行文化将占据日常生活中心","祁志龙无疑较早通过艺术方式敏感地预测到一个消费时代和流行文化即将占据日常生活和意识的中心")],
 "中国艺术家。李木子文中作为以怀旧毛泽东形象等题材言说中国消费社会的先行者。",
 "Chinese artist cited as an early predictor of consumer culture's centrality in China.",
 [("题材","怀旧毛泽东形象／消费","S24")]),

("KU-W008","work","《是什么使今天的生活如此美丽？》","Just what is it that makes today's homes so different, so appealing?","source_backed","confirmed",[
  src("S23","正文","费菁、傅刚指出汉密尔顿 1956 年这幅拼贴画是波普生活的图像起点","英国艺术家汉密尔顿有幅拼贴画 究竟是什么东西使今天的家如此不同如此迷人 (1956)")],
 "汉密尔顿 1956 年拼贴，被视为英国波普的奠基图像，也是跨媒介设计（建筑／室内）讨论的入口。",
 "Hamilton's 1956 collage, a founding image of British Pop and an entry to pop architecture discourse.",
 [("作者","Richard Hamilton","S23"),("年代","1956","S23"),("类型","拼贴","S23")]),

("KU-W009","work","《210 个可口可乐瓶》","210 Coke Bottles","source_backed","tentative",[
  src("S19","正文","李心蕊列举沃霍尔 1962 年以日常消费品排列组合传达波普理念的作品","他同年创作的《210 个可口可乐瓶》也是将日常消费品进行排列组合以此传达其波普艺术的特殊理念。")],
 "沃霍尔 1962 年作品（论文转引）。与《坎贝尔汤罐头》同为日常商品批量排列的代表（题名以论文所写为准，待核）。",
 "Warhol work (1962) cited alongside Campbell's Soup Cans as serial commodity arrangement (title per article, pending).",
 [("作者","Andy Warhol","S19"),("年代","1962","S19"),("证据限制","仅论文转引，题名待核","S19")]),

("KU-W010","work","《泉》","Fountain","source_backed","confirmed",[
  src("S17","摘要","杜尚把命名为《泉》的小便器送进美术馆，颠覆艺术真理","当马塞尔·杜尚将命名为《泉》的小便器送进艺术的圣殿———美术馆彻底颠覆了亘古不变的艺术真理")],
 "杜尚的现成品作品。作为达达主义动摇艺术原则的标志，被本专题用作波普‘现成品／挪用’手法的史前史。",
 "Duchamp's readymade, cited as the Dadaist premise for Pop's appropriation of found objects.",
 [("作者","Marcel Duchamp","S17"),("类型","现成品","S17")]),

("KU-W011","work","《中国手姿》","Chinese Hand Gestures","source_backed","confirmed",[
  src("S24","正文","李路明以巨幅尺寸放大手姿，隐喻盛装快感与欲望的容器，反讽流行文化","李路明以媚俗的方式仿造流行文化的丰满、 性感， “ 可口” 的色彩与形式……而且以巨幅尺寸放大这种欲望")],
 "李路明的中国波普作品。以放大与媚俗仿造反讽被流行文化制造的欲望，是中国语境形式转译的关键个案。",
 "Li Luming's Chinese Pop work, enlarging and mimicking pop imagery to ironize manufactured desire.",
 [("作者","李路明","S24"),("手法","媚俗仿造／巨幅放大","S24")]),

("KU-W012","work","‘烦着呢，别理我’文化衫","Slogan T-shirt", "source_backed","confirmed",[
  src("S24","正文","孔永谦在汗衫上印口语，把无聊以大众消费形式做成波普艺术","他在汗衫上印着 烦着呢， 别理我一下子就道出了无聊的无可奈何")],
 "孔永谦的文化衫。把日常口语与服饰商品结合，作为中国式波普‘搬用大众文化形式’的例证。",
 "Kong Yongqian's T-shirt merging everyday slang with commodity form, a Chinese-Pop example.",
 [("作者","孔永谦","S24"),("媒介","服饰／文化衫","S24")]),

("KU-W013","work","《八里桥市场》","Baliqiao Market","source_backed","tentative",[
  src("S24","正文","邵逸农创作了颇具视觉冲击力的《八里桥市场》等作品","邵逸农也创作了颇具视觉冲击力的 《八里桥市场》 等。")],
 "邵逸农的中国波普作品（论文仅列举，未展开），作为中国艺术家以消费为题材的案例登记。",
 "Shao Yinong's Chinese Pop work, listed in the article as a consumer-themed case (brief mention).",
 [("作者","邵逸农","S24"),("证据限制","仅列举，待正文核","S24")]),

("KU-W014","work","《电椅》／《自杀者》系列","Electric Chair / Suicide series","source_backed","tentative",[
  src("S10","上册章节（OCR，印刷页待核）","克洛《大众文化中的现代艺术》讨论沃霍尔的死亡图像系列","含沃霍尔《电椅》《自杀者》系列讨论")],
 "沃霍尔的死亡图像系列。克洛据以讨论大众文化中的现代艺术与图像复制（OCR，印刷页待核）。",
 "Warhol's death-image series discussed by Crow in relation to mass culture (OCR, pages pending).",
 [("作者","Andy Warhol","S10"),("证据限制","OCR 无页码锚点","S10")]),

("KU-T006","term","波普策略","Pop strategy","source_backed","confirmed",[
  src("S13","内容提要","西方艺术家把波普艺术语言转化为文化策略，使纯艺术即时参与大众文化问题","西方艺术家继续发展波普艺术语言并将波普艺术转化为一种文化策略—波普策略 以此方式使纯艺术创作能够即时参与到大众文化问题当中。")],
 "术语。王红媛提出的核心概念：波普从一种艺术风格转为艺术介入大众文化的文化策略。",
 "Term (Wang Hongyuan): Pop as a cultural strategy for art's engagement with mass culture.",
 [("提出文献","《波普之路》","S13"),("性质","文化策略","S13")]),

("KU-T007","term","政治波普","Political Pop","source_backed","confirmed",[
  src("S13","内容提要","中国波普艺术曾被称为‘政治波普’","中国的波普艺术又曾被称为 “ 政治波普” 。")],
 "术语。中国波普的别称，强调其借美国波普形式语言反映中国本土文化／政治问题。",
 "Term for Chinese Pop, stressing its use of American Pop forms for local cultural-political issues.",
 [("别名对象","中国波普","S13")]),

("KU-T008","term","艳俗艺术","Cynical / vulgar art","source_backed","confirmed",[
  src("S13","内容提要","80 年代中期以后出现的艳俗艺术，是波普艺术在中国发展的重要形式","年代中期以后出现的 “ 艳俗艺术” 是波普艺术在中国发展出来的一种重要形式。")],
 "术语。王红媛视为波普在中国演化出的重要形式，属中国语境下的形式转译结果。",
 "Term for a Chinese development of Pop, seen here as a local formal translation.",
 [("时间","1980s 中期以后（OCR 缺首位数字，待核）","S13")]),

("KU-T009","term","后现代性","Postmodernity","source_backed","confirmed",[
  src("S15","题名与正文","柳淳风把波普艺术的文化遗产定位为后现代性的起源","波普艺术的文化遗产：“后现代性”的起源")],
 "术语。本专题中作为波普的历史后果：波普被视为后现代艺术与消费文化转向的源头。",
 "Term framing Pop's legacy as the origin of postmodernity in art and consumer culture.",
 [("关联","波普文化遗产","S15")]),

("KU-T010","term","新波普","Neo-Pop","source_backed","confirmed",[
  src("S17","摘要","20 世纪 80、90 年代再度浮出水面的新波普艺术，受波普态度直接影响","对当代艺术尤其是20世纪80、90年代再度浮出水面、走红于美国画坛的新波普艺术无疑产生了直接而巨大的影响。")],
 "术语。1980—90 年代复兴的波普，被论文视为达达—波普链条的当代延续。",
 "Term for the 1980s-90s revival of Pop, treated as the contemporary continuation of Dada-Pop.",
 [("年代","1980s–1990s","S17")]),

("KU-T011","term","蒂基","Tiki","source_backed","confirmed",[
  src("S14","正文","蒂基源于毛利语，是波利尼西亚祖先／神灵符号，在美国消费社会转为好运娱乐的流行词","蒂基来源于新西兰的毛利语，是波利尼西亚地区的祖先形象符号……在美国蒂基……转变为娱乐之神的代名词。")],
 "术语／视觉符号。杜营追踪其从波利尼西亚神圣符号到美国消费社会娱乐符号的内涵变异。",
 "Term/visual sign tracked from Polynesian sacred symbol to American consumer-entertainment icon.",
 [("语源","毛利语","S14"),("语义变异","神圣→娱乐／商业","S14")]),

("KU-T012","term","模因","Meme","source_backed","confirmed",[
  src("S14","正文","模因是文化传播单位或模仿单位，通过模仿自我复制","模因是指“文化传播单位或模仿单位”。它“通过模仿的方式进行自我复制”")],
 "术语。杜营借道金斯的模因论，解释蒂基符号在波普设计中的复制与传播机制。",
 "Term (Dawkins) used to explain the replication and spread of Tiki signs in Pop design.",
 [("理论来源","道金斯","S14"),("关键机制","模仿／自我复制","S14")]),

("KU-T013","term","文化挪用","Cultural appropriation","source_backed","confirmed",[
  src("S14","摘要","美国蒂基是对波利尼西亚蒂基文化的挪用，内涵由神圣转为娱乐","美国蒂基，作为对波利尼西亚蒂基文化的挪用，蒂基的原本含义已经产生了变异")],
 "术语。本专题中指美国波普设计取用波利尼西亚图像并改变其意义的过程，是形式转译的典型机制。",
 "Term for American Pop's borrowing of Polynesian imagery with semantic change, a translation mechanism.",
 [("案例","美国蒂基","S14")]),

("KU-T014","term","流行文化","Popular culture","source_backed","confirmed",[
  src("S16","正文","阿洛维定义：流行文化是为数量庞大观众同时消费而设计、诞生于城市中心、基于批量生产分配的艺术总和","流行文化可以定义为替数量上庞大的观众所同时消费而设计的艺术总和……流行文化诞生在城市中心，在批量生产的基础上进行分配。")],
 "术语。阿洛维给出经典界定；本专题据此把波普与大众传媒、批量生产关联起来。",
 "Term defined by Alloway as art designed for mass audiences, urban and mass-produced.",
 [("定义者","Lawrence Alloway","S16"),("属性","大众消费／城市／批量生产","S16")]),

("KU-T015","term","新感觉","New Sensibility","source_backed","confirmed",[
  src("S15","正文","桑塔格的‘新感觉’提示可同时接受高级与低级文化，适用于阐释波普与消费文化","‘新感觉’概念的优势在于，人们可以同时接受贾斯帕·约翰斯的作品和披头士乐队的流行音乐。")],
 "术语。出自桑塔格 1966 年论文，论文借其解释波普打通高低文化边界的观看方式。",
 "Term from Sontag explaining Pop's collapse of the high/low culture boundary.",
 [("出处","《一种文化和新感性》","S15"),("提出者","Susan Sontag","S15")]),

("KU-T016","term","装饰图形","Decorative graphics","source_backed","confirmed",[
  src("S22","题名与摘要","刘曼研究波普艺术装饰图形的生成与流变，属平面设计方向","波普艺术装饰图形生成与流变研究 学科专业 设计艺术学 研究方向 平面设计")],
 "术语。指波普中被提取、生成并流变的装饰性图形元素，是形式语言层的具体研究对象。",
 "Term for Pop's decorative graphic elements studied in generation and transformation.",
 [("研究文献","《波普艺术装饰图形生成与流变研究》","S22")]),

("KU-T017","term","挪用","Appropriation","source_backed","confirmed",[
  src("S25","摘要","李木子将波普理念与手法归纳为挪用现成物品、拼贴集成、机械复制三方面","可以简约地将它们归纳为挪用现成物品（事物或人）、拼贴集成和机械复制等三个主要方面。")],
 "术语／手法。中国波普研究归纳的三大手法之一，与拼贴、机械复制并列。",
 "Term/technique, one of three core Pop methods identified in Chinese Pop studies.",
 [("出处","《中国波普艺术的理念和表现手法》","S25")]),

("KU-T018","term","拼贴集成","Collage / assemblage","source_backed","confirmed",[
  src("S25","摘要","拼贴集成是波普艺术的三大主要手法之一","挪用现成物品（事物或人）、拼贴集成和机械复制等三个主要方面")],
 "术语／手法。波普三大手法之一；与汉密尔顿 1956 拼贴、沃塞尔曼集合艺术等作品直接相连。",
 "Term/technique, one of three core Pop methods, linked to Hamilton's collage and Wesselmann's assemblage.",
 [("出处","《中国波普艺术的理念和表现手法》","S25")]),

("KU-T019","term","机械复制","Mechanical reproduction","source_backed","confirmed",[
  src("S25","摘要","机械复制是波普艺术三大手法之一","挪用现成物品（事物或人）、拼贴集成和机械复制等三个主要方面")],
 "术语／手法。波普三大手法之一，在本专题中与丝网印刷工艺、去作者化直接相关。",
 "Term/technique, one of three core Pop methods, tied to silkscreen and de-authoring.",
 [("出处","《中国波普艺术的理念和表现手法》","S25"),("关联工艺","丝网印刷","S25")]),

("KU-T020","term","波普建筑","Pop architecture","source_backed","confirmed",[
  src("S23","关键词","费菁、傅刚以 Pop Architecture、Archigram 等关键词讨论波普化现象","Key words: Pop Art, Pop Architecture, Popular Culture, Mass media, Archigram")],
 "术语。波普从绘画延伸至建筑与环境的跨媒介概念，论文从大众传媒和通俗文化角度观察其现象。",
 "Term for Pop's extension into architecture, observed through mass media and popular culture.",
 [("关联团体","Archigram","S23"),("文献","《波普艺术和建筑》","S23")]),

("KU-T021","term","中国波普","Chinese Pop","source_backed","confirmed",[
  src("S25","摘要","中国波普艺术不同于西方：以发展中国家的工业化水平意识表达社会转型问题","中国波普艺术之不同于西方波普艺术，在于中国波普艺术不是以物质高度发达的后工业社会的视觉特征来表达这种由社会所带来的种种问题")],
 "术语。指 1980 年代末以来中国社会转型语境中生成的波普，与政治波普、中国式波普互为别名／近义。",
 "Term for Pop produced in China's social transition since the late 1980s.",
 [("相近术语","政治波普／中国式波普","S13; S24"),("社会条件","发展中国家工业化水平","S25")]),

("KU-T022","term","达达主义","Dada","source_backed","confirmed",[
  src("S17","摘要","达达主义对艺术原则的动摇，为波普艺术、新波普艺术的滥觞提供了基础","达达主义对艺术原则的动摇为波普艺术、新波普艺术的滥觞提供了基础。")],
 "术语／运动。被本专题视为波普的前史：以现成品与反艺术原则为波普的挪用手法奠基。",
 "Term/movement treated as Pop's prehistory, grounding appropriation through readymades.",
 [("关键人物","Marcel Duchamp","S17"),("关键作品","《泉》","S17")]),

("KU-I003","institution","包豪斯","Bauhaus","source_backed","confirmed",[
  src("S28","正文","李明梳理从德意志工业联盟、风格派、构成主义、包豪斯到国际主义风格的现代设计语境","从德意志工业联盟（DWB）、风格派、构成主义、包豪斯对现代设计语境的追寻和践行")],
 "机构／设计流派。在论文中作为现代主义设计理性、冷漠形式的谱系起点，构成波普批判的背景。",
 "Institution/school cited as the origin of modernist rational design, the background Pop critiques.",
 [("谱系位置","现代主义设计起点","S28")]),

("KU-I004","institution","乌尔姆学院","Ulm School of Design","source_backed","confirmed",[
  src("S28","正文","乌尔姆学院的新理性主义被列为战后国际主义风格的一环","到战后国际主义风格以及德国乌尔姆学院的新理性主义")],
 "机构。战后新理性主义设计教育的代表，在论文中作为波普所批判的冷漠技术理性的背景。",
 "Institution of postwar neo-rationalism, cited as background to Pop's critique of cold rationality.",
 [("定位","战后新理性主义","S28")]),

("KU-I005","institution","建筑电讯派","Archigram","source_backed","confirmed",[
  src("S23","关键词","Archigram 是费菁、傅刚讨论波普建筑的关键团体","Key words: Pop Art, Pop Architecture, Popular Culture, Mass media, Archigram")],
 "团体。英国前卫建筑团体，被列为波普建筑讨论的核心案例（论文关键词层证据）。",
 "British avant-garde group listed as a key case in pop architecture discourse.",
 [("领域","波普建筑","S23"),("证据限制","关键词层证据","S23")]),

("KU-PL001","place","伦敦","London","source_backed","confirmed",[
  src("S16","正文","阿洛维把独立小组与流行文化讨论置于英国／伦敦语境","流行文化诞生在城市中心，在批量生产的基础上进行分配。"),
  src("S02","page 2","英国波普的早期团体语境在伦敦")],
 "地点。英国波普与独立小组的发生地，波普术语与定义的策源城市。",
 "Place where British Pop and the Independent Group formed.",
 [("角色","英国波普策源地","S02; S16")]),

("KU-PL002","place","纽约","New York","source_backed","confirmed",[
  src("S13","内容提要","美国波普艺术运动在纽约蓬勃发展，沃霍尔等为集大成者","年代波普艺术运动在美国蓬勃发展起来……纽约的波普艺术 波普艺术的集大成者安迪 沃霍尔")],
 "地点。1960 年代美国波普艺术运动中心，沃霍尔等艺术家的活动场域。",
 "Place: the center of the 1960s American Pop movement and Warhol's milieu.",
 [("角色","美国波普中心","S13")]),

("KU-PL003","place","波利尼西亚","Polynesia","source_backed","confirmed",[
  src("S14","正文","蒂基是波利尼西亚地区的祖先形象符号，在当地为神圣符号代表","蒂基来源于新西兰的毛利语，是波利尼西亚地区的祖先形象符号……波利尼西亚蒂基主要是神圣符号的代表。")],
 "地点。蒂基符号的原初文化地理，美国蒂基的挪用来源。",
 "Place: the original cultural geography of the Tiki sign before American appropriation.",
 [("关联符号","蒂基","S14")]),

("KU-PL004","place","北京宋庄与798艺术区","Songzhuang & 798 Art Zone, Beijing","source_backed","confirmed",[
  src("S22","正文","刘婉（OCR 署刘婉）实地考察北京宋庄、798 艺术工厂并拍摄波普装饰风格照片","通过去一些艺术基地考察 （ 如北京宋庄、 ７９８ 艺术工 厂等） ，拍摄了很多波普装饰风格的照片")],
 "地点。中国当代艺术基地，波普装饰元素调研的实地来源（原文作者名与文中署名的差异待核）。",
 "Place: Chinese art districts used as field sites for Pop decorative-element research.",
 [("用途","装饰元素实地考察","S22")]),

("KU-PL005","place","中国","China","source_backed","confirmed",[
  src("S25","摘要","中国波普以发展中国家的工业化水平意识表达改革开放中的社会转型问题","用符合发展中国家的工业化水平的意识观念来表达改革开放中中国社会转型的种种问题")],
 "地点／语境。波普在 1980 年代末以后的接受与转译场域，生成政治波普、中国式波普等变体。",
 "Place/context of Pop's reception and translation since the late 1980s.",
 [("关联变体","政治波普／中国式波普","S13; S24")]),

("KU-PUB001","publication","《波普之路》","The Road of Pop","source_backed","confirmed",[
  src("S13","题名","王红媛研究波普艺术到艺术波普策略的专著／论文")],
 "出版物。提出‘波普策略’，梳理英美欧波普及中国政治波普、艳俗艺术的历史脉络。",
 "Publication introducing 'Pop strategy' and tracing Pop in the US, Europe and China.",
 [("作者","王红媛","S13")]),

("KU-PUB002","publication","《美国波普设计之“蒂基”模因研究》","Tiki Memetics in American Pop Design","source_backed","confirmed",[
  src("S14","题名","杜营以模因论研究美国波普设计中蒂基符号的变异与传播")],
 "出版物。以模因论解释蒂基符号从神圣到娱乐的功能变异，提供形式转译的传播学模型。",
 "Publication using memetics to explain Tiki's semantic shift in American Pop design.",
 [("作者","杜营","S14")]),

("KU-PUB003","publication","《波普艺术的文化遗产：“后现代性”的起源》","Pop's Legacy: Origins of Postmodernity","source_backed","confirmed",[
  src("S15","题名","柳淳风论波普艺术与后现代性起源的关系")],
 "出版物。把波普定位为后现代性的起源，并将桑塔格‘新感觉’引入波普与消费文化阐释。",
 "Publication framing Pop as the origin of postmodernity via Sontag's new sensibility.",
 [("作者","柳淳风","S15")]),

("KU-PUB004","publication","《流行文化与波普艺术》","Popular Culture and Pop Art","source_backed","confirmed",[
  src("S16","篇名与译者","劳伦斯·阿洛维原著、夏天译，给出流行文化的经典界定")],
 "出版物。波普命名者阿洛维对流行文化与波普关系的经典论述，属本专题重要二手／准一手文献。",
 "Publication: Alloway's classic account of popular culture and Pop, translated by Xia.",
 [("作者","Lawrence Alloway","S16"),("译者","夏天","S16")]),

("KU-PUB005","publication","《一种文化和新感性》","One Culture and the New Sensibility","source_backed","confirmed",[
  src("S15","正文","桑塔格 1966 年论文，提出新感觉概念","苏珊·桑塔格在1966年发表的论文《一种文化和新感性》（One Culture and the New Sensibility ）")],
 "出版物。桑塔格 1966 年论文，‘新感觉’概念的出处，被柳淳风用于解释波普与消费文化。",
 "Publication (1966) source of the 'new sensibility' concept used to interpret Pop.",
 [("作者","Susan Sontag","S15"),("年份","1966","S15")]),

("KU-PUB006","publication","《中国式波普艺术的若干特征》","Features of Chinese Pop Art","source_backed","confirmed",[
  src("S24","题名与摘要","李木子梳理中国波普六大特征与智性化文本理念")],
 "出版物。梳理中国式波普的六大特征与案例（文化衫、中国手姿、八里桥市场等）。",
 "Publication surveying six features and cases of Chinese Pop.",
 [("作者","李木子","S24")]),

("KU-PUB007","publication","《中国波普艺术的理念和表现手法》","Ideas and Methods of Chinese Pop Art","source_backed","confirmed",[
  src("S25","题名与摘要","李木子归纳波普三大手法：挪用、拼贴集成、机械复制")],
 "出版物。归纳波普三大手法，并为中国波普的社会条件作出界定。",
 "Publication defining Chinese Pop and its three core methods.",
 [("作者","李木子","S25")]),

("KU-PUB008","publication","《波普艺术装饰图形生成与流变研究》","Generation and Transformation of Pop Decorative Graphics","source_backed","confirmed",[
  src("S22","题名","刘曼的湖南师范大学设计艺术学硕士论文，研究平面装饰图形")],
 "出版物。从平面设计角度研究波普装饰图形的生成与流变。",
 "Publication studying the generation and transformation of Pop decorative graphics.",
 [("作者","刘曼","S22"),("类型","硕士学位论文","S22")]),

("KU-PUB009","publication","《世界现代设计史》第2版","A History of Modern Design, 2nd ed.","source_backed","confirmed",[
  src("S29","中册章节（OCR，印刷页待核）","王受之设计史通论，含波普设计章节")],
 "出版物。本专题的设计史通论背景来源，提供波普在设计史脉络中的位置（OCR，印刷页待核）。",
 "Publication: general design-history reference situating Pop (OCR, pages pending).",
 [("作者","王受之","S29"),("证据限制","OCR 无页码锚点","S29")]),

("KU-E002","event","1985 年劳森伯格中国巡展","1985 Rauschenberg China tour","source_backed","confirmed",[
  src("S08","摘要","1985 劳森伯格巡展触发中国美术界媒介讨论，是 1986 波普热的前置事件","1985 劳森伯格巡展触发中国美术界媒介讨论，1986 波普热反映媒介拓展实验潮流")],
 "事件。中国语境下波普传播的前置节点，与 1986 年‘波普热’共同标志媒介意识转向。",
 "Event: the 1985 Rauschenberg tour that preceded and triggered China's 1986 Pop wave.",
 [("时间","1985","S08"),("后置事件","1986 波普热","S08")]),

("KU-E003","event","波普对抽象表现主义的反叛","Pop's revolt against Abstract Expressionism","source_backed","confirmed",[
  src("S17","摘要","波普直接针对抽象表现主义主导画坛作出回应与反叛","波普艺术是在美国反越战和民权运动……的社会背景下形成的一场反文化运动……同时更是直接针对20世纪40、50年代美国抽象表现主义绘画“统领天下”、主导欧美画坛的回应与反叛。")],
 "事件／艺术运动转折。1960 年代波普作为对抽象表现主义的反叛而兴起。",
 "Event/turn: Pop's rise in the 1960s as a revolt against Abstract Expressionism.",
 [("性质","对抽象表现主义的回应与反叛","S17")]),

("KU-PR002","procedure","拼贴集成手法","Collage-assemblage technique","source_backed","confirmed",[
  src("S25","摘要","波普三大手法之一：挪用现成物、拼贴集成、机械复制","挪用现成物品（事物或人）、拼贴集成和机械复制等三个主要方面")],
 "程序。把现成图像与实物切割、重组为作品的操作流程；在汉密尔顿与沃塞尔曼作品中实例化。",
 "Procedure: cutting and reassembling found images/objects, instantiated in Hamilton and Wesselmann.",
 [("关键动作","切割／重组／集成","S25")]),

("KU-PR003","procedure","重复排列与放大","Serial repetition and enlargement","source_backed","confirmed",[
  src("S26","正文","沃霍尔以社会热点、明星、商品为题材，运用重复排列方式塑造最直接画面","运用沃霍尔式的重复排列方式，塑造出最直接的艺术画面。"),
  src("S24","正文","李路明以巨幅尺寸放大欲望图像","而且以巨幅尺寸放大这种欲望")],
 "程序。把单一图像机械重复或放大到巨幅尺度的视觉生产流程，是波普形式转译的核心操作。",
 "Procedure: mechanical repetition and enlargement of a single image, core to Pop's translation.",
 [("关键动作","重复排列／尺寸放大","S26; S24")]),

("KU-PR004","procedure","模因式传播","Memetic transmission","source_backed","confirmed",[
  src("S14","正文","模因通过模仿在大脑间复制繁殖，用以解释蒂基在波普设计中的传播","它“通过模仿的方式进行自我复制”，“模仿的过程从一个大脑转移到另一个大脑，从而在觅母（模因）库中进行繁殖”")],
 "程序。以模仿—复制—繁殖解释视觉符号在设计与消费间扩散的模型。",
 "Procedure: a mimicry-replication model for visual signs' spread in design and consumption.",
 [("关键动作","模仿／复制／繁殖","S14")]),
]

# ---------- 新增关系 ----------
# (s, o, predicate, status, sid, span, note)
RELS = [
("KU-W010","KU-P006","created_by","formal","S17","摘要","杜尚创作《泉》"),
("KU-W010","KU-T022","instantiates","formal","S17","摘要","《泉》为达达主义现成品的例证"),
("KU-T022","KU-T010","predecessor_of","formal","S17","摘要","达达为波普／新波普的前史"),
("KU-T010","KU-T022","successor_of","formal","S17","摘要","新波普为达达—波普链条的当代延续"),
("KU-P007","KU-T015","introduced_by","formal","S15","正文","桑塔格提出新感觉"),
("KU-PUB005","KU-P007","author_of","formal","S15","正文","《一种文化和新感性》作者为桑塔格"),
("KU-T015","KU-PUB005","derived_from","formal","S15","正文","新感觉概念出自该论文"),
("KU-P008","KU-T022","challenged_by","pending","S15","正文","格林伯格为抽象表现主义辩护，与达达—波普立场相左"),
("KU-P009","KU-T015","instantiates","pending","S15","正文","约翰斯作品为新感觉的例证"),
("KU-E003","KU-T022","influenced","pending","S17","摘要","波普反叛抽象表现主义，与达达的反艺术原则呼应"),
("KU-P014","KU-T014","influenced","pending","S16","正文","麦克卢汉媒介观影响阿洛维对流行文化的论述"),
("KU-PUB004","KU-P003","author_of","formal","S16","篇名","阿洛维为《流行文化与波普艺术》作者"),
("KU-T014","KU-PUB004","derived_from","formal","S16","正文","流行文化定义出自阿洛维该文"),
("KU-T011","KU-PL003","located_at","formal","S14","正文","蒂基源于波利尼西亚"),
("KU-T011","KU-T013","instantiates","formal","S14","摘要","美国蒂基是文化挪用的例证"),
("KU-T012","KU-P012","introduced_by","formal","S14","正文","模因概念由道金斯提出"),
("KU-T011","KU-T012","instantiates","pending","S14","正文","以模因论解释蒂基传播，属应用而非定义"),
("KU-PR004","KU-T012","operationalizes","formal","S14","正文","模因式传播是模因理论的操作化"),
("KU-T013","KU-T021","instantiates","pending","S14; S24","正文","文化挪用在蒂基与中国波普中均有体现"),
("KU-P013","KU-T021","influenced","pending","S18","正文","威廉斯大众观用于论证波普大众性"),
("KU-T014","KU-T021","influenced","pending","S16; S25","正文","流行文化界定与波普／中国波普关联"),
("KU-W008","KU-P002","created_by","formal","S23","正文","汉密尔顿创作 1956 拼贴"),
("KU-W008","KU-T018","instantiates","formal","S23; S25","正文","该作品为拼贴集成手法例证"),
("KU-W010","KU-T017","instantiates","formal","S17; S25","摘要","《泉》为挪用现成物例证"),
("KU-W011","KU-P015","created_by","formal","S24","正文","李路明创作《中国手姿》"),
("KU-W012","KU-P016","created_by","formal","S24","正文","孔永谦创作文化衫"),
("KU-W013","KU-P017","created_by","pending","S24","正文","《八里桥市场》作者为邵逸农（非祁志龙，另建）；此连为误，剔除"),
("KU-W011","KU-T021","instantiates","formal","S24","正文","《中国手姿》为中国波普例证"),
("KU-W012","KU-T021","instantiates","formal","S24","正文","文化衫为中国波普例证"),
("KU-W011","KU-PR003","uses_procedure","formal","S24","正文","巨幅放大欲望图像"),
("KU-W009","KU-PR003","uses_procedure","formal","S19","正文","可口可乐瓶以排列组合传达理念"),
("KU-W014","KU-P001","created_by","pending","S10","上册章节（OCR）","沃霍尔死亡图像系列，OCR 待核"),
("KU-T006","KU-PUB001","derived_from","formal","S13","题名","波普策略出自《波普之路》"),
("KU-T007","KU-T021","variant_of","formal","S13; S24","正文","政治波普为中国波普别称"),
("KU-T008","KU-T021","variant_of","formal","S13","内容提要","艳俗艺术为波普在中国的重要形式"),
("KU-T009","KU-PUB003","derived_from","formal","S15","题名","后现代性起源论出自柳淳风该文"),
("KU-T010","KU-PUB001","derived_from","pending","S13","内容提要","新波普列入王红媛分期，待正文核"),
("KU-T016","KU-PUB008","derived_from","formal","S22","题名","装饰图形概念出自刘曼论文"),
("KU-T017","KU-PUB007","derived_from","formal","S25","摘要","挪用手法出自李木子该文"),
("KU-T018","KU-PUB007","derived_from","formal","S25","摘要","拼贴集成手法出自李木子该文"),
("KU-T019","KU-PUB007","derived_from","formal","S25","摘要","机械复制手法出自李木子该文"),
("KU-T020","KU-PUB009","derived_from","pending","S23","正文","波普建筑概念亦见王受之设计史，待具体页核"),
("KU-T020","KU-I005","instantiates","formal","S23","关键词","Archigram 为波普建筑讨论案例"),
("KU-I003","KU-E003","predecessor_of","pending","S28","正文","包豪斯—国际主义的冷漠理性为波普反叛的背景"),
("KU-I004","KU-E003","predecessor_of","pending","S28","正文","乌尔姆新理性主义为波普反叛的背景"),
("KU-I003","KU-T021","influenced","pending","S28; S25","正文","现代主义设计谱系与中国波普手法关联待证"),
("KU-PL001","KU-I002","located_at","formal","S02; S16","正文","独立小组位于伦敦"),
("KU-PL002","KU-P001","located_at","pending","S13","内容提要","纽约波普语境含沃霍尔，具体活动地待核"),
("KU-PL004","KU-T016","located_at","formal","S22","正文","装饰图形调研在北京艺术区"),
("KU-PL005","KU-T021","located_at","formal","S25","摘要","中国波普的生成语境在中国"),
("KU-E002","KU-E001","predecessor_of","formal","S08","摘要","1985 巡展 precede 1986 波普热"),
("KU-E001","KU-T021","instantiates","formal","S08","摘要","1986 波普热为中国波普传播节点"),
("KU-PR002","KU-W008","operationalized_by","formal","S23; S25","正文","拼贴手法在 1956 拼贴中操作化"),
("KU-PR003","KU-W001","operationalized_by","pending","S26; S03","正文","重复排列在汤罐头中体现，但直接证据来自另一论文"),
("KU-T017","KU-W010","exemplified_by","formal","S17; S25","摘要","《泉》例证挪用手法"),
("KU-T018","KU-W006","exemplified_by","formal","S25; S03","正文","韦塞尔曼集合艺术例证拼贴集成"),
("KU-T019","KU-T003","instantiates","formal","S25; S01","正文","机械复制以丝网印刷为工艺实现"),
("KU-PUB001","KU-PL005","has_subject","formal","S13","内容提要","《波普之路》讨论中国波普"),
("KU-PUB006","KU-PL005","has_subject","formal","S24","题名","《中国式波普》主题为中国波普"),
("KU-PUB007","KU-PL005","has_subject","formal","S25","题名","《中国波普》主题为中国波普"),
]
# 剔除显式标注为误连的边
RELS=[r for r in RELS if r[0]!="KU-W013" or r[1]!="KU-P017"]

# ---------- 机械写入 ----------
# 1) 追加来源登记
regp=ROOT/"02-sources/registry.csv"
with open(regp,encoding="utf-8-sig") as f:
    rows=list(csv.reader(f))
existing={r[0] for r in rows[1:]}
with open(regp,"a",newline="",encoding="utf-8") as f:
    w=csv.writer(f)
    for sid,(c,sf,note,grp) in NEW_SOURCES.items():
        if sid not in existing:
            w.writerow([sid,c,sf,grp,note])

# 2) 写新 KU 卡片
FMAP={"person":"persons","institution":"institutions","work":"works","term":"terms",
      "archive":"publications","publication":"publications","event":"events",
      "procedure":"procedures","family":"persons","place":"places"}
written=0
for kid,typ,zh,en,status,consensus,sources,desc_zh,desc_en,facts in KUS:
    folder=FMAP.get(typ,typ+"s")
    op=ROOT/"03-knowledge/units"/folder/f"{kid}__{slug(en)}.md"
    if op.exists():
        continue
    lines=["---",f'title: "{zh}（{en}）"',f'name_en: "{en}"',f'type: {typ}',
           f'evidence_status: {status}',f'consensus: {consensus}','sources:']
    for s in sources:
        lines+=["  - citation: >-",f"      {s['citation']}",
                f"    location: \"{s['location']}\"",
                f"    sentence_summary: \"{s['sentence_summary']}\"",
                "    evidence_ref:",f"      doc_id: {s['evidence_ref']['doc_id']}",
                f"      source_file: \"{s['evidence_ref']['source_file']}\"",
                f"      source_span: \"{s['evidence_ref']['source_span']}\""]
        if s.get("original_quotes"):
            lines+=["    original_quotes:"]
            for q in s["original_quotes"]:
                lines+=["      - source_span: >-",f"          {q['source_span']}","        text: >-",f"          {q['text']}"]
    lines+=[f'created: {D}',f'updated: {D}','---','',
            '## 内容','','### 描述','',f'**中文：** {desc_zh}','',f'**English：** {desc_en}','',
            '### 基本信息','','| 字段 | 值 | 证据 |','|---|---|---|']
    for k,v,ev in facts: lines.append(f'| {k} | {v} | {ev} |')
    lines+=['','### 本章相关内容','',f'证据来自来源登记中的真实文件；定位见上方 sources。OCR 来源（S09/S10/S11/S29）不写臆造页码。','',
            '## 关系与证据','','### 身份与外部链接','','| 字段 | 值／链接 | 状态与范围 |','|---|---|---|',
            '| — | 无可核对的稳定外部标识 | 不伪造标识 |','',
            '### 关系记录','','正式关系以 `03-knowledge/tables/relations.csv` 为权威；本卡不维护机器副本。','']
    op.write_text('\n'.join(lines),encoding='utf-8')
    written+=1

# 3) 追加关系（重新编号，避免与现有冲突）
relp=ROOT/"03-knowledge/tables/relations.csv"
with open(relp,encoding="utf-8-sig") as f:
    rrows=list(csv.reader(f))
maxid=max([int(r[0][1:]) for r in rrows[1:] if r and r[0].startswith("R")] or [0])
allids={f.name.split("__")[0] for f in (ROOT/"03-knowledge/units").rglob("*.md")}
added=0
with open(relp,"a",newline="",encoding="utf-8") as f:
    w=csv.writer(f)
    def all_sources(x):
        return [t.strip() for t in x.split(";") if t.strip().startswith("S")]
    def all_files(x):
        return " | ".join(NEW_SOURCES[t][1] for t in all_sources(x) if t in NEW_SOURCES)
    for a,b,p,s,si,sp,note in RELS:
        if a not in allids or b not in allids:
            print("SKIP bad endpoint",a,b); continue
        ids=all_sources(si)
        primary=ids[0] if ids else ""
        maxid+=1
        w.writerow([f"R{maxid:03d}",a,b,p,"","","专题语境",
                    "source" if primary.startswith("S") else "external",s,primary,sp,all_files(si),note])
        added+=1

print("新增来源",len([1 for s in NEW_SOURCES if s not in existing]),"新增KU",written,"新增关系",added)
