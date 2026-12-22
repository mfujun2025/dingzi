# 第20篇长文链接策略与内容健康度审计报告

- **审计人**：连乐桥（链接策略师）
- **审计日期**：2026-12-22
- **站点**：r528.com
- **待审文件**：`drafts/dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun-2026-12-22.md`（**只读，未做任何修改**）
- **研究 brief**：`drafts/research-brief-au521f-article20-2026-12-22.md`（第 6 节链接策略）
- **文章主题**：锭子清洗加油机作业验收标准与班组培训考核（判定尺度 + 判定权 + 双档案 + 能力认证）
- **内链统计**：35 条 `<a href>` 内链 / 20 个唯一目标（19 篇真实文章 + 1 个目录页）/ 0 Markdown 残留
- **外链统计**：正文 7 处权威外链（6 个唯一 URL，4 个域名）/ 9 条 MLA 参考文献全部 linkify 干净

---

## 一、总评分与结论

### 1.1 内容健康度综合评分：**84 / 100（B 级）**｜发布结论：**修复 1 条 P0 死链后上线**

| 维度 | 权重 | 得分 | 说明 |
|---|---|---|---|
| 链接完整性 | 25% | 20 | 34/35 内链命中真实 slug；**1 条 P0：L274 `articles/index.html` 相对路径错误，渲染后为死链**。7 处正文外链全部带安全属性、6 个唯一 URL、4 个权威域名；9 条 MLA 全部 https 且 linkify 干净；禁用域名零命中。扣 5 分：P0 死链。 |
| 锚文本质量 | 20% | 17 | 20 个唯一目标对应 18 种以上锚文本，全部描述性、无"点击这里"类模糊锚；扣 3 分：2 个 slug 各出现 2 次且锚文本**完全相同**（共 4 处，见 P2-1）。 |
| 聚类连通性 | 20% | 19 | 19 篇已上线文章 100% 覆盖；Pillar 双链（L5、L240）；brief 指定的 7 篇高危相邻文章（1/6/8/12/15/17/19）全部带显式边界声明。扣 1 分：结语无 Pillar 回链（见 P2-4）。 |
| 链接分布 | 15% | 12 | 引言 / H2 1–4 / H2 6–8 / H2 10 / FAQ / 结语均有内链；扣 3 分：H2 5 与 H2 9 零内链、H2 10 集中 9 条（占 25.7%，见 P2-2 / P2-3）。 |
| 用户价值 | 10% | 9 | 全部为"边界提示式"自然植入（"本文不展开 X，见 Y"），真实帮助读者分流；扣 1 分：L240 单段 8 条链接过密，阅读节奏被打断。 |
| 竞品对标 | 10% | 7 | 19 篇全覆盖 + 4 个权威外链域名 + 9 条规范 MLA，远超百科/文库类竞品；但链接维度本身非本篇差异化卖点，按行业基准给分。 |
| **合计** | **100%** | **84** | 修复 P0 后可达 **89 / 100（A 级）** |

### 1.2 一句话结论

**链接技术结构整体健康，但存在 1 条发布阻断级 P0：结语 L274 的目录链接写成了 `href="articles/index.html"`，文章渲染后位于 `articles/` 目录内，该相对路径会解析为不存在的 `articles/articles/index.html`（实测 `os.path.exists` 为 False），全站 19 篇正文无一篇使用此写法。修复为 `href="index.html"` 后可上线。其余为 0 条 P1、4 条 P2 优化项，均不阻断。**

---

## 二、P0 / P1 / P2 问题清单

### P0（发布阻断）：**1 条**

**P0-1｜L274 目录页相对路径错误——渲染后为死链**

- **行号**：第 274 行（结语）
- **原文片段**：
  ```
  全部文章可从<a href="articles/index.html">文章总目录</a>进入。
  ```
