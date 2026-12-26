# 第21篇长文链接策略与内容健康度审计报告

- **审计人**：连乐桥（链接策略师）
- **审计日期**：2026-12-26
- **站点**：r528.com
- **待审文件**：`drafts/dingzi-qingxi-jiayouji-kanban-dinge-laodongliang-guanli-2026-12-24.md`（360 行，**只读，未做任何修改**）
- **研究 brief**：`drafts/research-brief-au521f-article21-2026-12-24.md`（§6.1 内链计划 20 条 / §6.2 外链计划 12 条 / §6.3 可达性与禁用域名 / §8 MLA 12 条）
- **文章主题**：细纱车间看台定额与劳动量计量（五段工时 + 三个前置条件 + 法定修订程序）
- **统计脚本**：`drafts/link_audit_article21.py`（输出 `drafts/link_audit_article21_result.txt`）
- **内链统计**：21 条 `<a href>` 内链 / 20 篇计划文章 slug 全覆盖 + 1 条目录页 index.html / **0 断链**
- **外链统计**：正文 12 处权威外链 `<a>`（10 个唯一 URL，8 个域名）/ 12 条 MLA 参考文献全部带 https 协议头 / **2 条计划外链未落正文（P1）**

---

## 一、总评分与结论

### 1.1 内容健康度综合评分：**90 / 100（A 级）**｜发布结论：**批准发布；建议补齐 P1 后上线（非阻断）**

| 维度 | 权重 | 得分 | 说明 |
|---|---|---|---|
| 链接完整性 | 25% | 23 | 21/21 内链全部命中真实文件（20 篇文章 slug 精确匹配 + index.html 裸路径写法正确）；12 条 MLA 全部 https 协议头、linkify 契约通过；禁用域名 0 命中；12 个唯一外链 URL curl 实测全部 200。扣 2 分：brief §6.2 计划 12 条中 **id=17219、id=60144 两条未按计划落正文链接**（仅存于参考文献区，见 P1-1）。 |
| 锚文本质量 | 20% | 18 | 20 条计划内链锚文本与 brief §6.1 **逐一相同、全部唯一、全部描述性**（无"点击这里"类）。扣 2 分：4 处外链锚文本偏泛（"DOI 落地页"×2、"该文档 PDF"、"讲话全文"），其中 sciengine DOI 页两次出现锚文本完全相同（见 P2-1）。 |
| 聚类连通性 | 20% | 19 | 20 篇已上线文章 100% 覆盖，为站内首篇全量打通；Pillar 全流程篇引言即链入（L5）；10.2 对停机/能耗/验收/长车四篇均有显式边界声明；9.2 修订触发四类事件自然串联技术路线篇。扣 1 分：站内 4 篇回链尚未执行（`integrate_article21.py` 已就绪未跑，属发布动作而非稿件缺陷，见第三节）。 |
| 链接分布 | 15% | 13 | 引言/H2 1/4/6/7/9/10/FAQ/结语均有内链；外链前中后三段为 4/3/5 条，无扎堆。扣 2 分：H2 2（标准底座）、H2 3（区间）、H2 5（测定方法）、H2 8（绩效）零内链——与 brief §6.1 计划一致，属计划本身的取舍，可选优化（见 P2-2）。 |
| 用户价值 | 10% | 9 | 全部内链为"边界提示式"自然植入（"X 属于某篇，见 Y"），外链全部挂在引述依据处（"原文见/据…报道"），读者点击预期明确；单段最多 2 条链接（L133、L145、L253），阅读节奏无打断。 |
| 竞品对标 | 10% | 8 | 20 篇全量互链 + 8 个权威域名（openstd/gov.cn/cntac/ctn1986/chinayarn/sciengine/workercn/人社局）+ 12 条规范 MLA，显著优于百科/文库类竞品的链接结构。 |
| **合计** | **100%** | **90** | 补齐 P1 可达 **93 / 100** |

