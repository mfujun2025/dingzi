# -*- coding: utf-8 -*-
"""
第19篇长文 17 处精确修复落地脚本（content-editor 艾笔润）
- 二进制读/二进制写，保 LF，不做 newline 转换
- 每条替换在写入前 assert old 恰好出现 1 次（全部通过才写盘）
- --check 模式：只诊断，不写盘
"""
import sys
import re

PATH = r"D:/.workbuddy/2026-10-26-08-14-34/dingzi/drafts/dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu-2026-12-21.md"

# (编号, 说明, old, new)
# 注：第13处 old 在 team-lead 原清单基础上向左扩展了前缀“只是作业口径，”，
#     因为原串“见<a...>从开机到停机的实操教程</a>。”在第66行与第291行各出现一次，
#     不唯一；扩展后仅命中 FAQ Q1（第291行），确保 assert count==1。
REPLACEMENTS = [
    (1, "P0 第34行数据改归恒丰(去锦桥外链)",
     '据<a href="https://m.sinotex.cn/news/read.asp?id=146552" target="_blank" rel="noopener noreferrer">锦桥纺织网《影响细纱产能的因素与提高产能的措施》</a>刊载的车间实践：在效率 95%、运转率 98% 的口径下，每天因各类原因停车约 **1.656 小时**（24×[1−0.95×0.98]≈1.656）。这个数字属于该企业案例，不是行业通用值，但它说明一件事——停车时间的基数本就不小，任何能"借"进现有停车窗口的作业，都有摊薄成本的空间。',
     '据恒丰集团夏津仁和纺织的车间实践（见文末参考文献 5）：在效率 95%、运转率 98% 的口径下，每天因各类原因停车约 **1.656 小时**（24×[1−0.95×0.98]≈1.656）。这个数字属于该企业案例，不是行业通用值，但它说明一件事——停车时间的基数本就不小，任何能"借"进现有停车窗口的作业，都有摊薄成本的空间。'),

    (2, "P0 第36行锦桥外链迁入+承接词改写",
     '同一个案例还给出更直接的一条：通过优化保养与停车安排，月停车时间由 **1683.8 小时降到 1145.1 小时，节约约 32%**。这里的"优化"包含换油周期与排程的调整，属于锦桥纺织网案例数据，而非普适结论。它至少证明：**停车时间是可被管理的变量，换油窗口排得好不好，会实打实反映在这条曲线上。**',
     '另一组可直接核对的数据来自<a href="https://m.sinotex.cn/news/read.asp?id=146552" target="_blank" rel="noopener noreferrer">锦桥纺织网《影响细纱产能的因素与提高产能的措施》</a>：通过优化保养与停车安排，月停车时间由 **1683.8 小时降到 1145.1 小时，节约约 32%**。这里的"优化"包含换油周期与排程的调整，属于锦桥纺织网案例数据，而非普适结论。它至少证明：**停车时间是可被管理的变量，换油窗口排得好不好，会实打实反映在这条曲线上。**'),

    (3, "P0 第66行落纱6.5分钟改归恒丰",
     '锦桥纺织网案例中，一次落纱约 **6.5 分钟**（企业实践数据）',
     '恒丰集团夏津仁和纺织案例中，一次落纱约 **6.5 分钟**（企业实践数据，见参考文献 5）'),

    (4, "P0 第150行效率/运转率改归恒丰",
     '回到锦桥纺织网案例的数字：效率 95%、运转率 98%（企业实践数据）',
     '回到恒丰集团夏津仁和纺织案例的数字：效率 95%、运转率 98%（企业实践数据，见参考文献 5）'),

    (5, "P0 第211行改纺10分钟改归恒丰+P2① stabilization",
     '同一个案例还给出"改纺后约 10 分钟开车"的节奏（企业实践数据）——这提示复机 stabilization 有一个以分钟计的过程',
     '恒丰集团夏津仁和纺织案例还给出"改纺后约 10 分钟开车"的节奏（企业实践数据，见参考文献 5）——这提示复机进入稳态有一个以分钟计的过程'),

    (6, "P1-1 第178行并行口径措辞",
     '4 台串行、日历窗口约 160 分钟时，累计机台停产分钟数更长，损失随之累加；4 台并行、日历窗口约 45 分钟时，单台窗口接近 0.75 小时的保守值，损失略有上升但日历时间大幅缩短。下表把这条链拆开。',
     '4 台串行、日历窗口约 160 分钟时，累计机台停产分钟数更长，损失随之累加；4 台并行、日历窗口约 45 分钟时，按单台 0.75 小时的保守值计，损失略有上升但日历时间大幅缩短。下表把这条链拆开。'),

    (7, "P1-1 第188行表2并行损失改301元",
     '| 4 台并行一次损失 | 单台×4（日历约 45 min） | 60.3×4 | ≈241 元 |',
     '| 4 台并行一次损失 | 单台×4（日历约 45 min，单台按 0.75 h 保守计） | 75.3×4 | ≈301 元 |'),

    (8, "P1-2 第213行金句去重",
     '一句话：**开车是动作，达产是结果；窗口要按结果算，不按动作算。**',
     '**窗口要按结果算，不按动作算：断头、油位与产量都回到稳态，才算真正恢复。**'),

    (9, "P1-2 第300行FAQ Q4金句去重",
     '不算。开车是动作，达产是结果。要看千锭时断头回落到',
     '不算。要判断真正达产，先看千锭时断头是否回落到'),

    (10, "P2 第22行删书名号冗余",
     '这笔账属于设备选型环节，我们已经在上文链接的《锭子清洗加油机价格行情与投资回报测算》里<a href="dingzi-qingxi-jiayouji-jiage-chengben.html">设备价格行情与投资回报测算</a>中单独讲过，本文不重复报价、不重复算回收期。',
     '这笔账属于设备选型环节，我们在<a href="dingzi-qingxi-jiayouji-jiage-chengben.html">设备价格行情与投资回报测算</a>中单独讲过，本文不重复报价、不重复算回收期。'),

    (11, "SEO P2-1 第243行H2融入主词",
     '## 九、把三笔账合并：换油窗口决策清单',
     '## 九、把三笔账合并：锭子清洗加油机换油窗口决策清单'),

    (12, "P2② 第255行弯引号改直引号",
     '很多“换油慢”的抱怨',
     '很多"换油慢"的抱怨'),

    (13, "链接P2① 第291行FAQ锚文本多样化(扩展前缀保证唯一)",
     '只是作业口径，见<a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">从开机到停机的实操教程</a>。',
     '只是作业口径，见<a href="au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html">开机六步法与交接易错点</a>。'),

    (14, "链接P2① 第294行锚文本多样化",
     '周期安排可参照<a href="jinshaji-jingzi-qinxi-jiayou-yuanze.html">清洗加油周期与操作规范</a>。',
     '周期安排可参照<a href="jinshaji-jingzi-qinxi-jiayou-yuanze.html">周期制定与班组作业规范</a>。'),

    (15, "链接P2① 第314行锚文本多样化",
     '也可顺着<a href="jingzi-jiayouji-gouji-zhinan.html">车间采购选型指南</a>把停机账与采购账并排核对。',
     '也可顺着<a href="jingzi-jiayouji-gouji-zhinan.html">采购参数与价格构成对照</a>把停机账与采购账并排核对。'),

    (16, "精选摘要+口语化 第168行贡献毛利解释",
     '单位贡献毛利需要车间财务提供（元/公斤），本文不代定具体数值，避免编造。下面用一个假设值演示流程。',
     '**换油停机损失，是从锭子停转到产量回到稳态期间，本可产出而未产出的那部分贡献毛利，不包括换下来的油钱。** 这里的单位贡献毛利，可理解为卖价扣掉原料、电力等随产量变化的成本后剩下的钱，需要车间财务提供（元/公斤）；本文不代定具体数值，避免编造。下面用一个假设值演示流程。'),

    (17, "系数校准 第140行",
     '这个公式是**企业实践口径，测算而非精确值**——不同原料、捻度、效率的修正系数不同。',
     '这个公式是**企业执行口径，测算而非精确值**——系数保留原始报道的精度，实际套用请按本厂工艺卡与实测产量校准；不同原料、捻度、效率的修正系数也不同。'),
]

