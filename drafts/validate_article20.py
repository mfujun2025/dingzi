# -*- coding: utf-8 -*-
"""第20篇富版HTML发布前综合自检"""
import re, json, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun"
h = open(os.path.join(BASE, "articles", SLUG + ".html"), encoding="utf-8").read()

print("=== HTML 自检 ===")
title = re.search(r'<title>(.*?)</title>', h).group(1)
print("title:", title)
canon = re.search(r'<link rel="canonical" href="([^"]+)"', h).group(1)
print("canonical:", canon)
assert canon == "https://r528.com/articles/%s.html" % SLUG

lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
faqn, art = 0, None
for ld in lds:
    d = json.loads(ld)
    if d.get("@type") == "FAQPage":
        faqn = len(d["mainEntity"])
    if d.get("@type") == "Article":
        art = d
print("JSON-LD Article:", bool(art), "| FAQPage条数:", faqn)
assert art and faqn == 6
assert art["datePublished"] == "2026-12-22" and art["dateModified"] == "2026-12-22"
print("Article headline含主词:", "锭子清洗加油机" in art["headline"])
print("Article description含主词:", "锭子清洗加油机" in art["description"])
assert "锭子清洗加油机" in art["headline"] and "锭子清洗加油机" in art["description"]
assert "主词" not in art["description"] and "关键词" not in art["description"]
assert "停机窗口" not in art["description"] and "机会成本" not in art["description"]

body = h.split('<div class="article-body">')[1].split('<h2>参考资料</h2>')[0]
vis = re.sub(r'<[^>]+>', '', body)
cjk = len(re.findall(r'[\u4e00-\u9fff]', vis))
kw = vis.count("锭子清洗加油机")
print("可见正文主词:", kw, "/ CJK", cjk, "/ 密度", round(kw / cjk * 100, 4))
assert 0.2 <= kw / cjk * 100 <= 0.3
print("表格数:", len(re.findall(r'<table class="spec-table">', h)))
print("FAQ H3:", len(re.findall(r'<h3>Q\d+：', h)))
assert len(re.findall(r'<table class="spec-table">', h)) == 4
assert len(re.findall(r'<h3>Q\d+：', h)) == 6
assert 'href="articles/index.html"' not in h

ext = re.findall(r'<a href="(https?://[^"]+)"[^>]*>', body)
auth = [a for a in ext if any(d in a for d in ('mem.gov.cn', 'ctn1986.com', 'cntac.org.cn', 'std.samr.gov.cn'))]
print("正文权威外链:", len(auth), "| 唯一域名:", len(set(re.sub(r'^https?://([^/]+).*', r'\1', a) for a in auth)))
for a in sorted(set(auth)):
    print("  ", a)
assert len(auth) >= 2 and len(set(re.sub(r'^https?://([^/]+).*', r'\1', a) for a in auth)) >= 2
for bad in ('ccta.org.cn', 'ttmn.com', 'renrendoc.com'):
    assert bad not in h

refs = h.split('<h2>参考资料</h2>')[1].split('</ol>')[0]
ref_links = re.findall(r'<a href="(https?://[^"]+)" target="_blank" rel="noopener noreferrer">', refs)
print("参考区 linkify 链接数:", len(ref_links))
bare = re.findall(r'https?://[^\s<）]+', re.sub(r'<a href="https?://[^"]+" target="_blank" rel="noopener noreferrer">[^<]+</a>', '', refs))
print("参考区裸露URL(应0):", len(bare))
assert len(ref_links) == 9 and len(bare) == 0

internal = re.findall(r'<a href="([a-z0-9\-]+\.html)"', h)
print("内部文章链接:", len(internal), "| 唯一 slug:", len(set(internal)))
assert len(set(internal)) >= 18
print("mailto CTA数:", h.count('mailto:548827878@qq.com'))
assert h.count('mailto:548827878@qq.com') >= 2
print("Markdown 链接残留:", len(re.findall(r'\[[^\]]+\]\([^)]+\)', body)))
for bad in ['下面四条判据', '| 法定或建议 |']:
    assert bad not in h
assert '下面三条判据' in h
print("ALL CHECKS PASSED")