### 1.2 一句话结论

**链接技术结构健康，无发布阻断项（0 条 P0）：内链 20 篇全量覆盖且锚文本与 brief 计划逐字一致，MLA 协议头契约通过，禁用域名零命中，12 个外链 URL 全部实测 200。唯一 P1 是 brief §6.2 计划的 12 条正文外链实际只落了 10 条（山东宏诚 id=17219、浙江调研 id=60144 仅在参考文献区出现，正文为文字引述）；建议在正文两处引述点补挂链接后上线，或上线后立即补齐。**

---

## 二、P0 / P1 / P2 问题清单

### P0（发布阻断）：**0 条** ✅

特别核验过第 20 篇曾出现的 P0 模式：本篇结语 L340 目录链接写法为 `<a href="index.html">文章总目录</a>`，为裸 `slug.html` 同级的正确相对路径（文章渲染后位于 `articles/` 目录内），**不是** `articles/index.html` 错误写法，无死链风险。全篇 21 条内链 `href` 与 `articles/` 目录 20 个真实文件 + `articles/index.html` 逐一精确匹配（Python `os.listdir` 实测，0 断链）。

### P1（应修复，非阻断）：**1 条**

**P1-1｜brief §6.2 计划的 2 条正文外链未落链（正文 10/12）**

- **现状**：正文 12 处 `<a href="https://...">` 去重后仅 10 个唯一 URL。与 brief §6.2 清单 1:1 比对：
  - 缺失 ①：`https://www.ctn1986.com/index.php?c=content&a=show&id=17219`（中国纺织报《山东宏城集团"细纱工作量分离法"》，计划放置 H2 3.2、H2 6.2）
  - 缺失 ②：`https://www.ctn1986.com/index.php?c=content&a=show&id=60144`（中国纺织报《浙江 7 家纺纱企业…调研》，计划放置 H2 1.2、H2 7.1）
- **正文对应引述点（有文字、无链接）**：
  - **L94**（H2 3.2）：`据中国纺织报 2015 年 2 月报道（本文参考文献 9，正文作"山东宏诚"），值车工看台定额通常为精梳 80S 8 台、60S 7 台、40S 5 台…` —— 计划放置点之一（3.2），未挂链接。
  - **L292**（H2 10.1）：`40% 来自另一份行业调研（本文参考文献 8），口径边界不同…` —— 计划放置点之一（10.1），未挂链接。
- **影响**：SEO 角度正文权威外链少 2 条（出链权重与引用可验证性降低）；用户角度正文读者需翻到参考文献区才能核源。参考文献区两条 URL 均已带 https 协议头且实测 200，**不是断链，是落链位置缺失**。
- **改法（两处，均可整段替换）**：
  1. **L94**：将
     ```
     第二个基准点来自山东宏诚的"细纱工作量分离法"。据中国纺织报 2015 年 2 月报道（本文参考文献 9，正文作"山东宏诚"），值车工看台定额通常为精梳 80S 8 台、60S 7 台、40S 5 台
     ```
     改为（在"报道"后按站内外链惯例挂链接）：
     ```
     第二个基准点来自山东宏诚的"细纱工作量分离法"。据中国纺织报 2015 年 2 月报道（本文参考文献 9，<a href="https://www.ctn1986.com/index.php?c=content&a=show&id=17219" target="_blank" rel="noopener noreferrer">《山东宏城集团"细纱工作量分离法"提高质量》</a>，正文作"山东宏诚"），值车工看台定额通常为精梳 80S 8 台、60S 7 台、40S 5 台
     ```
  2. **L292**：将
     ```
     40% 来自另一份行业调研（本文参考文献 8），口径边界不同
     ```
     改为：
     ```
     40% 来自另一份行业调研（本文参考文献 8，<a href="https://www.ctn1986.com/index.php?c=content&a=show&id=60144" target="_blank" rel="noopener noreferrer">浙江 7 家企业松宝智能落纱机调研</a>），口径边界不同
     ```
