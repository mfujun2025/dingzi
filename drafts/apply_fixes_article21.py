# -*- coding: utf-8 -*-
"""第21篇终稿统一修复脚本（主理人落地）：合并 SEO/编辑/链接三份审计的 P1 与低风险 P2。
每个替换断言唯一命中，防止误伤。文件为 UTF-8；读写用二进制模式保真换行。
"""
import re, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(BASE, "drafts", "dingzi-qingxi-jiayouji-kanban-dinge-laodongliang-guanli-2026-12-24.md")

with open(MD, "rb") as f:
    t = f.read().decode("utf-8")

ORIG = t
fixes = []

def rep(old, new, tag):
    global t
    n = t.count(old)
    assert n == 1, f"[{tag}] expect 1 occurrence, got {n}: {old[:60]!r}"
    t = t.replace(old, new, 1)
    fixes.append(tag)

# ── SEO P1-1：H1 与 Meta Title 措辞统一（52 字符）──
rep("# 细纱车间看台定额怎么定？一个挡车工能看几台车、锭子清洗加油机换油占多少劳动量、换了设备定额要不要改（2026版）",
    "# 细纱看台定额怎么定？一个挡车工看几台车、锭子清洗加油机换油占多少工时、换设备后定额要不要改（2026版）",
    "S-P1-1 H1 unify")

# ── 编辑 P1-2：L28 经验断言补标注 ──
rep('说不出“这套活占一个班百分之几”。',
    '说不出“这套活占一个班百分之几”（本文经验判断）。',
    "E-P1-2 L28 annotate")

# ── 编辑 AI痕迹-3：L3 第二组三连改散句 ──
rep('或定额一刀切上调，断头没降、清洁没分离、验收没固化，挡车工硬扛两个月就请假，定额又被悄悄调回去。',
    '或定额一刀切上调——断头没降下来，清洁还挂在身上，验收尺度也没固化，挡车工硬扛两个月就请假，定额又被悄悄调回去。',
    "E-AI-3 L3 sanlian")

# ── SEO P1-2B：2.1 节补 40–60 字独立定义句（段落型摘要）──
rep('### 2.1 GB/T 14002-2008 5.1.3：看管定额是“限额”，不是“目标”',
    '### 2.1 GB/T 14002-2008 5.1.3：看管定额是“限额”，不是“目标”\n\n**看管定额**，是指操作者（一人或一组）在同一时间内照管机器设备台数或工作岗位数的限额（GB/T 14002-2008 第 5.1.3 条）。',
    "S-P1-2B definition")

# ── SEO P2-3：第三节引言后补三前提清单 ──
rep('“到底几台”不能用一句回答，但可以用一张带前提的区间表回答：按历史基准 → 品种差异 → 断头差异 → 锭数口径推进，最后汇成表 3。',
    '“到底几台”不能用一句回答，但可以用一张带前提的区间表回答：按历史基准 → 品种差异 → 断头差异 → 锭数口径推进，最后汇成表 3。\n\n看几台车取决于三件事：1. 品种支数；2. 千锭时断头；3. 清洁与换纱是否分离。',
    "S-P2-3 three-list")

# ── 链接 P1-1①：L94 补山东宏诚正文外链 ──
rep('据中国纺织报 2015 年 2 月报道（本文参考文献 9，正文作“山东宏诚”），值车工看台定额通常为',
    '据中国纺织报 2015 年 2 月报道（本文参考文献 9，正文作“山东宏诚”，<a href="https://www.ctn1986.com/index.php?c=content&a=show&id=17219" target="_blank" rel="noopener noreferrer">《山东宏城集团“细纱工作量分离法”提高质量》</a>），值车工看台定额通常为',
    "L-P1-1a L94 link")

# ── 链接 P2-1：L100 DOI 锚文本描述化 ──
rep('（本文参考文献 11，<a href="https://www.sciengine.com/doi/10.12477/xdfzjs.1653557240439-374759444" target="_blank" rel="noopener noreferrer">DOI 落地页</a>）：断头 15 根/千锭·时',
    '（本文参考文献 11，<a href="https://www.sciengine.com/doi/10.12477/xdfzjs.1653557240439-374759444" target="_blank" rel="noopener noreferrer">《提高产品质量、减少用工工作实践》原文</a>）：断头 15 根/千锭·时',
    "L-P2-1 L100 anchor")

# ── 编辑 P2-3：4.1 H3 去同构 ──
rep('### 4.1 单锭耗时的公开口径，以及它们根本不可比',
    '### 4.1 公开资料里的三种单锭耗时，为什么不能直接相除',
    "E-P2-3 L129 H3")

# ── 编辑 P1-3a：L203 判语改叙述 ──
rep('锭子清洗加油机压缩的是单锭耗时，断头压缩的是巡回次数，两者不是一回事。',
    '锭子清洗加油机压缩的是单锭耗时，断头压缩的是巡回次数，二者落在不同的工时段上。',
    "E-P1-3a L203")

