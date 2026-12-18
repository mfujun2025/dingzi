# -*- coding: utf-8 -*-
"""第16篇三方联审P0/P1/P2批量修复（主理人执行，精确断言防误改）"""
import re, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(BASE, "drafts", "dingzi-qingxi-jiayouji-nenghao-dianfei-2026-12-18.md")
t = open(P, encoding="utf-8").read()
orig = t

# P0-1: 删除 6 个 FAQ 的 ### 9.x 标题行（保留 **Qn：** 与答案）
before = len(re.findall(r'^### 9\.\d', t, re.M))
t = re.sub(r'^### 9\.\d[^\n]*\n', '', t, flags=re.M)
assert len(re.findall(r'^### 9\.\d', t, re.M)) == 0, "FAQ ###9.x 未删净"
assert len(re.findall(r'\*\*Q\d+：', t)) == 6, "**Qn：** 数量异常"
print("P0-1 FAQ ###9.x:", before, "-> 0; **Qn:**=6 OK")

# P0-2: 参考文献 8 条补协议头（前7条 https，F9 ccpittex 保留 http 因 https 实测不可达）
ref_start = t.index("## 参考文献")
head, refs = t[:ref_start], t[ref_start:]
fixes = [
    ("ctn1986.com/index.php", "https://ctn1986.com/index.php"),
    ("m.10jqka.com.cn/20260506", "https://m.10jqka.com.cn/20260506"),
    ("cpfd.cnki.com.cn/Article", "https://cpfd.cnki.com.cn/Article"),
    ("dhdz.cbpt.cnki.net/portal", "https://dhdz.cbpt.cnki.net/portal"),
    ("bgpetrochem.com/zh/products", "https://bgpetrochem.com/zh/products"),
    ("www.tex.org.cn/school", "https://www.tex.org.cn/school"),
    ("baike.baidu.com/item", "https://baike.baidu.com/item"),
]
for old, new in fixes:
    assert old in refs and ("https://" + old) not in refs, "参考URL替换异常: " + old
    refs = refs.replace(old, new, 1)
# F9 保持 http（确认未在 fixes 中被误改）
assert "http://ccpittex-inter.com.cn/" in refs or "ccpittex-inter.com.cn/fzzx" in refs
if "ccpittex-inter.com.cn/fzzx" in refs and "http" not in refs.split("ccpittex-inter.com.cn/fzzx")[0][-12:]:
    refs = refs.replace("ccpittex-inter.com.cn/fzzx", "http://ccpittex-inter.com.cn/fzzx", 1)
# 百科条目中文句号改为英文句点，避免 linkify 吞入 href
refs = refs.replace("%E7%BA%B1%E9%94%AD。", "%E7%BA%B1%E9%94%AD.")
t = head + refs
n_proto = len(re.findall(r'https?://', t.split("## 参考文献")[1].split("---")[0]))
assert n_proto == 8, "参考协议头数量 != 8, 实为 %d" % n_proto
print("P0-2 参考协议头:", n_proto, "OK; 百科中文句号已改英文点")

# P0-3: 正文 26 条 Markdown 内链 -> HTML <a href>（只处理正文，不碰参考）
body_end = t.index("## 参考文献")
body, tail = t[:body_end], t[body_end:]
before_md = len(re.findall(r'\[([^\]]+)\]\(([^)]+\.html)\)', body))
body = re.sub(r'\[([^\]]+)\]\(([^)]+\.html)\)', r'<a href="\2">\1</a>', body)
assert len(re.findall(r'\[([^\]]+)\]\(([^)]+\.html)\)', body)) == 0, "Markdown内链未清净"
n_html = len(re.findall(r'<a href="[^"]+\.html">[^<]+</a>', body))
t = body + tail
print("P0-3 Markdown内链:", before_md, "-> 0; HTML内链:", n_html, "OK")

# P1-1: 表格按出现顺序重编号（表3边界<->表2测算 互换）
assert "**表 3：锭子清洗加油机节能边界对照表**" in t
assert '**表 2："单锭→吨纱电耗"四步测算框架表**' in t
t = t.replace("**表 3：锭子清洗加油机节能边界对照表**", "**表 2：锭子清洗加油机节能边界对照表**", 1)
t = t.replace('**表 2："单锭→吨纱电耗"四步测算框架表**', '**表 3："单锭→吨纱电耗"四步测算框架表**', 1)
# FAQ 中对表号的引用同步
n_tabref = t.count("与表3")
t = t.replace("与表3", "与表2")
print("P1-1 表格重编号 OK; FAQ表号引用同步:", n_tabref, "处")

# P1-2: H2 七 融入主词
old_h2 = "## 七、从单锭到吨纱：一套可复用的测算框架（非精确值）"
new_h2 = "## 七、从单锭到吨纱：锭子清洗加油机场景下的可复用测算框架（非精确值）"
assert old_h2 in t
t = t.replace(old_h2, new_h2, 1)
print("P1-2 H2七主词覆盖 OK")

# P2 文风微调
p2 = [
    ("整机单锭功率就该是 7÷0.3≈23W。", "有人就反推出整机单锭功率。"),
    ("本文先拆开被混用的占比口径，讲清 7W 的含义，分清“与油有关”和“与清洗加油机无关”的因素，给出四步测算框架，最后用边界表、角色记录表和六问 FAQ 收口。",
     "这篇就回答四个问题：锭子占多少电、7W 怎么读、油影响哪一段、维护工具能碰什么。"),
    ("用我们的设备能省电", "用这类设备能省电"),
    ("加油过量或换油后处理不当还可能引发飞油", "加油过量还可能引发飞油"),
]
for old, new in p2:
    if old in t:
        t = t.replace(old, new, 1)
        print("P2 已改:", old[:24])
    else:
        print("P2 未命中(可忽略):", old[:24])

# 文末 Meta 块的 Word Count 同步（主词+1后字数略变，重算写入）
meta_m = re.search(r'(Word Count: )(\d+)', t)
if meta_m:
    wc_body = t.split("## 参考文献")[0]
    cjk = len(re.findall(r'[一-龥]', wc_body))
    t = t[:meta_m.start(2)] + str(cjk) + t[meta_m.end(2):]
    print("Meta Word Count 更新为:", cjk)

assert t != orig, "文件未发生任何改动"
open(P, "w", encoding="utf-8").write(t)
print("WRITTEN", P)