- **判定**：非阻断。理由：①两条 URL 已在参考文献区完整可达（linkify 契约层面已达标）；②正文保留了"本文参考文献 9/8"的引述标记，读者仍可追溯。但与 brief §6.2 "12 条正文权威外链 1:1 对应"的验收口径存在偏差，**建议上线前补齐**。

### P2（优化建议，不阻断）：**3 条**

**P2-1｜4 处外链锚文本偏泛，sciengine DOI 页两次出现且锚文本相同**

| 行号 | 当前锚文本 | 建议锚文本 |
|---|---|---|
| L100 | DOI 落地页 | 《提高产品质量、减少用工工作实践》（《现代纺织技术》2011） |
| L205 | DOI 落地页 | 戴俊、凡启光《现代纺织技术》2011 年原文 |
| L247 | 该文档 PDF | 《细纱挡车工时间分配及单价因素》原文 PDF |
| L292 | 讲话全文 | 孙瑞哲 2025 中国棉纺织大会主旨讲话全文 |

- 同一 URL（sciengine DOI）出现两次且锚文本均为"DOI 落地页"，既不描述目标内容也不利于链接多样性；上述改法使两处锚文本语义各异。正文外链其余 8 处锚文本（"国家标准全文公开系统的 GB/T 14002-2008 条目"等）描述性良好，无需改动。

**P2-2｜H2 2 / 3 / 5 / 8 四个主节零内链（可选）**

- 与 brief §6.1 计划一致，不构成偏差。若未来想进一步均衡，最自然的两个候选点：5.2 测时段（L185"对象就是 4.2 的第三段"后）可链 `jingzi-qinxi-weihu-baoyang`（本篇 4.1 已链，勿重复）；8.1 看台工资制（L249"这套式子里没有换油一项"后）语义上与 `dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun`（6.3 已链）相邻——**两处均会增加重复 slug，当前 21 条已达标，不建议强行加链**。维持现状即可。

**P2-3｜站内 10 篇富版文章将拿不到本篇回链（发布侧，非稿件侧）**

- `gen_articles.py` 的 `RICH_SLUGS`（L558）现有 14 个 slug；其中 4 篇由 `integrate_article21.py` 补"相关文章"回链，其余 10 篇富版文章（jiage-chengben、leixing-duibi、zangyou-mosun、jiti-changche、jijie-baoyang、chaoshengbo、youwusha、nenghao-dianfei、xinghao-qiangguan、huanbao-anquan——注意 jiti-changche 在 4 篇清单内，故实际未覆盖 9 篇：jiage、leixing、zangyou、jijie、chaoshengbo、youwusha、nenghao、xinghao、huanbao）在 `ARTICLES` 追加第 21 篇条目后**不会**自动获得 related 链接（gen 对 RICH_SLUGS 跳过重建）。历史惯例（第 18/19/20 篇）同样只挑 4 篇，故属既有策略而非本篇新问题；若想全量打通，可扩展 integrate 脚本第 5 步的文件清单（见第三节）。

---

## 三、回链缺口分析（本篇上线后站内需补的链接）

### 3.1 当前状态实测（2026-12-26）

| 载体 | 是否已含本篇 slug | 说明 |
|---|---|---|
| `articles/jinshaji-jingzi-qinxi-baoyang-quanliucheng.html` | ❌ 0 命中 | 待 integrate |
| `articles/jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi.html` | ❌ 0 命中 | 待 integrate |
| `articles/dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu.html` | ❌ 0 命中 | 待 integrate |
| `articles/dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun.html` | ❌ 0 命中 | 待 integrate |
| `sitemap.xml` | ❌ 0 命中 | 待 integrate |
| 首页 `index.html` / `articles/index.html` / `product.html` | ❌ | 待 integrate |