# ── 编辑 P1-3b：L211 规则腔改直接问句 ──
rep('这条可直接写成判定问句：本班清洁是否已有专人承担？',
    '本班清洁是否已有专人承担？有，这条就过；没有，先分工再谈扩台。',
    "E-P1-3b L211")

# ── SEO P1-4：7.2 H2 补主词 1 次 ──
rep('### 7.2 换油作业挂到哪一类工时：三选一',
    '### 7.2 锭子清洗加油机的换油作业挂到哪一类工时：三选一',
    "S-P1-4 L235 H2")

# ── 链接 P2-1 + 编辑 P2-1：L247 锚文本描述化 + 长句拆分 ──
rep('<a href="https://img.chinayarn.com/11-201431784724.pdf" target="_blank" rel="noopener noreferrer">该文档 PDF</a>',
    '<a href="https://img.chinayarn.com/11-201431784724.pdf" target="_blank" rel="noopener noreferrer">《细纱挡车工时间分配及单价因素》原文 PDF</a>',
    "L-P2-1 L247 anchor")
rep('看台能力即各项之和；实际看台数需向下半台取整，电子表格里即 CEILING(ΣNi−0.5, 0.5)；不饱和工作量为 ΣNi 减取整值。',
    '看台能力即各项之和。实际看台数需向下半台取整，电子表格里即 CEILING(ΣNi−0.5, 0.5)；不饱和工作量为 ΣNi 减取整值。',
    "E-P2-1a L247 split")

# ── 编辑 P2-1：L255 长句拆分 ──
rep('完成率线可看地方立法举例——据《工人日报》2017 年 3 月 4 日报道（本文参考文献 12，',
    '完成率线可看地方立法举例。据《工人日报》2017 年 3 月 4 日报道（本文参考文献 12，',
    "E-P2-1b L255 split")

# ── 编辑 P2-3：9.1 H3 去同构 ──
rep('### 9.1 四类定额的用法：现行、计划、不变、设计',
    '### 9.1 现行、计划、不变、设计：四类定额各管什么',
    "E-P2-3 L265 H3")

# ── 编辑 P1-3c：L269 去规则腔标签 ──
rep('判断规则：新设备进厂后算出的台数先挂在设计定额上试运行',
    '新设备进厂后算出的台数先挂在设计定额上试运行',
    "E-P1-3c L269")

# ── 编辑 P2-1：L282 长句拆分（引用后移）──
rep('根据《劳动合同法》第四条（本文参考文献 2，<a href="https://www.gov.cn/gongbao/content/2007/content_711013.htm" target="_blank" rel="noopener noreferrer">国务院公报全文</a>），用人单位制定、修改或决定',
    '根据《劳动合同法》第四条（本文参考文献 2），用人单位制定、修改或决定',
    "E-P2-1c L282a")
rep('并公示或告知劳动者。不可用“车间已通知”替代协商。',
    '并公示或告知劳动者（<a href="https://www.gov.cn/gongbao/content/2007/content_711013.htm" target="_blank" rel="noopener noreferrer">国务院公报全文</a>）。不可用“车间已通知”替代协商。',
    "E-P2-1c L282b")

# ── SEO P1-2A：第六节引言后补三条件有序清单（列表型摘要）──
rep('这一节答的不是“能不能改”，而是“什么时候才轮到改”。三个条件同时成立才轮到，缺一条就只能把新算出的台数挂在“设计定额”上。',
    '这一节答的不是“能不能改”，而是“什么时候才轮到改”。三个条件同时成立才轮到，缺一条就只能把新算出的台数挂在“设计定额”上。\n\n三个前置条件依次是：1. **断头率与留头率先达标**；2. **清洁与值车已分离**；3. **验收尺度已固化**。',
    "S-P1-2A three-conds")

# ── 链接 P2-1：L205 DOI 锚文本描述化 ──
rep('（<a href="https://www.sciengine.com/doi/10.12477/xdfzjs.1653557240439-374759444" target="_blank" rel="noopener noreferrer">DOI 落地页</a>），断头 15 根时看 30 台车巡回超过 40 分钟',
    '（<a href="https://www.sciengine.com/doi/10.12477/xdfzjs.1653557240439-374759444" target="_blank" rel="noopener noreferrer">戴俊、凡启光《现代纺织技术》2011 年原文</a>），断头 15 根时看 30 台车巡回超过 40 分钟',
    "L-P2-1 L205 anchor")

# ── 链接 P2-1：L292 讲话全文锚文本描述化 ──
rep('<a href="https://cntac.org.cn/jinghua/202506/t20250620_4384929.html" target="_blank" rel="noopener noreferrer">讲话全文</a>',
    '<a href="https://cntac.org.cn/jinghua/202506/t20250620_4384929.html" target="_blank" rel="noopener noreferrer">孙瑞哲 2025 中国棉纺织大会主旨讲话全文</a>',
    "L-P2-1 L292 anchor")

