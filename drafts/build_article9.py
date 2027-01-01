# -*- coding: utf-8 -*-
"""把第九份（第15篇上线）Markdown 终稿转为站点 HTML（Article + FAQPage JSON-LD）"""
import re, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "drafts", "youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi-2026-12-17.md")
DST = os.path.join(BASE, "articles", "youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi.html")

TITLE = "油污纱与布面油渍怎么防止？从锭子清洗加油机换油操作追溯到成纱质量管控闭环全解（2026版·含FAQ）"
META_DESC = "布面油渍、油污纱反复出现，问题可能出在换油那一步。本文从成纱质量客诉倒推，结合中国纺织报、纺机网公开资料，用分级表拆解锭子甩油、渗油、飞油雾三类污染源，给出换油前中后的防油污纱规范动作与检出追溯闭环，并回答个别锭位怎么查、换油后多久复产等常见问题，供细纱车间设备与质量管理人员对照锭子清洗加油机操作时参考。"
META_KW = "锭子清洗加油机,油污纱,布面油渍,防止油污纱,换油飞油,锭子甩油,锭子渗油,飞油雾,油污纱检出,油污纱追溯,AU521F"
CANON = "https://r528.com/articles/youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi.html"

text = open(SRC, encoding="utf-8").read()
body = text.split("## 参考文献")[0]
refs_md = text.split("## 参考文献")[1]
kw = "锭子清洗加油机"

# --- 关键词自然增强已停用：草稿正文由撰稿人自然覆盖主词至 0.2%-0.3% ---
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
    "description": "从成纱质量客诉倒推油污纱根因：用污染源分级表拆解锭子渗油、甩油、飞油雾三类机制，讲清换油操作本身如何制造油污纱，给出换油后钢领板升位、两侧遮挡、空车揩清的规范动作链，以及检出—隔离—追源—整改闭环，并回答个别锭位怎么查、换油后多久复产等常见问题。",
    "datePublished": "2026-12-17", "dateModified": "2026-12-17",
    "author": {"@type": "Organization", "name": "AU521F 型锭子清洗加油机销售中心"},
    "mainEntityOfPage": CANON,
    "keywords": "锭子清洗加油机,油污纱,布面油渍,防止油污纱,换油飞油,锭子甩油,锭子渗油,飞油雾,油污纱检出,油污纱追溯,AU521F"
}
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq}

refs_html = "\n".join("<li>%s</li>" % inline(r.strip()) for r in refs_md.split("\n") if re.match(r'^\d+\.', r.strip()))

# MLA 条目中的 URL 渲染为可点击外链（修复纯文本缺陷，权重传递+用户点击）
def linkify_refs(ref_html):
    def repl(m):
        url = m.group(1).rstrip('.,;')  # 去掉 MLA 句末标点，避免 href 变成 404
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
      <p style="margin-bottom:8px"><span class="tag">油污纱</span><span class="tag">布面油渍</span><span class="tag">防止油污纱</span><span class="tag">换油飞油</span><span class="tag">质量管控</span><span class="tag">检出追溯</span><span class="tag">AU521F</span></p>

      {content}

      <h2>参考资料</h2>
      <ol>
{refs}
      </ol>
    </div>
    <nav class="article-nav">
      <a href="chaoshengbo-jixie-qingxi-jishu-luxian-duibi.html">上一篇：超声波清洗 vs 机械清洗：锭子清洗两条技术路线的原理、适用场景与选型对比全解</a>
      <a href="jinshaji-jingzi-qinxi-baoyang-quanliucheng.html">下一篇：细纱机锭子清洗保养全流程指南</a>
    </nav>

    <h2 style="margin-top:40px">相关文章</h2>
    <ul class="article-grid" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px">
      <li><a href="jinshaji-jingzi-qinxi-baoyang-quanliucheng.html">细纱机锭子清洗保养全流程指南</a></li>
      <li><a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">AU521F 锭子清洗加油机使用方法完整实操教程</a></li>
      <li><a href="zangyou-mosun-dingzi-shouming.html">脏油磨损快 2–4 倍：锭子寿命真相与对策</a></li>
      <li><a href="jingzi-qinxi-weihu-baoyang.html">锭子清洗加油机的维护保养与常见故障处理</a></li>
      <li><a href="jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi.html">集体落纱长车人员排班、分区作业与节拍测算全方案</a></li>
      <li><a href="jingzi-qinxi-jiayou-yuanli.html">锭子清洗加油机的工作原理与清洗流程</a></li>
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