**`drafts/integrate_article21.py` 已编写完成但尚未执行**（幂等、CRLF 保真）：其第 5 步会向上述 4 篇富版文章的"相关文章"列表各插入一条 `<li><a href="…kanban-dinge…html">看台定额与劳动量计量：换油工时占比与定额修订三条件</a></li>`，第 1–4 步补 sitemap / 首页 / 索引 / 产品页。**执行该脚本即可满足最低回链要求。**

### 3.2 gen_articles.py 需要的改动（两处，缺一不可）

1. **`ARTICLES` 列表（L8–443，现 20 条）追加第 21 篇条目**，字段与既有条目同构：
   - `slug`: `"dingzi-qingxi-jiayouji-kanban-dinge-laodongliang-guanli"`
   - `title`: 「细纱看台定额怎么定？一个挡车工看几台车、锭子清洗加油机换油占多少工时、换设备后定额要不要改（2026版）」（与终稿 H1/Meta Title 1 一致）
   - `desc`: 建议 `integrate_article21.py` L9 已定稿的 DESC（"看台定额与劳动量计量维度：分清看管定额、设备定员与万锭用工四个口径，把换油作业拆成五段算班内工时占比，给出换设备后改定额必须同时成立的三个前置条件与法定修订程序。"）
   - `h2` / `body` / `refs`: 从终稿 §一–§十二、FAQ 与 12 条 MLA 参考文献转录（与终稿逐字一致）。
   - **作用**：6 篇非富版文章（au521f-jingzi-qinxi-jiayouji、jingzi-qinxi-jiayou-yuanli、jingzi-jiayou-cailiao-xuanze、jingzi-qinxi-weihu-baoyang、jinshaji-jingzi-qinxi-jiayou-yuanze、jingzi-jiayouji-gouji-zhinan）的 related_html 将自动获得本篇回链；同时全站 prev/next 与 related 结构闭合。
2. **`RICH_SLUGS` 集合（L558）必须加入新 slug** `"dingzi-qingxi-jiayouji-kanban-dinge-laodongliang-guanli"`。
   - **否则**：`gen_articles.py` 重跑时（L560–561 的 skip 逻辑不命中）会用简版模板覆盖/新写本篇 HTML，丢失终稿的表格、FAQ、MLA 等富版内容——**这是历史 P0 级坑，务必在跑 gen 前完成**。

### 3.3 四篇回链建议（锚文本 + 插入位置）

历史惯例的 4 篇主题最相关文章，建议分两级落地：

**第一级（必做）：执行 `integrate_article21.py` 第 5 步**，"相关文章"列表插入，锚文本统一为「看台定额与劳动量计量：换油工时占比与定额修订三条件」，插入位置为各页 `<h2 style="margin-top:40px">相关文章</h2>` 下的 `<ul>` 首位（脚本 L92–95 已实现）。

**第二级（建议，正文语境回链，P2 级）**：

| # | 目标页 | 建议锚文本 | 建议插入位置 | 语境理由 |
|---|---|---|---|---|
| 1 | `jinshaji-jingzi-qinxi-baoyang-quanliucheng`（Pillar 全流程篇） | 细纱看台定额怎么定：五段工时计量与修订三条件 | 正文中保养周期/工时讨论段落（保养周期与操作规范相关小节），语义为"换油占多少工时、定额怎么改" | Pillar 讲全流程，本篇是其"人工账"深化；本篇引言已回链 Pillar（L5），反向正文链使 Pillar→Spoke 权重流闭合 |
| 2 | `jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi`（第 12 篇 长车作业组织） | 看台定额与换油工时占比怎么算 | 设备配置/定员/节拍测算章节，与"设备配几台、人怎么排"交接处 | 本篇 7.2（L239）已正向声明"那边定台设备/班，这边定台车/人"，反向链在同一交接口互认边界 |
| 3 | `dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu`（第 19 篇 停机窗口） | 停机时长 ≠ 作业工时：看台定额与班内占比 | 停机时长与作业口径区分段落（其第十章边界说明处） | 本篇 10.2（L304–306）正向声明"停机时长 ≠ 作业工时"，反向链复用同一句话，两篇边界互证 |
| 4 | `dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun`（第 20 篇 验收培训） | 考核合格 ≠ 定额合理：定额修订三条件 | 培训考核与"算不算数"相关段落 | 本篇 6.3（L215）提出"考核合格 ≠ 定额合理"接口句，第 20 篇正文反向承接，形成最强语义互链对 |

