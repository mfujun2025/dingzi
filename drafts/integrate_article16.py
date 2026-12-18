# -*- coding: utf-8 -*-
"""第16篇站点整合：sitemap / 首页 / 索引 / 产品页 / 相关回链"""
import re, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)

SLUG = "dingzi-qingxi-jiayouji-nenghao-dianfei"
DATE = "2026-12-18"
DESC = "电能/电费维度：从单锭约7W讲到吨纱电耗，辨析三种占比口径，拆油粘度/油位/清洁度与功耗的关系，给出四步测算框架，并讲清锭子清洗加油机作为维护工具的节能边界。"
CARD_T = "细纱车间电费账怎么算？从单锭约7W功耗到吨纱电耗，讲清锭子清洗加油机的节能边界与测算框架"

def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)

# 1. sitemap.xml
p = 'sitemap.xml'; s = rd(p)
newurl = "  <url>\n    <loc>https://r528.com/articles/%s.html</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n" % SLUG
assert '</urlset>' in s and SLUG not in s
s = s.replace('</urlset>', newurl + '</urlset>')
wr(p, s); print('1 sitemap ok')

# 2. index.html
p = 'index.html'; s = rd(p)
anchor = '<div class="article-grid">'
card = ('      <a class="article-card" href="articles/%s.html">\n'
        '        <div class="thumb"><svg viewBox="0 0 320 160" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="160" fill="#0a467f"/><text x="160" y="68" font-size="13" fill="#fff" text-anchor="middle" font-family="Microsoft YaHei">细纱电费 · 吨纱电耗</text><text x="160" y="96" font-size="12" fill="#cfe3f7" text-anchor="middle" font-family="Microsoft YaHei">单锭7W · 节能边界</text></svg></div>\n'
        '        <div class="body"><h3>%s</h3><div class="meta">%s</div><p>%s</p></div>\n'
        '      </a>\n') % (SLUG, CARD_T, DATE, DESC)
assert s.count(anchor) == 1 and SLUG not in s
s = s.replace(anchor, anchor + '\n' + card, 1)
wr(p, s); print('2 index ok')

# 3. articles/index.html
p = 'articles/index.html'; s = rd(p)
card2 = card.replace('href="articles/%s.html"' % SLUG, 'href="%s.html"' % SLUG)
assert s.count(anchor) == 1 and SLUG not in s
s = s.replace(anchor, anchor + '\n' + card2, 1)
wr(p, s); print('3 articles/index ok')

# 4. product.html
p = 'product.html'; s = rd(p)
needle = '推荐阅读<a href="articles/youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi.html">油污纱与布面油渍怎么防止：换油操作到质量管控闭环</a>。</p>'
add = ('推荐阅读<a href="articles/youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi.html">油污纱与布面油渍怎么防止：换油操作到质量管控闭环</a>；'
       '想算清细纱车间电费账、搞懂单锭约7W与吨纱电耗、分清锭子清洗加油机的节能边界？推荐阅读<a href="articles/%s.html">细纱车间电费账怎么算：单锭7W到吨纱电耗的节能边界与测算框架</a>。</p>') % SLUG
assert needle in s and SLUG not in s
s = s.replace(needle, add, 1)
wr(p, s); print('4 product ok')

# 5. 相关文章回链（能耗主题最相关的4篇）
rel_line = '      <li><a href="%s.html">%s</a></li>\n' % (SLUG, "细纱车间电费账：单锭约7W到吨纱电耗的节能边界与测算框架")
for f in ['dingzi-qingxi-jiayouji-jiage-chengben', 'zangyou-mosun-dingzi-shouming',
          'jijie-baoyang-dingzi-qingxi-jiayouji-quannian', 'jingzi-qinxi-jiayou-yuanli']:
    p = 'articles/%s.html' % f; s = rd(p)
    assert SLUG not in s, f
    m = re.search(r'(<h2 style="margin-top:40px">相关文章</h2>\s*<ul[^>]*>\n)', s)
    assert m, f
    s = s[:m.end()] + rel_line + s[m.end():]
    wr(p, s); print('5 related ok:', f)

print('ALL DONE')