- **问题**：终稿将被渲染为 `articles/dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun.html`（见 brief 7.3），正文内所有相对链接均相对于 `articles/` 目录解析。同文其他 19 条内链均为裸 `slug.html`（如 `au521f-jingzi-qinxi-jiayouji.html`），唯独此条写成 `articles/index.html`，会解析为 `articles/articles/index.html`——**实测该路径不存在**（`articles/articles/index.html exists: False`），而 `articles/index.html` 本身存在。
- **站点惯例佐证**：19 篇已上线文章正文中，指向文章总目录的写法全部是 `href="index.html"`（如 `huanbao-anquan-feiyoutuishou.html` 第 93/270 行、`huanyou-tingji-chuangkou-channeng-huifu.html` 第 93/288 行）或 `href="../articles/index.html"`；**无任何一篇使用 `href="articles/index.html"`**。全站 `check_all_links.py` 现报 Broken=0，正说明该写法从未在文章页出现。
- **改法（唯一命中，可直接替换）**：
  ```
  全部文章可从<a href="index.html">文章总目录</a>进入。
  ```
  将 `href="articles/index.html"` 改为 `href="index.html"`（推荐，与 18/19 篇站内正文一致）；若生成器模板约定用父目录写法，亦可改为 `href="../articles/index.html"`，两种均可正确命中 `articles/index.html`。
- **注意**：brief 6.1 第 20 条以 `articles/index.html` 标注目标文件（即从仓库根视角的文件路径），撰稿人把它直抄为 href，属于"文件路径 ≠ 相对 URL"的口径误用，**不是目标文件缺失**。

### P1（应修复，非阻断）：**0 条** ✅

### P2（优化建议，不阻断）：**4 条**

**P2-1｜2 个 slug 出现完全重复的锚文本（4 处）**

| slug | 出现位置 | 锚文本 | 是否重复 |
|---|---|---|---|
| `dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu` | L240 / L265 | 均为"换油停机窗口与产能恢复测算" | **完全重复** |
| `jingzi-jiayouji-gouji-zhinan` | L246 / L268 | 均为"车间采购选型指南" | **完全重复** |

其余重复 slug 的锚文本均已做语义差异化（如实操教程 4 处分别为"从开机到停机的实操教程"/"开机到停机实操教程"/"实操教程中的开机六步与交接"/"实操教程"；排班方案 3 处各异；枪管匹配 3 处各异），无需处理。

- **改法（左扩语义前缀，保证替换片段在全文唯一命中，已实测 count=1）**：
  1. 保留 L240、L246 的首次锚文本不动；只改第二次出现处。
  2. **L265**：将
     ```
     换油停机窗口与产能恢复的测算属于另一篇，见<a href="dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu.html">换油停机窗口与产能恢复测算</a>。
     ```
     改为
     ```
     换油停机窗口与产能恢复的测算属于另一篇，见<a href="dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu.html">停机窗口选择与达产验收口径</a>。
     ```
     （替换片段"…属于另一篇，见…"在全文出现 1 次，安全）
  3. **L268**：将
     ```
     选型时把厂家培训支持纳入比较更实际，见<a href="jingzi-jiayouji-gouji-zhinan.html">车间采购选型指南</a>。
     ```
     改为
     ```
     选型时把厂家培训支持纳入比较更实际，见<a href="jingzi-jiayouji-gouji-zhinan.html">采购选型与厂家培训支持比较</a>。
     ```
     （替换片段在全文出现 1 次，安全）
- **收益**：改后 20 个唯一目标对应 20 个不同锚文本，锚文本多样化满分。

**P2-2｜H2 5、H2 9 两节零内链**

- **H2 5**（第 112–126 行，"抽检怎么抽"）：全节 0 条内链。此节是本篇核心原创内容（分层抽检比例、判定权分离），无未链接的天然目标——候选文章（第 8 篇实操教程、第 12 篇排班）已分别链接 4 次、3 次。
- **H2 9**（第 193–228 行，"档案与追溯"）：全节 0 条**内链**，但有 2 条 mem.gov.cn **权威外链**（L199、L204），并非零链接节；档案字段为法定原文，无对应站内文章。
- **判断**：两节零内链均由内容性质决定（原创方法论 + 法定原文），强行补链会造成重复、得不偿失。**建议维持现状**，仅作分布记录；与第 19 篇审计的同类结论一致。

**P2-3｜H2 10 内链过度集中（9 条 / 35 条 = 25.7%）**