第二级为增强项：只做第一级即可满足聚类最低连通（4 篇富版 + 6 篇非富版自动 related = 10 篇回链）。

---

## 四、内链审计明细

### 4.1 与 brief §6.1 计划 20 条逐条比对（全部通过）

| # | slug | brief 锚文本 | 实际锚文本 | 行号 | 章节 | 判定 |
|---|---|---|---|---|---|---|
| 1 | jinshaji-jingzi-qinxi-baoyang-quanliucheng | 细纱机锭子清洗保养全流程 | 同 | L5 | 引言 | ✅ |
| 2 | au521f-jingzi-qinxi-jiayouji | AU521F 型锭子清洗加油机参数与选型 | 同 | L133 | 4.1 | ✅ |
| 3 | jingzi-qinxi-jiayou-yuanli | 双泵双枪与三孔冲洗原理 | 同 | L141 | 4.2 | ✅ |
| 4 | jingzi-jiayou-cailiao-xuanze | 锭子油型号与加注量要点 | 同 | L145 | 4.2 | ✅ |
| 5 | jingzi-qinxi-weihu-baoyang | 过滤器与喷孔状态对耗时的实际影响 | 同 | L133 | 4.1 | ✅ |
| 6 | jinshaji-jingzi-qinxi-jiayou-yuanze | 清洗加油周期与班组操作规范 | 同 | L154 | 4.3 | ✅ |
| 7 | jingzi-jiayouji-gouji-zhinan | 车间采购选型指南 | 同 | L323 | FAQ Q3 | ✅ |
| 8 | au521f-dingzi-qingxi-jiayouji-shiyong-fangfa | 从开机到停机的实操步骤 | 同 | L145 | 4.2 | ✅ |
| 9 | dingzi-qingxi-jiayouji-jiage-chengben | 设备价格与投资回报测算 | 同 | L340 | 结语 | ✅ |
| 10 | dingzi-qingxi-jiayouji-leixing-duibi | 三类机型的效率与供电差异 | 同 | L312 | 10.3 | ✅ |
| 11 | zangyou-mosun-dingzi-shouming | 脏油磨损与锭子寿命账 | 同 | L30 | 1.2 | ✅ |
| 12 | jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi | 长车设备配置、分区与节拍测算 | 同 | L239 | 7.2 | ✅ |
| 13 | jijie-baoyang-dingzi-qingxi-jiayouji-quannian | 季节浮动与全年保养节奏 | 同 | L156 | 4.3 | ✅ |
| 14 | chaoshengbo-jixie-qingxi-jishu-luxian-duibi | 超声波与机械清洗路线对比 | 同 | L278 | 9.2 | ✅ |
| 15 | youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi | 油污纱成因与成纱质量闭环 | 同 | L217 | 6.3 | ✅ |
| 16 | dingzi-qingxi-jiayouji-nenghao-dianfei | 吨纱电耗与电费账 | 同 | L304 | 10.2 | ✅ |
| 17 | dingzi-xinghao-qiangguan-pipei-au521f | 锭子型号与枪管匹配验证 | 同 | L275 | 9.2 | ✅ |
| 18 | dingzi-qingxi-jiayouji-huanbao-anquan-feiyoutuishou | 废油 HW08 合规回收与现场安全 | 同 | L142 | 4.2 | ✅ |
| 19 | dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu | 换油停机窗口与产能恢复测算 | 同 | L304 | 10.2 | ✅ |
| 20 | dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun | 作业验收判据与班组培训考核 | 同 | L215 | 6.3 | ✅ |