# ── 链接 P1-1②：L292 补浙江调研正文外链 ──
rep('40% 来自另一份行业调研（本文参考文献 8），口径边界不同，不得相乘作定员。',
    '40% 来自另一份行业调研（本文参考文献 8，<a href="https://www.ctn1986.com/index.php?c=content&a=show&id=60144" target="_blank" rel="noopener noreferrer">浙江 7 家企业松宝智能落纱机调研</a>），口径边界不同，不得相乘作定员。',
    "L-P1-1b L292 link")

# ── 编辑 P1-3d：L294 判语去破折号反转 ──
rep('必然漏掉五段中的四段——而买一台锭子清洗加油机，恰恰只能改善那一段。',
    '必然漏掉五段中的四段；买一台锭子清洗加油机，改善的恰恰只有那一段。',
    "E-P1-3d L294")

# ── SEO P2-2：FAQ Q3 加同段序号 ──
rep('不一定，要看三个前置条件是否同时成立：断头与留头达标、清洁与值车分离、验收尺度固化。',
    '不一定，要看三个前置条件是否同时成立：① 断头与留头达标；② 清洁与值车分离；③ 验收尺度固化。',
    "S-P2-2 Q3 enum")

# ── 编辑 P1-4：L336 结语四步拆编号 ──
rep('把四步收在一起：**先分概念**（看管定额 ≠ 设备定员 ≠ 产量定额 ≠ 万锭用工）→ **再算劳动量**（把锭子清洗加油机的单锭秒数按五段工时拆开，秒/锭 → 工时/班 → 班内占比）→ **后判该不该改**（三个前置条件同时成立才轮到修订）→ **最后走程序**（协商 + 试点 + 过渡）。四步不能跳，跳一步就会出现“设备换了、定额动了、质量掉了”的循环。',
    '把四步收在一起：**① 先分概念**，看管定额 ≠ 设备定员 ≠ 产量定额 ≠ 万锭用工。**② 再算劳动量**，把锭子清洗加油机的单锭秒数按五段工时拆开，从秒/锭到工时/班再到班内占比。**③ 后判该不该改**，三个前置条件同时成立才轮到修订。**④ 最后走程序**，协商 + 试点 + 过渡。四步不能跳，跳一步就会出现“设备换了、定额动了、质量掉了”的循环。',
    "E-P1-4 L336 enum")

# ── 编辑 P1-3e：L338 金句重复收敛 ──
rep('记住三句话：换设备省下的是**工时**，不是**人头**；台数靠**分工**改出来，不靠**工具**；**考核合格 ≠ 定额合理**——培训解决“会不会”，定额解决“来不来得及”，验收解决“算不算数”。',
    '这三句话分别在误判五、6.2 和 6.3 出现过，这里再念一遍：工时不是人头，台数靠分工，考核合格不等于定额合理。',
    "E-P1-3e L338 dedup")

with open(MD, "wb") as f:
    f.write(t.encode("utf-8"))

# ── 自检统计 ──
core = t.split("\n---\nMeta Title:")[0]
body = core.split("## 参考文献")[0]
kw = body.count("锭子清洗加油机")
cjk = len(re.findall(r'[\u4e00-\u9fff]', body))
faq = re.findall(r'\*\*Q\d+：(.+?)\*\*\n(.+?)(?=\n\n|\Z)', body, re.S)
tables = len(re.findall(r'^\|[-\s:|]+\|$', body, re.M))
h1 = re.search(r'^# (.+)$', body, re.M).group(1)
meta_title = re.search(r'Meta Title: (.+)$', t, re.M).group(1).strip()
meta_desc = re.search(r'Meta Description: (.+)$', t, re.M).group(1).strip()
extlinks = len(re.findall(r'<a href="https?://', body))
intlinks = len(re.findall(r'<a href="[a-z][a-z0-9-]*\.html"', body))
print("applied fixes:", len(fixes))
for x in fixes: print("  -", x)
print("body cjk:", cjk, "| kw:", kw, "| density: %.4f%%" % (kw / cjk * 100))
print("FAQ extracted:", len(faq), "| table sep rows:", tables)
print("H1 len:", len(h1), "| H1==MetaTitle:", h1 == meta_title)
print("MetaTitle len:", len(meta_title), "| MetaDesc len:", len(meta_desc))
print("kw in H1:", "锭子清洗加油机" in h1, "| kw in MetaTitle:", "锭子清洗加油机" in meta_title, "| kw in MetaDesc:", "锭子清洗加油机" in meta_desc)
print("body intlinks:", intlinks, "| body extlinks:", extlinks)
print("DOI 落地页 remaining:", t.count(">DOI 落地页<"), "| 讲话全文 remaining:", t.count(">讲话全文<"))