- **位置**：L240（单段 8 条）+ L246（1 条）。brief 6.1 分布计划为 H2 10 五条，实际 9 条。
- **成因**：H2 10.2 是"边界声明"段，逐条指认相邻主题归属，天然链接密集；其中 L240 单段 8 条链接打断阅读节奏。
- **建议（择一）**：
  - ① 维持现状——边界声明段的密集指向本身有导航价值，且 8 条中 4 条为首次出现的独有链接（停机窗口、电费账、机型对比、采购指南），删之会削弱边界清晰度；
  - ② 若确需降密度：把 L240 中已重复 3 次以上的 `au521f-dingzi-qingxi-jiayouji-shiyong-fangfa`（锚"实操教程"）与 `jinshaji-jingzi-qinxi-baoyang-quanliucheng`（锚"全流程梳理"）改为纯文字（去掉 `<a>` 标签），保留 4 个独有链接，H2 10 降至 7 条。
- **综合判断**：倾向 ①，非必须。

**P2-4｜结语无 Pillar 回链**

- 现状：Pillar《细纱机锭子清洗保养全流程》仅在 L5（引言）、L240（H2 10.2）出现 2 次，结语无回链。
- 建议：在 L274 结语"想顺着采购账…"之前加一句"完整流程仍见<a href=\"jinshaji-jingzi-qinxi-baoyang-quanliucheng.html\">细纱机锭子清洗保养全流程</a>"，使支撑文章→Pillar 的权重回流首尾呼应。非必须，当前 2 次已满足"支撑文章必须链回 Pillar"底线。

---

## 三、内链逐条核验（35 条）

### 3.1 真实性与锚文本核对：34/35 通过，1 条 P0（L274）

