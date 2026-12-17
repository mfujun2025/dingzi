# -*- coding: utf-8 -*-
"""第15篇站点整合：sitemap / 首页 / 索引 / 产品页 / 相关回链"""
import re, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)

SLUG = "youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi"
DESC = "质量视角：从布面油渍客诉倒推，拆油污纱三特点、渗油/甩油/飞油雾三类机制、换油后规范动作与检出追溯闭环，附四张对照表。"
CARD_T = "油污纱与布面油渍怎么防止？从锭子清洗加油机换油追溯到成纱质量闭环"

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
        '        <div class="thumb"><svg viewBox="0 0 320 160" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="160" fill="#0a467f"/><text x="160" y="68" font-size="13" fill="#fff" text-anchor="middle" font-family="Microsoft YaHei">油污纱 · 成纱质量</text><text x="160" y="96" font-size="12" fill="#cfe3f7" text-anchor="middle" font-family="Microsoft YaHei">污染溯源 · 换油闭环</text></svg></div>\n'
        '        <div class="body"><h3>%s</h3><div class="meta">2026-12-17</div><p>%s</p></div>\n'
        '      </a>\n') % (SLUG, CARD_T, DESC)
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
needle = '推荐阅读<a href="articles/chaoshengbo-jixie-qingxi-jishu-luxian-duibi.html">超声波清洗 vs 机械清洗：两条技术路线的原理与选型对比</a>。</p>'
add = ('推荐阅读<a href="articles/chaoshengbo-jixie-qingxi-jishu-luxian-duibi.html">超声波清洗 vs 机械清洗：两条技术路线的原理与选型对比</a>；'
       '遇到布面油渍、油污纱反复出现，想从换油操作追溯到成纱质量管控闭环？推荐阅读<a href="articles/%s.html">油污纱与布面油渍怎么防止：换油操作到质量管控闭环</a>。</p>') % SLUG
assert needle in s and SLUG not in s
s = s.replace(needle, add, 1)
wr(p, s); print('4 product ok')

# 5. 相关文章回链
rel_line = '      <li><a href="%s.html">%s</a></li>\n' % (SLUG, "油污纱与布面油渍怎么防止：从换油操作倒推的质量管控闭环")
for f in ['jinshaji-jingzi-qinxi-baoyang-quanliucheng', 'dingzi-qingxi-jiayouji-jiage-chengben',
          'dingzi-qingxi-jiayouji-leixing-duibi', 'jingzi-qinxi-jiayou-yuanli']:
    p = 'articles/%s.html' % f; s = rd(p)
    assert SLUG not in s, f
    m = re.search(r'(<h2 style="margin-top:40px">相关文章</h2>\s*<ul[^>]*>\n)', s)
    assert m, f
    s = s[:m.end()] + rel_line + s[m.end():]
    wr(p, s); print('5 related ok:', f)

print('ALL DONE')
