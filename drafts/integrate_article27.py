# -*- coding: utf-8 -*-
"""第27篇站点整合：gen_articles.py 追加条目+RICH_SLUGS、article_cards.json 卡片、
sitemap、product.html 回链、4 篇富版文章回链。幂等可重跑。"""
import re, io, os, json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "dingzi-qingxi-jiayouji-shaxian-pinzhong-gongyi-celue"
MD = os.path.join(BASE, "drafts", SLUG + "-2027-01-02.md")
URL = "https://r528.com/articles/" + SLUG + ".html"
TITLE = "纱线品种与工艺怎么定锭子清洗加油机保养策略？换油周期全解"
DESC = "纺纯棉粗支与化纤细支、高锭速时污染负荷不同。依据棉蜡、化纤油剂、纱支与锭速资料，讲清品种如何决定锭子清洗加油机的周期、油品与改纺切换，附对照表与FAQ，欢迎咨询。"
DATE = "2027-01-02"
LINK_TEXT = "纱线品种与工艺怎么定锭子清洗加油机保养策略：纤维、纱支、锭速与改纺切换"

def rd(p):
    return io.open(p, encoding="utf-8", newline="").read()

def wr(p, s, nl=""):
    io.open(p, "w", encoding="utf-8", newline=nl).write(s)

done = []

# ---------- 1. gen_articles.py ----------
gp = os.path.join(BASE, "drafts", "gen_articles.py")
g = rd(gp)
if SLUG in g:
    print("skip gen_articles.py: already contains", SLUG)
else:
    old = 'RICH_SLUGS = {"'
    assert g.count(old) == 1
    g = g.replace(old, 'RICH_SLUGS = {"%s", ' % SLUG)
    t = rd(MD)
    mref = re.search(r'\n## [^\n]*参考文献[^\n]*\n', t)
    refs_md = t[mref.end():] if mref else ""
    ref_items = [r.strip().lstrip("*- ").strip() for r in refs_md.split("\n")
                 if r.strip() and "http" in r and not r.strip().startswith(("Title:", "Meta Title:", "Meta Description:", "Meta Keywords:", "Date:", "Tags:", "Related:"))]
    assert len(ref_items) >= 5, len(ref_items)
    h2s = [l[3:].strip() for l in t.split("\n") if l.startswith("## ") and "FAQ" not in l and "参考文献" not in l]
    faq_h2 = [l[3:].strip() for l in t.split("\n") if l.startswith("## ") and "FAQ" in l]
    h2_all = h2s + faq_h2
    refs_py = ",\n".join('            %s' % json.dumps(r, ensure_ascii=False) for r in ref_items)
    h2_py = ", ".join(json.dumps(h, ensure_ascii=False) for h in h2_all)
    entry = '''    {
        "slug": %s,
        "title": %s,
        "desc": %s,
        "h2": [%s],
        "body": "见 drafts/%s-2027-01-02.md",
        "refs": [%s]
    },
]
''' % (json.dumps(SLUG, ensure_ascii=False), json.dumps(TITLE, ensure_ascii=False),
       json.dumps(DESC, ensure_ascii=False), h2_py, SLUG, refs_py)
    anchor = "\n]\n\ndef article_html"
    assert g.count(anchor) == 1
    g = g.replace(anchor, "\n" + entry + "\ndef article_html")
    wr(gp, g)
    done.append("gen_articles.py updated (+%d refs, %d h2)" % (len(ref_items), len(h2_all)))

# ---------- 2. article_cards.json（分页卡片源，最前插入） ----------
cp = os.path.join(BASE, "drafts", "article_cards.json")
cards = json.load(io.open(cp, encoding="utf-8"))
if any(SLUG in c for c in cards):
    print("skip article_cards.json: exists")
else:
    svg = ('<div class="thumb"><svg viewBox="0 0 320 160" xmlns="http://www.w3.org/2000/svg">'
           '<rect width="320" height="160" fill="#0a467f"/>'
           '<text x="160" y="64" font-size="13" fill="#fff" text-anchor="middle" font-family="Microsoft YaHei">纱线品种 · 工艺参数</text>'
           '<text x="160" y="94" font-size="12" fill="#cfe3f7" text-anchor="middle" font-family="Microsoft YaHei">锭速分档 · 棉蜡油剂 · 改纺切换</text>'
           '</svg></div>')
    card = ('<a class="article-card" href="%s.html">\n'
            '        %s\n'
            '        <div class="body"><h3>%s</h3><div class="meta">%s</div><p>%s</p></div>\n'
            '        </a>') % (SLUG, svg, TITLE, DATE, DESC)
    cards.insert(0, card)
    wr(cp, json.dumps(cards, ensure_ascii=False, indent=1) + "\n", nl="\r\n")
    done.append("article_cards.json prepended (total %d)" % len(cards))

# ---------- 3. sitemap.xml ----------
sp = os.path.join(BASE, "sitemap.xml")
s = rd(sp)
if SLUG in s:
    print("skip sitemap: exists")
else:
    block = '''  <url>
    <loc>%s</loc>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
''' % URL
    idx = s.rfind("</urlset>")
    s = s[:idx] + block + s[idx:]
    wr(sp, s)
    done.append("sitemap.xml +1 url (total %d)" % s.count("<loc>"))

# ---------- 4. product.html 回链（footer 推荐段末尾） ----------
pp = os.path.join(BASE, "product.html")
s = rd(pp)
if SLUG in s:
    print("skip product.html: exists")
else:
    anchor = '推荐阅读<a href="articles/xinzhui-fangxiuyou-shouci-jiayou-toucan-chushihua.html">新锭子防锈油清洗与首次加油指南：磨合期管理与投产初始化清单</a>'
    assert s.count(anchor) == 1
    add = '；纺不同纱线品种、改纺换支时锭子保养怎么调？推荐阅读<a href="articles/%s.html">%s</a>' % (SLUG, LINK_TEXT)
    s = s.replace(anchor, anchor + add)
    wr(pp, s)
    done.append("product.html backlink added")

# ---------- 5. 富版文章回链（4 篇主题最相关） ----------
rich_targets = [
    "jinshaji-jingzi-qinxi-baoyang-quanliucheng",       # Pillar
    "jinshaji-jingzi-qinxi-jiayou-yuanze",              # 周期规范
    "dingzi-qingxi-jiayouji-youzhi-jiance-an-zhi-huanyou-juece",  # 按质换油
    "dingzi-qingxi-jiayouji-shengchan-jiepai-xietong",  # 排产协同
]
li = '      <li><a href="%s.html">%s</a></li>\n' % (SLUG, LINK_TEXT)
for slug in rich_targets:
    fp = os.path.join(BASE, "articles", slug + ".html")
    s = rd(fp)
    if SLUG in s:
        print("skip", slug, "already linked")
        continue
    m = re.search(r'相关文章</h2>\s*\n\s*<ul[^>]*>', s)
    assert m, slug
    ul_start = m.end()
    ul_end = s.find("</ul>", ul_start)
    assert ul_end > 0
    s = s[:ul_end] + li + s[ul_end:]
    wr(fp, s)
    done.append("backlink in " + slug)

print("DONE:")
for d in done:
    print(" -", d)