| # | 行号 / 章节 | href（目标） | 锚文本 | 核验 |
|---|---|---|---|---|
| 1 | L5 / 引言 | `jinshaji-jingzi-qinxi-baoyang-quanliucheng.html` | 细纱机锭子清洗保养全流程 | ✓ 真实（Pillar） |
| 2 | L5 / 引言 | `au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html` | 从开机到停机的实操教程 | ✓ 真实 |
| 3 | L22 / H2 1.1 | `zangyou-mosun-dingzi-shouming.html` | 脏油磨损与锭子寿命账 | ✓ 真实（第 11 篇） |
| 4 | L28 / H2 1.2 | `jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi.html` | 长车人员排班与分区节拍方案 | ✓ 真实（第 12 篇） |
| 5 | L34 / H2 1.3 | `jinshaji-jingzi-qinxi-jiayou-yuanze.html` | 清洗加油周期与班组操作规范 | ✓ 真实（第 6 篇） |
| 6 | L44 / H2 2.1 | `dingzi-qingxi-jiayouji-huanbao-anquan-feiyoutuishou.html` | 废油 HW08 合规与安全作业 | ✓ 真实（第 18 篇） |
| 7 | L69 / H2 3.1 | `au521f-jingzi-qinxi-jiayouji.html` | AU521F 型设备参数与选型 | ✓ 真实（第 2 篇） |
| 8 | L69 / H2 3.1 | `jingzi-qinxi-weihu-baoyang.html` | 过滤器与喷孔的日常维护 | ✓ 真实（第 5 篇） |
| 9 | L73 / H2 3.2 | `jingzi-qinxi-jiayou-yuanli.html` | 双泵双枪与回油判断原理 | ✓ 真实（第 3 篇） |
| 10 | L79 / H2 3.3 | `au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html` | 开机到停机实操教程 | ✓ 真实（第 2 次，锚差异化） |
| 11 | L87 / H2 4.1 | `jingzi-jiayou-cailiao-xuanze.html` | 锭子油型号选择与加注要点 | ✓ 真实（第 4 篇） |
| 12 | L91 / H2 4.2 | `jingzi-qinxi-jiayou-yuanli.html` | 回油判断原理说明 | ✓ 真实（第 2 次，锚差异化） |
| 13 | L95 / H2 4.3 | `youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi.html` | 油污纱成因与质量管控闭环 | ✓ 真实（第 15 篇） |
| 14 | L138 / H2 6.2 | `jinshaji-jingzi-qinxi-jiayou-yuanze.html` | 周期制定与班组作业规范 | ✓ 真实（第 2 次，锚差异化） |
| 15 | L138 / H2 6.2 | `jijie-baoyang-dingzi-qingxi-jiayouji-quannian.html` | 全年保养日历 | ✓ 真实（第 13 篇） |
| 16 | L147 / H2 7.1 | `dingzi-qingxi-jiayouji-huanbao-anquan-feiyoutuishou.html` | 废油合规与安全作业 | ✓ 真实（第 2 次，锚差异化） |
| 17 | L152 / H2 7.2 | `au521f-jingzi-qinxi-jiayouji.html` | 设备参数与选型说明 | ✓ 真实（第 2 次，锚差异化） |
| 18 | L152 / H2 7.2 | `dingzi-xinghao-qiangguan-pipei-au521f.html` | D1200/D1206BC/D1300 枪管匹配验证 | ✓ 真实（第 17 篇） |
| 19 | L152 / H2 7.2 | `chaoshengbo-jixie-qingxi-jishu-luxian-duibi.html` | 清洗技术路线对比 | ✓ 真实（第 14 篇） |
| 20 | L172 / H2 8.2 | `au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html` | 实操教程中的开机六步与交接 | ✓ 真实（第 3 次，锚差异化） |
| 21 | L177 / H2 8.3 | `jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi.html` | 长车节拍与分区方案 | ✓ 真实（第 2 次，锚差异化） |
| 22 | L240 / H2 10.2 | `jinshaji-jingzi-qinxi-baoyang-quanliucheng.html` | 全流程梳理 | ✓ 真实（Pillar 第 2 次） |
| 23 | L240 / H2 10.2 | `au521f-dingzi-qingxi-jiayouji-shiyong-fangfa.html` | 实操教程 | ✓ 真实（第 4 次） |
| 24 | L240 / H2 10.2 | `jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi.html` | 作业组织方案 | ✓ 真实（第 3 次） |
| 25 | L240 / H2 10.2 | `dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu.html` | 换油停机窗口与产能恢复测算 | ✓ 真实（第 19 篇，第 1 次；第 2 次见 #31） |
| 26 | L240 / H2 10.2 | `youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi.html` | 质量管控闭环 | ✓ 真实（第 2 次） |
| 27 | L240 / H2 10.2 | `dingzi-xinghao-qiangguan-pipei-au521f.html` | 型号匹配验证 | ✓ 真实（第 2 次） |
| 28 | L240 / H2 10.2 | `dingzi-qingxi-jiayouji-nenghao-dianfei.html` | 吨纱电耗与电费账 | ✓ 真实（第 16 篇，首次） |
| 29 | L240 / H2 10.2 | `dingzi-qingxi-jiayouji-leixing-duibi.html` | 机型效率与供电对比 | ✓ 真实（第 10 篇，首次） |
| 30 | L246 / H2 10.3 | `jingzi-jiayouji-gouji-zhinan.html` | 车间采购选型指南 | ✓ 真实（第 7 篇，第 1 次；第 2 次见 #33） |
| 31 | L262 / FAQ Q4 | `dingzi-xinghao-qiangguan-pipei-au521f.html` | 枪管匹配验证 | ✓ 真实（第 3 次，锚差异化） |
| 32 | L265 / FAQ Q5 | `dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu.html` | 换油停机窗口与产能恢复测算 | ✓ 真实但**锚完全重复**（P2-1，改"停机窗口选择与达产验收口径"） |
| 33 | L268 / FAQ Q6 | `jingzi-jiayouji-gouji-zhinan.html` | 车间采购选型指南 | ✓ 真实但**锚完全重复**（P2-1，改"采购选型与厂家培训支持比较"） |
| 34 | L274 / 结语 | `dingzi-qingxi-jiayouji-jiage-chengben.html` | 设备价格行情与投资回报测算 | ✓ 真实（第 9 篇） |
| 35 | L274 / 结语 | `articles/index.html` | 文章总目录 | ✗ **P0-1**：相对路径错误，渲染后为死链；改 `href="index.html"` |

**其他核验项**：

- **自造 slug / 拼写变体**：0。34 条 href 逐一比对 19 个真实 slug 清单，全部命中，无拼写变体。
- **Markdown `[锚](slug.html)` 残留**：0（全文正则扫描零命中）。
- **同段链接密度**：仅 L240 单段 8 条（见 P2-3），其余各段 1–3 条，符合"单段不超过 1–2 个"的宽松上限边界。
- **mailto CTA**：L274 `mailto:548827878@qq.com` 1 条（非内链，不计入 35 条）。brief 未规定 mailto 数量，不构成问题。

