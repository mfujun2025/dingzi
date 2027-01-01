# -*- coding: utf-8 -*-
"""把第三篇 Markdown 终稿转为站点 HTML（Article + FAQPage JSON-LD）"""
import re, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "drafts", "au521f-jiage-chengben-2026-11-29.md")
DST = os.path.join(BASE, "articles", "dingzi-qingxi-jiayouji-jiage-chengben.html")

TITLE = "锭子清洗加油机多少钱一台？2026 价格行情、成本构成与投资回报全测算"
META_DESC = "锭子清洗加油机多少钱一台？本文梳理2026年主流价格区间（2000-8000元），拆解电源、油泵、油箱、锭型等6大价格影响因素，并测算省油、省人工、延长锭子寿命带来的投资回报，帮你算清成本账。"
META_KW = "锭子清洗加油机,锭子清洗加油机价格,多少钱一台, AU521F报价,锭子清洗加油机成本,投资回报"
CANON = "https://r528.com/articles/dingzi-qingxi-jiayouji-jiage-chengben.html"

text = open(SRC, encoding="utf-8").read()
body = text.split("## 参考资料")[0]
refs_md = text.split("## 参考资料")[1].split("Meta Title:")[0]

# --- 关键词自然增强：仅在明确指代处替换，避免堆砌 ---
# 优先替换段落中"设备"的若干出现（每处语义仍自然）
kw = "锭子清洗加油机"
lines = body.split("\n")
replaced = 0
out = []
for line in lines:
    if line.startswith("#") or line.startswith(">") or line.strip() in ("---", ""):
        out.append(line)
        continue
    # 每段最多替换 1 次"设备/这台设备/这台机器"，保持自然
    # 跳过含公司名/机构名的行，避免误伤专有名词
    if re.search(r"(有限公司|供应页|公司|纺织机械厂|二纺机)", line):
        out.append(line); continue
    m = re.search(r"(这台设备|这台机器|设备|机器)", line)
    if m and replaced < 34 and kw not in line[:m.start()]:
        rep = kw if m.group() in ("设备", "机器") else ("这台" + kw)
        line = line[:m.start()] + rep + line[m.end():]
        replaced += 1
    out.append(line)
body = "\n".join(out)

