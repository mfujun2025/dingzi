# -*- coding: utf-8 -*-
"""第21篇富版HTML生成：把细纱看台定额与劳动量计量长文 Markdown 终稿转为 Article + FAQPage 双 JSON-LD 富版页面
适配自 build_article14.py，落实第21篇 SEO 审计：
- P0-1: <title> 不拼接「 - 锭子清洗加油机资讯」后缀，最终 <title> = Meta Title（52字符，50-60 区间内）
- P1-3: Article JSON-LD description 复用 META_DESC，FAQPage 节点不写 description
"""
import re, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "drafts", "dingzi-qingxi-jiayouji-kanban-dinge-laodongliang-guanli-2026-12-24.md")
DST = os.path.join(BASE, "articles", "dingzi-qingxi-jiayouji-kanban-dinge-laodongliang-guanli.html")
TITLE = "细纱看台定额怎么定？一个挡车工看几台车、锭子清洗加油机换油占多少工时、换设备后定额要不要改（2026版）"
META_DESC = "换了锭子清洗加油机，工时省下来了，看台定额却常常没动——因为省的是工时，不是人头。本文讲清四件事：看管定额在国家标准里怎么定义、细纱看台从两台半到二十台差在哪、换油作业的五段工时怎么分拆计量、以及定额该按什么程序改才不与工资和法定工时冲突；并列五个常见误判，说明为什么不能用万锭用工反推看台定额，附上可自查清单。"
META_KW = "锭子清洗加油机,看台定额,看管定额,细纱挡车工,设备定员,万锭用工,断头率,GB/T 14002-2008,GB/T 14163-2009,劳动定额,定员换算,AU521F"
CANON = "https://r528.com/articles/dingzi-qingxi-jiayouji-kanban-dinge-laodongliang-guanli.html"

with open(SRC, encoding="utf-8") as f:
    t = f.read()

# 切掉文末 Meta 元数据块（若撰稿人按体例附加）
t = re.split(r'\n---\nMeta Title:', t)[0]
body = t.split("## 参考文献")[0]
refs_md = t.split("## 参考文献")[1] if "## 参考文献" in t else ""
kw = "锭子清洗加油机"

def inline(s):
    # 先保护已有 HTML <a> 标签，避免被后续 Markdown 规则误伤
    s = re.sub(r'<a href="([^"]+)"([^>]*)>([^<]+)</a>', r'<a href="\1"\2>\3</a>', s)
    # 双保险：把遗留的 Markdown [锚文本](xxx.html) 转为可点击链接（正文内链统一为同目录相对路径）
    s = re.sub(r'\[([^\]]+)\]\(([^)]+\.html)\)', r'<a href="\2">\1</a>', s)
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

# FAQ 提取（用于 JSON-LD）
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
    "description": META_DESC,
    "datePublished": "2026-12-26", "dateModified": "2026-12-26",
    "author": {"@type": "Organization", "name": "AU521F 型锭子清洗加油机销售中心"},
    "mainEntityOfPage": CANON,
    "keywords": META_KW
}
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq}

refs_html = "\n".join("<li>%s</li>" % inline(r.strip()) for r in refs_md.split("\n") if re.match(r'^\d+\.', r.strip()))

def linkify_refs(ref_html):
    def repl(m):
        url = m.group(1).rstrip('.,;')
        return '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (url, url)
    return re.sub(r'(https?://[^\s<）]+)', repl, ref_html)

refs_html = linkify_refs(refs_html)

html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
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
      <p style="margin-bottom:8px"><span class="tag">看台定额</span><span class="tag">看管定额</span><span class="tag">劳动定额</span><span class="tag">细纱挡车工</span><span class="tag">工时计量</span><span class="tag">设备定员</span><span class="tag">万锭用工</span><span class="tag">断头率</span><span class="tag">定额修订</span><span class="tag">AU521F</span></p>

      {content}

      <h2>参考资料</h2>
      <ol>
{refs}
      </ol>
    </div>
    <nav class="article-nav">
      <a href="dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun.html">上一篇：锭子清洗加油机作业验收标准与班组培训考核怎么做？可追溯闭环（2026版）</a>
      <a href="index.html">下一篇：返回全部资讯文章</a>
    </nav>

    <h2 style="margin-top:40px">相关文章</h2>
    <ul class="article-grid" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px">
      <li><a href="jinshaji-jingzi-qinxi-baoyang-quanliucheng.html">细纱机锭子清洗保养全流程指南（Pillar）</a></li>
      <li><a href="jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi.html">长车设备配置、分区作业与节拍测算</a></li>
      <li><a href="dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu.html">换油停机窗口与产能恢复测算</a></li>
      <li><a href="dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun.html">作业验收标准与班组培训考核</a></li>
      <li><a href="jinshaji-jingzi-qinxi-jiayou-yuanze.html">清洗加油周期与班组操作规范</a></li>
      <li><a href="dingzi-qingxi-jiayouji-jiage-chengben.html">设备价格行情与投资回报测算</a></li>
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

with open(DST, "w", encoding="utf-8") as f:
    f.write(html)
print("written:", DST)
print("TITLE len:", len(TITLE), "| META_DESC len:", len(META_DESC))
print("FAQ items:", len(faq))
print("content chinese chars:", len(re.findall(r'[一-龥]', content_html)))
print("kw in full html:", html.count(kw))
body_only = re.sub(r'<[^>]+>', '', content_html)
print("kw in visible body:", body_only.count(kw))
print("tables:", len(re.findall(r'<table class=\"spec-table\">', html)))
print("FAQ H3:", len(re.findall(r'<h3>Q\d+：', html)))
print("bare URLs in refs (should be 0):", len(re.findall(r'https?://[^\s<）]+', re.sub(r'<a href="https?://[^"]+" target="_blank" rel="noopener noreferrer">[^<]+</a>', '', refs_html))))
