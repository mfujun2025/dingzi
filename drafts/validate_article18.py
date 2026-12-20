# -*- coding: utf-8 -*-
"""第18篇富版HTML发布前综合自检"""
import re, json, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "dingzi-qingxi-jiayouji-huanbao-anquan-feiyoutuishou"
h = open(os.path.join(BASE, "articles", SLUG + ".html"), encoding="utf-8").read()

print("=== HTML 自检 ===")
title = re.search(r'<title>(.*?)</title>', h).group(1)
print("title:", title)
print("title 长度:", len(title))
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
print("Article headline含主词:", "锭子清洗加油机" in art["headline"])
print("Article description含主词:", "锭子清洗加油机" in art["description"])

body = h.split('<div class="article-body">')[1].split('<h2>参考资料</h2>')[0]
vis = re.sub(r'<[^>]+>', '', body)
print("可见正文主词:", vis.count("锭子清洗加油机"))
print("表格数:", len(re.findall(r'<table class="spec-table">', h)))
print("FAQ H3:", len(re.findall(r'<h3>Q\d+：', h)))
assert len(re.findall(r'<table class="spec-table">', h)) == 4
assert len(re.findall(r'<h3>Q\d+：', h)) == 6

ext = re.findall(r'<a href="(https?://[^"]+)"[^>]*>', h)
auth = [a for a in ext if 'npc.gov.cn' in a or 'mee.gov.cn' in a]
print("正文权威外链(人大网+生态环境部):", len(auth))
for a in auth:
    print("  ", a[:90])

refs = h.split('<h2>参考资料</h2>')[1].split('</ol>')[0]
ref_links = re.findall(r'<a href="(https?://[^"]+)" target="_blank" rel="noopener noreferrer">', refs)
print("参考区 linkify 链接数:", len(ref_links))
for r in ref_links:
    print("  ", r[:80])
assert len(ref_links) == 13, "参考linkify应13条"
bare = re.findall(r'https?://[^\s<）]+', re.sub(r'<a href="https?://[^"]+" target="_blank" rel="noopener noreferrer">[^<]+</a>', '', refs))
print("参考区裸露URL(应0):", len(bare))
assert len(bare) == 0

print("mailto CTA数:", h.count('mailto:548827878@qq.com'))
print("内部文章链接(<a href=\"xxx.html\">):", len(re.findall(r'<a href="[a-z0-9\-]+\.html">', h)))
print("Markdown 链接残留:", len(re.findall(r'\[[^\]]+\]\([^)]+\)', body)))
print("ALL CHECKS DONE")