# --- Markdown -> HTML ---
def inline(s):
    s = re.sub(r'<a href="([^"]+)"([^>]*)>([^<]+)</a>', r'<a href="\1"\2>\3</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'「(.+?)」', r'“\1”', s)
    return s

def is_table_sep(line):
    return bool(re.match(r'^\s*\|[\s:\-|]+\|\s*$', line))

html_parts = []
i = 0
lines = body.split("\n")
while i < len(lines):
    line = lines[i].rstrip()
    if not line.strip():
        i += 1; continue
    if line.strip() == "---":
        i += 1; continue
    if line.startswith("# "):
        i += 1; continue  # H1 在 page-head 单独输出
    if line.startswith("## "):
        html_parts.append("<h2>%s</h2>" % inline(line[3:].strip())); i += 1; continue
    if line.startswith("### "):
        html_parts.append("<h3>%s</h3>" % inline(line[4:].strip())); i += 1; continue
    if line.startswith("> "):
        # 价格速览引用块：整块一起解析
        items = []
        while i < len(lines) and lines[i].startswith("> "):
            items.append(lines[i][2:].strip()); i += 1
        html_parts.append("<blockquote>")
        for it in items:
            if it.startswith("- "):
                continue
            html_parts.append("<p>%s</p>" % inline(it))
        lst = [x[2:].strip() for x in items if x.startswith("- ")]
        if lst:
            html_parts.append("<ul>" + "".join("<li>%s</li>" % inline(x) for x in lst) + "</ul>")
        html_parts.append("</blockquote>")
        continue
    if line.lstrip().startswith("|") and i+1 < len(lines) and is_table_sep(lines[i+1]):
        rows = []
        while i < len(lines) and lines[i].lstrip().startswith("|"):
            if not is_table_sep(lines[i]):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
            i += 1
        if rows:
            tbl = '<div class="table-wrap"><table class="spec-table">'
            tbl += "<tr>" + "".join("<th>%s</th>" % inline(c) for c in rows[0]) + "</tr>"
            for r in rows[1:]:
                tbl += "<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>"
            tbl += "</table></div>"
            html_parts.append(tbl)
        continue
    # 普通段落（可能跨多行）
    para = [line.strip()]
    i += 1
    while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", ">", "|", "---")):
        para.append(lines[i].strip()); i += 1
    joined = "".join(para)
    # FAQ 问答对改为 h3 + p 结构（对齐上一篇，利于精选摘要）
    fm = re.match(r'^\*\*(Q\d+：.+?)\*\*(.+)$', joined)
    if fm:
        html_parts.append("<h3>%s</h3>" % inline(fm.group(1)))
        html_parts.append("<p>%s</p>" % inline(fm.group(2).strip()))
    else:
        html_parts.append("<p>%s</p>" % inline(joined))

content_html = "\n      ".join(html_parts)

# --- FAQ 提取（用于 JSON-LD） ---
faq = []
for m in re.finditer(r'\*\*Q\d+：(.+?)\*\*\n(.+?)(?=\n\n|\Z)', body, re.S):
    q = m.group(1).strip()
    a = re.sub(r'<[^>]+>', '', m.group(2)).strip()
    a = re.sub(r'\*\*', '', a)
    faq.append({"@type": "Question", "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}})

ld_article = {
    "@context": "https://schema.org", "@type": "Article",
    "headline": TITLE,
    "description": "锭子清洗加油机价格行情、六大差价因素、五项使用成本与投资回报测算，附常见问题解答。",
    "datePublished": "2026-11-30", "dateModified": "2026-11-30",
    "author": {"@type": "Organization", "name": "AU521F 型锭子清洗加油机销售中心"},
    "mainEntityOfPage": CANON,
    "keywords": "锭子清洗加油机,锭子清洗加油机价格,AU521F报价,投资回报"
}
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq}

refs_html = "\n".join("<li>%s</li>" % inline(r.strip()) for r in refs_md.split("\n") if r.strip().startswith(("1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9.", "10.", "11.", "- ")))

html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} - 锭子清洗加油机资讯</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{kw}">
<link rel="canonical" href="{canon}">
<script type="application/ld+json">
{lda}
</script>
<script type="application/ld+json">
{ldf}
</script>
<link rel="stylesheet" href="../css/style.css">
<script>
var _hmt = _hmt || [];
(function() {{
var hm = document.createElement("script");
hm.src = "https://hm.baidu.com/hm.js?6b3c9260e3ff56fe37dddcbaed48aafe";
var s = document.getElementsByTagName("script")[0];
s.parentNode.insertBefore(hm, s);
}})();
</script>
</head>
<body>

<header class="site-header">
  <div class="container">
    <a class="logo" href="../index.html">锭子清洗加油机 <small>AU521F 专业销售</small></a>
    <nav class="nav">
      <a href="../index.html">首页</a>
      <a href="../product.html">产品详情</a>
      <a href="../application.html">应用领域</a>
      <a href="index.html">资讯文章</a>
      <a href="../contact.html">联系我们</a>
    </nav>
  </div>
</header>

<div class="page-head">
  <div class="container">
    <h1>{title}</h1>
    <p>锭子清洗加油机使用、维护与采购实用知识</p>
  </div>
</div>

<section class="section">
  <div class="container">
    <div class="article-body">
      <p style="margin-bottom:8px"><span class="tag">锭子清洗加油机价格</span><span class="tag">AU521F</span><span class="tag">成本测算</span><span class="tag">投资回报</span></p>

      {content}

      <h2>参考资料</h2>
      <ol>
{refs}
      </ol>
    </div>

    <nav class="article-nav">
      <a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">上一篇：AU521F 锭子清洗加油机使用方法完整实操教程</a>
      <a href="jingzi-jiayouji-gouji-zhinan.html">下一篇：如何选购锭子清洗加油机？车间采购选型指南</a>
    </nav>

    <h2 style="margin-top:40px">相关文章</h2>
    <ul class="article-grid" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px">
      <li><a href="jingzi-jiayouji-gouji-zhinan.html">如何选购锭子清洗加油机？车间采购选型指南</a></li>
      <li><a href="au521f-jingzi-qinxi-jiayouji.html">AU521F 型锭子清洗加油机产品介绍与选型指南</a></li>
      <li><a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">AU521F 锭子清洗加油机使用方法完整实操教程</a></li>
      <li><a href="jinshaji-jingzi-qinxi-baoyang-quanliucheng.html">细纱机锭子清洗保养全流程指南</a></li>
      <li><a href="jingzi-qinxi-jiayou-yuanli.html">锭子清洗加油机的工作原理与清洗流程</a></li>
      <li><a href="jingzi-jiayou-cailiao-xuanze.html">锭子清洗加油机用什么油？润滑油选择与加注要点</a></li>
    </ul>

    <p style="margin-top:30px"><a class="btn" href="../product.html">查看 AU521F 型锭子清洗加油机产品详情 →</a> <a class="btn ghost" href="../contact.html" style="margin-left:10px">咨询订购</a></p>
  </div>
</section>

<footer class="site-footer">
  <div class="container">
    <div class="ft-cols">
      <div><h4>产品中心</h4><p>AU521F 型锭子清洗加油机，纺织厂锭子清洗、定量加油的专业辅助设备。</p></div>
      <div><h4>快速导航</h4><p><a href="../index.html">首页</a><br><a href="../product.html">产品详情</a><br><a href="../application.html">应用领域</a><br><a href="index.html">资讯文章</a><br><a href="../contact.html">联系我们</a></p></div>
      <div><h4>联系方式</h4><p><a href="mailto:548827878@qq.com">548827878@qq.com</a><br>全国范围供货，支持定制特殊锭子尺寸</p></div>
    </div>
    <p class="copy">© 2026 AU521F 型锭子清洗加油机销售中心</p>
  </div>
</footer>

</body>
</html>
""".format(title=TITLE, desc=META_DESC, kw=META_KW, canon=CANON,
           lda=json.dumps(ld_article, ensure_ascii=False, indent=2),
           ldf=json.dumps(ld_faq, ensure_ascii=False, indent=2),
           content=content_html, refs=refs_html)

open(DST, "w", encoding="utf-8").write(html)
print("written:", DST)
print("keyword replacements:", replaced)
print("FAQ items:", len(faq))
print("content chars:", len(re.findall(r'[一-龥]', content_html)))
print("keyword in body:", content_html.count(kw))