**比对结论**：计划 20 条——缺失 0、计划外 0、锚文本差异 0。凡 brief 给出多章节备选的（如 #4「4.2/9.2」、#12「7.2/10.2」、#13「4.3/9.2」、#17「4.2/9.2」、#19「10.2/FAQ Q2」、#20「6.3/8.3」），实际放置均落在计划允许的章节选项内。另 1 条计划外链接为结语目录页 `index.html`（L340，裸路径正确，站点惯例，不计为偏差）。

### 4.2 断链与锚文本

- **断链：0**。20 个 slug 与 `articles/` 目录 20 个文章 HTML 文件精确匹配（`os.listdir` 实测，目录共 21 个 HTML = 20 文章 + index）。
- **锚文本唯一性：全部唯一**（20 条计划内链无一条重复；index.html 锚文本"文章总目录"亦唯一）。
- **模糊锚文本：0**（无"点击这里/了解更多/详见"类，最短锚文本 4 字均在描述性下限之上）。

### 4.3 分布均衡（21 条）

| 区段 | 条数 | 明细 |
|---|---|---|
| 引言/要点区 | 1 | Pillar 全流程 |
| H2 1（1.2） | 1 | 脏油磨损 |
| H2 4（4.1/4.2/4.3） | 8 | 维护保养、AU521F 参数、冲洗原理、废油回收、实操步骤、锭子油、周期规范、季节浮动 |
| H2 6（6.3） | 2 | 验收培训、油污纱 |
| H2 7（7.2） | 1 | 长车作业组织 |
| H2 9（9.2） | 2 | 枪管匹配、超声波对比 |
| H2 10（10.2/10.3） | 3 | 停机窗口、能耗电费、机型对比 |
| FAQ（Q3） | 1 | 采购选型指南 |
| 结语 | 2 | 价格成本、文章总目录 |
| **合计** | **21** | 前 1/3（L1–120）：2 条；中 1/3（L121–240）：11 条；后 1/3（L241–360）：8 条 |

H2 4 五个小节集中 8 条为 brief §6.1 计划的既定密度（该节是"劳动量计量"核心交付段），单段最多 2 条链接，无堆砌。

## 五、外链审计与可达性实测

### 5.1 正文外链清单（12 处 `<a>` / 10 唯一 URL，全部带 `target="_blank" rel="noopener noreferrer"`）

| 行号 | URL（域名） | 锚文本 | 章节 | curl 实测 |
|---|---|---|---|---|
| L53 | openstd.samr.gov.cn（GB/T 14002-2008） | 国家标准全文公开系统的 GB/T 14002-2008 条目 | 2.1 | **200** |
| L59 | openstd.samr.gov.cn（GB/T 14163-2009） | 国家标准全文公开系统的 GB/T 14163-2009 条目 | 2.2 | **200** |
| L88 | ctn1986.com id=3275 | 《基层模范"本领服人"》 | 3.1 | **200** |
| L100 / L205 | sciengine.com DOI | DOI 落地页（×2，见 P2-1） | 3.3 / 6.1 | **200** |
| L221 | ctn1986.com id=49676 | 《设备先进就能减少用工吗？》 | 6.4 | **200** |
| L247 | img.chinayarn.com PDF | 该文档 PDF | 8.1 | **200** |
| L253 | rsj.lsz.gov.cn | 廊坊市人社局转载《劳动法》全文 | 8.2 | **200** |
| L253 / L282 | gov.cn 公报 | 国务院公报全文（×2，劳动合同法两处引用） | 8.2 / 9.3 | **200** |
| L255 | workercn.cn | 《随意定"小目标"，不是没"法"管》 | 8.2 | **200** |
| L292 | cntac.org.cn | 讲话全文 | 10.1 | **200** |

