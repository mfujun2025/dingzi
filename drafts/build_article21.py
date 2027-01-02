# -*- coding: utf-8 -*-
"""第27篇富版HTML生成：把「纱线品种与工艺怎么定锭子清洗加油策略」长文 Markdown 终稿转为 Article + FAQPage 双 JSON-LD 富版页面
适配自 build_article20.py（<title> 不拼后缀、Article JSON-LD description 复用 META_DESC、MLA URL linkify、
FAQ JSON-LD 保留锚文本、兼容无编号参考文献自动编号）
"""
import re, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "drafts", "dingzi-qingxi-jiayouji-shaxian-pinzhong-gongyi-celue-2027-01-02.md")
DST = os.path.join(BASE, "articles", "dingzi-qingxi-jiayouji-shaxian-pinzhong-gongyi-celue.html")
TITLE = "纱线品种与工艺怎么定锭子清洗加油机保养策略？换油周期全解"
META_DESC = "纺纯棉粗支与化纤细支、高锭速时污染负荷不同。依据棉蜡、化纤油剂、纱支与锭速资料，讲清品种如何决定锭子清洗加油机的周期、油品与改纺切换，附对照表与FAQ，欢迎咨询。"
META_KW = "锭子清洗加油机,纱线品种保养,锭速换油周期,化纤油剂,棉蜡飞花,改纺切换清洗加油"
CANON = "https://r528.com/articles/dingzi-qingxi-jiayouji-shaxian-pinzhong-gongyi-celue.html"

with open(SRC, encoding="utf-8") as f:
    t = f.read()

# 切掉文末 Meta 元数据块（若撰稿人按体例附加）
t = re.split(r'\n---\nMeta Title:', t)[0]
m_ref = re.search(r'\n## [^\n]*参考文献[^\n]*\n', t)
body = t[:m_ref.start()] if m_ref else t
refs_md = t[m_ref.end():] if m_ref else ""
kw = "锭子清洗加油机"

def inline(s):
    s = re.sub(r'<a href="([^"]+)"([^>]*)>([^<]+)</a>', r'<a href="\1"\2>\3</a>', s)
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

# FAQ 提取（用于 JSON-LD）：保留 <a> 锚文本，避免内链语义在结构化数据中丢失
faq = []
for m in re.finditer(r'\*\*Q\d+：(.+?)\*\*\n(.+?)(?=\n\n|\Z)', body, re.S):
    q = m.group(1).strip()
    a = re.sub(r'<a [^>]*>([^<]+)</a>', r'\1', m.group(2))
    a = re.sub(r'<[^>]+>', '', a).strip()
    a = re.sub(r'\*\*', '', a)
    faq.append({"@type": "Question", "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}})

ld_article = {
    "@context": "https://schema.org", "@type": "Article",
    "headline": TITLE,
    "description": META_DESC,
    "datePublished": "2027-01-02", "dateModified": "2027-01-02",
    "author": {"@type": "Organization", "name": "AU521F 型锭子清洗加油机销售中心"},
    "mainEntityOfPage": CANON,
    "keywords": META_KW
}
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq}

# 提取参考文献：兼容无编号（MLA 体例）与带编号两种格式，自动按顺序编号
ref_lines = [r.strip() for r in refs_md.split("\n") if r.strip() and not r.strip().startswith(("Title:", "Meta Title:", "Meta Description:", "Meta Keywords:", "Date:", "Tags:", "Related:")) and r.strip() != "---"]
refs_html = "\n".join("<li>%s</li>" % inline(r) for r in ref_lines)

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
      <p style="margin-bottom:8px"><span class="tag">纱线品种保养</span><span class="tag">锭速分档</span><span class="tag">改纺切换</span><span class="tag">棉蜡与化纤油剂</span><span class="tag">换油周期</span><span class="tag">AU521F</span></p>

      {content}

      <h2>参考资料</h2>
      <ol>
{refs}
      </ol>
    </div>
    <nav class="article-nav">
      <a href="xinzhui-fangxiuyou-shouci-jiayou-toucan-chushihua.html">上一篇：新锭子防锈油清洗与首次加油指南｜锭子清洗加油机投产初始化手册</a>
      <a href="index.html">下一篇：返回全部资讯文章</a>
    </nav>

    <h2 style="margin-top:40px">相关文章</h2>
    <ul class="article-grid" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px">
      <li><a href="jinshaji-jingzi-qinxi-baoyang-quanliucheng.html">细纱机锭子清洗保养全流程指南（Pillar）</a></li>
      <li><a href="jingzi-jiayou-cailiao-xuanze.html">锭子加什么油：油品粘度与加油量选择</a></li>
      <li><a href="jinshaji-jingzi-qinxi-jiayou-yuanze.html">锭子清洗加油周期与操作规范</a></li>
      <li><a href="dingzi-qingxi-jiayouji-youzhi-jiance-an-zhi-huanyou-juece.html">按质换油与锭子油状态判据</a></li>
      <li><a href="jijie-baoyang-dingzi-qingxi-jiayouji-quannian.html">季节温差对保养周期的影响与全年保养日历</a></li>
      <li><a href="dingzi-qingxi-jiayouji-shengchan-jiepai-xietong.html">锭子清洗加油机排产协同与作业时间窗</a></li>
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
    <p class="copy">© 2027 AU521F 型锭子清洗加油机销售中心</p>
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
print("kw in visible body:", body_only.count(kw), "| density:", round(body_only.count(kw)/len(re.findall(r'[一-龥]', body_only))*100, 4), "%")
print("tables:", len(re.findall(r'<table class="spec-table">', html)))
print("FAQ H3:", len(re.findall(r'<h3>Q\d+：', html)))
print("bare URLs in refs (should be 0):", len(re.findall(r'https?://[^\s<）]+', re.sub(r'<a href="https?://[^"]+" target="_blank" rel="noopener noreferrer">[^<]+</a>', '', refs_html))))
