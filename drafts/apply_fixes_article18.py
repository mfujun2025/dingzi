# -*- coding: utf-8 -*-
"""第18篇 P0 + 低风险 P1/P2 统一落地脚本（唯一落地人 content-editor）
二进制 rb/wb 读写，保留 LF 换行，避免 CRLF 全文件 diff 噪音。
全部 assert 通过后再写回；任何一步失败都不会写坏文件。
"""
import re

DRAFTS = "D:/.workbuddy/2026-10-26-08-14-34/dingzi/drafts/"
MD = DRAFTS + "dingzi-qingxi-jiayouji-huanbao-anquan-feiyoutuishou-2026-12-20.md"
PY = DRAFTS + "build_article12.py"

KW = "锭子清洗加油机"

# SEO 备选 #1：无前缀 153 字符，含主词，保留属地认定边界
NEW_DESC = (
    "锭子清洗加油机换油后产生的废油算不算危废？本文讲清HW08废矿物油代码识别与现行名录口径、"
    "废油桶与含油棉的收集贮存、现场防火防静电与防渗漏、转移联单与台账、应急预案备案，"
    "并从换油作业流程倒推环保风险控制点，附四张对照表、六问FAQ和合规清单，"
    "归类以现行名录与属地认定为准，供车间设备主任与保全人员对照使用。"
)
OLD_DESC = (
    "锭子清洗加油机换油后产生的废油算不算危废？本文以锭子清洗加油机为主词，讲清HW08废矿物油代码识别与现行名录口径、"
    "废油桶与含油棉的收集贮存、现场防火防静电与防渗漏、转移联单与台账、应急预案备案，"
    "并从换油作业流程倒推环保风险控制点，附四张对照表、六问FAQ和合规清单，"
    "供车间设备主任与保全人员日常对照使用。"
)


def metrics(s):
    body = re.split(r"\n---\nMeta Title:", s)[0]
    return {
        "body_kw": body.count(KW),                                        # 正文主词，目标 22
        "all_a": s.count("<a href="),                                     # 全文 <a> 标签数
        "body_html_links": len(re.findall(r'<a href="[^"]+\.html"', body)),  # 正文内链处数
        "body_uniq_slug": len(set(re.findall(r'<a href="([^"]+\.html)"', body))),  # 正文唯一 slug
        "faq_n": len(re.findall(r"\*\*Q\d+：", s)),                       # FAQ 问数 6
        "faq_blank": len(re.findall(r"\*\*Q\d+：.+?\*\*\n\n", s, re.S)),   # Q 后空行（须 0）
        "crlf": s.count("\r\n"),                                          # CRLF（须保持 0）
    }


def apply(text, pairs, label):
    for idx, (old, new) in enumerate(pairs, 1):
        c = text.count(old)
        assert c == 1, "[%s#%d] 期望唯一匹配，实际 %d 处：%s" % (label, idx, c, old[:48])
        text = text.replace(old, new, 1)
    return text


# ---------- 读（二进制） ----------
md = open(MD, "rb").read().decode("utf-8")
py = open(PY, "rb").read().decode("utf-8")
b_md, b_py = metrics(md), metrics(py)

assert len(NEW_DESC) == 153, "新描述长度应为153，实际 %d" % len(NEW_DESC)
assert len(OLD_DESC) == 152, "旧描述长度基线应为152，实际 %d" % len(OLD_DESC)

# ---------- md 替换清单 ----------
md_pairs = [
    # P0｜Meta Description 整行（去术语泄漏 + 保留属地认定边界）
    ("Meta Description: " + OLD_DESC, "Meta Description: " + NEW_DESC),
    # P1｜结语去机械三连（1 处旧句 + 2 处分句）
    ("整篇文章可以收成三句话。**第一句，先定性**：", "整篇文章说到底就三件事：**先定性**："),
    ("**第二句，再合规**：", "**再合规**："),
    ("**第三句，倒推控制点**：", "**最后倒推控制点**："),
    # P1｜两个故事破题多样化
    ("某细纱车间曾把地面油迹用锯末吸干后连同锯末一起当垃圾清走",
     "还有一次，保全班把地面油迹用锯末吸干后连同锯末一起当垃圾清走"),
    ("某细纱车间后来做了一件很小的事：", "后来，这个车间做了一件很小的事："),
    # P2｜锚文本多样化（href 与 slug 不变，"中的动作顺序"并入锚文本避免语义重复）
    ('要用到<a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">AU521F 换油实操教程</a>中的动作顺序',
     '要用到<a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">开机到停机的动作顺序</a>'),
    ('停机与应急操作见<a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">AU521F 换油实操教程</a>',
     '停机与应急操作见<a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">设备停机与应急操作步骤</a>'),
    ('见<a href="jinshaji-jingzi-qinxi-baoyang-quanliucheng.html">锭子清洗加油全流程 Pillar</a>，本文只讲义务本身',
     '见<a href="jinshaji-jingzi-qinxi-baoyang-quanliucheng.html">锭子清洗加油全流程梳理</a>，本文只讲义务本身'),
]
md = apply(md, md_pairs, "MD")

