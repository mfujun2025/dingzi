# -*- coding: utf-8 -*-
"""把第19篇追加进 gen_articles.py 的 ARTICLES，并把 slug 加入 RICH_SLUGS（LF 保真）"""
import re, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
gp = os.path.join(BASE, "drafts", "gen_articles.py")
with open(gp, "rb") as f:
    g = f.read().decode("utf-8")

SLUG = "dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu"
assert SLUG not in g, "slug already in gen_articles.py"

md_path = os.path.join(BASE, "drafts", "dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu-2026-12-21.md")
with open(md_path, "rb") as f:
    md = f.read().decode("utf-8")
core = md.split("\n---\nMeta Title:")[0]
body = core.split("## 参考文献")[0]
refs_md = core.split("## 参考文献")[1]

title = re.search(r'^# (.+)$', core, re.M).group(1).strip()
h2s = [l[3:].strip() for l in body.split("\n") if l.startswith("## ")]

paras_by_h2 = {}
cur = None
for line in body.split("\n"):
    if line.startswith("## "):
        cur = line[3:].strip()
        paras_by_h2[cur] = []
    elif cur and line.startswith("### "):
        continue
    elif cur and line.strip() and not line.startswith((">", "|", "**表", "---")) and not line.startswith("#"):
        if len(line) > 40 and not paras_by_h2[cur]:
            paras_by_h2[cur].append(line.strip())
bodies = []
for h in h2s:
    seg = paras_by_h2.get(h, [])
    bodies.append(seg[0] if seg else "本节内容详见完整正文。")

refs = [re.sub(r'^(\d+\.)\s*', '', l.strip()) for l in refs_md.split("\n") if re.match(r'^\d+\.', l.strip())]
desc = "停机机会成本维度：从单锭秒数估算整车停机时长，借计划检修、改纺换批、落纱与夜班窗口压降机会成本，给出多机台并行修正、产量与金额测算框架，以及复机达产爬坡与验收判据。"


def q(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


entry = "    {\n"
entry += '        "slug": %s,\n' % q(SLUG)
entry += '        "title": %s,\n' % q(title)
entry += '        "desc": %s,\n' % q(desc)
entry += '        "h2": [%s],\n' % ", ".join(q(h) for h in h2s)
entry += '        "body": [%s],\n' % ", ".join(q(b) for b in bodies)
entry += '        "refs": [%s],\n' % ", ".join(q(r) for r in refs)
entry += "    },\n"

anchor = "]\n\ndef article_html"
assert anchor in g
g = g.replace(anchor, entry + "]\n\ndef article_html", 1)

old_rich = 'RICH_SLUGS = {"dingzi-qingxi-jiayouji-huanbao-anquan-feiyoutuishou"'
assert old_rich in g
g = g.replace(old_rich, 'RICH_SLUGS = {"%s", "dingzi-qingxi-jiayouji-huanbao-anquan-feiyoutuishou"' % SLUG, 1)

with open(gp, "wb") as f:
    f.write(g.encode("utf-8"))
print("APPENDED entry, H2:", len(h2s), "refs:", len(refs), "bodies:", len(bodies))
for h in h2s:
    print("  H2:", h[:40])
