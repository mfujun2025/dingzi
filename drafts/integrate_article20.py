# -*- coding: utf-8 -*-
"""第20篇站点整合：sitemap / 首页 / 索引 / 产品页 / 富版文章相关回链（CRLF 保真、幂等）"""
import re, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)

SLUG = "dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun"
DATE = "2026-12-22"
DESC = "质量判定与能力认证维度：给出油位、回油、力矩可复测判据，分层抽检与判定权分离、不良锭标识返工闭环，以及班组培训考核矩阵与法定培训档案字段。"
CARD_T = "锭子清洗加油机作业验收标准与班组培训考核怎么做？从“做完了”到“做得合格”的可追溯闭环"
REL_T = "作业验收标准与班组培训考核：可复测判据、判定权分离与双档案追溯"


def crlf(s):
    return s.replace('\r\n', '\n').replace('\n', '\r\n')


def rd(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()


def wr(p, s):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)


# 1. sitemap.xml
p = 'sitemap.xml'
s = rd(p)
newurl = crlf("  <url>\n    <loc>https://r528.com/articles/%s.html</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n" % SLUG)
assert '</urlset>' in s
if SLUG not in s:
    s = s.replace('</urlset>', newurl + '</urlset>')
    wr(p, s)
    print('1 sitemap ok')
else:
    print('1 sitemap skip (already)')

# 2. index.html
p = 'index.html'
s = rd(p)
anchor = '<div class="article-grid">'
card = crlf(('      <a class="article-card" href="articles/%s.html">\n'
             '        <div class="thumb"><svg viewBox="0 0 320 160" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="160" fill="#0a467f"/><text x="160" y="64" font-size="13" fill="#fff" text-anchor="middle" font-family="Microsoft YaHei">验收标准 · 班组考核</text><text x="160" y="94" font-size="12" fill="#cfe3f7" text-anchor="middle" font-family="Microsoft YaHei">可复测判据 · 判定权 · 培训档案</text></svg></div>\n'
             '        <div class="body"><h3>%s</h3><div class="meta">%s</div><p>%s</p></div>\n'
             '      </a>\n') % (SLUG, CARD_T, DATE, DESC))
assert s.count(anchor) == 1
if SLUG not in s:
    s = s.replace(anchor, anchor + crlf('\n') + card, 1)
    wr(p, s)
    print('2 index ok')
else:
    print('2 index skip (already)')

# 3. articles/index.html
p = 'articles/index.html'
s = rd(p)
card2 = card.replace('href="articles/%s.html"' % SLUG, 'href="%s.html"' % SLUG)
assert s.count(anchor) == 1
if SLUG not in s:
    s = s.replace(anchor, anchor + crlf('\n') + card2, 1)
    wr(p, s)
    print('3 articles/index ok')
else:
    print('3 articles/index skip (already)')

# 4. product.html
p = 'product.html'
s = rd(p)
needle = crlf('；换油时锭子停多久、停机窗口怎么借、复机什么时候算达产？推荐阅读<a href="articles/dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu.html">换油停机窗口与产能恢复：停机机会成本、并行排程与复机达产验收</a>。')
add = crlf('；换油做完怎么判定合格、班组怎么培训考核并留痕？推荐阅读<a href="articles/%s.html">%s</a>。' % (SLUG, REL_T))
assert needle in s
if SLUG not in s:
    s = s.replace(needle, needle + add, 1)
    wr(p, s)
    print('4 product ok')
else:
    print('4 product skip (already)')

# 5. 富版文章相关回链；非富版由 gen_articles.py 的 related_html 自动补
rel_line = crlf('      <li><a href="%s.html">%s</a></li>\n' % (SLUG, REL_T))
for f in ['jinshaji-jingzi-qinxi-baoyang-quanliucheng',
          'au521f-dingzi-qingxi-jiayouji-shiyong-fangfa',
          'jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi',
          'dingzi-qingxi-jiayouji-jiage-chengben']:
    p = 'articles/%s.html' % f
    s = rd(p)
    if SLUG in s:
        print('5 related skip (already):', f)
        continue
    m = re.search(r'(<h2 style="margin-top:40px">相关文章</h2>\s*<ul[^>]*>\s*)', s)
    assert m, f
    s = s[:m.end()] + rel_line + s[m.end():]
    wr(p, s)
    print('5 related ok:', f)

print('ALL DONE')