### 3.2 唯一目标与覆盖率

- **唯一目标 20 个** = 19 篇真实文章（100% 覆盖）+ `articles/index.html`（修复后仍为 20 个唯一目标）。
- **需求核对**：要求 15 条以上内链 → 实际 35 条（达标）；唯一 slug 18+ → 实际 19 篇真实 slug（达标）。

### 3.3 内链分布均衡性

| 章节 | 内链数 | 评价 |
|---|---|---|
| 引言（L1–13） | 2 | ✓ |
| H2 1（L14–35） | 3 | ✓ |
| H2 2（L36–62） | 1（另 2 条外链） | ✓ |
| H2 3（L63–80） | 4 | ✓ |
| H2 4（L81–111） | 3 | ✓ |
| **H2 5（L112–126）** | **0** | P2-2：原创方法论节，无天然目标，维持现状 |
| H2 6（L127–140） | 2 | ✓ |
| H2 7（L141–160） | 4（另 1 条外链） | ✓ |
| H2 8（L161–192） | 2（另 1 条外链） | ✓ |
| **H2 9（L193–228）** | **0**（另 2 条外链） | P2-2：法定原文节，已有外链，维持现状 |
| **H2 10（L229–249）** | **9**（另 1 条外链） | P2-3：过度集中，占 25.7% |
| FAQ（L250–269） | 3 | ✓ |
| 结语（L270–275） | 2（含 1 条 P0） | ✓（修复后 2 条） |
| **合计** | **35** | — |

正文前 1/3（引言+H2 1–3）9 条、中 1/3（H2 4–7）9 条、后 1/3（H2 8–结语）17 条——后段偏重源于 H2 10 的边界声明段，符合本篇"先立尺度、后划边界"的结构逻辑，非病态堆砌。

---

## 四、正文权威外链核验（不含参考文献）

### 4.1 统计：7 处链接 / 6 个唯一 URL / 4 个权威域名

| # | 行号 / 章节 | 域名 | 锚文本 | target/rel | URL |
|---|---|---|---|---|---|
| 1 | L42 / H2 2.1 | `www.mem.gov.cn` | 应急管理部公布的《安全生产法》全文 | ✓ 均带 | `https://www.mem.gov.cn/fw/flfgbz/fg/202107/t20210716_416558.shtml` |
| 2 | L48 / H2 2.2 | `www.mem.gov.cn` | 《生产经营单位安全培训规定》 | ✓ 均带 | `https://www.mem.gov.cn/gk/zfxxgkpt/fdzdgknr/gz11/200601/t20060117_405583.shtml` |
| 3 | L157 / H2 7.3 | `cntac.org.cn` | 仰媛媛操作法报道 | ✓ 均带 | `https://cntac.org.cn/zixun/huiyuan/202303/t20230314_4302415.html` |
| 4 | L167 / H2 8.1 | `www.ctn1986.com` | 技能大赛报道 | ✓ 均带 | `https://www.ctn1986.com/index.php?a=show&c=content&id=127542` |
| 5 | L199 / H2 9.1 | `www.mem.gov.cn` | 应急管理部《安全生产法》条文 | ✓ 均带 | `https://www.mem.gov.cn/fw/flfgbz/fg/202107/t20210716_416558.shtml`（与 #1 同 URL，锚文本已差异化） |
| 6 | L204 / H2 9.2 | `www.mem.gov.cn` | 官方答复原文 | ✓ 均带 | `https://www.mem.gov.cn/hd/gzly/lyhf/202003/t20200317_351534.shtml` |
| 7 | L235 / H2 10.1 | `std.samr.gov.cn` | 全国标准信息公共服务平台的标准信息页 | ✓ 均带 | `https://std.samr.gov.cn/hb/search/stdHBDetailed?id=8B1827F24933BB19E05397BE0A0AB44A` |

### 4.2 核验结论