- **与 brief §6.2 1:1 比对**：正文有计划无 → 0；计划有正文无 → **2 条（id=17219、id=60144，P1-1）**。gov.cn 与 sciengine 的重复出现为同一法条/文献在两处引述，属合理复引，保留。
- **禁用域名扫描：0 命中**。对 ttmn.com、ccta.org.cn、taweekly.com、renrendoc.com、wenku.baidu.com、doc88、book118、docin、taobao、baijiahao、zhuanlan.zhihu.com、r528.com 自链共 12 个黑名单串，`<a href>` 层与全文（含参考文献区裸 URL）双层扫描均 0 命中。注：赵建伟《棉纺织技术》一文按 brief §8 处置为"按文献引述、不挂链接"（L100 仅文字引述），处置正确；百度文库链接未在任何位置出现。

### 5.2 MLA 参考文献区（linkify 契约）

- 12 条参考文献 URL **全部带 `https://` 协议头**（正则逐条实测，0 条缺协议头/0 条 http）——历史 P0（无协议头）不复发。
- 参考文献区 12 条 URL 与 brief §8 MLA 12 条 **1:1 一致**（含 id=17219、id=60144——即 P1 缺的正是这 2 条的正文落链）。
- 全部 12 条带"Accessed 24 Dec. 2026"日期与作者/出处/日期结构，MLA 格式完整。

### 5.3 可达性实测（2026-12-26，curl -s -o /dev/null -w "%{http_code}" --max-time 45 -L）

| # | URL | 首测 | 复测 |
|---|---|---|---|
| 1 | openstd `hcno=9152C6…`（GB/T 14002-2008） | 200 | 无需 |
| 2 | openstd `hcno=99EFA80…`（GB/T 14163-2009） | 200 | 无需 |
| 3 | ctn1986 id=3275 | 200 | 无需 |
| 4 | sciengine DOI 落地页 | 200 | 无需 |
| 5 | ctn1986 id=49676 | 200 | 无需 |
| 6 | img.chinayarn.com PDF | 200 | 无需 |
| 7 | rsj.lsz.gov.cn 劳动法 | 200 | 无需 |
| 8 | gov.cn 公报 劳动合同法 | 200 | 无需 |
| 9 | workercn.cn 工人日报 | 200 | 无需 |
| 10 | cntac.org.cn 孙瑞哲讲话 | 200 | 无需 |
| 11 | ctn1986 id=17219（仅文献区，P1 涉及） | 200 | 无需 |
| 12 | ctn1986 id=60144（仅文献区，P1 涉及） | 200 | 无需 |

**12/12 全部 200，无超时/000，无需触发"重试 2 次后标待复核"降级路径。** brief §6.3 的高风险项（openstd 两条、cntac、ctn1986 四条 id、PDF、sciengine、workercn）本次全部一次通过。

---

## 六、主题聚类链接图谱（文本版）

**中心**：第 21 篇 `dingzi-qingxi-jiayouji-kanban-dinge-laodongliang-guanli`（看台定额与劳动量计量）