# ---------- py 替换清单（META_DESC 常量，去掉前缀） ----------
py_pairs = [
    ('META_DESC = "' + OLD_DESC + '"', 'META_DESC = "' + NEW_DESC + '"'),
]
py = apply(py, py_pairs, "PY")

# ---------- 替换后校验 ----------
a_md, a_py = metrics(md), metrics(py)

# 正文主词 22 次不变
assert a_md["body_kw"] == 22, "正文主词应22次，实际 %d" % a_md["body_kw"]
assert a_md["body_kw"] == b_md["body_kw"], "正文主词前后不一致"
# FAQ 6 问、Q 后无空行
assert a_md["faq_n"] == 6, "FAQ 应6问，实际 %d" % a_md["faq_n"]
assert a_md["faq_n"] == b_md["faq_n"], "FAQ 问数前后不一致"
assert a_md["faq_blank"] == 0, "FAQ Q后出现空行，会破坏 JSON-LD"
# 内链处数 / slug 不变（口径：全文 <a>、正文 .html 内链与唯一 slug）
for k in ("all_a", "body_html_links", "body_uniq_slug"):
    assert a_md[k] == b_md[k], "%s 前后不一致：%s -> %s" % (k, b_md[k], a_md[k])
# LF 换行保持
assert a_md["crlf"] == b_md["crlf"] == 0, "出现 CRLF，换行被破坏"
assert a_py["crlf"] == b_py["crlf"] == 0, "py 出现 CRLF"
# 描述就位且长度 153
assert ("Meta Description: " + NEW_DESC) in md, "md 新描述未就位"
assert ('META_DESC = "' + NEW_DESC + '"') in py, "py 新描述未就位"
assert len(NEW_DESC) == 153 and NEW_DESC.startswith("锭子清洗加油机换油后"), "描述长度/主词不符"
# 术语泄漏清除（md 侧）
assert "本文以锭子清洗加油机为主词，讲清" not in md, "md 仍含术语泄漏措辞"
# 被替换的旧锚文本不应再有对应残留（这三处特定上下文）
assert "AU521F 换油实操教程</a>中的动作顺序" not in md
assert "停机与应急操作见<a href=\"au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html\">AU521F 换油实操教程</a>" not in md
assert "锭子清洗加油全流程 Pillar</a>，本文只讲义务本身" not in md

# ---------- 写回（二进制） ----------
open(MD, "wb").write(md.encode("utf-8"))
open(PY, "wb").write(py.encode("utf-8"))

# ---------- 报告 ----------
print("=== 落地完成 ===")
print("[P0] md Meta Description 整行替换 / py META_DESC 常量替换；描述长度 = %d，含主词" % len(NEW_DESC))
print("[P1] 结语三连去编号、故事破题2处")
print("[P2] 锚文本多样化3处（href/slug不变）")
print("--- 复核数值（MD） ---")
print("正文主词: %d -> %d (目标22)" % (b_md["body_kw"], a_md["body_kw"]))
print("FAQ **Qn：: %d -> %d (目标6)" % (b_md["faq_n"], a_md["faq_n"]))
print("FAQ Q后空行: %d -> %d (目标0)" % (b_md["faq_blank"], a_md["faq_blank"]))
print("全文 <a href=>: %d -> %d" % (b_md["all_a"], a_md["all_a"]))
print("正文 .html 内链处数: %d -> %d" % (b_md["body_html_links"], a_md["body_html_links"]))
print("正文唯一 slug: %d -> %d" % (b_md["body_uniq_slug"], a_md["body_uniq_slug"]))
print("CRLF: md %d / py %d (须0)" % (a_md["crlf"], a_py["crlf"]))
print("描述长度(无前缀): %d" % len(NEW_DESC))
print("全部 assert 通过，已写回两个文件。")
