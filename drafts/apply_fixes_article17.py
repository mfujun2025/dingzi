# -*- coding: utf-8 -*-
"""
第17篇终稿精确改动落地脚本（唯一执行版）
- 改动1/2/3：精确整句替换（替换前 assert 原文存在且唯一）
- 改动4：按第N次出现定位锚文本并替换，不改 URL/数量
- 全部改动在内存中完成，通过自检后才写盘；任一自检不过则不写盘（等价于回滚）
说明：终稿正文使用直双引号 " ，任务书示例为弯引号 “ ”；为保证字节级精确匹配，
      旧串按文件真实字符（直引号）匹配，新串同样用直引号，保持全文引号风格一致。
"""
import re

PATH = r"D:/.workbuddy/2026-10-26-08-14-34/dingzi/drafts/dingzi-xinghao-qiangguan-pipei-au521f-2026-12-19.md"
KW = "锭子清洗加油机"

with open(PATH, encoding="utf-8") as f:
    original = f.read()

text = original
applied = []

def replace_once(old, new, label):
    """精确整串替换：断言存在且唯一，替换 1 次。"""
    global text
    cnt = text.count(old)
    assert cnt == 1, f"[{label}] 原串出现次数={cnt}（应为1），停止：{old[:40]}"
    text = text.replace(old, new, 1)
    applied.append(label)

# ---------- 改动1：P1-3 老周故事收尾（L24）----------
replace_once(
    '这说明的不是"老周不小心"，而是**锭型识别必须落到尺寸和标牌上，不能靠手感经验**。',
    '这怪不到老周头上——差的就是那 5mm。**锭型识别得落到尺寸和标牌上，手感经验在这里靠不住。**',
    "改动1-老周故事收尾",
)

# ---------- 改动2：P1-3 夜班故事收尾（L171）----------
replace_once(
    '价值不在"修好了什么"，而在**把排查顺序固定成动作**：锭型→枪号→停留时间→标尺复测。',
    '二十分钟能定位，靠的是排查顺序已经成了固定动作：锭型→枪号→停留时间→标尺复测。',
    "改动2-夜班故事收尾",
)

# ---------- 改动3：P1-4 L7 五段式机械连接链拆句 ----------
replace_once(
    '本文承诺给你一条可核对的路径：先把锭型识别成可测量的尺寸，再读懂映射表的适用边界，接着弄清插入深度与吸管怎么把油位"物理调出来"，然后把设备标称油位和锭子运行油位两个口径分开，最后用一张验证清单收口。',
    '本文给你一条可核对的路径。先做锭型识别，把它变成可测量的尺寸；再读懂映射表的适用边界。插入深度与吸管怎么把油位"物理调出来"是第三步；设备标称油位和锭子运行油位是两回事，得分开看。最后用一张验证清单收口。',
    "改动3-L7拆句",
)

# ---------- 改动4：锚文本多样化（第N次出现定位，按位置倒序切片）----------
edits = []  # (start, end, new_anchor)

def diversify(href, anchor, mapping, expect_total, label):
    pat = re.compile(r'(<a href="' + re.escape(href) + r'">)(' + re.escape(anchor) + r')(</a>)')
    matches = list(pat.finditer(text))
    assert len(matches) == expect_total, f"[{label}] 链接匹配数={len(matches)}（应为{expect_total}）"
    for n, new_anchor in sorted(mapping.items()):
        m = matches[n - 1]
        gs, ge = m.start(2), m.end(2)
        edits.append((gs, ge, new_anchor, label, n))
    applied.append(f"{label}({len(mapping)}处锚文本)")

diversify(
    "jingzi-qinxi-weihu-baoyang.html", "维护保养与常见故障排查",
    {2: "过滤器与喷孔清理细节", 3: "设备日常状态检查", 4: "故障排查与维修细节",
     5: "过滤器与喷孔保养节奏", 6: "日常维护保养细节"},
    6, "改动4A-维护保养锚文本",
)
diversify(
    "jingzi-jiayouji-gouji-zhinan.html", "车间采购选型指南",
    {2: "采购参数与供应商比较", 3: "订货前的锭型核对", 4: "设备选购要点"},
    4, "改动4B-采购指南锚文本",
)

# 倒序应用，避免偏移错位（断言被替换的仍是原锚文本，防止误伤）
for gs, ge, new_anchor, label, n in sorted(edits, key=lambda x: -x[0]):
    assert text[gs:ge] in ("维护保养与常见故障排查", "车间采购选型指南"), f"[{label}#{n}] 切片内容异常: {text[gs:ge]}"
    text = text[:gs] + new_anchor + text[ge:]

# ---------- 自检 ----------
def selfcheck(t):
    links = re.findall(r'<a href="([a-z0-9\-]+)\.html"', t)
    n_links = len(links)
    n_slugs = len(set(links))
    n_q = len(re.findall(r'\*\*Q[1-6]：', t))
    lines = t.split("\n")
    qa_blank = 0
    for i, ln in enumerate(lines):
        if re.match(r'^\*\*Q[1-6]：', ln):
            if i + 1 >= len(lines) or lines[i + 1].strip() == "":
                qa_blank += 1
    body = t.split("## 参考文献")[0]
    n_kw = body.count(KW)
    return {
        "正文内链总数": (n_links, 33),
        "唯一slug数": (n_slugs, 16),
        "FAQ的Q数": (n_q, 6),
        "FAQ的Q/A间空行数": (qa_blank, 0),
        "正文主词次数": (n_kw, 26),
    }

checks = selfcheck(text)
print("=== 自检结果 ===")
all_ok = True
for k, (got, want) in checks.items():
    ok = got == want
    all_ok = all_ok and ok
    print(f"{k}: {got} (期望{want}) {'OK' if ok else 'FAIL'}")

print("\n=== 已应用改动 ===")
for a in applied:
    print("-", a)

if not all_ok:
    print("\n自检未通过：不写盘，改动未落地（原文件保持不变），请报告 team-lead。")
else:
    with open(PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("\n自检全部通过：已写盘。终稿改动落地完成。")