```
                      【Pillar】jinshaji-jingzi-qinxi-baoyang-quanliucheng 全流程篇
                              ▲ L5 引言链入（Pillar→Spoke 正向）
                              │ （建议：Pillar 正文反向回链，见 §3.3-1）
                              │
 ┌────────────────────────────┼──────────────────────────────┐
 │ 设备与选型簇（6 篇）        │  运营管理簇（本篇核心相邻，4 篇）│  质量与成本簇（6 篇）
 │                            │                                │
 │ 4.1 过滤器喷孔耗时(133)     │ 7.2 长车作业组织(239) ←互认边界 │ 1.2 脏油磨损寿命(30)
 │ 4.1 AU521F 参数选型(133)    │ 4.3 清洗周期规范(154)          │ 6.3 油污纱质量(217)
 │ 4.2 双泵双枪原理(141)       │ 4.3 季节保养节奏(156)          │ 4.2 废油 HW08 回收(142)
 │ FAQ 采购选型指南(323)       │ 6.3 验收标准培训(215)          │ 9.2 超声波路线对比(278)
 │ 10.3 机型对比(312)          │ 10.2 停机窗口(304) ←停机≠工时  │ 结语 价格成本(340)
 │ 9.2 枪管匹配验证(275)       │ 10.2 能耗电费(304)             │ 4.1 维护保养(133)
 │                            │                                │
 └────────────────────────────┴──────────────────────────────┘
        （括号内为本篇链入行号；20/20 全覆盖，每篇 1 条，锚文本全异）

 链接流汇总：
   本篇 → 20 篇文章 + 目录页（21 条出链，全部 slug.html 相对路径）✅
   本篇 → 10 个权威外域（12 处，法条/国标/行业媒体/期刊/协会）✅
   站内 → 本篇：4 篇富版（integrate 待执行）+ 6 篇非富版（ARTICLES 追加后自动）≈ 10 篇回链
   外部 → 本篇：sitemap / 首页 / 索引 / 产品页卡片（integrate 第 1–4 步待执行）
```

**聚类判读**：本篇是整个簇内首篇"管理/计量"类枢纽——它把设备簇（效率口径）、运营簇（工时/定额口径）、质量成本簇（后果口径）三线收拢到"定额修订三条件"，边界声明（10.2）对停机、能耗、验收、长车四篇做了显式互斥划界，聚类结构上是理想的 Spoke-Hub 混合节点。回链补齐后，本篇将成为三簇之间的权重中转站。

---

## 七、实施清单（按序执行）

- [ ] **P1-1**：L94 补挂 ctn1986 id=17219 链接、L292 补挂 id=60144 链接（改法见第二节，含完整替换片段）
- [ ] **P2-1**（可选）：L100/L205/L247/L292 四处外链锚文本改描述性
- [ ] `gen_articles.py`：`ARTICLES` 追加第 21 篇条目（slug/title/desc/h2/body/refs 六字段）
- [ ] `gen_articles.py`：`RICH_SLUGS` 加入新 slug（**必须在跑 gen 之前**，防富版被覆盖）
- [ ] 执行 `integrate_article21.py`（sitemap / 首页 / articles 索引 / product.html / 4 篇富版"相关文章"回链，幂等可重跑）
- [ ] （可选 P2-3）扩展 integrate 第 5 步文件清单至其余 9 篇富版文章
- [ ] 复跑 `drafts/check_all_links.py` 确认 Broken=0
- [ ] 提交 GitHub Pages 并轮询线上可达

## 八、结论

- **内容健康度评分：90 / 100（A 级）**；补齐 P1 后可达 93。
- **发布状态判定：批准发布。** 0 条 P0；P1-1（2 条计划外链未落正文）不阻断——参考文献区已有完整可达 URL 兜底，建议上线前顺手补齐（两处均为单点替换，5 分钟工作量）。内链侧无任何改动需求：20 篇全量覆盖、0 断链、锚文本与 brief 计划逐字一致，为本系列前 21 篇中内链合规度最高的一篇。
- 发布侧动作（gen_articles.py 追加条目 + RICH_SLUGS + 执行 integrate_article21.py）属内容团队既定流程，其中 **RICH_SLUGS 遗漏将导致富版被简版覆盖**，需在执行顺序上重点盯防。

---
*审计方法：Python 脚本 `drafts/link_audit_article21.py` 提取与比对（正则 `<a\s+href="([^"]+)"[^>]*>(.*?)</a>`，逐行定位）；curl 直连实测；brief §6/§8 逐条人工比对。审计过程只读，未修改任何文章或站点文件；本报告与统计脚本为本任务仅有的两份新建文件。*