KEYWORD = "锭子清洗加油机"


def body_of(text):
    """正文 = 从文件开头到 '## 参考文献' 之前（含 H1/要点/各章/FAQ/结语）"""
    i = text.find("## 参考文献")
    return text[:i] if i != -1 else text


def cjk_count(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s))


def main():
    check_only = "--check" in sys.argv

    with open(PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")

    # 逐条诊断唯一性
    bad = []
    for num, desc, old, new in REPLACEMENTS:
        c = text.count(old)
        flag = "OK" if c == 1 else "!!! NOT UNIQUE"
        print("[CHECK] #%02d count=%d %s | %s" % (num, c, flag, desc))
        if c != 1:
            bad.append((num, c))
    print("[CHECK] old 唯一性: %s" % ("全部通过" if not bad else ("失败 -> %s" % bad)))

    if check_only:
        body = body_of(text)
        cjk = cjk_count(body)
        kw = body.count(KEYWORD)
        dens = kw / cjk * 100 if cjk else 0
        print("[CHECK] 当前正文CJK=%d 主词=%d 密度=%.3f%%" % (cjk, kw, dens))
        print("[CHECK] check-only 模式，未写盘")
        return

    # 正式执行：先全部断言，再全部替换
    for num, desc, old, new in REPLACEMENTS:
        assert text.count(old) == 1, "#%d old 出现 %d 次（应为1）: %s" % (num, text.count(old), desc)

    for num, desc, old, new in REPLACEMENTS:
        text = text.replace(old, new, 1)
    print("[FIX] 已执行 %d 处替换" % len(REPLACEMENTS))

    # A. 重算正文 CJK 字数并更新 Word Count
    body = body_of(text)
    cjk = cjk_count(body)
    m = re.search(r"Word Count: \d+", text)
    assert m, "未找到 Word Count 行"
    old_wc = m.group(0)
    text = text.replace(old_wc, "Word Count: %d" % cjk, 1)
    print("[A] Word Count: %s -> Word Count: %d" % (old_wc, cjk))

    # B. 主词次数/密度（在更新后的正文上统计，Word Count 行不在正文区）
    body = body_of(text)
    kw = body.count(KEYWORD)
    dens = kw / cjk * 100 if cjk else 0
    in_range = (22 <= kw <= 26) and (0.2 <= dens <= 0.3)
    print("[B] 主词=%d 密度=%.3f%% 达标=%s" % (kw, dens, "是" if in_range else "否(需关注)"))

    # C. 结构复核
    faq_q = re.findall(r"\*\*Q\d+：", body)
    # Q 行与其答案行紧邻（Q 行下一行非空）
    lines = body.split("\n")
    qa_ok = True
    for idx, line in enumerate(lines):
        if re.match(r"\*\*Q\d+：", line):
            if idx + 1 >= len(lines) or lines[idx + 1].strip() == "":
                qa_ok = False
    tables = len(re.findall(r"^\|\s*:?-{3,}", body, flags=re.M))
    # 内链：相对 href（非 http/mailto）
    rel_links = re.findall(r'<a href="([^"]+)"', body)
    rel_only = [h for h in rel_links if not h.startswith("http") and not h.startswith("mailto")]
    slugs = set(rel_only)
    ext_links = [h for h in rel_links if h.startswith("https://")]
    ext_domains = set()
    for h in ext_links:
        mm = re.match(r"https?://([^/]+)", h)
        if mm:
            ext_domains.add(mm.group(1))
    ref_part = text[text.find("## 参考文献"):] if "## 参考文献" in text else ""
    mla = re.findall(r"^\d+\.\s+.*https://", ref_part, flags=re.M)
    hr_ok = bool(re.search(r"^---\s*$", text, flags=re.M))
    print("[C] FAQ问数=%d Q/A紧邻=%s | 表格=%d | 内链=%d/slug=%d | 权威外链标签=%d/域名=%d(%s) | MLA含https=%d | ---独立行=%s" % (
        len(faq_q), qa_ok, tables, len(rel_only), len(slugs), len(ext_links), len(ext_domains),
        ",".join(sorted(ext_domains)), len(mla), hr_ok))

    # D. 禁用词/残留检查（正文区；弯引号仅参考文献 MLA 允许）
    banned = ["stabilization", "241 元", "锦桥纺织网案例中", "回到锦桥纺织网案例的数字", "同一个案例还给出"]
    hits = [w for w in banned if w in text]
    curly = re.findall(r"[\u201c\u201d]", body)
    print("[D] 禁用词残留=%s | 正文弯引号数=%d" % (hits if hits else "无", len(curly)))
    assert not hits, "禁用词残留: %s" % hits
    assert len(curly) == 0, "正文仍有弯引号 %d 处" % len(curly)
    assert len(faq_q) == 6 and qa_ok, "FAQ 格式异常"
    assert tables == 4, "表格数异常: %d" % tables
    assert len(rel_only) == 22 and len(slugs) == 18, "内链异常: %d/%d" % (len(rel_only), len(slugs))
    assert len(ext_links) == 4 and len(ext_domains) == 2, "权威外链异常: %d/%d" % (len(ext_links), len(ext_domains))
    assert len(mla) == 6, "MLA 异常: %d" % len(mla)
    assert hr_ok, "缺 --- 独立行"
    assert in_range, "主词次数/密度越界: %d / %.3f%%" % (kw, dens)

    # 二进制写盘（保 LF）
    with open(PATH, "wb") as f:
        f.write(text.encode("utf-8"))
    print("[WRITE] 已写盘: %s" % PATH)
    print("[DONE] 全部复核通过")


if __name__ == "__main__":
    main()