- **≥2 条权威外链**：✅ 4 个权威域名（mem.gov.cn / cntac.org.cn / ctn1986.com / std.samr.gov.cn），6 个唯一 URL，全部在 brief 6.2 白名单内。
- **安全属性**：✅ 7/7 全部带 `target="_blank" rel="noopener noreferrer"`（脚本核验 safe=True）。
- **禁用域名**：✅ 全文 `ttmn.com` / `ccta.org.cn` / `renrendoc.com` 零命中（逐行扫描）。
- **迈克弗 seor-china.com**：✅ 按 brief 6.3 仅作事实来源（正文用"据行业技术文章介绍"转载式表述），保留 MLA #7，**未作为权威外链直链**——处理正确。
- **外链与数据支撑一致性**：✅ L157 外链紧邻仰媛媛案例数据（3–6→1–2 个月、4→10–12 台、优一级率 90%+），L167 外链紧邻技能大赛"理论+实操两大板块"，L235 外链紧邻 FZ/T 92023 标准状态——来源与紧邻事实对齐，无第 19 篇那种"外链旁数据归属错位"问题。

---

## 五、MLA 参考文献 linkify 契约核验（9 条）

**生成器契约**：`re.sub(r'(https?://[^\s<）]+)', repl, ref_html)`，`repl` 内 `url = m.group(1).rstrip('.,;')`，输出 `<a href="url" target="_blank" rel="noopener noreferrer">url</a>`。正则遇空格、`<`、`）` 停止；URL 后若紧跟中文标点（`。，；、）`）会被误吞入 href——需逐条确认。

| # | 行号 | 协议头 | 正则捕获 | rstrip 后 URL | 尾部字符 | 判定 |
|---|---|---|---|---|---|---|
| 1 | L278 | https ✓ | 1 | `…t20210716_416558.shtml` | `.` | ✓ OK |
| 2 | L279 | https ✓ | 1 | `…t20060117_405583.shtml` | `.` | ✓ OK |
| 3 | L280 | https ✓ | 1 | `…t20200317_351534.shtml` | `.` | ✓ OK |
| 4 | L281 | https ✓ | 1 | `…id=84247` | `.` | ✓ OK |
| 5 | L282 | https ✓ | 1 | `…t20230314_4302415.html` | `.` | ✓ OK |
| 6 | L283 | https ✓ | 1 | `…id=127542` | `.` | ✓ OK |
| 7 | L284 | https ✓ | 1 | `…knowledgePage/16585` | `.` | ✓ OK |
| 8 | L285 | https ✓ | 1 | `…id=9023` | `.` | ✓ OK |
| 9 | L286 | https ✓ | 1 | `…8B1827F24933BB19E05397BE0A0AB44A` | `.` | ✓ OK |

**结论**：

- ✅ 9 条全部带 `https://` 协议头，无裸 URL、无协议头缺失。
- ✅ 每条 URL 后均为 ASCII 句点 + 空格（`. Accessed 22 Dec. 2026.`），正则捕获后 `rstrip('.,;')` 正确剥离句点，不会吞入中文标点。
- ✅ linkify 模拟后**裸露 URL 残留 = 0**，9 条均能渲染为带 `target="_blank" rel="noopener noreferrer"` 的 `<a>`。
- ✅ 与 brief 第 8 节 9 条 MLA 清单逐条一致（含 #7 seor-china.com 作为事实来源保留）。

---

## 六、主题聚类与蚕食风险

### 6.1 聚类链接图谱（本篇 = 支撑文章，深切"验收尺度 + 能力认证"）

