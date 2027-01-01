# -*- coding: utf-8 -*-
"""把第六篇（第12篇上线）Markdown 终稿转为站点 HTML（Article + FAQPage JSON-LD）"""
import re, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "drafts", "jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi-2026-12-14.md")
DST = os.path.join(BASE, "articles", "jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi.html")

TITLE = "集体落纱长车车间锭子清洗加油机怎么配？1008/1200 锭人员排班、分区作业与节拍测算全方案"
META_DESC = "集体落纱长车锭数多、机身长，锭子清洗加油机到底配几台、怎么分区、节拍怎么算？本文依据中国棉纺织行业协会、中国纱线网与《纺织器材》公开数据，逐项拆解1008/1200锭长车的人员配置、平揩车职能合一分工、保养周期衔接与交接验收清单，附四张对照表和可直接套用的设备数量测算框架，供设备主管排班参考（2026版）。"
META_KW = "锭子清洗加油机,集体落纱长车,细纱长车,1008锭长车,1200锭长车,平揩车,锭子保养,AU521F,节拍测算,分区管理"
CANON = "https://r528.com/articles/jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi.html"

text = open(SRC, encoding="utf-8").read()
body = text.split("## 参考文献")[0]
refs_md = text.split("## 参考文献")[1]
kw = "锭子清洗加油机"

# --- 关键词自然增强已停用：草稿正文已含 23 次自然表述（密度约 0.22%），
# 再自动替换会推高密度且生硬，故跳过 ---
lines = body.split("\n")
out = []
for line in lines:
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
    para = [line.strip()]
    i += 1
    while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", ">", "|", "---")):
        para.append(lines[i].strip()); i += 1
    joined = "".join(para)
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
    "description": "集体落纱长车车间的锭子清洗加油机配置全方案：人员编制、平揩合一分工、保养周期衔接、设备台数测算、分区排班与交接验收，依据行业协会与行业媒体公开数据。",
    "datePublished": "2026-12-14", "dateModified": "2026-12-14",
    "author": {"@type": "Organization", "name": "AU521F 型锭子清洗加油机销售中心"},
    "mainEntityOfPage": CANON,
    "keywords": "锭子清洗加油机,集体落纱长车,1008锭,1200锭,平揩车,分区管理,节拍测算,AU521F"
}
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq}

refs_html = "\n".join("<li>%s</li>" % inline(r.strip()) for r in refs_md.split("\n") if re.match(r'^\d+\.', r.strip()))

# MLA 条目中的 URL 渲染为可点击外链（修复纯文本缺陷，权重传递+用户点击）
def linkify_refs(ref_html):
    def repl(m):
        url = m.group(1)
        return '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (url, url)
    return re.sub(r'(https?://[^\s<）]+)', repl, ref_html)

refs_html = linkify_refs(refs_html)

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
      <p style="margin-bottom:8px"><span class="tag">集体落纱长车</span><span class="tag">1008锭</span><span class="tag">1200锭</span><span class="tag">平揩车分工</span><span class="tag">分区管理</span><span class="tag">节拍测算</span></p>

      {content}

      <h2>参考资料</h2>
      <ol>
{refs}
      </ol>
    </div>

    <nav class="article-nav">
      <a href="zangyou-mosun-dingzi-shouming.html">上一篇：锭子清洗加油机：脏油磨损快 2–4 倍，锭子寿命真相与对策</a>
      <a href="jinshaji-jingzi-qinxi-baoyang-quanliucheng.html">下一篇：细纱机锭子清洗保养全流程指南</a>
    </nav>

    <h2 style="margin-top:40px">相关文章</h2>
    <ul class="article-grid" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px">
      <li><a href="jinshaji-jingzi-qinxi-baoyang-quanliucheng.html">细纱机锭子清洗保养全流程指南</a></li>
      <li><a href="dingzi-qingxi-jiayouji-jiage-chengben.html">锭子清洗加油机多少钱一台？价格与投资回报全测算</a></li>
      <li><a href="dingzi-qingxi-jiayouji-leixing-duibi.html">三类机型对比与选型</a></li>
      <li><a href="jingzi-qinxi-jiayou-yuanli.html">锭子清洗加油机的工作原理与清洗流程</a></li>
      <li><a href="zangyou-mosun-dingzi-shouming.html">脏油磨损快 2–4 倍：锭子寿命真相与对策</a></li>
      <li><a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">AU521F 锭子清洗加油机使用方法完整实操教程</a></li>
    </ul>

    <p style="margin-top:30px"><a class="btn" href="../product.html">查看 AU521F 型锭子清洗加油机产品详情 →</a> <a class="btn ghost" href="mailto:548827878@qq.com" style="margin-left:10px">咨询订购（548827878@qq.com）</a></p>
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
print("FAQ items:", len(faq))
print("content chinese chars:", len(re.findall(r'[一-龥]', content_html)))
print("kw in full html:", html.count(kw))
body_only = re.sub(r'<[^>]+>', '', content_html)
print("kw in visible body:", body_only.count(kw))
