# -*- coding: utf-8 -*-
"""全站内链校验：遍历所有 .html（跳过 .git/drafts），检查本地 href 目标文件存在"""
import os, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)

htmls = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', 'drafts', '.workbuddy')]
    for f in files:
        if f.endswith('.html'):
            htmls.append(os.path.join(root, f))

broken = []
total = 0
for hp in htmls:
    s = open(hp, encoding='utf-8').read()
    for m in re.finditer(r'href="([^"]+)"', s):
        href = m.group(1)
        if href.startswith(('http:', 'https:', 'mailto:', 'javascript:', '#', 'data:')):
            continue
        # 去掉锚点与 query
        path = href.split('#')[0].split('?')[0]
        if not path:
            continue
        total += 1
        target = os.path.normpath(os.path.join(os.path.dirname(hp), path))
        if not os.path.exists(target):
            broken.append((hp, href, target))

print('HTML files:', len(htmls))
print('Local links checked:', total)
print('Broken:', len(broken))
for hp, href, target in broken:
    print('  BROKEN', hp, '->', href, '(resolved:', target + ')')