```
Pillar：jinshaji-jingzi-qinxi-baoyang-quanliucheng（全流程）
   ↑ L5（引言，主回链）  ↑ L240（H2 10.2，边界回链）
   │
   └── 本篇 ★ dingzi-qingxi-jiayouji-yanshou-biaozhun-banzu-peixun（验收标准与班组培训考核）
         │
         ├── 判定尺度相关支撑
         │     ├── youwusha-dingzi-qingxi-jiayouji-zhiliang-kongzhi（#15 油污纱质量闭环）L95/L240
         │     ├── zangyou-mosun-dingzi-shouming（#11 脏油寿命账）L22 — 动机论据
         │     └── jingzi-jiayou-cailiao-xuanze（#4 锭子油选择）L87
         ├── 设备/原理支撑
         │     ├── au521f-jingzi-qinxi-jiayouji（#2 设备参数选型）L69/L152
         │     ├── jingzi-qinxi-jiayou-yuanli（#3 双泵双枪原理）L73/L91
         │     ├── jingzi-qinxi-weihu-baoyang（#5 过滤器维护）L69
         │     ├── chaoshengbo-jixie-qingxi-jishu-luxian-duibi（#14 技术路线）L152
         │     └── dingzi-xinghao-qiangguan-pipei-au521f（#17 枪管匹配）L152/L240/L262
         ├── 组织/操作支撑
         │     ├── au521f-dingzi-qingxi-jiayouji-shiyong-fangfa（#8 实操教程）L5/L79/L172/L240
         │     ├── jiti-changche-dingzi-qingxi-jiayouji-zuoye-peizhi（#12 排班节拍）L28/L177/L240
         │     ├── jinshaji-jingzi-qinxi-jiayou-yuanze（#6 周期规范）L34/L138
         │     └── jijie-baoyang-dingzi-qingxi-jiayouji-quannian（#13 全年日历）L138
         ├── 合规/经济支撑
         │     ├── dingzi-qingxi-jiayouji-huanbao-anquan-feiyoutuishou（#18 废油HW08）L44/L147
         │     ├── dingzi-qingxi-jiayouji-huanyou-tingji-chuangkou-channeng-huifu（#19 停机窗口）L240/L265
         │     ├── dingzi-qingxi-jiayouji-nenghao-dianfei（#16 电费账）L240
         │     ├── dingzi-qingxi-jiayouji-leixing-duibi（#10 机型对比）L240
         │     ├── dingzi-qingxi-jiayouji-jiage-chengben（#9 价格成本）L274
         │     └── jingzi-jiayouji-gouji-zhinan（#7 采购选型）L246/L268
         └── 导航：articles/index.html（目录）L274 ← P0 待修
```

**连通性评估**：19 篇支撑文章 100% 覆盖，本篇既回链 Pillar、又与全部支撑文章互通，符合"支撑文章必须链回 Pillar + 与相关文章交叉链接"的聚类规则。权重流向设计合理：外部权威外链（法规 + 行业媒体）→ 本篇（验收枢纽）→ Pillar 与各支撑文章。

### 6.2 与 7 篇高危相邻文章差异化评估（brief 指定 1/6/8/12/15/17/19）

| 相邻文章 | 对方落点 | 本篇落点 | 边界声明位置 | 内链指向 | 蚕食风险 |
|---|---|---|---|---|---|
| 第 1 篇 Pillar 全流程 | 五步流程、三看法验收 | 判定尺度、判定权、能力认证 | L5"先看清整体流程位置…本文不复述"、L240 | L5 / L240 | 低 ✓ |
| 第 6 篇 周期与操作规范 | 多久洗、留痕记录 | 按什么判、谁来判、改变资格 | L34"第6篇解决'记下来'，本篇解决'按什么判'"（原文已落地该句） | L34 / L138 | 低 ✓ |
| 第 8 篇 开机停机实操 | 六步法、易错点、交接 | 把步骤拆成可评分考点 | L172"具体步骤见实操教程…本文不复述" | L5 / L79 / L172 / L240 | 低 ✓ |
| 第 12 篇 长车排班节拍 | 组织效率、节拍测算 | 人员能力认证、判定资格 | L28"排班分区节拍属第12篇，本文不做排班表"、L177"那边算组织效率，这边考个人动作质量" | L28 / L177 / L240 | 低 ✓ |
| 第 15 篇 油污纱质量闭环 | 油污纱成因、渗油机制 | 力矩/渗漏作为合格开关 | L95"成因不在本文展开，完整因果链见…" | L95 / L240 | 低 ✓ |
| 第 17 篇 枪管匹配验证 | D1200/D1206BC/D1300 适配 | 新设备/换型重训义务 | L152"枪管换型验证见…本文只强调重训义务" | L152 / L240 / L262 | 低 ✓ |
| 第 19 篇 停机窗口与产能恢复 | 停机机会成本、复机达产（产量口径） | 作业质量合格判定（质量口径） | L240"那篇'达产'是产量概念，本篇'合格'是质量概念，两者不互相替代" | L240 / L265 | 低 ✓ |

**补充边界**（非指定但同样高危）：

- 第 18 篇 废油 HW08：L44"废油转移联单、HW08 合规属于…本节只讲人的培训义务"、L147 区别点明 ✓
- 第 11 篇 脏油寿命账：L22 仅作动机论据，一句带过 ✓
- 第 7 篇 采购选型：L246/L268 仅"把培训支持纳入比较"，不展开采购 ✓

**蚕食结论**：7 篇高危相邻文章全部有显式边界声明 + 精确内链指向，意图短语唯一（验收标准 + 班组培训考核），**无内容蚕食风险**。与 brief 2.2/2.4 的防护清单完全对齐。

---

## 七、SEO 影响预测

- **预期权重提升**：中—高。本篇作为"验收 + 培训"枢纽，19 篇全覆盖内链网络使站内权重可沿"支撑文章 ↔ 本篇 ↔ Pillar"三向流动；修复 P0 后目录页可达性恢复，导航信号完整。
- **对 Pillar 页面的贡献**：2 条回链（L5 主回链 + L240 边界回链）向 Pillar 传递主题权威；若采纳 P2-4 在结语加链，首尾呼应可再强化。
- **对聚类整体排名的影响**：本篇填补"质量判定尺度 + 人员能力认证"意图空白，与 19 篇形成互补而非竞争；描述性锚文本避免关键词自相残杀；长尾"锭子清洗加油机作业验收标准怎么做""安全生产培训档案电子档可以吗"获得专属落点。
- **外链信任信号**：4 个权威域名（含 3 个 .gov.cn 系域名）为全聚类最强的法规信任锚点，可提升整个主题簇的 E-E-A-T 表现。

---

## 八、竞品差距分析（链接策略维度）

基于 brief 第 3 节 SERP 实况（百科类、文库类内容页）：

| 维度 | 竞品（百科/文库类） | 本篇 | 差距判定 |
|---|---|---|---|
| 内链网络 | 几乎为零（百科页无主题簇，文库页无站内互链） | 35 条内链 / 19 篇全覆盖 / Pillar 双链 | **我方显著领先** |
| 权威外链 | 无直接引用一手法规；文库页多为自产模板 | 4 个权威域名、6 个唯一 URL、全部带安全属性 | **我方显著领先** |
| 引用规范 | 无 MLA 或规范引用 | 9 条 MLA、全部 https、linkify 干净、逐条标注事实层级 | **我方显著领先** |
| 锚文本策略 | 无（外链多为裸 URL 或"参考资料"） | 20 个唯一目标对应多样化描述性锚文本 | **我方领先**（修 P2-1 后满分） |
| 可抢占机会 | 竞品无"验收判据表 + 判定权 + 双档案"闭环 | 本篇已占领 | 已兑现 |

**可改进点**：竞品差距主要落在内容闭环而非链接本身，链接维度已无结构性短板。唯一可抢占的增量是——行业内极少有页面把"法规原文（mem.gov.cn）+ 标准边界（std.samr.gov.cn）+ 行业报道（ctn1986/cntac）"三类权威源按"法定硬要求 / 行业公开资料 / 标准边界"分层引用，本篇已做到，建议后续在 Pillar 页回链本篇时用"验收标准与班组培训考核"这类意图型锚文本，进一步巩固长尾占位。

---

## 九、实施清单

- [ ] **P0**：L274 `href="articles/index.html"` → `href="index.html"`（发布阻断，必改）
- [ ] **P2-1**：L265 锚文本改"停机窗口选择与达产验收口径"；L268 锚文本改"采购选型与厂家培训支持比较"（左扩片段已验证唯一命中）
- [ ] **P2-2**：H2 5 / H2 9 零内链——记录并维持现状（内容性质决定，不强行补链）
- [ ] **P2-3**：H2 10 集中 9 条——评估是否将 L240 两条重复链接降为纯文字（倾向维持）
- [ ] **P2-4**：结语 L274 可选补 1 条 Pillar 回链
- [ ] 用 `check_all_links.py` 全站复检，确认修复后 Broken=0
- [ ] 用生成器 linkify 契约复检 9 条 MLA，确认参考区 linkify 链接 9 / 裸露 URL 0
- [ ] 锚文本自然度检查：20 个唯一目标 → 20 个不同锚文本（修 P2-1 后）

---

**审计结论**：链接技术结构达到发布标准，**唯 L274 目录链接 1 条 P0 必须修复**；修复后评分 89/100（A 级），可直接进入站点整合。全程只读，未修改终稿文件。
